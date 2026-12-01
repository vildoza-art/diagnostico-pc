from importlib.machinery import SourceFileLoader
d=SourceFileLoader("d","diagnostico_bios.pyw").load_module()
r=(0,0,1920,1080); w,h,m=300,28,16
assert d.hud_geometry(r,w,h,"Arriba a la derecha",m)==(1920-300-16,16)
assert d.hud_geometry(r,w,h,"Arriba a la izquierda",m)==(16,16)
assert d.hud_geometry(r,w,h,"Abajo a la derecha",m)==(1920-300-16,1080-28-16)
assert d.hud_geometry(r,w,h,"Abajo a la izquierda",m)==(16,1080-28-16)
assert d.hud_geometry((1920,0,3840,1080),w,h,"basura",m)==(3840-300-16,16)   # valor raro -> por defecto
assert d.SETTINGS_KEYS["hud_mode"]==d.HUD_MODES[0]
print("OK t_1150")
