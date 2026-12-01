import runpy, os, time, tempfile, types, sys
m = runpy.run_path(os.path.join(os.path.dirname(__file__), "..", "diagnostico_bios.pyw"), run_name="x")
vdf = '''"UserLocalConfigStore"
{
	"Software"
	{
		"Valve"
		{
			"Steam"
			{
				"apps"
				{
					"1665460"
					{
						"LastPlayed"		"1795912700"
						"Playtime"		"75000"
						"cloud"
						{
							"last_sync_state"		"synchronized"
						}
					}
					"1790600"
					{
						"LastPlayed"		"1795000000"
						"Playtime2wks"		"300"
						"Playtime"		"6000"
					}
					"228980"
					{
						"LastPlayed"		"1795999999"
					}
				}
				"apptickets" { "1665460" "abc" }
			}
		}
	}
}'''
a = m["vdf_apps"](vdf)
assert a["1665460"] == {"last": 1795912700, "mins": 75000} and a["1790600"]["mins"] == 6000 and a["228980"] == {"last": 1795999999}, a
assert "apptickets" not in a
# steam_recent con un Steam falso
root = tempfile.mkdtemp()
os.makedirs(os.path.join(root, "userdata", "123", "config")); os.makedirs(os.path.join(root, "steamapps"))
open(os.path.join(root, "userdata", "123", "config", "localconfig.vdf"), "w").write(vdf)
open(os.path.join(root, "steamapps", "appmanifest_1665460.acf"), "w").write('"AppState"\n{\n "appid" "1665460"\n "name" "eFootball™"\n "installdir" "eFootball"\n}')
open(os.path.join(root, "steamapps", "appmanifest_1790600.acf"), "w").write('"AppState"\n{\n "name" "DRAGON BALL: Sparking! ZERO"\n "installdir" "DRAGON BALL Sparking! ZERO"\n}')
open(os.path.join(root, "steamapps", "appmanifest_228980.acf"), "w").write('"AppState"\n{\n "name" "Steamworks Common Redistributables"\n}')
G = m["steam_recent"].__globals__
G["steam_root"] = lambda: root; G["steam_running_appid"] = lambda: "1790600"
r = m["steam_recent"]()
assert [x["name"] for x in r] == ["eFootball™", "DRAGON BALL: Sparking! ZERO"], r
assert r[0]["mins"] == 75000 and r[1]["running"] and not r[0]["running"]
assert m["steam_recent"]() == r                                  # segunda vez: de la memoria
assert m["steam_matches_session"](r[0], "eFootball.exe") and m["steam_matches_session"](r[1], "SparkingZERO-Win64-Shipping.exe")
assert not m["steam_matches_session"](r[0], "BF6.exe")
now = 1795912700 + 7200
assert m["ago_text"](1795912700, now) in ("hace 2 h", "ayer") and m["ago_text"](now - 300, now) == "hace 5 min"
assert m["steam_recent"].__globals__["IS_WINDOWS"] in (True, False)
print("OK t_1410")
