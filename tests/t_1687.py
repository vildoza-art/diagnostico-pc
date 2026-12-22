# 1.68.7: juegos jugados aunque no se midieran (Steam, Epic, lista de juegos de Windows + Prefetch)
import os, json, time, tempfile, importlib.machinery, importlib.util
_ld = importlib.machinery.SourceFileLoader("diag", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagnostico_bios.pyw"))
_sp = importlib.util.spec_from_loader("diag", _ld); d = importlib.util.module_from_spec(_sp); _ld.exec_module(d)
ep = tempfile.mkdtemp()
json.dump({"DisplayName": "Fortnite", "InstallLocation": r"C:\Epic Games\Fortnite",
           "LaunchExecutable": r"FortniteGame\Binaries\Win64\FortniteLauncher.exe"}, open(os.path.join(ep, "a.item"), "w"))
gcs = [r"E:\juegos\Crash\CrashBandicootNSaneTrilogy.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
       r"D:\SteamLibrary\steamapps\common\Overwatch\Overwatch.exe", r"C:\Windows\System32\notepad.exe",
       r"E:\juegos\Zelda\bin\cemu.exe"]
k = d.juegos_conocidos(gcs=gcs, epic_dir=ep)
assert k.get("crashbandicootnsanetrilogy.exe") == "Crash" and k.get("overwatch.exe") == "Overwatch", k
assert k.get("fortnitelauncher.exe") == "Fortnite" and "chrome.exe" not in k and "notepad.exe" not in k, k
ahora = 1_800_000_000
steam = [{"appid": "1", "name": "eFootball™", "dir": "eFootball", "last": ahora - 3600, "mins": 600,
          "exes": ["efootball.exe"], "running": False},
         {"appid": "2", "name": "Juego viejo", "dir": "viejo", "last": ahora - 90 * 86400, "mins": 5, "exes": [], "running": False}]
runs = {"crashbandicootnsanetrilogy.exe": ahora - 7200, "efootball.exe": ahora - 3500, "overwatch.exe": ahora - 40 * 86400,
        "bf6.exe": ahora - 60}
r = d.juegos_recientes(medidos=["bf6.exe"], steam=steam, conocidos=k, runs=runs, ahora=ahora)
nombres = [x["name"] for x in r]
assert nombres == ["Battlefield 6", "eFootball™", "Crash"], nombres          # viejo (>30 días) y Overwatch (40 días) no; eFootball una vez
assert r[1]["src"] == "Steam" and r[2]["src"] == "Windows"
print("OK t_1687")
