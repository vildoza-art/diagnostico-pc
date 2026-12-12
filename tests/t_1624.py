# 1.62.4: descarga verificada del instalador de PawnIO
import os, json, hashlib, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
d.DATA_ROOT = tempfile.mkdtemp()
data = b"MZ" + b"x" * 1000
def mk(digest, sig):
    rel = {"tag_name": "2.2.0", "assets": [{"name": "PawnIO_setup.exe", "size": len(data),
            "digest": digest, "browser_download_url": "https://github.com/namazso/PawnIO.Setup/x"}]}
    get = lambda u, timeout=60: json.dumps(rel).encode() if u == d.PAWNIO_API else data
    return d.download_pawnio(lambda m: None, http_get=get, verify_signature=lambda p: sig)
good = "sha256:" + hashlib.sha256(data).hexdigest()
p, e = mk(good, ("Valid", "CN=namazso"))
assert p and os.path.exists(p) and not e, e
p, e = mk("sha256:" + "0" * 64, ("Valid", "x"))
assert p is None and "huella" in e, e
p, e = mk(good, ("NotSigned", ""))
assert p is None and "firma" in e, e
print("OK t_1624")
