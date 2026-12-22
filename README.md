<p align="center"><img src="docs/img/logo.png" width="96" alt=""></p>
<h1 align="center">Diagnóstico PC</h1>
<p align="center">¿Se te traba el juego? Medilo y mirá quién tiene la culpa.<br>Gratis, en español, para Windows 10 y 11.</p>

<p align="center"><a href="../../releases/latest"><b>⬇ Descargar la última versión</b></a> · <a href="https://vildoza-art.github.io/diagnostico-pc/">Página del programa</a> · <a href="https://vildoza-art.github.io/diagnostico-pc/promo.mp4">Video con voz (1 min)</a></p>

![Pantalla Inicio: medir un juego, últimas partidas y estado de la PC](docs/img/inicio.webp)

## Qué hace

- **Mide tus juegos.** Tocás Empezar, jugás y volvés. Te muestra los FPS, las caídas y los tirones, y qué los causó: el procesador, la placa de video, el disco, la memoria, la red o el propio juego.
- **Te avisa solo si algo falla.** Un cartel chico en la esquina, por unos segundos. Si está todo bien, no hay nada en pantalla.
- **Prueba tu red.** Muestra en qué tramo está el problema (tu casa, tu proveedor o más allá) y mide la conexión con el servidor durante la partida.
- **Revisa la PC.** Errores de hardware, reinicios, pantallazos azules, discos, memoria y plan de energía.
- **Se ve en el celular.** Temperaturas, uso, FPS y red en vivo en cualquier celular, tablet o TV de tu casa, sin instalar nada (anda hasta en Android 4.4).
- **Mantiene la PC en forma.** Modo juego, Refrescar PC, limpieza y programas de inicio. Los ajustes de Windows que cambia se pueden deshacer.

<p align="center"><img src="docs/promo.gif" width="270" alt="Fragmento del video: se toca Empezar y aparecen los avisos mientras se juega"></p>

| Red | Chequeo |
|---|---|
| ![Pantalla Red](docs/img/red.webp) | ![Pantalla Chequeo](docs/img/chequeo.webp) |
| **Mi PC** | **Informes** |
| ![Pantalla Mi PC](docs/img/pc.webp) | ![Pantalla Informes](docs/img/informes.webp) |

**En el celular**

![Panel en vivo para el celular](docs/img/celular.webp)

## Cómo instalarlo

1. Entrá a **[Releases](../../releases/latest)** y bajá `Instalar_DiagnosticoPC_vX.Y.Z.exe`.
2. Abrilo. Si Windows muestra "Windows protegió tu PC", tocá **Más información → Ejecutar de todas formas** (el programa no tiene firma digital paga).
3. Seguí los pasos. **No hace falta tener Python**: el instalador trae todo lo necesario.

Cuando hay una versión nueva, el programa avisa y se instala con un toque.

## Qué necesita

- Windows 10 (versión 1809 o más nueva) u 11, de 64 bits.
- Abrirlo como **administrador** para medir los juegos, la conexión de la partida y los errores de hardware.
- **HWiNFO no es obligatorio.** El programa lee las temperaturas solo (LibreHardwareMonitor); la primera vez puede pedir el controlador gratuito PawnIO. Si tenés [HWiNFO](https://www.hwinfo.com/) abierto con "Shared Memory Support", lo aprovecha y muestra más lecturas.
- En juegos con antitrampas, como Battlefield 6, tocá Empezar **antes** de abrir el juego.
- Probado sobre todo en PC con procesador y placa de video AMD. En PC con Intel, NVIDIA o notebooks debería andar, pero todavía no está probado: si algo no anda bien, reportalo.

## Si algo falla

En el programa, abajo a la izquierda: **Reportar problema**.

1. Contá qué pasó.
2. Revisá lo que se va a mandar: el programa le saca tu nombre de usuario, el nombre de la PC, direcciones IP y mails. No se envía nada solo.
3. **Mandar por mail**, **Abrir en GitHub** (necesitás una cuenta gratis) o **Copiar**.

Contacto: **diagnosticopc.soporte@gmail.com**. Los reportes quedan en [Issues](../../issues).

## Licencia

Uso libre y gratis, en todas las PC que quieras, y se puede compartir el instalador original. No se puede vender ni publicar como propio ni distribuir modificado. Detalle completo en [LICENSE](LICENSE).

---
© 2026 Vildoza. Íconos: [Tabler Icons](https://tabler.io/icons) (licencia MIT). Voz del video generada con [Kokoro](https://github.com/hexgrad/kokoro). Las imágenes de los juegos en las capturas son de muestra.
