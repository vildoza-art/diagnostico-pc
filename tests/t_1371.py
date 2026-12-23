import runpy, os, tempfile, sys
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
G = m["PresentMonCapture"].start.__globals__; G["DATA_ROOT"] = tempfile.mkdtemp()
open(G["DATA_ROOT"] + "/pm.sh", "w").write('''#!/bin/sh
for a in "$@"; do [ "$a" = "--set_circular_buffer_size" ] && [ -n "$OLDPM" ] && { echo "error: unrecognized option" >&2; exit 1; }; done
echo "warning: 1649 overflowed present events detected." >&2
sleep 30
'''); os.chmod(G["DATA_ROOT"] + "/pm.sh", 0o755)
for old in ("", "1"):
    os.environ["OLDPM"] = old
    c = m["PresentMonCapture"](G["DATA_ROOT"] + "/pm.sh")
    ok = c.start()
    assert ok and c.proc.poll() is None, (old, c.error)
    args = c.proc.args
    assert ("--set_circular_buffer_size" in args) == (old == ""), args
    import time; time.sleep(0.3)
    assert c.lost_events() == 1649
    c.proc.kill(); c._close_log()
print("OK t_1371")
