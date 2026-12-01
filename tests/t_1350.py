import runpy, os, types, sys, json, tempfile
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
G = m["game_mode_on"].__globals__
G["IS_WINDOWS"] = True; G["DATA_ROOT"] = tempfile.mkdtemp(); G["is_admin"] = lambda: True
calls = []
def fake_ps(script, timeout=0):
    calls.append(script)
    if "Stop-Service" in script: return True, '["wuauserv","DoSvc"]'
    return True, ""
G["run_ps"] = fake_ps
PW = {"cur": "a1841308-3541-4fab-bc81-f71556f20b4a"}
G["gm_power_active"] = lambda: PW["cur"]
G["gm_power_set"] = lambda g: PW.update(cur=g)
TR = {}
G["ram_trim"] = lambda extra_skip=(), cancel=None, only=None: (TR.update(only=only), {"before": 12000, "after": 9000})[1]
st = m["game_mode_on"]()
assert st["services"] == ["wuauserv", "DoSvc"] and st["power"] == "a1841308-3541-4fab-bc81-f71556f20b4a"
assert PW["cur"] == "381b4222-f694-41f0-9685-ff5bb260df2e" and st["freed_mb"] == 3000 and "chrome.exe" in TR["only"]
assert "WSearch" in calls[0] and m["gm_state_load"]()["services"] == ["wuauserv", "DoSvc"]   # guardado en disco
m["game_mode_off"]()                                                # sin pasarle nada: lee lo guardado
assert "Start-Service" in calls[-1] and "'wuauserv','DoSvc'" in calls[-1] and PW["cur"] == "a1841308-3541-4fab-bc81-f71556f20b4a"
assert m["gm_state_load"]() is None
TR.clear(); m["game_mode_on"](trim=False); assert not TR                # midiendo: no se toca la RAM
m["game_mode_off"]()
PW["cur"] = "381b4222-f694-41f0-9685-ff5bb260df2e"; st2 = m["game_mode_on"](trim=False); assert st2["power"] is None
m["game_mode_off"]()
G["is_admin"] = lambda: False; calls.clear(); st3 = m["game_mode_on"](trim=False); assert st3["services"] == [] and not calls
m["game_mode_off"]()
# ajustes de Windows para juegos (registro simulado)
store = {}
W = types.ModuleType("winreg"); W.HKEY_CURRENT_USER = "HKCU"; W.KEY_SET_VALUE = 0; W.REG_SZ = 1; W.REG_DWORD = 4
class K:
    def __init__(s, p): s.p = p
    def __enter__(s): return s
    def __exit__(s, *a): return False
def OpenKey(h, p, *a):
    if p not in store: raise OSError()
    return K(p)
def CreateKeyEx(h, p, *a): store.setdefault(p, {}); return K(p)
def QueryValueEx(k, n):
    if n not in store[k.p]: raise OSError()
    return store[k.p][n], 1
def SetValueEx(k, n, r, t, v): store[k.p][n] = v
def DeleteValue(k, n): del store[k.p][n]
for f in (OpenKey, CreateKeyEx, QueryValueEx, SetValueEx, DeleteValue): setattr(W, f.__name__, f)
sys.modules["winreg"] = W
sys.getwindowsversion = lambda: types.SimpleNamespace(build=26100)
store[r"Software\Microsoft\Windows\CurrentVersion\GameDVR"] = {"HistoricalCaptureEnabled": 1}
store[r"Software\Microsoft\DirectX\UserGpuPreferences"] = {"DirectXUserGlobalSettings": "VRROptimizeEnable=0;"}
chk = {k: ok for k, n, ok, d in m["game_settings_check"]()}
assert chk == {"gamemode": True, "bgrec": False, "winopt": False}, chk
m["game_settings_fix"](["bgrec", "winopt"])
assert store[r"Software\Microsoft\Windows\CurrentVersion\GameDVR"]["HistoricalCaptureEnabled"] == 0
assert store[r"Software\Microsoft\DirectX\UserGpuPreferences"]["DirectXUserGlobalSettings"] == "VRROptimizeEnable=0;SwapEffectUpgradeEnable=1;"
assert all(ok for k, n, ok, d in m["game_settings_check"]())
assert m["game_settings_undo"]() == 2
assert store[r"Software\Microsoft\Windows\CurrentVersion\GameDVR"]["HistoricalCaptureEnabled"] == 1
assert store[r"Software\Microsoft\DirectX\UserGpuPreferences"]["DirectXUserGlobalSettings"] == "VRROptimizeEnable=0;"
sys.getwindowsversion = lambda: types.SimpleNamespace(build=19045)       # Windows 10: sin 'optimizaciones en ventana'
assert "winopt" not in {k for k, n, ok, d in m["game_settings_check"]()}
print("OK t_1350")
