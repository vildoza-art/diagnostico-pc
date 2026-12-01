import runpy, os, types, xml.dom.minidom
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
x = m["autostart_xml"](r"PC\Vildoza", r"C:\Python315\pythonw.exe", '"C:\\Diag & Co\\diagnostico_bios.pyw" --inicio', r"C:\Diag & Co")
dom = xml.dom.minidom.parseString(x.replace('encoding="UTF-16"', 'encoding="UTF-8"').encode("utf-8"))
g = lambda t: dom.getElementsByTagName(t)[0].firstChild.data
assert g("ExecutionTimeLimit") == "PT0S" and g("DisallowStartIfOnBatteries") == "false" and g("StopIfGoingOnBatteries") == "false"
assert g("RunLevel") == "HighestAvailable" and g("Delay") == "PT30S" and g("LogonType") == "InteractiveToken"
assert g("Command") == r"C:\Python315\pythonw.exe" and g("Arguments").endswith("--inicio") and "&" in g("WorkingDirectory")
assert g("MultipleInstancesPolicy") == "IgnoreNew"
assert m["autostart_exists"]() is False and m["autostart_enable"]()[0] is False     # fuera de Windows no hace nada
exe, args, wd = m["autostart_command"]()
assert args.endswith(" --inicio") and args.startswith('"')
print("OK t_1250")
