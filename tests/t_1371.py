import runpy, os, tempfile, sys
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
G = m["PresentMonCapture"].start.__globals__; G["DATA_ROOT"] = tempfile.mkdtemp()
for old in ("", "1"):
    os.environ["OLDPM"] = old
    c = m["PresentMonCapture"]("/tmp/fakepm.sh")
    ok = c.start()
    assert ok and c.proc.poll() is None, (old, c.error)
    args = c.proc.args
    assert ("--set_circular_buffer_size" in args) == (old == ""), args
    import time; time.sleep(0.3)
    assert c.lost_events() == 1649
    c.proc.kill(); c._close_log()
print("OK t_1371")
