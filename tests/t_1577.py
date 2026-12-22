import runpy, os
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
L = m["disk_level"]
assert L(122, 930) == "ok"            # 13 % de un disco grande: bien (antes el panel decía "Poco")
assert L(29, 250) == "warn" and L(80, 930) == "warn" and L(25, 930) == "warn"   # < 30 GB, < 10 %, < 5 %
assert L(10, 930) == "warn" and L(20, 400) == "warn" and L(4, 100) == "bad"
assert L(60, 200) == "ok"
print("OK t_1577")
