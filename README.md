# Diagnóstico de PC y juegos

<p align="center"><img src="docs/promo.gif" width="300" alt="Video corto: el programa mide una partida y dice qué causó cada traba"></p>

<p align="center"><a href="../../releases/latest"><b>⬇ Descargar gratis (última versión)</b></a> · <a href="https://vildoza-art.github.io/diagnostico-pc/">Página del programa</a> · <a href="docs/promo.mp4">Video con sonido</a></p>

Programa para Windows 10 y 11 que mide el rendimiento de los juegos (FPS, caídas y tirones, y qué los causa), revisa la estabilidad de la PC (errores de hardware, reinicios, RAM) y trae un PC Manager con limpieza, programas de inicio, "Refrescar PC" y test de red para jugar online.

También tiene un **panel para tablet**: activalo en *Opciones avanzadas → Panel para tablet* y mirá temperaturas, FPS, VRAM y más en vivo desde el navegador de una tablet o celular de tu casa (anda hasta en Android 4.4).

## Cómo instalarlo

1. Entrá a **[Releases](../../releases/latest)** y bajá `Instalar_DiagnosticoPC_vX.Y.Z.exe`.
2. Abrilo. Si Windows muestra "Windows protegió tu PC", tocá **Más información → Ejecutar de todas formas** (el programa no tiene firma digital paga).
3. Siguiente, siguiente, listo. **No hace falta tener Python**: el instalador trae todo lo necesario.

Las versiones nuevas se instalan solas desde el propio programa: cuando hay una, aparece el aviso en el panel de la bandeja (al lado del reloj).

## Qué necesita

- Windows 10 (versión 1809 o más nueva) u 11, de 64 bits.
- Abrirlo como **administrador** para medir todo (cuadros del juego, conexión de la partida, eventos de hardware).
- Para temperaturas y voltajes: [HWiNFO](https://www.hwinfo.com/) abierto con "Shared Memory Support", o lo que el programa instala solo (LibreHardwareMonitor).
- Probado a fondo en una PC AMD (Ryzen + Radeon). En PCs con Intel, placas NVIDIA o notebooks debería andar, pero todavía no está probado: si algo no anda bien, reportalo.

## Si algo falla

En el programa, abajo a la derecha: **Reportar un problema**.

1. Contá qué pasó.
2. Revisá lo que se va a mandar: el programa le saca tu nombre de usuario, el nombre de la PC, direcciones IP y mails. No se envía nada solo.
3. **Mandar por mail** (elegís Gmail u Outlook en el navegador y se abre el mail ya escrito), **Abrir en GitHub** (necesitás una cuenta gratis) o **Copiar** para pegarlo en un mail.

Contacto: **diagnosticopc.soporte@gmail.com**

Los reportes quedan en la sección [Issues](../../issues).

## Licencia

Uso libre y gratis, en todas las PC que quieras, y se puede compartir el instalador original. No se puede vender ni publicar como propio ni distribuir modificado. Detalle completo en [LICENSE](LICENSE).

---
© 2026 Vildoza. Íconos: [Tabler Icons](https://tabler.io/icons) (licencia MIT).
