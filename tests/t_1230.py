import runpy, os, types, tempfile, time, threading, sys, struct, json
d = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
D = types.SimpleNamespace(**d)
now = time.time()
base = tempfile.mkdtemp(); outside = tempfile.mkdtemp()
def mk(p, size, age):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(b"x" * size); os.utime(p, (now - age, now - age))
mk(os.path.join(base, "a.tmp"), 1000, 3 * 86400)
mk(os.path.join(base, "sub", "b.tmp"), 2000, 2 * 86400)
mk(os.path.join(base, "nuevo.tmp"), 5000, 60)                     # reciente: no se toca
mk(os.path.join(outside, "importante.txt"), 777, 9 * 86400)
os.utime(outside, (now - 9 * 86400,) * 2)
os.symlink(outside, os.path.join(base, "enlace"))                  # no se sigue
ro = os.path.join(base, "sub", "solo_lectura.tmp"); mk(ro, 300, 5 * 86400); os.chmod(ro, 0o444); os.utime(ro, (now - 5 * 86400,) * 2)
# ctime en Linux = ahora; para la prueba se usa "now" futuro
fut = now + 10 * 86400
T = [{"key": "k", "name": "Prueba", "kind": "files", "admin": False, "default": True, "paths": [base], "desc": ""},
     {"key": "adm", "name": "Admin", "kind": "files", "admin": True, "default": True, "paths": [base], "desc": ""}]
sc = D.clean_scan(T, False, now=fut)
assert sc["k"]["files"] == 4 and sc["k"]["bytes"] == 8300 and sc["adm"]["blocked"] == "requiere administrador", sc
sc_now = D.clean_scan(T[:1], False, now=now)      # con la hora real: nada tiene más de un día (ctime de hoy)
assert sc_now["k"]["files"] == 0
prog = []
r = D.clean_run(T, ["k", "adm"], sc, on_progress=lambda a, b, n: prog.append((a, b)), now=fut)
assert r["freed"] == 8300 and r["skipped"] == 0, r
assert os.path.exists(os.path.join(outside, "importante.txt")), "siguió un enlace"
assert not os.path.exists(os.path.join(base, "sub")) and os.path.isdir(base) and os.path.islink(os.path.join(base, "enlace"))
assert prog[-1] == (8300, 8300) and all(a <= b for a, b in prog)
# cancelar
mk(os.path.join(base, "c.tmp"), 10, 5 * 86400)
ev = threading.Event(); ev.set()
try:
    D.clean_run(T, ["k"], D.clean_scan(T[:1], False, now=fut), cancel=ev, now=fut); raise SystemExit("no canceló")
except D.Cancelled:
    pass
assert D.fmt_bytes(3 * 2 ** 30) == "3.0 GB" and D.fmt_bytes(5 * 2 ** 20) == "5 MB"
assert D.startup_note({"name": "SecurityHealth", "cmd": ""}) and not D.startup_note({"name": "Discord", "cmd": "x"})

# registro simulado: activar / desactivar / deshacer
class Key:
    def __init__(s, store, path): s.st, s.p = store, path
    def __enter__(s): return s
    def __exit__(s, *a): return False
store = {}
W = types.ModuleType("winreg")
W.HKEY_CURRENT_USER, W.HKEY_LOCAL_MACHINE = "HKCU", "HKLM"
W.KEY_READ = W.KEY_SET_VALUE = W.KEY_WOW64_64KEY = 0; W.REG_BINARY = 3
def OpenKey(h, p, r=0, a=0):
    if (h, p) not in store: raise OSError("no")
    return Key(store, (h, p))
def CreateKeyEx(h, p, r=0, a=0):
    store.setdefault((h, p), {}); return Key(store, (h, p))
def QueryValueEx(k, n):
    if n not in store[k.p]: raise OSError("no")
    return store[k.p][n], 3
def SetValueEx(k, n, r, t, v): store[k.p][n] = v
def DeleteValue(k, n): del store[k.p][n]
def EnumValue(k, i):
    items = list(store[k.p].items())
    if i >= len(items): raise OSError("fin")
    return items[i][0], items[i][1], 3
for f in (OpenKey, CreateKeyEx, QueryValueEx, SetValueEx, DeleteValue, EnumValue): setattr(W, f.__name__, f)
sys.modules["winreg"] = W
RUN = r"Software\Microsoft\Windows\CurrentVersion\Run"
store[("HKCU", RUN)] = {"Discord": r'"C:\Discord\Update.exe" --processStart Discord.exe', "Steam": "steam.exe -silent"}
store[("HKLM", RUN)] = {"SecurityHealth": "SecurityHealthSystray.exe"}
appr = ("HKCU", D.STARTUP_APPR + r"\Run")
store[appr] = {"Steam": bytes([3]) + b"\0" * 11}
G_ = D.pcm_startup_entries.__globals__; G_["IS_WINDOWS"] = True; os.environ["APPDATA"] = tempfile.mkdtemp(); os.environ["PROGRAMDATA"] = tempfile.mkdtemp()
fold = os.path.join(os.environ["APPDATA"], r"Microsoft\Windows\Start Menu\Programs\Startup")
os.makedirs(fold); open(os.path.join(fold, "Spotify.lnk"), "w").close(); open(os.path.join(fold, "desktop.ini"), "w").close()
E = {e["name"]: e for e in D.pcm_startup_entries()}
assert set(E) == {"Discord", "Steam", "SecurityHealth", "Spotify"}, E
assert E["Discord"]["on"] and not E["Steam"]["on"] and E["SecurityHealth"]["hive"] == "HKLM" and E["Spotify"]["val"] == "Spotify.lnk"
before = D.startup_set(E["Discord"], False)
assert before is None and store[appr]["Discord"][0] == 3 and len(store[appr]["Discord"]) == 12
b2 = D.startup_set(E["Steam"], True)
assert b2[0] == 3 and store[appr]["Steam"] == struct.pack("<I", 2) + b"\0" * 8
E2 = {e["name"]: e for e in D.pcm_startup_entries()}
assert not E2["Discord"]["on"] and E2["Steam"]["on"]
D.startup_restore({"hive": "HKCU", "sub": "Run", "val": "Discord", "before": None})
D.startup_restore({"hive": "HKCU", "sub": "Run", "val": "Steam", "before": b2.hex()})
E3 = {e["name"]: e for e in D.pcm_startup_entries()}
assert E3["Discord"]["on"] and not E3["Steam"]["on"] and "Discord" not in store[appr]
# lista de cambios: guardado atómico y respaldo
G_["DATA_ROOT"] = tempfile.mkdtemp()
D.startup_changes_save([{"a": 1}]); D.startup_changes_save([{"a": 2}])
assert D.startup_changes_load() == [{"a": 2}]
open(D.startup_changes_path(), "w").write("{roto")
assert D.startup_changes_load() == [{"a": 1}]          # usa el .bak si el archivo está dañado
print("OK t_1230")
