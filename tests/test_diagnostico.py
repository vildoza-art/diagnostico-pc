"""Pruebas automáticas de las partes de Diagnóstico de PC y juegos que no dependen del hardware.

Correr con pytest
(desde la carpeta del repositorio: python -m pytest tests/test_diagnostico.py -q).
"""
import importlib.machinery
import importlib.util
import json
import os
import sys

import pytest

PROGRAMA = os.environ.get("PROGRAMA") or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "diagnostico_bios.pyw")


@pytest.fixture(scope="module")
def app():
    sys.argv = ["diag"]
    loader = importlib.machinery.SourceFileLoader("diag", PROGRAMA)   # .pyw no se reconoce solo
    spec = importlib.util.spec_from_file_location("diag", PROGRAMA, loader=loader)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def carpeta_ajustes(app, tmp_path, monkeypatch):
    ruta = tmp_path / "ajustes.json"
    monkeypatch.setattr(app, "settings_path", lambda: str(ruta))
    monkeypatch.setattr(app, "LOG_PATH", str(tmp_path / "error_log.txt"))
    yield ruta


# ---------- Datos de prueba con nombre ----------
FPS_MIN, FPS_MAX = 20, 1000
PUERTO_VALIDO = "8080"
PUERTO_PRIVILEGIADO = "80"
CO_VALIDO = "-10 -5 -15, -5 -15 -10"
CO_FUERA_DE_RANGO = "-70 -5"
CO_CON_DECIMAL = "-10.5 -5"
TEXTO_CON_CONTROL = "bf6\x00.exe\x07"
TEXTO_LIMPIO = "bf6.exe"
EXE_CON_CARPETA = r"C:\Juegos\bf6.exe"
USUARIO = "sebastian"
EQUIPO = "PC-SEBA"
IP_PRIVADA = "192.168.5.234"
IP_PERMITIDA = "1.1.1.1"
VERSION_TIPO_IP = "1.62.300.4"


# ---------- Campos de entrada (regla 24) ----------
class TestCampos:
    def test_removes_control_chars_when_cleaning_single_line_field(self, app):
        assert app.campo_limpiar("juego", TEXTO_CON_CONTROL) == TEXTO_LIMPIO

    def test_replaces_newlines_with_space_in_single_line_field(self, app):
        assert "\n" not in app.campo_limpiar("juego", "bf6\n.exe")

    def test_keeps_newlines_in_long_text_field(self, app):
        assert app.campo_limpiar("reporte", "linea1\r\nlinea2") == "linea1\nlinea2"

    def test_truncates_to_table_length_when_pasting_long_text(self, app):
        largo = app.CAMPOS["juego"]["largo"]
        assert len(app.campo_limpiar("juego", "x" * (largo * 3))) == largo

    def test_truncates_long_text_at_safety_limit_without_rejecting(self, app):
        texto = "a" * (app.TEXTO_LARGO_MAX + 500)
        assert len(app.campo_limpiar("reporte", texto)) == app.TEXTO_LARGO_MAX

    @pytest.mark.parametrize("valor", [None, 123, "", "   "])
    def test_never_raises_when_value_is_odd(self, app, valor):
        app.campo_limpiar("fps", valor)
        app.campo_error("fps", valor)

    @pytest.mark.parametrize("valor", [str(FPS_MIN - 1), str(FPS_MAX + 1), "abc", "-5"])
    def test_returns_error_message_when_fps_is_invalid(self, app, valor):
        assert app.campo_error("fps", valor) != ""

    @pytest.mark.parametrize("valor", [str(FPS_MIN), str(FPS_MAX), "144"])
    def test_returns_no_error_when_fps_is_in_range(self, app, valor):
        assert app.campo_error("fps", valor) == ""

    def test_accepts_auto_label_in_auto_field(self, app):
        assert app.campo_error("fps", app.TARGET_AUTO_LABEL) == ""

    def test_rejects_port_below_1024(self, app):
        assert app.campo_error("puerto", PUERTO_PRIVILEGIADO) != ""

    def test_rejects_exe_with_folder(self, app):
        assert app.campo_error("juego", EXE_CON_CARPETA) != ""

    def test_accepts_valid_curve_optimizer_values(self, app):
        assert app.campo_error("co", CO_VALIDO) == ""

    @pytest.mark.parametrize("valor", [CO_FUERA_DE_RANGO, CO_CON_DECIMAL])
    def test_rejects_invalid_curve_optimizer_values(self, app, valor):
        assert app.campo_error("co", valor) != ""

    def test_keeps_previous_value_when_new_value_is_invalid(self, app):
        assert app.campo_valor("puerto", PUERTO_PRIVILEGIADO, PUERTO_VALIDO) == PUERTO_VALIDO


# ---------- Ajustes: guardado atómico y recuperación ----------
class TestAjustes:
    def test_returns_defaults_when_settings_file_is_missing(self, app, carpeta_ajustes):
        assert app.load_settings() == app.SETTINGS_KEYS

    def test_persists_value_when_saved_and_loaded(self, app, carpeta_ajustes):
        st = dict(app.SETTINGS_KEYS, days=30)
        app.save_settings(st)
        assert app.load_settings()["days"] == 30

    def test_uses_backup_when_main_file_is_corrupt(self, app, carpeta_ajustes):
        app.save_settings(dict(app.SETTINGS_KEYS, days=30))
        app.save_settings(dict(app.SETTINGS_KEYS, days=45))        # el anterior (30) queda en .bak
        carpeta_ajustes.write_text("{roto", encoding="utf-8")
        assert app.load_settings()["days"] == 30

    def test_returns_defaults_when_main_and_backup_are_corrupt(self, app, carpeta_ajustes):
        carpeta_ajustes.write_text("{roto", encoding="utf-8")
        (carpeta_ajustes.parent / "ajustes.json.bak").write_text("[]", encoding="utf-8")
        assert app.load_settings() == app.SETTINGS_KEYS

    def test_resets_out_of_range_number_when_loading(self, app, carpeta_ajustes):
        carpeta_ajustes.write_text(json.dumps({"days": 9999}), encoding="utf-8")
        assert app.load_settings()["days"] == app.SETTINGS_KEYS["days"]

    def test_ignores_value_of_wrong_type_when_loading(self, app, carpeta_ajustes):
        carpeta_ajustes.write_text(json.dumps({"tray": "si"}), encoding="utf-8")
        assert app.load_settings()["tray"] == app.SETTINGS_KEYS["tray"]

    def test_leaves_no_temp_file_after_atomic_write(self, app, tmp_path):
        destino = tmp_path / "x.txt"
        app.atomic_write_text(str(destino), "hola")
        assert [p.name for p in tmp_path.iterdir()] == ["x.txt"]


# ---------- Reporte de errores: no filtra datos personales ----------
class TestReporte:
    def test_hides_username_in_user_folder_path(self, app):
        out = app.sanitize_report(r"C:\Users\%s\Desktop" % USUARIO, user=USUARIO, host=EQUIPO)
        assert USUARIO not in out

    def test_hides_computer_name(self, app):
        assert EQUIPO not in app.sanitize_report("equipo " + EQUIPO, user=USUARIO, host=EQUIPO)

    def test_hides_email(self, app):
        assert "@" not in app.sanitize_report("mail fulano@gmail.com", user=USUARIO, host=EQUIPO)

    def test_hides_private_ip(self, app):
        assert IP_PRIVADA not in app.sanitize_report("pc " + IP_PRIVADA, user=USUARIO, host=EQUIPO)

    def test_keeps_public_dns_ip(self, app):
        assert IP_PERMITIDA in app.sanitize_report("ping " + IP_PERMITIDA, user=USUARIO, host=EQUIPO)

    def test_keeps_version_numbers_that_look_like_ip(self, app):
        assert VERSION_TIPO_IP in app.sanitize_report("v" + VERSION_TIPO_IP, user=USUARIO, host=EQUIPO)

    def test_never_raises_when_text_is_none(self, app):
        assert app.sanitize_report(None, user=USUARIO, host=EQUIPO) == ""


# ---------- Cálculos ----------
def test_returns_none_eta_when_progress_is_too_small(app):
    assert app.eta_seconds(done=1, total=1000, t0=0, now=10) is None


def test_returns_proportional_eta_when_progress_is_half(app):
    assert app.eta_seconds(done=50, total=100, t0=0, now=10) == pytest.approx(10)


def test_returns_none_percentile_when_list_is_empty(app):
    assert app._pct([], 99) is None


def test_ignores_none_values_when_computing_percentile(app):
    assert app._pct([None, 5, None], 50) == 5


# ---------- Autoría (regla 23) ----------
def test_has_fixed_program_id_with_expected_format(app):
    import re
    assert re.fullmatch(r"SV-[A-Z0-9]{6}", app.PROGRAM_ID)


def test_has_credit_without_at_sign(app):
    assert app.CREDITO == "By: Vildoza-art"


# ---- 1.62.8: panel para tablet sin HWiNFO ----

def test_lhm_lecturas_usa_la_placa_dedicada(app):
    snap = {
        ("Cpu", "AMD Ryzen 5 9600X", "Temperature", "Core (Tctl/Tdie)"): 61.0,
        ("Cpu", "AMD Ryzen 5 9600X", "Temperature", "CCD1 (Tdie)"): 58.0,
        ("Cpu", "AMD Ryzen 5 9600X", "Power", "Package"): 88.0,
        ("Cpu", "AMD Ryzen 5 9600X", "Clock", "Core #1"): 5400.0,
        ("Cpu", "AMD Ryzen 5 9600X", "Clock", "Core #1 (Effective)"): 3000.0,
        ("GpuAmd", "AMD Radeon(TM) Graphics", "Temperature", "GPU Core"): 45.0,
        ("GpuAmd", "AMD Radeon(TM) Graphics", "Load", "GPU Core"): 99.0,
        ("GpuAmd", "AMD Radeon RX 9070 XT", "Temperature", "GPU Core"): 62.0,
        ("GpuAmd", "AMD Radeon RX 9070 XT", "Temperature", "GPU Hot Spot"): 80.0,
        ("GpuAmd", "AMD Radeon RX 9070 XT", "Load", "GPU Core"): 97.0,
        ("GpuAmd", "AMD Radeon RX 9070 XT", "Clock", "GPU Core"): 2970.0,
        ("GpuAmd", "AMD Radeon RX 9070 XT", "Power", "GPU Package"): 290.0,
        ("GpuAmd", "AMD Radeon RX 9070 XT", "SmallData", "D3D Dedicated Memory Used"): 9830.0,
    }
    r = app.panel_resumir(app.lhm_lecturas(snap))
    assert r["cpu_temp"] == 61.0 and r["cpu_w"] == 88.0 and r["cpu_ghz"] == 5.4
    assert r["gpu_temp"] == 62.0 and r["gpu_hot"] == 80.0 and r["gpu_uso"] == 97.0 and r["gpu_w"] == 290.0
    assert r["vram_gb"] == 9.6 and r["gpu_ghz"] == 2.97
    assert "RX 9070 XT" in r["gpu_nombre"] and "9600X" in r["cpu_nombre"]


def test_panel_fps_calc_elige_el_juego(app):
    ahora = 100.0
    c = {"bf6.exe": [(ahora - 1.0 + i / 165.0, 6.06) for i in range(165)],
         "chrome.exe": [(ahora - 1.0 + i / 60.0, 16.7) for i in range(60)],
         "otro.exe": [(ahora - 1.0 + i / 30.0, 33.3) for i in range(30)]}
    c["bf6.exe"] += [(ahora - 5.0, 20.0)] * 3                       # tirones viejas: bajan el 1 % low
    r = app.panel_fps_calc(c, ahora)
    assert r["fps_app"] == "bf6" and 160 <= r["fps"] <= 170 and r["fps_low"] == 50.0 and r["frametime"] == 6.1
    assert app.panel_fps_calc(c, ahora, fg="otro.exe")["fps_app"] == "otro"   # el de adelante gana
    assert app.panel_fps_calc(c, ahora + 30) == {}                  # nada reciente


def test_panel_fps_lee_la_salida_de_presentmon(app, tmp_path, monkeypatch):
    monkeypatch.setattr(app, "panel_es_juego", lambda exe, pid=0, fg=None: exe == "juego.exe" and pid == "1")
    falso = tmp_path / "pm.py"
    falso.write_text(
        "import sys, time\n"
        "print('Application,ProcessID,MsBetweenPresents', flush=True)\n"
        "for i in range(600):\n"
        "    print('juego.exe,1,6.0', flush=True)\n"
        "    print('explorer.exe,2,16.0', flush=True)\n"
        "    time.sleep(0.002)\n"
        "time.sleep(30)\n")
    import subprocess as sp
    f = app.PanelFps(sys.executable)
    orig = sp.Popen

    def popen(args, **kw):
        return orig([sys.executable, str(falso)], **kw)
    app.subprocess.Popen = popen
    try:
        assert f.start()
        import time as t_
        t_.sleep(2.0)
        r = f.leer()
        assert r["fps_app"] == "juego" and 150 <= r["fps"] <= 175
    finally:
        app.subprocess.Popen = orig
        f.stop()
    assert not f.vivo() and f.cuadros == {}


def test_panel_sin_hwinfo_ni_sensores_explica(app, monkeypatch):
    m = app.PanelMetricas()
    monkeypatch.setattr(m.propias, "leer", lambda solo_fps=False: {})
    m.propias.lhm_error = "falta HardwareMonitor"
    h = m._propias({"ok": False, "motivo": "HWiNFO no está compartiendo datos"})
    assert h["ok"] is False and "driver de sensores" in h["motivo"] and "HardwareMonitor" in h["motivo"]
    monkeypatch.setattr(m.propias, "leer", lambda solo_fps=False: {"gpu_temp": 60.0, "fps": 144.0})
    h = m._propias({"ok": False})
    assert h["ok"] and h["fuente"] == "LibreHardwareMonitor" and "aviso_cpu" in h
    m.cerrar()


def test_panel_fuentes_se_cierran_solas(app, monkeypatch):
    monkeypatch.setattr(app, "PANEL_FUENTE_IDLE_S", 0.6)
    p = app.PanelFuentesPropias()
    cerrados = []
    monkeypatch.setattr(p, "_abrir_lhm", lambda: None)
    monkeypatch.setattr(p, "_abrir_pm", lambda: None)
    monkeypatch.setattr(p, "_cerrar", lambda: cerrados.append(1))
    p.leer()
    import time as t_
    t_.sleep(1.5)
    assert cerrados == [1] and p._timer is None


# ---- 1.62.9: el panel muestra FPS solo de juegos ----

def test_panel_ruta_de_juego(app):
    for ruta in (r"C:\Program Files (x86)\Steam\steamapps\common\Phantom Blade Zero\PBZ.exe",
                 r"E:\SteamLibrary\steamapps\common\Overwatch\Overwatch.exe",
                 r"C:\Users\fuden\Games\Longshot\stable\v3.2.0\longshot.exe",
                 r"E:\juegos\algo\juego.exe", r"C:\Program Files\EA Games\Battlefield 6\bf6.exe"):
        assert app.PANEL_GAME_PATH_RE.search(ruta), ruta
    for ruta in (r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
                 r"C:\Users\fuden\Desktop\winbox64.exe", r"C:\Program Files\Mozilla Firefox\firefox.exe"):
        assert not app.PANEL_GAME_PATH_RE.search(ruta), ruta


def test_panel_es_juego_lista_negra_y_pantalla_completa(app, monkeypatch):
    monkeypatch.setattr(app, "_PANEL_JUEGO_RUTA", {})
    monkeypatch.setattr(app, "_proc_path", lambda pid: "")
    monkeypatch.setattr(app, "_pid_por_nombre", lambda exe: 0)
    for exe in ("brave.exe", "winbox64.exe", "chrome.exe", "Discord.exe", "claude.exe"):
        assert not app.panel_es_juego(exe, fg=(exe, True)), exe        # nunca, aunque esté en pantalla completa
    assert app.panel_es_juego("sacredfire.exe", fg=("sacredfire.exe", True))   # juego fuera de carpeta de juegos
    assert not app.panel_es_juego("sacredfire.exe", fg=("sacredfire.exe", False))
    monkeypatch.setattr(app, "_proc_path", lambda pid: r"D:\SteamLibrary\steamapps\common\X\x.exe" if pid else "")
    assert app.panel_es_juego("x.exe", pid=5, fg=("", False))          # instalado en Steam: aunque esté atrás


def test_panel_fps_solo_juegos(app):
    ahora = 50.0
    c = {"brave.exe": [(ahora - 1 + i / 144, 6.9) for i in range(144)],
         "PBZ.exe": [(ahora - 1 + i / 58, 17.2) for i in range(58)]}
    juego = lambda a: a == "PBZ.exe"
    r = app.panel_fps_calc(c, ahora, fg="brave.exe", es_juego=juego)
    assert r["fps_exe"] == "PBZ.exe" and 55 <= r["fps"] <= 60
    assert app.panel_fps_calc({"brave.exe": c["brave.exe"]}, ahora, es_juego=juego) == {}


def test_panel_resumir_hwinfo_solo_juegos(app):
    lect = [("PresentMon [brave.exe]", "other", "Framerate", "FPS", 144.0),
            ("PresentMon [winbox64.exe]", "other", "Framerate", "FPS", 60.0),
            ("PresentMon [PBZ.exe]", "other", "Framerate", "FPS", 58.0)]
    r = app.panel_resumir(lect, es_juego=lambda a: a == "PBZ.exe")
    assert r.get("fps_exe") == "PBZ.exe" and r["fps"] == 58.0
    r = app.panel_resumir(lect[:2], es_juego=lambda a: a == "PBZ.exe")
    assert "fps" not in r


# ---- 1.63.0: VRAM usada / total en el panel ----

def test_panel_vram_total_y_porcentaje(app, monkeypatch):
    monkeypatch.setattr(app, "gpu_vram_total_mb", lambda: 16304)
    m = app.PanelMetricas()
    h = {"vram_gb": 9.3}
    m._vram_uso(h)
    assert h["vram_total_gb"] == 15.9 and h["vram_pct"] == 58
    h2 = {}
    m._vram_uso(h2)
    assert "vram_pct" not in h2                       # sin dato de uso no inventa nada
    monkeypatch.setattr(app, "gpu_vram_total_mb", lambda: None)
    m2 = app.PanelMetricas()
    h3 = {"vram_gb": 4.0}
    m2._vram_uso(h3)
    assert "vram_pct" not in h3 and h3["vram_gb"] == 4.0
    m.cerrar(); m2.cerrar()
