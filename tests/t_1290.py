import runpy, os, tempfile, json, hashlib, shutil
SRC = os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw")
m = runpy.run_path(SRC, run_name="x")
G = m["update_apply"].__globals__
src = open(SRC, "rb").read()
cur = G["VERSION"]
def with_ver(v): return src.replace(('VERSION = "%s"' % cur).encode(), ('VERSION = "%s"' % v).encode(), 1)
ck = m["update_check_source"]
assert ck(src) == (cur, None)
assert ck(b"print(1)")[1] == "no es este programa"
assert "dañado" in ck(src[:len(src) // 2])[1]                      # descarga cortada a la mitad
assert ck(b"\xff\xfe\x00")[1].startswith("el archivo no es texto")
vt = m["version_tuple"]; assert vt("v1.29.0") > vt("1.28.4") > vt("1.9.9")
# Descargas: elige la más nueva y solo si es más nueva que la actual
dl = tempfile.mkdtemp()
open(os.path.join(dl, "diagnostico_bios.pyw"), "wb").write(with_ver("1.0.0"))
open(os.path.join(dl, "diagnostico_bios (2).pyw"), "wb").write(with_ver("9.1.0"))
open(os.path.join(dl, "diagnostico_bios (3).pyw"), "wb").write(with_ver("9.0.5"))
open(os.path.join(dl, "diagnostico_bios (4).pyw"), "wb").write(with_ver("99.0.0")[:5000])   # dañado
open(os.path.join(dl, "otro.pyw"), "wb").write(with_ver("50.0.0"))
p, v = m["update_find_local"](dl, cur)
assert v == "9.1.0" and p.endswith("(2).pyw"), (p, v)
assert m["update_find_local"](dl, "99.0.0") == (None, None)
# GitHub (simulado)
rel = {"tag_name": "v9.2.0", "body": "cambios", "assets": [{"name": "diagnostico_bios.pyw", "browser_download_url": "https://x/a",
       "digest": "sha256:" + hashlib.sha256(with_ver("9.2.0")).hexdigest()}]}
info = m["update_check_online"]("u/r", http_get=lambda u: json.dumps(rel).encode())
assert info["version"] == "9.2.0" and info["sha256"] and info["url"] == "https://x/a"
assert m["update_check_online"]("") is None
assert m["update_download"](info, http_get=lambda u: with_ver("9.2.0")) == with_ver("9.2.0")
for bad, msg in ((with_ver("9.2.0") + b"#", "no coincide"), ):
    try: m["update_download"](info, http_get=lambda u: bad); raise SystemExit("no detectó")
    except OSError as e: assert msg in str(e)
info2 = dict(info, sha256=None)
try: m["update_download"](info2, http_get=lambda u: with_ver("9.3.0")); raise SystemExit("no detectó versión cambiada")
except OSError as e: assert "no es la anunciada" in str(e)
# aplicar: respaldo, reemplazo, versiones guardadas, tope de 10, no permite bajar de versión sin pedirlo
G["DATA_ROOT"] = tempfile.mkdtemp()
app = tempfile.mkdtemp(); tgt = os.path.join(app, "diagnostico_bios.pyw"); open(tgt, "wb").write(src)
assert m["update_apply"](with_ver("9.1.0"), target=tgt) == "9.1.0"
assert open(tgt, "rb").read() == with_ver("9.1.0")
vl = dict(m["versions_list"]()); assert set(vl) == {cur, "9.1.0"} and open(vl[cur], "rb").read() == src
try: m["update_apply"](with_ver("1.0.0"), target=tgt); raise SystemExit("bajó de versión")
except OSError as e: assert "no es más nueva" in str(e)
try: m["update_apply"](src[:3000], target=tgt); raise SystemExit("instaló un archivo dañado")
except OSError: pass
assert open(tgt, "rb").read() == with_ver("9.1.0")                 # quedó como estaba
for i in range(12):
    G["VERSION"] = "9.%d.0" % (i + 1)
    m["update_apply"](with_ver("9.%d.0" % (i + 2)), target=tgt)
assert len(m["versions_list"]()) == 10 and m["versions_list"]()[0][0] == "9.13.0"
assert m["update_apply"](with_ver("9.5.0"), target=tgt, allow_older=True) == "9.5.0"   # volver atrás
assert not [n for n in os.listdir(app) if n.endswith(".nuevo")]
print("OK t_1290")
