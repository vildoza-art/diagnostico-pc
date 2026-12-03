# -*- coding: utf-8 -*-
r"""
Diagnóstico de PC y juegos
© 2026 Vildoza (github.com/vildoza-art). Uso libre y gratis; no se puede vender ni distribuir modificado (ver LICENSE).
Windows 10/11. Mide el rendimiento de cualquier juego (FPS por cuadro con PresentMon) y la estabilidad de la PC
(errores WHEA, reinicios, pantallazos azules, test de RAM), con sensores de HWiNFO o LibreHardwareMonitor.

Qué NO hace
  - No cambia el BIOS ni la configuración de Windows.
  - No reemplaza a MemTest86/OCCT (RAM) ni a CoreCycler (Curve Optimizer): el test de RAM integrado es un filtro.

Archivos: todo en una sola carpeta, C:\DiagnosticoPC\ (o %LOCALAPPDATA%\DiagnosticoPC si Windows no deja crearla):
  error_log.txt, ajustes.json, sesiones\ (una carpeta por partida), informes\, herramientas\ (PresentMon),
  temporales\ (se vacía al cerrar). Recomendado: guardar también este .pyw ahí.

CAMBIOS
  1.58.3 Panel chico: si la escala con la que arrancó el programa no es la del monitor de la bandeja (pasa con la
         pantalla virtual de Apollo al jugar desde el celu, o con la TV), al abrir el panel el programa se reabre solo
         en la bandeja con la escala correcta (salvo que haya algo en curso: medición, modo juego, ventana abierta).
  1.58.2 Panel chico gigante al iniciar con Windows: la escala se tomaba de la pantalla donde estaba el mouse (la TV
         al 150 %); ahora, al iniciar oculto, se usa el monitor principal (el de la bandeja). Ajustes: ya no se olvida
         que el logo y la tarea de inicio están al día (se rehacían en cada arranque).
  1.58.1 Bandeja: un solo clic ya no abre el programa completo cuando Windows avisa "doble clic" de más (pasaba con el
         ícono en los ocultos de la flecha ^); el programa completo se abre solo con dos clics reales. Conexión de la
         partida: si no la encuentra, el informe dice cuál fue la conexión con más tráfico y por qué se descartó, y
         resumen.json guarda las conexiones vistas (para corregir la detección).
  1.58.0 Logo nuevo: pulso con degradado celeste → violeta → rosa (los colores de las luces del programa) sobre barritas
         de colores suaves, en un cuadrado redondeado con borde en degradado. Cambia en la ventana, la barra de tareas,
         la bandeja y el instalador; los accesos directos ya creados toman el logo nuevo solos (se rehace icono.ico
         una vez, con permiso de administrador).
  1.57.7 El espacio libre del disco se califica igual en la ventana, el panel y PC Manager (antes cada uno tenía su
         regla y uno decía "Bien" y otro "Poco"): cuenta el porcentaje y los GB, así en un disco grande 13 % libre
         (más de 100 GB) está bien; poco espacio es menos de 10 % o de 30 GB. El cuadro "Red" de la ventana se pone
         al día apenas termina una prueba hecha desde el panel.
  1.57.6 Cancelar desde el panel sin ventanita (se cerraba junto con el panel y la medición seguía): primer toque en
         la cruz → el botón dice "¿Cancelar?"; el segundo, dentro de 4 s, cancela. Al iniciar con Windows, si algo
         muestra la ventana grande en el primer minuto sin que la pidas, vuelve a la bandeja (y el registro anota qué
         la mostró). La actualización de la tarea de inicio ya no se repite en cada arranque.
  1.57.5 Panel: mientras medís un juego, a la derecha del botón aparece una cruz para cancelar la medición (pregunta
         antes). Ícono de la bandeja: un aviso de "soltó el clic" repetido sin su "apretó" ya no cuenta como segundo
         clic (eso abría el programa completo con un solo clic) y, si se abre el programa completo, el registro anota
         por qué. El vigía de cuelgues ya no escribe una línea cada vez que se abre el panel.
  1.57.4 Panel: la flechita de Medir un juego y de Refrescar PC va en un cuadradito redondeado del mismo tamaño y a la
         misma distancia del borde que el ícono de la izquierda (simétrico, centrado); con el color del botón al pasar
         el mouse. Inicio con Windows más rápido: la tarea esperaba 30 s después de iniciar sesión, ahora 5 s y con
         prioridad normal (la tarea ya creada se actualiza sola al abrir). El registro anota cuánto tardó en abrir.
  1.57.3 Arreglado: con la 1.57.2 el panel podía dejar trabado el programa (ventanas en negro). La flechita del panel
         ahora se ilumina según dónde está el mouse, sin eventos que puedan rebotar. Si la ventana o el panel dejan de
         responder al abrirse, error_log.txt anota en qué línea quedó trabado
         (un aviso con tiempo límite solo al arrancar y al abrir el panel; no corre nada de fondo). La medición de red
         de partida dejaba un archivo PktMon.etl de hasta 128 MB en la carpeta del programa: ahora va a temporales y
         se borra al terminar (y el viejo se borra al abrir).
  1.57.2 Panel: la flechita de "Medir un juego" y la de "Refrescar PC" ahora están dentro de la misma tarjeta (mismo
         color, sin el cuadrado de otro tono) y al pasar el mouse se ilumina solo esa zona, redondeada; el botón de
         Medir un juego ya no pierde su ícono al cambiar de estado. Si al Python del programa le falta pip (instalador
         viejo), se baja una vez del sitio oficial para poder sumar el lector de sensores; el instalador nuevo ya lo trae.
  1.57.1 Panel sin titileo (pasar de una parte a otra de una tarjeta ya no la apaga y la prende, y si nada cambió
         de tamaño no se reacomoda). La flechita de opciones se ilumina sola, distinta del botón (panel y ventana).
         Detalles técnicos: el registro aparece encima de las tarjetas; los botones y la luz rosa quedan donde están.
         Memoria: las luces ocupan la mitad, y al arrancar se le devuelve a Windows lo que Python usó para leer el
         programa (unos 25-50 MB que ya no hacían falta).
  1.57.0 Panel de la bandeja con el estilo de la ventana principal: tarjetas redondeadas sobre luces de color,
         RAM y disco con '● Bien' y su ícono, Refrescar PC con borde y brillo, botones con su color, modo juego, red
         y último juego en tarjetas, pie con pastillas. Modo claro más suave: fondo gris en vez de blanco y luces en
         tonos apagados que se notan sin encandilar.
  1.56.2 Sin el parpadeo rápido al activar el modo juego o probar la red (la pantalla se refrescaba con la ventana
         a medio dibujar). La placa de video tiene su ícono: con 3 ventiladores (gama alta), 2 (media) o chip
         (integrada), según el modelo.
  1.56.1 Arreglado: al medir un juego la ventana podía quedar a medio dibujar (se tiraban imágenes que todavía
         estaban a la vista). Los botones de abajo ahora van sobre las luces, así la rosa llega hasta el borde. Con
         los detalles técnicos abiertos, el registro se ve aunque la ventana sea chica. Las luces se calculan una sola
         vez y las tarjetas se dibujan el doble de rápido al cambiar el tamaño.
  1.56.0 Sin la barra de progreso de abajo: cada tarjeta muestra su propia carga adentro (qué está haciendo, el
         detalle, una barra fina con el porcentaje o el reloj al costado y, si no hay porcentaje, un tramo de luz que
         va y viene). La cruz de la tarjeta cancela. Al terminar queda unos segundos con ✓ o el aviso y vuelve sola.
  1.55.2 Los 4 cuadros de estado se pueden tocar (RAM y disco abren PC Manager, Red prueba la red, Último juego abre
         su informe) y brillan al pasar el mouse. La luz rosa queda apoyada sobre la barra de abajo. Abrir o cerrar los
         detalles técnicos ya no recalcula ni encoge las luces: solo se corre la rosa (más liviano).
  1.55.1 Ventana principal: pasar el mouse por los chips (CPU, placa, RAM) o por las últimas partidas ya no hace
         titilar la ventana (solo se redibuja el resaltado, no todo); la luz rosa queda centrada y se apaga suave;
         los cuadros de estado tienen línea de color, ícono y estado (Bien / Alta / Poco espacio) como el panel chico.
  1.55.0 Ventana principal igual a la vista previa aprobada: toda la parte de arriba es un lienzo con luces de fondo
         (de borde a borde), cabecera con chips en forma de pastilla, fila de estado al instante (RAM, espacio en C:,
         red y último juego; se relee al volver a la ventana, nada corre de fondo), tarjetas de a 3 y últimas partidas
         en un panel redondeado con pastillas de nota. Si la ventana es chica, la rueda del mouse baja y sube.
  1.54.0 Diseño nuevo de la ventana principal: tarjetas redondeadas con su color, línea de color arriba, brillo al pasar
         el mouse y luces difusas de fondo (cian, violeta y rosa) que se ven a través de las tarjetas. Todo se dibuja
         como imágenes una vez (y al cambiar el ancho de la ventana); quieto no gasta nada.
  1.53.4 "Sin reiniciar hace": aclara que con el inicio rápido de Windows apagar y prender no pone el contador en
         cero (solo "Reiniciar"), para que no parezca un error.
  1.53.3 Ping a San Pablo: 20 conexiones en vez de 10 y aviso solo si lo normal se aleja del mejor caso o hay picos
         grandes; la variación entre conexiones sola (que incluye la demora del servidor de Amazon) es un dato, no un
         problema de la red.
  1.53.2 Letras nítidas con monitores a distinta escala (p. ej. monitor 100 % y TV 4K 150 %): el programa dibuja en
         píxeles reales (por-monitor) en vez de dejar que Windows estire la imagen, y se abre en el monitor donde está
         el mouse con la escala de ese monitor. Los menús y ventanitas se ubican en la pantalla de la ventana.
  1.53.1 Test de red: si el servidor de prueba no deja descargar o subir, lo dice ("no se pudo medir" y por qué) en vez
         de mostrar un "+1 ms" que no midió nada, y esa parte no cuenta para la nota. Descargas de prueba más chicas
         (25 MB por pedido) para no chocar con el límite del servidor. El motivo queda en error_log.txt.
  1.53.0 Nueva tarjeta "Probar la red" en la ventana principal. Un toque (1 minuto): ping sin carga y con la conexión
         cargada, red de casa, ping a San Pablo (Amazon, donde están los servidores de muchos juegos; se mide el tiempo de
         abrir una conexión porque no responden ping) y test de DNS (el tuyo, el router, Cloudflare, Google, Quad9 y
         OpenDNS: nombres comunes, nombres nuevos y sin respuesta; dice si conviene cambiarlo y dónde, sin tocar nada).
         Flechita: prueba de estabilidad de 5, 15 o 30 min (router e internet cada segundo, minuto a minuto, separa
         "casa" de "proveedor"; si la cortás después del primer minuto se guarda lo medido). Opciones avanzadas → Modo
         juego muestra la Integridad de memoria (aislamiento del núcleo) con un botón para abrirla; no la cambia solo.
         Los consejos del test de red ya no asumen un MikroTik.
  1.52.0 Chips de CPU, GPU y RAM con vida: al apoyar el mouse se pintan del color de la marca (AMD rojo, NVIDIA verde,
         Intel azul; RAM azul) y muestran una tarjeta con el detalle (núcleos e hilos, frecuencia, memoria de video,
         driver y fecha, RAM en uso ahora, módulos y velocidad). Se arma solo al apoyar el mouse: nada corre de fondo.
  1.51.1 Caídas de FPS: la explicación de abajo solo nombra las causas que aparecen en la tabla (antes decía "GPU al
         límite" aunque ninguna caída fuera por la GPU). "Qué hacer" ya no dice "disco tranquilo" si el juego cargaba datos.
  1.51.0 Tramo inestable: si los cuadros lentos no paran por un minuto o más, el informe lo muestra como tramo
         (desde–hasta, 1 de cada N cuadros lento) y cuenta cada tirón que se nota de adentro, en vez de una sola
         traba con miles de cuadros lentos. Explicado qué son "Peor cuadro" y "Cuadros lentos" en la tabla.
  1.50.0 Trabas: el informe ahora dice CÓMO sacarlas, paso por paso y ordenado por lo que más trabas explica según
         lo medido (memoria de video llena, RAM justa, disco lento, sombreadores del juego, cargas, overlays activos,
         placa de video al límite, tope de FPS, rachas en momentos del juego), con cuántas trabas explica cada paso.
         El semáforo de "Trabas" se pone en amarillo o rojo también en partidas largas con muchas trabas (antes solo
         miraba el promedio por minuto: 139 trabas en 4 horas quedaban en verde). Se reconocen los overlays de
         Rockstar, Ubisoft y Epic.
  1.49.0 Informe visual de partidas largas (más de 25 min): el gráfico de FPS ya no es una tira apretada de miles de
         puntos; cada punto resume unos segundos (línea = promedio, sombreado = del mínimo al máximo, donde se ven las
         caídas) y al pasar el mouse dice el tramo. La tabla de datos pasa a ser por minuto (FPS promedio y mínimo,
         CPU y GPU), así el informe pesa mucho menos. Las partidas cortas se ven igual que antes.
  1.48.2 Arreglo: el panel mostraba RDR2 como "sin medir" aunque lo habías medido, porque el .exe (RDR2.exe) no se
         llama como el juego en Steam (Red Dead Redemption 2). Ahora se reconoce por los .exe de la carpeta del juego,
         y si lo último que jugaste en Steam es la partida medida, el panel muestra la medición (con modo juego y su
         informe).
  1.48.1 La versión del driver de video se muestra como la conoce la gente: en AMD "Adrenalin 26.11.2" (además del
         número interno de Windows 32.0.32029.2010) y en NVIDIA "566.36". El aviso de "driver viejo" en AMD usa la
         fecha de la versión de Adrenalin, porque a veces el driver nuevo trae una fecha vieja.
  1.48.0 Revisado con una partida de RDR2 de 4 horas: si la memoria de video arrancó con margen y se fue llenando con
         las horas, el informe lo dice (con cuánto empezó y terminó) y recomienda reiniciar el juego cada 1-2 horas o
         bajar texturas un nivel. Un tramo largo de trabas seguidas se muestra con su horario de inicio a fin y cuánto
         duró. Las capturas de cuadros de sesiones viejas se comprimen solas al terminar una medición (ocupan unas 10
         veces menos; la última queda sin comprimir para poder reanalizarla).
  1.47.2 Arreglo (encontrado con el primer reporte por mail): el aviso de versión nueva intentaba actualizar el panel
         ya cerrado y anotaba un error en error_log.txt. Los reportes ahora llevan solo avisos y errores, no las
         notas de "inicio del programa".
  1.47.1 "Mandar por mail" ahora pregunta cómo: Gmail u Outlook/Hotmail en el navegador (se abre el mail ya escrito,
         aunque no tengas un programa de mail), el programa de mail de Windows, o solo copiar. Antes abría el
         programa de mail de Windows y, sin uno configurado, terminaba en la bandeja de Gmail sin nada escrito.
  1.47.0 Reportar un problema: botón "Mandar por mail" a diagnosticopc.soporte@gmail.com (abre tu programa de mail con
         el reporte ya escrito; si no tenés uno, el reporte queda copiado para pegarlo). "Copiar" ahora dice a qué
         mail mandarlo.
  1.46.2 La etiqueta "modo juego" de la última partida (panel y ventana) lleva un joystick chiquito.
  1.46.1 Informes más justos (revisado con una partida de BF6): huecos de la conexión a menos de 2 s entre sí son
         UN corte (antes 4), con cuánto duró; si fue uno solo, avisa que puede ser morir/reaparecer o un cambio de
         escena. Las conexiones chicas del juego (unos 10 paquetes/s: chat de voz, datos aparte) ya no se califican
         como "Regular". "Qué hacer" ya no dice "caídas del procesador" por 1 o 2 caídas de un segundo, ni dice que
         los gráficos no ayudan cuando la GPU es la que limita el resto del tiempo.
  1.46.0 "Reportar un problema" (abajo a la derecha en la ventana): la persona cuenta qué pasó y ve el reporte entero
         antes de mandarlo (versión, Windows, equipo y los últimos errores de error_log.txt), sin su nombre de
         usuario, el de la PC, IPs ni mails. Se manda abriendo GitHub con el reporte ya escrito, o copiándolo para
         WhatsApp o mail. No se envía nada solo. Licencia de uso libre (LICENSE).
  1.45.2 Cabecera: "PC" y "JUEGOS" llevan una pantallita y un joystick chiquitos, en el mismo celeste.
  1.45.1 Cabecera: debajo de "Diagnóstico" dice "PC - JUEGOS" en celeste, empezando después de la g.
  1.45.0 Cabecera nueva (ventana y panel): "Diagnóstico" en blanco y, debajo y chiquito en celeste, "PC - JUEGOS";
         en la ventana sigue abajo "RENDIMIENTO · ESTABILIDAD · SENSORES". Menos colores en el título.
  1.44.2 Probar la red: tocar de nuevo la fila "Red" mientras prueba cancela el test (corta las descargas de prueba y
         deja el resultado anterior).
  1.44.1 Probar la red: un solo ping perdido en una fase (1 de 40) ya no baja la nota a "Regular": es un paquete suelto
         que le pasa a cualquier conexión. Desde 2 perdidos cuenta (2-3 regular, 4 o más malo).
  1.44.0 La fila "Red" del panel muestra por dónde sale tu PC a internet: el ícono de cable de Windows, o el de Wi-Fi
         con las rayitas según la señal y la banda (2,4 / 5 / 6 GHz). Se pregunta a Windows al abrir el panel (en un
         hilo, como mucho cada 15 s); no se vigila nada de fondo.
  1.43.0 Último juego también de Epic, EA, Battle.net y otras apps: para los juegos que ya mediste alguna vez, se mira
         en la carpeta Prefetch de Windows cuándo se abrió su .exe (solo nombres y fechas, al abrir el panel, en un
         hilo aparte; necesita administrador). Si lo abriste después de tu última medición, aparece en el panel con
         su ícono y cómo anduvo la última vez que lo mediste. Mientras medís no se muestra (se ve lo de siempre).
  1.42.1 Arreglo: el panel no mostraba la última partida si Steam no tenía un juego más nuevo (la fila se dibujaba
         antes de que el panel existiera). Conexión de la partida: pktmon anota cada paquete varias veces (una por
         capa de la placa de red); ahora cuenta una sola llegada, así el ritmo y la variación son los reales. Los
         cortes durante cargas, menús o con el juego minimizado ya no cuentan, y el informe dice a qué hora fue cada
         corte en plena partida.
  1.42.0 Último juego aunque no se haya medido: lee lo que anota Steam (cuándo abriste cada juego y las horas totales).
         En el panel, si el último juego de Steam es más nuevo que la última medición, aparece ese juego ("jugando
         ahora" si está abierto, horas en Steam y, si alguna vez lo mediste, cómo anduvo); en la ventana principal, una
         línea abajo de "Últimas partidas". Se lee en un hilo aparte solo al abrir el panel o la ventana, y el archivo de
         Steam se vuelve a leer solo si cambió.
  1.41.0 Panel de la bandeja: la última partida se ve como en la ventana principal (ícono, "modo juego" en la esquina si
         estaba prendido, cuándo fue, cuánto jugaste, FPS, 1 % bajo y cómo anduvo, más el total jugado de ese juego);
         un clic abre su informe. Los tiempos jugados se muestran en minutos y horas ("32 min", "1 h 05 min").
  1.40.1 "Medir un juego": la flechita ya no parece apretada (mismo fondo que la tarjeta) y al pasar el mouse se ilumina
         solo la parte que vas a tocar: la acción o la flechita (que además toma color).
  1.40.0 Cabecera más sobria: los componentes y los estados van todos en el mismo tono, con un ícono chico; el color
         queda solo para lo que pide atención (en ámbar). La flechita de "Medir un juego" en la ventana principal tiene
         otro tono y una línea entera, así se ve como un botón aparte. Si HWiNFO está abierto pero sin "memoria
         compartida" (la versión gratis la apaga cada 12 horas), lo dice, explica cómo activarla y deja probar de nuevo
         sin reiniciar el programa.
  1.39.2 Flechita de "Medir un juego" más grande y marcada, con su propia zona separada por una línea (como la de
         Refrescar PC); el panel es un poco más ancho para que el texto entre completo y quede alineado con los demás.
  1.39.1 La flechita de "Medir un juego" en el panel de la bandeja se veía y desaparecía: ahora es una parte fija del
         botón. En el menú de opciones, los interruptores se deslizan suave en vez de redibujar todo el menú.
  1.39.0 Conexión de la partida: con quién (rival o servidor) se conecta el juego, en qué país y proveedor, el ping, los
         cortes (huecos sin paquetes) y si llegan parejos; separa tu línea de la del otro lado. Usa Packet Monitor de
         Windows (10 versión 2004 o más nuevo, como administrador), solo mientras se mide. "Medir un juego" tiene una
         flechita con las opciones (modo juego y conexión de la partida, se pueden apagar) y "Medir solo la red de la
         partida", sin FPS. Si el programa se cierra mal, la captura se apaga al volver a abrirlo.
  1.38.0 Informe de trabas más detallado: para cada una dice quién demoró el cuadro (el juego con la placa de video libre,
         la placa de video, o algo fuera del juego como Windows o el driver) y si llegan con ritmo fijo (algo programado),
         en rachas (momentos del juego) o sueltas. Los consejos de "Qué hacer" salen de eso.
  1.37.1 Arreglos: un clic en el ícono de la bandeja a veces abría también el programa completo (se tomaba como doble
         clic); el ícono de la barra de tareas salía en blanco en la versión instalada; la rueda del mouse ya no cambia
         listas ni números en Opciones avanzadas al bajar por la ventana (así se podía cambiar un ajuste sin querer).
  1.37.0 Resumen del último chequeo o partida en la ventana principal (veredicto, avisos y "Ver informe completo").
         "Últimas partidas" muestra una fila por juego (cuántas partidas y el 1 % bajo de la anterior). PresentMon mide con
         un búfer de 8192 eventos (con el de fábrica perdía cuadros si había muchas apps abiertas, y eso podía contarse
         como traba); si igual pierde alguno, el informe lo avisa.
  1.36.0 Ventana principal renovada: botones como tarjetas (ícono de color, título y descripción adentro), chips de
         estado (sensores, administrador, modo juego) en la cabecera, "Últimas partidas" (juego, cuándo, FPS, cómo anduvo
         y si tenía el modo juego; un clic abre el informe) con la comparación con y sin modo juego, y el registro técnico
         plegado en "Detalles técnicos". Nuevos avisos: monitor por debajo de su frecuencia (lo pasa a la máxima y, si no
         tocás "Se ve bien" en 15 s, vuelve solo) y driver de video viejo o ausente (abre la página oficial; no descarga nada).
  1.35.0 Modo juego (fila en el panel de la bandeja; también se prende solo al medir un juego y se apaga al terminar):
         pausa Windows Update, la Optimización de distribución y la búsqueda de Windows, libera la RAM de navegadores y
         programas de fondo y saca el plan de energía de "ahorro"; al apagarlo (o al cerrar el programa, o al volver a
         abrirlo si quedó prendido) todo vuelve a como estaba. Opciones avanzadas → Modo juego revisa los ajustes de
         Windows para juegos (Modo Juego, grabación en segundo plano, optimizaciones en ventana), los corrige y los deshace.
  1.34.0 Panel de la bandeja: tocar "Refrescar PC" hace al instante el refresco rápido (temporales, DNS, RAM, memoria
         en espera y hora) sin abrir ventanas; la flechita de la derecha abre la lista para elegir (Bluetooth, sonido,
         Explorador, red...). Tocar el cuadro "Libre en C:" borra temporales y cachés y muestra el espacio nuevo.
  1.33.0 Refrescar PC suma: liberar la RAM de los programas en segundo plano y sincronizar la hora (marcados), y
         reiniciar la conexión de red y la búsqueda de Windows (desmarcados). En el panel de la bandeja, tocar el
         cuadro "RAM en uso" libera RAM ahí mismo.
  1.32.0 PC Manager → Estado: el botón "Optimizar todo" (que solo llevaba a Limpieza) pasa a ser "Liberar RAM": les
         pide a los programas en segundo plano que devuelvan la memoria que no usan, sin cerrar nada ni tocar el programa
         que está adelante; muestra cuánto se liberó y vuelve a leer el estado.
  1.31.1 Panel de la bandeja: "Medir un juego" ya no cierra el panel; el mismo botón pasa a "Terminar medición"
         (y "Esperá…" mientras prepara o analiza) y la línea de estado muestra cómo va.
  1.31.0 Buscar actualizaciones desde la versión (arriba a la derecha de la ventana, o abajo en el medio del panel):
         un clic busca ahora, y si hay una nueva dice "Actualizar a vX" y la instala. Busca solo cada 3 horas como
         mucho (antes una vez por día). La sección de versiones pasó al final de Opciones avanzadas.
  1.30.1 Opciones avanzadas: si la ventana queda más chica que el contenido aparece una barra de desplazamiento y se
         puede bajar con la rueda del mouse.
  1.30.0 Actualizaciones por internet: busca versiones nuevas en github.com/vildoza-art/diagnostico-pc (una vez por
         día, al abrir el programa; sin internet no pasa nada). El instalador para otras PC trae Python incluido.
  1.29.0 Actualizaciones: el programa encuentra solo la versión nueva (en GitHub una vez por día, si está configurado,
         y en la carpeta Descargas), la revisa, guarda la actual en C:\DiagnosticoPC\versiones (las últimas 10),
         se reemplaza y se reinicia. Aviso en el panel de la bandeja y en Opciones avanzadas → Actualizaciones, con
         "Instalar desde archivo…" y "Volver a esta versión".
  1.28.4 El panel de la bandeja espera como mucho 0,25 s por el segundo clic (antes 0,4 s): abre más rápido.
  1.28.3 Bandeja: el panel chico espera un instante (como mucho 0,4 s) por si llega el segundo clic, así el doble
         clic abre solo el programa completo sin que se abran los dos; y el doble clic se mide con la hora real de
         cada clic, para que no falle cuando la PC está ocupada.
  1.28.2 El doble clic en el ícono de la bandeja (izquierdo o derecho) lo mide el propio programa: Windows dejaba de
         avisarlo porque el panel del primer clic se queda con el foco.
  1.28.1 Botones principales en orden de uso: Medir un juego, PC Manager, Chequeo, Test de RAM y Ver resultados al
         final. Doble clic en el ícono de la bandeja: abre el programa completo.
  1.28.0 Íconos nítidos en todo el programa (Tabler Icons, licencia MIT): se arman del tamaño justo para la escala de
         la pantalla, sin depender de que la letra de Windows tenga el símbolo (antes algunos se veían pixelados).
         Panel de la bandeja rediseñado: botón Refrescar PC con ícono y explicación, cuadros con íconos, fila de la
         red con la calificación en una etiqueta de color, última partida con el ícono del juego.
  1.27.2 El panel de la bandeja y la ventanita de Refrescar PC ya no ponen un botón en la barra de tareas; solo la
         ventana completa del programa lo tiene.
  1.27.1 Test de red: el panel dice por qué salió esa calificación (por ejemplo, pings perdidos con la conexión
         cargada) y el resumen muestra la pérdida de cada etapa. El ícono de Refrescar PC usa un símbolo que existe en
         la letra de Windows (antes se veía un cuadrito).
  1.27.0 Panel de la bandeja: "Probar la red" (30 s: ping sin carga, descargando y subiendo contra el servidor de
         prueba de Cloudflare; dice si el ping sube con la conexión cargada y qué hacer). Animaciones cortas: barras que
         se deslizan, números que suben, panel que aparece y se desvanece, botones que se iluminan suave. Solo corren
         unos milisegundos cuando algo cambia, y se apagan si Windows tiene desactivadas las animaciones.
  1.26.1 Refrescar PC suma "Reiniciar el Bluetooth" (marcado): reinicia el servicio de Bluetooth y el adaptador, para
         mandos que no se reconectan (por ejemplo el de PS5 después de usarlo con cable), sin reiniciar la PC.
  1.26.0 Al abrir pide permiso de administrador (aviso de Windows); si lo rechazás, sigue sin esos permisos. Se puede
         desactivar en Opciones avanzadas → Apariencia. Panel de la bandeja: "Refrescar PC" (cierra programas que no
         responden, borra temporales viejos, vacía la caché de DNS, libera la memoria en espera, reinicia el sonido y
         el Explorador, y opcionalmente el controlador de video; cada paso se elige y queda el resultado), línea de
         estado en vivo (medición, chequeo, refresco) y los botones ya no abren la ventana principal. Al terminar un
         chequeo, una partida o un refresco con la ventana oculta, avisa con una notificación de Windows.
  1.25.0 "Iniciar con Windows" (Opciones avanzadas → Apariencia): crea una tarea programada que abre el programa en
         la bandeja al iniciar sesión, ya como administrador y sin el aviso de Windows (sin límite de 72 h ni corte
         por batería). Con esa opción activa, la X solo oculta la ventana; para cerrarlo: Salir en el panel de la
         bandeja. Desmarcarla borra la tarea. Si al abrirlo de nuevo ya estaba en la bandeja, se muestra la ventana.
  1.24.2 Bandeja: clic izquierdo o derecho en el ícono abre directo el panel rápido (el menú clásico queda escondido:
         Shift + clic derecho). El ícono pasa al frente antes de abrir el panel para que Windows no lo cierre solo.
  1.24.1 El menú del clic derecho de la bandeja suma "Panel rápido" (primera opción, en negrita); si el panel no se
         puede abrir, queda anotado en error_log.txt con el detalle.
  1.24.0 Panel rápido de la bandeja (clic en el ícono, al estilo de PC Manager de Microsoft): RAM, espacio libre,
         tiempo sin reiniciar, "Optimizar ahora", accesos a Medir un juego, PC Manager, Chequeo y Último informe, y
         la última partida. Se crea al abrirlo y se destruye al cerrarlo (clic afuera, Esc o ✕): cerrado no consume nada.
         El clic derecho sigue mostrando el menú simple.
  1.23.0 PC Manager completo: pestaña Limpieza (temporales, Windows Update, Optimización de distribución, informes de
         errores y papelera opcional; mide antes cuánto libera, pregunta antes de borrar, saltea lo que está en uso,
         barra con progreso real) y pestaña Inicio de Windows (activar/desactivar como el Administrador de tareas,
         con registro de cambios y "Deshacer"). Botón "Optimizar todo". La bandeja suma PC Manager y Optimizar ahora.
         El espacio libre se muestra igual que el Explorador de Windows (antes daba ~7 % más por usar GB decimales).
  1.22.0 PC Manager, etapa 1 "Estado de la PC" (botón nuevo): hace cuánto no se reinicia (avisa del inicio rápido
         de Windows), RAM y memoria reservada, espacio libre de los discos, cuántos programas arrancan con Windows,
         qué programas usan más memoria y si alguno fue sumando entre dos lecturas, y consejos. Solo lee: no borra
         ni cambia nada, y lee únicamente al abrir la ventana o al tocar Actualizar (nada queda vigilando).
  1.21.1 El consejo "revisá que el juego esté en un SSD" ya no aparece si el juego está en un SSD que respondió
         bien; si está en un disco rígido, lo dice directo.
  1.21.0 Ícono en la bandeja de Windows (al lado del reloj): al minimizar, la ventana sale de la barra de tareas;
         clic en el ícono la abre y el menú tiene Abrir, Medir un juego y Salir. Usa pystray (se instala solo,
         desde PyPI); se puede desactivar en Opciones avanzadas → Apariencia. La X sigue cerrando el programa.
  1.20.0 Logo propio (ícono de la ventana y de la barra de tareas, también sin instalador) y cabecera nueva:
         logo, título en dos colores, subtítulo y versión en recuadro.
  1.19.2 Sin destello claro al abrir el programa u Opciones avanzadas en modo oscuro: la ventana aparece recién
         cuando la barra de título ya es oscura.
  1.19.1 La barra de título de Opciones avanzadas también queda oscura (se aplica al mostrarla).
  1.19.0 Modo oscuro "gamer" (fondo casi negro, acentos neón, barra de título oscura en Windows 10/11), elegible en
         Opciones avanzadas → Apariencia (claro u oscuro). Símbolos en los botones principales.
  1.18.1 El consejo "limita el CPU" solo aparece si el CPU limita 40 % o más de los cuadros, o más que la GPU
         (antes salía con 30 % aunque la GPU limitara más y contradecía el resto del informe).
  1.18.0 Más cara de juego: tu equipo arriba (procesador, placa de video y RAM con su color de marca), tarjeta
         "Última partida" con el ícono del juego (sacado de su .exe, una vez) y color según cómo anduvo, e ícono
         del juego en el informe con gráficos. Todo se dibuja al abrir o al terminar: nada corre mientras jugás.
  1.17.5 Si te quedás AFK en un menú más tiempo del que jugaste, ya no descarta la partida como "pantalla de carga".
         Avisa si la memoria comprometida pasa del 95 % (y si Windows agrandó la paginación sola) y si el juego
         fue sumando memoria durante la partida.
  1.17.4 Se puede instalar con un instalador (Archivos de programa, menú Inicio, desinstalador). Instalado, no
         sugiere mover el programa ni busca archivos viejos en su carpeta. Ícono propio en la ventana.
  1.17.3 Opciones avanzadas más fluida: solo se reacomoda cuando cambia el ancho (antes recalculaba todo al mover la
         ventana y en cada píxel). Un poco de color: franja de título, línea de color en cada acción y secciones.
  1.17.2 Si el juego tiene un tope de FPS por debajo de la pantalla (p. ej. 160 en 165 Hz), el objetivo pasa a
         ser ese tope aunque el CPU o la GPU limiten parte del tiempo (antes decía "100 % bajo el objetivo").
  1.17.1 Si el juego quedó "compuesto" con el indicador en modo Fijo, el informe lo señala a él como causa (antes
         culpaba a otra app). Reconoce el overlay de la app de EA.
  1.17.0 CoreCycler pasa a "opciones de experto" (plegadas). Si el juego quedó "compuesto", el informe nombra
         qué app se dibujaba encima (Discord, Game Bar, Steam...). Aviso de tope de FPS cuando los FPS van y vienen
         por encima de la pantalla sin límite.
  1.16.0 Lectura opcional del registro de CoreCycler: qué núcleo falló, si la PC se reinició en plena prueba y
         a qué valor subir ese núcleo (si cargás tus valores de Curve Optimizer).
  1.15.0 Indicador en pantalla: modo Automático, Fijo o Apagado; esquina y tamaño a elección. En modo Fijo
         sobre la misma pantalla que el juego avisa que puede sumar latencia.
  1.14.0 Opciones avanzadas en una ventana aparte, ordenadas por secciones. El indicador de colores ya no
         aparece como otra ventana al pasar el mouse por la barra de tareas.
  1.13.4 Si el juego está casi siempre en el objetivo, el informe ya no aconseja bajar ajustes por 1 o 2 caídas sueltas;
         si el tope de FPS coincide con la pantalla, dice que está bien en vez de sugerir subirlo.
  1.13.3 El registro del indicador también anota el promedio y cuántas actualizaciones pasaron de 20 ms.
  1.13.2 Con LibreHardwareMonitor (sin HWiNFO abierto) el informe ya no dice "Sin lecturas de sensores del CPU"
         cuando sí las hubo: reconoce el CPU por su nombre (Ryzen/Intel) y recuerda la fuente usada al medir.
  1.13.1 Con dos pantallas el indicador va en la que NO tiene el juego (así no lo obliga a pasar por la composición
         de Windows). Los segundos con la píldora encima del juego ya no se descartan como "segundo plano". Lee como
         mucho 256 KB por vez, no se reacomoda cada segundo y el registro separa el tiempo de lectura y de dibujo.
  1.13.0 Indicador en pantalla mientras medís: píldora con 6 puntos de color (CPU, GPU, RAM, Temp, Red, Trabas),
         arriba a la derecha del monitor del juego. Aparece al empezar y después solo cuando algo empeora; deja pasar
         los clics y no toma el foco. Usa lo que ya se medía; se apaga en Opciones avanzadas.
  1.12.1 Semáforo más justo: CPU/GPU en amarillo solo si limitan 2 o más veces por minuto; trabas en amarillo solo
         con 3 o más que se notan (en partidas cortas 1-2 trabas daban amarillo).
  1.12.0 Semáforo arriba del informe: CPU, GPU, RAM, video, disco, temperaturas, red, estabilidad y trabas en verde,
         amarillo o rojo (pasando el mouse dice el motivo). Se calcula al terminar; no consume nada mientras jugás.
  1.11.1 Una última fila cortada del CSV de PresentMon ya no estira la duración (salía "jugado 462 s de 15093 s").
         Cálculo versión 3: solo se compara con partidas medidas desde la 1.10.1 (antes las cargas sin tope
         inflaban el promedio y la comparación salía "peor" sin serlo).
  1.11.0 Red durante el juego: ping al router y a internet (1.1.1.1) una vez por segundo, solo mientras se mide.
         Pérdida, ping normal, picos y variación; separa la red de casa del proveedor; gráfico y peores momentos.
  1.10.2 El error de PresentMon al iniciar se lee bien (venía en UTF-16) y explica qué hacer: si es "acceso
         denegado" estando como administrador, probablemente el antitrampas del juego bloquea la medición con el
         juego abierto (cerrarlo, empezar a medir y después abrirlo).
  1.10.1 Las pantallas de carga o menús sin tope de FPS (2,5 veces o más lo normal de la partida, p. ej. 1000+ FPS)
         quedan fuera de la partida: ya no inflan el promedio ni cuentan sus trabas como del juego.
  1.10.0 Salud de los discos en el chequeo: estado que informa el disco, vida útil usada, temperatura, horas y errores
         sin corregir (Get-StorageReliabilityCounter, hace falta administrador) y espacio libre de cada unidad.
         Al medir un juego, temperatura del disco del juego al empezar y al terminar.
  1.9.1  "RAM justa" solo si además queda poca RAM libre: las lecturas de página también incluyen al juego leyendo sus
         archivos, y con RAM de sobra eso es carga de datos, no falta de memoria (se quitó una falsa alarma); aviso
         claro cuando se mide sin permisos de administrador.
  1.9.0  Memoria y disco durante el juego: RAM usada y libre, memoria del juego, memoria de video, paginación y el
         disco donde está el juego (MB/s leídos, tiempo por lectura, % ocupado), con contadores de Windows (sin
         programas extra, solo mientras se mide). Cada traba dice qué pasaba: disco lento, RAM justa, memoria de
         video llena, carga de datos o nada de eso. Nuevo gráfico "Memoria y disco" en el informe.
  1.8.3  Tirones contados por trabas (cuadros lentos a menos de 3 s = una traba) y separadas las que se notan (>= 50 ms)
         de los saltitos; el aviso de "frecuentes" usa solo las que se notan. La comparación no compara "tiempo bajo
         el objetivo" si el objetivo cambió entre partidas.
  1.8.2  FCLK: se lee solo el del procesador (la placa de video también informa un "FCLK"); si el objetivo es mayor que
         la frecuencia de la pantalla donde se jugó, se usa la de la pantalla y se avisa; si el juego dibuja bastante
         más de lo que la pantalla muestra, recomienda tope de FPS / VSync / VRR.
  1.8.1  Corregido: la medición fallaba al terminar ("variable target") y no se guardaba el informe; la resolución
         se lee en píxeles reales aunque el juego esté en otro monitor con otra escala; 59 Hz se informa como 60.
  1.8.0  Para cualquier PC: detecta el equipo (AMD AM5/AM4, Intel, notebook), el tipo de RAM y la velocidad del kit
         por su número de parte, y aplica solo los chequeos que corresponden (VSOC/FCLK solo en AMD, límite de
         temperatura según el procesador, EXPO/XMP, batería y plan de energía en notebooks); registra la resolución
         de la ventana del juego y la frecuencia de su monitor; una caída se marca como "tirón" cuando los tirones
         explican la mayor parte de los cuadros perdidos, dure lo que dure.
  1.7.0  Para cualquier juego y monitor: objetivo de FPS automático (frecuencia del monitor, se puede fijar a mano);
         detecta la generación de cuadros que informa PresentMon (FrameType) y analiza solo los cuadros reales;
         textos según la marca de la placa de video (FreeSync/G-SYNC, FSR/DLSS/XeSS, Resizable BAR).
  1.6.2  Caídas de 1-2 s causadas por un solo cuadro trabado se marcan como "tirón" (no como CPU); si el juego pasa
         casi todo el tiempo en su propio tope (p. ej. 60), ese tope es el objetivo; corregido un texto que decía que
         PresentMon no informó la GPU cuando sí lo hizo.
  1.6.1  Reconoce menús con tope aunque los FPS bajen de a ratos y las transiciones casi sin cuadros (no cuentan como
         caídas); los tirones se explican como trabas del juego (datos/sombreadores) y no como falta de CPU; solo
         compara con sesiones anteriores medidas con este mismo cálculo y en las que se jugó al menos 1 minuto.
  1.6.0  Análisis de FPS más preciso: separa el tiempo fuera de la partida (juego en segundo plano, pantallas de
         carga o menús con tope) y lo excluye de los números; reconoce el tope de FPS del propio juego (antes se
         confundía con el CPU); tirones medidos contra los cuadros anteriores (no con un límite fijo) y aviso si
         se concentran al inicio; hora exacta con la columna CPUStartQPCTimeInMs de PresentMon.
  1.5.0  Pantallas con escalado (125 %, 150 %, 200 %, 4K): márgenes, columnas y cortes de línea se ajustan al
         escalado de Windows; la ventana se agranda si hace falta al abrir las opciones avanzadas. Modo de
         escalado "del sistema" (Windows ajusta la ventana si se mueve a un monitor con otro escalado).
  1.4.0  Menos consumo: los sensores se abren solo al medir (primero HWiNFO; LibreHardwareMonitor solo si hace
         falta, y se cierra al terminar). La ventana deja de revisar tareas cuando no hay nada en curso.
         El registro en pantalla se recorta para no crecer sin límite.
  1.3.0  Barra de progreso con porcentaje real y tiempo restante (test de RAM, descarga de PresentMon, copia de
         archivos, lectura de capturas) e indicador sin porcentaje donde no se puede medir. Botón Cancelar.
         Avisos de terminado, fallado o cancelado, y parpadeo en la barra de tareas al terminar algo largo.
  1.2.0  Carpeta única C:\DiagnosticoPC\ con subcarpetas. Migración automática de sesiones, PresentMon, ajustes
         e informes desde la ubicación anterior (copia verificada, sin borrar los originales). Cada captura se
         graba directamente en su carpeta de sesión. Temporales que se borran al cerrar.
  1.1.0  Versión visible en el título. Instancia única (si ya está abierto, trae la ventana al frente).
         Guardado seguro de ajustes y resúmenes (archivo temporal + renombrar, con copia de respaldo de los ajustes;
         si los ajustes están dañados, usa el respaldo o los valores por defecto). Descargas con hasta 3 intentos.
  1.0.0  Medición de FPS de cualquier juego con caídas, tirones y causa probable (CPU o GPU); informe visual con
         gráficos; historial y comparación por juego; chequeo de la PC; test de RAM; interfaz de 4 botones.
"""
import os
import sys
import time
import traceback
import datetime
import threading
import queue
import subprocess
import importlib
import importlib.util
import site
import re
import json
import struct
import zlib
import csv
import hashlib
import statistics
import random
import urllib.request
import math
import html as _html
import shutil
import base64
import tempfile

APP_TITLE = "Diagnóstico de PC y juegos"
VERSION = "1.58.3"
ADV_BUTTON = "Opciones avanzadas"
ADV_SECTIONS = (("vista", "Apariencia"), ("gm", "Modo juego"), ("juego", "Medición de juegos"), ("hud", "Indicador de colores en pantalla"),
                ("sens", "Sensores"), ("ram", "Memoria RAM"),
                ("hist", "Informes e historial"), ("upd", "Versiones guardadas y actualizaciones"))
EXPERT_SECTION = ("cc", "Curve Optimizer por núcleo (CoreCycler)")
EXPERT_SHOW, EXPERT_HIDE = "▸ Mostrar opciones de experto (overclock)", "▾ Ocultar opciones de experto"
WINDOW_TITLE = "%s  v%s" % (APP_TITLE, VERSION)
# colores de la interfaz (estilos fijos: no cuestan nada mientras el programa corre)
UI_ACCENT, UI_ACCENT_SUB = "#1f4e8c", "#c9d8ef"
LIGHT_BG = "#e2e6ec"                                    # fondo del modo claro (no blanco: encandila menos)
CARD_COLORS = ("#2a78d6", "#1f9d55", "#0f8b8d", "#d08a00", "#7a5af5", "#c2417e")
# modo oscuro "gamer": fondo casi negro y acentos neón (se elige en Opciones avanzadas → Apariencia)
THEMES = ("Oscuro", "Claro")
DARK = {"bg": "#14161c", "surf": "#1c2030", "surf2": "#262b3d", "fg": "#e6e8ee", "muted": "#8a90a0",
        "border": "#3a4256", "head": "#0e1015", "neon": "#00e5ff", "text_bg": "#0e1015", "text_fg": "#c4cbdb",
        "trough": "#232838", "disabled": "#5a6070", "warn_bg": "#3a2c00", "warn_fg": "#ffcc66"}
CARD_COLORS_DARK = ("#00e5ff", "#39ff88", "#2ee6c8", "#ffb000", "#b26bff", "#ff4fa3")
# etiquetas del equipo en modo oscuro: fondo oscuro teñido + texto claro del color de la marca
BADGE_DARK = {"#c62828": ("#3a0d14", "#ff6b7d"), "#4e8a00": ("#16300a", "#8fe05a"),
              "#0a84d6": ("#0a2740", "#5cc0ff"), "#2d3e55": ("#1c2130", "#aab3c8")}
BTN_GAME, BTN_GAME_STOP = "Medir un juego", "Terminar y ver resultado"
BTN_PCM = "PC Manager"
BTN_NET = "Probar la red"
BTN_CHECK, BTN_RAM, BTN_RAM_STOP, BTN_HTML = "Chequeo de la PC", "Test de memoria RAM", "Detener test de RAM", "Ver resultados"
BTN_ICON = {BTN_NET: "wifi", BTN_GAME: "player-play", BTN_GAME_STOP: "player-stop", BTN_PCM: "adjustments", BTN_CHECK: "stethoscope",
            BTN_RAM: "stack-2", BTN_RAM_STOP: "player-stop", BTN_HTML: "report-analytics"}


# logo del programa (PNG en base64, dentro del propio .pyw): ícono de la ventana y de la barra de tareas, y cabecera
APP_ICON_32 = (
    "iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAIw0lEQVR4Xn2XXYxdVRXHf/t83Hvux9yZaafD0BnIKMiYSltFFJBE"
    "ITyYGBMVPxIfVHhQi4mJMYhi5KX64pMhvggvVCExhqhRjJEoEBSRBGxLFRFaaofOtJ1Op7dzv+85Z+9t1t7n3plK8CT37rv3Xnev"
    "r/9a+38U/+eZO2x3hRm7S0CcQpwBKZQyiPGjzGW9JKPIFb8RGfkYzjzyXbX+dmrU/27M3PfDCb1002/iqdm9QbdXs6vLlSiuEmpL"
    "oCHIjfsdFr8DWc9lbglzkTFuHmlL3muxc/K6XiWYaA9aZ44ePfXTT6387fH+dp2XGTB98JEDwb6bf2R/9/NEb6xBNsAaQ2DB6hyw"
    "kGuUNdjxmBdzGS1WRgw2Eznt5EpRQiNZ4Na93+qfXn7qwDN/vu9nIyPGBkwfPPQVZud/Yp54TKEU8rGi0FowFmU0aA2iXGuUMSBG"
    "aQOyJ5/cODlbyCqRl7mT8bK3v+d+2++c/dKTz937qBgRyNfkPd+ZDvbd9KB94lFlZSEMsEGACiNniArEGAUyWllS3jAVYP2CC44K"
    "ZHAn+H2ZW+u23b6CZ459X71r5vaH9uzZUx8bEH3oE4fsbx9LRof7sxVW/iiRKA5xRzvdI6XWy0mE8HKFQLG+9f/xOcBTr/yg8pGF"
    "Bx8aGxBO7LzBXFhDKeuVicESNsnpaF6Msub2JQXOUUvgPB/NjfPUGOPza8RYkfNzkW/2l5mKp25yBkipBZutSYY9p9RlXnJoTQE4"
    "MUIOl/UtpT4Lfm5ESaHMKfc6fTokyS5CMviNftpikG7sfOjzrZlA6tyunqrK4c7iMcA8ihFUO8CJsgBlFKGKwAQ+t+5/HqhIBJ0y"
    "MbqAQmGci9RYDlYuvTxRV3ohkiZDlISuhAS1BcAEaKMqcKWoQmJVJkoSh/acLtmwjSV3+y592iVlC3guolvhH0VGrKtH1ZAsI5IO"
    "5yIuykNJZlGCY4AZZ1SgYqqVWRrJlZQpsdE8TjdPGaZD72oOoVVY7Q3fSmdhxCjCRToDkxOTEkm7THOpdwlzUVpFd7Cy7qqyRLnU"
    "oF7dzfVLd1HrKV4aPEw+2HSRUMaSRAmhCTAqZZB1yaQJuZx7Y1wdjjBkfDpiiYD08lCcFCFX54YgVD5cSjmAhVGJpLyDXQsfJC41"
    "SFK4srpEt71CFjRJVIUdaop6nDDIOmzaJu/YcQNxWGKju8or558pStQDWWIUWo2kP5ILJc2l5AzGBr4JSUdxxijiOCQqT5DUZ2lc"
    "cT2kBrF/rrbE2fAldNigYUu8t/Z+Pta4gyOX/sKx7qtMhlP07ZDZyhwnbAhGoU2KtuKUIXBlKxiQEEvHFPRWSpikhk0SrApJbOhy"
    "n9SuoD6/n6hcZ9Bap2anmC4vMBHvIAja7KTK3tqNRCri1okbSfM2JqjQk1zmineWdpIzpJ/32bRdujonMNpjQCIgNxxRiK43MHPz"
    "mKkZqlGZKFeUdYlqOE194XpMmtGJVqjllslwlrnytTSTlBlTY6a0G8yQWEV8uLaPU/o8uY4JghKVZJFh1OXcsMnJIeRZToghlgg4"
    "DDjwAdUqw09/juiaPag2VDpQb8NEB6I2tNf/RZYvU8lTrrCz7K4sEfU7LIbzBCrg7HCVXURcGTdYUBH1YEAl6FKb/ShV3eNIb5n7"
    "zzzJehQSjDAgVSARkJtLDYfEx44S9XNsHsttzLALYc+SN1u0l/9KZU4R6xa52s90PI8tn+Oq5GrXwNqlf/Pa+ib7yovMRhXKekCi"
    "h6SDFYKsx4udU2RKo40hlCpIMyJhMoIB2x+gLm4QPfcs9uWjoCJ6YVmyRKfdRXVaEPUxO6ZINLTNKtPhNexK5omZpK9OkJWPc/jS"
    "KsfD11hq7CdGE5qcV9efJkuHXNIdzg3bZFoXGChA6CKQptjmRcJOBxuGpKUy2Q03E0kriA3xicOEE1C2loGpcsm+wdX2GibC3aAH"
    "tIPXGYSnOdVbIQkqVGuLroULeTncPoUxOZnRTnkmhrkqKBqR9AEhF1KbJh0SSBuenCJIe+iiI5p+i6ASk2VdUrtJ05wkNwOwclRK"
    "W/2TzFykk25CydI3qW8+1tDMO/6OGLV3oRZWqkBulxRUZgiMweS561aOVkknc0ymaB6uUxqs1QxVh566yIX2cX+7qZOknCezm2id"
    "+VuzYFL+FhWxgi/4y8FhoCSdUMowEiU69xaOPJa0yAVVMBwxChO6pp+bPh27zuvrTzMzW4XSH0nNWSxdrHjuDBi134I/FFfxiNyI"
    "g64My+Jwd7Po00WYhH8Klyvue0dCJDLCAa1F2wE9u8F/1k8zHLzIB65toe0axqWk4Iiu93sK5ZwoPB+Rkm7ecSmIwoyzM9Pv7qDz"
    "utAro8WIANVqE/R7mHJCcHHdK29ZTDeFJKa9vobuXmQ4UCzNp1TiPqvNFJsberbJIO2QxHWa3dUtjljQOTFif/XqdsMMT7t777MH"
    "jqw++6ev7R6mnS3KXlg8pl0jRiMeOoesb98OI9pRcb/nyciYEY0I6oghAY2gwsPX3bP68RfuXXCsuL/55j8alXkHRMeIHO/3TEhG"
    "6dujuWtYxVyQjMkKwEozuZxDjox3nnte7WQWk1lWe+ePOU4oXy88f/DuW/Z/O3VAdFxQlPqcj15CHGuRNLh1d3sVwPSej5n62+R8"
    "WyB4YOGT6TffOHT32IALy38/++bJPxy4be/3rEe7lGDBBYu5Q/Y4EsWLSOHxyFNvxLb3gm05H+Xl4FWfsb9vvvTVbvf82tgAeZ59"
    "/oFH+u3Vu75wyy96c/U9VIKae63yiv1nOysukHW55+PkeyNG84mgwr76Ir9a+kZ/JbvwxR8ff/zQCGxveTldvO225A719V9OlWff"
    "p/NWY/XSy7V6POE4XKisw4P0PsFBqKSByXzbutVEkm+r6eUd9lau6k6F5dZaf+3Il4/9+k44UZBI/7zFgO2P8PZ6PliQNSEPwuEc"
    "iybzc7LitVzm/l3dv7b7ufyWUms8defGZQdve/4Lt+TSkLRgWRsAAAAASUVORK5CYII=")
APP_ICON_48 = (
    "iVBORw0KGgoAAAANSUhEUgAAADAAAAAwCAYAAABXAvmHAAAQKUlEQVR4XtVaW4xd11n+1trXc50z9lzsscd2bCeu07Q4ISS0BSqg"
    "rQREkJaCoHkoqoQolehD4aV9QBUgKigvBGhDUXmo2qIg2gAlEqmKo1JBc0EuJEZ2rJnYHs94POOZOXPOmXPbl7XQ/6+19tljm8Jr"
    "tzSzZ++111r/9fsva4Af8Ev8X/TXL+jZuL3xpOx2ftYT4QnpBQelgvCVgMw1pAJkBngakDng0XMObe/2neY7f0vfZBoehPYy907D"
    "V4DItRJJso00WY78+rda0bGv/8VnxPb3o/F/ZaBxST/g31h51ps7do4X37oNrF2H3liDVArINRNNd6k1bT65G2L2vQcRXXwHIFN2"
    "vrvTuMRU/Thmpt+CRrzATHW2l16Za57+0Gc/K5bvxcg9GWi+sPRx/8ipP5U7O1D/9FWopYvQ4xE0EUCraAVoPfkhhuidond0VxBa"
    "Q+cKADE7GRd2nL7jcVpH5fx9sU6uEHhVLMw/jh992ycwFR3G7vblj37hS2f/8k4m7mJg6huX/tC77y2fxPnnoc7/PVSaQkjB+whB"
    "+yqeRJtL4YjUTCQRofIcEua94HtuiaRxIjq37yfjzKwbz9w4rQNI7eGxsx/DIyc/gp3dK5/6/FfOfKbMxD4GWt++8QF54OjX1J99"
    "GnrtmqFYEBl0IyboL5IUaYKInhDnJMlaYsnfOe40YyRviM6N1Gk9HqfnEjNOs7nC4em341ff8VX0dq/+/J/87clvOCaISb7q/3Zr"
    "TtZmnsU/fw1Yu8pEgyQvBIQnoYkXSZ8LqxHyWsMcM1moiL4jVdEfbG98Z8ZYg3oyn4fteztfY/JM3zNzAljf/h5evvznqAezf/fJ"
    "968evIuBcG/4Zbm16ecv/qM1F9rNSp6ZMUww0UYlxXe8qTMzaYid6JYNjjVIAuV55CtO97Su9S0zbSIMUorZz8x/aenz6PVXQ632"
    "/nofAwv/oaty7vh79IvPG5Uy7SRhJznaTfAivIvVmzMrJrHwEWaXmac5xuzMOqxAqxEjHOtTdj+zvJE4Uc/CYHM16yid45WrX8Rs"
    "7fgTT/+Mjliu9CvZXH7K10Koa5edVg1Rlhi+W0fjixedSNpoxD1b0VrzMUQayaoycwWxgsGr8DH7PVHPxAvCMWXGobHauYAAQnbD"
    "5ScLBmR//D7RbkN3KGZogy6WSKN365C0hCOe0chAn7FVg06GG8e8NhIlSTIRTlUl4WjFUpxAtNUwrWctQNJOdv2dwXWMkx30x+s/"
    "VzAghLeANy9ZKHNqM2iwD00K9LBQakRnvysTYYhlG+bNS2bFIrXj1uaVsTfrGzRuHZ80Rxqy9sbrCYHrOy/DF/JIwYAPf06tXrVm"
    "YSCOFqEI64h2wckFnUIDDJkWTZgI8+zUz7Zc+IQVCpsPxRHrG05zbPN2Pju2+d6MG40QXWvd1+FDHJqYkNJCZLmZXNi6w+MyLhvc"
    "d5op7lrAkx5pku9Kk8XfTUzhO2WfYIVYj3bmSahFPmMlP0EvAzB5PoYv4BEDPnOhpRYlsxAeRVrKvkgGjhgLldaxTJpAzEhEXghP"
    "VhCEPrJ0BIk9ZGpgHd5GXJ7nfIh8w7235kTm6dCIFWokr0gDpJnMacbM80iYjgHKDgWnK2x00LmTCD3SZhaV+L1JI0g49D7wA8Th"
    "ATQqhxHKKrJxF93+KvpZhlQNDVG5Mwe7TsnRGZo5vbgb3RTNIyGSMI3dsTgpalO6UtIAIKzNK9Ivs2yw0TiSxXl6TUw4m5ceJ131"
    "+gKOLfwUjjbehtsb/4nl1ReQJXtQ2QgqI8laM6R16NnmUoY5+2x9xaCc0RT5CM9nXdt1KAcjpNRGA+wfnKtToGAfoBTZZYkmiyxs"
    "fd97wEOAuHIA9cYxzMz9EKQMcXTqHJrxPOKgAWumzDQlZYH2UfPraMg6akENvmZ8teZEwcoGUUYb5xvWga0GrHPBL2uA8nrK39lt"
    "lM11SDI2PZCcBjhJmDXoKYxqiCuzOLDwCITwecCTIeZrZ9DuXEUgA/YFqYEQPlreFKZkA5EI0U+72MU2uqqL+1uPYSZaYI3sDNbx"
    "xva/I0kHRhOWG0r8nJlxRmY1wE4sbGVExUmRcLGay+He2qA1pyCMEYRTiOtzqLdOQKSTLGGmehK1sIVeP0Yq9iDyHLWgjkPBEbyz"
    "+S4c9lr47u6/4vrIRzNuYS5ehELOVjtdOYSD8VGsp1dscCPNGOIdxJIPeFRnFE5MdleYCyA8m6ixA7mkxQYbMiPfg/QqiBozaB19"
    "BJ4XQCcG7EmPU+E8qv40Kn4do/E2a6IpprAYH8O52g+jCoWpVoBvtl/A7aSHEAIjh25KI/KiAoUKdHI+wjtQKVtigGpaQfRZFCIc"
    "h+9DkzNz9KBc2qAEXZ4fI67PIKofRm3mFHRKdpyx2itoshkdqtyPdmcJgawg0gIt/wBOxw9xnCBUORzO4uHKg3hdLMFDxOmC0hkL"
    "oap9NAXlajlyTyBLU2SKDNwQbTRQQiEqsAXhLAUpyv/jGKpeh641oP2QmYgIarXRSBRUENYXMHXiUQgvZPMZpdvwMUATTd5krnIK"
    "K34LfVFD1ffR9KdxuHJ8koIr4FztLIZZH6kXYk8MoHOywxyR30IjnCcIwigfoyuH2En2sJeSoZn4IJlZG8hERihhbSyKkE9NQS0e"
    "g5o9DB1VUVUe6Hs/BYIMiBCiFkyjMnuKic9Vii6WEQqFA3oOQA2t6DBq/gE0gxlUcslOWvOaEEZd7GuB8PBo9X7czNpIKccUKTxk"
    "6IeHMKgpIEuxpwa4PtrGlVxgNW2jL0xpui8OUPXvHFh5PvT0QSQ/+T5kjz6GeAhgDL5XRqX7CJAjsPn09q6il19DrICemkMDDzDE"
    "HqmegRp2UPMkTlQeNCkx5TLDNcx6MSIZo+XXcEiGiNQYkU4R5mPEjWlE1VP8TO9f2FvC57ZewpbfRz9NOVuWJlO0KESxy+U8ZIWe"
    "Bz1LkrSYaWOXe3aPXCHnKTa3XoJq3ESWSrTzJhbwAEv4UPwAhvE6agDmK4uM+QmGWEtXsDnK8Y7aWxEVpdmkAnTZqEvNj/pN1hZZ"
    "CfkKxSYfpVTCJ7gktCHsTxPIzi6C89+CPHUaITlTJjAeAz6Z3VgjSwWSkcJwnCDZXMFw+AYQ7UGpGH21gTG6iHUTU+EcZuNFHItj"
    "+IgBpBjLG/Dry7h4o4ed4RpOx0cxE7YQ5AkCZAhUimy8g4TQCxnG2QAXB7ewlQ+QiIwdmRjhJkChAdeEUjn0eAi5eQvB916Fd+UN"
    "ZEFIPSnEOdDPgYAiMPlMrqGTBBj1kNcGCOY8CFXFGG101RqmRJPNaCY6jroMIZQpC7vBJSjvGq4MdnBdSNwYb+JEk0wuN50+nWFr"
    "8Ca2dpchkCPVCdqjPjbyPQyyhAMT4ZFvYZ0DGUdi15Qajk1M2OvDD3yOuDQpiSpQR45hEIYI0gxy9Qa8Xgea+0YBZN4AhZuh6mBH"
    "XcGiPsvQW/OmIdnlUqSyjaG+iVRu4NZoiwkZKwm/Ome7D6bCuzHcxNrgGkNqrnICU4yzHJmcZLPE3CSZyxQkMeDShXECiQR6yBk1"
    "2276yP0MrXSlUQhxbBHBqytmkbwCCYVUjZGIHvbUJkb5Liq6hUhWAZWwAw/0NSTYQooOxtmYZqAfDjFQBJ82zmiNnhqjTem4LZZM"
    "q8V1K2wcsCbEyZynJPcquXPGFRDdqd1HbUGSq4LyAlMDEwSSw1eqtmKznTSlOOQnag8j0cZuYpizHRge68n/RiLa0Bgh10nRZnRd"
    "iCJHt9mq8etJV8IsqE0csJHYZqNakxlx/q2oPXhHZVbUwm4Nk6XSd5xgEROcq+fI9QhD7GJzdGkCYoQ+YpN/crSRiRELgyqxovvB"
    "kGbxzVmCS+mLVoypR8pxwGiA0wjizLT32AdsgxbUq7QEkybMe1d8KOgsMxHcfpNrMqMuuskNDNJtK0FggMvI9CZS1YNQGZsHByNb"
    "xppmsU1neJYxm4Ip17ljHohWE4mZAY7E1JMs5fumsDeSnWjA9oecpJxmXKJlm08j1UM338B65yJXUDn66MsLSHAbGkPOm9ga3X4u"
    "sli73t+hc60YV5E5HyjlQiYSl1rk1O5zfRnOEqn9Z2vYor40hYbpKpcqLmTIxBDd5CZe33wOvf4NnJxdgfaWkGMLSo1Mfki5OgvJ"
    "FlG2YOc2pM1rnc273qt7b3KhEgqJHFTWGyZcjcrlnutV0maubzPJSlkDLk9n5RipZNkYSdbBuLuNzmAFB6dHqMhd5Lprjm9Yk6V1"
    "rEMWZawh3daxpZaNdWgyZRJpAaMiS7uN2hHjWFyJuS6yNOYjAblzG2phsWhSifa2OQ9QCmp7aPo2ruMmgeHGFkajHD0NrO7mODlH"
    "BYNpp9/apahvyOwM1l2lXxTfu8Nblnjb2C0qDfN8PJpFpsbdggGMk40DrTP28IEkT41c21qx2vYuXYTY2YaOYyBJ4N1ag7KtDdVN"
    "0H9xFf6hChOR3e5Db4+NiUHjO5cUVreBeqQwSjTevDVBG/KXV1eew2ztBDPUHq6jO9womNlHvEWjhypHkKtkvWBAKvHiwekzTxDa"
    "KMJZIRniuBbmjpiEThP4N1dMn4bHTWet+K4zQtodGZ/g1ozpIpDElRBYullqFLhzAtuZGyZdXB//1z5NFOcJtpXinmnJh6pH8Frv"
    "6vkChQ62Hv5iiBCN6iInSiRZc1zkWiC5yVYJ+hicyuPmGMmdfdEGpgCnkxhj68Uxk0WZfd1tU7qXiC/ZvDs3sOP0fCKeR6ihH/bv"
    "+6uCgS/8kei0N177zrkHf503Mz1RR4SJCy4ym3EToRnH+ZjJtl74+Cgz3zPz9tjIrlc4enEecG+cNxHcReCyQwv8zpEncHHw5rcX"
    "v/vLVKlMjpgaUfODJxfem5858WTRNmQm+MyKJDzB7aKtWJyR2VNG1250kdzhfKk75s4VJicxd+N8QXxZMwA+NPMu/HjjdD6l1Qcd"
    "UBVnZM88c3pz6/brH3n3239Xz7XOGslyh8wS7yKyzX0mkrcQazVRjLO52P5jcWxUkmwRvGyL3nU9SrlPcd4gBB6qHsOnj75fv9Zb"
    "/vDjr3yqOPwuGKDry8++80t7nWt/8NRPPIfHT/9G0Vrn00S2advQLSRvcidj865rPTlW4qsUQQuH3Ef83Thftnm6fnP+vXj+7G9j"
    "qb/6+79w4fe+4qTPy5cf3PXxX7z80bnafZ/b6VwRz134LbSH14uDtntKqnRcVKQZJcnuG3cHfOXxO3De2hmOx3N4+r5fw1srh/TS"
    "cP1jP/bSJ565k957MkDXH39Yn2p3l/9mvnr8R/aGN9EZXsdufwWd0U1u63FCxSjhugSTLNFli3TnBr1tlXMEtQcoVJjzezYd+ncD"
    "kyYvhC0cDw/iRHQAC0EDy4O1l89W5p9qnf+V//+/GpSvp3+pN9vJbj45Hnd+OhLiVCiDGZ+6RyrnBqvQGTeZPG1QiXIUruPynNt/"
    "RDA/23YgMU/zqHTk+Yq+o2Qygyeg0nywnet0+aCsfvN0NPMPzX/5wPf9Z48f+Ot/ABserw4/lj4NAAAAAElFTkSuQmCC")
APP_ICON_96 = (
    "iVBORw0KGgoAAAANSUhEUgAAAGAAAABgCAYAAADimHc4AAAwKElEQVR4Xu19a7BmWVnes/blu51bd5/u6eme7plhxukwSEa5RRFh"
    "QpGQMhU1GnDUMKYkURMkP/IjZWlKhYqVi4qpiFqRUFgGk1gZoZQypBRQgaCAKIGBYYBhbn2/nj6X77ZvK/Xe1l77O+f09Awaf4Q9"
    "NbX7u+z97b3e933e533Wu/YBvrZ9bfv/eXN/mTd/28f9CQAnnMcgsx+qAP637W/0fvydv+Djskp/eK/fsOtLMMuAM+/8MXfmL2uc"
    "/kIMcOjLfjWZ4G8m5898L5LslUl/aT0drQxdAzgPJB5Y/Le9t+eevk/H6fF0bOd70Wedc9vvLR63x/cXf5d/034numb7XjXbHJez"
    "nSvw9YcPLN/+W7MZ/uhdP+u2v1rDfFUGOPSwf8CNd/51Mly+Z9cg0c3Q1dWy3/Pz+Kaj76d0XAOkXvb7GmuP83a+T58/w+/Hv8O/"
    "e5Pfp+utiu1H82TlX739Z917n6shnpMBDnzOf0My3v51N1z5hnhwmkf+HPXnPgF/5SL8bAI/HcNPtgHv4RzvAHh5Tf/iNzwPArsg"
    "7X1jX9S9fp+/Sl+Q45z30fFkSTKWHhudn76nPxzO7Zvo9/nzRq6HzgM5t7zv0R8cQJ4toZevYHX5JO64/W/j5PH7OxE6n258ejA8"
    "+OB/+Pfu88/WEM/aAGsfePpX0mMn/5l5NM6fQfOx30P18CfgygKN90ic0z2NiUeSyM05OHi+WQffNGKUsGfr8CA6Or5pkMDLeWhY"
    "6vj7buH1wuc6mA5kJP29zvHd7yd0nTX9Hl13g4SMy0b1QE14Fl1v3aDXG+HOE6/FC089iAPLzwsRurX1xC+/4513vfnZGOGmDTB6"
    "xB/rXb7wiWT91pOM55fOo/7Ae9F8/lPiWTya5Mni1OLrrafRoJsHB4+MPVdcu/2/81o9tOP5ZCyNII6absTYufgGKTLoaszzea8R"
    "pBFgv9dGjF1Le7xcL0UqfSaRePfJ1+IlL3gTDi7dybC0s3P2ybXl27753/xHd/FmDHFTBlj7+PXXubz335L+MKcf8e//H6g/8j/h"
    "EvJUD8cuTpmLPIVey57e5s/V89nDyLPZFgpLNDgMH2I1jgiFGY4A8swFD+xEDnuoHE/viyffnOfzeeh4OgFHHO1qfr/1/DqKWK+R"
    "JxHRRg5w3z0/iG954b/gnFNV43lTlQ/8/DsP/s4zGeEZDbD6vkfelNx97y8z1k9naN79djRf+Zx4fHB3F/2TYGYR8+ljGhTNATpY"
    "rQcbTotnyRfbaKDzyaDq58ETb+z5Ysyu58t5G3ZkOV/82/ZaYMvykThL7PnmJFHO8cDJW16Bb3vp29BPlxiWzl/5Pz/yjode9I4b"
    "GeGGBjj4qL/Pz8o/T7I8xeWL8O/6eTRXL4mH0xjp3l5Lom0jQDxfjREwmHKEeLq4rHgwf85jbwmxzRX8/T0wPCTeBTii35XIiSLK"
    "ck18Hs5F5OFRLuLP7X3D/q7nW+TYcW3kOBwY3om///L/hLXBCfi6qLOk96Kfeod7eD8j7GuAlS/6w9nO9EnXHy658Rj1L/4U/MYV"
    "GTT2ft34LikYyNcsEBR2zKMjPA0eaawl9vo9PN/YjmD5Hpi/y4ONLYnHdhOysaf9IkeNzhGiHh9HUIgcySny21HuUiOvDo7jDa98"
    "D4bpKopye3OYrNzzE7/mLu9lBKbqe23p+fO/x4NfNWh+7W3w166IZwiOyBZHAg0+vWZbEGDQXgwlewfHqUIjxHJGlLAl6sWM8nG8"
    "p+P0Zs0B1OhiHYo0ZVl6XHhtv8u+0roJX5exL45UyVESuXR/dr10nEaG/g6dhgdPI5aP19y3NT2L3/7EP6WEhEGysrY1PbdvnbCn"
    "AQ597Oprk8PHXkwJt3nPu9A89ZgMjg4yX52yne7NOjFKZIxgJIYniR6BJbnJrpHMiJpQ1UgM+QwL/I/Asqy+UG8I52Xqq3BIwyQY"
    "HjuPnIeNQV+01/Q2O5X8PtUl9ruOzqPewnuyHXuX/q4epziKcxufxgcefgvnggO949/6k68/f//NRQCNUpr9F6aaj34WzZ9+WAYp"
    "TqwJ/ahGAA1W8Hy+ImZFYXDVM/QeJSLsJpWqLnp+xzhcV2jClH+09xEGWXKHGBfCvoJx24jjxGoRueD5wSmMnfGJNAI4ojUxC9pq"
    "5EiiNs83ZxJnbfDZMw/hycv/m708ddm7PcgDu9uuCDj46fJH3Gj1KFmuev9vymCop9jFWbjKILeDzac3WDB4Ug+R1+p5zPwsZ4hH"
    "ixGNPSml1dxCkRBuOs4/CxEkFFgH3yrtEDkt/JjzqDXaCGHqrJHJCVgjR2FL9uoDkuElArSeYSMKGoaI+cMv/RzXByu99ZM///3l"
    "G5/RAMl8/pM0+P6znwQuntaTClYG9tPmXWEtenOth+lFmMeGCIrCWz0pGIUv2mBJPEzQoYWrYEQZht05gzFYUMUiMy4SA7W0uiE2"
    "kuYYrlui42VQLXIsB9l1kfNJBFiEB5jSnHFx8xF8+dIH4HyDqtr6qRsa4MCn/Z3JaPk4Y/+ffFA8JQr/VkMJUKcJU9mGeYjWNuYZ"
    "ocjSmwkpJAxua0Sj3zSKnAN0kNjxI4/XC1OnkONp8MRXqG7QnCE3oLDAodYWjVHEtVRancSO50g1DUq9RnNRuJ8AW5oz+LyaMxKH"
    "T53+r1zHjLLV29/+vePjsRE6EJTWxQOs8cymaB7/QhtOC2Ec+L56olysVOlCxYjCaYUawYl8Xwc7GEM9XCmj5IxWE2ojRS+7kwgj"
    "mIhYEmtRxlbERyK2Y9pOzLaiOsCux47XSr4jo3AJ3MKTwF7rhDJewproe09ufBzzcouNUKN6YF8DJOPxPyL4aT73ZzwQbUVrg2Yw"
    "YVjdqpM0+sYO2iJLR83kBR2NcF7zwOBRmhsiDzPMFWxVFhQdFyimOYEKgVYEGlrFbCcYWQdNAkdkFaG+beRxIo4jx6grB5YVi+L5"
    "YoSY5Ukuq5saj139CMNQWW0/uH8ELK89nyKgfkQMECiYhr9AeiSMWW4IRY96Pju6Vrh2M8wiVLNh+qwXqwUxswnz1Ih12SDJIGgF"
    "bbnCtCfFbJGk2iJQjBZrTTa4GrEKr+3xooZ2MF8jxZKL1S8B86OIFs0qEiD5fuS+Hr30QSQ0NZgsvWBPAxz8lF9zPmH08GcfV5BX"
    "Dw/3EGFyoH5aPNmeYcg0Gx304BmtUeTm7XXs+UYz7LwxW2ojj483GFFjcg6wnBEobov5IXI4cVpAtZgvCVhZn12GJBfJHQaTgfUI"
    "2wkSvFZnFqjCtoQlndv+AlfXeZL1f/WHfW5GCDlgCByzyRU/3W4TaEhUohbSxgVpuBjz3Bbzw+CqkcTzTeAyFdQoW+z5yi74QCtw"
    "24gLnq+DL4w0SsSaZYwhijV2Y74c3zoDJ2y09UaAO7MCY76eRwfAKCdFAOccVlOlOosji+87cRjPrnIOYHfa3Lx9lwEccIwTcF3D"
    "z6ZS0PE1SkKRm5dBY3YSPN8+j3X3CG5YMrFcEQ3m4vGx5wfWYjknStxGv0MRZhWyygUagAabhtkGb4FNRTyfPVfvSyIgcORwfIBF"
    "/mIX8xm2NAdI8WYRTQMqETCtaWawZiMkrglMqGVB09kJfrG9qXlLJFhLNEHzoESlWM48PR5s9Rib1JDcINJvwHLyfLrCIEkHl+my"
    "q0jybQfLKtN2L+xEeDh7cqTNtEa2SjqCSxoIHqwW8+1+gudbQg71TOxMmrB1PMhpwnhYJIfIkfsfF1c4ESeNP7YrApJskLL8UDdt"
    "eInjdhJvUAedF8xleV1nmHROliOFWVSE+aoqCluK6osQOTo4nsKZXiR8fu9N44mFOkvgxorkQiUylbdHiXxvbUdYTzeyjedHTqHO"
    "ZhEqsoT8vmhVkvKUmUaVsdUhLXur67lEgPejXQbgqKPrj7SQ4NEWrvSDjOEm9erkhnmkRUAH+7uSsCQyk3qjhCsKHuNplto+Q+oc"
    "EpeiEZ0jsCWrNC2y4gi1GbjFnCHGV+3GKlzTmiLC0MV8hdtAQATr6Tx0rdyFYXPfmnPE8805zNkkh9IYptx+IVuAoJSMri0gLZVq"
    "sTtUxOap6hkhwSr7iQe/nYPVSDD2YLo+eziZwyGlwUeCNO3BuVz3meyRIktSoYcuVfajsBKxlVYqVu0oTO5ohdqJHOP3WkRZ5Wo8"
    "XyNT5Iu4/qEiL8L8QJLEKLE2FIRDPZ7hh17wNOiiAcgaPIgWbcpSIuplgx1gIyRCw0aa/tPpvuD5Mi1ofDiukDlyHCmF5FMJMtdD"
    "6nL0siHydMRTe5nrI8sG/H6aZtyx4Fy6iyW1ky9KGCw1dBJ4SyTY8yMnku8poRB6pQlVndDmGyKebx4fuj6MIQTYiZyEoIdbXhrp"
    "P9ItdAxSQ5J1hLUajamXpk62la3x40AZlTZJBER9N506QS2vezptxoOfIklzZC5HkvbJFGwUcgafloydjU9R1TN4FqpK9TS66HgS"
    "Rvl9oMbm+e30Zuw0HIhczJls0O7FySIWprCjKKiBItoST+LoeWTTJKd1hUQin0EiQHMWbcEAgk+RlGvqJ5+cqJRQqlbbaSfeAy9f"
    "6Ipo+XDkWQvlP91RmuZIkz7yfITMDZBnYgSWxOs56nqGAmMdvJppY12WUU5oBzEIY2FuN+5H6jqH+Ix6fvi+GpHnqE0itz4kxX7y"
    "jVpYD/cRcR1A3RTtDFuYQQszbIIEYoSbiACzNPNaHvy2GAmwZOpkwNpWvmA/CJhvns98VHk2Ib5DmmRIkhxZTrCzhEFvFXk6RIac"
    "Hamu5ijLHTgvdMOnFarGo0lrnT5UFmYyCVPj2PMVBjpw2fL0VjiLisDFnBFgTNiRqK46fRlNY1qFbJhvni/EhRxccwDBzSIEES6F"
    "RjDGcp1ZorEz9c+0kmg6USLE+oES6V4I03oLnq8XT56VOuknSlyGPBvI4A8OoJ+t4fjRl+GWlXu50+7atUdx5uqnmCAgr4G6QJOU"
    "cDUBFwld1mWxu/uCr9M82RIwX99uzw/aVfBYY2+REElGjLoqaP6Bui8kY0hH767fY+PR++L5bARNMR0IYqvHLIibrgyXQrS31FQT"
    "joRxOyG+L+abfBAQkjkPY3+SDNDrLSHPV7G6egcOr9+HpAayJsdtB1+C8fQSrtUVmmaOKp0ibebwaYGyEhjqYD695uYsiZiE2JNi"
    "NbPmzMFX1IqSoqkph7SwJJitkywdzG/hlnNOaJ807UnHRXOGCIsRZday4oYsiG5YtKC2b0eUuUi70eLKqKbBTKdOiFmPsgErZqwd"
    "UCKI4Eewv9cbIsuXMeitYP3IfUrDdO4VwK3Lz8cgXUYvW0KeDjhZU6FG9QF7VUj0Iomn9L5zJHwh9xl6rode00OOHvImRZ7lHD3M"
    "vhq3p3ZlkRCU6KhOkJk3pbqRViZxYMTF2Fhc4UuBujcLohvhFnHDNk285mEdndsaZe3mjedbpES8Xz0+GIuxH8jSDHAZY3+ajdDL"
    "lzFcOorh0i28eEM8U2yxNjiOfraEshihSIcoma5mqJsCzhMM6TRkDaQUVTQJ7jNkLkWaJcgofwh+gP/zJWrnUKJip2hqAuiu54ta"
    "Gt9XC6fEelrnswhiXAvTnib4GTwzn9IOv2TPHEAREGBCEq50N5i+bl3LMnFtkxfSGyowZO/vx4ZCi0iawiMTfp8O0MsJfkZYPfL8"
    "ULu0ejuQJ32s9o5jXmwhK/rIiKqWGdIkodYbrpZpTLiY8/T9HrImwyDpoUdFHMEc5zKPsixQ+RIzP2VSV9Ag1x5HR/fg1tHtGKUr"
    "SKwog8e03Mb12QU8vvEZ+KRUzCc/1wYAxfbAemrpLQ2StLEsrrilDoi3QENtUQR5lEmv1irezoy1soK0oKu6SVCqRul4hmGkhiHR"
    "R6po0ThkOXH+HtJ8hCQbor90GIOlo9zcajTayg5C2kOjE7g+eQK9dIASPWRJD2VFUJOiZpVRxOgUVE9kGGVDjNwAw3SI3OfIMjJW"
    "hTKbY1bPkMFh0pDnN1ge3op7Vr+RK1wGkUCxHYb5CobpMop6jqeuf1buz+bEWYhTrI9lEoMdaRwKavINI4A1DRY3W+2jy+OFtUh9"
    "IHurABN+TZY3LVa2UJSRsWoPl9IvJEh18LN8gDwfIustYeXwqdAPJAe2OYBervaOIk+GyJMBRwBBEGG8REDCBVqKDL0kw9ANMHJD"
    "rGSrWMIIo3SA9fwQrpdXMatmmLptbBP2l1SJV7h1eIJ/g+E3nqiPZt5uHd2Jpzc/G4zDCMCXaXWE1AE2N92pQ0IFrhGwFwviZKYs"
    "KEjFXhJUKyXrj0UzZcYK1PU74WVGkOYlgQcyAskKXPGmI6T5EvrDgxiunYCvdNCDWqrsgnJG0sda7yjm8w1kyQC566NgxM9QcQRQ"
    "Uk6Qux76boClZBWrySpu65/Aq9degyGxnmaGj259GKdnZ5DOHbyr0bgaS+kyG7Gqq2hGzPqYBF4p+YeIjmb4Ws9vE3PH87V447FQ"
    "CspwqFtblCkLkiq5Xf4jEnM7A2Yt3636qEWFTaIwbohKKtI1ydva75NkcC6Dy3tIyPv7I2S9IZaPnIoixkKn24VI28HBSR54ygnE"
    "oHIW6ojMZmyKnKICOYbpCMvpCKvZGl68/HJmQbT1khzfsvQ3cChdw1q2irVsBUtszJzzSJY6uMa0mqgZjEuhJGoAiDzfEjJ3ZagW"
    "pvpMRxtS5VNywD5inMHQosQbC1qe1UAHn6SCmKRO8muZcOMZIFI8khSeIIleO2pXTIEkRUIyQ9pHxtg/Qj48gMGBkxJASinpH1U9"
    "7eQA2igCslS8n6BINKOcoY+oJ2F9Pxlg4IYYZSs4kh/FwXxd57sEu5fTJbxk6T4cSFexlq5gOV3GkAgqUdcmRUpaMSV0QoPG8ULB"
    "8H/tkPsUaePQ8ymyhrQcxxSeaK2Qm+4MYrxZHbCvFKHtOIomBDfWXJTIOjrCcIYRGXSkItVKslDPZe+PWjMU+8lLs14faTZA1l9B"
    "2l9Cb7CE0ZF7+HytCksDVaGYX0e/R57Lt8aDR55/IL8Vs3SDVdLcDVCBpk9rvjliO8R7KAKGbogTg69rI8s82nvcNTiJS7MLqFCw"
    "1jRMe0h8CucalJQFyLmo5pEcHeqeQZrr3C9J4jXDKhdzGVCXNTscVca8bypxQDM/w5apoSpqxmKcsSCWpE091D4/mYgmT06BXDzb"
    "Z5JQmbty8o0MofSFPEcSUIKEeH/SRzZYQdpbRtZfRTZYxWj9zhCRdopZscWKZ1lO0HMrMoiauA4NTuLa+An0kgFmRDezHlxRUXAh"
    "Rx99YlToY5CMcEvvtjayNKHaJM2Llu/F9esbaPICy74Pl/T4ejNi6Tx4CqMsfYvOv5zkoT4gOG0qCpUMVV2jzhJUTSV7rtBFJQ3t"
    "uIQCC0JcxwC2vpa0FXZinm7TxtssgScvzXP4LAP6ffgkA7JM4IUu0jy/8RiE/hjB/pzoEkUAF11LyIYHkA5WMDz61wA6j0Ii62hN"
    "hcJvIO0BZbMNDzGABDfB0DH0kiEbgJJt5XtIsophYJDS0MvgH+4dRy/pczQZ6WhZHTBKBvjGpVP4s50ZRsmQi8Je4lE0DjU3Cisj"
    "qUjWoPtrcDhZ4Z5/wnoWBnPq96zQZA3mTcmkYEb7NEVZCiTUJmRqEUbG5Llf3XbJ0QnDhxZd5AUEN4Tn/R6QD+CHA/jeQIyQ9xjX"
    "KSKGdELJu6EXimfZSHKgSHGSNElyyHoryAYHMFi/XSbsdaN/znEVdT7laniOOXxzFFa80+fE/1fzo5jONzgPEOaXdYM8dchBr8k4"
    "fdw6uKNdpWnnj2a2yBq3947hcn4RZZJzdBcOKHn6UyOAWk4SmmASKfl4viZVLMFq1qCualS9GgUVdnWJMYvmDhOq5FMR4BiOVAyy"
    "OiDeOhMyNmdJfJgXH6YaNHkG5H1geQl+tAy/tAQ/HMLnffiUmA1RPJ28qAHmHHQRZD9KVBQhpMGkfS6kKAqGh+5CkvXgVdanjbx1"
    "XJ8D/BwZT+znmPkN9HC4UyEfHpzEBhVlbog6GbKymlEEZEvoUwJOV3AwP9J6vgKRNNmKcGiTJfeNTuFLxXl+r4RDlZYS3eTpzGwa"
    "pMwEG9yeHYQjykvZt2zQ9BqUvsS8KbCNObb8DDmvV/RoKCekKZpKqK00DEsOoIp4VwSwHM1RJxWuaCPscjzIfjCAHy2hWVuDX1lF"
    "c+QocHAdAzJAQ991QEUz/rLPa8dVLQ0MaTHEHFJPSZIoYw+DQydCuW45aVKex9xvIq1L6TjwPUz8RazicMgBNKoCQyP0kxF8NkNV"
    "kPAGDPwQg3QJR3onuVDz5A2aBktfYVJs4Jb8gBpTiMIwHeCu/DAmfsYOQIWZayinNLwnukFRQEY4PLyDqgkkZJxeDY8KdV3jfLWJ"
    "M8kmepQLi4brkiKrURJ8mWIg3WzCgNrpgD0igCo8T128ooryGsJeDk+MZGkEv7yC4nUPoDm0zt49K0WmT3Wf0b4C0kr29JqNEH+P"
    "Ci6aVayjeWtfY3v+FTTYRu0LVWf7mDZ0LadkgkZHk9lQ7xiqcge+niNnwQ0Y0TxyMsAtA6G1YUaL2p3qbUzqMfpwWM+XVeWVSDiY"
    "jnC4IXmDBrqSvdc9vUaN1NXIVu+Vz6Hf0z159rlqG2+78jHMkwKTtMC4KmS6lYtZiwApxoTAy9bRguyJJhwAFIXaKsJyXJ6jzvto"
    "bjvBg2+eFVRLE/pbKUc2kxX0g25CbCvd7c0nMS834LMJ0MyRe4d5PUDWOEzdZfShzWQqdK33T2J7chYurdCQeRow/Cynh7Car7Py"
    "af07dBsb5QZqP2NBbzm5A6Mk056udu1Z6MgzEUqmtjrwJ28oLVOth944nq3gnt46NuspejU1GBCfKpid8Xw7pUGDnyjvtTkgeipJ"
    "6IiLFqxZmwtFQGezijXUAcab9Vt7VLTG6618oDeuXXwYzeomXDIBJQaCNMLbwmfYwTmseTWAnm8tO4pBtszQ4Kn+dR6jpI9bBrer"
    "57fG3am3sVVt8YROUpd4zD+O+0b3CKzZxLnOHcuY6yBHPhRwUo3STj+2o3koGTEEM2uyAdFVvayG3qgOCFoQQxWZNqVyFC5vwBJr"
    "XaMpK6RPPY6yvp/ZkXl4XMGGCAiuHqmHrU06ev+185/BdPs83HCO1BWs2XifSTcxepjUF9G4gsSEcBzB0MH8GLYJxjBHzwFHhwmO"
    "Do5HjbOyldkF9IebuLQ1ZUV0u7qGJZfh1OB21bKi5qvgHZHn643K9ZtxYs1ZPvn8/AKKpqHMwOIg59JKHwajEBFXwR0IMi2I5WAe"
    "RV2ITEaoKvj5DMlsgub6dfR/+72o7vsGTsJJ7bhkZ9ZDx5LCWDs0FdEwh7r0jOcVfa7YT9/zZYO6KHH9wpexffYzKCfXkdGa5KwQ"
    "BkKyABJUnqrdOSbNZQxwW2ee4EB+jJ7ZA4cBVvs1blkaIa2WuDKWoSLZpMY8exqjfAP9coqzGwVHzaeqTVydX8Kp4UmsJtQEQDMU"
    "LbZTouXXlAso8RKk1WN5n5iQr5FSkvcVLpRb+OjOk7hSTbDjZ5hSje0bEI2nHg4OtKgvKNmrDjAWZNOHLNnRQFC3dFHAzWbA9rbo"
    "33WN3pVLaPIBhlSYcbUokyJFA/RojkPoMg922njGcgrbtPZoqhopWaQo4OcTlNNtNLNtNGWCpFep8XOk1Avkh6ibGcPQQTJAFFHL"
    "2WFs52eRVBUbIPPHwmSIRKJHkVxGgR3UbgvD5S1cvVjy4OUuwXa5gS+Ov4g7lk9hOVtGxny/QcqPORAyQsYkISZpGpy5/jAS+g5P"
    "xJNpK5R1iamfY6ua4Xo9xWY1x7guUDTUvUF5SL7JfUFWjO3Hgqw3lLkyVXqUA8pS9H83FlmhqpEUc/jxGGnew4wmvZMUA05ICbfd"
    "EZ/OayJpDllNXuBQ1Z6ZClGzlFYMlhUJKPDzKepiiqoYY1APmH6SwajPhnywxgyVm2PcXASdGZ7EN0FkSnTL6TqaZgc9VyHz6yrK"
    "2lJTYJI8jSbZQYktILuOjbKAa0pWP3tU/SLBSn0cBamhjEQy+DZYNNgiMzZ4qriqglrD40AwU1Lly/ULXWOBTd3PvLbPcAbW9QdW"
    "B0QTAi0L4qpV6oCQQKqGizGUc5lQp4sp57J+IO9JEUa5wCWYg3i45iqBPuls0z17JGFt41FRqDQNmqqEq0o01QxNOUdFvNlqCu5b"
    "mDNzqcgImGPHX8Qhp/WDIuVSeoDL/8wti3Dn6jBpUvs5pjiL0o9RYQdVsoWtqoCvKQpodo5oYI7DzQ7qJhethgU4D8fhK/Ah+m+D"
    "M8VVLfUlMiiSycfJCPOmwtRXXBHT1ZKoVxMMaSTqADxDZxwXYzqKOunAM1nESam1uieDluQzlp+ppYRnR1kLAgqVYv3SMrJDR+AH"
    "Q44Gdlk6TzFFtrGBdPOqdJJ5gqOCpQ86b6/J4WuqrCnoCdJKVL4gFEflZ9jx53DIn+iwp36yhBKbyLDSrjNW48zSc6jcFLWboOL/"
    "x5hUZNSS1cysSTjnbTVEfUdSoepKF1n5QhCvva0ALhRbXNxxtwirngS1NXxCi+8alI5YGxVnFP2SA1pKq7ql9aTq1u0N5UIhaq3m"
    "x3c5Zj8sS8x12rGgfh7V+fluozm20TKqu+5GFTgmVcL6lWGOanUVaTVDduGcdLb5hgeDvKUiT6ZhZFZCCbhEjQKln6JyM+wwGyKK"
    "St4qzkhzwtRJl7phNG8hd7eDx9GQATBB7cccTUVToKK+Iu9RkJm9w7ico58WYSWqLfrgfiINY/q96/WOnNg6/Sgxky1Y8yFYJbPJ"
    "fxojnaFp5wP2kyLovq13M2o4TRLSNhwcNTWRukgCHFWytoBO+TS5Zn3rCeonbPvjvUdlRZrQATRHDsM//VhY/sQNq7xyRqBJeqoq"
    "JK5CE0WAwdA6wVBE1kbp6gL2k66zhcJdQ40pDzxFUZPMUZDMQa0pZRlWNZKMPKeMFXo/22VPJKuwi3mPSUUMzVpSoulZlRsEbeX7"
    "jbPlWG1hZLkktsquCODHFHT66rXlhKCm1EfI1AwsMikTNiVbgwHXD3tvcjUNqahEk6zLws7EjwHzvK5WBOCK4cJgiNB1y2BIf4AG"
    "TSZTWuwn754lZ9GQ55MB3AQNKaueNKYaNXXZOcJo0nk8KpJeGKzpuh1Ho4J2pEF5Ft6kLVoSpnVH8GQVE4N2iawGaDvWJNuHvqB9"
    "piRtlSQfbLP+bGlZWWJPoOJx5A4vYkvEcWQv/fI289NWfjYTZCyAEndo09Pjw2Ju7Z+RGSyCJgKKOUr2YqKjFzgq2M+srVDhrp10"
    "ASbucdQEP54Gf4YGBVNrlprJT/V3JNI14YZH1+jw6aDS5IzkOmlao9dG+gjnxRmtPbOFFzmNvo5mxOKtLcy0N5QngrQBlTvA7LV2"
    "zAXBn27D9AnrhLMlp+waUQIKy3vsp4XmhTVdlKD5WqNFIZSYecKf2LYYgdmQm2FzfDbkAGv5MKpHtijdFVTYYu+nHNB44mgSTeRY"
    "0lJO12+yg0SmdT2004ixrmL9P+r5oVLWFvaoi6K9SwsN0U8sAVMxZ1swAE8wcm9o2yHHrED73zkC1KIiqdpaL8U6Wxljg2h7g5fw"
    "fvz97soZm7HiWo8M4BvUlAeI1vk5SieRcH3yZJQDWs+zCJi6p1FhIgnYz4Ck5MEXo9rgqy7frkRU1In39kA/GXyDlXhmTe7PjCC2"
    "W/R8aU3Ze4VMpy2l0x1NHsqDrL2i9FoHO6wTjlu4bXmSerJcuz2d0DrO9CZ00NolroqJoQHWHjlDeaLmHMARQDWBm2NrfIb7QsXB"
    "bBGFwADxyql/Ap5wv5nAuxnDGKVlwn+CtTB5pA20C3Knqp0GHzr4oW3TtK3osQfqDgEWFzzfnK9dH3DDHKCrIK2PnS5a54hZqCNh"
    "zjw3GnRRFc2jo67q4PmRZ7BEIZ291lfTwlRrLBoDajsk+CAYIkghSlrWE2xOT7c5IFS+DnOcQ5NscwR4giCKAIYwrTuCJLywHMli"
    "KvQ1Kf5og64s2rBE22J+a7z9Pd/0Oy7yFtaIhQig5lxpwYgWNWgOaBdN63ReDCNmhOAo0QMr1NDWrBWKkkAfbEW9PX9Tf1+NRjBE"
    "3kVZgCCEYQhTzMptXB0/1gpzBkM05O4xVM0Ynipfwn9qPSHqzIlTeH9Y+R/4vD39cAHzzVOZ5thY3zzmB5YXnM8Wc+yRA9r5gHax"
    "RQfLlDZ2eLCyJen8FjYUHuGymAtibGXG2vJpuTkr2tuETDmIhp8SMcEIwU/hJ5hXO7iy/RUU9USnNQUOiHbO3FfQJFuo/Y5EAEhG"
    "ocUdpEzJ3K7MCcejali/iPlRv1Mnp3UxX5JDlDtshX2nbUpyAAt7EQ3qJGExgnoIP8A6uLAtBJA4C6sQ40XYunIkYKO2toRriwR2"
    "8/gQAbaQjthRy4YscqguoAqYckDpJpgW1zGZX8MTGx9rG2IdsI0/RgWa+dpEDap8p3CeijkV5bUOkfuyR+uo9++B+TIlaKQo8vwF"
    "zNdkpMlB9hGTDUWiFLlcOgcTdAox0t1EC1I+zxit82ncJ6TwFC3tFOoZP7pRWU7kyUEj7jTO61MJbfCj78dfo04zasirSWNBgcKN"
    "4cspUu/wxLU/xnh6AbcM78Bw8DAG/XOo/QYabKJ2Y8DPmIImiTThyqBEvawcwZGTRQnXYCcIk8bzdfKG86w5WXTBbWu73XbLkm64"
    "TrhdH6DwEGGeJCLlwVEXsE3jhUXOlFg7z4hQQ3eoXRSuLD9wRRGeNMX1g/2cSEKoWZ+nTDBnDK/K66xG0vrh2XwTZ69/BvfdXiAj"
    "6kmT+iQ9e9J/5gxhfF3UOBsSa+vZbQOt6iS0KToFWmORE8A8Dozdnt9ivuY0pap0HoGcPSbleUaMszSXJKZHiQcEz9dlPGaEsFYq"
    "WuxsnhEmkaNJ43CxdFryyPh8+lSVMPjtyhxukWF90XEiLqptVkrLZIosyZH4hJujakdK55TqYDR+AueoYpZlSB0CwGMQs7CWaupY"
    "d+BEfT2gVFuvtIN/I883WL5hBCTAnFgQTXJ0PCVgvi5bUuFNEu/CegGreJmPR1NX5nEWvtox13p+9NTETu7QQeLkmYgS6jyKaiw5"
    "IZnwihiKClI5SeOhlfU8p0wzEjy5r4pmiLzYY201o9KUVgKKaI8piW1A7Mfz2yIs9nyrT2hGm1Yx8PVQac5bLEVcokp40D8sD3DQ"
    "1Y72fH3GSoaHdi+oJNSOEw/98GRHrjRKsOHmrT6gP2+ilTV3GbPc4YEJzXhFjznTxMg7Ftsa1NMp6mqGeb3DhpjMNzGtrmNrvM0z"
    "X01N2E9FWiHQSQlYtaudmf29gIiF1TVm1XYLO22NHa0WAWYVNR3emO0I6xF4C8Kc2pbG6JZ81RZphD/uEAyQARcpAqgZvN9fCdQw"
    "DDKd1TSbID/oj/HktLKXjWshce0Ke4Ved/WyBpZRUVEdyyvTqLgyFqVrtvhPzDQoL01Q1aTdFyjKKapmgqKc4NymyA6euypkwsVW"
    "8tignt+wRRdt4qX72phcMJRpG5li1sbfOb+v5++H+YIEMhwHe8tKQ0Fzzhd2RUBeSgSQEYaDdYEXpaTMx4ME2z4vRx5RExVT1EZ7"
    "9jSyJ78StJM2LEXYoz99kn/pC7qYWvpy5Pw1mtM7KL64EdhF+6gY0dnrC2NMPn+RL7IqaZAr1BUNeIEvninxuadq+KaEo6oySnS0"
    "nb7c4JNfbp/qGFb+ALi08xU8fU0W4EVJwMYIV8an8fiVT0aRHC1fiqTorudHVNQBR7LVoArXaEIEtIK+9+6H3+obqgM+/pEfx5OP"
    "vz9cSygQOZvLE6PC1plsiR4dFb8fSEdXuArnCayj+9gy86wORbVBsogLOpkVUTaIC3DBr/WHgnrbOn6QlJXv77nFhCLauuMj9UJn"
    "88B3Hf5m/Lvn/QBj4G0f+gdhrXabA5zzTTF+lAbjtuOv1OX44vn2N1nkoaat7m8PH5LiQhOp7k0bsjVlMebz+ei8qgmFudiQU/TP"
    "jrCkLRpOC3tKdTvPhmif3CW4H/3xBXs4kla+EskRybH64yb0/MUK1zC/Y7y9tC8H3L/29Xzf03r6SGycTqNWlox+gwaFDBA/hJQl"
    "XJobZp5PqCMT1e3TE23lvLwfBl0rZRbAGG3k5ttHvUii4/Nx3tf5B6sYQ7ugJWaTsvWBgty5YMXUorAnFa6wNsP8dprwuej5u7Wd"
    "Ls+PMT+uo8g/XrV2LzvSUtp/9/4GyJL3UA4Y5CtYP/j1QduRv6/V9XzJEap+6iCExxnoYAvpEU8XI0oi58kQ7behGTF59pq2gJjE"
    "rZ7cEc5staZFink+55KOYiavIzmlpchRhap6wc3q+eLxrSp6I8yPM/OLV+7GakLPQPLoO/+b+xrgl97iHq3n2+fJCPee+j6FCdN4"
    "xIPN81t2pOonD44MMk9n6joD2UsFKM/XNHiJ6giNLBlElbKZ2kaeHw06F3m7VE1NsKxsttqVVLrRw6W+Cj3/mXh+mA8IVpIIfcOR"
    "V/Lgb5bbpw998Hue3tcAtPWzlbfSYH7dnd+BQwdOacWqbMU83vaqFQW+bpitqqg0+srDSiWXGGuKZsJkNjysawqerwlT2Ios92mN"
    "zoXDArww2Q/fD5ivmTzYZAHzn42efyOe3xrHMrs4wb2jE/jOQy9htDiUj966mNwXm3Vx7nG8syrGZ8mTX/6iH5cwC5Mkmu+1jOfE"
    "S1+wQTRhzeoExfx28OT4sLg58njeaJB5HPfB/EXP5xwQsZ8wX9EWUcHj/0L0/JvD/Jgt/cztD3DxNa6nTx/60Ovf9YwGeOghV/ey"
    "pR8mGLrtyDfhhXd/f8B63vRBeSypMizoBLx5amfOVwfV/g5X8Hxr7VA8CFitD3u1xKqwtsvz5QtyPQY5C9K5ySktGlgTze453HAe"
    "O99z4Pndakys/cajr8aLl+5gBFhLBj9A0/KLBmjrgIXtn7/p2vtG+cFvp3aT3/3wP8aZSx8PwlwctvEW98W0Ckpc20Qakd3swhla"
    "+hB1H/BYq7cHerHrXtofimGnU1p1+3Z2bV8Fzw+hptvLV07hN079KOv9V8vN3zr10R96/e4fjLWgxS09+Ppifv00NT1928vfjtXh"
    "cbl349WGucZWdk1Txl0TLVtiuDKeHs+EaaVM2oxguRxvfUkxLLV6jckVVnRFFarZ+v8RzzfjkVuc7K/jHXf/Ex78rXL81D3Lt71h"
    "r8GnbVcOsO3tb3fzpezA/U09nw/SFXzXt/4aVgfHpOgKM1o2g6V6vmlDIWHS2fbDfHv8cUtBZbpQYM32BkN8HlNVo81YjjKBv3LM"
    "v7N/BO++50exmvZR1EVxIO/d7/7X3w3q5+K2rwFo+5lfck/UZf3dlMEPjO7AG179O7jt0MvEQ0OLiQ4+zwm305U2R8ydb3thfhQ5"
    "PLhKRbueL7Biy3skznVTYwjLif7syF8Bz7eq7ptW78Hv3vsv8bw+LRJsUNXldx78g3/41H7eL+55E9uPvfHq9wySlf+eIk8oJ/z+"
    "p38CD595j05CtBPUAZWDOLIH5rd0ZJfwtRuCW5Vl700/vwHmRzLn7m0fzA82DvC1sMX3p9uDt7wKP33iu5HTgu+mrCe++L67PvyD"
    "Dz3T8N6UAWh7yw8WL26a+R/1k+UVoqinr3wCf/LYr+Dxyx9dmOqNOtUizzRzi8zQbe2IJpZao0bnibfQ1BV5/q7j7fxhCWr4+RAx"
    "N3W8wt7i+eM3XrV6L9587O/gZUvPY7azU022+8hecetH3rDvX1CNt5s2AG0/96C/ZeLHf9hPll7A0rUHLm19Hn/61K/jkQvvx7ye"
    "yLmfwbMWJd9n7fkRz1fJpxtYz5LtmEN3PT9SNRcCcZT08PfWX4oHj7wKXz86Hrqex/Xs4YN9/K2V3/+BS8/k+bY9KwPY9nMP+h+q"
    "6+Lf5km+bu12tP/S5T/EZ8+9Dxd3vohrkzMoaWbKsLrDv7t/6kk8bK/IichsbCV7BlvY6/ELrSNWZuzKzJ3jdncvLHr+MM1xvLeO"
    "549O4NsPvRSvOfDXtc1QOt1KX1ztu+zH1//ggf98swP/VRmAtl94vR+i37wZTfnTKZKldgGatqfDYzy/jOvTs/zwbW5RV0y1p49Y"
    "n0z8Pq9X5g62xe/r+3rT0ihsTU5xKzyn9O65w7naP6Kw6zuLx8Bj6DKc6K9jPZXZLF7Ap9+jfdNU23mSvHX9Q69/27Md+K/aALb9"
    "4rf5vjswe4VzeE1Zjb+jn/RfkHKjED0TQburddDoqSayCKN9kHUbQdHTRNRYHaOG7uz2vNTHZIs67PM4ImXBna16tMEXVTc8w5kW"
    "g4TrIaPK4pBd16+r1ibV9POrWf99Dv6Dhw/6P3YPfY90CT/H7TlB0DNtv/rA9btdkp7I6vKkdziReD9oW/JoIFphjtvi9T3uzIs/"
    "t3/r+7TZml3rr7Fz8UPVTPDT89t3w3H7/i49F4jWb1hE6TVSZ6/zZzLUp13TnL71Q697/Jnu/Wvb17avbc9m+7+8yDNbSJ6PDQAA"
    "AABJRU5ErkJggg==")


def show_dark(win, show=None):
    """Muestra una ventana ya con la barra oscura, sin el destello claro: invisible (transparente) mientras Windows
    cambia el color del marco y recién después visible. Si la transparencia no se puede usar, se muestra igual."""
    try:
        win.attributes("-alpha", 0.0)
    except Exception:
        pass
    if show:
        show()
    try:
        win.update()                # que el marco de Windows exista antes de pintarlo
    except Exception:
        pass
    dark_title_bar(win)

    def reveal():
        dark_title_bar(win)         # segunda pasada: la primera vez el marco a veces aparece después
        try:
            win.attributes("-alpha", 1.0)
        except Exception:
            pass
    win.after(40, reveal)


def dark_title_bar(win):
    """Barra de título oscura en Windows 10 (20H1+) y 11 (atributo de DWM). Si no se puede, queda la normal."""
    if not IS_WINDOWS:
        return
    try:
        import ctypes
        win.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(win.winfo_id()) or win.winfo_id()
        on = ctypes.c_int(1)
        for attr in (20, 19):
            if ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, attr, ctypes.byref(on), ctypes.sizeof(on)) == 0:
                break
        # que Windows vuelva a dibujar el marco ya (si no, una ventana ya visible queda clara hasta moverla)
        ctypes.windll.user32.SetWindowPos(hwnd, 0, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0004 | 0x0010 | 0x0020)
    except Exception:
        log_event("WARN", "No se pudo oscurecer la barra de título", sys.exc_info())
APP_DIR = os.path.dirname(os.path.abspath(__file__))
# instalado con el instalador (Archivos de programa): el instalador deja este archivo al lado del programa
INSTALLED = os.path.isfile(os.path.join(APP_DIR, "instalado.txt"))
ICON_PATH = os.path.join(APP_DIR, "icono.ico")
IS_WINDOWS = (os.name == "nt")
CREATE_NO_WINDOW = 0x08000000 if IS_WINDOWS else 0
BELOW_NORMAL = 0x00004000 if IS_WINDOWS else 0

VSOC_LIMIT_V = 1.30        # tope recomendado por AMD para VSOC en AM5
MIN_PYTHON = (3, 8)

# ----------------------------------------------------------------------------------------------
# CARPETA PRINCIPAL: todos los archivos del programa viven acá
# ----------------------------------------------------------------------------------------------
DATA_NAME = "DiagnosticoPC"
DATA_ROOT = None
DATA_ROOT_NOTE = ""
SUBDIRS = ("sesiones", "informes", "herramientas", "temporales")


def _writable_dir(d):
    try:
        os.makedirs(d, exist_ok=True)
        probe = os.path.join(d, ".prueba_escritura")
        with open(probe, "w") as f:
            f.write("ok")
        os.remove(probe)
        return True
    except Exception:
        return False


def _resolve_data_root():
    r"""C:\DiagnosticoPC si se puede; si no, %LOCALAPPDATA%\DiagnosticoPC; último recurso, la carpeta temporal."""
    global DATA_ROOT, DATA_ROOT_NOTE
    override = os.environ.get("DIAGPC_DATA_ROOT")
    cands = []
    if override:
        cands.append((override, ""))
    if IS_WINDOWS:
        drive = (os.environ.get("SystemDrive") or "C:").rstrip("\\") + "\\"
        cands.append((os.path.join(drive, DATA_NAME), ""))
    local = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".local", "share")
    cands.append((os.path.join(local, DATA_NAME),
                  "Windows no dejó crear C:\\%s sin permisos de administrador; se usa %s." % (DATA_NAME, os.path.join(local, DATA_NAME))))
    cands.append((os.path.join(tempfile.gettempdir(), DATA_NAME),
                  "No se pudo usar C:\\%s ni %%LOCALAPPDATA%%; se usa la carpeta temporal (puede borrarse)." % DATA_NAME))
    for d, note in cands:
        if _writable_dir(d):
            DATA_ROOT, DATA_ROOT_NOTE = d, note
            return
    DATA_ROOT, DATA_ROOT_NOTE = None, "Ninguna carpeta es escribible."


def data_dir(name=None):
    """Ruta dentro de la carpeta principal (la crea si hace falta)."""
    base = DATA_ROOT or os.path.join(tempfile.gettempdir(), DATA_NAME)
    d = base if not name else os.path.join(base, name)
    try:
        os.makedirs(d, exist_ok=True)
    except Exception:
        pass
    return d


_resolve_data_root()

# ----------------------------------------------------------------------------------------------
# REGISTRO DE ERRORES (stdlib únicamente; se inicializa antes que cualquier otra cosa)
# ----------------------------------------------------------------------------------------------
_log_lock = threading.Lock()
LOG_PATH = None
LOG_IS_ALTERNATE = False


def _init_log_path():
    global LOG_PATH, LOG_IS_ALTERNATE
    candidates = [d for d in (DATA_ROOT, tempfile.gettempdir()) if d]
    for d in candidates:
        try:
            os.makedirs(d, exist_ok=True)
            p = os.path.join(d, "error_log.txt")
            with open(p, "a", encoding="utf-8"):
                pass
            LOG_PATH = p
            LOG_IS_ALTERNATE = not DATA_ROOT or (os.path.normcase(os.path.abspath(d)) != os.path.normcase(os.path.abspath(DATA_ROOT)))
            return
        except Exception:
            continue
    LOG_PATH = None


def log_event(level, message, exc_info=None, context=None):
    """Escribe una entrada en error_log.txt. Nunca lanza excepciones. No registra datos sensibles."""
    try:
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = ["[%s] [%s] %s" % (ts, level, message)]
        if context:
            lines.append("  contexto: %s" % (context,))
        if exc_info and exc_info[0] is not None:
            lines.append("".join(traceback.format_exception(*exc_info)).rstrip())
        text = "\n".join(lines) + "\n"
        with _log_lock:
            if LOG_PATH:
                with open(LOG_PATH, "a", encoding="utf-8") as f:
                    f.write(text)
    except Exception:
        pass


# ----------------------------------------------------------------------------------------------
# MIGRACIÓN desde la ubicación anterior (junto al .pyw o %LOCALAPPDATA%\DiagnosticoBIOS)
# Copia verificada (tamaño + SHA-256). Nunca borra ni sobrescribe: los originales quedan donde estaban.
# ----------------------------------------------------------------------------------------------
MIGRATION_MARK = "migracion.json"
LOOSE_PATTERNS = (("informe_diagnostico_", ".txt"), ("informe_juego_", ".html"), ("serie_", ".csv"), ("sensores_", ".txt"))


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _same_dir(a, b):
    try:
        return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))
    except Exception:
        return False


def legacy_sources():
    out = []
    if DATA_ROOT and not INSTALLED and not _same_dir(APP_DIR, DATA_ROOT):
        out.append(APP_DIR)
    old_local = os.path.join(os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"), "DiagnosticoBIOS")
    if os.path.isdir(old_local) and DATA_ROOT and not _same_dir(old_local, DATA_ROOT):
        out.append(old_local)
    return out


def plan_migration(sources):
    """Lista de (origen, destino) a copiar."""
    plan = []
    for src in sources:
        for sub in ("sesiones", "herramientas"):
            base = os.path.join(src, sub)
            if not os.path.isdir(base):
                continue
            for dirpath, _dirs, files in os.walk(base):
                rel = os.path.relpath(dirpath, src)
                for fn in files:
                    if fn.endswith((".tmp", ".descarga")) or fn.startswith(".prueba"):
                        continue
                    plan.append((os.path.join(dirpath, fn), os.path.join(DATA_ROOT, rel, fn)))
        try:
            names = os.listdir(src)
        except Exception:
            continue
        for fn in names:
            full = os.path.join(src, fn)
            if not os.path.isfile(full):
                continue
            if any(fn.startswith(a) and fn.endswith(b) for a, b in LOOSE_PATTERNS):
                plan.append((full, os.path.join(DATA_ROOT, "informes", fn)))
            elif fn in ("ajustes.json", "ajustes.json.bak"):
                plan.append((full, os.path.join(DATA_ROOT, fn)))
            elif fn == "error_log.txt" and not _same_dir(src, DATA_ROOT):
                plan.append((full, os.path.join(DATA_ROOT, "informes", "error_log_anterior_%s.txt" % _safe(os.path.basename(src)))))
    return plan


def copy_verified(src, dst):
    """'copiado', 'ya estaba', 'conflicto' (existe distinto: no se toca) o lanza excepción."""
    if os.path.exists(dst):
        if os.path.getsize(dst) == os.path.getsize(src) and _sha256(dst) == _sha256(src):
            return "ya estaba"
        return "conflicto"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    tmp = dst + ".copiando"
    shutil.copy2(src, tmp)
    if os.path.getsize(tmp) != os.path.getsize(src) or _sha256(tmp) != _sha256(src):
        os.remove(tmp)
        raise IOError("la copia no coincide con el original")
    os.replace(tmp, dst)
    return "copiado"


def migrate_legacy(say, force=False, progress=None, cancel=None):
    """Copia una sola vez los archivos de la ubicación anterior. Devuelve el resumen (o None si no había nada)."""
    if not DATA_ROOT:
        return None
    mark = os.path.join(DATA_ROOT, MIGRATION_MARK)
    if os.path.exists(mark) and not force:
        return None
    sources = legacy_sources()
    plan = plan_migration(sources)
    res = {"fecha": datetime.datetime.now().isoformat(timespec="seconds"), "destino": DATA_ROOT,
           "origenes": sources, "copiados": 0, "ya_estaban": 0, "conflictos": [], "errores": []}
    if plan:
        say("Pasando tus archivos a %s (%d archivos)..." % (DATA_ROOT, len(plan)))
    sizes = []
    for src, _d in plan:
        try:
            sizes.append(os.path.getsize(src))
        except Exception:
            sizes.append(0)
    total, done = sum(sizes) or 1, 0
    for i, (src, dst) in enumerate(plan):
        if cancel is not None and cancel.is_set():
            res["cancelado"] = True
            return res      # sin marca: la próxima vez sigue donde quedó (lo ya copiado figura como "ya estaba")
        if progress:
            progress(done, total, i, len(plan))
            if cancel is not None and cancel.is_set():
                res["cancelado"] = True
                return res
        try:
            r = copy_verified(src, dst)
            if r == "copiado":
                res["copiados"] += 1
            elif r == "ya estaba":
                res["ya_estaban"] += 1
            else:
                res["conflictos"].append(src)
        except Exception as e:
            log_event("ERROR", "No se pudo copiar durante la migración", sys.exc_info(), context=src)
            res["errores"].append("%s (%s)" % (src, e))
        done += sizes[i]
    if progress and plan:
        progress(total, total, len(plan), len(plan))
    try:
        atomic_write_text(mark, json.dumps(res, ensure_ascii=False, indent=1))
    except Exception:
        log_event("WARN", "No se pudo guardar el registro de la migración", sys.exc_info())
    return res if plan else None


def migration_message(res):
    if not res:
        return []
    if res.get("cancelado"):
        return ["Copia de archivos cancelada (%d copiados hasta ahora). Se retoma la próxima vez que abras el programa; "
                "no borres nada de la ubicación anterior." % res["copiados"]]
    L = ["Archivos pasados a %s: %d copiados y verificados%s." % (
        res["destino"], res["copiados"], (", %d ya estaban" % res["ya_estaban"]) if res["ya_estaban"] else "")]
    if res["conflictos"]:
        L.append("No toqué %d archivo(s) porque en la carpeta nueva ya hay uno distinto con el mismo nombre." % len(res["conflictos"]))
    if res["errores"]:
        L.append("No se pudieron copiar %d archivo(s); quedan donde estaban (detalle en error_log.txt)." % len(res["errores"]))
    if res["errores"] or res["conflictos"]:
        L.append("Por eso no borres nada de %s todavía." % " ni de ".join(res["origenes"]))
    else:
        L.append("Los originales siguen en: %s. Cuando compruebes que todo está bien, podés borrar ahí las carpetas "
                 "'sesiones' y 'herramientas' y los archivos informe_*, serie_*, sensores_*, ajustes.json y error_log.txt."
                 % " y ".join(res["origenes"]))
    return L


def clean_temporales(max_age_s=None):
    """Borra los archivos de 'temporales' (todos, o solo los más viejos que max_age_s)."""
    d = data_dir("temporales")
    now = time.time()
    n = 0
    try:
        for fn in os.listdir(d):
            pth = os.path.join(d, fn)
            try:
                if os.path.isfile(pth) and (max_age_s is None or now - os.path.getmtime(pth) > max_age_s):
                    os.remove(pth)
                    n += 1
            except Exception:
                pass
    except Exception:
        pass
    return n


class Cancelled(Exception):
    """El usuario canceló la operación."""


def fmt_dur(sec):
    sec = max(0, int(round(sec)))
    h, rem = divmod(sec, 3600)
    m, s_ = divmod(rem, 60)
    return "%d:%02d:%02d" % (h, m, s_) if h else "%02d:%02d" % (m, s_)


def eta_seconds(done, total, t0, now=None):
    """Tiempo restante estimado por el ritmo real. None si todavía no hay datos suficientes."""
    now = time.time() if now is None else now
    el = now - t0
    if not total or done <= 0 or el < 1.0 or done / float(total) < 0.02:
        return None
    return el * (total - done) / float(done)


def atomic_write_text(path, text, backup=False):
    """Escribe en un temporal y lo renombra: nunca deja el archivo a medio escribir.
    Con backup=True, conserva la versión anterior como <archivo>.bak."""
    d = os.path.dirname(os.path.abspath(path))
    tmp = os.path.join(d, ".%s.%d.tmp" % (os.path.basename(path), os.getpid()))
    try:
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        if backup and os.path.exists(path):
            try:
                shutil.copy2(path, path + ".bak")
            except Exception:
                log_event("WARN", "No se pudo crear la copia de respaldo de %s" % path, sys.exc_info())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except Exception:
                pass


def atomic_write_bytes(path, data):
    """Igual que atomic_write_text, para bytes."""
    d = os.path.dirname(os.path.abspath(path))
    os.makedirs(d, exist_ok=True)
    tmp = os.path.join(d, ".%s.%d.tmp" % (os.path.basename(path), os.getpid()))
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            try:
                os.remove(tmp)
            except Exception:
                pass


def notify_error(title, message):
    """Muestra un aviso aunque la interfaz principal todavía no exista."""
    try:
        import tkinter
        from tkinter import messagebox
        r = tkinter.Tk()
        r.withdraw()
        messagebox.showerror(title, message)
        r.destroy()
        return
    except Exception:
        pass
    try:
        if IS_WINDOWS:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, message, title, 0x10)
    except Exception:
        pass


def _where_log():
    if LOG_PATH is None:
        return "No se pudo crear ningún error_log.txt (ninguna carpeta es escribible)."
    if LOG_IS_ALTERNATE:
        return "La carpeta del programa no es escribible. El registro de errores quedó en: %s" % LOG_PATH
    return "Registro de errores: %s" % LOG_PATH


def _excepthook(exc_type, exc_value, exc_tb):
    log_event("ERROR", "Excepción no controlada (hilo principal)", (exc_type, exc_value, exc_tb))
    notify_error(APP_TITLE, "Ocurrió un error inesperado.\n\n%s: %s\n\n%s\n\nPara avisarle al autor: botón "
                 "'Reportar un problema', abajo en la ventana del programa." % (exc_type.__name__, exc_value, _where_log()))


# ---- Reportar un problema: arma un texto con lo necesario para corregir el error, SIN datos personales, que la
# persona ve completo antes de mandarlo (no se envía nada solo).
REPORT_ISSUES_URL = "https://github.com/vildoza-art/diagnostico-pc/issues/new"
REPORT_URL_MAX = 7500                     # GitHub corta las direcciones muy largas
REPORT_EMAIL = "diagnosticopc.soporte@gmail.com"
REPORT_MAILTO_MAX = 1900                  # Windows corta los mailto: largos (unos 2000 caracteres)
_RE_IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
_RE_USERS = re.compile(r"([A-Za-z]:[\\/]+(?:Users|Usuarios|Documents and Settings)[\\/]+)[^\\/\r\n\"'<>|:*?]+", re.I)
_RE_MAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def sanitize_report(text, user=None, host=None):
    """Saca lo personal de un texto: nombre de usuario y de la PC, carpetas personales, direcciones IP y mails.
    Lógica pura (user/host se pasan para probar; por defecto, los de esta PC)."""
    t_ = text or ""
    t_ = _RE_USERS.sub(lambda m_: m_.group(1) + "<usuario>", t_)
    for val, tag in ((user if user is not None else os.environ.get("USERNAME", ""), "<usuario>"),
                     (host if host is not None else os.environ.get("COMPUTERNAME", ""), "<equipo>")):
        if val and len(val) >= 3:
            t_ = re.sub(r"(?<![\w])%s(?![\w])" % re.escape(val), tag, t_, flags=re.I)
    t_ = _RE_MAIL.sub("<mail>", t_)
    keep = {"1.1.1.1", "127.0.0.1", "0.0.0.0", "8.8.8.8"}
    def ip_(m_):
        v_ = m_.group(0)
        if v_ in keep or any(int(x) > 255 for x in v_.split(".")):      # >255: es un número de versión, no una IP
            return v_
        return "<ip>"
    t_ = _RE_IPV4.sub(ip_, t_)
    return t_


def error_log_tail(path=None, max_chars=3500):
    """Los últimos errores de error_log.txt (entradas completas, las más nuevas), sin pasar de max_chars."""
    path = path or LOG_PATH
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - 65536))
            data = f.read().decode("utf-8", "replace")
    except Exception:
        return ""
    entries, cur = [], []
    for ln in data.splitlines():
        if re.match(r"^\[\d{4}-\d{2}-\d{2} ", ln) and cur:
            entries.append("\n".join(cur))
            cur = []
        cur.append(ln)
    if cur:
        entries.append("\n".join(cur))
    out, n_ = [], 0
    for e_ in reversed(entries):
        # solo avisos y errores: "inicio del programa" y otras notas no sirven para corregir nada
        if not re.match(r"^\[\d{4}-[^\]]*\] \[(ERROR|WARN|CRASH|FATAL)", e_):
            continue
        if n_ + len(e_) > max_chars:
            if not out:
                out.append(e_[-max_chars:])
            break
        out.append(e_)
        n_ += len(e_) + 1
    return "\n".join(reversed(out))


def build_problem_report(what, info_lines, log_text):
    """Texto del reporte (formato de GitHub), ya sin datos personales. Lógica pura."""
    body = "### Qué pasó\n%s\n\n### Equipo\n%s\n\n### Últimos errores del programa\n```\n%s\n```\n" % (
        (what or "").strip() or "(sin descripción)", "\n".join("- " + x for x in info_lines),
        (log_text or "").strip() or "(error_log.txt está vacío)")
    return sanitize_report(body)


def _fit_url(mk, body, limit, note):
    """(url, recortado): mk(texto) con el texto más largo que entra en limit caracteres."""
    url = mk(body)
    if len(url) <= limit:
        return url, False
    lo, hi = 0, len(body)
    while lo < hi:                                   # el texto más largo que entra
        mid = (lo + hi + 1) // 2
        if len(mk(body[:mid] + note)) <= limit:
            lo = mid
        else:
            hi = mid - 1
    return mk(body[:lo] + note), True


def report_issue_url(title, body, limit=REPORT_URL_MAX):
    """Dirección de GitHub con el reporte ya escrito. Si es muy largo, se recorta (el completo va copiado).
    Devuelve (url, recortado). Lógica pura."""
    from urllib.parse import quote
    return _fit_url(lambda b_: "%s?title=%s&body=%s" % (REPORT_ISSUES_URL, quote(title[:120]), quote(b_)), body,
                    limit, "\n\n**(Reporte recortado: el completo quedó copiado, pegalo acá abajo con Ctrl+V.)**\n")


REPORT_WEBMAIL = {   # redactar un mail ya escrito en el navegador (sin programa de mail instalado)
    "gmail": "https://mail.google.com/mail/?view=cm&fs=1&to={to}&su={su}&body={body}",
    "outlook": "https://outlook.live.com/mail/0/deeplink/compose?to={to}&subject={su}&body={body}",
}


def report_webmail_url(kind, subject, body, limit=REPORT_URL_MAX):
    """Dirección de Gmail u Outlook.com que abre un mail nuevo al soporte con asunto y reporte ya escritos.
    Devuelve (url, recortado). Lógica pura."""
    from urllib.parse import quote
    tpl = REPORT_WEBMAIL[kind]
    return _fit_url(lambda b_: tpl.format(to=quote(REPORT_EMAIL, safe="@"), su=quote(subject[:120], safe=""),
                                          body=quote(b_, safe="")), body, limit,
                    "\n\n(Reporte recortado: el completo quedó copiado, pegalo acá abajo con Ctrl+V.)\n")


def report_mailto_url(subject, body, limit=REPORT_MAILTO_MAX):
    """mailto: al soporte con asunto y reporte ya escritos (recortado si no entra; el completo va copiado).
    Devuelve (url, recortado). Lógica pura."""
    from urllib.parse import quote
    return _fit_url(lambda b_: "mailto:%s?subject=%s&body=%s" % (REPORT_EMAIL, quote(subject[:120], safe=""),
                                                                 quote(b_, safe="")), body, limit,
                    "\n\n(Reporte recortado: el completo quedó copiado, pegalo acá abajo con Ctrl+V.)\n")


REPORT_PS_MAX = 1500        # más de 25 min de partida: el gráfico se agrupa (si no, son miles de puntos apretados)
REPORT_PS_TARGET = 600      # puntos que quedan en el gráfico


def bucket_per_sec(rows, b):
    """Agrupa filas [t, fps, ...] de a b segundos: (filas con el promedio de cada columna, mínimos de FPS, máximos).
    Los valores None no cuentan. Lógica pura."""
    out, lo, hi = [], [], []
    if not rows:
        return out, lo, hi
    k0 = rows[0][0]
    cur, key = [], None
    def flush():
        cols = len(cur[0])
        r_ = [cur[0][0]]
        for c in range(1, cols):
            v_ = [x[c] for x in cur if x[c] is not None]
            r_.append(round(sum(v_) / len(v_), 1) if v_ else None)
        fv = [x[1] for x in cur if x[1] is not None]
        out.append(r_)
        lo.append(min(fv) if fv else None)
        hi.append(max(fv) if fv else None)
    for r in rows:
        k_ = int((r[0] - k0) // b)
        if key is not None and k_ != key:
            flush()
            cur = []
        key = k_
        cur.append(r)
    if cur:
        flush()
    return out, lo, hi


def ep_when(e_):
    """Hora de una traba; si fue un tramo largo de trabas seguidas, "desde–hasta (N min)"."""
    d_ = (e_.get("end") or e_["start"]) - e_["start"]
    if d_ >= 60:
        return "%s–%s (%s con trabas seguidas)" % (_hms(e_["start"]), _hms(e_["end"]), fmt_dur(d_))
    return _hms(e_["start"])


def _thread_excepthook(args):
    name = args.thread.name if getattr(args, "thread", None) else "?"
    log_event("ERROR", "Excepción no controlada en hilo '%s'" % name,
              (args.exc_type, args.exc_value, args.exc_traceback))


def install_global_handlers():
    sys.excepthook = _excepthook
    if hasattr(threading, "excepthook"):
        threading.excepthook = _thread_excepthook


_init_log_path()
install_global_handlers()

# ----------------------------------------------------------------------------------------------
# UTILIDADES DE SISTEMA
# ----------------------------------------------------------------------------------------------


def is_admin():
    if not IS_WINDOWS:
        return False
    try:
        import ctypes
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


MUTEX_NAME = "Local\\DiagnosticoPC_instancia_unica"
_mutex_handle = None


def acquire_single_instance(wait_s=0.0):
    """True si esta es la única instancia. Con wait_s espera a que la anterior termine de cerrarse
    (caso 'Abrir como administrador', donde la ventana vieja se cierra mientras arranca la nueva)."""
    global _mutex_handle
    if not IS_WINDOWS:
        return True
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.CreateMutexW.argtypes = [ctypes.c_void_p, wintypes.BOOL, wintypes.LPCWSTR]
    k32.CreateMutexW.restype = wintypes.HANDLE
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    ERROR_ALREADY_EXISTS, ERROR_ACCESS_DENIED = 183, 5
    deadline = time.time() + wait_s
    while True:
        h = k32.CreateMutexW(None, False, MUTEX_NAME)
        err = ctypes.get_last_error()
        if h and err != ERROR_ALREADY_EXISTS:
            _mutex_handle = h
            return True
        if h:
            k32.CloseHandle(h)
        elif err not in (ERROR_ACCESS_DENIED,):
            log_event("WARN", "No se pudo crear el bloqueo de instancia única (código %d); se continúa" % err)
            return True
        # ERROR_ALREADY_EXISTS, o ERROR_ACCESS_DENIED (la otra copia corre como administrador)
        if time.time() >= deadline:
            return False
        time.sleep(0.25)


def flash_taskbar(root):
    """Hace parpadear el botón del programa en la barra de tareas hasta que el usuario lo mire."""
    if not IS_WINDOWS:
        return
    try:
        import ctypes
        from ctypes import wintypes

        class FLASHWINFO(ctypes.Structure):
            _fields_ = [("cbSize", wintypes.UINT), ("hwnd", wintypes.HWND), ("dwFlags", wintypes.DWORD),
                        ("uCount", wintypes.UINT), ("dwTimeout", wintypes.DWORD)]
        hwnd = ctypes.windll.user32.GetParent(root.winfo_id()) or root.winfo_id()
        fi = FLASHWINFO(ctypes.sizeof(FLASHWINFO), hwnd, 3 | 12, 0, 0)   # FLASHW_ALL | FLASHW_TIMERNOFG
        ctypes.windll.user32.FlashWindowEx(ctypes.byref(fi))
    except Exception:
        log_event("WARN", "No se pudo hacer parpadear la barra de tareas", sys.exc_info())


def bring_existing_to_front():
    """Trae al frente la ventana de la copia ya abierta. Devuelve True si la encontró."""
    try:
        import ctypes
        u32 = ctypes.windll.user32
        hwnd = u32.FindWindowW(None, WINDOW_TITLE)
        if not hwnd:
            return False
        u32.ShowWindow(hwnd, 9)          # SW_RESTORE
        u32.SetForegroundWindow(hwnd)
        return True
    except Exception:
        log_event("WARN", "No se pudo traer al frente la ventana existente", sys.exc_info())
        return False


def relaunch_as_admin(extra=()):
    """Pide elevación mediante el aviso de Windows (UAC). El usuario decide si acepta."""
    try:
        import ctypes
        script = os.path.abspath(__file__)
        args = '"%s" --relanzado%s' % (script, "".join(" " + a for a in extra if a != "--relanzado"))
        rc = ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, args, APP_DIR, 1)
        return rc > 32
    except Exception:
        log_event("ERROR", "Falló el intento de reiniciar como administrador", sys.exc_info())
        return False


# ---- iniciar con Windows: una tarea programada al iniciar sesión, con privilegios elevados (el programa los necesita
# para medir juegos) y sin el aviso de Windows en cada inicio. Se crea y se borra con schtasks (herramienta de Windows).
AUTOSTART_TASK = "DiagnosticoPC"
AUTOSTART_ARG = "--inicio"
START_HIDDEN = [False]             # True si lo abrió Windows al iniciar sesión (va directo a la bandeja)


def _xml_esc(t):
    return (str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def autostart_command():
    """(ejecutable, argumentos, carpeta): pythonw.exe (sin consola) con este .pyw y --inicio."""
    exe = sys.executable
    cand = os.path.join(os.path.dirname(exe), "pythonw.exe")
    if os.path.isfile(cand):
        exe = cand
    script = os.path.abspath(__file__)
    return exe, '"%s" %s' % (script, AUTOSTART_ARG), os.path.dirname(script)


AUTOSTART_DELAY_S = 5             # antes 30 s: el programa es liviano y en la bandeja no molesta al iniciar
AUTOSTART_V = 2                    # cambia si cambia la tarea: al abrir (como administrador) se actualiza sola


def autostart_xml(user, exe, args, wd, delay_s=AUTOSTART_DELAY_S):
    """Definición de la tarea. Sin límite de tiempo (por defecto Windows la cortaría a las 72 h) y sin depender de la
    batería (por defecto no arrancaría en una notebook desenchufada)."""
    u = _xml_esc(user)
    return ('<?xml version="1.0" encoding="UTF-16"?>\n'
            '<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">\n'
            '  <RegistrationInfo><Description>Abre %s en la bandeja al iniciar sesión.</Description></RegistrationInfo>\n'
            '  <Triggers><LogonTrigger><Enabled>true</Enabled><UserId>%s</UserId><Delay>PT%dS</Delay></LogonTrigger></Triggers>\n'
            '  <Principals><Principal id="Author"><UserId>%s</UserId><LogonType>InteractiveToken</LogonType>'
            '<RunLevel>HighestAvailable</RunLevel></Principal></Principals>\n'
            '  <Settings><MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>'
            '<DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries><StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>'
            '<AllowHardTerminate>true</AllowHardTerminate><StartWhenAvailable>false</StartWhenAvailable>'
            '<RunOnlyIfNetworkAvailable>false</RunOnlyIfNetworkAvailable>'
            '<IdleSettings><StopOnIdleEnd>false</StopOnIdleEnd><RestartOnIdle>false</RestartOnIdle></IdleSettings>'
            '<AllowStartOnDemand>true</AllowStartOnDemand><Enabled>true</Enabled><Hidden>false</Hidden>'
            '<RunOnlyIfIdle>false</RunOnlyIfIdle><ExecutionTimeLimit>PT0S</ExecutionTimeLimit><Priority>6</Priority></Settings>\n'
            '  <Actions Context="Author"><Exec><Command>%s</Command><Arguments>%s</Arguments>'
            '<WorkingDirectory>%s</WorkingDirectory></Exec></Actions>\n'
            '</Task>\n') % (_xml_esc(APP_TITLE), u, delay_s, u, _xml_esc(exe), _xml_esc(args), _xml_esc(wd))


def _schtasks(args, timeout=30):
    try:
        r = subprocess.run(["schtasks.exe"] + args, capture_output=True, text=True, errors="replace", timeout=timeout,
                           creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
        return r.returncode == 0, (r.stdout or r.stderr or "").strip()
    except Exception as e:
        return False, str(e)


def autostart_exists():
    if not IS_WINDOWS:
        return False
    return _schtasks(["/Query", "/TN", AUTOSTART_TASK])[0]


def autostart_enable():
    """Crea (o actualiza) la tarea. Devuelve (ok, mensaje para el usuario)."""
    if not IS_WINDOWS:
        return False, "Solo funciona en Windows."
    if not is_admin():
        return False, ("Para que arranque con Windows ya como administrador (sin el aviso de Windows en cada inicio), "
                       "abrí el programa como administrador y volvé a marcar la opción.")
    user = "%s\\%s" % (os.environ.get("USERDOMAIN", ""), os.environ.get("USERNAME", ""))
    exe, args, wd = autostart_command()
    try:
        folder = data_dir("temporales") or tempfile.gettempdir()
    except Exception:
        folder = tempfile.gettempdir()
    path = os.path.join(folder, "tarea_inicio.xml")
    try:
        with open(path, "w", encoding="utf-16") as f:
            f.write(autostart_xml(user, exe, args, wd))
        ok, out = _schtasks(["/Create", "/TN", AUTOSTART_TASK, "/XML", path, "/F"])
    finally:
        try:
            os.remove(path)
        except OSError:
            pass
    if ok:
        log_event("INFO", "Inicio con Windows activado (tarea programada '%s')" % AUTOSTART_TASK, context="%s %s" % (exe, args))
        return True, ("Listo: el programa va a arrancar en la bandeja cada vez que inicies sesión (%d s después)."
                      % AUTOSTART_DELAY_S)
    log_event("WARN", "No se pudo crear la tarea de inicio", context=out[:500])
    return False, "Windows no dejó crear la tarea de inicio: %s" % out[:200]


def autostart_disable():
    if not IS_WINDOWS:
        return True, ""
    if not autostart_exists():
        return True, "Ya no arranca con Windows."
    ok, out = _schtasks(["/Delete", "/TN", AUTOSTART_TASK, "/F"])
    if ok:
        log_event("INFO", "Inicio con Windows desactivado (tarea '%s' borrada)" % AUTOSTART_TASK)
        return True, "Listo: el programa ya no arranca con Windows."
    log_event("WARN", "No se pudo borrar la tarea de inicio", context=out[:500])
    if not is_admin():
        return False, "Para quitarlo del inicio, abrí el programa como administrador y desmarcá la opción."
    return False, "Windows no dejó borrar la tarea de inicio: %s" % out[:200]


def pip_python():
    exe = sys.executable
    if IS_WINDOWS and os.path.basename(exe).lower() == "pythonw.exe":
        cand = os.path.join(os.path.dirname(exe), "python.exe")
        if os.path.exists(cand):
            return cand
    return exe


def run_ps(script, timeout=90):
    """Ejecuta PowerShell. Devuelve (ok, salida_o_error)."""
    if not IS_WINDOWS:
        return False, "PowerShell solo está disponible en Windows"
    cmd = ["powershell", "-NoProfile", "-NonInteractive", "-Command",
           "[Console]::OutputEncoding=[Text.Encoding]::UTF8; " + script]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=timeout, creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
        if r.returncode != 0:
            return False, (r.stderr or r.stdout or "código %s" % r.returncode).strip()
        return True, r.stdout
    except Exception as e:
        log_event("ERROR", "Falló la ejecución de PowerShell", sys.exc_info())
        return False, str(e)


def as_list(x):
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


# ----------------------------------------------------------------------------------------------
# DEPENDENCIAS
# ----------------------------------------------------------------------------------------------


def module_available(name):
    try:
        return importlib.util.find_spec(name) is not None
    except Exception:
        return False


def add_user_site():
    try:
        us = site.getusersitepackages()
        if us and os.path.isdir(us) and us not in sys.path:
            site.addsitedir(us)
    except Exception:
        pass


GET_PIP_URL = "https://bootstrap.pypa.io/get-pip.py"      # instalador oficial de pip (PyPA)
PIP_BOOT = {"tried": False}


def pip_ensure(say):
    """El Python que trae el instalador viejo no tenía pip: si falta, se baja una sola vez el instalador oficial
    de pip (bootstrap.pypa.io) y se instala para el usuario (no toca Archivos de programa). Devuelve True si quedó."""
    def has_pip():
        try:
            r = subprocess.run([pip_python(), "-m", "pip", "--version"], capture_output=True, text=True, timeout=60,
                               creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
            return r.returncode == 0
        except Exception:
            return False
    if has_pip():
        return True
    if PIP_BOOT["tried"]:
        return False
    PIP_BOOT["tried"] = True
    path = os.path.join(data_dir("temporales"), "get-pip.py")
    try:
        say("Falta pip (el instalador de paquetes de Python): bajándolo del sitio oficial (bootstrap.pypa.io)...")
        data = _http_get(GET_PIP_URL, timeout=60)
        if len(data) < 100000 or b"pip" not in data[:5000]:
            raise RuntimeError("la descarga no parece el instalador de pip (%d bytes)" % len(data))
        with open(path, "wb") as f:
            f.write(data)
        r = subprocess.run([pip_python(), path, "--user", "--no-warn-script-location", "--disable-pip-version-check"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600,
                           creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
        if r.returncode != 0:
            tail = (r.stdout + "\n" + r.stderr).strip().splitlines()[-4:]
            log_event("ERROR", "No se pudo instalar pip", context=" | ".join(tail))
            return False
        add_user_site()
        log_event("INFO", "pip instalado (desde bootstrap.pypa.io) para poder sumar lo que falte")
        return has_pip()
    except Exception:
        log_event("ERROR", "No se pudo bajar o instalar pip", sys.exc_info())
        return False
    finally:
        try:
            os.remove(path)
        except Exception:
            pass


def pip_install(pkg, say):
    if not pip_ensure(say):
        return False, ("no hay pip en este Python y no se pudo instalar (sin internet o bloqueado). Reinstalá el "
                       "programa con el instalador nuevo, que ya lo trae")
    in_venv = (getattr(sys, "base_prefix", sys.prefix) != sys.prefix)
    cmd = [pip_python(), "-m", "pip", "install", "--disable-pip-version-check", "--no-input", "--timeout", "30", "--retries", "3"]
    if not in_venv:
        cmd.append("--user")
    cmd.append(pkg)
    say("Instalando '%s' desde PyPI (repositorio oficial de Python)..." % pkg)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=900, creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
        tail = (r.stdout + "\n" + r.stderr).strip().splitlines()[-8:]
        if r.returncode != 0:
            log_event("ERROR", "pip install %s falló (código %s)" % (pkg, r.returncode), context=" | ".join(tail))
            return False, "pip devolvió un error: " + " | ".join(tail[-3:])
        importlib.invalidate_caches()
        add_user_site()
        return True, ""
    except Exception as e:
        log_event("ERROR", "No se pudo ejecutar pip", sys.exc_info())
        return False, str(e)


def tray_available():
    return module_available("pystray") and module_available("PIL")


def tray_icon_class(base, on_event):
    """En Windows, un clic (izquierdo o derecho) en el ícono abre el panel rápido y el doble clic abre el programa
    completo. El menú clásico de Windows
    queda escondido: aparece con Shift + clic derecho. Antes de avisar a la interfaz, el ícono le pide a Windows
    pasar al frente (como hace pystray con su menú); si no, Windows no deja que el panel reciba el foco y se cierra
    solo. Si esta versión de pystray no tiene el método esperado, queda el comportamiento normal (menú)."""
    if not hasattr(base, "_on_notify"):
        return base

    class _Icon(base):
        """Un clic abre el panel y el doble clic el programa completo, sin mezclarse: el panel espera un instante
        (el tiempo de doble clic, como mucho 0,25 s) por si llega el segundo clic. Los tiempos salen de la hora real
        del clic que da Windows (GetMessageTime), no de cuándo se atiende, para no fallar si la PC está ocupada."""
        _last_up = None
        _last_up_real = 0.0
        _skip_up = False
        _timer = None
        _down_ok = False          # Windows avisa "apretó" antes de cada "soltó": si llega un "soltó" sin su "apretó"
        _down_seen = False        # es un aviso repetido (pasa en los íconos ocultos de la flecha ^) y no cuenta
        _hist = None

        def _note(self, lp):
            if self._hist is None:
                self._hist = []
            self._hist.append((hex(lp), round(time.monotonic(), 3)))
            del self._hist[:-8]

        def _why_open(self, why):
            log_event("INFO", "Bandeja: se abrió el programa completo (%s)" % why, context=str(self._hist))

        def _dbl_ms(self):
            try:
                import ctypes
                return max(150, min(250, int(ctypes.windll.user32.GetDoubleClickTime())))
            except Exception:
                return 250

        def _msg_ms(self):
            try:
                import ctypes
                return ctypes.windll.user32.GetMessageTime() & 0xFFFFFFFF
            except Exception:
                return int(time.monotonic() * 1000) & 0xFFFFFFFF

        def _front(self):
            try:
                import ctypes
                ctypes.windll.user32.SetForegroundWindow(self._hwnd)
            except Exception:
                pass

        def _cancel(self):
            t_ = self._timer
            self._timer = None
            if t_ is not None:
                t_.cancel()

        def _panel_later(self):
            def fire():
                if self._timer is t_:
                    self._timer = None
                    on_event("panel")
            t_ = threading.Timer(self._dbl_ms() / 1000.0, fire)
            t_.daemon = True
            self._timer = t_
            t_.start()

        def _on_notify(self, wparam, lparam):
            if lparam in (0x0201, 0x0204, 0x0202, 0x0205, 0x0203, 0x0206):
                self._note(lparam)
            if lparam in (0x0201, 0x0204):                         # WM_LBUTTONDOWN / WM_RBUTTONDOWN
                self._down_ok = self._down_seen = True
            if lparam in (0x0203, 0x0206):
                # "doble clic" que avisa Windows: cuenta solo como el segundo "apretó". Lo que abre el programa
                # completo es el segundo "soltó" a tiempo (más abajo). Windows a veces manda este aviso con un solo
                # clic (íconos ocultos de la flecha ^): sin un segundo "soltó" no pasa nada y se abre el panel.
                self._down_seen = True
                return None
            if lparam in (0x0202, 0x0205):                         # WM_LBUTTONUP, WM_RBUTTONUP
                try:
                    import ctypes
                    if lparam == 0x0205 and ctypes.windll.user32.GetKeyState(0x10) & 0x8000:     # Shift
                        return base._on_notify(self, wparam, lparam)
                except Exception:
                    pass
                if self._skip_up:                                  # el "soltar" del doble clic ya atendido
                    self._skip_up = False
                    return None
                if self._down_ok and not self._down_seen:          # "soltó" repetido, sin un "apretó" nuevo
                    return None
                self._down_seen = False
                t_ms = self._msg_ms()                      # hora del clic según Windows (vale aunque la PC esté ocupada)
                now = time.monotonic()
                self._front()
                # además, con el reloj propio: si GetMessageTime quedó viejo, dos clics separados por segundos
                # parecían un doble clic y se abría el programa completo
                if self._last_up is not None and ((t_ms - self._last_up) & 0xFFFFFFFF) <= self._dbl_ms() \
                        and now - self._last_up_real <= self._dbl_ms() / 1000.0 + 0.6:
                    self._cancel()                                 # segundo clic a tiempo: programa completo
                    self._last_up = None
                    self._why_open("dos clics seguidos")
                    on_event("open")
                else:
                    self._last_up, self._last_up_real = t_ms, now
                    self._cancel()
                    self._panel_later()                            # un clic: el panel, si no llega otro
                return None
            return base._on_notify(self, wparam, lparam)
    return _Icon


class TrayIcon:
    """Ícono en la bandeja de Windows (al lado del reloj), con pystray. Corre en su propio hilo, que solo se activa
    cuando tocás el ícono; las acciones se pasan a la interfaz por la cola (on_event), nunca tocan Tk directo."""

    def __init__(self, on_event, game_label):
        import io
        import pystray
        from PIL import Image
        img = Image.open(io.BytesIO(base64.b64decode("".join(APP_ICON_96))))
        M = pystray.MenuItem
        self.icon = tray_icon_class(pystray.Icon, on_event)("DiagnosticoPC", img, APP_TITLE, menu=pystray.Menu(
            M("Panel rápido", lambda icon, item: on_event("panel"), default=True),      # en negrita; también clic izquierdo
            M("Abrir ventana", lambda icon, item: on_event("open")),
            M(lambda item: game_label(), lambda icon, item: on_event("game")),
            pystray.Menu.SEPARATOR,
            M("PC Manager", lambda icon, item: on_event("pcm")),
            M("Refrescar PC", lambda icon, item: on_event("refresh")),
            pystray.Menu.SEPARATOR,
            M("Salir", lambda icon, item: on_event("quit"))))

    def start(self):
        self.icon.run_detached()

    def notify(self, msg, title=APP_TITLE):
        """Aviso de Windows (globo / notificación) al lado del reloj."""
        try:
            self.icon.notify(msg[:250], title[:60])
        except Exception:
            log_event("WARN", "No se pudo mostrar el aviso de la bandeja", sys.exc_info())

    def stop(self):
        try:
            if getattr(self.icon, "_timer", None) is not None:
                self.icon._timer.cancel()
        except Exception:
            pass
        try:
            self.icon.stop()
        except Exception:
            log_event("WARN", "No se pudo quitar el ícono de la bandeja", sys.exc_info())


def ensure_dependencies(say):
    """Detecta y, si falta, instala HardwareMonitor. Devuelve dict con el estado verificado."""
    st = {"python_ok": sys.version_info >= MIN_PYTHON, "windows": IS_WINDOWS,
          "hardwaremonitor": False, "hm_error": ""}
    if not st["python_ok"]:
        st["hm_error"] = "Se necesita Python %d.%d o superior" % MIN_PYTHON
        return st
    if not IS_WINDOWS:
        st["hm_error"] = "Los sensores solo funcionan en Windows"
        return st
    add_user_site()
    if not module_available("HardwareMonitor"):
        ok, err = pip_install("HardwareMonitor", say)
        if not ok:
            st["hm_error"] = err + (" (No pude verificar si pythonnet soporta tu versión de Python %d.%d; "
                                    "si falla, probá con Python 3.12 o 3.13.)" % sys.version_info[:2])
            return st
    try:
        importlib.import_module("HardwareMonitor.Util")
        st["hardwaremonitor"] = True
    except Exception as e:
        log_event("ERROR", "HardwareMonitor está instalado pero no se pudo importar", sys.exc_info())
        st["hm_error"] = "Instalado pero no se pudo importar: %s" % e
    return st


def check_pawnio():
    """Chequeo indirecto y NO concluyente del driver PawnIO. Devuelve True/False/None."""
    if not IS_WINDOWS:
        return None
    try:
        r = subprocess.run(["sc.exe", "query", "PawnIO"], capture_output=True, text=True, timeout=15,
                           creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
        return r.returncode == 0
    except Exception:
        return None


# ----------------------------------------------------------------------------------------------
# RECOLECCIÓN: SISTEMA Y EVENTOS
# ----------------------------------------------------------------------------------------------
SYSINFO_PS = r"""
$o = [ordered]@{}
$o['cpu'] = Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors,MaxClockSpeed
$o['ram'] = Get-CimInstance Win32_PhysicalMemory | Select-Object Manufacturer,PartNumber,Capacity,Speed,ConfiguredClockSpeed,ConfiguredVoltage,DeviceLocator,SMBIOSMemoryType
$o['chassis'] = @((Get-CimInstance Win32_SystemEnclosure).ChassisTypes)
$o['battery'] = @(Get-CimInstance Win32_Battery | Select-Object BatteryStatus,EstimatedChargeRemaining)
$o['power'] = ((powercfg /getactivescheme) -join ' ')
$o['bios'] = Get-CimInstance Win32_BIOS | Select-Object Manufacturer,SMBIOSBIOSVersion,@{n='ReleaseDate';e={ if($_.ReleaseDate){$_.ReleaseDate.ToString('yyyy-MM-dd')} else {''} }}
$o['board'] = Get-CimInstance Win32_BaseBoard | Select-Object Manufacturer,Product
$o['gpu'] = Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion
$o['disks'] = @(Get-PhysicalDisk -ErrorAction SilentlyContinue | ForEach-Object { $r = $null; try { $r = $_ | Get-StorageReliabilityCounter -ErrorAction Stop } catch {}
  [pscustomobject]@{Id=[string]$_.DeviceId; Name=$_.FriendlyName; Media=[string]$_.MediaType; Bus=[string]$_.BusType; Size=$_.Size;
  Health=[string]$_.HealthStatus; Rel=[bool]$r; Wear=$r.Wear; Temp=$r.Temperature; TempMax=$r.TemperatureMax; Hours=$r.PowerOnHours;
  RdErr=$r.ReadErrorsUncorrected; WrErr=$r.WriteErrorsUncorrected} })
$o['vols'] = @(Get-Partition -ErrorAction SilentlyContinue | Where-Object { [string]$_.DriveLetter -match '^[A-Za-z]$' } | ForEach-Object { $v = $_ | Get-Volume -ErrorAction SilentlyContinue
  [pscustomobject]@{L=[string]$_.DriveLetter; Disk=[string]$_.DiskNumber; Size=$v.Size; Free=$v.SizeRemaining; Label=$v.FileSystemLabel} })
$o | ConvertTo-Json -Depth 4 -Compress
"""

DISK_TEMP_PS = r"""
@(Get-PhysicalDisk -ErrorAction SilentlyContinue | ForEach-Object { $r = $null; try { $r = $_ | Get-StorageReliabilityCounter -ErrorAction Stop } catch {}
  [pscustomobject]@{Id=[string]$_.DeviceId; Temp=$r.Temperature; TempMax=$r.TemperatureMax} }) | ConvertTo-Json -Compress
"""

EVENTS_PS = r"""
$since = [datetime]'%(since)s'
$o = [ordered]@{}
$o['whea'] = @(Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-WHEA-Logger'; StartTime=$since} -ErrorAction SilentlyContinue | Select-Object @{n='t';e={$_.TimeCreated.ToString('s')}},Id,LevelDisplayName,@{n='msg';e={ ($_.Message -replace '\s+',' ') }})
$o['kp41'] = @(Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Kernel-Power'; Id=41; StartTime=$since} -ErrorAction SilentlyContinue | ForEach-Object { $x = [xml]$_.ToXml(); $d = @{}; foreach($n in $x.Event.EventData.Data){ $d[$n.Name] = $n.'#text' }; [pscustomobject]@{ t = $_.TimeCreated.ToString('s'); Id = $_.Id; bug = $d['BugcheckCode']; btn = $d['PowerButtonTimestamp'] } })
$o['bsod'] = @(Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName=@('Microsoft-Windows-WER-SystemErrorReporting','BugCheck'); Id=1001; StartTime=$since} -ErrorAction SilentlyContinue | Select-Object @{n='t';e={$_.TimeCreated.ToString('s')}},Id,@{n='msg';e={ ($_.Message -replace '\s+',' ') }})
$o | ConvertTo-Json -Depth 4 -Compress
"""


# ---------------------------------------------------------------------------------------------------------------
# PLATAFORMA: qué PC es, para aplicar solo los chequeos y consejos que le corresponden
# ---------------------------------------------------------------------------------------------------------------
LAPTOP_CHASSIS = {8, 9, 10, 11, 12, 14, 18, 21, 30, 31, 32}        # SMBIOS: portátil, notebook, tablet, convertible...
RAM_TYPES = {24: "DDR3", 26: "DDR4", 34: "DDR5", 29: "LPDDR3", 30: "LPDDR4", 35: "LPDDR5"}


def rated_ram_speed(part):
    """Velocidad del kit (MT/s) según el número de parte, para las marcas que la codifican de forma conocida.
    None si no se reconoce (Windows no informa el perfil XMP/EXPO)."""
    p = (part or "").upper().replace(" ", "")
    for rx, mul in ((r"^F[45]-(\d{4})", 1),                         # G.Skill: F5-6400J3039G16G, F4-3600C16D
                    (r"X[45]M\d[A-Z]?(\d{4})C\d{2}", 1),             # Corsair: CMK32GX5M2B6000C36
                    (r"^KF[45](\d{2})C\d{2}", 100)):                 # Kingston Fury: KF560C36 = 6000
        m = re.search(rx, p)
        if m:
            v = int(m.group(1)) * mul
            if 1600 <= v <= 12000:
                return v
    return None


def platform_info(sysinfo):
    """Qué PC es: marca y plataforma del CPU, si es notebook, tipo y velocidad de RAM. Todo lo que no se reconoce
    queda en None y los chequeos que dependen de eso no se aplican."""
    si = sysinfo or {}
    name = ((si.get("cpu") or [{}])[0].get("Name") or "").strip()
    nl = name.lower()
    pi = {"cpu": name, "vendor": None, "socket": None, "gen": None, "mobile": False, "x3d": False, "tjmax": None,
          "intel_raptor": False, "laptop": False, "ram_type": None, "rated_mts": None}
    if "amd" in nl or "ryzen" in nl:
        pi["vendor"] = "amd"
        m = re.search(r"ryzen\s+(?:threadripper\s+)?(?:pro\s+)?\d?\s*(\d)(\d{3})([a-z0-9]*)", nl)
        mobile = "ryzen ai" in nl
        if m:
            gen, suf = int(m.group(1)), m.group(3)
            pi["gen"] = gen
            pi["x3d"] = "x3d" in suf
            mobile = mobile or suf.startswith(("h", "u")) or "hs" in suf or "hx" in suf
            if not mobile:
                pi["socket"] = "AM5" if gen >= 7 else "AM4"
        pi["mobile"] = mobile
        pi["tjmax"] = 89 if pi["x3d"] else (100 if mobile else 95)
    elif "intel" in nl:
        pi["vendor"] = "intel"
        m = re.search(r"i[3579]-(\d{4,5})([a-z]*)", nl)
        u = re.search(r"core\(?tm\)?\s*ultra\s*\d\s*(\d{3})([a-z]*)", nl) or re.search(r"ultra\s*\d\s*(\d{3})([a-z]*)", nl)
        suf = ""
        if m:
            num, suf = m.group(1), m.group(2)
            pi["gen"] = int(num[:2]) if len(num) == 5 else int(num[0])
        elif u:
            suf = u.group(2)
            pi["gen"] = "ultra"
        pi["mobile"] = suf.startswith(("h", "u", "p", "g")) or "hx" in suf
        pi["socket"] = None if pi["mobile"] else "Intel"
        pi["intel_raptor"] = (not pi["mobile"]) and pi["gen"] in (13, 14)
        pi["tjmax"] = 105 if pi["gen"] == "ultra" else 100
    chassis = {int(c) for c in (si.get("chassis") or []) if str(c).isdigit()}
    pi["laptop"] = bool(chassis & LAPTOP_CHASSIS) or pi["mobile"] or bool(si.get("battery"))
    rams = si.get("ram") or []
    types = {RAM_TYPES.get(int(r.get("SMBIOSMemoryType") or 0)) for r in rams} - {None}
    pi["ram_type"] = types.pop() if len(types) == 1 else None
    rated = {rated_ram_speed(r.get("PartNumber")) for r in rams} - {None}
    pi["rated_mts"] = min(rated) if rated else None
    if pi["ram_type"] is None and pi["socket"] == "AM5":
        pi["ram_type"] = "DDR5"                     # AM5 solo admite DDR5
    return pi


HEALTH_TXT = {"healthy": "sana", "warning": "con advertencias", "unhealthy": "con fallas"}


def disk_findings(sysinfo):
    """Salud y espacio de los discos (Get-PhysicalDisk + Get-StorageReliabilityCounter + volúmenes). Lógica pura."""
    F = []
    disks = (sysinfo or {}).get("disks") or []
    vols = (sysinfo or {}).get("vols") or []
    for d_ in disks:
        name = (d_.get("Name") or "Disco").strip()
        kind = {"SSD": "SSD", "HDD": "disco rígido"}.get(d_.get("Media"), "disco")
        bus = d_.get("Bus") or ""
        size = (d_.get("Size") or 0) / 1e9
        letters = ", ".join(v_["L"] + ":" for v_ in vols if str(v_.get("Disk")) == str(d_.get("Id")) and v_.get("L"))
        title = "Disco %s: %s (%s%s, %.0f GB%s)" % (d_.get("Id"), name, kind, (" " + bus) if bus and bus != "Unknown" else "",
                                                   size, (", " + letters) if letters else "")
        health = (d_.get("Health") or "").lower()
        parts, sev, acts = [], OK, []
        parts.append("Salud según el disco: %s." % HEALTH_TXT.get(health, d_.get("Health") or "desconocida"))
        if health == "unhealthy":
            sev = CRIT
            acts.append("Hacé copia de seguridad YA y planeá reemplazarlo.")
        elif health == "warning":
            sev = WARN
            acts.append("Hacé copia de seguridad y revisalo con CrystalDiskInfo.")
        if d_.get("Rel"):
            if d_.get("Wear") is not None:
                parts.append("Vida útil usada: %d %%." % d_["Wear"])
                if d_["Wear"] >= 90:
                    sev = CRIT
                    acts.append("Está al final de su vida útil estimada: reemplazalo pronto.")
                elif d_["Wear"] >= 70:
                    sev = max(sev, WARN, key=SEV_ORDER.index)
                    acts.append("Le queda poca vida útil estimada: tené copia de seguridad al día.")
            if d_.get("Temp"):
                lim = d_.get("TempMax") or 70          # si el disco no informa su máximo, 70 °C es un límite prudente
                parts.append("Temperatura ahora: %d °C%s." % (d_["Temp"], (" (máximo de operación %d °C)" % d_["TempMax"])
                                                             if d_.get("TempMax") else ""))
                if d_["Temp"] >= lim - 5:
                    sev = max(sev, WARN, key=SEV_ORDER.index)
                    acts.append("Está caliente: revisá disipador y flujo de aire.")
            if d_.get("Hours"):
                parts.append("Horas encendido: %d." % d_["Hours"])
            errs = (d_.get("RdErr") or 0) + (d_.get("WrErr") or 0)
            if errs:
                sev = max(sev, WARN, key=SEV_ORDER.index)
                parts.append("Errores sin corregir: %d." % errs)
                if not acts:
                    acts.append("Los errores sin corregir son mala señal: hacé copia de seguridad y revisalo con "
                                "CrystalDiskInfo.")
        else:
            parts.append("No informó desgaste ni temperatura (hace falta abrir el programa como administrador, o el disco "
                         "no se los pasa a Windows, como algunos externos USB).")
        if kind == "disco rígido":
            acts.append("Los juegos en un disco rígido cargan lento y traban más: si podés, instalalos en un SSD.")
        F.append((sev, title, " ".join(parts), " ".join(acts)))
    for v_ in vols:
        size, free = v_.get("Size") or 0, v_.get("Free")
        if not size or free is None:
            continue
        pct = 100.0 * free / size
        if pct < 15:
            F.append((WARN if pct < 10 else INFO, "Espacio libre en %s:" % v_.get("L"),
                      "Quedan %.0f GB de %.0f GB (%.0f %%)." % (free / 1e9, size / 1e9, pct),
                      "Dejá al menos 10-15 % libre: un SSD casi lleno escribe más lento y Windows necesita lugar para "
                      "actualizaciones y paginación."))
    return F


def mem_profile_name(pi):
    if pi.get("vendor") == "amd":
        return "EXPO" if (pi.get("ram_type") or "").endswith("DDR5") else "DOCP/XMP"
    return "XMP" if pi.get("vendor") == "intel" else "XMP/EXPO"


def collect_sysinfo():
    ok, out = run_ps(SYSINFO_PS)
    if not ok:
        log_event("ERROR", "No se pudo leer la información del sistema", context=out[:300])
        return None, out
    try:
        d = json.loads(out)
        for k in ("cpu", "ram", "bios", "board", "gpu", "chassis", "battery", "disks", "vols"):
            d[k] = as_list(d.get(k))
        return d, ""
    except Exception:
        log_event("ERROR", "Respuesta de PowerShell ilegible (sysinfo)", sys.exc_info(), context=out[:300])
        return None, "No se pudo interpretar la respuesta de PowerShell"


def disk_temps():
    """Temperatura actual de cada disco según Windows: {número: [°C, °C máximo de operación]}. Hace falta
    administrador; si no se puede leer, devuelve {}. Se usa al empezar y al terminar de medir un juego."""
    if not IS_WINDOWS:
        return {}
    ok, out = run_ps(DISK_TEMP_PS, timeout=30)
    if not ok:
        return {}
    try:
        res = {}
        for r in as_list(json.loads(out or "[]")):
            if r.get("Temp"):
                res[str(r.get("Id"))] = [r.get("Temp"), r.get("TempMax")]
        return res
    except Exception:
        log_event("WARN", "No se pudo leer la temperatura de los discos", sys.exc_info())
        return {}


def collect_events(since_dt):
    script = EVENTS_PS % {"since": since_dt.strftime("%Y-%m-%dT%H:%M:%S")}
    ok, out = run_ps(script, timeout=180)
    if not ok:
        log_event("ERROR", "No se pudieron leer los eventos de Windows", context=out[:300])
        return None, out
    try:
        d = json.loads(out)
        return {"whea": as_list(d.get("whea")), "kp41": as_list(d.get("kp41")),
                "bsod": as_list(d.get("bsod")), "since": since_dt}, ""
    except Exception:
        log_event("ERROR", "Respuesta de PowerShell ilegible (eventos)", sys.exc_info(), context=out[:300])
        return None, "No se pudo interpretar la respuesta de PowerShell"


# ----------------------------------------------------------------------------------------------
# SENSORES (LibreHardwareMonitor mediante el paquete HardwareMonitor)
# ----------------------------------------------------------------------------------------------
class SensorReader:
    name = "LibreHardwareMonitor"

    def __init__(self):
        self.computer = None
        self.error = ""

    def open(self):
        try:
            from HardwareMonitor.Util import OpenComputer
            try:
                self.computer = OpenComputer(cpu=True, motherboard=True, gpu=True, memory=True)
            except TypeError:
                self.computer = OpenComputer(cpu=True, motherboard=True)
            return True
        except Exception as e:
            self.error = str(e)
            log_event("ERROR", "No se pudo abrir LibreHardwareMonitor", sys.exc_info())
            return False

    def snapshot(self):
        out = {}
        if self.computer is None:
            return out
        self.computer.Update()

        def walk(hw):
            htype = str(hw.HardwareType)
            hname = str(hw.Name)
            for s in hw.Sensors:
                v = s.Value
                if v is None:
                    continue
                out[(htype, hname, str(s.SensorType), str(s.Name))] = float(v)
            for sub in hw.SubHardware:
                walk(sub)

        for hw in self.computer.Hardware:
            walk(hw)
        return out

    def close(self):
        try:
            if self.computer is not None:
                self.computer.Close()
        except Exception:
            log_event("ERROR", "Error al cerrar los sensores", sys.exc_info())
        self.computer = None


# ---- Fuente alternativa: memoria compartida de HWiNFO (formato no documentado oficialmente) ----
# Disposición tomada de ingeniería inversa publicada (HWiNFO 6.40, versión 1) y validada contra los
# tamaños que declara la cabecera. Si HWiNFO cambia el formato, parse_hwinfo() lo rechaza sin fallar.
HWINFO_MAP_NAME = "Global\\HWiNFO_SENS_SM2"
HWINFO_MAGIC = b"HWiS"
_HW_HDR = struct.Struct("<4sIIqIIIIII")            # 44 bytes
_HW_SENSOR = struct.Struct("<II128s128s")          # 264 bytes
_HW_ENTRY = struct.Struct("<III128s128s16s4d")     # 316 bytes
_HW_TYPES = {1: "Temperature", 2: "Voltage", 3: "Fan", 4: "Current", 5: "Power", 6: "Clock", 7: "Load", 8: "Other"}
_HW_MAX_ITEMS = 20000


def _cstr(raw):
    raw = raw.split(b"\0", 1)[0]
    try:
        return raw.decode("utf-8").strip()
    except UnicodeDecodeError:
        return raw.decode("cp1252", "replace").strip()


def parse_hwinfo(buf):
    """Valida y decodifica el bloque. Lanza ValueError si el formato no coincide."""
    if len(buf) < _HW_HDR.size:
        raise ValueError("bloque demasiado corto")
    (magic, ver, ver2, last, s_off, s_size, s_cnt, e_off, e_size, e_cnt) = _HW_HDR.unpack_from(buf, 0)
    if magic != HWINFO_MAGIC:
        raise ValueError("firma inválida (HWiNFO inactivo o formato distinto)")
    if s_size < _HW_SENSOR.size or e_size < _HW_ENTRY.size:
        raise ValueError("tamaño de elementos inesperado (¿formato nuevo de HWiNFO?)")
    if s_cnt > _HW_MAX_ITEMS or e_cnt > _HW_MAX_ITEMS:
        raise ValueError("cantidad de elementos fuera de rango")
    if s_off + s_size * s_cnt > len(buf) or e_off + e_size * e_cnt > len(buf):
        raise ValueError("secciones fuera del bloque")
    sensors = []
    for i in range(s_cnt):
        _sid, _inst, n_orig, n_user = _HW_SENSOR.unpack_from(buf, s_off + i * s_size)
        sensors.append(_cstr(n_user) or _cstr(n_orig))
    entries = []
    for i in range(e_cnt):
        t, sidx, _rid, n_orig, n_user, unit, v, _vmin, _vmax, _vavg = _HW_ENTRY.unpack_from(buf, e_off + i * e_size)
        entries.append({"type": t, "sensor_index": sidx, "name": _cstr(n_user) or _cstr(n_orig),
                        "unit": _cstr(unit), "value": v})
    return sensors, entries, {"version": ver, "last_update": last}


def entries_to_snapshot(sensors, entries):
    """Convierte lecturas de HWiNFO al mismo formato de claves que usa el resto del programa."""
    out = {}
    for e in entries:
        v = e["value"]
        if v != v or v in (float("inf"), float("-inf")):
            continue
        idx = e["sensor_index"]
        sname = sensors[idx] if 0 <= idx < len(sensors) else "?"
        up = sname.upper()
        htype = "Cpu" if up.startswith("CPU") else ("Gpu" if up.startswith(("GPU", "DGPU", "IGPU")) else "Otro")
        out[(htype, sname, _HW_TYPES.get(e["type"], "Other"), e["name"])] = float(v)
    return out


def read_hwinfo_buffer():
    """Lee la memoria compartida de HWiNFO. Devuelve (bytes, '') o (None, motivo)."""
    if not IS_WINDOWS:
        return None, "solo Windows"
    try:
        import ctypes
        from ctypes import wintypes
        k32 = ctypes.WinDLL("kernel32", use_last_error=True)
        k32.OpenFileMappingW.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.LPCWSTR]
        k32.OpenFileMappingW.restype = wintypes.HANDLE
        k32.MapViewOfFile.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.DWORD, wintypes.DWORD, ctypes.c_size_t]
        k32.MapViewOfFile.restype = ctypes.c_void_p
        k32.UnmapViewOfFile.argtypes = [ctypes.c_void_p]
        k32.CloseHandle.argtypes = [wintypes.HANDLE]
        k32.VirtualQuery.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_size_t]
        k32.VirtualQuery.restype = ctypes.c_size_t

        class MBI(ctypes.Structure):
            _fields_ = [("BaseAddress", ctypes.c_void_p), ("AllocationBase", ctypes.c_void_p),
                        ("AllocationProtect", wintypes.DWORD), ("PartitionId", wintypes.WORD),
                        ("RegionSize", ctypes.c_size_t), ("State", wintypes.DWORD),
                        ("Protect", wintypes.DWORD), ("Type", wintypes.DWORD)]

        FILE_MAP_READ = 0x0004
        h = k32.OpenFileMappingW(FILE_MAP_READ, False, HWINFO_MAP_NAME)
        if not h:
            return None, ("HWiNFO no está publicando datos (abrilo con 'Shared Memory Support' activado; "
                          "código de Windows %d)" % ctypes.get_last_error())
        try:
            base = k32.MapViewOfFile(h, FILE_MAP_READ, 0, 0, 0)
            if not base:
                return None, "no se pudo mapear la memoria compartida (código %d)" % ctypes.get_last_error()
            try:
                mbi = MBI()
                if not k32.VirtualQuery(base, ctypes.byref(mbi), ctypes.sizeof(mbi)):
                    return None, "no se pudo determinar el tamaño de la memoria compartida"
                size = int(mbi.RegionSize)
                if size < _HW_HDR.size or size > 64 * 1024 * 1024:
                    return None, "tamaño de memoria compartida inesperado (%d bytes)" % size
                return ctypes.string_at(base, size), ""
            finally:
                k32.UnmapViewOfFile(base)
        finally:
            k32.CloseHandle(h)
    except Exception as e:
        log_event("ERROR", "Falló la lectura de la memoria compartida de HWiNFO", sys.exc_info())
        return None, str(e)


class HwinfoReader:
    name = "HWiNFO"

    def __init__(self):
        self.error = ""

    def _read(self):
        for _ in range(4):
            buf, err = read_hwinfo_buffer()
            if buf is None:
                raise RuntimeError(err)
            sensors, entries, _meta = parse_hwinfo(buf)
            if entries:
                return sensors, entries
            time.sleep(0.03)   # HWiNFO vacía y rellena la sección en cada ciclo
        raise RuntimeError("HWiNFO no publicó lecturas (¿la ventana de sensores está abierta?)")

    def open(self):
        try:
            self._read()
            self.error = ""
            return True
        except Exception as e:
            self.error = str(e)
            return False

    def snapshot(self):
        sensors, entries = self._read()
        return entries_to_snapshot(sensors, entries)

    def close(self):
        pass


def has_valid_cpu_temp(snap):
    return any("cpu" in k[0].lower() and k[2].lower() == "temperature" and 0 < v < 150 for k, v in snap.items())


SOURCE_CHOICES = ("Automática", "LibreHardwareMonitor", "HWiNFO")


def choose_source(pref, lhm, hw):
    """lhm/hw: {'opened','valid','n_cpu'}. Devuelve (clave|None, válida, mensaje)."""
    if pref == "LibreHardwareMonitor":
        return ("lhm" if lhm["opened"] else None), lhm["valid"], \
            "" if lhm["valid"] else "LibreHardwareMonitor no entrega una temperatura válida del CPU."
    if pref == "HWiNFO":
        return ("hwinfo" if hw["opened"] else None), hw["valid"], \
            "" if hw["valid"] else "HWiNFO no entrega datos válidos del CPU (¿está abierto con Shared Memory Support?)."
    if hw["valid"]:
        return "hwinfo", True, ""
    if lhm["valid"]:
        return "lhm", True, "HWiNFO no está publicando datos; se usa LibreHardwareMonitor."
    key = "hwinfo" if hw["opened"] else ("lhm" if lhm["opened"] else None)
    return key, False, "Ninguna fuente entrega una temperatura válida del CPU."


def format_dump(snap, title):
    keep = ("temperature", "voltage", "power", "clock", "load", "current")
    rows = sorted(((k, v) for k, v in snap.items() if k[2].lower() in keep), key=lambda kv: kv[0])
    L = ["%s — %d lecturas (se muestran %d)" % (title, len(snap), len(rows))]
    last = None
    for (ht, hn, st, sn), v in rows:
        if (ht, hn) != last:
            L.append("")
            L.append("[%s] %s" % (ht, hn))
            last = (ht, hn)
        L.append("   %-12s %-42s %.3f" % (st, sn, v))
    return "\n".join(L)


def live_summary(snap):
    """Valores resumidos para mostrar en pantalla durante el monitoreo."""
    temp = power = load = None
    for (ht, hn, st, sn), v in snap.items():
        if "cpu" not in ht.lower():
            continue
        s = st.lower()
        n = sn.lower()
        if s == "temperature":
            temp = v if temp is None else max(temp, v)
        elif s == "power" and "package" in n:
            power = v
        elif s == "load" and "total" in n:
            load = v
    return temp, power, load


def start_stress(seconds):
    """Carga sintética del CPU. Cada proceso se autolimita en el tiempo para no quedar huérfano."""
    code = ("import time,math\n"
            "end=time.time()+%d\n"
            "x=0.5\n"
            "while time.time()<end:\n"
            "    for _ in range(20000):\n"
            "        x=math.sin(x)*math.cos(x)+1.0000001\n") % int(seconds)
    procs = []
    for _ in range(os.cpu_count() or 4):
        procs.append(subprocess.Popen([pip_python(), "-c", code], stdin=subprocess.DEVNULL,
                                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                      creationflags=CREATE_NO_WINDOW | BELOW_NORMAL))
    return procs


def stop_stress(procs):
    for p in procs:
        try:
            p.terminate()
        except Exception:
            pass


SERIES_COLS = ("cpu_total", "cpu_max", "cpu_temp", "cpu_w", "gpu_load", "gpu_clk", "gpu_w", "gpu_temp")
_GPU_SKIP = ("memory", "memoria", "soc", "vr ", "d3d", "video", "copy", "bus", "vram")


def extract_metrics(snap):
    """Reduce una lectura completa a las métricas que importan para distinguir límite de CPU o de GPU."""
    m = {}

    def upd(key, v):
        if key not in m or v > m[key]:
            m[key] = v
    for (ht, hn, st, sn), v in snap.items():
        h, s_, n = ht.lower(), st.lower(), sn.lower()
        if h.startswith("cpu"):
            if s_ == "load" and "utiliz" not in n:
                if "cpu total" in n or "total cpu usage" in n or "uso total de cpu" in n:
                    upd("cpu_total", v)
                elif "core max" in n or "max cpu/thread" in n or "uso máximo de cpu" in n or "uso maximo de cpu" in n:
                    upd("cpu_max", v)
            elif s_ == "temperature" and ("tctl" in n or "tdie" in n) and "ccd" not in n:
                upd("cpu_temp", v)
            elif s_ == "power" and ("package" in n or "potencia total de cpu" in n or "total cpu power" in n):
                upd("cpu_w", v)
        elif h.startswith("gpu") and not any(x in n for x in _GPU_SKIP):
            if s_ == "load" and any(x in n for x in ("gpu core", "utiliz", "usage", "uso de la gpu", "uso de gpu")):
                upd("gpu_load", v)
            elif s_ == "clock" and any(x in n for x in ("gpu core", "gpu clock", "reloj de la gpu", "reloj de gpu")):
                upd("gpu_clk", v)
            elif s_ == "power" and any(x in n for x in ("gpu package", "gpu power", "potencia de la gpu", "board power")):
                upd("gpu_w", v)
            elif s_ == "temperature" and "hot" not in n and any(x in n for x in ("gpu core", "gpu temperature", "temperatura de la gpu")):
                upd("gpu_temp", v)
    return m


def write_series_csv(series):
    """Guarda la serie por segundo. Devuelve la ruta o None."""
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    for d in (data_dir("temporales"), tempfile.gettempdir()):
        try:
            pth = os.path.join(d, "serie_%s.csv" % stamp)
            with open(pth, "w", encoding="utf-8", newline="") as f:
                f.write("t_s," + ",".join(SERIES_COLS) + ",wall\n")
                for t, m in series:
                    f.write("%s,%s,%s\n" % (t, ",".join(("%.2f" % m[c]) if m.get(c) is not None else "" for c in SERIES_COLS),
                                            ("%.2f" % m["_wall"]) if m.get("_wall") is not None else ""))
            return pth
        except Exception:
            continue
    return None


def load_series_csv(path):
    """Lee una serie guardada. Sin columna de hora real, la ancla a la fecha del archivo (aproximado)."""
    out = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            try:
                t = float(row.get("t_s") or 0)
            except Exception:
                continue
            m = {}
            for c in SERIES_COLS:
                v = _f(row, c)
                if v is not None:
                    m[c] = v
            w = _f(row, "wall")
            if w is not None:
                m["_wall"] = w
            out.append((t, m))
    if out and "_wall" not in out[-1][1]:
        end = os.path.getmtime(path)
        last = out[-1][0]
        for t, m in out:
            m["_wall"] = end - (last - t)
    return out


def find_series_for(t0, t1):
    """Busca la serie guardada que más se superpone con [t0, t1]."""
    best, best_ov = None, 0.0
    dirs = [data_dir("informes"), data_dir("temporales")]
    for d in dirs:
        try:
            names = [n for n in os.listdir(d) if n.startswith("serie_") and n.endswith(".csv")]
        except Exception:
            continue
        for n in names:
            pth = os.path.join(d, n)
            try:
                sr = load_series_csv(pth)
            except Exception:
                continue
            if not sr:
                continue
            a, b = sr[0][1]["_wall"], sr[-1][1]["_wall"]
            ov = max(0.0, min(b, t1) - max(a, t0))
            if ov > best_ov:
                best, best_ov = sr, ov
    return best or []


def find_last_capture():
    best = None
    dirs = list(tools_dirs())
    root = session_root()
    if root:
        try:
            dirs += [os.path.join(root, n) for n in os.listdir(root)]
        except Exception:
            pass
    for d in dirs:
        try:
            for n in os.listdir(d):
                if n.startswith("cuadros_") and n.endswith(".csv"):
                    pth = os.path.join(d, n)
                    mt = os.path.getmtime(pth)
                    if best is None or mt > best[0]:
                        best = (mt, pth)
        except Exception:
            continue
    return best[1] if best else None


def reanalyze_capture(path, target=165, game=None, progress=None):
    """Reanaliza un CSV de PresentMon ya guardado (usa los datos de inicio si existen)."""
    meta = {}
    side = os.path.splitext(path)[0] + ".json"
    try:
        with open(side, encoding="utf-8") as f:
            meta = json.load(f)
    except Exception:
        pass
    if meta.get("wall0") is not None:
        frames, per_app, game, note = parse_presentmon_csv(path, meta.get("qpc0_ms"), meta["wall0"], meta.get("wall1"), game=game,
                                                           progress=progress)
    else:
        frames, per_app, game, note = parse_presentmon_csv(path, None, None, None, game=game, anchor_end=os.path.getmtime(path),
                                                           progress=progress)
    series = []
    if frames:
        local = os.path.join(os.path.dirname(path), "serie.csv")
        series = load_series_csv(local) if os.path.exists(local) else find_series_for(frames[0][0], frames[-1][0])
    disp = pick_display([(tuple(k), n) for k, n in (meta.get("display") or [])], game)
    fp = analyze_fps(frames, series, target, game, per_app, note, display=disp, overlay=meta.get("hud_vis"))
    fp["source_file"] = os.path.basename(path)
    try:
        analyze_system_play(fp, meta)
    except Exception:
        log_event("ERROR", "No se pudo analizar memoria/disco de la partida", sys.exc_info())
    try:
        analyze_net_play(fp, meta.get("net"))
    except Exception:
        log_event("ERROR", "No se pudo analizar la red de la partida", sys.exc_info())
    if not frames:
        fp["error"] = note
    return fp


class Monitor(threading.Thread):
    def __init__(self, reader, out_q, stress_seconds=0, interval=1.0):
        super().__init__(name="Monitor", daemon=True)
        self.reader = reader
        self.q = out_q
        self.stress_seconds = stress_seconds
        self.interval = interval
        self.stop_event = threading.Event()
        self.stats = {}          # clave -> [min, max, suma, n, ultimo]
        self.started = None
        self.ended = None
        self.errors = 0
        self.procs = []
        self.series = []
        self._lock = threading.Lock()

    def run(self):
        self.started = time.time()
        try:
            if self.stress_seconds:
                self.procs = start_stress(self.stress_seconds)
                self.q.put(("log", "Carga sintética iniciada (%d procesos)." % len(self.procs)))
            while not self.stop_event.is_set():
                t0 = time.time()
                try:
                    snap = self.reader.snapshot()
                    with self._lock:
                        if len(self.series) < 20000:
                            _m = extract_metrics(snap)
                            _m["_wall"] = time.time()
                            self.series.append((round(time.time() - self.started, 1), _m))
                        for k, v in snap.items():
                            e = self.stats.get(k)
                            if e is None:
                                self.stats[k] = [v, v, v, 1, v]
                            else:
                                e[0] = min(e[0], v)
                                e[1] = max(e[1], v)
                                e[2] += v
                                e[3] += 1
                                e[4] = v
                    self.q.put(("tick", live_summary(snap), int(time.time() - self.started)))
                except Exception:
                    self.errors += 1
                    if self.errors <= 3:
                        log_event("ERROR", "Falló una lectura de sensores", sys.exc_info())
                    if self.errors >= 10:
                        self.q.put(("log", "Demasiados errores leyendo sensores; se detiene el monitoreo."))
                        break
                self.stop_event.wait(max(0.05, self.interval - (time.time() - t0)))
        finally:
            stop_stress(self.procs)
            self.ended = time.time()
            self.q.put(("monitor_done",))

    def summary(self):
        dur = (self.ended or time.time()) - (self.started or time.time())
        with self._lock:
            stats = {k: {"min": v[0], "max": v[1], "avg": v[2] / v[3], "n": v[3], "last": v[4]}
                     for k, v in self.stats.items()}
            series = list(self.series)
        return {"duration": dur, "stress": bool(self.stress_seconds), "stats": stats,
                "running": self.ended is None, "series": series}


# ----------------------------------------------------------------------------------------------
# TEST DE RAM INTEGRADO (sin permisos especiales ni programas externos)
# Varios procesos reservan memoria con numpy, la llenan con patrones y verifican lo escrito.
# Es un filtro útil, NO equivale a TestMem5 / MemTest86: un error es una señal real; que pase limpio
# no prueba estabilidad por sí solo.
# ----------------------------------------------------------------------------------------------
RAMTEST_MIN_MINUTES = 5
RAMTEST_TIME_SCALE = 1.0   # solo para pruebas automáticas del propio programa

RAM_WORKER_CODE = r"""
import sys, time, json
import numpy as np
size_mb = int(sys.argv[1]); end = float(sys.argv[2]); wid = int(sys.argv[3]); inject = float(sys.argv[4])
def out(d):
    sys.stdout.write(json.dumps(d) + "\n"); sys.stdout.flush()
try:
    n = size_mb * 1024 * 1024 // 8
    arr = np.empty(n, dtype=np.uint64)
except MemoryError:
    out({"t": "fatal", "w": wid, "msg": "sin memoria suficiente para %d MB" % size_mb}); sys.exit(2)
CH = 1 << 22
errors = 0
passes = 0
t0 = time.time()
injected = False
base_seed = int(t0) + wid * 1000003

def fill(gen):
    for i in range(0, n, CH):
        j = min(n, i + CH)
        arr[i:j] = gen(i, j)

def verify(name, gen):
    global errors
    bad = 0
    first = None
    for i in range(0, n, CH):
        j = min(n, i + CH)
        diff = arr[i:j] != gen(i, j)
        c = int(np.count_nonzero(diff))
        if c:
            bad += c
            if first is None:
                first = i + int(np.argmax(diff))
    if bad:
        errors += bad
        out({"t": "error", "w": wid, "pattern": name, "count": bad, "offset_mb": round(first * 8 / 1048576.0, 2)})
    return bad

def const(v):
    c = np.uint64(v)
    return lambda i, j: c

GOLD = np.uint64(0x9E3779B97F4A7C15)
patterns = [
    ("const 0xAAAA", const(0xAAAAAAAAAAAAAAAA)), ("const 0x5555", const(0x5555555555555555)),
    ("const 0x0000", const(0)), ("const 0xFFFF", const(0xFFFFFFFFFFFFFFFF)),
    ("const 0x00FF", const(0x00FF00FF00FF00FF)), ("const 0xFF00", const(0xFF00FF00FF00FF00)),
    ("direccion", lambda i, j: np.arange(i, j, dtype=np.uint64) * GOLD),
]
while time.time() < end:
    todo = list(patterns)
    seed = base_seed + passes * 7919
    todo.append(("aleatorio", lambda i, j, sd=seed: np.random.default_rng([sd, i]).integers(
        0, 2 ** 64 - 1, size=j - i, dtype=np.uint64, endpoint=True)))
    for name, gen in todo:
        if time.time() >= end:
            break
        fill(gen)
        if inject > 0 and not injected and time.time() - t0 > inject:
            arr[min(n - 1, 12345)] ^= np.uint64(1)
            injected = True
        verify(name, gen)
    else:
        passes += 1
        out({"t": "pass", "w": wid, "passes": passes, "mb": size_mb})
out({"t": "done", "w": wid, "passes": passes, "errors": errors})
"""


def available_ram_mb():
    """Memoria física disponible en MB, o None si no se puede determinar."""
    try:
        if IS_WINDOWS:
            import ctypes

            class MEMSTAT(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32),
                            ("ullTotalPhys", ctypes.c_uint64), ("ullAvailPhys", ctypes.c_uint64),
                            ("ullTotalPageFile", ctypes.c_uint64), ("ullAvailPageFile", ctypes.c_uint64),
                            ("ullTotalVirtual", ctypes.c_uint64), ("ullAvailVirtual", ctypes.c_uint64),
                            ("ullAvailExtendedVirtual", ctypes.c_uint64)]
            ms = MEMSTAT()
            ms.dwLength = ctypes.sizeof(ms)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(ms)):
                return int(ms.ullAvailPhys // (1024 * 1024))
        else:
            with open("/proc/meminfo", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("MemAvailable:"):
                        return int(line.split()[1]) // 1024
    except Exception:
        log_event("ERROR", "No se pudo leer la memoria disponible", sys.exc_info())
    return None


def ensure_numpy(say):
    add_user_site()
    if module_available("numpy"):
        return True, ""
    ok, err = pip_install("numpy", say)
    if not ok:
        return False, err
    if not module_available("numpy"):
        return False, "numpy no quedó disponible después de instalarlo"
    return True, ""


class RamTest(threading.Thread):
    def __init__(self, out_q, minutes, fraction, inject=0.0, total_mb=None):
        super().__init__(name="RamTest", daemon=True)
        self.q = out_q
        self.minutes = minutes
        self.fraction = fraction
        self.inject = inject
        self.total_mb = total_mb
        self.stop_event = threading.Event()
        self.procs = []
        self.passes = {}
        self.errors = []
        self.error_count = 0
        self.fatal = []
        self.workers = 0
        self.mb_each = 0
        self.started = None
        self.ended = None
        self.completed = 0
        self._lock = threading.Lock()

    def _reader(self, wid, proc):
        extra = 0
        try:
            for line in proc.stdout:
                line = line.strip()
                if not line:
                    continue
                try:
                    d = json.loads(line)
                except Exception:
                    extra += 1
                    if extra <= 5:
                        log_event("WARN", "Salida inesperada del proceso de prueba %d: %s" % (wid, line[:200]))
                    continue
                t = d.get("t")
                with self._lock:
                    if t == "pass":
                        self.passes[wid] = d.get("passes", 0)
                    elif t == "error":
                        self.error_count += int(d.get("count", 0))
                        if len(self.errors) < 50:
                            self.errors.append(d)
                    elif t == "fatal":
                        self.fatal.append(d.get("msg", "error desconocido"))
                    elif t == "done":
                        self.completed += 1
                if t == "error":
                    msg = ("ERROR DE MEMORIA (proceso %d): patrón '%s', %d palabra(s) distintas, primera cerca de %.1f MB."
                           % (wid, d.get("pattern"), d.get("count", 0), d.get("offset_mb", 0)))
                    self.q.put(("log", msg))
                    log_event("ERROR", "Test de RAM: " + msg)
                elif t == "fatal":
                    self.q.put(("log", "El proceso %d no pudo iniciar: %s" % (wid, d.get("msg"))))
        except Exception:
            log_event("ERROR", "Falló la lectura del proceso de prueba %d" % wid, sys.exc_info())

    def run(self):
        self.started = time.time()
        readers = []
        try:
            self.workers = max(2, min(12, (os.cpu_count() or 4) // 2))
            avail = available_ram_mb()
            if self.total_mb:
                total = int(self.total_mb)
            else:
                total = int((avail if avail else 2048 / max(self.fraction, 0.1)) * self.fraction)
            if avail:
                total = min(total, int(avail * 0.85))
            self.mb_each = max(16, total // self.workers)
            duration = self.minutes * 60.0 * RAMTEST_TIME_SCALE
            self.duration = duration
            end = time.time() + duration
            self.q.put(("log", "Test de RAM: %d procesos x %d MB (%.1f GB en total), %.0f s." % (
                self.workers, self.mb_each, self.workers * self.mb_each / 1024.0, duration)))
            for i in range(self.workers):
                pr = subprocess.Popen([pip_python(), "-u", "-c", RAM_WORKER_CODE, str(self.mb_each), repr(end), str(i), repr(self.inject)],
                                      stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                      text=True, encoding="utf-8", errors="replace",
                                      creationflags=CREATE_NO_WINDOW | BELOW_NORMAL)
                self.procs.append(pr)
                th = threading.Thread(target=self._reader, args=(i, pr), name="lector-ram-%d" % i, daemon=True)
                th.start()
                readers.append(th)
            while not self.stop_event.is_set() and time.time() < end + 3 and any(p.poll() is None for p in self.procs):
                self.stop_event.wait(0.5)
                with self._lock:
                    total_passes = sum(self.passes.values())
                    errs = self.error_count
                self.q.put(("ramtick", int(time.time() - self.started), total_passes, errs, getattr(self, "duration", 0)))
        except Exception:
            log_event("ERROR", "Falló el test de RAM", sys.exc_info())
            self.q.put(("log", "El test de RAM falló (detalle en error_log.txt)."))
        finally:
            for pr in self.procs:
                try:
                    if pr.poll() is None:
                        pr.terminate()
                except Exception:
                    pass
            for pr in self.procs:
                try:
                    pr.wait(timeout=5)
                except Exception:
                    pass
            for th in readers:
                th.join(timeout=3)
            self.ended = time.time()
            self.q.put(("ramtest_done",))

    def summary(self):
        with self._lock:
            return {"duration": (self.ended or time.time()) - (self.started or time.time()),
                    "workers": self.workers, "mb_each": self.mb_each,
                    "passes": sum(self.passes.values()), "errors": self.error_count,
                    "details": list(self.errors[:10]), "fatal": list(self.fatal),
                    "stopped_early": self.stop_event.is_set(), "completed": self.completed}


# ----------------------------------------------------------------------------------------------
# MEDICIÓN DE FPS CON PRESENTMON (herramienta oficial, código abierto, de Intel / GameTechDev)
# Mide cada cuadro del juego: tiempo entre cuadros, cuánto trabajó el CPU y cuánto la GPU.
# Necesita administrador (o el grupo "Performance Log Users"), que el programa ya usa.
# ----------------------------------------------------------------------------------------------
PM_REPO_API = "https://api.github.com/repos/GameTechDev/PresentMon/releases?per_page=15"
PM_RELEASES_PAGE = "https://github.com/GameTechDev/PresentMon/releases"
PM_ASSET_RE = re.compile(r"^PresentMon-(\d+(?:\.\d+)*)-x64\.exe$", re.I)
PM_SESSION = "DiagnosticoBIOS_PM"
PM_BUFFER = 8192
PM_EXCLUDE = ("dwm.exe", "explorer.exe", "searchhost.exe", "textinputhost.exe", "applicationframehost.exe",
              "shellexperiencehost.exe", "startmenuexperiencehost.exe", "lockapp.exe", "systemsettings.exe")
NOT_GAMES = PM_EXCLUDE + ("python.exe", "pythonw.exe", "hwinfo64.exe", "discord.exe", "steamwebhelper.exe", "steam.exe",
                          "eadesktop.exe", "eabackgroundservice.exe", "chrome.exe", "msedge.exe", "firefox.exe", "opera.exe",
                          "radeonsoftware.exe", "amdrsserv.exe", "obs64.exe", "nvcontainer.exe", "<unknown>", "<error>",
                          "msedgewebview2.exe", "widgets.exe", "spotify.exe", "whatsapp.exe")


def tools_dirs():
    return [data_dir("herramientas")]


def _ver_tuple(v):
    try:
        return tuple(int(x) for x in v.split("."))
    except Exception:
        return (0,)


def find_local_presentmon():
    best = None
    for d in tools_dirs():
        try:
            for name in os.listdir(d):
                m = PM_ASSET_RE.match(name)
                if m:
                    cand = (_ver_tuple(m.group(1)), os.path.join(d, name))
                    if best is None or cand[0] > best[0]:
                        best = cand
        except Exception:
            continue
    return best[1] if best else None


def authenticode_status(path):
    """Estado de la firma digital de Windows. Devuelve (estado, firmante) o (None, motivo)."""
    ps = ("$s = Get-AuthenticodeSignature -LiteralPath '%s'; "
          "[pscustomobject]@{st=[string]$s.Status; who=[string]$s.SignerCertificate.Subject} | ConvertTo-Json -Compress") % path.replace("'", "''")
    ok, out = run_ps(ps, timeout=60)
    if not ok:
        return None, out[:200]
    try:
        d = json.loads(out)
        return d.get("st"), d.get("who") or ""
    except Exception:
        return None, "respuesta ilegible"


def pick_presentmon_asset(releases):
    """De la lista de versiones de GitHub, elige la consola x64 más nueva (no borrador ni beta)."""
    for rel in releases or []:
        if rel.get("draft") or rel.get("prerelease"):
            continue
        for a in rel.get("assets") or []:
            if PM_ASSET_RE.match(a.get("name") or ""):
                return rel.get("tag_name"), a
    return None, None


NET_ATTEMPTS = 3
NET_BACKOFF_S = (2, 5)


def _http_get(url, timeout=60, attempts=NET_ATTEMPTS, sleep=time.sleep, progress=None, cancel=None):
    """GET con tiempo límite y hasta 3 intentos. No reintenta errores definitivos (404, 403...).
    progress(hecho, total) se llama mientras descarga (total = None si el servidor no lo informa)."""
    import urllib.error
    last = None
    for i in range(attempts):
        if cancel is not None and cancel.is_set():
            raise Cancelled()
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "DiagnosticoPC/" + VERSION,
                                                       "Accept": "application/vnd.github+json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                if progress is None and cancel is None:
                    return r.read()
                try:
                    total = int(r.headers.get("Content-Length") or 0) or None
                except Exception:
                    total = None
                buf, done = [], 0
                while True:
                    if cancel is not None and cancel.is_set():
                        raise Cancelled()
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    buf.append(chunk)
                    done += len(chunk)
                    if progress:
                        progress(done, total)
                return b"".join(buf)
        except urllib.error.HTTPError as e:
            last = e
            if e.code < 500 and e.code != 429:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            last = e
        log_event("WARN", "Fallo de red (intento %d de %d)" % (i + 1, attempts), context="%s: %s" % (url, last))
        if i < attempts - 1:
            sleep(NET_BACKOFF_S[min(i, len(NET_BACKOFF_S) - 1)])
    raise OSError("sin respuesta después de %d intentos (%s)" % (attempts, last))


# ---- ACTUALIZACIONES: desde GitHub (si está configurado) o desde un .pyw descargado. Guarda las versiones viejas
# en C:\DiagnosticoPC\versiones para poder volver atrás. Solo mira al abrir el programa o el panel (nada de fondo).
UPDATE_REPO = "vildoza-art/diagnostico-pc"   # dónde se publican las versiones (vacío = solo desde archivo)
UPDATE_ASSET = "diagnostico_bios.pyw"
HERO_SUB = "Un toque: refresco rápido · flecha: elegir"
UPDATE_CHECK_EVERY_S = 3 * 3600           # GitHub: como mucho cada 3 horas (al abrir el programa o el panel)
UPDATE_KEEP = 10
UPDATE_MARK = 'APP_TITLE = "Diagnóstico de PC y juegos"'
_UPD_NAME_RX = re.compile(r"^diagnostico_bios.*\.pyw$", re.I)
_UPD_VER_RX = re.compile(r'^VERSION = "(\d+(?:\.\d+){1,3})"\s*$', re.M)


def version_tuple(v):
    try:
        return tuple(int(x) for x in str(v).strip().lstrip("vV").split("."))
    except Exception:
        return (0,)


def update_check_source(data):
    """Revisa que un .pyw sea este programa y no esté dañado. Devuelve (versión, None) o (None, motivo). Lógica pura."""
    try:
        txt = data.decode("utf-8") if isinstance(data, (bytes, bytearray)) else str(data)
    except UnicodeDecodeError:
        return None, "el archivo no es texto (¿está dañado?)"
    if UPDATE_MARK not in txt:
        return None, "no es este programa"
    m = _UPD_VER_RX.search(txt)
    if not m:
        return None, "no tiene número de versión"
    try:
        compile(txt, "diagnostico_bios.pyw", "exec")
    except SyntaxError as e:
        return None, "el archivo está incompleto o dañado (línea %s)" % e.lineno
    if 'if __name__ == "__main__":' not in txt[-3000:]:      # cortado justo en un fin de línea: compila, pero falta el final
        return None, "el archivo está incompleto o dañado (le falta el final)"
    return m.group(1), None


def downloads_dir():
    """La carpeta Descargas de Windows (aunque la hayas movido de lugar)."""
    if IS_WINDOWS:
        try:
            import ctypes
            from ctypes import wintypes

            class GUID(ctypes.Structure):
                _fields_ = [("D1", wintypes.DWORD), ("D2", wintypes.WORD), ("D3", wintypes.WORD), ("D4", ctypes.c_ubyte * 8)]
            g = GUID(0x374DE290, 0x123F, 0x4565, (ctypes.c_ubyte * 8)(0x91, 0x64, 0x39, 0xC4, 0x92, 0x5E, 0x46, 0x7B))
            p = ctypes.c_wchar_p()
            if ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(g), 0, None, ctypes.byref(p)) == 0:
                d = p.value
                ctypes.windll.ole32.CoTaskMemFree(p)
                if d and os.path.isdir(d):
                    return d
        except Exception:
            pass
    d = os.path.join(os.path.expanduser("~"), "Downloads")
    return d if os.path.isdir(d) else None


def update_find_local(folder=None, current=None):
    """El .pyw de este programa más nuevo que haya en Descargas: (ruta, versión) o (None, None)."""
    folder = folder or downloads_dir()
    cur = version_tuple(current or VERSION)
    best = (None, None)
    if not folder:
        return best
    try:
        names = [n for n in os.listdir(folder) if _UPD_NAME_RX.match(n)]
    except OSError:
        return best
    cands = []                                   # primero solo se lee el número de versión (rápido)...
    for n in names:
        p = os.path.join(folder, n)
        try:
            if os.path.getsize(p) > 20 * 2 ** 20:
                continue
            with open(p, "rb") as f:
                head = f.read(262144).decode("utf-8", "replace")
        except OSError:
            continue
        mv = _UPD_VER_RX.search(head)
        if mv and version_tuple(mv.group(1)) > cur:
            cands.append((version_tuple(mv.group(1)), p))
    for _vt, p in sorted(cands, reverse=True):   # ...y se revisa a fondo solo la más nueva que sirva
        try:
            with open(p, "rb") as f:
                ver, err = update_check_source(f.read())
        except OSError:
            continue
        if ver and not err and version_tuple(ver) > cur:
            return (p, ver)
    return best


def update_check_online(repo=None, http_get=None):
    """Última versión publicada en GitHub: {"version", "url", "sha256", "notes"} o None. Un solo intento y poco
    tiempo de espera: sin internet no demora nada."""
    repo = UPDATE_REPO if repo is None else repo
    if not repo:
        return None
    get_ = http_get or (lambda u: _http_get(u, timeout=8, attempts=1))
    rel = json.loads(get_("https://api.github.com/repos/%s/releases/latest" % repo).decode("utf-8"))
    ver = (rel.get("tag_name") or "").lstrip("vV")
    asset = next((a for a in rel.get("assets") or [] if a.get("name") == UPDATE_ASSET), None)
    if not ver or not asset:
        return None
    dig = asset.get("digest") or ""
    return {"version": ver, "url": asset.get("browser_download_url"), "notes": (rel.get("body") or "")[:600],
            "sha256": dig.split(":", 1)[1].lower() if dig.lower().startswith("sha256:") else None}


def update_download(info, http_get=None, progress=None, cancel=None):
    """Baja el .pyw publicado y lo verifica (huella SHA-256 que informa GitHub y que sea este programa)."""
    import hashlib
    get_ = http_get or (lambda u: _http_get(u, timeout=60, progress=progress, cancel=cancel))
    data = get_(info["url"])
    if info.get("sha256") and hashlib.sha256(data).hexdigest() != info["sha256"]:
        raise OSError("la descarga no coincide con la publicada (se descartó)")
    ver, err = update_check_source(data)
    if err:
        raise OSError("la versión descargada no sirve: " + err)
    if version_tuple(ver) != version_tuple(info["version"]):
        raise OSError("la versión descargada (%s) no es la anunciada (%s)" % (ver, info["version"]))
    return data


def versions_dir():
    return data_dir("versiones")


def versions_list():
    """Versiones guardadas, de la más nueva a la más vieja: [(versión, ruta)]."""
    out = []
    try:
        for n in os.listdir(versions_dir()):
            m = re.match(r"^diagnostico_bios_v?(\d+(?:\.\d+){1,3})\.pyw$", n)
            if m:
                out.append((m.group(1), os.path.join(versions_dir(), n)))
    except OSError:
        pass
    return sorted(out, key=lambda x: version_tuple(x[0]), reverse=True)


def _versions_keep(path_bytes, ver):
    dst = os.path.join(versions_dir(), "diagnostico_bios_%s.pyw" % ver)
    if not os.path.exists(dst):
        atomic_write_bytes(dst, path_bytes)
    for _v, p in versions_list()[UPDATE_KEEP:]:          # solo las últimas 10
        try:
            os.remove(p)
        except OSError:
            pass


def update_apply(data, target=None, allow_older=False):
    """Reemplaza este programa por 'data' (bytes del .pyw nuevo), guardando antes una copia del actual.
    Si algo falla, el programa queda como estaba. Devuelve la versión instalada."""
    target = target or os.path.abspath(__file__)
    ver, err = update_check_source(data)
    if err:
        raise OSError(err)
    if not allow_older and version_tuple(ver) <= version_tuple(VERSION):
        raise OSError("la versión %s no es más nueva que la que tenés (%s)" % (ver, VERSION))
    with open(target, "rb") as f:
        cur = f.read()
    cur_ver, _e = update_check_source(cur)
    _versions_keep(cur, cur_ver or VERSION)                  # copia de lo que había
    tmp = target + ".nuevo"
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, target)                              # cambio de un solo paso: o queda el viejo o el nuevo
    except PermissionError:
        try:
            os.remove(tmp)
        except OSError:
            pass
        raise OSError("Windows no dejó reemplazar el programa (abrilo como administrador)")
    _versions_keep(data, ver)
    log_event("INFO", "Programa actualizado de %s a %s" % (VERSION, ver), context=target)
    return ver


def relaunch_after_update(hidden=False, extra=()):
    """Abre la versión nueva (con los mismos permisos) y la copia actual se cierra después."""
    exe = sys.executable
    w = os.path.join(os.path.dirname(exe), "pythonw.exe")
    if os.path.isfile(w):
        exe = w
    args = [exe, os.path.abspath(__file__), "--relanzado"] + ([AUTOSTART_ARG] if hidden else []) + list(extra)
    subprocess.Popen(args, cwd=APP_DIR, creationflags=CREATE_NO_WINDOW if IS_WINDOWS else 0, close_fds=True)


def download_presentmon(say, http_get=None, verify_signature=None, progress=None, cancel=None):
    """Descarga la consola de PresentMon desde el repositorio oficial y la verifica. Devuelve (ruta, error)."""
    if http_get is None:
        def http_get(url, timeout=60):
            return _http_get(url, timeout=timeout, progress=progress if url != PM_REPO_API else None, cancel=cancel)
    verify_signature = verify_signature or authenticode_status
    try:
        releases = json.loads(http_get(PM_REPO_API).decode("utf-8"))
    except Cancelled:
        raise
    except Exception as e:
        log_event("ERROR", "No se pudo consultar las versiones de PresentMon en GitHub", sys.exc_info())
        return None, "no se pudo consultar GitHub (%s)" % e
    tag, asset = pick_presentmon_asset(releases)
    if not asset:
        return None, "no encontré la consola de PresentMon (PresentMon-X.Y.Z-x64.exe) en las últimas versiones"
    name, size = asset["name"], int(asset.get("size") or 0)
    digest = (asset.get("digest") or "").lower()
    say("Descargando %s (%s, %.1f MB) desde el repositorio oficial de GitHub..." % (name, tag, size / 1048576.0))
    last_err = "ninguna carpeta escribible"
    for d in tools_dirs():
        tmp = None
        try:
            os.makedirs(d, exist_ok=True)
            try:
                data = http_get(asset["browser_download_url"], timeout=300)
            except Cancelled:
                raise
            if size and len(data) != size:
                return None, "la descarga quedó incompleta (%d de %d bytes)" % (len(data), size)
            if data[:2] != b"MZ":
                return None, "el archivo descargado no es un ejecutable de Windows"
            sha = hashlib.sha256(data).hexdigest()
            if digest.startswith("sha256:") and digest[7:] != sha:
                return None, "la huella SHA-256 no coincide con la publicada en GitHub; no se usa"
            tmp = os.path.join(data_dir("temporales"), name + ".descarga")
            with open(tmp, "wb") as f:
                f.write(data)
            st, who = verify_signature(tmp)
            sig_ok = (st == "Valid")
            if not sig_ok and not digest.startswith("sha256:"):
                os.remove(tmp)
                return None, ("no pude verificar el archivo (firma: %s; GitHub no publicó huella). Por seguridad no lo uso. "
                              "Descargalo a mano desde %s y ponelo en la carpeta 'herramientas'." % (st or who, PM_RELEASES_PAGE))
            final = os.path.join(d, name)
            os.replace(tmp, final)
            with open(final + ".verificado", "w", encoding="utf-8") as f:
                f.write("sha256=%s\nfirma=%s %s\nversion=%s\n" % (sha, st, who, tag))
            say("PresentMon listo (%s). Verificación: %s%s." % (
                tag, "huella SHA-256 de GitHub" if digest.startswith("sha256:") else "",
                (" + firma digital válida" if digest.startswith("sha256:") else "firma digital válida") if sig_ok else ""))
            return final, ""
        except Exception as e:
            log_event("ERROR", "Falló la descarga de PresentMon en %s" % d, sys.exc_info())
            last_err = str(e)
            try:
                if tmp and os.path.exists(tmp):
                    os.remove(tmp)
            except Exception:
                pass
    return None, last_err


def ensure_presentmon(say, progress=None, cancel=None):
    path = find_local_presentmon()
    if path:
        if not os.path.exists(path + ".verificado"):
            st, who = authenticode_status(path)
            if st != "Valid":
                say("Aviso: %s no tiene firma válida (%s). Usalo solo si lo bajaste de %s." % (
                    os.path.basename(path), st or who, PM_RELEASES_PAGE))
                log_event("WARN", "PresentMon local sin firma válida", context="%s %s" % (st, who))
        return path, ""
    return download_presentmon(say, progress=progress, cancel=cancel)


NET_INET = "1.1.1.1"       # referencia de internet (Cloudflare): responde rápido y desde Sudamérica tiene servidores cerca


class NetSampler:
    """Ping al router y a internet una vez por segundo, SOLO mientras se mide un juego (un hilo que termina al parar).
    Usa la función de ping de Windows (IcmpSendEcho), sin abrir procesos. Cada fila: [hora, ms router, ms internet];
    -1 = sin respuesta (paquete perdido), None = no se midió (no se encontró el router)."""

    def __init__(self):
        import ctypes
        import socket
        self._ct, self._sock = ctypes, socket
        self.rows = []
        self.gw = None
        self.inet = NET_INET
        self._stop = threading.Event()
        self._th = None
        self._ip = ctypes.WinDLL("iphlpapi", use_last_error=True)
        self._ip.IcmpCreateFile.restype = ctypes.c_void_p
        self._ip.IcmpCloseHandle.argtypes = [ctypes.c_void_p]
        self._ip.IcmpSendEcho.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_uint16,
                                          ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32]
        self._ip.IcmpSendEcho.restype = ctypes.c_uint32
        self._h = self._ip.IcmpCreateFile()
        if not self._h or self._h == ctypes.c_void_p(-1).value:
            raise OSError("IcmpCreateFile falló")
        self.gw = self._gateway()

    def _addr(self, ip):
        return struct.unpack("<I", self._sock.inet_aton(ip))[0]

    def _gateway(self):
        """El router: el 'siguiente salto' que Windows usa para llegar a internet (GetBestRoute)."""
        ct = self._ct
        row = (ct.c_uint32 * 14)()
        if self._ip.GetBestRoute(ct.c_uint32(self._addr(self.inet)), ct.c_uint32(0), ct.byref(row)) != 0:
            return None
        hop = row[3]
        return self._sock.inet_ntoa(struct.pack("<I", hop)) if hop else None

    def ping(self, ip, timeout_ms=1000):
        ct = self._ct
        data = b"diagnostico-pc-32-bytes-de-ping!"
        buf = ct.create_string_buffer(256)
        n = self._ip.IcmpSendEcho(ct.c_void_p(self._h), ct.c_uint32(self._addr(ip)), data, len(data), None,
                                  buf, ct.sizeof(buf), timeout_ms)
        if not n:
            return -1
        _a, status, rtt = struct.unpack_from("<III", buf.raw, 0)
        return float(rtt) if status == 0 else -1

    def start(self):
        self._th = threading.Thread(target=self._run, name="ping", daemon=True)
        self._th.start()

    def _run(self):
        while not self._stop.is_set():
            t0 = time.time()
            try:
                g = self.ping(self.gw) if self.gw else None
                i = self.ping(self.inet)
                self.rows.append([round(t0, 2), g, i])
            except Exception:
                log_event("WARN", "Falló un ping durante la medición", sys.exc_info())
                self._stop.wait(5)
            self._stop.wait(max(0.05, 1.0 - (time.time() - t0)))

    def stop(self):
        self._stop.set()
        if self._th:
            self._th.join(timeout=3)
        try:
            if self._h:
                self._ip.IcmpCloseHandle(self._h)
                self._h = None
        except Exception:
            pass

    def meta(self):
        return {"gw": self.gw, "inet": self.inet, "rows": list(self.rows)}


# ---- Conexión de la partida: con quién (o con qué servidor) se conecta el juego, y si los paquetes llegan parejos.
# Usa Packet Monitor (pktmon), que viene con Windows 10 2004 o más nuevo: solo mira los encabezados de los paquetes
# UDP (64 bytes), no el contenido. Corre SOLO mientras se mide; si el programa se cierra mal, se apaga al volver a abrirlo.
MN_MARKER = "captura_red.json"
MN_MIN_BUILD = 19041
MN_SKIP_PORTS = {53, 67, 68, 123, 137, 138, 443, 1900, 5353, 5355, 3702}
MN_SKIP_PROCS = {"svchost.exe", "system", "chrome.exe", "msedge.exe", "brave.exe", "firefox.exe", "opera.exe",
                 "discord.exe", "steamwebhelper.exe", "spotify.exe", "teams.exe", "ms-teams.exe", "zoom.exe",
                 "whatsapp.exe", "telegram.exe", "claude.exe", "lsass.exe", "nvcontainer.exe", "pythonw.exe",
                 "python.exe", "searchhost.exe", "onedrive.exe", "msmpeng.exe", "amdrsserv.exe"}
MN_GAP_MS = 250.0              # un hueco de 250 ms sin paquetes en medio de la partida se siente como un corte
MN_PAUSE_S = 5.0               # más de 5 s sin paquetes: pausa (menú, entre rounds), no se cuenta como corte
MN_GAP_JOIN_S = 2.0            # huecos a menos de 2 s entre sí se cuentan como un solo corte (más largo)
MN_SIDE_RATE = 20.0            # menos de 20 paquetes/s junto a otra conexión rápida: es una conexión aparte
MN_DUP_MS = 1.0                # pktmon anota el mismo paquete en varias capas de la placa de red (a ~0.1 ms): se
                               # cuenta una sola llegada; así el ritmo y la variación son los reales del juego
_RE_HMS = re.compile(r"(\d{1,2}):(\d{2}):(\d{2})\.(\d{1,9})")
_RE_OLD = re.compile(r"IP Dest ([0-9a-fA-F.:]+), IP Src ([0-9a-fA-F.:]+), Protocol UDP\s*, Port Dest (\d+), Port Src (\d+)")
_RE_TCPD = re.compile(r"(\d+\.\d+\.\d+\.\d+)\.(\d+) > (\d+\.\d+\.\d+\.\d+)\.(\d+): UDP")


def mn_parse_line(line, last_ts=None):
    """Una línea de pktmon → (hora o None, (ip_origen, puerto, ip_destino, puerto) o None). Lógica pura.
    Soporta los dos formatos que usó pktmon ('IP Dest..., IP Src...' y el estilo tcpdump 'a.b.c.d.p > ...: UDP')."""
    ts = None
    m_ = _RE_HMS.search(line)
    if m_:
        frac = float("0." + m_.group(4))
        ts = int(m_.group(1)) * 3600 + int(m_.group(2)) * 60 + int(m_.group(3)) + frac
    p_ = _RE_OLD.search(line)
    if p_:
        return ts, (p_.group(2), int(p_.group(4)), p_.group(1), int(p_.group(3)))
    p_ = _RE_TCPD.search(line)
    if p_:
        return ts, (p_.group(1), int(p_.group(2)), p_.group(3), int(p_.group(4)))
    return ts, None


def mn_is_public(ip):
    try:
        import ipaddress
        a = ipaddress.ip_address(ip)
        return not (a.is_private or a.is_loopback or a.is_multicast or a.is_link_local or a.is_reserved
                    or a.is_unspecified or ip.endswith(".255"))
    except Exception:
        return False


def mn_available():
    """(True, '') si se puede medir la conexión de la partida; si no (False, motivo en palabras)."""
    if not IS_WINDOWS:
        return False, "solo funciona en Windows"
    try:
        if sys.getwindowsversion().build < MN_MIN_BUILD:
            return False, "necesita Windows 10 versión 2004 o más nuevo"
    except Exception:
        return False, "no se pudo leer la versión de Windows"
    if not os.path.isfile(os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "PktMon.exe")):
        return False, "esta versión de Windows no trae Packet Monitor (pktmon)"
    if not is_admin():
        return False, "necesita abrir el programa como administrador"
    return True, ""


def _pktmon_dir():
    """pktmon deja un archivo PktMon.etl donde se lo ejecuta: se lo corre en la carpeta de temporales del programa
    (antes quedaba en la carpeta de instalación, de hasta 128 MB)."""
    return data_dir("temporales") if DATA_ROOT else None


def pktmon_etl_cleanup():
    """Borra los PktMon.etl que dejó la medición de red (el de temporales y uno viejo en la carpeta del programa)."""
    for d_ in (_pktmon_dir(), APP_DIR):
        if not d_:
            continue
        try:
            os.remove(os.path.join(d_, "PktMon.etl"))
        except OSError:
            pass


def _pktmon(*args, timeout=20):
    exe = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "PktMon.exe")
    r_ = subprocess.run([exe] + list(args), capture_output=True, timeout=timeout, creationflags=CREATE_NO_WINDOW,
                        cwd=_pktmon_dir())
    return r_.returncode, decode_console(r_.stdout + r_.stderr)


def mn_cleanup_leftover():
    """Si quedó una captura prendida (el programa se cerró mal), la apaga. Devuelve True si había algo."""
    if not DATA_ROOT:
        return False
    p = os.path.join(DATA_ROOT, MN_MARKER)
    if not os.path.isfile(p):
        return False
    try:
        with open(p, encoding="utf-8") as f:
            st = json.load(f)
    except Exception:
        st = {}
    try:
        _pktmon("stop")
        if st.get("own_filter"):
            _pktmon("filter", "remove")
    except Exception:
        log_event("WARN", "No se pudo apagar una captura de red anterior", sys.exc_info())
    try:
        os.remove(p)
    except OSError:
        pass
    return True


def udp_owners():
    """{puerto local UDP: pid} de todos los programas (GetExtendedUdpTable). Vacío fuera de Windows."""
    out = {}
    if not IS_WINDOWS:
        return out
    import ctypes
    ip = ctypes.windll.iphlpapi
    for fam in (2, 23):                     # IPv4, IPv6
        size = ctypes.c_ulong(0)
        ip.GetExtendedUdpTable(None, ctypes.byref(size), False, fam, 1, 0)     # UDP_TABLE_OWNER_PID
        if not size.value:
            continue
        buf = ctypes.create_string_buffer(size.value)
        if ip.GetExtendedUdpTable(buf, ctypes.byref(size), False, fam, 1, 0) != 0:
            continue
        n = struct.unpack_from("<I", buf.raw, 0)[0]
        rec = 12 if fam == 2 else 28        # MIB_UDPROW_OWNER_PID / MIB_UDP6ROW_OWNER_PID
        for i in range(n):
            o = 4 + i * rec
            if fam == 2:
                port_raw, pid = struct.unpack_from("<II", buf.raw, o + 4)
            else:
                port_raw, pid = struct.unpack_from("<II", buf.raw, o + 20)
            port = ((port_raw & 0xFF) << 8) | ((port_raw >> 8) & 0xFF)
            out[port] = pid
    return out


def parse_wlan(text):
    """De 'netsh wlan show interfaces' (en cualquier idioma de Windows): (banda en GHz o None, señal % o None).
    Si Windows no dice la banda (Windows 10), sale del canal: 1-14 es 2,4 GHz y el resto 5 GHz. Lógica pura."""
    band = chan = sig = None
    for ln in (text or "").splitlines():
        if ":" not in ln:
            continue
        k_, v_ = ln.split(":", 1)
        k_, v_ = k_.strip().lower(), v_.strip()
        if band is None and k_ in ("banda", "band"):
            m_ = re.match(r"(\d+(?:[.,]\d+)?)\s*GHz", v_, re.I)
            if m_:
                band = float(m_.group(1).replace(",", "."))
        elif chan is None and k_ in ("canal", "channel"):
            m_ = re.match(r"(\d+)", v_)
            if m_:
                chan = int(m_.group(1))
        elif sig is None and k_[:1] == "s" and k_.endswith("al") and re.match(r"^\d+\s*%$", v_):
            sig = int(re.match(r"\d+", v_).group(0))
    if band is None and chan:
        band = 2.4 if chan <= 14 else 5.0
    return band, sig


def net_link():
    """Por dónde sale a internet esta PC ahora: {"kind": "cable"/"wifi"/"movil"/"otro"/None, "band": GHz, "signal": %}.
    Pregunta a Windows qué adaptador usa para llegar a internet (sin mandar nada) y, si es Wi-Fi, la banda y la
    señal con netsh (una vez, con tiempo límite)."""
    out = {"kind": None, "band": None, "signal": None}
    if not IS_WINDOWS:
        return out
    try:
        import ctypes, socket
        iph = ctypes.WinDLL("iphlpapi")
        idx = ctypes.c_ulong(0)
        dest = struct.unpack("<I", socket.inet_aton(NET_INET))[0]
        if iph.GetBestInterface(ctypes.c_ulong(dest), ctypes.byref(idx)) != 0:
            return out
        luid = ctypes.c_uint64(0)
        if iph.ConvertInterfaceIndexToLuid(idx, ctypes.byref(luid)) != 0:
            return out
        out["kind"] = {6: "cable", 71: "wifi", 243: "movil", 244: "movil"}.get((luid.value >> 48) & 0xFFFF, "otro")
    except Exception:
        log_event("WARN", "No se pudo saber por dónde sale la red", sys.exc_info())
        return out
    if out["kind"] == "wifi":
        try:
            r_ = subprocess.run(["netsh", "wlan", "show", "interfaces"], capture_output=True, timeout=4,
                                creationflags=CREATE_NO_WINDOW)
            out["band"], out["signal"] = parse_wlan(decode_console(r_.stdout))
        except Exception:
            log_event("WARN", "No se pudo leer la banda del Wi-Fi", sys.exc_info())
    return out


def running_names():
    """Nombres (nombre.exe en minúsculas) de los programas abiertos ahora. Conjunto vacío fuera de Windows."""
    if not IS_WINDOWS:
        return set()
    import ctypes
    from ctypes import wintypes
    arr = (wintypes.DWORD * 4096)()
    got = wintypes.DWORD(0)
    if not ctypes.WinDLL("kernel32").K32EnumProcesses(arr, ctypes.sizeof(arr), ctypes.byref(got)):
        return set()
    return set(pid_names(list(arr)[:got.value // 4]).values())


def process_running(names):
    """True si alguno de esos programas (nombre.exe) está abierto."""
    want = {n.lower() for n in names}
    return bool(want & running_names())


def prefetch_last_runs(exes, folder=None):
    """{nombre.exe: hora unix de la última vez que se abrió}, de la carpeta Prefetch de Windows (anota cada .exe que
    se abre, sea de Steam, Epic, EA o lo que sea). Solo busca los .exe pedidos; mira nombres y fechas, no lee los
    archivos. Necesita administrador: sin permiso devuelve {}. Los nombres de Prefetch cortan el .exe en 29 letras."""
    if folder is None:
        if not IS_WINDOWS:
            return {}
        folder = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "Prefetch")
    want = {}
    for e_ in exes:
        if e_:
            want.setdefault(e_.upper()[:29], e_.lower())
    out = {}
    if not want:
        return out
    try:
        it = os.scandir(folder)
    except OSError:
        return out
    with it:
        for en in it:
            n_ = en.name
            if len(n_) < 14 or n_[-12] != "-" or not n_.upper().endswith(".PF"):
                continue
            k_ = want.get(n_[:-12].upper())
            if not k_:
                continue
            try:
                mt = en.stat().st_mtime
            except OSError:
                continue
            if mt > out.get(k_, 0):
                out[k_] = mt
    return out


def session_end_ts(sdir, sm):
    """Hora unix en que terminó una medición (inicio por el nombre de la carpeta + duración). 0 si no se sabe."""
    try:
        t_ = datetime.datetime.strptime(os.path.basename(sdir or "")[:15], "%Y%m%d_%H%M%S").timestamp()
    except Exception:
        return 0
    return t_ + float((sm or {}).get("duration") or 0)


def pid_names(pids):
    """{pid: nombre.exe en minúsculas}."""
    out = {}
    if not IS_WINDOWS:
        return out
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.OpenProcess.restype = wintypes.HANDLE
    k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    k32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                               ctypes.POINTER(ctypes.c_ulong)]
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    for pid in set(pids):
        h = k32.OpenProcess(0x1000, False, pid)            # PROCESS_QUERY_LIMITED_INFORMATION
        if h:
            try:
                out[pid] = _proc_name(k32, h)
            finally:
                k32.CloseHandle(h)
    return out


class MatchNet:
    """Mide la conexión de la partida mientras corre. Hilos: uno lee pktmon, otro anota qué programa usa cada puerto
    (cada 3 s) y hace ping al rival (1 por segundo) cuando ya sabe quién es. Todo se detiene en stop()."""

    def __init__(self, local_ips=None):
        self.flows = {}               # (puerto local, ip remota, puerto remoto) -> {"in": [horas], "out": n}
        self.owners = {}              # puerto local -> nombre del programa
        self.peer_pings = {}          # ip -> [[hora, ms o -1]]
        self.sample = []              # primeras líneas de pktmon (para revisar el formato si algo no se reconoce)
        self.local = set(local_ips or [])
        self.error = ""
        self.lines = 0
        self.parsed = 0
        self._proc = None
        self._own_filter = False
        self._stop = threading.Event()
        self._ths = []
        self._day0 = None
        self._lock = threading.Lock()
        self._sampler = None
        self.t0 = self.t1 = None

    def _local_ips(self):
        import socket
        ips = set()
        try:
            for fam in (socket.AF_INET, socket.AF_INET6):
                for r_ in socket.getaddrinfo(socket.gethostname(), None, fam):
                    ips.add(r_[4][0].split("%")[0])
        except Exception:
            pass
        try:
            s_ = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s_.connect((NET_INET, 53))
            ips.add(s_.getsockname()[0])
            s_.close()
        except Exception:
            pass
        return ips

    def start(self):
        ok, why = mn_available()
        if not ok:
            self.error = why
            return False
        self.local |= self._local_ips()
        try:
            rc, out = _pktmon("filter", "list")
            # si ya había filtros (de otra persona o programa) no se tocan: se mide sin filtro y no se borra nada
            self._own_filter = rc == 0 and not any(re.match(r"\s*\d+\s", ln_) for ln_ in out.splitlines())
            if self._own_filter:
                _pktmon("filter", "add", "DiagnosticoPC", "-t", "UDP")
            if DATA_ROOT:
                atomic_write_text(os.path.join(DATA_ROOT, MN_MARKER),
                                  json.dumps({"own_filter": self._own_filter, "when": time.time()}))
            exe = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "PktMon.exe")
            self._proc = subprocess.Popen([exe, "start", "--capture", "--comp", "nics", "--pkt-size", "64",
                                           "-m", "real-time"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                          stdin=subprocess.DEVNULL, creationflags=CREATE_NO_WINDOW, cwd=_pktmon_dir())
        except Exception as e:
            self.error = "no se pudo iniciar Packet Monitor (%s)" % e
            log_event("ERROR", "No se pudo iniciar pktmon", sys.exc_info())
            self._cleanup()
            return False
        self.t0 = time.time()
        d_ = datetime.datetime.now()
        self._day0 = datetime.datetime(d_.year, d_.month, d_.day).timestamp()
        for fn, nm in ((self._read, "red_partida"), (self._owners_loop, "red_puertos"), (self._ping_loop, "red_ping")):
            t_ = threading.Thread(target=fn, name=nm, daemon=True)
            t_.start()
            self._ths.append(t_)
        return True

    def _read(self):
        last = None
        try:
            for raw in iter(self._proc.stdout.readline, b""):
                if self._stop.is_set():
                    break
                line = decode_console(raw).strip()
                if not line:
                    continue
                self.lines += 1
                if len(self.sample) < 120:
                    self.sample.append(line[:300])
                ts, pkt = mn_parse_line(line)
                if ts is not None:
                    t_abs = self._day0 + ts
                    if t_abs < time.time() - 43200:            # pasó la medianoche
                        t_abs += 86400
                    last = t_abs
                if pkt is None:
                    continue
                self.parsed += 1
                src, sp, dst, dp = pkt
                when = last if last is not None else time.time()
                if src in self.local and dst not in self.local:
                    key, inbound = (sp, dst, dp), False
                elif dst in self.local and src not in self.local:
                    key, inbound = (dp, src, sp), True
                else:
                    continue
                if key[2] in MN_SKIP_PORTS or key[0] in MN_SKIP_PORTS or not mn_is_public(key[1]):
                    continue
                with self._lock:
                    f_ = self.flows.get(key)
                    if f_ is None:
                        if len(self.flows) > 3000:
                            continue
                        f_ = self.flows[key] = {"in": [], "out": 0}
                    if inbound:
                        if len(f_["in"]) < 2000000:
                            f_["in"].append(round(when, 4))
                    else:
                        f_["out"] += 1
        except Exception:
            log_event("WARN", "Se cortó la lectura de pktmon", sys.exc_info())

    def _owners_loop(self):
        while not self._stop.wait(3.0):
            try:
                own = udp_owners()
                need = {p: pid for p, pid in own.items() if p not in self.owners}
                if need:
                    names = pid_names(need.values())
                    for p, pid in need.items():
                        if names.get(pid):
                            self.owners[p] = names[pid]
            except Exception:
                log_event("WARN", "No se pudo leer qué programa usa cada puerto", sys.exc_info())
                self._stop.wait(20)

    def current_peer(self, window_s=10.0):
        """(ip, puerto, programa, paquetes/s) del rival o servidor de ahora: el que más paquetes mandó en los últimos
        segundos, de un programa que no sea navegador, Discord ni Windows. None si todavía no hay."""
        now = time.time()
        best = None
        with self._lock:
            items = list(self.flows.items())
        for (lp, ip, rp), f_ in items:
            proc = self.owners.get(lp, "")
            if proc in MN_SKIP_PROCS:
                continue
            n_ = 0
            for t_ in reversed(f_["in"]):
                if t_ < now - window_s:
                    break
                n_ += 1
            if n_ >= 3 * window_s and (best is None or n_ > best[3]):
                best = (ip, rp, proc, n_ / window_s)
        return best

    def _ping_loop(self):
        try:
            ns = NetSampler()
        except Exception:
            log_event("WARN", "No se pudo preparar el ping al rival", sys.exc_info())
            return
        self._sampler = ns
        try:
            fails = {}
            while not self._stop.wait(1.0):
                p_ = self.current_peer()
                if not p_:
                    continue
                ip = p_[0]
                if fails.get(ip, 0) >= 15 and not any(v >= 0 for _t, v in self.peer_pings.get(ip, [])):
                    continue                                    # su router no contesta pings: no insistir
                v = ns.ping(ip, 800)
                self.peer_pings.setdefault(ip, []).append([round(time.time(), 2), v])
                if v < 0:
                    fails[ip] = fails.get(ip, 0) + 1
        finally:
            ns.stop()

    def stop(self):
        if self._stop.is_set():
            return
        self._stop.set()
        self.t1 = time.time()
        try:
            _pktmon("stop", timeout=15)
        except Exception:
            log_event("WARN", "pktmon stop falló", sys.exc_info())
        if self._proc is not None:
            try:
                self._proc.wait(timeout=5)
            except Exception:
                try:
                    self._proc.kill()
                except Exception:
                    pass
        for t_ in self._ths:
            t_.join(timeout=4)
        self._cleanup()
        pktmon_etl_cleanup()

    def _cleanup(self):
        try:
            if self._own_filter:
                _pktmon("filter", "remove")
        except Exception:
            log_event("WARN", "No se pudo quitar el filtro de pktmon", sys.exc_info())
        if DATA_ROOT:
            try:
                os.remove(os.path.join(DATA_ROOT, MN_MARKER))
            except OSError:
                pass

    def result(self, game=None, geo=True):
        with self._lock:
            flows = {k: {"in": list(v["in"]), "out": v["out"]} for k, v in self.flows.items()}
        res = match_net_analyze(flows, dict(self.owners), game, self.peer_pings, self.t0, self.t1)
        res["lines"], res["parsed"] = self.lines, self.parsed
        if not self.parsed and self.lines:
            res["format_problem"] = True
        if geo:
            for p_ in res.get("peers", [])[:4]:
                p_["geo"] = ip_geo(p_["ip"])
        return res


def _gaps_stats(ts):
    """Huecos y variación de llegada de los paquetes de una conexión (horas ordenadas). Lógica pura."""
    if len(ts) < 20:
        return None
    arr = [ts[0]]
    for t_ in ts[1:]:
        if (t_ - arr[-1]) * 1000.0 >= MN_DUP_MS:
            arr.append(t_)
    ts = arr
    if len(ts) < 20:
        return None
    iv = [(b - a) * 1000.0 for a, b in zip(ts, ts[1:])]
    active = [x for x in iv if x < MN_PAUSE_S * 1000.0]
    if not active:
        return None
    s_ = sorted(active)
    med = s_[len(s_) // 2]
    lim = max(MN_GAP_MS, 6 * med)
    gaps = [x for x in active if x >= lim]
    gap_at = [[round(a, 2), round(x, 1)] for a, x in zip(ts, iv) if lim <= x < MN_PAUSE_S * 1000.0][:40]
    dev = sorted(abs(x - med) for x in active)
    play_s = sum(active) / 1000.0
    return {"med_ms": med, "rate": 1000.0 / med if med > 0 else None, "gaps": len(gaps),
            "gap_max": max(gaps) if gaps else 0.0, "jit_p95": dev[int(0.95 * (len(dev) - 1))],
            "play_s": play_s, "gaps_min": len(gaps) / max(play_s / 60.0, 0.5),
            "pauses": sum(1 for x in iv if x >= MN_PAUSE_S * 1000.0), "gap_at": gap_at}


def match_net_analyze(flows, owners, game=None, pings=None, t0=None, t1=None):
    """Elige las conexiones de la partida (las del juego, o las de mucho tráfico de un programa que no sea navegador,
    Discord ni Windows) y saca sus números. Lógica pura: se prueba sin Windows."""
    g_ = (game or "").lower()
    cands, top = [], []
    for (lp, ip, rp), f_ in sorted(flows.items(), key=lambda kv: -len(kv[1]["in"])):
        proc = owners.get(lp, "")
        ins = sorted(f_["in"])
        dur = (ins[-1] - ins[0]) if ins else 0
        why = ""
        if proc in MN_SKIP_PROCS:
            why = "programa que no es el juego"
        elif g_ and proc and proc != g_:
            why = "otro programa"
        elif len(ins) < 100:
            why = "pocos paquetes"
        elif dur < 20:
            why = "duró menos de 20 s"
        if len(top) < 8:                         # para revisar por qué no se encontró la partida
            top.append({"ip": ip, "port": rp, "local_port": lp, "proc": proc, "n_in": len(ins), "n_out": f_["out"],
                        "dur_s": round(dur, 1), "why": why})
        if not why:
            cands.append((len(ins), lp, ip, rp, proc, ins, f_["out"]))
    cands.sort(reverse=True)
    peers = []
    for n_, lp, ip, rp, proc, ins, out in cands[:6]:
        st = _gaps_stats(ins)
        if not st or (st["rate"] or 0) < 5:
            for t_ in top:
                if (t_["local_port"], t_["ip"], t_["port"]) == (lp, ip, rp):
                    t_["why"] = "tráfico salteado (%s paquetes/s)" % (round(st["rate"], 1) if st and st["rate"]
                                                                       else "menos de 5")
            continue
        pv = [v for _t, v in (pings or {}).get(ip, [])]
        ok = sorted(v for v in pv if v >= 0)
        peers.append(dict(st, ip=ip, port=rp, local_port=lp, proc=proc, n_in=n_, n_out=out,
                          start=ins[0], end=ins[-1],
                          ping_n=len(pv), ping_ok=len(ok),
                          ping_med=ok[len(ok) // 2] if ok else None,
                          ping_p95=ok[int(0.95 * (len(ok) - 1))] if ok else None,
                          ping_loss=(100.0 * (len(pv) - len(ok)) / len(pv)) if pv and ok else None))
    return {"peers": peers, "t0": t0, "t1": t1, "game": game, "n_flows": len(flows), "top": top}


def ip_geo(ip):
    """País, ciudad y proveedor aproximados de una IP pública (ipwho.is, 4 s como mucho). None si no se pudo."""
    if not mn_is_public(ip):
        return None
    try:
        import urllib.request
        req = urllib.request.Request("https://ipwho.is/%s?fields=success,country,city,connection" % ip,
                                     headers={"User-Agent": "DiagnosticoPC/%s" % VERSION})
        with urllib.request.urlopen(req, timeout=4) as r_:
            d_ = json.loads(r_.read(20000).decode("utf-8", "replace"))
        if not d_.get("success"):
            return None
        c_ = d_.get("connection") or {}
        org = " ".join(str(c_.get(k) or "") for k in ("org", "isp")).strip()
        hosting = bool(re.search(r"amazon|aws|google|microsoft|azure|akamai|cloudflare|ovh|valve|hetzner|"
                                 r"digitalocean|linode|vultr|oracle|tencent|alibaba|i3d|gcore|leaseweb|psychz|"
                                 r"multiplay|unity|playfab|bandai|konami|epic", org, re.I))
        return {"country": d_.get("country") or "", "city": d_.get("city") or "",
                "isp": c_.get("isp") or c_.get("org") or "", "server": hosting}
    except Exception:
        return None


def match_net_grade(p_):
    """(nivel 'ok'/'warn'/'bad', palabra, por qué) de una conexión de partida. Lógica pura."""
    why, lvl = [], 0
    if p_.get("ping_med") is not None:
        if p_["ping_med"] >= 150:
            lvl = max(lvl, 2)
            why.append("ping alto (%.0f ms)" % p_["ping_med"])
        elif p_["ping_med"] >= 80:
            lvl = max(lvl, 1)
            why.append("ping medio (%.0f ms)" % p_["ping_med"])
    if p_["gaps_min"] >= 2:
        lvl = max(lvl, 2)
        why.append("cortes seguidos (%.1f por minuto)" % p_["gaps_min"])
    elif p_["gaps_min"] >= 0.5:
        lvl = max(lvl, 1)
        why.append("algunos cortes (%.1f por minuto)" % p_["gaps_min"])
    elif max(p_.get("gap_max", 0), p_.get("gap_long", 0)) >= 1000:
        lvl = max(lvl, 1)
        why.append("un corte largo (%.1f s)" % (max(p_.get("gap_max", 0), p_.get("gap_long", 0)) / 1000.0))
    if p_["jit_p95"] >= 40:
        lvl = max(lvl, 1)
        why.append("paquetes que llegan desparejos (±%.0f ms)" % p_["jit_p95"])
    if (p_.get("ping_loss") or 0) >= 3:
        lvl = max(lvl, 1)
        why.append("se perdió el %.0f %% de los pings" % p_["ping_loss"])
    return ("ok", "warn", "bad")[lvl], ("Buena", "Regular", "Mala")[lvl], ", ".join(why) or "estable"


def match_net_in_play(p_, out_ranges=None):
    """Copia de la conexión sin los cortes que cayeron en pantallas de carga, menús o con el juego minimizado (ahí el
    servidor manda menos a propósito: no es lag). Agrega "gaps_out" y "gap_times" (horas de los cortes en juego)."""
    p_ = dict(p_)
    at = p_.get("gap_at")
    if at is None:                                  # sesiones viejas: sin horas, queda como estaba
        return p_
    out = set()
    for a, b, _r in out_ranges or []:
        out.update(range(int(a) - 1, int(b) + 2))
    inp = [g for g in at if int(g[0]) not in out]
    p_["gaps_out"] = len(at) - len(inp)
    # huecos seguidos (a menos de 2 s uno de otro) son UN corte que duró más, no varios cortes
    eps = []
    for t_, ms in inp:
        if eps and t_ - eps[-1]["last"] < MN_GAP_JOIN_S:
            e_ = eps[-1]
            e_["last"] = t_
            e_["dur"] = (t_ - e_["t"]) * 1000.0 + ms
            e_["worst"] = max(e_["worst"], ms)
            e_["n"] += 1
        else:
            eps.append({"t": t_, "last": t_, "dur": ms, "worst": ms, "n": 1})
    p_["gaps"] = len(eps)
    p_["gap_max"] = max((e_["worst"] for e_ in eps), default=0.0)
    p_["gap_long"] = max((e_["dur"] for e_ in eps if e_["n"] > 1), default=0.0)
    p_["gaps_min"] = len(eps) / max((p_.get("play_s") or 0) / 60.0, 0.5)
    p_["gap_times"] = [e_["t"] for e_ in eps]
    p_["gap_eps"] = eps
    return p_


def match_net_lines(mn, inet=None, out_ranges=None):
    """Hallazgos [(gravedad, título, detalle, qué hacer)] de la conexión de la partida. inet: stats del ping a
    1.1.1.1 en el mismo rato (para separar tu línea de la del rival). out_ranges: lo que no fue partida (carga,
    menú, segundo plano), para no contar como corte lo que pasa ahí. Lógica pura."""
    F = []
    if not mn:
        return F
    if mn.get("error"):
        F.append((INFO, "Conexión de la partida", "No se midió: %s." % mn["error"], ""))
        return F
    peers = mn.get("peers") or []
    if not peers:
        msg = ("no se encontró ninguna conexión de juego con tráfico parejo (¿la partida era sin internet, o el juego "
               "usa TCP?)")
        if mn.get("format_problem"):
            msg = "Packet Monitor respondió en un formato que el programa todavía no reconoce (se guardó una muestra)"
        t0_ = (mn.get("top") or [None])[0]
        if t0_ and t0_.get("n_in"):
            msg += ". La conexión con más tráfico fue %s:%s (%s, %d paquetes en %.0f s%s)" % (
                t0_["ip"], t0_["port"], t0_.get("proc") or "programa desconocido", t0_["n_in"], t0_.get("dur_s") or 0,
                (", descartada: " + t0_["why"]) if t0_.get("why") else "")
        F.append((INFO, "Conexión de la partida", msg + ".", ""))
        return F
    main_rate = max((x.get("rate") or 0) for x in peers)
    main_n = sum(1 for x in peers[:3] if not ((x.get("rate") or 0) < MN_SIDE_RATE and main_rate >= 2 * MN_SIDE_RATE))
    k_ = 0
    for p_ in peers[:3]:
        g = p_.get("geo") or {}
        if (p_.get("rate") or 0) < MN_SIDE_RATE and main_rate >= 2 * MN_SIDE_RATE:
            # chat de voz, estadísticas, etc.: manda poco y a los saltos a propósito; calificarlo confunde
            where = ", ".join(x for x in (g.get("city"), g.get("country")) if x)
            F.append((INFO, "Otra conexión del juego",
                      "%s:%d%s — unos %.0f paquetes por segundo, aparte de la partida (suele ser el chat de voz o datos "
                      "del juego). No se califica: esas conexiones mandan poco y a los saltos a propósito." % (
                          p_["ip"], p_["port"], (" en " + where) if where else "", p_.get("rate") or 0), ""))
            continue
        k_ += 1
        i = k_ - 1
        p_ = match_net_in_play(p_, out_ranges)
        lvl, word, why = match_net_grade(p_)
        who = "servidor o relay" if g.get("server") else ("rival (conexión directa)" if g else "rival o servidor")
        where = ", ".join(x for x in (g.get("city"), g.get("country")) if x)
        isp = g.get("isp") or ""
        ping_txt = ("ping %.0f ms (95 %% de las veces menos de %.0f)" % (p_["ping_med"], p_["ping_p95"])
                    if p_.get("ping_med") is not None else
                    ("no responde pings (muchos servidores de juegos los bloquean)" if g.get("server")
                     else "su router no responde pings (normal en muchas casas)"))
        if p_["gaps"]:
            cut_txt = "%d corte(s) de más de %.0f ms %s (el peor %s), %.1f por minuto" % (
                p_["gaps"], MN_GAP_MS, "en plena partida" if "gap_at" in p_ else "(pueden incluir cargas o menús)",
                ("%.1f s" % (p_["gap_max"] / 1000.0)) if p_["gap_max"] >= 1000 else "%.0f ms" % p_["gap_max"],
                p_["gaps_min"])
            if p_.get("gap_eps"):
                cut_txt += " (%s%s)" % (", ".join(
                    _hms(e_["t"]) + ((": %.1f s con paquetes muy espaciados, cada ~%.1f s" % (
                        e_["dur"] / 1000.0, e_["dur"] / 1000.0 / e_["n"])) if e_["n"] > 1 else "")
                    for e_ in p_["gap_eps"][:8]), " y más" if len(p_["gap_eps"]) > 8 else "")
        else:
            cut_txt = "sin cortes de más de %.0f ms en plena partida" % MN_GAP_MS
        if p_.get("gaps_out"):
            cut_txt += "; %d pausa(s) más en cargas o menús, que no cuentan (ahí el servidor manda menos)" % p_["gaps_out"]
        det = "%s %s:%d%s%s — %s; %s; llega un paquete cada %.0f ms (unos %.0f por segundo, ±%.0f ms) durante %s%s." % (
                  who.capitalize(), p_["ip"], p_["port"], (" en " + where) if where else "", (" (%s)" % isp) if isp else "",
                  ping_txt, cut_txt, p_["med_ms"], p_.get("rate") or 0, p_["jit_p95"],
                  fmt_dur(p_["play_s"]), (" · juego: %s" % p_["proc"]) if p_.get("proc") else "")
        act = ""
        if lvl != "ok":
            mine = inet and ((inet.get("loss_pct") or 0) >= 1 or (inet.get("p95") or 0) >= 80)
            if mine:
                act = "Tu internet también tuvo picos en ese rato (ver 'Internet durante el juego'): el problema está de tu lado."
            elif p_.get("ping_med") is not None and p_["ping_med"] >= 80:
                act = "Tu línea anduvo bien: la demora es la distancia o la ruta hasta ese rival/servidor."
            else:
                act = "Tu línea anduvo bien: los cortes vienen de la conexión del otro lado o de la ruta."
                if p_["gaps"] == 1 and p_.get("gap_eps"):
                    act = ("Fue un solo corte, a las %s: si a esa hora moriste, reapareciste o cambió la escena, es "
                           "normal (el servidor manda menos datos ahí). Si se repite en plena acción, viene del otro "
                           "lado o de la ruta; tu línea anduvo bien." % _hms(p_["gap_eps"][0]["t"]))
        F.append(({"ok": OK, "warn": WARN, "bad": WARN}[lvl],
                  "Conexión de la partida%s: %s" % ((" %d" % (i + 1)) if main_n > 1 else "", word), det, act))
    return F


def match_net_summary(mn):
    """Versión chica para resumen.json (sin las listas de horas)."""
    if not mn:
        return None
    keep = ("ip", "port", "proc", "rate", "med_ms", "gaps", "gap_max", "gaps_min", "jit_p95", "play_s", "ping_med",
            "ping_p95", "ping_loss", "geo", "gap_at")
    return {"peers": [{k: p_.get(k) for k in keep} for p_ in (mn.get("peers") or [])[:4]], "error": mn.get("error"),
            "n_flows": mn.get("n_flows"), "lines": mn.get("lines"), "parsed": mn.get("parsed"),
            "top": (mn.get("top") or [])[:8]}


# ---- Test de red rápido (desde el panel): 10 s quieto + 10 s descargando + 10 s subiendo, con ping a internet.
# Muestra si el ping sube cuando la conexión está cargada ("bufferbloat"): lo que arruina las partidas online.
NETTEST_PHASE_S = 10
NETTEST_DOWN_URL = "https://speed.cloudflare.com/__down?bytes=%d"
NETTEST_UP_URL = "https://speed.cloudflare.com/__up"
NETTEST_MAX_DOWN = 300 * 2 ** 20           # tope de datos por fase (para no gastar de más en conexiones muy rápidas)
NETTEST_MAX_UP = 100 * 2 ** 20


def net_stats(vals):
    """Mediana, variación (promedio de diferencias entre pings seguidos) y % perdido. -1 = perdido. Lógica pura."""
    ok = [v for v in vals if v is not None and v >= 0]
    n = len([v for v in vals if v is not None])
    if not ok:
        return {"med": None, "jit": None, "loss": 100.0 if n else None, "n": n}
    s_ = sorted(ok)
    jit = (sum(abs(a - b) for a, b in zip(ok, ok[1:])) / (len(ok) - 1)) if len(ok) > 1 else 0.0
    return {"med": s_[len(s_) // 2], "jit": jit, "loss": 100.0 * (n - len(ok)) / n if n else 0.0, "n": n}


def net_lost(x):
    """Cuántos pings se perdieron en una fase."""
    return int(round((x.get("loss") or 0) * (x.get("n") or 0) / 100.0))


def net_loss_real(x):
    """% perdido que cuenta para la nota: un solo ping perdido en 10 s es un paquete suelto (le pasa a cualquier
    conexión) y no alcanza para decir que la línea pierde; desde 2 sí. Lógica pura."""
    return (x.get("loss") or 0) if net_lost(x) >= 2 or not x.get("n") else 0.0


def net_reason(idle, down, up):
    """Por qué salió esa calificación, en palabras (para el panel). Lógica pura."""
    if idle["med"] is None:
        return "internet no respondió"
    R = []
    names = (("sin carga", idle), ("descargando", down), ("subiendo", up))
    worst = max(names[1:], key=lambda x: (x[1]["med"] - idle["med"]) if x[1]["med"] is not None else -1e9)
    if worst[1]["med"] is not None and worst[1]["med"] - idle["med"] > 5:
        R.append("%s el ping sube +%.0f ms" % (worst[0], worst[1]["med"] - idle["med"]))
    lw = max(names, key=lambda x: net_loss_real(x[1]))
    if net_loss_real(lw[1]) >= 1:
        R.append("se perdió el %.0f %% de los pings %s" % (lw[1]["loss"], lw[0]))
    elif sum(net_lost(x) for _n, x in names) == 1:
        R.append("1 ping suelto perdido (pasa en cualquier conexión, no cuenta)")
    if (idle["jit"] or 0) > 10:
        R.append("el ping varía %.0f ms" % idle["jit"])
    return "; ".join(R) if R else "ping estable y sin pérdidas, aun con la conexión cargada"


def net_grade(idle, down, up):
    """Calificación para jugar online: cuánto sube el ping con la conexión cargada y cuántos pings se pierden.
    Lógica pura. Devuelve (palabra, nivel 'ok'/'warn'/'bad', consejo o '')."""
    if idle["med"] is None:
        return "Sin internet", "bad", "No respondió 1.1.1.1: revisá el cable o el Wi-Fi y el router."
    bloat = max((x["med"] - idle["med"]) for x in (down, up) if x["med"] is not None) if any(
        x["med"] is not None for x in (down, up)) else 0.0
    loss = max(net_loss_real(x) for x in (idle, down, up))
    tips = []
    if bloat > 30:
        side = "bajada" if (down["med"] or 0) - idle["med"] >= (up["med"] or 0) - idle["med"] else "subida"
        tips.append("El ping sube mucho cuando la conexión está cargada (%s): si alguien descarga o sube algo mientras "
                    "jugás, vas a notar lag. Si tu router tiene control de tráfico (SQM o CAKE, como un MikroTik), bajá el límite "
                    "de %s a alrededor del 90 %% de lo que mide este test." % (side, side))
    if loss >= 2:
        if net_loss_real(idle) >= 2:
            tips.append("Se pierden pings aun sin carga (%.0f %%): si es por Wi-Fi, probá con cable; si no, puede ser "
                        "la línea del proveedor." % idle["loss"])
        else:
            tips.append("Se perdieron pings solo con la conexión cargada (%.0f %%): el router descarta paquetes cuando se "
                        "llena. Si pasa seguido y tu router tiene control de tráfico (SQM o CAKE), bajá un poco el "
                        "límite." % loss)
    if (idle["jit"] or 0) > 10:
        tips.append("El ping varía bastante aun sin carga (%.0f ms)." % idle["jit"])
    if bloat <= 5 and loss < 1:
        return "Excelente para jugar", "ok", " ".join(tips)
    if bloat <= 30 and loss < 2:
        return "Bien para jugar", "ok", " ".join(tips)
    if bloat <= 60 and loss < 8:                  # 40 pings por fase: 2-3 perdidos es regular, 4 o más es malo
        return "Regular", "warn", " ".join(tips)
    return "Mal para jugar online", "bad", " ".join(tips)

def _net_load(kind, stop, box, cap):
    """Un 'chorro' de descarga o subida contra el servidor de prueba de Cloudflare, hasta que stop se active."""
    chunk = os.urandom(1024 * 1024) if kind == "up" else None
    while not stop.is_set():
        try:
            if kind == "down":
                req = urllib.request.Request(NETTEST_DOWN_URL % (25 * 2 ** 20),
                                             headers={"User-Agent": "DiagnosticoPC/" + VERSION})
                with urllib.request.urlopen(req, timeout=8) as r:
                    while not stop.is_set():
                        b = r.read(65536)
                        if not b:
                            break
                        box["bytes"] += len(b)
                        if box["bytes"] >= cap:
                            stop.set()
            else:
                req = urllib.request.Request(NETTEST_UP_URL, data=chunk, method="POST",
                                             headers={"User-Agent": "DiagnosticoPC/" + VERSION,
                                                      "Content-Type": "application/octet-stream"})
                with urllib.request.urlopen(req, timeout=8) as r:
                    r.read()
                box["bytes"] += len(chunk)
                if box["bytes"] >= cap:
                    stop.set()
        except Exception as e:
            box["err"] = str(e)[:150]
            stop.wait(0.5)


def net_quick_test(cancel=None, on_progress=None, phase_s=NETTEST_PHASE_S):
    """Hace el test completo (~30 s). on_progress(segundos hechos, total, texto). Devuelve el resultado."""
    ns = NetSampler()
    res = {"gw": ns.gw, "phases": {}, "mbps": {}, "err": None}
    total = 3 * phase_s
    t_all = time.time()
    try:
        for i, (ph, label) in enumerate((("idle", "ping sin carga"), ("down", "ping descargando"),
                                         ("up", "ping subiendo"))):
            stop = threading.Event()
            box = {"bytes": 0, "err": None}
            ths = []
            if ph != "idle":
                cap = NETTEST_MAX_DOWN if ph == "down" else NETTEST_MAX_UP
                ths = [threading.Thread(target=_net_load, args=(ph, stop, box, cap), daemon=True,
                                        name="test_red") for _ in range(4 if ph == "down" else 3)]
                for t_ in ths:
                    t_.start()
            pings, gw_p = [], []
            t0 = time.time()
            k = 0
            while time.time() - t0 < phase_s and not (cancel is not None and cancel.is_set()) and \
                    not (ph != "idle" and stop.is_set() and pings):       # llegó al tope de datos: fase terminada
                ts = time.time()
                pings.append(ns.ping(NET_INET, 1000))
                if ph == "idle" and ns.gw and k % 2 == 0:
                    gw_p.append(ns.ping(ns.gw, 1000))
                k += 1
                if on_progress:
                    el = time.time() - t_all
                    on_progress(min(el, total), total, label)
                time.sleep(max(0.0, 0.25 - (time.time() - ts)))
            dur = max(0.1, time.time() - t0)
            stop.set()
            for t_ in ths:
                t_.join(timeout=10)
            res["phases"][ph] = net_stats(pings)
            if ph == "idle":
                res["gw_stats"] = net_stats(gw_p) if gw_p else None
            else:
                res["mbps"][ph] = box["bytes"] * 8 / dur / 1e6
                if box["bytes"] < 1024 * 1024 and not (cancel is not None and cancel.is_set()):
                    # no se pudo cargar la conexión: ese ping no es "con carga" y no puede contar para la nota
                    res.setdefault("noload", {})[ph] = box["err"] or "el servidor de prueba no respondió"
                    res["phases"][ph] = dict(res["phases"][ph], med=None)
                    res["mbps"].pop(ph, None)
                    log_event("WARN", "Test de red: no se pudo %s datos de prueba" % (
                        "descargar" if ph == "down" else "subir"), context=str(box["err"])[:200])
                    if box["err"]:
                        res["err"] = box["err"]
            if cancel is not None and cancel.is_set():
                raise Cancelled()
    finally:
        ns.stop()
    P_ = res["phases"]
    res["grade"] = net_grade(P_["idle"], P_["down"], P_["up"])
    if res.get("noload") and P_["idle"]["med"] is not None:
        w_, l_, t_ = res["grade"]
        res["grade"] = (w_, l_, ((t_ + " ") if t_ else "") + "Ojo: la parte con la conexión cargada no se pudo hacer "
                        "completa, así que la nota no mide el lag con descargas. Repetí la prueba en unos minutos.")
    return res


def _short_err(e):
    """Error de red en pocas palabras."""
    e_ = str(e or "")
    m_ = re.search(r"HTTP Error (\d+)", e_)
    if m_:
        return {"429": "demasiadas pruebas seguidas, probá en unos minutos", "403": "acceso rechazado"}.get(
            m_.group(1), "error %s" % m_.group(1))
    if "timed out" in e_ or "timeout" in e_.lower():
        return "no respondió a tiempo"
    return e_[:60] or "sin respuesta"


def net_summary(res):
    """Texto corto para el panel y el aviso. Lógica pura."""
    P_ = res["phases"]
    i, d, u = P_["idle"], P_["down"], P_["up"]
    word, _lvl, tip = res["grade"]
    if i["med"] is None:
        return word, tip

    def plus(x):
        return ("+%.0f ms" % max(0.0, x["med"] - i["med"])) if x["med"] is not None else "sin respuesta"
    parts = ["Ping %.0f ms (variación %.0f ms, %.0f %% perdido)" % (i["med"], i["jit"] or 0, i["loss"] or 0)]
    md, mu = res["mbps"].get("down"), res["mbps"].get("up")
    nl = res.get("noload") or {}
    lost = lambda x: (", %.0f %% perdido" % x["loss"]) if (x["loss"] or 0) >= 1 else ""
    for ph_, x_, mb_, verb in (("down", d, md, "descargando"), ("up", u, mu, "subiendo")):
        if ph_ in nl:
            parts.append("%s: no se pudo medir (el servidor de prueba no dejó %s: %s)" % (
                verb, "descargar" if ph_ == "down" else "subir", _short_err(nl[ph_])))
        else:
            parts.append("%s%s: %s%s" % (verb, (" a %.0f Mbps" % mb_) if mb_ else "", plus(x_), lost(x_)))
    return "%s. %s." % (word, "; ".join(parts)), tip


# ---------------------------------------------------------------------------------------------------------------
# RED: ping a San Pablo, test de DNS y prueba larga de estabilidad (todo a pedido; nada queda corriendo)
# ---------------------------------------------------------------------------------------------------------------
# Los servidores de juego no responden ping. El tiempo de abrir una conexión TCP (ida y vuelta del saludo) con un
# punto de Amazon en San Pablo mide lo mismo que un ping hasta ese centro de datos (es lo que usa cloudping.info).
REGION_TARGETS = (("San Pablo, Brasil (Amazon)", "dynamodb.sa-east-1.amazonaws.com", 443),)
REGION_TRIES = 20         # más muestras: una conexión TCP varía más que un ping
DNS_PUBLIC = (("Cloudflare", "1.1.1.1"), ("Google", "8.8.8.8"), ("Quad9", "9.9.9.9"), ("OpenDNS", "208.67.222.222"))
DNS_NAMES = ("google.com", "youtube.com", "steampowered.com", "epicgames.com", "ea.com", "battle.net", "discord.com",
             "microsoft.com")
DNS_UNCACHED = ("google.com", "microsoft.com", "amazon.com", "youtube.com")     # dominios sin DNSSEC (ver dns_bench)
DNS_TIMEOUT_S = 1.5
DNS_SAME_MS = 3.0          # diferencias menores no se notan


def tcp_rtt(host, port=443, tries=REGION_TRIES, cancel=None, timeout=2.0):
    """Tiempo (ms) de abrir una conexión TCP, varias veces; -1 = no conectó. Resuelve el nombre una sola vez."""
    import socket
    try:
        ip = socket.getaddrinfo(host, port, socket.AF_INET, socket.SOCK_STREAM)[0][4][0]
    except OSError:
        return None, []
    vals = []
    for i in range(tries):
        if cancel is not None and cancel.is_set():
            raise Cancelled()
        t0 = time.perf_counter()
        try:
            s_ = socket.create_connection((ip, port), timeout=timeout)
            vals.append((time.perf_counter() - t0) * 1000.0)
            s_.close()
        except OSError:
            vals.append(-1)
        time.sleep(0.25)
    return ip, vals


def dns_packet(name, qid):
    """Consulta DNS tipo A, con recursión pedida."""
    q_ = b"".join(bytes([len(p)]) + p.encode("ascii") for p in name.strip(".").split(".")) + b"\0"
    return struct.pack(">HHHHHH", qid, 0x0100, 1, 0, 0, 0) + q_ + struct.pack(">HH", 1, 1)


def dns_query(server, name, timeout=DNS_TIMEOUT_S):
    """(ms, rcode) de una consulta UDP al servidor, o (None, None) si no respondió a tiempo."""
    import socket
    qid = random.randint(0, 65535)
    s_ = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s_.settimeout(timeout)
        t0 = time.perf_counter()
        s_.sendto(dns_packet(name, qid), (server, 53))
        end = t0 + timeout
        while True:
            s_.settimeout(max(0.01, end - time.perf_counter()))
            data, _a = s_.recvfrom(2048)
            if len(data) >= 12 and struct.unpack(">H", data[:2])[0] == qid:
                return (time.perf_counter() - t0) * 1000.0, data[3] & 0x0F
    except OSError:
        return None, None
    finally:
        s_.close()


def dns_system_servers():
    """Los DNS IPv4 que usa Windows en la conexión que sale a internet (la que tiene puerta de enlace)."""
    if not IS_WINDOWS:
        return []
    ok, out = run_ps("$c = Get-NetIPConfiguration | Where-Object { $_.IPv4DefaultGateway -ne $null -and "
                     "$_.NetAdapter.Status -eq 'Up' }; @($c | ForEach-Object { $_.DNSServer } | Where-Object { "
                     "$_.AddressFamily -eq 2 } | ForEach-Object { $_.ServerAddresses }) | ConvertTo-Json -Compress",
                     timeout=30)
    if not ok:
        return []
    try:
        v = as_list(json.loads(out or "[]"))
    except ValueError:
        return []
    seen = []
    for x in v:
        if isinstance(x, str) and re.match(r"^\d+\.\d+\.\d+\.\d+$", x) and x not in seen:
            seen.append(x)
    return seen


def dns_bench(servers, cancel=None, on_progress=None, rounds=3, query=None):
    """Compara servidores DNS. servers: [(nombre, ip)]. Por servidor: respuesta de nombres comunes (ya guardados en el
    servidor: lo que pasa casi siempre), de nombres nuevos (el servidor tiene que ir a buscarlos) y cuántas no
    respondió. Las rondas se intercalan entre servidores para que un pico de la red no castigue a uno solo.
    Devuelve [{name, ip, cached, uncached, fail_pct, score}] ordenado del mejor al peor."""
    query = query or dns_query
    res = {ip: {"name": n, "ip": ip, "c": [], "u": [], "sent": 0, "fail": 0} for n, ip in servers}
    plan = [("warm", nm) for nm in DNS_NAMES] + [("c", nm) for _r in range(rounds) for nm in DNS_NAMES] + [
        ("u", "%s.%s" % ("".join(random.choice("abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(12)), d_))
        for d_ in DNS_UNCACHED]
    total, done = len(plan) * len(res), 0
    for kind, nm in plan:
        for ip, r_ in res.items():
            if cancel is not None and cancel.is_set():
                raise Cancelled()
            ms, rc = query(ip, nm)
            done += 1
            if on_progress:
                on_progress(done, total)
            if kind == "warm":
                continue
            r_["sent"] += 1
            if ms is None or (kind == "c" and rc not in (0, None)):
                r_["fail"] += 1
                continue
            r_[kind].append(ms)
    out = []
    for r_ in res.values():
        c_ = statistics.median(r_["c"]) if r_["c"] else None
        u_ = statistics.median(r_["u"]) if r_["u"] else None
        fp_ = 100.0 * r_["fail"] / r_["sent"] if r_["sent"] else 100.0
        # lo que más pesa es lo de todos los días (nombres comunes); fallar es lo peor (se nota como "no carga")
        score = (c_ if c_ is not None else 999) * 0.7 + (u_ if u_ is not None else 999) * 0.3 + fp_ * 20
        out.append({"name": r_["name"], "ip": r_["ip"], "cached": c_, "uncached": u_, "fail_pct": fp_, "score": score})
    return sorted(out, key=lambda x: x["score"])


def dns_verdict(rank, current_ip, gw=None):
    """(nivel, texto, consejo) comparando el DNS que usás con el mejor medido. Lógica pura."""
    if not rank:
        return WARN, "No respondió ningún servidor DNS.", "Revisá la conexión a internet."
    best = rank[0]
    cur = next((x for x in rank if x["ip"] == current_ip), None)
    if cur is None or cur["cached"] is None:
        return INFO, "El mejor desde tu casa: %s (%s)." % (best["name"], best["ip"]), ""
    where = ("en tu router (así sigue valiendo para toda la casa y para lo que tengas configurado ahí)"
             if gw and current_ip == gw else
             "en Windows: Configuración → Red e Internet → tu conexión → Asignación de servidor DNS → Editar")
    if cur is best or (cur["fail_pct"] < 5 and best["cached"] is not None and
                       cur["cached"] - best["cached"] <= max(DNS_SAME_MS, 0.15 * best["cached"]) and
                       (cur["uncached"] or 999) - (best["uncached"] or 999) <= 25):
        return OK, "El que usás ahora (%s) está entre los más rápidos: no hace falta cambiarlo." % (
            cur["name"][0].lower() + cur["name"][1:] if cur["name"].startswith("Tu ") else cur["name"]), ""
    sev = WARN if cur["fail_pct"] >= 5 or cur["cached"] - (best["cached"] or 0) >= 20 else INFO
    return sev, ("%s respondió más rápido que el que usás ahora (%s): %.0f ms contra %.0f ms en los nombres de todos "
                 "los días%s." % (best["name"], cur["name"], best["cached"], cur["cached"],
                                  (", y el tuyo no respondió el %.0f %% de las veces" % cur["fail_pct"])
                                  if cur["fail_pct"] >= 5 else "")), (
        "Si querés cambiarlo, ponelo %s: %s y como segundo %s. Ojo: no cambia el ping dentro del juego; acelera el "
        "arranque de launchers, el login, la búsqueda de partida y las páginas." % (
            where, best["ip"], DNS_SECOND.get(best["ip"], best["ip"])))


DNS_SECOND = {"1.1.1.1": "1.0.0.1", "8.8.8.8": "8.8.4.4", "9.9.9.9": "149.112.112.112",
              "208.67.222.222": "208.67.220.220"}


def net_minutes(rows):
    """Resumen por minuto de una prueba de estabilidad: [(inicio, router(med, perdidos, n), internet(med, máx,
    perdidos, n))]. rows: [hora, ms router, ms internet] con -1 perdido y None no medido. Lógica pura."""
    by = {}
    for r in rows:
        by.setdefault(int(r[0]) // 60 * 60, []).append(r)
    out = []
    for k in sorted(by):
        g = [r[1] for r in by[k] if r[1] is not None]
        i = [r[2] for r in by[k] if r[2] is not None]
        gok, iok = [v for v in g if v >= 0], [v for v in i if v >= 0]
        out.append((k, (statistics.median(gok) if gok else None, len(g) - len(gok), len(g)),
                    (statistics.median(iok) if iok else None, max(iok) if iok else None, len(i) - len(iok), len(i))))
    return out


# ---------------------------------------------------------------------------------------------------------------
# INDICADOR EN PANTALLA (mientras se mide): 6 puntos de color, sin números. Usa lo que ya se mide cada segundo.
# ---------------------------------------------------------------------------------------------------------------
HUD_ITEMS = ("CPU", "GPU", "RAM", "Temp", "Red", "Trabas")
HUD_COLORS = {0: "#22b35e", 1: "#f5b31a", 2: "#e0443e", None: "#5f5f5f"}


class HudState:
    """Decide el color de cada punto con la última lectura. Lógica pura (se prueba sin Windows ni ventana)."""

    def __init__(self, tjmax=95):
        self.tj = tjmax or 95
        self.cpu_run = 0
        self.net = []            # últimos 10 pings a internet (-1 = perdido)
        self.base = []           # pings buenos recientes, para saber cuál es el ping normal
        self.spike_t = 0.0
        self.spike_ms = 0.0

    def levels(self, sens=None, sysrow=None, vram_total=None, netrow=None, spike_ms=0.0, now=None):
        now = time.time() if now is None else now
        L = dict.fromkeys(HUD_ITEMS)
        s = sens or {}
        cm, gl = s.get("cpu_max"), s.get("gpu_load")
        if cm is not None and gl is not None:
            self.cpu_run = self.cpu_run + 1 if (cm >= 90 and gl < 85) else 0
            L["CPU"] = 1 if self.cpu_run >= 3 else 0          # el procesador frena a la placa de video hace 3 s
        gt = s.get("gpu_temp")
        if gt is not None:
            L["GPU"] = 2 if gt >= 90 else (1 if gt >= 83 else 0)
        elif gl is not None:
            L["GPU"] = 0
        ct = s.get("cpu_temp")
        if ct is not None:
            L["Temp"] = 2 if ct >= self.tj - 3 else (1 if ct >= self.tj - 10 else 0)
        if sysrow and sysrow[1] is not None and sysrow[2]:
            free, tot = sysrow[2] - sysrow[1], sysrow[2]
            L["RAM"] = 2 if free < max(0.05 * tot, 1024) else (1 if free < max(0.15 * tot, 2560) else 0)
            if vram_total and sysrow[6] is not None and sysrow[6] >= 0.95 * vram_total:
                L["RAM"] = max(L["RAM"], 1)
        if netrow is not None and netrow[2] is not None:
            v = netrow[2]
            self.net = (self.net + [v])[-10:]
            if v >= 0:
                self.base = (self.base + [v])[-60:]
            lost = sum(1 for x in self.net if x < 0)
            med = statistics.median(self.base) if len(self.base) >= 5 else None
            L["Red"] = 2 if lost >= 2 else (1 if lost == 1 or (med is not None and v >= med + NET_SPIKE_MS) else 0)
        if spike_ms:
            self.spike_t, self.spike_ms = now, spike_ms
        if now - self.spike_t <= 5:
            L["Trabas"] = 2 if self.spike_ms >= 150 else 1
        else:
            L["Trabas"] = 0 if self.spike_t or spike_ms is not None else None
        return L


class HudPolicy:
    """Cuándo se ve: al empezar unos segundos; después solo cuando algo empeora (5 s) o sigue mal (cada 60 s)."""

    def __init__(self, now=None):
        now = time.time() if now is None else now
        self.until = now + 6
        self.prev = {}
        self.last_alert = 0.0

    def visible(self, levels, now=None):
        now = time.time() if now is None else now
        worse = any((lv or 0) > (self.prev.get(k) or 0) for k, lv in levels.items())
        still_bad = any((lv or 0) >= 1 for lv in levels.values())
        if worse or (still_bad and now - self.last_alert >= 60):
            self.until = max(self.until, now + 5)
            self.last_alert = now
        self.prev = dict(levels)
        return now < self.until


class FrameTail:
    """Lee solo las líneas nuevas del CSV de PresentMon (unas cientos por segundo) para avisar trabas al instante."""

    def __init__(self, path):
        self.path, self.pos, self.cols, self.buf = path, 0, None, b""
        self.recent = {}          # programa -> últimos tiempos de cuadro

    def poll(self):
        """Peor traba nueva en ms (0 si no hubo). Nunca lee más de 256 KB por vez."""
        try:
            with open(self.path, "rb") as f:
                f.seek(self.pos)
                data = f.read(256 * 1024)
        except OSError:
            return 0.0
        self.pos += len(data)
        lines = (self.buf + data).split(b"\n")
        self.buf = lines.pop()
        worst = 0.0
        for raw in lines:
            ln = raw.decode("utf-8", "replace").strip().lstrip("﻿")
            if not ln:
                continue
            parts = ln.split(",")
            if self.cols is None:
                if "Application" in parts and "MsBetweenPresents" in parts:
                    self.cols = (parts.index("Application"), parts.index("MsBetweenPresents"), len(parts))
                continue
            ia, ift, n = self.cols
            if len(parts) < n or parts[ia].lower() in NOT_GAMES:
                continue
            try:
                ft = float(parts[ift])
            except ValueError:
                continue
            r = self.recent.setdefault(parts[ia], [])
            if len(r) >= 30:
                med = sorted(r)[len(r) // 2]
                if ft > SPIKE_NOTABLE_MS and ft > 2.5 * med:
                    worst = max(worst, ft)
            r.append(ft)
            if len(r) > 120:
                del r[:len(r) - 120]
        return worst


HUD_MODES = ("Automático (aparece si hay algo)", "Fijo (siempre visible)", "Apagado")
HUD_CORNERS = ("Arriba a la derecha", "Arriba a la izquierda", "Abajo a la derecha", "Abajo a la izquierda")
HUD_SIZES = (("Chico", 0.8), ("Normal", 1.0), ("Grande", 1.3))


def hud_geometry(rect, w, h, corner, margin):
    """(x, y) de la píldora dentro de la pantalla rect=(izq, arriba, der, abajo) según la esquina elegida. Lógica pura."""
    c = corner if corner in HUD_CORNERS else HUD_CORNERS[0]
    x = rect[0] + margin if "izquierda" in c else rect[2] - w - margin
    y = rect[1] + margin if c.startswith("Arriba") else rect[3] - h - margin
    return x, y


def pick_hud_monitor(monitors, game_rect, primary=None):
    """Pantalla para el indicador: si hay más de una, una donde NO esté el juego (así Windows no tiene que mezclar
    la imagen del juego con la píldora); si hay una sola, esa. Lógica pura."""
    if not monitors:
        return game_rect
    others = [m for m in monitors if m != game_rect]
    if game_rect is None or not others:
        return game_rect or (primary if primary in monitors else monitors[0])
    if primary in others:
        return primary
    return max(others, key=lambda r: (r[2] - r[0]) * (r[3] - r[1]))


def list_monitors():
    """[(left, top, right, bottom)] de cada pantalla, y cuál es la principal. Fuera de Windows: ([], None)."""
    if not IS_WINDOWS:
        return [], None
    try:
        import ctypes
        from ctypes import wintypes
        res = []
        cb_t = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.POINTER(wintypes.RECT),
                                  ctypes.c_double)

        def cb(_h, _dc, r, _d):
            res.append((r.contents.left, r.contents.top, r.contents.right, r.contents.bottom))
            return 1
        ctypes.windll.user32.EnumDisplayMonitors(None, None, cb_t(cb), 0)
        prim = next((r for r in res if r[0] == 0 and r[1] == 0), None)
        return res, prim
    except Exception:
        log_event("WARN", "No se pudieron listar las pantallas", sys.exc_info())
        return [], None


def foreground_monitor_rect():
    """Área de trabajo del monitor donde está la ventana de adelante (el juego). None fuera de Windows."""
    if not IS_WINDOWS:
        return None
    try:
        import ctypes
        from ctypes import wintypes

        class MI(ctypes.Structure):
            _fields_ = [("cbSize", wintypes.DWORD), ("rcMonitor", wintypes.RECT), ("rcWork", wintypes.RECT),
                        ("dwFlags", wintypes.DWORD)]
        u32 = ctypes.windll.user32
        u32.MonitorFromWindow.restype = ctypes.c_void_p
        u32.MonitorFromWindow.argtypes = [ctypes.c_void_p, wintypes.DWORD]
        u32.GetMonitorInfoW.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        hmon = u32.MonitorFromWindow(u32.GetForegroundWindow(), 2)
        mi = MI()
        mi.cbSize = ctypes.sizeof(MI)
        if hmon and u32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
            r = mi.rcMonitor
            return r.left, r.top, r.right, r.bottom
    except Exception:
        log_event("WARN", "No se pudo ubicar el monitor del juego", sys.exc_info())
    return None


class LiveHud:
    """Píldora semitransparente arriba a la derecha del monitor del juego. No toma el foco, deja pasar los clics
    y cuando no hace falta queda invisible (transparencia 0) en vez de cerrarse y abrirse."""

    def __init__(self, root, scale=1.0, tjmax=95, vis_log=None, fixed=False, corner=None):
        import tkinter as tk
        self.state, self.policy = HudState(tjmax), HudPolicy()
        self.root, self.shown, self.where = root, None, None
        self.fixed, self.corner, self.n = fixed, corner or HUD_CORNERS[0], 0
        self.same_screen = False      # fijo y en la misma pantalla que el juego (puede pasarlo a "compuesto")
        self.vis_log = vis_log if vis_log is not None else []     # [[desde, hasta]]: cuándo se vio sobre la pantalla
        import tkinter.font as tkfont
        self.h = int(28 * scale)
        self.win = tk.Toplevel(root)
        self.win.overrideredirect(True)
        self.win.attributes("-topmost", True)
        self.win.configure(bg="#141414")
        f = tkfont.Font(root=root, family="Segoe UI", size=max(7, int(8 * scale)), weight="bold")
        r, gap, pad = int(5 * scale), int(4 * scale), int(12 * scale)
        widths = [f.measure(n) for n in HUD_ITEMS]
        self.w = pad + sum(2 * r + gap + w_ + pad for w_ in widths)
        self.cv = tk.Canvas(self.win, width=self.w, height=self.h, bg="#141414", highlightthickness=0)
        self.cv.pack()
        self.dots = {}
        x = pad
        for name, w_ in zip(HUD_ITEMS, widths):
            self.dots[name] = self.cv.create_oval(x, self.h // 2 - r, x + 2 * r, self.h // 2 + r, fill=HUD_COLORS[None],
                                                  outline="")
            self.cv.create_text(x + 2 * r + gap, self.h // 2, text=name, anchor="w", fill="#e8e8e8", font=f)
            x += 2 * r + gap + w_ + pad
        self._place()
        self._alpha(0.0)          # invisible hasta el primer segundo; ahí aparece y queda registrado
        self._click_through()

    def _place(self):
        mons, prim = list_monitors()
        rect = pick_hud_monitor(mons, foreground_monitor_rect(), prim)
        if rect is None:
            rect = (0, 0, self.root.winfo_screenwidth(), self.root.winfo_screenheight())
        self.same_screen = bool(self.fixed and len(mons) <= 1)
        if rect != self.where:
            self.where = rect
            x, y = hud_geometry(rect, self.w, self.h, self.corner, int(self.h * 0.6))
            self.win.geometry("%dx%d+%d+%d" % (self.w, self.h, x, y))

    def _click_through(self):
        if not IS_WINDOWS:
            return
        try:
            import ctypes
            self.win.update_idletasks()
            hwnd = ctypes.windll.user32.GetParent(self.win.winfo_id()) or self.win.winfo_id()
            gwl = -20
            ex = ctypes.windll.user32.GetWindowLongW(hwnd, gwl)
            # capa + transparente a los clics + no se activa + no aparece en la barra de tareas
            ctypes.windll.user32.SetWindowLongW(hwnd, gwl, ex | 0x80000 | 0x20 | 0x08000000 | 0x80)
            # Windows registra la ventana en la barra de tareas al mostrarla: se oculta y se vuelve a mostrar
            # (sin activarla, para no robarle el foco al juego) para que tome el estilo de ventana auxiliar
            ctypes.windll.user32.ShowWindow(hwnd, 0)
            ctypes.windll.user32.ShowWindow(hwnd, 8)
            self.win.attributes("-topmost", True)
        except Exception:
            log_event("WARN", "No se pudo hacer el indicador transparente a los clics", sys.exc_info())

    def _alpha(self, a):
        if a != self.shown:
            self.shown = a
            try:
                self.win.attributes("-alpha", a)
            except Exception:
                pass

    def tick(self, sens=None, sysrow=None, vram_total=None, netrow=None, spike_ms=0.0, now=None):
        L = self.state.levels(sens, sysrow, vram_total, netrow, spike_ms, now)
        for k, lv in L.items():
            self.cv.itemconfigure(self.dots[k], fill=HUD_COLORS[lv])
        vis = True if self.fixed else self.policy.visible(L, now)
        t = time.time() if now is None else now
        self.n += 1
        if self.fixed and self.n % 10 == 0:        # fijo: cada 10 s revisa si el juego cambió de pantalla
            self._place()
        if vis and self.shown != 0.9:              # recién aparece: ubicarla y ponerla adelante (no en cada segundo)
            self._place()
            self.win.attributes("-topmost", True)
            self.vis_log.append([t, None])
        elif not vis and self.shown == 0.9 and self.vis_log and self.vis_log[-1][1] is None:
            self.vis_log[-1][1] = t
        self._alpha(0.9 if vis else 0.0)
        return L, vis

    def close(self):
        try:
            self.win.destroy()
        except Exception:
            pass


def decode_console(raw):
    """Texto de consola: PresentMon a veces escribe en UTF-16 (con o sin BOM) y a veces en UTF-8/ANSI."""
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff") or (len(raw) > 8 and raw.count(b"\x00") > len(raw) // 4):
        txt = raw.decode("utf-16-le" if raw[:2] != b"\xfe\xff" else "utf-16-be", errors="replace")
    else:
        txt = raw.decode("utf-8", errors="replace")
    return txt.replace("\ufeff", "").replace("\x00", "")


def presentmon_start_help(err):
    """Explicación en castellano de por qué PresentMon no arrancó y qué hacer."""
    low = (err or "").lower()
    if "access denied" in low or "acceso denegado" in low:
        if is_admin():
            return ("Windows no dejó empezar la medición aunque el programa está como administrador. Lo más probable es "
                    "que el antitrampas del juego (por ejemplo EA Javelin en Battlefield 6) la bloquee cuando el juego "
                    "ya está abierto. Cerrá el juego, presioná \"Medir un juego\" y recién después abrilo.")
        return "Falta permiso: abrí el programa como administrador (botón amarillo) y volvé a presionar \"Medir un juego\"."
    return "" if is_admin() else "¿El programa está como administrador?"


class PresentMonCapture:
    def __init__(self, exe):
        self.exe = exe
        self.proc = None
        self.csv_path = None
        self.log_path = None
        self.qpc0_ms = None
        self.wall0 = None
        self.wall1 = None
        self.error = ""
        self.display = {}        # (exe, ancho, alto, ancho_mon, alto_mon, Hz) -> veces vista en primer plano
        self.sys_rows = []       # una fila por segundo (ver SysSampler.sample)
        self.game_mem = []       # [hora, exe, MB en uso, MB privados] del proceso en primer plano, cada 5 s
        self.game_paths = {}     # exe -> ruta completa (para saber en qué disco está el juego)
        self.vram_total_mb = None
        self.hud_vis = []
        self.disk_temp_start = {}
        self.disk_temp_end = {}
        self._sampler = None
        self._slock = threading.Lock()
        self._net = None

    def start(self):
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        out_dir = os.path.join(data_dir("sesiones"), "%s_captura" % stamp)
        os.makedirs(out_dir, exist_ok=True)
        self.out_dir = out_dir
        self.csv_path = os.path.join(out_dir, "cuadros_%s.csv" % stamp)
        self.log_path = os.path.join(out_dir, "presentmon_%s.log" % stamp)
        args = [self.exe, "--output_file", self.csv_path, "--qpc_time_ms", "--no_console_stats",
                "--session_name", PM_SESSION, "--stop_existing_session"]
        for x in PM_EXCLUDE:
            args += ["--exclude", x]
        # búfer más grande: con 2048 (el de fábrica) PresentMon pierde eventos si hay muchos cuadros a la vez
        # (navegador, Steam y el juego juntos), y un cuadro perdido puede aparecer como una traba que no existió
        big = args + ["--set_circular_buffer_size", str(PM_BUFFER)]
        self.qpc0_ms = time.perf_counter() * 1000.0
        self.wall0 = time.time()
        self._write_meta()
        for try_args in (big, args):
            self._log = open(self.log_path, "w", encoding="utf-8", errors="replace")
            self.proc = subprocess.Popen(try_args, stdin=subprocess.DEVNULL, stdout=self._log, stderr=subprocess.STDOUT,
                                         cwd=out_dir, creationflags=CREATE_NO_WINDOW)
            time.sleep(2.0)
            if self.proc.poll() is None or try_args is args:
                break
            self._close_log()                          # versión vieja de PresentMon sin esa opción: sin ella
            log_event("WARN", "PresentMon no aceptó --set_circular_buffer_size; se mide con el búfer de fábrica",
                      context=self.log_tail())
        if self.proc.poll() is not None:
            self._close_log()
            self.error = "PresentMon se cerró al iniciar: " + self.log_tail()
            log_event("ERROR", "PresentMon no pudo iniciar", context=self.error)
            return False
        if IS_WINDOWS:
            try:
                self._net = NetSampler()
                self._net.start()
            except Exception:
                self._net = None
                log_event("WARN", "No se pudo empezar a medir la red (ping)", sys.exc_info())
        return True

    def net_meta(self):
        return self._net.meta() if self._net else None

    def _write_meta(self):
        try:
            atomic_write_text(os.path.splitext(self.csv_path)[0] + ".json",
                              json.dumps({"qpc0_ms": self.qpc0_ms, "wall0": self.wall0, "wall1": self.wall1,
                                          "display": [[list(k), n] for k, n in self.display.items()],
                                          "sys": self.sys_rows, "game_mem": self.game_mem,
                                          "game_paths": self.game_paths, "vram_total_mb": self.vram_total_mb,
                                          "disk_temp_start": self.disk_temp_start, "disk_temp_end": self.disk_temp_end,
                                          "net": self.net_meta(),
                                          "hud_vis": [[a, b] for a, b in list(self.hud_vis)]}))
        except Exception:
            log_event("WARN", "No se pudieron guardar los datos de inicio de la captura", sys.exc_info())

    def sample_display(self):
        LAST_FG.clear()
        smp = foreground_display_sample()
        if smp:
            self.display[smp] = self.display.get(smp, 0) + 1
        if LAST_FG.get("exe"):
            if LAST_FG.get("path"):
                self.game_paths[LAST_FG["exe"]] = LAST_FG["path"]
            if LAST_FG.get("ws_mb") is not None:
                self.game_mem.append([round(time.time(), 1), LAST_FG["exe"], round(LAST_FG["ws_mb"]),
                                      round(LAST_FG["priv_mb"] or 0)])

    def sample_system(self):
        """Una lectura de memoria y discos (cada segundo, solo durante la medición)."""
        with self._slock:
            if self.wall1 is not None:
                return
            if self._sampler is None:
                self._sampler = SysSampler()
                self.vram_total_mb = gpu_vram_total_mb()
            row = self._sampler.sample()
            if row:
                self.sys_rows.append(row)

    def _close_sampler(self):
        with self._slock:
            if self._sampler is not None:
                self._sampler.close()
                self._sampler = None

    def display_samples(self):
        return list(self.display.items())

    def lost_events(self):
        """Eventos que PresentMon avisó que perdió (0 si no avisó)."""
        try:
            with open(self.log_path, "rb") as f:
                m_ = re.search(r"(\d+) overflowed present events", decode_console(f.read()))
            return int(m_.group(1)) if m_ else 0
        except Exception:
            return 0

    def log_tail(self):
        try:
            with open(self.log_path, "rb") as f:
                return " | ".join(l.strip() for l in decode_console(f.read()).strip().splitlines()[-4:] if l.strip())[:400]
        except Exception:
            return "(sin registro)"

    def _close_log(self):
        try:
            self._log.close()
        except Exception:
            pass

    def stop(self):
        self.wall1 = time.time()
        self._close_sampler()
        if self._net:
            self._net.stop()
        if getattr(self, "mn", None) is not None:
            try:
                self.mn.stop()                 # conexión de la partida (pktmon): se apaga junto con la medición
            except Exception:
                log_event("WARN", "No se pudo detener la medición de la conexión", sys.exc_info())
        self._write_meta()
        try:
            subprocess.run([self.exe, "--terminate_existing_session", "--session_name", PM_SESSION],
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           timeout=20, creationflags=CREATE_NO_WINDOW)
        except Exception:
            log_event("ERROR", "No se pudo pedir a PresentMon que termine", sys.exc_info())
        try:
            self.proc.wait(timeout=15)
        except Exception:
            log_event("WARN", "PresentMon no terminó solo; se fuerza el cierre")
            try:
                self.proc.terminate()
                self.proc.wait(timeout=5)
            except Exception:
                pass
        self._close_log()


def _f(row, col):
    if col is None:
        return None
    v = row.get(col)
    if v in (None, "", "NA", "nan"):
        return None
    try:
        return float(v)
    except Exception:
        return None


def _pick_col(cols, names):
    low = {c.lower(): c for c in cols}
    for n in names:
        if n.lower() in low:
            return low[n.lower()]
    return None


TARGET_AUTO_LABEL = "Automático"
_HZ_CACHE = []


_DEVMODEW = None


def _devmode_cls():
    global _DEVMODEW
    if _DEVMODEW is None:
        import ctypes
        from ctypes import wintypes

        class DEVMODEW(ctypes.Structure):
            _fields_ = [("dmDeviceName", wintypes.WCHAR * 32), ("dmSpecVersion", wintypes.WORD),
                        ("dmDriverVersion", wintypes.WORD), ("dmSize", wintypes.WORD), ("dmDriverExtra", wintypes.WORD),
                        ("dmFields", wintypes.DWORD), ("dmPositionX", wintypes.LONG), ("dmPositionY", wintypes.LONG),
                        ("dmDisplayOrientation", wintypes.DWORD), ("dmDisplayFixedOutput", wintypes.DWORD),
                        ("dmColor", ctypes.c_short), ("dmDuplex", ctypes.c_short), ("dmYResolution", ctypes.c_short),
                        ("dmTTOption", ctypes.c_short), ("dmCollate", ctypes.c_short),
                        ("dmFormName", wintypes.WCHAR * 32), ("dmLogPixels", wintypes.WORD),
                        ("dmBitsPerPel", wintypes.DWORD), ("dmPelsWidth", wintypes.DWORD),
                        ("dmPelsHeight", wintypes.DWORD), ("dmDisplayFlags", wintypes.DWORD),
                        ("dmDisplayFrequency", wintypes.DWORD), ("dmICMMethod", wintypes.DWORD),
                        ("dmICMIntent", wintypes.DWORD), ("dmMediaType", wintypes.DWORD),
                        ("dmDitherType", wintypes.DWORD), ("dmReserved1", wintypes.DWORD),
                        ("dmReserved2", wintypes.DWORD), ("dmPanningWidth", wintypes.DWORD),
                        ("dmPanningHeight", wintypes.DWORD)]
        _DEVMODEW = DEVMODEW
    return _DEVMODEW


def display_mode(device=None):
    """Modo actual de un monitor (o del principal): (ancho, alto, Hz). Hz None si Windows no la informa."""
    if not IS_WINDOWS:
        return None
    try:
        import ctypes
        dm = _devmode_cls()()
        dm.dmSize = ctypes.sizeof(dm)
        if ctypes.windll.user32.EnumDisplaySettingsW(device, -1, ctypes.byref(dm)):     # -1 = ENUM_CURRENT_SETTINGS
            hz = int(dm.dmDisplayFrequency) if 24 <= dm.dmDisplayFrequency <= 1000 else None   # 0/1 = "predeterminado"
            if hz and hz + 1 in (24, 30, 60, 75, 120, 144, 165, 240, 360):
                hz += 1                                     # Windows informa 59 para 59,94 Hz (TV): se muestra 60
            return int(dm.dmPelsWidth), int(dm.dmPelsHeight), hz
    except Exception:
        log_event("WARN", "No se pudo leer el modo del monitor", sys.exc_info())
    return None


def monitor_refresh_hz():
    """Frecuencia actual (Hz) del monitor principal. None si no se puede leer. Se lee una sola vez por sesión."""
    if not _HZ_CACHE:
        m = display_mode()
        _HZ_CACHE.append(m[2] if m else None)
    return _HZ_CACHE[0]


def foreground_display_sample():
    """Ventana en primer plano: (exe, ancho, alto, ancho_monitor, alto_monitor, Hz_monitor) en píxeles reales.
    Son unas pocas llamadas a Windows; se usa cada 5 s solo mientras se mide un juego. None si no se puede."""
    if not IS_WINDOWS:
        return None
    try:
        import ctypes
        from ctypes import wintypes
        u32, k32 = ctypes.windll.user32, ctypes.windll.kernel32
        # Con varios monitores a distinta escala (p. ej. TV 4K al 150 %), Windows "achica" las medidas de ventanas
        # ajenas para este programa. Mientras se mide, este hilo pasa a modo por-monitor para leer píxeles reales.
        set_ctx = getattr(u32, "SetThreadDpiAwarenessContext", None)
        old_ctx = None
        if set_ctx:
            set_ctx.restype = ctypes.c_void_p
            set_ctx.argtypes = [ctypes.c_void_p]
            old_ctx = set_ctx(ctypes.c_void_p(-4))          # DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2
        try:
            return _foreground_sample(ctypes, wintypes, u32, k32)
        finally:
            if set_ctx and old_ctx:
                set_ctx(ctypes.c_void_p(old_ctx))
    except Exception:
        log_event("WARN", "No se pudo leer la ventana del juego", sys.exc_info())
        return None


LAST_FG = {}      # última ventana en primer plano: exe, ruta y memoria del proceso (para el informe del juego)


def _foreground_sample(ctypes, wintypes, u32, k32):
    """Lee la ventana en primer plano (ver foreground_display_sample)."""
    hwnd = u32.GetForegroundWindow()
    if not hwnd:
        return None
    pid = wintypes.DWORD()
    u32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    exe = ""
    h = k32.OpenProcess(0x1000, False, pid.value)            # PROCESS_QUERY_LIMITED_INFORMATION
    if h:
        try:
            buf = ctypes.create_unicode_buffer(520)
            size = wintypes.DWORD(520)
            if k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
                exe = os.path.basename(buf.value)
                LAST_FG["path"] = buf.value
            LAST_FG["exe"], LAST_FG["ws_mb"], LAST_FG["priv_mb"] = exe, None, None

            class PMC(ctypes.Structure):            # PROCESS_MEMORY_COUNTERS_EX
                _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD)] + [
                    (n_, ctypes.c_size_t) for n_ in ("PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage",
                                                     "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage",
                                                     "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage",
                                                     "PrivateUsage")]
            pmc = PMC()
            pmc.cb = ctypes.sizeof(pmc)
            if k32.K32GetProcessMemoryInfo(h, ctypes.byref(pmc), pmc.cb):
                LAST_FG["ws_mb"] = pmc.WorkingSetSize / 2 ** 20
                LAST_FG["priv_mb"] = pmc.PrivateUsage / 2 ** 20
        finally:
            k32.CloseHandle(h)
    rc = wintypes.RECT()
    if not u32.GetClientRect(hwnd, ctypes.byref(rc)):
        return None

    class MONITORINFOEXW(ctypes.Structure):
        _fields_ = [("cbSize", wintypes.DWORD), ("rcMonitor", wintypes.RECT), ("rcWork", wintypes.RECT),
                    ("dwFlags", wintypes.DWORD), ("szDevice", wintypes.WCHAR * 32)]
    mi = MONITORINFOEXW()
    mi.cbSize = ctypes.sizeof(mi)
    hmon = u32.MonitorFromWindow(hwnd, 2)                     # MONITOR_DEFAULTTONEAREST
    mode = None
    if hmon and u32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
        mode = display_mode(mi.szDevice)
    mw, mh, hz = mode if mode else (None, None, None)
    return (exe, rc.right - rc.left, rc.bottom - rc.top, mw, mh, hz)


def gpu_vram_total_mb():
    """Memoria de la placa de video más grande según el registro del controlador (None si no se sabe)."""
    if not IS_WINDOWS:
        return None
    best = 0
    try:
        import winreg
        base = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as k:
            for i in range(64):
                try:
                    sub = winreg.EnumKey(k, i)
                except OSError:
                    break
                try:
                    with winreg.OpenKey(k, sub) as sk:
                        for name in ("HardwareInformation.qwMemorySize", "HardwareInformation.MemorySize"):
                            try:
                                v, _t = winreg.QueryValueEx(sk, name)
                            except OSError:
                                continue
                            if isinstance(v, (bytes, bytearray)):
                                v = int.from_bytes(bytes(v[:8]), "little")
                            if isinstance(v, int) and v > best:
                                best = v
                            break
                except OSError:
                    continue
    except Exception:
        log_event("WARN", "No se pudo leer la memoria de la placa de video", sys.exc_info())
    return round(best / 2 ** 20) if best >= 2 ** 28 else None


class SysSampler:
    """Memoria, memoria de video y discos, una vez por segundo y SOLO mientras se mide un juego.
    Usa los contadores de rendimiento de Windows (PDH) con sus nombres en inglés (funcionan en Windows en cualquier
    idioma) y GlobalMemoryStatusEx. No crea procesos ni hilos. Si algo no está disponible, ese dato queda vacío."""
    WILDCARD = (("rd", r"\PhysicalDisk(*)\Disk Read Bytes/sec"), ("lat", r"\PhysicalDisk(*)\Avg. Disk sec/Read"),
                ("idle", r"\PhysicalDisk(*)\% Idle Time"), ("vram", r"\GPU Adapter Memory(*)\Dedicated Usage"))
    SINGLE = (("pgr", r"\Memory\Page Reads/sec"),)

    def __init__(self):
        self.ok = False
        self.q = None
        self.c = {}
        if not IS_WINDOWS:
            return
        try:
            import ctypes
            from ctypes import wintypes
            self.ct, self.wt = ctypes, wintypes
            self.pdh = ctypes.windll.pdh
            q = ctypes.c_void_p()
            if self.pdh.PdhOpenQueryW(None, None, ctypes.byref(q)) != 0:
                return
            self.q = q
            for key, path in self.WILDCARD + self.SINGLE:
                h = ctypes.c_void_p()
                if self.pdh.PdhAddEnglishCounterW(q, ctypes.c_wchar_p(path), None, ctypes.byref(h)) == 0:
                    self.c[key] = h
            self.pdh.PdhCollectQueryData(q)            # los contadores "por segundo" necesitan dos lecturas
            self.ok = bool(self.c)
        except Exception:
            log_event("WARN", "No se pudieron abrir los contadores de Windows (memoria/disco)", sys.exc_info())

    def _array(self, h):
        ct, wt = self.ct, self.wt

        class VAL(ct.Structure):
            _fields_ = [("CStatus", wt.DWORD), ("doubleValue", ct.c_double)]

        class ITEM(ct.Structure):
            _fields_ = [("szName", ct.c_wchar_p), ("FmtValue", VAL)]
        size, count = wt.DWORD(0), wt.DWORD(0)
        FMT = 0x00000200 | 0x00008000                     # PDH_FMT_DOUBLE | PDH_FMT_NOCAP100
        r = self.pdh.PdhGetFormattedCounterArrayW(h, FMT, ct.byref(size), ct.byref(count), None)
        if (r & 0xFFFFFFFF) != 0x800007D2 or not size.value:     # PDH_MORE_DATA (ctypes lo devuelve con signo)
            return {}
        buf = ct.create_string_buffer(size.value)
        if self.pdh.PdhGetFormattedCounterArrayW(h, FMT, ct.byref(size), ct.byref(count), buf) != 0:
            return {}
        items = ct.cast(buf, ct.POINTER(ITEM * count.value)).contents
        return {it.szName: it.FmtValue.doubleValue for it in items if it.FmtValue.CStatus in (0, 1)}

    def _single(self, h):
        ct, wt = self.ct, self.wt

        class VAL(ct.Structure):
            _fields_ = [("CStatus", wt.DWORD), ("doubleValue", ct.c_double)]
        v = VAL()
        if self.pdh.PdhGetFormattedCounterValue(h, 0x00000200 | 0x00008000, None, ct.byref(v)) == 0 and v.CStatus in (0, 1):
            return v.doubleValue
        return None

    def sample(self):
        """Una fila: [hora, RAM usada MB, RAM total MB, commit usado MB, límite commit MB, lecturas de página/s,
        memoria de video usada MB (la placa que más usa), {disco: [MB/s leídos, ms por lectura, % ocupado]}]."""
        if not IS_WINDOWS:
            return None
        row = [round(time.time(), 2), None, None, None, None, None, None, {}]
        try:
            import ctypes
            from ctypes import wintypes

            class MSX(ctypes.Structure):
                _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD)] + [
                    (n_, ctypes.c_ulonglong) for n_ in ("ullTotalPhys", "ullAvailPhys", "ullTotalPageFile",
                                                        "ullAvailPageFile", "ullTotalVirtual", "ullAvailVirtual",
                                                        "ullAvailExtendedVirtual")]
            m = MSX()
            m.dwLength = ctypes.sizeof(m)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
                mb = 2 ** 20
                row[1] = round((m.ullTotalPhys - m.ullAvailPhys) / mb)
                row[2] = round(m.ullTotalPhys / mb)
                row[3] = round((m.ullTotalPageFile - m.ullAvailPageFile) / mb)
                row[4] = round(m.ullTotalPageFile / mb)
        except Exception:
            pass
        if self.ok:
            try:
                self.pdh.PdhCollectQueryData(self.q)
                if "pgr" in self.c:
                    v = self._single(self.c["pgr"])
                    row[5] = None if v is None else round(v, 1)
                if "vram" in self.c:
                    vr = self._array(self.c["vram"])
                    row[6] = round(max(vr.values()) / 2 ** 20) if vr else None
                rd = self._array(self.c["rd"]) if "rd" in self.c else {}
                lat = self._array(self.c["lat"]) if "lat" in self.c else {}
                idle = self._array(self.c["idle"]) if "idle" in self.c else {}
                for name in set(rd) | set(lat):
                    if name == "_Total":
                        continue
                    row[7][name] = [round((rd.get(name) or 0) / 2 ** 20, 2),
                                    round((lat.get(name) or 0) * 1000.0, 2),
                                    None if name not in idle else round(max(0.0, 100.0 - idle[name]), 1)]
            except Exception:
                log_event("WARN", "Falló una lectura de los contadores de Windows", sys.exc_info())
        return row

    def close(self):
        try:
            if self.q is not None:
                self.pdh.PdhCloseQuery(self.q)
        except Exception:
            pass
        self.q, self.ok = None, False


def pick_display(samples, game):
    """Resolución en la que se jugó, según las muestras de la ventana en primer plano del juego."""
    if not samples or not game:
        return None
    best = None
    for key, n in samples:
        if (key[0] or "").lower() == game.lower() and key[1] > 0 and key[2] > 0 and (best is None or n > best[1]):
            best = (key, n)
    if not best:
        return None
    exe, w, h, mw, mh, hz = best[0]
    return {"w": w, "h": h, "mon_w": mw, "mon_h": mh, "hz": hz,
            "fullscreen": bool(mw and mh and w == mw and h == mh)}


def display_text(dp):
    if not dp:
        return ""
    t = "%dx%d" % (dp["w"], dp["h"])
    if dp.get("fullscreen"):
        t += " (pantalla completa"
    elif dp.get("mon_w"):
        t += " (en ventana, monitor %dx%d" % (dp["mon_w"], dp["mon_h"])
    else:
        t += " ("
    if dp.get("hz"):
        t += ", %d Hz" % dp["hz"]
    return t + ")"


def resolve_target(value):
    """Objetivo de FPS: número elegido a mano, o 'Automático' (0) = frecuencia del monitor (60 si no se puede leer)."""
    try:
        v = int(str(value).strip())
    except Exception:
        v = 0
    if 20 <= v <= 1000:
        return v
    return monitor_refresh_hz() or 60


_IGPU_HINTS = ("radeon(tm) graphics", "radeon graphics", "uhd graphics", "iris", "hd graphics", "microsoft basic")


def gpu_vendor(sysinfo):
    """'amd', 'nvidia', 'intel' o None, según la placa de video principal (la dedicada si hay una)."""
    names = [(g.get("Name") or "") for g in ((sysinfo or {}).get("gpu") or [])]
    ded = [n for n in names if not any(h in n.lower() for h in _IGPU_HINTS)] or names
    for n in ded:
        nl = n.lower()
        if "nvidia" in nl or "geforce" in nl or "rtx" in nl or "quadro" in nl:
            return "nvidia"
        if "radeon" in nl or "amd" in nl:
            return "amd"
        if "intel" in nl or " arc" in nl:
            return "intel"
    return None


VRR_TXT = {"amd": "FreeSync", "nvidia": "G-SYNC (o G-SYNC Compatible)", "intel": "Adaptive Sync (VRR)"}
UPSCALE_TXT = {"amd": "FSR en calidad", "nvidia": "DLSS en calidad (o FSR)", "intel": "XeSS en calidad (o FSR)"}
REBAR_TXT = {"amd": "AMD Software (Adrenalin) → Rendimiento → Ajustes → Smart Access Memory.",
             "nvidia": "Panel de control de NVIDIA → Ayuda → Información del sistema → 'Resizable BAR'.",
             "intel": "Intel Graphics Software → Sistema; en el BIOS: Above 4G Decoding y Re-Size BAR activos."}


_APP_FRAME_TYPES = ("", "application", "notset", "unspecified", "na", "n/a")


def _is_generated(v):
    """PresentMon 2.x marca en FrameType los cuadros que no dibujó el juego (generados por el controlador o un SDK,
    p. ej. AMD_AFMF o Intel_XEFG, o repetidos). Solo cuenta lo que PresentMon informa: la generación de cuadros que
    el juego hace por su cuenta (DLSS/FSR dentro del juego) puede no aparecer marcada."""
    return (v or "").strip().lower() not in _APP_FRAME_TYPES


def parse_presentmon_csv(path, qpc0_ms, wall0, wall1=None, game=None, anchor_end=None, progress=None):
    """Lee el CSV de PresentMon. Devuelve (cuadros_del_juego, cuadros_por_app, nombre_del_juego, aviso).
    Cada cuadro: (hora_real, ms_entre_cuadros, ms_cpu_ocupado, ms_gpu_ocupada).
    anchor_end: hora real del último cuadro cuando no se conoce el inicio exacto (reanálisis de una captura vieja)."""
    per_app = {}
    rows_by_app = {}
    size = max(1, os.path.getsize(path))

    def _lines(f):
        done, n = 0, 0
        for line in f:
            done += len(line)
            n += 1
            if progress and n % 20000 == 0:
                progress(min(done, size), size)
            yield line
        if progress:
            progress(size, size)
    with open(path, encoding="utf-8-sig", errors="replace", newline="") as f:
        rd = csv.DictReader(_lines(f))
        cols = [(c or "").replace("﻿", "").strip() for c in (rd.fieldnames or [])]
        rd.fieldnames = cols
        acol = _pick_col(cols, ("Application", "ProcessName"))
        tcol = _pick_col(cols, ("CPUStartQPCTime", "CPUStartQPCTimeInMs", "CPUStartTime", "TimeInSeconds"))
        ftcol = _pick_col(cols, ("MsBetweenPresents", "FrameTime", "MsBetweenAppStart"))
        cbcol = _pick_col(cols, ("MsCPUBusy", "CPUBusy"))
        gbcol = _pick_col(cols, ("MsGPUBusy", "GPUBusy", "MsGPUActive", "MsGPUTime", "GPUTime"))
        pmcol = _pick_col(cols, ("PresentMode",))
        sycol = _pick_col(cols, ("SyncInterval",))
        tecol = _pick_col(cols, ("AllowsTearing",))
        lacol = _pick_col(cols, ("DisplayLatency", "MsUntilDisplayed"))
        fycol = _pick_col(cols, ("FrameType",))
        if not ftcol or not acol:
            raise ValueError("el CSV no tiene las columnas esperadas. Columnas encontradas: %s" % ", ".join(cols))
        ncols = len(cols)
        for row in rd:
            if len(row) < ncols or None in row.values():
                continue        # fila cortada (PresentMon se cerró mientras escribía la última línea)
            app = (row.get(acol) or "?").strip()
            ft = _f(row, ftcol)
            if ft is None or ft <= 0 or ft > 5000:
                continue
            per_app[app] = per_app.get(app, 0) + 1
            rows_by_app.setdefault(app, []).append((_f(row, tcol), ft, _f(row, cbcol), _f(row, gbcol),
                                                    (row.get(pmcol) or "").strip() if pmcol else "",
                                                    _f(row, sycol), _f(row, tecol), _f(row, lacol),
                                                    _is_generated(row.get(fycol)) if fycol else False))
    if not per_app:
        return [], per_app, None, "PresentMon no registró cuadros (¿el juego estaba abierto en ese momento?)"
    if game:
        cands = [a for a in per_app if a.lower() == game.lower()]
    else:
        cands = [a for a in per_app if a.lower() not in NOT_GAMES]
    if not cands:
        cands = list(per_app)
    gname = max(cands, key=lambda a: per_app[a])
    rows = [r for r in rows_by_app[gname]]
    notes = []
    if gbcol is None:
        notes.append("Esta versión de PresentMon no informó el trabajo de la GPU por cuadro (columnas: %s)." % ", ".join(cols))
    elif gbcol.lower() in ("msgputime", "gputime"):
        notes.append("Se usó el tiempo total de la GPU por cuadro (no el tiempo activo): la clasificación es aproximada.")
    if cbcol is None and gbcol is not None:
        notes.append("Sin el tiempo de CPU por cuadro: las caídas que no son de GPU se marcan como 'no es la GPU'.")
    timed = [r for r in rows if r[0] is not None]
    frames = []
    end = wall1 or (wall0 + 86400 if wall0 else None)
    if tcol and timed:
        tl = tcol.lower()
        vals = [r[0] for r in timed]
        is_qpc = tl in ("cpustartqpctime", "cpustartqpctimeinms")
        if is_qpc and qpc0_ms is not None and wall0 is not None and anchor_end is None:
            conv = [wall0 + (t - qpc0_ms) / 1000.0 for t in vals]
            inside = sum(1 for w in conv if wall0 - 120 <= w <= end + 120)
            if inside >= 0.9 * len(conv):
                # solo los cuadros dentro de la medición: una hora absurda (fila dañada) estiraría la duración
                frames = [(w,) + tuple(r[1:]) for w, r in zip(conv, timed) if wall0 - 120 <= w <= end + 120]
        if not frames:
            # tiempo relativo: segundos (TimeInSeconds) o milisegundos (QPC en ms / CPUStartTime en ms)
            vmin, vmax = min(vals), max(vals)
            span = vmax - vmin
            frame_sum_s = sum(r[1] for r in timed) / 1000.0
            scale = 1.0
            if is_qpc or (frame_sum_s > 0 and span > frame_sum_s * 20):
                scale = 1000.0
            rel = [(v - vmin) / scale for v in vals]
            if anchor_end is not None:
                base = anchor_end - rel[-1] if rel else anchor_end
                notes.append("Hora aproximada (según la fecha del archivo de la captura).")
            else:
                base = wall0 + (vmin / scale if tl in ("timeinseconds", "cpustarttime") and vmin / scale < 600 else 0.0)
                if is_qpc:
                    notes.append("La hora de los cuadros no coincidió con el reloj de Windows; se usó la hora de inicio de la captura.")
            frames = [(base + r_,) + tuple(r[1:]) for r_, r in zip(rel, timed)]
    if not frames:
        t = (anchor_end - sum(r[1] for r in rows) / 1000.0) if anchor_end is not None else wall0
        for r in rows:
            t += r[1] / 1000.0
            frames.append((t,) + tuple(r[1:]))
    frames.sort(key=lambda x: x[0])
    return frames, per_app, gname, " ".join(notes)


TRAMO_MIN_S = 60.0           # cuadros lentos sin parar un minuto o más = tramo inestable (no una sola traba)
TRAMO_JOIN_S = 0.3           # dentro de un tramo, los cuadros lentos a menos de 0,3 s son el mismo tirón
SPIKE_NOTABLE_MS = 50.0       # un tirón de 50 ms o más se nota a simple vista; los menores son "saltitos"


def classify_frame(ft, cpu_busy, gpu_busy):
    if gpu_busy is None:
        return "?"
    if gpu_busy >= 0.85 * ft:
        return "gpu"
    if cpu_busy is None:
        return "nogpu"
    if cpu_busy >= 0.75 * ft:
        return "cpu"
    return "otro"


def _pct(sorted_vals, p):
    if not sorted_vals:
        return None
    k = min(len(sorted_vals) - 1, max(0, int(round(p / 100.0 * (len(sorted_vals) - 1)))))
    return sorted_vals[k]


def _hms(w):
    return datetime.datetime.fromtimestamp(w).strftime("%H:%M:%S")


ANALYSIS_METHOD = 3      # 2 = v1.6: excluye lo de fuera de la partida y el tope; 3 = v1.10.1: también cargas sin tope
OUT_REASON_TXT = {"segundo_plano": "juego en segundo plano (cambiaste de ventana)",
                  "carga": "pantalla de carga o menú"}


MENU_CAPS = (30, 60, 72, 75, 90, 100, 120, 144)


def classify_seconds(frames, overlay=None):
    """Etiqueta cada segundo: 'juego', 'tope' (el juego se limita a sí mismo mientras jugás),
    'segundo_plano' (otra ventana adelante) o 'carga' (pantalla de carga o menú: con tope y la GPU casi sin trabajo, o
    sin tope y con muchísimos más FPS que la partida).
    Reglas simples y explícitas; ver comentarios."""
    by = {}
    for f in frames:
        by.setdefault(int(f[0]), []).append(f)
    modes = {}
    for f in frames:
        if len(f) > 4 and f[4]:
            modes[f[4]] = modes.get(f[4], 0) + 1
    dominant_composed = bool(modes) and max(modes, key=modes.get).lower().startswith("composed")
    info = {}
    for k, xs in by.items():
        fts = [x[1] for x in xs]
        med = statistics.median(fts)
        mean = sum(fts) / len(fts)
        cv = (statistics.pstdev(fts) / mean) if len(fts) > 1 and mean > 0 else 0.0
        gbs = [x[3] for x in xs if x[3] is not None]
        gr = (statistics.median(gbs) / med) if gbs and med > 0 else None
        comp = sum(1 for x in xs if len(x) > 4 and x[4] and x[4].lower().startswith("composed")) / len(xs)
        info[k] = {"n": len(xs), "med": med, "cv": cv, "gr": gr, "comp": comp}
    lab = {}
    # 1) segundo plano: el juego pasa a 'Composed' (lo dibuja Windows) cuando normalmente va en pantalla completa
    ov = set()
    for a, b in overlay or []:
        ov.update(range(int(a) - 1, int(b if b is not None else time.time()) + 2))
    for k, i in info.items():
        if not dominant_composed and i["comp"] > 0.5 and k not in ov:   # con la píldora encima, Windows compone
            lab[k] = "segundo_plano"
    # 2) cuadros eternos (> 200 ms de mediana): cargando
    for k, i in info.items():
        if k not in lab and i["med"] > 200:
            lab[k] = "carga"
    keys = sorted(k for k in info if k not in lab)

    def _near(n, ref):
        return abs(n - ref) <= max(2, 0.03 * ref)
    gpu_bound = [info[k]["n"] for k in keys if info[k]["gr"] is not None and info[k]["gr"] >= 0.9]
    normal_fps = statistics.median(gpu_bound if len(gpu_bound) >= 10 else [info[k]["n"] for k in keys] or [0])
    # 2b) pantallas de carga o menús SIN tope: el juego dibuja muchísimos cuadros (2,5 veces o más lo normal de la
    #     partida, p. ej. 1000-1500 FPS) porque no hay nada que dibujar. No es juego: inflaría el promedio.
    ref = statistics.median([info[k]["n"] for k in keys] or [0])
    if ref >= 20:
        high = [k for k in keys if info[k]["n"] >= 2.5 * ref and info[k]["n"] >= 150]
        hn = [info[k]["n"] for k in high]
        # Si los segundos "altos" son muchos (>= 25 %) y no son cientos de FPS de menú, lo raro es lo bajo: p. ej. te
        # quedaste AFK en un menú a 60 FPS más tiempo del que jugaste a 165. Entonces la partida es el tramo alto.
        if hn and len(high) >= 0.25 * len(keys) and statistics.median(hn) <= 600:
            normal_fps = statistics.median(hn)
        else:
            for k in high:
                lab[k] = "carga"
        keys = [k for k in keys if k not in lab]
    # 3) menús y pantallas con tope: segundos seguidos con la GPU sin llegar al máximo, la mayoría (>= 60 %) clavados
    #    en un valor típico de menú (30/60/120/144...), ninguno por encima, y muy por debajo de lo normal de la partida.
    #    Al menos 8 s, o 3 s si está pegado a un tramo ya excluido (p. ej. entre dos cambios de ventana).
    segs, cur = [], []
    for k in keys:
        i = info[k]
        if i["gr"] is not None and i["gr"] < 0.9 and i["n"] >= 3:
            if cur and k - cur[-1] != 1:
                segs.append(cur)
                cur = []
            cur.append(k)
        elif cur:
            segs.append(cur)
            cur = []
    if cur:
        segs.append(cur)
    # Un mismo tramo puede mezclar topes (p. ej. 30 FPS con la ventana sin foco y 120 en el menú): se prueba cada tope
    # de menor a mayor, sobre las partes del tramo que no lo superan.
    for sg in segs:
        for c in MENU_CAPS:
            if c >= 0.75 * normal_fps:
                break
            tol = max(2, 0.03 * c)
            runs_c, cur_c = [], []
            for k in sg:
                if info[k]["n"] <= c + tol:
                    cur_c.append(k)
                elif cur_c:
                    runs_c.append(cur_c)
                    cur_c = []
            if cur_c:
                runs_c.append(cur_c)
            for r in runs_c:
                todo = [k for k in r if k not in lab]
                if not todo:
                    continue
                hits = sum(1 for k in todo if _near(info[k]["n"], c))
                glued = any(lab.get(x) in ("segundo_plano", "carga") for x in (r[0] - 1, r[-1] + 1))
                if hits >= 0.6 * len(todo) and len(r) >= (3 if glued else 8):
                    for k in todo:
                        lab[k] = "carga"
    # 4) tope de FPS del juego mientras jugás: al menos 10 s seguidos con la misma cantidad de cuadros por segundo
    #    (±2 %), la GPU sin llegar al máximo y en el techo de la partida. Estricto a propósito: una caída real del CPU
    #    nunca queda escondida como "tope".
    keys = sorted(k for k in info if k not in lab)
    runs, cur = [], []

    def _same(n, ref):
        return abs(n - ref) <= max(2, 0.02 * ref)
    for k in keys:
        i = info[k]
        ok = i["gr"] is not None and i["gr"] < 0.85 and i["n"] >= 20
        if ok and cur and k - cur[-1] == 1 and _same(i["n"], max(info[c]["n"] for c in cur)):
            cur.append(k)
        else:
            if len(cur) >= 10:
                runs.append(cur)
            cur = [k] if ok else []
    if len(cur) >= 10:
        runs.append(cur)
    for r in runs:
        if max(info[k]["n"] for k in r) >= 0.9 * normal_fps:
            for k in r:
                lab[k] = "tope"
    # 5) transiciones: segundos casi sin cuadros y con la GPU quieta pegados (±2 s) a un tramo excluido = carga
    changed = True
    while changed:
        changed = False
        for k in keys:
            i = info[k]
            if k not in lab and i["n"] < 0.25 * normal_fps and i["gr"] is not None and i["gr"] < 0.3 and \
                    any(lab.get(k + dk) in ("segundo_plano", "carga") for dk in (-2, -1, 1, 2)):
                lab[k] = "carga"
                changed = True
    for k in keys:
        i = info[k]
        if k not in lab and i["gr"] is not None and i["gr"] < 0.15 and i["cv"] < 0.06 and i["n"] < 0.5 * normal_fps:
            lab[k] = "carga"            # tope fijo con la GPU casi quieta y muy por debajo de lo normal
        lab.setdefault(k, "juego")
    # transiciones: el segundo anterior y el posterior a un tramo excluido también quedan afuera
    excl = {k: v for k, v in lab.items() if v in ("segundo_plano", "carga")}
    for k, v in excl.items():
        for n in (k - 1, k + 1):
            if lab.get(n) in ("juego", "tope"):
                lab[n] = v
    # huecos de 1-2 s entre dos tramos excluidos también quedan afuera (no alcanza para jugar)
    ex = sorted(k for k, v in lab.items() if v in ("segundo_plano", "carga"))
    for a, b in zip(ex, ex[1:]):
        if 1 < b - a <= 3:
            for k in range(a + 1, b):
                if lab.get(k) in ("juego", "tope"):
                    lab[k] = lab[a]
    return lab


def _ranges(keys_labels):
    out = []
    for k, v in sorted(keys_labels):
        if out and out[-1][2] == v and k - out[-1][1] <= 1:
            out[-1][1] = k
        else:
            out.append([k, k, v])
    return out


def analyze_fps(frames, series=None, target=165, game=None, per_app=None, note="", display=None, overlay=None):
    """Estadísticas de FPS, caídas con hora y causa probable, y tirones. Lógica pura.
    Solo se cuenta el tiempo de partida: se excluye el juego en segundo plano y las pantallas de carga o menús."""
    if not target:
        target = (display or {}).get("hz") or 60     # sin objetivo: la pantalla donde se jugó (o 60)
    res = {"game": game, "per_app": dict(per_app or {}), "note": note, "target": target, "frames": len(frames),
           "display": display,
           "metodo": ANALYSIS_METHOD}
    if len(frames) < 50:
        res["error"] = "Muy pocos cuadros registrados (%d) para analizar." % len(frames)
        res["error_kind"] = "short"
        return res
    res["duration"] = frames[-1][0] - frames[0][0]
    gen = sum(1 for f in frames if len(f) > 8 and f[8])
    if gen and gen < len(frames):
        # Con generación de cuadros, los FPS que se ven incluyen cuadros inventados. Todo el análisis (causa, caídas,
        # tirones) se hace con los cuadros reales del juego y su tiempo real entre uno y otro.
        res["gen_frames"] = gen
        gen_ratio = len(frames) / float(len(frames) - gen)
        app, prev_t = [], None
        for f in frames:
            if len(f) > 8 and f[8]:
                continue
            ft = (f[0] - prev_t) * 1000.0 if prev_t is not None else f[1]
            prev_t = f[0]
            if ft > 0:
                app.append((f[0], ft) + tuple(f[2:]))
        frames = app
        if len(frames) < 50:
            res["error"] = "Muy pocos cuadros reales del juego para analizar (el resto eran cuadros generados)."
            res["error_kind"] = "short"
            return res
    lab = classify_seconds(frames, overlay)
    out_secs = {k: v for k, v in lab.items() if v in ("segundo_plano", "carga")}
    res["out_secs"] = {r: sum(1 for v in out_secs.values() if v == r) for r in OUT_REASON_TXT}
    res["out_ranges"] = _ranges(out_secs.items())
    all_secs = {}
    for f in frames:
        all_secs[int(f[0])] = all_secs.get(int(f[0]), 0) + 1
    play_all = [f for f in frames if lab.get(int(f[0])) in ("juego", "tope")]
    if len(play_all) < 50:
        res["error"] = ("Casi toda la captura fue fuera de la partida (juego en segundo plano o pantallas de carga). "
                        "Repetí la medición jugando con el juego en primer plano.")
        res["error_kind"] = "short"
        return res
    frames = play_all
    res["frames_play"] = len(frames)
    res["play_duration"] = sum(f[1] for f in frames) / 1000.0
    fts = sorted(f[1] for f in frames)
    res["avg_fps"] = len(frames) / res["play_duration"]
    if res.get("gen_frames"):
        res["shown_fps"] = res["avg_fps"] * gen_ratio     # lo que se ve en pantalla, contando los generados
    med_ft = statistics.median(fts)
    res["median_fps"] = 1000.0 / med_ft
    res["low1_fps"] = 1000.0 / _pct(fts, 99)
    res["low01_fps"] = 1000.0 / _pct(fts, 99.9)
    cls = []
    for f in frames:
        c = classify_frame(f[1], f[2], f[3])
        if lab.get(int(f[0])) == "tope" and c in ("cpu", "nogpu", "otro"):
            c = "tope"      # el CPU 'ocupado' es la espera del limitador del juego, no falta de CPU
        cls.append(c)
    known = [c for c in cls if c != "?"]
    res["gpu_data"] = bool(known)
    if known:
        res["share"] = {k: 100.0 * known.count(k) / len(known) for k in ("gpu", "cpu", "otro", "nogpu", "tope")}
    # por segundo
    secs = {}
    slow_ft = 1.15 * med_ft
    for f, c in zip(frames, cls):
        b = secs.setdefault(int(f[0]), {"n": 0, "cls": {}, "slow": {}})
        b["n"] += 1
        b["cls"][c] = b["cls"].get(c, 0) + 1
        if f[1] > slow_ft:
            b["slow"][c] = b["slow"].get(c, 0) + 1
    keys = [k for k in sorted(secs)[1:-1] if lab.get(k - 1) in ("juego", "tope") and lab.get(k + 1) in ("juego", "tope")]
    if len(keys) < 5:
        res["error"] = "La captura fue demasiado corta para analizar caídas."
        res["error_kind"] = "short"
        return res
    fps_s = [secs[k]["n"] for k in keys]
    med_s = statistics.median(fps_s)
    # Si el juego pasó la mayor parte del tiempo en su propio tope y ese tope está por debajo del objetivo,
    # el objetivo pasa a ser ese tope: compararlo con 165 en un juego trabado en 60 no dice nada útil.
    if (res.get("share") or {}).get("tope", 0) >= 50:
        cap = statistics.mode(secs[k]["n"] for k in keys if lab.get(k) == "tope") if any(
            lab.get(k) == "tope" for k in keys) else None
        if cap and cap < target * 0.97:
            res["target_user"], res["target_is_cap"] = target, True
            res["target"] = target = cap
    # Tope que funciona como techo aunque el CPU o la GPU limiten parte del tiempo (p. ej. 160 en una pantalla
    # de 165 Hz): muchos segundos pegados a un mismo valor y casi ninguno por encima.
    if not res.get("target_is_cap") and (res.get("share") or {}).get("tope", 0) >= 5 and len(fps_s) >= 30:
        ceil_v = sorted(fps_s)[int(len(fps_s) * 0.98)]
        near = sum(1 for x in fps_s if ceil_v * 0.98 <= x <= ceil_v * 1.01)
        above = sum(1 for x in fps_s if x > ceil_v * 1.03)
        if ceil_v < target * 0.97 and near >= 0.25 * len(fps_s) and above <= 0.01 * len(fps_s):
            res["target_user"], res["target_is_cap"] = target, True
            res["target"] = target = ceil_v
    # Un objetivo más alto que la frecuencia de la pantalla donde se jugó no se puede ver: se usa la pantalla.
    hz = (display or {}).get("hz")
    if hz and not res.get("target_is_cap") and target > hz * 1.03:
        res["target_user"], res["target_is_screen"] = target, True
        res["target"] = target = hz
    res["below_target_pct"] = 100.0 * sum(1 for x in fps_s if x < target * 0.97) / len(fps_s)
    res["play_secs"] = len(fps_s)
    thr = 0.85 * med_s
    # sensores por segundo
    sens = {}
    for _t, m in (series or []):
        w = m.get("_wall")
        if w is not None:
            sens.setdefault(int(w), m)

    def sens_avg(a, b, key):
        vals = [sens[k][key] for k in range(a, b + 1) if k in sens and sens[k].get(key) is not None]
        return sum(vals) / len(vals) if vals else None
    events = []
    cur = None
    for k, n in zip(keys, fps_s):
        if n < thr:
            if cur and k - cur["end"] <= 2:
                cur["end"] = k
                cur["fps"].append(n)
            else:
                cur = {"start": k, "end": k, "fps": [n]}
                events.append(cur)
    out = []
    for e in events:
        c, cs = {}, {}
        for k in range(e["start"], e["end"] + 1):
            b = secs.get(k, {"cls": {}, "slow": {}})
            for kk, vv in b["cls"].items():
                c[kk] = c.get(kk, 0) + vv
            for kk, vv in b["slow"].items():
                cs[kk] = cs.get(kk, 0) + vv
        # la causa se decide con los cuadros lentos de la caída; si no hay, con todos
        kc = {k: v for k, v in cs.items() if k != "?"} or {k: v for k, v in c.items() if k != "?"}
        tot = sum(kc.values())
        dom = max(kc, key=kc.get) if tot else "?"
        out.append({"start": e["start"], "end": e["end"], "min_fps": min(e["fps"]),
                    "avg_fps": sum(e["fps"]) / len(e["fps"]), "cause": dom,
                    "cause_pct": (100.0 * kc[dom] / tot) if tot else None,
                    "gpu_load": sens_avg(e["start"], e["end"], "gpu_load"),
                    "cpu_max": sens_avg(e["start"], e["end"], "cpu_max"),
                    "cpu_temp": sens_avg(e["start"], e["end"], "cpu_temp")})
    out.sort(key=lambda e: e["min_fps"])
    res["events"] = out
    res["median_sec_fps"] = med_s
    allk = sorted(all_secs)[1:-1]
    res["per_sec"] = [[k, all_secs[k]] for k in allk]
    if overlay and allk:                 # cuánto de la medición estuvo visible el indicador de este programa
        ov = set()
        for a, b in overlay:
            ov.update(range(int(a), int(b if b is not None else allk[-1]) + 1))
        res["hud_cover_pct"] = 100.0 * sum(1 for k in allk if k in ov) / len(allk)
    res["sens_sec"] = {k: [sens[k].get("cpu_max"), sens[k].get("gpu_load"), sens[k].get("cpu_temp"), sens[k].get("gpu_temp")]
                       for k in allk if k in sens}
    # fluidez (consistencia del tiempo entre cuadros)
    mean_ft = sum(f[1] for f in frames) / len(frames)
    res["ft_std"] = (sum((f[1] - mean_ft) ** 2 for f in frames) / len(frames)) ** 0.5
    res["median_ft"] = med_ft
    res["var_pct"] = 100.0 * sum(1 for f in frames if f[1] > 1.5 * med_ft) / len(frames)
    # modo de presentación, VSync, tearing y latencia (si PresentMon los informa)
    modes = {}
    for f in frames:
        if len(f) > 4 and f[4]:
            modes[f[4]] = modes.get(f[4], 0) + 1
    if modes:
        mm = max(modes, key=modes.get)
        res["present_mode"] = (mm, 100.0 * modes[mm] / sum(modes.values()))
    syn = [f[5] for f in frames if len(f) > 5 and f[5] is not None]
    if syn:
        res["vsync_pct"] = 100.0 * sum(1 for x in syn if x > 0) / len(syn)
    tea = [f[6] for f in frames if len(f) > 6 and f[6] is not None]
    if tea:
        res["tearing_pct"] = 100.0 * sum(1 for x in tea if x > 0) / len(tea)
    lat = sorted(f[7] for f in frames if len(f) > 7 and f[7] is not None and f[7] > 0)
    if lat:
        res["latency_med"] = statistics.median(lat)
        res["latency_p95"] = _pct(lat, 95)
    # tirones: un cuadro 2,5 veces más largo que los ~120 anteriores y de más de 20 ms
    # (relativo a lo que venía pasando: así un tope de 30 FPS no cuenta como 30 tirones por segundo)
    spikes = []
    win = []
    last_t = None
    for f, c in zip(frames, cls):
        if last_t is not None and f[0] - last_t > 1.0:
            win = []                    # hubo un tramo excluido en el medio: se empieza de nuevo
        near_out = any((int(f[0]) + dk) in out_secs for dk in (-2, -1, 0, 1, 2))
        if len(win) >= 60 and not near_out:     # junto a una carga o un cambio de ventana no se cuenta
            m = statistics.median(win)
            if f[1] > max(2.5 * m, 20.0):
                spikes.append((f[0], f[1], c, f[2], f[3]))      # + tiempo del juego (CPU) y de la GPU en ese cuadro
        win.append(f[1])
        if len(win) > 120:
            win.pop(0)
        last_t = f[0]
    res["spike_thr"] = 20.0
    res["spikes"] = sorted(spikes, key=lambda x: -x[1])
    # "primeros 2 minutos" = primeros 2 minutos de juego real (sin contar lo excluido)
    cum, t_2min = 0.0, None
    for f in frames:
        cum += f[1]
        if cum >= 120000.0:
            t_2min = f[0]
            break
    res["spikes_first2"] = sum(1 for x in spikes if t_2min is None or x[0] < t_2min)
    play_min = res["play_duration"] / 60.0
    after_min = max(0.5, play_min - 2.0)
    res["spike_rate"] = len(spikes) / max(play_min, 0.5)
    # Episodios: cuadros lentos a menos de 3 s uno del otro son UNA traba (una sola traba larga deja varios cuadros
    # lentos seguidos). "Se nota" = el peor cuadro del episodio dura 50 ms o más; los saltitos menores casi no se ven.
    # Si los cuadros lentos no paran por un minuto o más, no es "una traba": es un tramo inestable. Se guarda aparte
    # (cuánto duró y qué parte de los cuadros salió lenta) y adentro cada tirón que se nota cuenta como traba propia.
    eps, tramos = [], []
    for e_ in group_spikes(spikes, 3.0):
        if e_["end"] - e_["start"] < TRAMO_MIN_S:
            eps.append(e_)
            continue
        fr_ = sum(secs[k]["n"] for k in range(int(e_["start"]), int(e_["end"]) + 1) if k in secs)
        tramos.append({"start": e_["start"], "end": e_["end"], "n": e_["n"], "frames": fr_, "worst": e_["worst"],
                       "worst_t": e_["worst_t"],
                       "notable_n": sum(1 for x in spikes if e_["start"] <= x[0] <= e_["end"] and x[1] >= SPIKE_NOTABLE_MS)})
        for s_ in group_spikes([x for x in spikes if e_["start"] <= x[0] <= e_["end"]], TRAMO_JOIN_S):
            if s_["worst"] < SPIKE_NOTABLE_MS:
                continue        # los saltitos de adentro quedan dentro del tramo; no se listan uno por uno
            s_["in_tramo"] = True
            eps.append(s_)
    eps.sort(key=lambda e_: e_["start"])
    res["spike_tramos"] = tramos
    for e_ in eps:
        e_["notable"] = e_["worst"] >= SPIKE_NOTABLE_MS
        e_["who"], e_["who_txt"] = spike_who(e_)
    res["spike_pattern"] = spike_pattern(eps)
    res["spike_episodes"] = eps
    first_eps = [e_ for e_ in eps if t_2min is None or e_["start"] < t_2min]
    res["episodes_first2"] = len(first_eps)
    res["notable_episodes"] = sum(1 for e_ in eps if e_["notable"])
    res["spike_rate_after"] = sum(1 for e_ in eps if e_["notable"] and e_ not in first_eps) / after_min
    spike_secs = {int(x[0]) for x in spikes}
    for e in out:
        # Cuadros que faltaron en la caída vs. cuadros "perdidos" por los tirones de esos segundos: si los tirones
        # explican la mitad o más, la caída es un tirón (dure lo que dure), no falta de potencia.
        missing = sum(max(0, med_s - secs[k]["n"]) for k in range(e["start"], e["end"] + 1) if k in secs)
        lost = sum((x[1] - med_ft) / med_ft for x in spikes if e["start"] <= x[0] < e["end"] + 2)
        short = e["end"] - e["start"] <= 1 and any(k in spike_secs for k in range(e["start"], e["end"] + 2))
        if short or (missing > 0 and lost >= 0.5 * missing):
            e["cause"], e["cause_pct"] = "tiron", None
    ev_c = {}
    for e in out:
        ev_c[e["cause"]] = ev_c.get(e["cause"], 0) + 1
    res["event_causes"] = ev_c
    return res


def group_spikes(spikes, gap_s):
    """Junta cuadros lentos a menos de gap_s segundos uno del otro en trabas (episodios)."""
    eps = []
    for x in sorted(spikes):
        if eps and x[0] - eps[-1]["end"] <= gap_s:
            e_ = eps[-1]
            e_["end"], e_["n"] = x[0], e_["n"] + 1
            if x[1] > e_["worst"]:
                e_["worst"], e_["worst_t"], e_["cause"] = x[1], x[0], x[2]
                e_["w_cpu"], e_["w_gpu"] = (x[3], x[4]) if len(x) > 4 else (None, None)
        else:
            eps.append({"start": x[0], "end": x[0], "n": 1, "worst": x[1], "worst_t": x[0], "cause": x[2],
                        "w_cpu": x[3] if len(x) > 4 else None, "w_gpu": x[4] if len(x) > 4 else None})
    return eps


def tramo_txt(t_):
    """'17:10:33–17:40:12 (29 min 39 s): 1 de cada 25 cuadros salió lento, 87 tirones que se notan; peor 193 ms'."""
    share = t_["n"] / t_["frames"] if t_.get("frames") else 0
    return "%s–%s (%s): %s cuadros salió lento, %d tirones que se notan; el peor, %.0f ms" % (
        _hms(t_["start"]), _hms(t_["end"]), fmt_dur(t_["end"] - t_["start"]),
        ("1 de cada %d" % max(1, round(1 / share))) if share > 0 else "algún", t_.get("notable_n", 0), t_["worst"])


def spike_who(e_):
    """Quién demoró el peor cuadro de una traba, con los tiempos que da PresentMon para ese cuadro:
    'juego' (el juego tardó en preparar el cuadro y la placa de video estaba libre), 'gpu' (la placa de video tardó)
    u 'otro' (el cuadro se demoró fuera del juego: Windows, el driver o la presentación). (None, '') sin datos."""
    ft, cb, gb = e_.get("worst"), e_.get("w_cpu"), e_.get("w_gpu")
    if not ft or cb is None or gb is None:
        return None, ""
    if gb >= 0.6 * ft and gb >= cb * 0.8:
        return "gpu", "la placa de video tardó %.0f ms en dibujar el cuadro" % gb
    if cb >= 0.7 * ft:
        return "juego", "el juego tardó %.0f ms en preparar el cuadro; la placa de video estaba libre (%.0f ms de trabajo)" % (
            cb, gb)
    return "otro", "el cuadro se demoró fuera del juego (Windows, el driver o la pantalla): juego %.0f ms, video %.0f ms" % (
        cb, gb)


def spike_pattern(eps, gap_s=12.0):
    """Cómo se reparten las trabas que se notan en el tiempo: 'ritmo' (cada X segundos, parejo: algo programado),
    'rachas' (varias juntas y después minutos sin ninguna: momentos del juego) o 'sueltas'. None si son pocas."""
    ts = sorted(e_["start"] for e_ in eps if e_.get("notable"))
    if len(ts) < 5:
        return None
    iv = [b - a for a, b in zip(ts, ts[1:])]
    mean = sum(iv) / len(iv)
    cv = statistics.pstdev(iv) / mean if mean > 0 else 1.0
    if cv < 0.3:
        return {"kind": "ritmo", "every": mean, "n": len(ts)}
    groups = [[ts[0]]]
    for t in ts[1:]:
        if t - groups[-1][-1] <= gap_s:
            groups[-1].append(t)
        else:
            groups.append([t])
    big = max(groups, key=len)
    in_groups = sum(len(g) for g in groups if len(g) >= 2)
    calm = max([b[0] - a[-1] for a, b in zip(groups, groups[1:])] or [0])
    if len(big) >= 3 and in_groups >= 0.6 * len(ts):
        return {"kind": "rachas", "groups": sum(1 for g in groups if len(g) >= 2), "big_n": len(big),
                "big_s": big[-1] - big[0], "calm_s": calm, "n": len(ts)}
    return {"kind": "sueltas", "n": len(ts), "calm_s": calm}


def spike_summary(fp):
    """Frase con quién causó las trabas que se notan y cómo se reparten (para el informe y los consejos)."""
    eps = [e_ for e_ in (fp.get("spike_episodes") or []) if e_.get("notable")]
    if not eps:
        return "", None
    who = {}
    for e_ in eps:
        if e_.get("who"):
            who[e_["who"]] = who.get(e_["who"], 0) + 1
    parts = []
    main = max(who, key=who.get) if who else None
    if main == "juego":
        parts.append("en %d de %d el juego tardó en preparar el cuadro con la placa de video libre" % (who[main], len(eps)))
    elif main == "gpu":
        parts.append("en %d de %d la placa de video tardó en dibujar" % (who[main], len(eps)))
    elif main == "otro":
        parts.append("en %d de %d el cuadro se demoró fuera del juego (Windows, el driver o la pantalla)" % (who[main], len(eps)))
    pt = fp.get("spike_pattern")
    if pt and pt["kind"] == "ritmo":
        parts.append("llegan con ritmo fijo, cada %.0f s más o menos: eso apunta a algo que se repite (un programa de "
                     "fondo, un sensor que se lee cada tanto o el propio juego)" % pt["every"])
    elif pt and pt["kind"] == "rachas":
        parts.append("llegan en rachas (%d rachas; la más larga, %d trabas en %s) y entre rachas pasan hasta %s sin "
                     "ninguna: suele coincidir con momentos del juego (repeticiones, escenas, cambios de escenario)" % (
                         pt["groups"], pt["big_n"], fmt_dur(pt["big_s"]), fmt_dur(pt["calm_s"])))
    elif pt:
        parts.append("llegan sueltas o de a pocas, sin ritmo fijo (no parece un programa que se repite cada tanto)")
    return "; ".join(parts), main


CAUSE_TXT = {"gpu": "GPU al límite", "cpu": "CPU (no prepara los cuadros a tiempo)",
             "tope": "tope de FPS del juego (el juego se limita a sí mismo)",
             "tiron": "un tirón (un cuadro trabado bajó ese segundo)",
             "nogpu": "no es la GPU (probablemente CPU o tope de FPS)",
             "otro": "ni CPU ni GPU al máximo (tope de FPS, sincronía, carga del juego o del sistema)", "?": "sin datos"}


def out_summary(fp):
    """Texto corto del tiempo excluido, p. ej. '2 min 26 s fuera de la partida (segundo plano 1 min 50 s, carga 36 s)'."""
    os_ = fp.get("out_secs") or {}
    tot = sum(os_.values())
    if not tot:
        return ""
    parts = ["%s %s" % ({"segundo_plano": "segundo plano", "carga": "carga/menú"}[k], fmt_dur(v)) for k, v in os_.items() if v]
    return "%s fuera de la partida (%s), no se cuenta" % (fmt_dur(tot), ", ".join(parts))


DISK_SLOW_MS = 15.0      # una lectura que tarda 15 ms o más es lenta para un SSD (un NVMe sano tarda ~0,1-2 ms)
PAGING_HIGH = 200.0      # páginas leídas del disco por segundo (ojo: incluye archivos del juego, no solo paginación)
RAM_LOW_PCT, RAM_LOW_MB = 15.0, 2560   # "RAM justa" solo si además queda menos de 15 % o menos de 2,5 GB libres
CTX_TXT = {"disco": "el disco tardó en leer", "ram": "la RAM estaba justa (Windows sacaba memoria al disco)",
           "vram": "la memoria de video estaba llena", "carga": "el juego cargaba datos (el disco respondió bien)",
           "nada": "disco y memoria tranquilos (típico de sombreadores o del propio juego)"}


def _pct(vals, q):
    v = sorted(x for x in vals if x is not None)
    if not v:
        return None
    return v[min(len(v) - 1, int(round(q / 100.0 * (len(v) - 1))))]


def analyze_system_play(fp, meta):
    """Memoria, memoria de video y disco del juego durante la partida (sin lo excluido), y qué pasaba en cada traba.
    meta: lo guardado por la captura (sys, game_mem, game_paths, vram_total_mb). Lógica pura."""
    rows = (meta or {}).get("sys") or []
    if not rows or fp.get("error"):
        return
    out = set()
    for a, b, _r in fp.get("out_ranges") or []:
        out.update(range(a, b + 1))
    play = {k for k, _n in (fp.get("per_sec") or [])} - out
    rows = [r for r in rows if int(r[0]) in play]
    if len(rows) < 10:
        return
    game = fp.get("game") or ""
    path = ((meta.get("game_paths") or {}).get(game) or "")
    letter = path[:2].upper() if len(path) > 1 and path[1] == ":" else None
    names = set()
    for r in rows:
        names.update((r[7] or {}).keys())
    disk = None
    if letter:
        disk = next((n for n in sorted(names) if letter in n.upper()), None)
    if disk is None and names:          # sin ruta: el disco que más leyó
        disk = max(names, key=lambda n: sum(((r[7] or {}).get(n) or [0])[0] or 0 for r in rows))
    sp = {"rows": len(rows), "disk": disk, "disk_letter": letter}
    used = [r[1] for r in rows if r[1] is not None]
    if used and rows[0][2]:
        tot = max(r[2] for r in rows if r[2])
        sp.update(ram_total_mb=tot, ram_used_max_mb=max(used), ram_used_avg_mb=sum(used) / len(used),
                  ram_pct_max=100.0 * max(used) / tot)
    com = [(r[3], r[4]) for r in rows if r[3] and r[4]]
    if com:
        sp["commit_pct_max"] = max(100.0 * a / b for a, b in com)
        # límite de memoria comprometida (RAM + archivo de paginación): si crece, Windows agrandó la paginación sola
        sp["commit_limit_start_mb"], sp["commit_limit_max_mb"] = com[0][1], max(b for a, b in com)
    def _ram_low(r):
        return bool(r[1] is not None and r[2]) and (r[2] - r[1] < max(RAM_LOW_MB, r[2] * RAM_LOW_PCT / 100.0))
    pg = [r[5] for r in rows if r[5] is not None]
    if pg:
        sp.update(pgr_avg=sum(pg) / len(pg), pgr_p95=_pct(pg, 95), pgr_max=max(pg))
    # "Page Reads/sec" también cuenta al juego leyendo sus archivos: solo es falta de RAM si a la vez queda poca libre
    pg_low = [r[5] for r in rows if r[5] is not None and _ram_low(r)]
    sp["ram_low_secs"] = sum(1 for r in rows if _ram_low(r))
    sp["pgr_lowram_p95"] = _pct(pg_low, 95) if len(pg_low) >= 5 else None
    vr = [r[6] for r in rows if r[6] is not None]
    vtot = meta.get("vram_total_mb")
    if vr:
        sp.update(vram_max_mb=max(vr), vram_avg_mb=sum(vr) / len(vr), vram_total_mb=vtot,
                  vram_start_mb=max(vr[:600]), vram_minutes=len(vr) / 60.0)   # primeros ~10 min
        if vtot:
            sp["vram_pct_max"] = 100.0 * max(vr) / vtot
    gm = [g for g in (meta.get("game_mem") or []) if (g[1] or "").lower() == game.lower()]
    if gm:
        sp.update(game_ws_max_mb=max(g[2] for g in gm), game_priv_max_mb=max(g[3] for g in gm))
        # ¿el juego fue sumando memoria? se compara el promedio del primer cuarto (después de 3 min) con el último
        g2 = [g for g in gm if g[0] - gm[0][0] >= 180 and g[3]]
        if len(g2) >= 40 and g2[-1][0] - g2[0][0] >= 1200:
            q_ = len(g2) // 4
            a_ = sum(g[3] for g in g2[:q_]) / q_
            b_ = sum(g[3] for g in g2[-q_:]) / q_
            sp["game_priv_growth_mb"], sp["game_mem_minutes"] = b_ - a_, (g2[-1][0] - g2[0][0]) / 60.0
    if disk:
        dd = [((r[7] or {}).get(disk) or [None, None, None]) for r in rows]
        rd = [d_[0] for d_ in dd if d_[0] is not None]
        lat = [d_[1] for d_ in dd if d_[1] is not None and d_[0] and d_[0] > 0.05]   # solo segundos con lecturas
        busy = [d_[2] for d_ in dd if d_[2] is not None]
        if rd:
            sp.update(read_avg=sum(rd) / len(rd), read_max=max(rd))
        if lat:
            sp.update(lat_avg=sum(lat) / len(lat), lat_p95=_pct(lat, 95), lat_max=max(lat))
        if busy:
            sp.update(busy_max=max(busy), busy_avg=sum(busy) / len(busy))
    dnum = disk.split()[0] if disk else None
    t0 = (meta.get("disk_temp_start") or {}).get(dnum) if dnum else None
    t1 = (meta.get("disk_temp_end") or {}).get(dnum) if dnum else None
    if t0 or t1:
        sp.update(ssd_temp_start=(t0 or [None])[0], ssd_temp_end=(t1 or [None])[0],
                  ssd_temp_max=(t1 or t0 or [None, None])[1])
    by_sec = {int(r[0]): r for r in rows}
    ctx_count = {}
    for e_ in fp.get("spike_episodes") or []:
        win = [by_sec[k] for k in range(int(e_["start"]) - 1, int(e_["end"]) + 2) if k in by_sec]
        if not win:
            continue
        dsk = [((r[7] or {}).get(disk) or [0, 0, 0]) for r in win] if disk else []
        lat_w = max((d_[1] or 0) for d_ in dsk) if dsk else 0
        rd_w = max((d_[0] or 0) for d_ in dsk) if dsk else 0
        busy_w = max((d_[2] or 0) for d_ in dsk) if dsk else 0
        pg_w = max((r[5] or 0) for r in win)
        low_w = any(_ram_low(r) for r in win)
        vr_w = max((r[6] or 0) for r in win)
        if lat_w >= DISK_SLOW_MS or busy_w >= 90:
            c_, t_ = "disco", "el disco del juego tardó %.0f ms por lectura (leía %.0f MB/s)" % (lat_w, rd_w)
        elif pg_w >= PAGING_HIGH and low_w:
            c_, t_ = "ram", "quedaba poca RAM libre y Windows leía %.0f páginas por segundo del disco" % pg_w
        elif pg_w >= PAGING_HIGH:
            c_, t_ = "carga", "el juego leía sus archivos del disco (%.0f páginas/s, con RAM de sobra) y el disco respondió bien (%.1f ms)" % (
                pg_w, lat_w)
        elif vtot and vr_w >= 0.97 * vtot:
            c_, t_ = "vram", "la memoria de video estaba llena (%.1f de %.1f GB)" % (vr_w / 1024.0, vtot / 1024.0)
        elif rd_w >= 50:
            c_, t_ = "carga", "el juego cargaba datos (%.0f MB/s) y el disco respondió bien (%.1f ms)" % (rd_w, lat_w)
        else:
            c_, t_ = "nada", CTX_TXT["nada"]
        e_["ctx"], e_["ctx_txt"] = c_, t_
        if e_.get("notable"):
            ctx_count[c_] = ctx_count.get(c_, 0) + 1
    sp["ctx_count"] = ctx_count
    fp["sysplay"] = sp
    ms = {}
    for r in (meta.get("sys") or []):
        if r[1] is not None and r[2]:
            ms[int(r[0])] = [round(100.0 * r[1] / r[2], 1),
                             round(100.0 * r[6] / vtot, 1) if (vtot and r[6] is not None) else None]
    fp["mem_sec"] = ms


NET_LAN_P95_MS = 10.0     # el router de tu casa debería responder en 1-3 ms por cable (wifi: algo más)
NET_LOSS_WARN = 1.0       # % de pings perdidos que ya se nota en juegos online
NET_SPIKE_MS = 30.0       # un pico: 30 ms o más por encima de lo normal


def _net_stats(vals):
    sent = len(vals)
    ok = sorted(v for v in vals if v is not None and v >= 0)
    if not sent:
        return None
    st = {"sent": sent, "lost": sent - len(ok), "loss_pct": 100.0 * (sent - len(ok)) / sent}
    if ok:
        st.update(med=statistics.median(ok), p95=_pct(ok, 95), max=ok[-1], min=ok[0])
        seq = [v for v in vals if v is not None and v >= 0]
        st["jitter"] = (sum(abs(a - b) for a, b in zip(seq, seq[1:])) / (len(seq) - 1)) if len(seq) > 1 else 0.0
    return st


def analyze_net_play(fp, net):
    """Ping al router y a internet durante la partida (sin lo excluido): pérdida, ping normal, picos y variación.
    Separa problemas de la red de casa (router) de los del proveedor (internet). Lógica pura."""
    rows = (net or {}).get("rows") or []
    if not rows or fp.get("error"):
        return
    out = set()
    for a, b, _r in fp.get("out_ranges") or []:
        out.update(range(a, b + 1))
    play = {k for k, _n in (fp.get("per_sec") or [])} - out
    rows = [r for r in rows if int(r[0]) in play]
    if len(rows) < 10:
        return
    np_ = {"gw": net.get("gw"), "inet": net.get("inet"), "rows": len(rows)}
    if net.get("gw"):
        np_["gw_st"] = _net_stats([r[1] for r in rows if r[1] is not None])
    np_["inet_st"] = st = _net_stats([r[2] for r in rows])
    # momentos malos de internet: pérdidas o picos, agrupados si están a menos de 3 s
    bad = []
    if st and st.get("med") is not None:
        lim = st["med"] + NET_SPIKE_MS
        for r in rows:
            v = r[2]
            if v is None:
                continue
            if v < 0 or v >= lim:
                g = r[1]
                k = int(r[0])
                if bad and k - bad[-1]["end"] <= 3:
                    e = bad[-1]
                else:
                    e = {"start": k, "end": k, "lost": 0, "worst": 0.0, "gw_bad": False}
                    bad.append(e)
                e["end"] = k
                if v < 0:
                    e["lost"] += 1
                else:
                    e["worst"] = max(e["worst"], v)
                if g is not None and (g < 0 or g >= NET_LAN_P95_MS * 2):
                    e["gw_bad"] = True
    np_["bad"] = bad
    np_["bad_lan"] = sum(1 for e in bad if e["gw_bad"])
    fp["netplay"] = np_
    fp["net_sec"] = {int(r[0]): [r[1], r[2]] for r in rows}


def _ms_txt(v, pre=""):
    """Windows mide el ping en ms enteros: 0 significa 'menos de 1 ms'."""
    return "menos de 1 ms" if not v or v < 1 else "%s%.0f ms" % (pre, v)


# ---------------------------------------------------------------- CoreCycler (Curve Optimizer por núcleo)
# Formato tomado del código de CoreCycler (github.com/sp00n/corecycler, script-corecycler.ps1): registro UTF-8 en
# <carpeta>\logs\CoreCycler_AAAA-MM-DD_HH-MM-SS[_PROGRAMA_MODO].log con líneas como
#   "HH:MM:SS - Set to Core 3 (CPU 6, 7)" / "Test completed in 0h 06m 00s" / "ERROR: HH:MM:SS" /
#   "ERROR: At Core 3 (CPU 6)" / "ERROR MESSAGE: ..." y, al terminar bien, el resumen
#   "No core has thrown an error" o "The following core(s) has/have thrown an error:".
CC_SET = re.compile(r"(\d{1,2}):(\d{2}):(\d{2}) - Set to Core (\d+)")
CC_ERR_TIME = re.compile(r"^ERROR: (\d{1,2}):(\d{2}):(\d{2})\s*$")
CC_ERR_AT = re.compile(r"^ERROR: At Core (\d+)")
CC_ERR_MSG = re.compile(r"^ERROR MESSAGE: (.+)")
CC_INTRO = {"program": re.compile(r"^Stress test program:[ .]*(.+)$"), "mode": re.compile(r"^Selected test mode:[ .]*(.+)$"),
            "runtime": re.compile(r"^Runtime per core:[ .]*(.+)$")}
CC_SUMMARY = ("No core has thrown an error", "The following core has thrown an error:",
              "The following cores have thrown an error:")
CC_FILE = re.compile(r"CoreCycler_(\d{4})-(\d{2})-(\d{2})_(\d{2})-(\d{2})-(\d{2})")
CC_STILL_RUNNING_S = 180      # si el registro cambió hace menos de esto, CoreCycler probablemente sigue corriendo


def corecycler_logs_dir(folder):
    """Carpeta de registros a partir de lo que eligió el usuario (la de CoreCycler o directamente 'logs')."""
    if not folder:
        return None
    for cand in (os.path.join(folder, "logs"), folder):
        if os.path.isdir(cand):
            try:
                if any(n.startswith("CoreCycler_") and n.endswith(".log") for n in os.listdir(cand)):
                    return cand
            except OSError:
                pass
    return os.path.join(folder, "logs") if os.path.isdir(os.path.join(folder, "logs")) else None


def find_corecycler_dir():
    """Busca CoreCycler en los lugares habituales (Descargas, Escritorio, Documentos, raíz de C: y D:), 2 niveles."""
    home = os.path.expanduser("~")
    roots = [os.path.join(home, n) for n in ("Downloads", "Descargas", "Desktop", "Escritorio", "Documents",
                                              "Documentos")] + [home, "C:\\", "D:\\"]
    seen = set()
    for r in roots:
        if r in seen or not os.path.isdir(r):
            continue
        seen.add(r)
        try:
            lvl1 = [os.path.join(r, n) for n in os.listdir(r) if "corecycler" in n.lower()]
        except OSError:
            continue
        for c in lvl1:
            for d_ in (c, *[os.path.join(c, n) for n in (os.listdir(c) if os.path.isdir(c) else [])
                            if "corecycler" in n.lower()]):
                if os.path.isfile(os.path.join(d_, "script-corecycler.ps1")) or os.path.isdir(os.path.join(d_, "logs")):
                    return d_
    return None


def latest_corecycler_log(folder, days=14):
    """El registro más nuevo de los últimos 'days' días, o None."""
    ld = corecycler_logs_dir(folder)
    if not ld:
        return None
    best, lim = None, time.time() - days * 86400
    try:
        for n in os.listdir(ld):
            if n.startswith("CoreCycler_") and n.endswith(".log"):
                pth = os.path.join(ld, n)
                mt = os.path.getmtime(pth)
                if mt >= lim and (best is None or mt > best[0]):
                    best = (mt, pth)
    except OSError:
        return None
    return best[1] if best else None


def parse_corecycler_log(path, now=None):
    """Resumen de un registro de CoreCycler: núcleos probados, pasadas, errores y si terminó o se cortó."""
    m = CC_FILE.search(os.path.basename(path))
    base = datetime.datetime(*map(int, m.groups())) if m else datetime.datetime.fromtimestamp(os.path.getmtime(path))
    res = {"file": path, "start": base, "cores": {}, "finished": False, "last_core": None, "last_dt": None,
           "program": "", "mode": "", "runtime": "", "whea_warn": 0, "ended": None}
    cur, prev_t, day = None, None, base.date()
    err = None

    def stamp(h, mi, se):
        nonlocal prev_t, day
        t = datetime.time(int(h) % 24, int(mi), int(se))
        if prev_t is not None and t < prev_t and (prev_t.hour - t.hour) >= 12:     # pasó la medianoche
            day += datetime.timedelta(days=1)
        prev_t = t
        return datetime.datetime.combine(day, t)

    def core(n):
        return res["cores"].setdefault(n, {"tests": 0, "ok": 0, "errors": []})
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            ln = raw.strip().lstrip("+").strip()
            if not ln:
                continue
            for k, rx in CC_INTRO.items():
                if not res[k]:
                    mm = rx.match(ln)
                    if mm:
                        res[k] = mm.group(1).strip()
            mm = CC_SET.search(ln)
            if mm:
                cur = int(mm.group(4))
                dt = stamp(*mm.groups()[:3])
                core(cur)["tests"] += 1
                res["last_core"], res["last_dt"] = cur, dt
                continue
            if ln.startswith("Test completed in") and cur is not None:
                core(cur)["ok"] += 1
                continue
            mm = CC_ERR_TIME.match(ln)
            if mm:
                err = {"dt": stamp(*mm.groups()), "msg": "", "whea": False}
                continue
            mm = CC_ERR_AT.match(ln)
            if mm:
                n = int(mm.group(1))
                e = err or {"dt": res["last_dt"], "msg": "", "whea": False}
                e["whea"] = e["whea"] or "APIC ID" in ln
                if e not in core(n)["errors"]:
                    core(n)["errors"].append(e)
                err = e
                continue
            mm = CC_ERR_MSG.match(ln)
            if mm and err is not None:
                err["msg"] = mm.group(1).strip()[:160]
                continue
            if "There seems to have been a WHEA error" in ln:
                res["whea_warn"] += 1
            elif ln in CC_SUMMARY or ln.startswith("Run time:"):
                res["finished"] = True
    mt = os.path.getmtime(path)
    res["ended"] = datetime.datetime.fromtimestamp(mt)
    res["running"] = (not res["finished"]) and ((now or time.time()) - mt) < CC_STILL_RUNNING_S
    return res


def parse_co_values(txt):
    """'-10 -5 -15, -5 -15 -10' -> [-10, -5, -15, -5, -15, -10]. Vacío o inválido -> []."""
    vals = re.findall(r"[-+−]?\d+", (txt or "").replace("−", "-"))
    try:
        out = [int(v.replace("−", "-")) for v in vals]
    except ValueError:
        return []
    return out if all(-60 <= v <= 30 for v in out) else []


def _cc_dur(sec):
    sec = max(0, int(sec))
    return ("%d h %02d min" % (sec // 3600, sec % 3600 // 60)) if sec >= 3600 else "%d min" % max(1, sec // 60)


def corecycler_findings(res, events=None, co_values=None, folder=""):
    """Hallazgos del último CoreCycler: qué núcleo falló y a qué valor subirlo."""
    F = []
    if res is None:
        F.append((INFO, "CoreCycler", "No encontré registros recientes de CoreCycler%s." % (
            " en %s" % folder if folder else ""),
            "Elegí la carpeta de CoreCycler en Opciones avanzadas → Curve Optimizer, o corré una prueba primero."))
        return F
    if "error" in res:
        return [(INFO, "CoreCycler", "No se pudo leer el registro: %s" % res["error"], "")]
    co = co_values or []
    test = " ".join(x for x in (res.get("program"), res.get("mode")) if x) or "la prueba"
    when = res["start"].strftime("%d/%m %H:%M")
    span = ((res["ended"] or res["start"]) - res["start"]).total_seconds()
    bad = {n: c for n, c in sorted(res["cores"].items()) if c["errors"]}
    for n, c in bad.items():
        e0 = c["errors"][0]
        det = "%d error(es) con %s (prueba del %s); el primero a las %s%s%s." % (
            len(c["errors"]), test, when, e0["dt"].strftime("%H:%M") if e0.get("dt") else "?",
            " — " + e0["msg"] if e0.get("msg") else "", " (con error WHEA)" if any(e["whea"] for e in c["errors"]) else "")
        if n < len(co):
            new = min(0, co[n] + (3 if co[n] <= -10 else 2))
            act = ("Subí el Curve Optimizer del Core %d de %d a %d (hacia el cero) y volvé a probar solo ese núcleo. "
                   "En el BIOS el número de núcleo suele coincidir con el de CoreCycler." % (n, co[n], new))
        else:
            act = ("Subí el Curve Optimizer del Core %d entre 3 y 5 puntos hacia el cero (por ejemplo de -15 a -12) y "
                   "volvé a probar ese núcleo. Si cargás tus valores actuales en Opciones avanzadas, te digo el número "
                   "exacto." % n)
        F.append((CRIT, "CoreCycler: error en Core %d" % n, det, act))
    if res.get("running"):
        F.append((INFO, "CoreCycler", "La prueba del %s parece seguir corriendo (Core %s a las %s)." % (
            when, res["last_core"], res["last_dt"].strftime("%H:%M") if res["last_dt"] else "?"),
            "Generá el informe cuando termine o la detengas."))
    elif not res["finished"] and res["last_core"] is not None:
        crash = None
        for e in (events or {}).get("kp41", []) or []:
            try:
                t = datetime.datetime.fromisoformat(str(e.get("t", ""))[:19])
            except ValueError:
                continue
            if res["ended"] - datetime.timedelta(minutes=1) <= t <= res["ended"] + datetime.timedelta(hours=2):
                crash = t
                break
        lc, lt = res["last_core"], res["last_dt"].strftime("%H:%M") if res["last_dt"] else "?"
        if crash:
            F.append((CRIT, "CoreCycler: la PC se reinició probando Core %d" % lc,
                      "El registro se corta a las %s con el Core %d en prueba y Windows anotó un reinicio inesperado "
                      "(%s)." % (lt, lc, crash.strftime("%d/%m %H:%M")),
                      "Ese núcleo es el sospechoso: subilo 3 a 5 puntos hacia el cero y repetí."))
        elif lc not in bad:
            F.append((INFO, "CoreCycler: prueba cortada",
                      "El registro del %s termina sin resumen; el último núcleo en prueba era el Core %d (%s)." % (
                          when, lc, lt),
                      "Si la cerraste vos, ignoralo. Si la PC se colgó en ese momento, ese núcleo es el sospechoso."))
    if res.get("whea_warn") and not bad:
        F.append((WARN, "CoreCycler: aviso WHEA",
                  "CoreCycler vio %d error(es) WHEA durante la prueba." % res["whea_warn"],
                  "No siempre es del núcleo en prueba: revisá la sección WHEA de este informe."))
    if not bad and res["cores"] and not res.get("running"):
        tested = len(res["cores"])
        ok = sum(c["ok"] for c in res["cores"].values())
        F.append((OK if res["finished"] else INFO, "CoreCycler: sin errores",
                  "%d núcleo(s) probados, %d pasadas completas, %s en total (%s%s, prueba del %s)." % (
                      tested, ok, _cc_dur(span), test, (", " + res["runtime"].lower() + " por núcleo")
                      if res.get("runtime") else "", when),
                  "" if span >= 4 * 3600 else "Duró poco para darlo por estable: dejalo varias horas (ideal: toda la "
                  "noche) y probá también otro modo (por ejemplo AVX2 o y-cruncher)."))
    return F


def net_findings(fp):
    np_ = fp.get("netplay")
    F = []
    if not np_:
        return F
    st, gs = np_.get("inet_st") or {}, np_.get("gw_st")
    lan_bad = False
    if gs:
        lan_bad = gs["loss_pct"] >= NET_LOSS_WARN or (gs.get("p95") or 0) >= NET_LAN_P95_MS
        F.append((WARN if lan_bad else OK, "Red de tu casa (PC → router %s)" % np_["gw"],
                  ("Respondió en %s normalmente (95 %% de las veces en %s, peor %.0f ms); perdidos "
                   "%d de %d (%.1f %%).") % (_ms_txt(gs.get("med")), _ms_txt(gs.get("p95"), "menos de "),
                                             gs.get("max") or 0, gs["lost"], gs["sent"], gs["loss_pct"]) if gs.get("med") is not None else
                  "El router no respondió ningún ping (puede tener el ping bloqueado).",
                  "El problema está antes de internet: si usás wifi probá con cable; si ya es cable, cambiá el cable o el "
                  "puerto del router, y revisá que el router no esté al 100 % de CPU." if lan_bad else ""))
    elif np_.get("gw") is None:
        F.append((INFO, "Red de tu casa", "No encontré el router para medirlo; solo se midió hasta internet.", ""))
    if st.get("med") is not None:
        nb = len(np_.get("bad") or [])
        isp = st["loss_pct"] >= NET_LOSS_WARN or nb >= 5 or (st.get("p95", 0) - st["med"]) >= NET_SPIKE_MS
        sev = WARN if isp else (INFO if st["lost"] or nb else OK)
        det = ("Ping %.0f ms normalmente (95 %% de las veces menos de %.0f ms, peor %.0f ms), variación %.1f ms; perdidos "
               "%d de %d (%.1f %%); %d momento(s) con picos o pérdidas.") % (
            st["med"], st["p95"], st["max"], st["jitter"], st["lost"], st["sent"], st["loss_pct"], nb)
        if isp and not lan_bad:
            act = ("Tu red de casa respondió bien, así que es la conexión del proveedor (o la cola/QoS del router si "
                   "estabas usando mucho internet). Guardá este informe: tiene fecha, hora y pérdidas medidas.")
        elif isp:
            act = "Primero resolvé la red de casa (arriba): ese problema también aparece acá."
        else:
            act = ""
        F.append((sev, "Internet durante el juego (ping a %s)" % np_["inet"], det, act))
    elif st:
        F.append((WARN, "Internet durante el juego", "No respondió ningún ping a %s (%d enviados)." % (np_["inet"], st["sent"]),
                  "Puede que la red o un firewall bloquee el ping; si el juego andaba, no es necesariamente un corte."))
    bad = sorted(np_.get("bad") or [], key=lambda e: (-e["lost"], -e["worst"]))[:5]
    if bad:
        F.append((INFO, "Peores momentos de la red",
                  "; ".join("%s%s: %s%s" % (_hms(e["start"]), ("–" + _hms(e["end"])) if e["end"] > e["start"] else "",
                                            ", ".join(x for x in (("%d perdido(s)" % e["lost"]) if e["lost"] else "",
                                                                  ("pico %.0f ms" % e["worst"]) if e["worst"] else "") if x),
                                            " (también el router)" if e["gw_bad"] else "") for e in bad) + ".", ""))
    return F


def sysplay_findings(fp):
    sp = fp.get("sysplay")
    F = []
    if not sp:
        return F
    gb = lambda mb: mb / 1024.0
    if sp.get("ram_total_mb"):
        pct = sp["ram_pct_max"]
        free = gb(sp["ram_total_mb"] - sp["ram_used_max_mb"])
        sev = WARN if pct >= 90 or free < 1.5 else OK
        F.append((sev, "Memoria RAM durante el juego",
                  "Usada hasta %.1f de %.1f GB (%.0f %%); libre como mínimo %.1f GB.%s" % (
                      gb(sp["ram_used_max_mb"]), gb(sp["ram_total_mb"]), pct, free,
                      (" El juego usó hasta %.1f GB." % gb(sp["game_ws_max_mb"])) if sp.get("game_ws_max_mb") else ""),
                  "Se llenó: cerrá navegador, Discord y otros programas mientras jugás." if sev == WARN else ""))
    if sp.get("commit_pct_max") is not None and sp["commit_pct_max"] >= 95:
        l0, l1 = sp.get("commit_limit_start_mb"), sp.get("commit_limit_max_mb")
        grew = bool(l0 and l1 and l1 > l0 * 1.02)
        if grew:
            F.append((INFO, "Memoria comprometida",
                      "Llegó al %.0f %% del límite de Windows (RAM + archivo de paginación), y Windows agrandó la paginación "
                      "sola (de %.0f a %.0f GB) para no quedarse sin lugar." % (sp["commit_pct_max"], gb(l0), gb(l1)),
                      "Está bien así. Si algún juego se cierra con 'memoria insuficiente', dejá unos 20 GB libres en C:."))
        else:
            F.append((WARN, "Memoria comprometida",
                      "Llegó al %.0f %% del límite de Windows (RAM + archivo de paginación) y el límite no creció: si llega "
                      "al 100 %%, el juego u otro programa se cierra con 'memoria insuficiente'." % sp["commit_pct_max"],
                      "Windows → 'Ajustar la apariencia y rendimiento de Windows' → Opciones avanzadas → Memoria virtual → "
                      "Cambiar → tildá 'Administrar automáticamente el tamaño del archivo de paginación' y reiniciá."))
    if sp.get("game_priv_growth_mb") is not None and sp["game_priv_growth_mb"] >= 3072 and \
            sp["game_priv_growth_mb"] >= 0.10 * (sp.get("game_priv_max_mb") or 1):
        F.append((INFO, "El juego fue sumando memoria",
                  "Reservó %.1f GB más al final que al principio de la partida (en %.0f minutos)." % (
                      gb(sp["game_priv_growth_mb"]), sp["game_mem_minutes"]),
                  "Puede ser que guarde lo que vas cargando o que pierda memoria por un error propio: en sesiones largas, "
                  "si se pone lento, reinicialo y fijate si hay una versión nueva."))
    if sp.get("vram_max_mb"):
        if sp.get("vram_total_mb"):
            sev = WARN if sp["vram_pct_max"] >= 95 else OK
            vs_ = sp.get("vram_start_mb")
            grew = (sev == WARN and vs_ and vs_ < 0.75 * sp["vram_total_mb"] and (sp.get("vram_minutes") or 0) >= 60)
            if grew:          # arrancó con margen y se fue llenando con las horas
                F.append((sev, "Memoria de video durante el juego",
                          "Se fue llenando con las horas: empezó en %.1f GB y llegó a %.1f de %.1f GB (%.0f %%) en %s." % (
                              gb(vs_), gb(sp["vram_max_mb"]), gb(sp["vram_total_mb"]), sp["vram_pct_max"],
                              fmt_dur(sp["vram_minutes"] * 60)),
                          "En sesiones largas, cerrá y abrí el juego cada 1 o 2 horas (eso la vacía). Bajar la calidad de "
                          "texturas un nivel deja margen para que no se llene."))
            else:
                F.append((sev, "Memoria de video durante el juego", "Usada hasta %.1f de %.1f GB (%.0f %%)." % (
                    gb(sp["vram_max_mb"]), gb(sp["vram_total_mb"]), sp["vram_pct_max"]),
                    "Se llenó: bajá la calidad de texturas o la resolución." if sev == WARN else ""))
        else:
            F.append((INFO, "Memoria de video durante el juego", "Usada hasta %.1f GB." % gb(sp["vram_max_mb"]), ""))
    if sp.get("pgr_lowram_p95") is not None and sp["pgr_lowram_p95"] >= PAGING_HIGH:
        F.append((WARN, "Paginación (falta de RAM)",
                  "Con poca RAM libre, Windows sacaba memoria al disco (%.0f páginas/s en los peores momentos)." %
                  sp["pgr_lowram_p95"],
                  "La RAM se queda corta para lo que tenés abierto: cerrá programas o considerá más RAM."))
    if sp.get("disk"):
        where = ("disco %s" % sp["disk_letter"]) if sp.get("disk_letter") else ("disco %s" % sp["disk"])
        if sp.get("lat_avg") is not None:
            n_slow = (sp.get("ctx_count") or {}).get("disco", 0)
            slow = sp["lat_p95"] >= DISK_SLOW_MS or n_slow > 0
            F.append((WARN if slow else OK, "Disco del juego (%s)" % where,
                      "Leyó %.0f MB/s en promedio (pico %.0f MB/s). Cada lectura tardó %.1f ms en promedio y hasta %.0f ms en "
                      "el peor segundo; ocupado hasta %.0f %%.%s" % (
                          sp.get("read_avg", 0), sp.get("read_max", 0), sp["lat_avg"], sp.get("lat_max") or 0,
                          sp.get("busy_max") or 0,
                          (" Coincidió con %d traba(s) que se notan." % n_slow) if n_slow else ""),
                      "Lecturas lentas para un SSD: revisá su salud y temperatura, que no esté casi lleno, y si el juego está "
                      "en un disco rígido, movelo a un SSD." if slow else ""))
        else:
            F.append((INFO, "Disco del juego (%s)" % where, "Casi no leyó datos durante la partida.", ""))
    if sp.get("ssd_temp_end") or sp.get("ssd_temp_start"):
        lim = sp.get("ssd_temp_max") or 70
        hot = max(x for x in (sp.get("ssd_temp_start"), sp.get("ssd_temp_end")) if x) >= lim - 5
        F.append((WARN if hot else OK, "Temperatura del disco del juego",
                  "%s al empezar → %s al terminar%s." % (
                      ("%d °C" % sp["ssd_temp_start"]) if sp.get("ssd_temp_start") else "—",
                      ("%d °C" % sp["ssd_temp_end"]) if sp.get("ssd_temp_end") else "—",
                      (" (el disco informa un máximo de operación de %d °C)" % sp["ssd_temp_max"])
                      if sp.get("ssd_temp_max") else ""),
                  "Cerca del límite: el SSD puede bajar su velocidad para enfriarse. Revisá que tenga disipador y flujo de "
                  "aire." if hot else ""))
    cc = sp.get("ctx_count") or {}
    if cc:
        F.append((INFO, "Qué pasaba en las trabas que se notan",
                  "; ".join("%s: %d" % (CTX_TXT.get(k, k), v) for k, v in sorted(cc.items(), key=lambda kv: -kv[1])) + ".",
                  ""))
    return F


OVERLAY_APPS = {"discord.exe": "Discord (overlay o transmisión)", "gameoverlayui.exe": "el overlay de Steam",
                "gamebar.exe": "la Xbox Game Bar", "gamebarftserver.exe": "la Xbox Game Bar",
                "nvidia share.exe": "el overlay de NVIDIA", "nvidia overlay.exe": "el overlay de NVIDIA",
                "radeonsoftware.exe": "el overlay de AMD Adrenalin", "amdrsserv.exe": "el overlay de AMD Adrenalin",
                "rtss.exe": "RivaTuner (MSI Afterburner)", "eacefsubprocess.exe": "la app/overlay de EA",
                "eadesktop.exe": "la app de EA", "obs64.exe": "OBS", "medal.exe": "Medal",
                "overwolf.exe": "Overwolf", "steamwebhelper.exe": "Steam", "msedgewebview2.exe": "una ventana web",
                "brave.exe": "el navegador", "chrome.exe": "el navegador", "firefox.exe": "el navegador",
                "msedge.exe": "el navegador", "claude.exe": "la app de Claude", "pythonw.exe": "este programa",
                "socialclubhelper.exe": "el overlay de Rockstar (Social Club)", "ubisoftconnect.exe": "el overlay de Ubisoft",
                "epiconlineservicesuihelper.exe": "el overlay de Epic", "battle.net.exe": "Battle.net"}
OVERLAY_REAL = {"discord.exe", "gameoverlayui.exe", "gamebar.exe", "gamebarftserver.exe", "nvidia share.exe",
                "nvidia overlay.exe", "radeonsoftware.exe", "amdrsserv.exe", "rtss.exe", "eacefsubprocess.exe",
                "obs64.exe", "medal.exe", "overwolf.exe", "socialclubhelper.exe", "ubisoftconnect.exe",
                "epiconlineservicesuihelper.exe"}


def spikes_significant(fp):
    """¿Las trabas que se notan son para preocuparse? Muchas por minuto, o muchas en total aunque la partida sea larga
    (139 en 4 horas son 0,6 por minuto, pero son 139). Lógica pura."""
    n_ = (fp or {}).get("notable_episodes") or 0
    r_ = (fp or {}).get("spike_rate_after") or 0
    return (n_ >= 3 and r_ >= 1.0) or (n_ >= 10 and r_ >= 0.3)


def trabas_fixes(fp, sysinfo=None):
    """Qué hacer para sacar las trabas, paso por paso, ordenado por cuántas trabas explica cada causa medida.
    Cada paso dice en cuántas trabas se vio, para que se entienda por qué se recomienda. Lógica pura."""
    if not fp or fp.get("error"):
        return []
    spl = fp.get("sysplay") or {}
    cc = spl.get("ctx_count") or {}
    eps = [e_ for e_ in (fp.get("spike_episodes") or []) if e_.get("notable")]
    who = {}
    for e_ in eps:
        if e_.get("who"):
            who[e_["who"]] = who.get(e_["who"], 0) + 1
    n_tot = len(eps) or (fp.get("notable_episodes") or 0)
    out = []
    if cc.get("vram"):
        vt_ = spl.get("vram_total_mb")
        out.append((cc["vram"], "%d de tus trabas pasaron con la memoria de video llena%s. Cómo sacarlas: bajá la "
                    "calidad de texturas un nivel (es lo que más memoria de video usa) y, en partidas largas, cerrá y "
                    "abrí el juego cada 1 o 2 horas (eso la vacía)." % (
                        cc["vram"], (" (%.1f de %.1f GB)" % (spl["vram_max_mb"] / 1024.0, vt_ / 1024.0))
                        if vt_ and spl.get("vram_max_mb") else "")))
    if cc.get("ram"):
        out.append((cc["ram"], "%d trabas pasaron con la RAM justa (Windows mandaba memoria al disco). Cómo sacarlas: "
                    "cerrá el navegador, Discord y lo que no uses mientras jugás; si te pasa seguido, más RAM ayuda."
                    % cc["ram"]))
    if cc.get("disco"):
        media = game_disk_media(spl.get("disk_letter"), sysinfo)
        out.append((cc["disco"], "%d trabas pasaron con el disco del juego tardando en leer (hasta %.0f ms). Cómo "
                    "sacarlas: %sdejá al menos 15 %% libre en ese disco y revisá su salud en el chequeo." % (
                        cc["disco"], spl.get("lat_max") or 0,
                        "pasá el juego a un SSD (está en un disco rígido); " if media == "HDD" else "")))
    if cc.get("nada"):
        out.append((cc["nada"], "%d trabas pasaron con la placa de video libre y el disco y la memoria tranquilos: es el "
                    "juego preparando cosas, no una falla de tu PC (casi siempre sombreadores, los efectos que arma la primera vez que los ves). "
                    "Cómo bajarlas: seguí jugando (quedan guardados y la próxima vez no se traba), no borres la caché de "
                    "sombreadores del driver, y si el juego deja elegir DirectX 12 o Vulkan, probá el otro. Después de "
                    "actualizar el driver o el juego, la primera partida se traba más." % cc["nada"]))
    if cc.get("carga"):
        out.append((cc["carga"], "%d trabas fueron mientras el juego cargaba datos y el disco respondió bien: es el juego "
                    "cargando zonas o personajes nuevos. Desde la PC no hay mucho más para hacer; suele mejorar con "
                    "parches del juego." % cc["carga"]))
    if who.get("otro"):
        ov = [a for a, _r in covering_apps(fp, min_rate=0.5) if a.lower() in OVERLAY_REAL]
        out.append((who["otro"], "%d trabas se demoraron fuera del juego (Windows, el driver o la pantalla). Cómo "
                    "sacarlas: desactivá los overlays%s y la grabación en segundo plano (AMD Instant Replay, Xbox Game "
                    "Bar), y tené el driver de video al día." % (
                        who["otro"], (" que estaban activos: " + ", ".join(
                            "%s (%s)" % (a, OVERLAY_APPS[a.lower()]) for a in ov[:3])) if ov else "")))
    if who.get("gpu"):
        out.append((who["gpu"], "%d trabas fueron de la placa de video al límite. Cómo sacarlas: bajá un poco la calidad "
                    "gráfica o poné un tope de FPS para que le quede margen." % who["gpu"]))
    hz = (fp.get("display") or {}).get("hz")
    if hz and (fp.get("avg_fps") or 0) > hz * 1.1 and (fp.get("share") or {}).get("tope", 0) < 5 and n_tot:
        out.append((0.4 * n_tot, "Poné un tope de %d FPS (tu pantalla muestra %d): con los cuadros saliendo parejos, las "
                    "trabas se notan menos y a la placa de video le queda margen para los momentos pesados." % (hz, hz)))
    pt_ = fp.get("spike_pattern") or {}
    if pt_.get("kind") == "rachas" and pt_.get("big_n", 0) >= 5:
        out.append((0.3 * n_tot, "Las trabas llegaron en rachas (la más larga, %d trabas en %s): suelen ser momentos o "
                    "lugares puntuales del juego. Si te acordás qué hacías ahí y siempre pasa en el mismo lugar, es el "
                    "juego (y suele corregirse con parches)." % (pt_["big_n"], fmt_dur(pt_.get("big_s") or 0))))
    elif pt_.get("kind") == "ritmo":
        out.append((n_tot, "Las trabas se repiten cada %.0f s, como un reloj: eso casi siempre es un programa de fondo. "
                    "Cerralos de a uno (también probá sin HWiNFO abierto) y medí de nuevo." % pt_["every"]))
    out.sort(key=lambda x: -x[0])
    return ["Trabas: " + t_ for _w, t_ in out]


def uncapped_swing(fp, hz):
    """(p10, p90, % de segundos sobre la pantalla) si el juego no tuvo tope y los FPS van y vienen por encima de la
    frecuencia de la pantalla; si no, None. Usa los FPS por segundo de la parte jugada. Lógica pura."""
    if not hz or (fp.get("share") or {}).get("tope", 0) >= 5:
        return None
    out = set()
    for a, b, _r in fp.get("out_ranges") or []:
        out.update(range(a, b + 1))
    v = sorted(n for k, n in (fp.get("per_sec") or []) if k not in out and n > 0)
    if len(v) < 60:
        return None
    p10, p90 = v[len(v) // 10], v[len(v) * 9 // 10]
    above = 100.0 * sum(1 for n in v if n > hz) / len(v)
    if above >= 20 and p90 >= hz * 1.04 and p90 - p10 >= hz * 0.15:
        return p10, p90, above
    return None


def covering_apps(fp, min_rate=2.0):
    """Apps que dibujaron seguido mientras se jugaba (cuadros por segundo de juego >= min_rate), las que más primero.
    Solo tiene sentido si el juego estuvo 'compuesto': es la pista de quién obligó a Windows a mezclar la imagen."""
    play_s = max(1.0, float(fp.get("play_duration") or fp.get("duration") or 1))
    out = []
    for app, n in (fp.get("per_app") or {}).items():
        if app == fp.get("game"):
            continue
        rate = n / play_s
        if rate >= min_rate or (app.lower() in OVERLAY_APPS and rate >= 1.0):
            out.append((app, rate))
    return sorted(out, key=lambda x: -x[1])


def game_disk_media(letter, sysinfo):
    """'SSD', 'HDD' o None para la unidad del juego (p. ej. 'E:'), con los datos de discos del chequeo. Lógica pura."""
    if not letter or not sysinfo:
        return None
    L = letter.rstrip(":").upper()
    did = next((str(v_.get("Disk")) for v_ in (sysinfo.get("vols") or []) if (v_.get("L") or "").upper() == L), None)
    d_ = next((d for d in (sysinfo.get("disks") or []) if str(d.get("Id")) == did), None) if did else None
    m = (d_ or {}).get("Media")
    return m if m in ("SSD", "HDD") else None


def fps_recommendations(fp, sysinfo=None):
    """Recomendaciones según lo medido. Reglas simples y explícitas: orientan, no reemplazan probar."""
    R = []
    if not fp or fp.get("error"):
        return R
    sh = fp.get("share") or {}
    cpu_like = sh.get("cpu", 0) + sh.get("nogpu", 0)
    hz = (fp.get("display") or {}).get("hz")
    # Una caída que no baja de lo que la pantalla puede mostrar no se ve: no merece consejos para evitarla.
    ev = [e for e in (fp.get("events") or []) if not hz or e["min_fps"] < hz]
    # Casi siempre en el objetivo y pocas caídas: no hay nada que corregir, no se aconseja tocar ajustes.
    bajo = fp.get("below_target_pct", 0)
    if bajo < 10 and len(ev) < 3:
        ev = []
    ev_cpu = sum(1 for e in ev if e["cause"] in ("cpu", "nogpu"))
    ev_gpu = sum(1 for e in ev if e["cause"] == "gpu")
    # una o dos caídas de un segundo no alcanzan para pedir cambios de ajustes (es una anécdota, no un patrón)
    cpu_secs = sum((e.get("end") or 0) - (e.get("start") or 0) + 1 for e in ev if e["cause"] in ("cpu", "nogpu"))
    cpu_pattern = ev_cpu >= 3 or cpu_secs >= 5
    gpu_mostly = sh.get("gpu", 0) > cpu_like
    tgt = fp.get("target", 165)
    vend = gpu_vendor(sysinfo)
    vrr = VRR_TXT.get(vend, "FreeSync / G-SYNC (VRR)")
    ups = UPSCALE_TXT.get(vend, "escalado (FSR, DLSS o XeSS según tu placa) en calidad")
    if ev and ev_cpu >= max(1, 0.6 * len(ev)) and cpu_pattern:
        if gpu_mostly:
            R.append("Las caídas fueron mayormente del procesador, aunque el resto del tiempo limita la GPU: para esas "
                     "caídas ayudan los ajustes del juego que cargan el CPU (efectos, física/destrucción, detalle y "
                     "distancia de objetos, multitudes); para subir los FPS en general, los gráficos.")
        else:
            R.append("Las caídas son mayormente del procesador: bajá en el juego los ajustes que cargan el CPU "
                     "(efectos, física/destrucción, detalle y distancia de objetos, cantidad de multitudes) y medí de "
                     "nuevo. Bajar la resolución o los gráficos de la GPU casi no ayuda en esas caídas.")
        R.append("Cerrá programas de fondo pesados y los overlays que no uses (grabación, navegadores con video).")
        pi = platform_info(sysinfo)
        if pi["laptop"]:
            R.append("En una notebook: jugá enchufado, con el modo de máximo rendimiento y los ventiladores despejados; "
                     "el procesador baja mucho su velocidad si se calienta o va a batería.")
        elif pi["vendor"] == "amd" and (pi["gen"] or 0) >= 5:
            R.append("Ajustes de BIOS que pueden sumar unos pocos por ciento en escenas limitadas por CPU: PBO con Curve "
                     "Optimizer negativo y RAM más rápida (perfil %s); de a un cambio y medido con esta herramienta." %
                     mem_profile_name(pi))
        else:
            R.append("Desde el BIOS lo que más suma en escenas limitadas por CPU es tener la RAM en su perfil %s y el BIOS "
                     "actualizado; el resto de los ajustes suma poco." % mem_profile_name(pi))
    elif ev and ev_gpu >= max(1, 0.6 * len(ev)):
        R.append("Las caídas son mayormente de la GPU: bajá sombras, iluminación/oclusión, reflejos o usá escalado "
                 "(%s); eso sube los FPS en esas escenas." % ups)
    if sh.get("gpu", 0) >= 60 and fp.get("below_target_pct", 0) > 30 and not (hz and fp.get("avg_fps", 0) > hz):
        R.append("La GPU limita la mayor parte del tiempo y no llegás al objetivo: los ajustes gráficos y el escalado son "
                 "la palanca principal, no el BIOS.")
    if (cpu_like >= 40 or (cpu_like >= 30 and cpu_like >= sh.get("gpu", 0))) and bajo >= 10 and not (
            ev and ev_cpu >= max(1, 0.6 * len(ev)) and cpu_pattern):
        R.append("Una parte importante de los cuadros está limitada por el CPU; los ajustes del juego que cargan el procesador "
                 "influyen más que los gráficos.")
    if sh.get("tope", 0) >= 20 and hz and abs(tgt - hz) <= 3 and fp.get("avg_fps", 0) >= 0.95 * hz:
        R.append("El tope de FPS coincide con tu pantalla (%d Hz) y lo alcanzás casi siempre: está bien así, "
                 "no hace falta subirlo." % hz)
    elif sh.get("tope", 0) >= 20:
        R.append("El juego estuvo limitado por su propio tope de FPS el %.0f %% de los cuadros%s. Si el juego tiene una "
                 "opción de límite de FPS, podés subirla; si el tope es fijo del juego (algunos, como varios juegos de "
                 "pelea, vienen trabados en 60), no es un problema de tu PC: ni el BIOS ni la placa de video lo cambian." % (
                     sh["tope"], (" (%d FPS)" % fp["target"]) if fp.get("target_is_cap") else ""))
    if fp.get("gen_frames"):
        R.append("Tenés generación de cuadros activa: se ven unos %.0f FPS, pero el juego dibuja %.0f de verdad y la "
                 "respuesta a los controles sigue a esos %.0f. Funciona mejor cuando los FPS reales ya rondan 60 o más."
                 % (fp["shown_fps"], fp["avg_fps"], fp["avg_fps"]))
    if hz and fp.get("avg_fps", 0) > hz * 1.15 and fp.get("vsync_pct", 0) < 50:
        R.append("El juego dibuja %.0f FPS en promedio, pero esa pantalla (%s) muestra como máximo %d: los cuadros de más se "
                 "descartan y, sin VSync, pueden verse cortes en la imagen (tearing). Poné un tope de %d FPS en el juego o en "
                 "el programa de tu placa de video (o activá VSync); si la pantalla tiene %s, activalo y poné el tope en %d. "
                 "Se ve más parejo y la placa de video consume y calienta menos.%s" % (
                     fp["avg_fps"], "%dx%d a %d Hz" % (fp["display"]["w"], fp["display"]["h"], hz), hz, hz, vrr,
                     max(30, hz - 3 if hz <= 75 else hz - 5),
                     (" Tu 1 %% bajo (%.0f) queda por encima de %d, así que con el tope casi no vas a notar caídas." % (
                         fp["low1_fps"], hz)) if fp.get("low1_fps", 0) > hz else ""))
    elif hz and uncapped_swing(fp, hz):
        lo, hi, above = uncapped_swing(fp, hz)
        R.append("Sin tope de FPS: los FPS fueron y vinieron entre %.0f y %.0f, y el %.0f %% del tiempo jugado pasaron los "
                 "%d Hz de tu pantalla. Ese vaivén se siente como tirones aunque el promedio sea alto. Poné un tope de %d "
                 "FPS en este juego (o en el programa de tu placa de video) con %s activo: queda parejo, baja la latencia "
                 "y la placa no va al 100 %%." % (lo, hi, above, hz, max(30, hz - 5), vrr))
    elif fp.get("avg_fps", 0) > tgt * 1.05:
        R.append("Producís más FPS que tu objetivo (%d): un tope de FPS 3-7 por debajo de la frecuencia del monitor, con "
                 "%s activo, hace las caídas menos notorias y baja temperaturas y consumo." % (tgt, vrr))
    if fp.get("vsync_pct", 0) > 50:
        R.append("El juego usa VSync la mayor parte del tiempo: agrega latencia. Si tu monitor tiene %s, conviene VSync "
                 "del juego desactivado y un tope de FPS apenas debajo de la frecuencia del monitor." % vrr)
    pm = fp.get("present_mode")
    if pm and "composed" in pm[0].lower() and pm[1] > 50:
        cov = covering_apps(fp)
        hud = fp.get("hud_cover_pct", 0)
        if hud >= 50:
            R.append("El juego se mostró 'compuesto' por Windows (%s), lo que suma latencia, y el indicador de colores de "
                     "este programa estuvo visible el %.0f %% de la partida (modo Fijo) en la misma pantalla: eso solo ya "
                     "obliga a Windows a mezclar la imagen. Ponelo en 'Automático' en Opciones avanzadas y medí de nuevo; "
                     "debería volver a 'Independent Flip'.%s" % (pm[0], hud, (" También se dibujó encima: " + ", ".join(
                         "%s%s" % (a, (" (" + OVERLAY_APPS[a.lower()] + ")") if a.lower() in OVERLAY_APPS else "")
                         for a, _r in cov[:2]) + ".") if cov else ""))
        elif cov:
            names = ", ".join("%s%s (%.0f cuadros/s)" % (a, (" = " + OVERLAY_APPS[a.lower()]) if a.lower() in OVERLAY_APPS
                                                         else "", r) for a, r in cov[:3])
            R.append("El juego se mostró 'compuesto' por Windows (%s), lo que suma latencia, y mientras jugabas se estuvo "
                     "dibujando encima: %s. Desactivá su overlay o cerrá esa ventana (si es Discord: Configuración → "
                     "Overlay del juego) y medí de nuevo; debería volver a 'Independent Flip'." % (pm[0], names))
        else:
            R.append("El juego se muestra 'compuesto' por Windows (%s): suele sumar latencia. Probá pantalla completa "
                     "exclusiva o sin bordes con las optimizaciones de pantalla completa de Windows activas, y cerrá "
                     "overlays." % pm[0])
    eps = fp.get("spike_episodes")
    if eps is None:                     # sesiones medidas antes de 1.8.3
        eps = [{"start": x[0], "end": x[0], "n": 1, "worst": x[1], "notable": x[1] >= SPIKE_NOTABLE_MS}
               for x in (fp.get("spikes") or [])]
    rate_after = fp.get("spike_rate_after", 0)
    first2 = fp.get("episodes_first2", 0)
    if eps and first2 >= 0.5 * len(eps) and first2 >= 3:
        R.append("La mayoría de las trabas (%d de %d) fueron en los primeros 2 minutos: es típico de la carga inicial y "
                 "de la compilación de sombreadores; suele mejorar en la siguiente partida." % (first2, len(eps)))
    spl = fp.get("sysplay") or {}
    fixes_ = trabas_fixes(fp, sysinfo) if spikes_significant(fp) else []
    if any("tope" in r_.lower() for r_ in R):            # el tope de FPS ya se recomendó arriba: no repetirlo
        fixes_ = [f_ for f_ in fixes_ if "Poné un tope" not in f_]
    R.extend(fixes_)
    if rate_after >= 1.0 and not fixes_:
        media = game_disk_media(spl.get("disk_letter"), sysinfo)
        disk_ok = bool(spl.get("lat_p95") is not None and spl["lat_p95"] < DISK_SLOW_MS and media != "HDD")
        if media == "HDD":
            first = "el juego está en un disco rígido: pasarlo a un SSD suele sacar muchas trabas; además, "
        elif disk_ok:
            first = "el disco del juego respondió bien, así que no es eso; "
        else:
            first = "revisá que el juego esté en un SSD, "
        why_, main_ = spike_summary(fp)
        pt_ = fp.get("spike_pattern") or {}
        cc0 = spl.get("ctx_count") or {}
        calm_ = bool(cc0) and set(cc0) <= {"nada", "carga"}
        if main_ == "juego" and calm_ and pt_.get("kind") != "ritmo":
            R.append("Hay trabas que se notan seguido (%.1f por minuto después de los primeros 2 minutos), pero vienen del "
                     "propio juego: tardó en preparar esos cuadros con la placa de video libre y el disco y la memoria "
                     "tranquilos. No es una falla de tu PC. Lo que puede ayudar: el driver de video más nuevo (la primera "
                     "partida después de actualizar puede trabarse más; compará con la segunda) y, si el juego tiene "
                     "opciones de efectos o sombras, bajarlas." % rate_after)
        elif pt_.get("kind") == "ritmo":
            R.append("Las trabas se repiten con ritmo fijo (cada %.0f s): cerrá los programas de fondo de a uno y medí de "
                     "nuevo (también probá una partida sin HWiNFO abierto, porque leer ciertos sensores puede trabar "
                     "cada tanto)." % pt_["every"])
        else:
            R.append("Hay trabas que se notan seguido durante el juego (%.1f por minuto después de los primeros 2 minutos): "
                     "%scontroladores de video al día, y probá una partida con los overlays apagados (Discord, grabación) "
                     "y sin programas de fondo." % (rate_after, first))
    cc = spl.get("ctx_count") or {}
    if cc.get("disco"):
        R.append("%d traba(s) coincidieron con el disco del juego tardando en leer (hasta %.0f ms): revisá la salud del SSD y "
                 "que tenga al menos 15 %% libre; si el juego está en un disco rígido, movelo a un SSD." % (
                     cc["disco"], spl.get("lat_max") or 0))
    if (spl.get("ram_pct_max") or 0) >= 90 or cc.get("ram") or (spl.get("pgr_lowram_p95") or 0) >= PAGING_HIGH:
        R.append("La RAM llegó al %.0f %%: cerrá navegador, Discord y otros programas mientras jugás." % (spl.get("ram_pct_max") or 0))
    if (spl.get("vram_pct_max") or 0) >= 95 and not any("memoria de video llena" in f_ for f_ in fixes_):
        vs_, vt_ = spl.get("vram_start_mb"), spl.get("vram_total_mb")
        if vs_ and vt_ and vs_ < 0.75 * vt_ and (spl.get("vram_minutes") or 0) >= 60:
            R.append("La memoria de video se fue llenando con las horas (empezó en %.0f %% y llegó al %.0f %%), y cuando "
                     "se llenó aparecieron trabas: en sesiones largas cerrá y abrí el juego cada 1 o 2 horas, o bajá las "
                     "texturas un nivel para dejar margen." % (100.0 * vs_ / vt_, spl["vram_pct_max"]))
        else:
            R.append("La memoria de video llegó al %.0f %%: bajá la calidad de texturas o la resolución." % spl["vram_pct_max"])
    if eps and cc and set(cc) <= {"nada", "carga"} and sum(cc.values()) >= 1 and not fixes_ and not (
            rate_after >= 1.0 and spike_summary(fp)[1] == "juego"):
        if "nada" not in cc:
            R.append("Las trabas que se notan pasaron mientras el juego cargaba datos y el disco respondió bien, con RAM de "
                     "sobra: no es el SSD ni la RAM; es el juego cargando (mapa, personajes, efectos) y suele pasar al "
                     "entrar a una partida o cambiar de zona.")
        else:
            R.append("Las trabas que se notan pasaron con el disco respondiendo bien y la memoria de sobra: no es el SSD ni "
                     "la RAM; suele ser la compilación de sombreadores o el propio juego.")
    temps = [v[2] for v in (fp.get("sens_sec") or {}).values() if v and v[2] is not None]
    if temps and max(temps) >= 90:
        R.append("El CPU llegó a %.0f °C: revisá el cooler y la ventilación del gabinete." % max(temps))
    for sev_, t_, _d, a_ in net_findings(fp):
        if sev_ == WARN and a_:
            R.append("%s: %s" % (t_, a_))
    if not R:
        R.append("Sin problemas claros en esta sesión.")
    return R


SUMMARY_KEYS = ("game", "target", "duration", "frames", "avg_fps", "median_fps", "low1_fps", "low01_fps",
                "below_target_pct", "share", "ft_std", "var_pct", "present_mode", "vsync_pct", "latency_med",
                "metodo", "play_duration", "out_secs", "spike_rate_after", "display", "sysplay", "netplay", "admin", "pm_lost")


def session_root():
    d = data_dir("sesiones")
    return d if os.path.isdir(d) else None


def _safe(name):
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name or "juego")[:40]


def make_session_dir(game, wall0):
    root = session_root()
    if not root:
        return None
    d = os.path.join(root, "%s_%s" % (datetime.datetime.fromtimestamp(wall0).strftime("%Y%m%d_%H%M%S"), _safe(game)))
    os.makedirs(d, exist_ok=True)
    return d


def finalize_capture_dir(cap_dir, game):
    """Renombra 'AAAAMMDD_HHMMSS_captura' a 'AAAAMMDD_HHMMSS_<juego>' (los archivos ya están adentro)."""
    base = os.path.basename(cap_dir)
    stamp = base[:-len("_captura")] if base.endswith("_captura") else base
    final = os.path.join(os.path.dirname(cap_dir), "%s_%s" % (stamp, _safe(game)))
    if os.path.normcase(final) == os.path.normcase(cap_dir):
        return cap_dir
    n = 2
    while os.path.exists(final):
        final = os.path.join(os.path.dirname(cap_dir), "%s_%s_%d" % (stamp, _safe(game), n))
        n += 1
    try:
        os.replace(cap_dir, final)
        return final
    except Exception:
        log_event("WARN", "No se pudo renombrar la carpeta de la captura; queda como está", sys.exc_info(), context=cap_dir)
        return cap_dir


GAME_ICON_PS = ("Add-Type -AssemblyName System.Drawing; $i=[System.Drawing.Icon]::ExtractAssociatedIcon('%s'); "
                "if($i){$i.ToBitmap().Save('%s',[System.Drawing.Imaging.ImageFormat]::Png)}")


def ensure_game_icon(game, exe, sdir):
    """Ícono del juego (32x32, sacado de su .exe, como hace el Explorador) guardado como icono.png en la sesión.
    Si otra sesión del mismo juego ya lo tiene, lo copia. Una vez por partida, al terminar; nunca mientras jugás."""
    if not sdir or not game:
        return None
    out = os.path.join(sdir, "icono.png")
    if os.path.isfile(out):
        return out
    root = session_root()
    try:
        for n in sorted(os.listdir(root or "."), reverse=True):
            cand = os.path.join(root, n, "icono.png")
            if n.lower().endswith("_" + _safe(game).lower()) and os.path.isfile(cand):
                shutil.copyfile(cand, out)
                return out
    except Exception:
        log_event("WARN", "No se pudo reutilizar el ícono del juego", sys.exc_info())
    if not (IS_WINDOWS and exe and os.path.isfile(exe)):
        return None
    q_ = lambda x: x.replace("'", "''")
    ok, msg = run_ps(GAME_ICON_PS % (q_(exe), q_(out)), timeout=20)
    if ok and os.path.isfile(out):
        return out
    log_event("WARN", "No se pudo sacar el ícono del juego", context="%s | %s" % (exe, (msg or "")[:200]))
    return None


def game_label(game):
    g = re.sub(r"\.exe$", "", game or "juego", flags=re.I)
    g = re.sub(r"[-_](Win64|Win32|WinGDK|WinGRTS)?[-_]?Shipping$|[-_](Win64|x64|DX11|DX12|D3D12)$", "", g, flags=re.I)
    return g.upper() if len(g) <= 4 else g


# ---- Último juego de Steam (aunque no se haya medido): Steam anota en tu PC cuándo abriste cada juego y cuántas horas
# lo jugaste. Se lee SOLO al abrir el panel o la ventana, en un hilo aparte, y se vuelve a leer únicamente si Steam
# cambió el archivo (después de jugar). No toca Steam ni la cuenta: solo lectura.
_RE_VDF_TOK = re.compile(r'"((?:[^"\\]|\\.)*)"|([{}])')
STEAM_NOT_GAMES = re.compile(r"proton|redistributable|steamworks|steamvr|wallpaper engine|steam linux runtime|"
                             r"directx|vc\+\+|soundtrack|dedicated server|sdk|benchmark", re.I)
_STEAM_CACHE = {}


def vdf_apps(text):
    """{appid: {"last": unix, "mins": minutos}} de la sección apps de localconfig.vdf. Lógica pura: no arma todo el
    árbol, solo recorre las fichas y guarda lo que hace falta."""
    path, key, out = [], None, {}
    for m_ in _RE_VDF_TOK.finditer(text):
        s_, br = m_.group(1), m_.group(2)
        if br == "{":
            path.append(key if key is not None else "")
            key = None
        elif br == "}":
            if path:
                path.pop()
            key = None
        elif key is None:
            key = s_
        else:                                   # par clave/valor
            if len(path) >= 2 and path[-2].lower() == "apps" and path[-1].isdigit():
                k_ = key.lower()
                if k_ in ("lastplayed", "playtime"):
                    try:
                        out.setdefault(path[-1], {})["last" if k_ == "lastplayed" else "mins"] = int(s_)
                    except ValueError:
                        pass
            key = None
    return out


def vdf_value(text, name):
    m_ = re.search(r'"%s"\s+"((?:[^"\\]|\\.)*)"' % re.escape(name), text, re.I)
    return m_.group(1).replace("\\\\", "\\") if m_ else None


def steam_root():
    if not IS_WINDOWS:
        return None
    try:
        import winreg
        for hive, sub, val in ((winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam", "SteamPath"),
                               (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam", "InstallPath")):
            try:
                with winreg.OpenKey(hive, sub) as k:
                    p_ = os.path.normpath(str(winreg.QueryValueEx(k, val)[0]))
                    if os.path.isdir(p_):
                        return p_
            except OSError:
                continue
    except Exception:
        pass
    return None


def steam_running_appid():
    """El juego de Steam abierto ahora (appid como texto) o None."""
    if not IS_WINDOWS:
        return None
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as k:
            v_ = int(winreg.QueryValueEx(k, "RunningAppID")[0])
        return str(v_) if v_ else None
    except Exception:
        return None


def steam_libraries(root):
    libs = [os.path.join(root, "steamapps")]
    try:
        with open(os.path.join(root, "steamapps", "libraryfolders.vdf"), encoding="utf-8", errors="replace") as f:
            for p_ in re.findall(r'"path"\s+"((?:[^"\\]|\\.)*)"', f.read()):
                d_ = os.path.join(os.path.normpath(p_.replace("\\\\", "\\")), "steamapps")
                if os.path.isdir(d_) and d_ not in libs:
                    libs.append(d_)
    except OSError:
        pass
    return libs


def steam_app_info(libs, appid):
    """(nombre, carpeta) del juego desde su appmanifest; (None, None) si no está instalado."""
    for lib in libs:
        p_ = os.path.join(lib, "appmanifest_%s.acf" % appid)
        try:
            with open(p_, encoding="utf-8", errors="replace") as f:
                t_ = f.read(20000)
            return vdf_value(t_, "name"), vdf_value(t_, "installdir")
        except OSError:
            continue
    return None, None


def steam_app_exes(libs, inst):
    """Nombres de los .exe (en minúsculas) de la carpeta del juego y de sus subcarpetas directas. Sirve para
    reconocer un juego medido aunque el .exe no se llame como el juego (Red Dead Redemption 2 → RDR2.exe)."""
    out = []
    if not inst:
        return out
    for lib in libs:
        base = os.path.join(lib, "common", inst)
        if not os.path.isdir(base):
            continue
        try:
            for en in os.scandir(base):
                if en.is_file() and en.name.lower().endswith(".exe"):
                    out.append(en.name.lower())
                elif en.is_dir():
                    try:
                        out += [x.name.lower() for x in os.scandir(en.path)
                                if x.is_file() and x.name.lower().endswith(".exe")]
                    except OSError:
                        pass
        except OSError:
            pass
        break
    return out[:40]


def steam_recent(n=5):
    """Los últimos juegos de Steam abiertos: [{"appid", "name", "dir", "last", "mins", "running"}], el más nuevo
    primero. Lee localconfig.vdf solo si cambió desde la última vez (se guarda en memoria). [] sin Steam."""
    root = steam_root()
    if not root:
        return []
    best = None
    try:
        ud = os.path.join(root, "userdata")
        for acc in os.listdir(ud):
            p_ = os.path.join(ud, acc, "config", "localconfig.vdf")
            if os.path.isfile(p_):
                mt = os.path.getmtime(p_)
                if best is None or mt > best[1]:
                    best = (p_, mt)
    except OSError:
        return []
    if not best:
        return []
    key = (best[0], best[1], n)
    run_id = steam_running_appid()
    if _STEAM_CACHE.get("key") == key:
        res = _STEAM_CACHE["res"]
    else:
        try:
            with open(best[0], encoding="utf-8", errors="replace") as f:
                apps = vdf_apps(f.read())
        except OSError:
            return []
        libs = steam_libraries(root)
        res = []
        for appid, v_ in sorted(apps.items(), key=lambda kv: -(kv[1].get("last") or 0)):
            if not v_.get("last"):
                continue
            name, inst = steam_app_info(libs, appid)
            if not name or STEAM_NOT_GAMES.search(name):
                continue
            res.append({"appid": appid, "name": name, "dir": inst or "", "last": v_["last"], "mins": v_.get("mins") or 0,
                        "exes": steam_app_exes(libs, inst)})
            if len(res) >= n:
                break
        _STEAM_CACHE.clear()
        _STEAM_CACHE.update(key=key, res=res)
    return [dict(x, running=(x["appid"] == run_id)) for x in res]


def _norm_game(s_):
    return re.sub(r"[^a-z0-9]", "", (s_ or "").lower())


def steam_matches_session(app, game_exe):
    """¿Este juego de Steam es el mismo que el .exe medido? (por nombre o carpeta). Lógica pura."""
    if game_exe and game_exe.lower() in (app.get("exes") or ()):
        return True
    g = _norm_game(game_label(game_exe))
    if len(g) < 3:
        return False
    return g in _norm_game(app.get("name")) or g in _norm_game(app.get("dir"))


def ago_text(ts, now=None):
    """'hace 5 min', 'hace 3 h', 'ayer', 'el 24/11' desde una hora unix. Lógica pura."""
    now = now or time.time()
    d_ = now - ts
    if d_ < 0:
        d_ = 0
    if d_ < 3600:
        return "hace %d min" % max(1, d_ // 60)
    t_ = datetime.datetime.fromtimestamp(ts)
    n_ = datetime.datetime.fromtimestamp(now)
    if t_.date() == n_.date():
        return "hace %d h" % (d_ // 3600)
    if (n_.date() - t_.date()).days == 1:
        return "ayer"
    return "el %s" % t_.strftime("%d/%m")


def latest_session():
    """(carpeta, resumen) de la última partida medida con al menos 1 minuto jugado, o (None, None)."""
    root = session_root()
    if not root:
        return None, None
    try:
        names = sorted(os.listdir(root), reverse=True)
    except Exception:
        return None, None
    for n in names[:60]:
        d = os.path.join(root, n)
        try:
            with open(os.path.join(d, "resumen.json"), encoding="utf-8") as f:
                sm = json.load(f)
        except Exception:
            continue
        if sm.get("game") and (sm.get("play_duration") or 0) >= 60 and sm.get("avg_fps"):
            return d, sm
    return None, None


def session_grade(sm):
    """Color y palabra para la tarjeta de la última partida (orientativo)."""
    tgt = sm.get("target") or 60
    below = sm.get("below_target_pct") or 0
    low1 = sm.get("low1_fps") or 0
    avg = sm.get("avg_fps") or 0
    if below <= 25 and low1 >= 0.6 * tgt:
        return "#1f9d55", "Muy bien"
    if avg < 0.5 * tgt or (below >= 70 and low1 < 0.4 * tgt):
        return "#d03b3b", "Floja"
    return "#e0a000", "Bien, con caídas"


def _short_cpu(n):
    n = re.sub(r"\((R|TM)\)|\bCPU\b|\bProcessor\b|\s(with|w/)\s.*$|\d+-Core|\d+th Gen|@.*$", "", n, flags=re.I)
    n = re.sub(r"\b(AMD|Intel)\b", "", n)
    return re.sub(r"\s+", " ", n).strip()


def _short_gpu(n):
    n = re.sub(r"\((R|TM)\)|\b(AMD|NVIDIA|Intel|Radeon|GeForce|Graphics)\b", "", n)
    return re.sub(r"\s+", " ", n).strip() or n


def _brand_color(n):
    l = n.lower()
    if "nvidia" in l or "geforce" in l:
        return "#4e8a00"
    if "amd" in l or "radeon" in l or "ryzen" in l:
        return "#c62828"
    if "intel" in l:
        return "#0a84d6"
    return "#2d3e55"


def hw_badges():
    """[(texto, color)] con procesador, placa de video y RAM, leídos del registro de Windows (instantáneo, sin WMI)."""
    out = []
    if not IS_WINDOWS:
        return out
    try:
        import winreg
        hk = winreg.HKEY_LOCAL_MACHINE
        with winreg.OpenKey(hk, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
            cpu = str(winreg.QueryValueEx(k, "ProcessorNameString")[0])
        out.append((_short_cpu(cpu), _brand_color(cpu)))
    except Exception:
        log_event("WARN", "No se pudo leer el nombre del procesador", sys.exc_info())
    try:
        import winreg
        gpus = []
        base = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as k:
            for i in range(32):
                try:
                    sub = winreg.EnumKey(k, i)
                except OSError:
                    break
                if not sub.isdigit():
                    continue
                try:
                    with winreg.OpenKey(k, sub) as k2:
                        gpus.append(str(winreg.QueryValueEx(k2, "DriverDesc")[0]))
                except OSError:
                    continue
        real = [g for g in gpus if not re.search(r"Microsoft|Basic|Remote|Virtual|Parsec|Meta|Radeon(\(TM\))? Graphics$|UHD|Iris|HD Graphics|\d{3}M\b", g, re.I)]
        g = (real or gpus or [None])[0]
        if g:
            out.append((_short_gpu(g), _brand_color(g)))
    except Exception:
        log_event("WARN", "No se pudo leer el nombre de la placa de video", sys.exc_info())
    try:
        import ctypes
        kb = ctypes.c_ulonglong(0)
        if ctypes.windll.kernel32.GetPhysicallyInstalledSystemMemory(ctypes.byref(kb)) and kb.value:
            out.append(("%d GB RAM" % round(kb.value / 1048576.0), "#2d3e55"))
    except Exception:
        log_event("WARN", "No se pudo leer la RAM instalada", sys.exc_info())
    return out


def _cpu_cores():
    """Núcleos físicos (GetLogicalProcessorInformation, instantáneo) o None."""
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        n_ = ctypes.c_ulong(0)
        k32.GetLogicalProcessorInformation(None, ctypes.byref(n_))
        if not n_.value:
            return None
        buf = (ctypes.c_ubyte * n_.value)()
        if not k32.GetLogicalProcessorInformation(buf, ctypes.byref(n_)):
            return None
        sz = 32 if ctypes.sizeof(ctypes.c_void_p) == 8 else 24
        off = ctypes.sizeof(ctypes.c_void_p)
        cores = sum(1 for i in range(0, n_.value - sz + 1, sz)
                    if int.from_bytes(bytes(buf[i + off:i + off + 4]), "little") == 0)
        return cores or None
    except Exception:
        return None


def hw_details(sysinfo=None):
    """Lo que muestra la tarjeta al pasar el mouse por los chips de hardware: {"cpu": (título, [(dato, valor)]),
    "gpu": ..., "ram": ...}. Todo sale del registro y de llamadas instantáneas de Windows (sin PowerShell ni WMI);
    la velocidad y los módulos de RAM se agregan si ya se hizo un diagnóstico (sysinfo)."""
    out = {}
    if not IS_WINDOWS:
        return out
    si = sysinfo or {}
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
            name = re.sub(r"\s+", " ", str(winreg.QueryValueEx(k, "ProcessorNameString")[0])).strip()
            try:
                mhz = int(winreg.QueryValueEx(k, "~MHz")[0])
            except OSError:
                mhz = None
        rows = []
        cores, threads = _cpu_cores(), os.cpu_count()
        c0 = (si.get("cpu") or [{}])[0] if si.get("cpu") else {}
        cores = cores or c0.get("NumberOfCores")
        if cores or threads:
            rows.append(("Núcleos", "%s núcleos / %s hilos" % (cores or "?", threads or "?")))
        if mhz:
            rows.append(("Frecuencia base", "%.1f GHz" % (mhz / 1000.0)))
        out["cpu"] = (name, rows)
    except Exception:
        log_event("WARN", "No se pudo leer el detalle del procesador", sys.exc_info())
    try:
        import winreg
        best = None
        base = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as k:
            for i in range(32):
                try:
                    sub = winreg.EnumKey(k, i)
                except OSError:
                    break
                if not sub.isdigit():
                    continue
                try:
                    with winreg.OpenKey(k, sub) as k2:
                        g = {"name": str(winreg.QueryValueEx(k2, "DriverDesc")[0])}
                        for nm_, key_ in (("version", "DriverVersion"), ("date", "DriverDate"),
                                          ("sw", "RadeonSoftwareVersion"), ("mem", "HardwareInformation.qwMemorySize")):
                            try:
                                g[nm_] = winreg.QueryValueEx(k2, key_)[0]
                            except OSError:
                                pass
                except OSError:
                    continue
                virt = re.search(r"Microsoft|Basic|Remote|Virtual|Parsec|Meta", g["name"], re.I)
                igpu = re.search(r"Radeon(\(TM\))? Graphics$|UHD|Iris|HD Graphics", g["name"], re.I)
                rank = (0 if virt else (1 if igpu else 2), int(g.get("mem") or 0))
                if best is None or rank > best[0]:
                    best = (rank, g)
        if best:
            g = best[1]
            rows = []
            if g.get("mem"):
                rows.append(("Memoria de video", "%d GB" % round(int(g["mem"]) / 2 ** 30)))
            if g.get("version"):
                rows.append(("Driver", driver_friendly(g["name"], str(g["version"]), str(g.get("sw") or "").strip())))
            if g.get("date"):
                try:
                    m_, d_, y_ = (int(x) for x in str(g["date"]).split("-"))
                    rows.append(("Fecha del driver", "%02d/%02d/%d" % (d_, m_, y_)))
                except Exception:
                    pass
            out["gpu"] = (re.sub(r"\s+", " ", g["name"]).strip(), rows)
    except Exception:
        log_event("WARN", "No se pudo leer el detalle de la placa de video", sys.exc_info())
    rows = []
    mods = si.get("ram") or []
    if mods:
        caps = [int(m.get("Capacity") or 0) for m in mods]
        if all(caps):
            rows.append(("Módulos", "%d × %d GB" % (len(mods), round(caps[0] / 2 ** 30)) if len(set(caps)) == 1
                         else " + ".join("%d GB" % round(c / 2 ** 30) for c in caps)))
        sp = mods[0].get("ConfiguredClockSpeed") or mods[0].get("Speed")
        if sp:
            rows.append(("Velocidad", "%s MT/s" % sp))
        pn = (mods[0].get("PartNumber") or "").strip()
        if pn:
            rows.append(("Modelo", pn))
    out["ram"] = ("Memoria RAM", rows)
    return out


def ram_now():
    """(usada GB, total GB) en este momento, instantáneo; None si no se puede."""
    try:
        import ctypes

        class MSX(ctypes.Structure):
            _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32)] + [
                (n_, ctypes.c_ulonglong) for n_ in ("ullTotalPhys", "ullAvailPhys", "ullTotalPageFile",
                                                    "ullAvailPageFile", "ullTotalVirtual", "ullAvailVirtual",
                                                    "ullAvailExtendedVirtual")]
        m = MSX()
        m.dwLength = ctypes.sizeof(m)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
            return (m.ullTotalPhys - m.ullAvailPhys) / 2 ** 30, m.ullTotalPhys / 2 ** 30
    except Exception:
        pass
    return None


# ----------------------------------------------------------------------------------------------
# PC MANAGER — etapa 1: "Estado de la PC" (solo lee; no borra ni cambia nada)
# ----------------------------------------------------------------------------------------------
PCM_NAMES = {"chrome": "Google Chrome", "msedge": "Microsoft Edge", "msedgewebview2": "Microsoft Edge (WebView)",
             "firefox": "Firefox", "opera": "Opera", "opera_gx": "Opera GX", "brave": "Brave",
             "steam": "Steam", "steamwebhelper": "Steam", "steamservice": "Steam",
             "discord": "Discord", "radeonsoftware": "AMD Software", "amdrssrcext": "AMD Software",
             "amdrsserv": "AMD Software", "amdow": "AMD Software", "epicgameslauncher": "Epic Games",
             "epicwebhelper": "Epic Games", "eadesktop": "EA app", "battle.net": "Battle.net", "agent": "Battle.net",
             "explorer": "Explorador de Windows", "msmpeng": "Antivirus de Windows (Defender)",
             "dwm": "Ventanas de Windows (dwm)", "memory compression": "Memoria comprimida de Windows",
             "spotify": "Spotify", "whatsapp": "WhatsApp", "obs64": "OBS Studio", "librehardwaremonitor": "LibreHardwareMonitor",
             "hwinfo64": "HWiNFO", "vmmem": "Máquina virtual / WSL", "vmmemwsl": "Máquina virtual / WSL",
             "searchhost": "Búsqueda de Windows", "onedrive": "OneDrive", "teams": "Microsoft Teams", "ms-teams": "Microsoft Teams"}
PCM_UPTIME_WARN_D = 3          # días sin reiniciar a partir de los cuales conviene reiniciar
PCM_GROW_MB = 300              # cuánto tiene que crecer un programa entre dos lecturas para avisar
PCM_STARTUP_MANY = 15
PCM_PS = ("$r = foreach($p in Get-Process){ $s=$null; try{ $s=[DateTimeOffset]::new($p.StartTime).ToUnixTimeSeconds() }catch{}; "
          "[pscustomobject]@{N=$p.ProcessName; I=$p.Id; W=$p.WorkingSet64; P=$p.PrivateMemorySize64; S=$s} }; "
          "$r | ConvertTo-Json -Compress")


def pcm_group(procs, own_pid=None, now=None):
    """Agrupa los procesos por programa (Chrome con 30 procesos = un renglón). Lógica pura.
    procs: [{"N": nombre, "I": pid, "W": bytes en RAM, "P": bytes privados, "S": inicio unix o None}]."""
    now = time.time() if now is None else now
    g = {}
    for p in procs or []:
        raw = str(p.get("N") or "?")
        if own_pid is not None and p.get("I") == own_pid:
            name = "Este programa"
        elif raw.lower() in ("idle", "system", "registry", "secure system", "_total"):
            continue
        else:
            name = PCM_NAMES.get(raw.lower(), raw)
        e = g.setdefault(name, {"name": name, "ws_mb": 0.0, "priv_mb": 0.0, "n": 0, "start": None})
        e["ws_mb"] += (p.get("W") or 0) / 2 ** 20
        e["priv_mb"] += (p.get("P") or 0) / 2 ** 20
        e["n"] += 1
        s = p.get("S")
        if isinstance(s, (int, float)) and 0 < s <= now and (e["start"] is None or s < e["start"]):
            e["start"] = s
    return sorted(g.values(), key=lambda e: -e["ws_mb"])


def _ago(sec):
    sec = max(0, int(sec))
    d, rem = divmod(sec, 86400)
    h, rem = divmod(rem, 3600)
    m = rem // 60
    if d:
        return "%d d %d h" % (d, h)
    if h:
        return "%d h %02d min" % (h, m)
    return "%d min" % m


def pcm_startup_entries():
    """Programas que arrancan con Windows: claves Run del registro y carpetas Inicio, con el estado que muestra el
    Administrador de tareas (StartupApproved). [{"name", "on", "hive", "sub", "val", "cmd", "where"}].
    No cubre tareas programadas ni algunas apps de la Microsoft Store."""
    out = []
    if not IS_WINDOWS:
        return out
    import winreg
    RUN = r"Software\Microsoft\Windows\CurrentVersion\Run"
    V64 = winreg.KEY_READ | winreg.KEY_WOW64_64KEY

    def approved(hive, sub):
        st = {}
        try:
            with winreg.OpenKey(hive, STARTUP_APPR + "\\" + sub, 0, V64) as k:
                i = 0
                while True:
                    try:
                        n, v, _t = winreg.EnumValue(k, i)
                    except OSError:
                        break
                    i += 1
                    if isinstance(v, (bytes, bytearray)) and v:
                        st[n.lower()] = not (v[0] & 1)       # 02/06 = activo, 03/07 = desactivado
        except OSError:
            pass
        return st
    for hive, hn, path, sub in ((winreg.HKEY_CURRENT_USER, "HKCU", RUN, "Run"), (winreg.HKEY_LOCAL_MACHINE, "HKLM", RUN, "Run"),
                                (winreg.HKEY_LOCAL_MACHINE, "HKLM", r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run", "Run32")):
        st = approved(hive, sub)
        try:
            with winreg.OpenKey(hive, path, 0, V64) as k:
                i = 0
                while True:
                    try:
                        n, v, _t = winreg.EnumValue(k, i)
                    except OSError:
                        break
                    i += 1
                    if n:
                        out.append({"name": n, "on": st.get(n.lower(), True), "hive": hn, "sub": sub, "val": n,
                                    "cmd": str(v), "where": "tu usuario" if hn == "HKCU" else "todos los usuarios"})
        except OSError:
            pass
    for hive, hn, base in ((winreg.HKEY_CURRENT_USER, "HKCU", os.environ.get("APPDATA")),
                           (winreg.HKEY_LOCAL_MACHINE, "HKLM", os.environ.get("PROGRAMDATA"))):
        if not base:
            continue
        st = approved(hive, "StartupFolder")
        folder = os.path.join(base, r"Microsoft\Windows\Start Menu\Programs\Startup")
        try:
            for f in os.listdir(folder):
                if f.lower() != "desktop.ini":
                    out.append({"name": os.path.splitext(f)[0], "on": st.get(f.lower(), True), "hive": hn,
                                "sub": "StartupFolder", "val": f, "cmd": os.path.join(folder, f),
                                "where": "carpeta Inicio" + (" (todos)" if hn == "HKLM" else "")})
        except OSError:
            pass
    return out

def pcm_fast_startup():
    """True si el 'inicio rápido' de Windows está activo (entonces 'Apagar' no reinicia Windows de verdad)."""
    if not IS_WINDOWS:
        return None
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Session Manager\Power") as k:
            return bool(winreg.QueryValueEx(k, "HiberbootEnabled")[0])
    except OSError:
        return None


def pcm_collect():
    """Una lectura del estado de la PC (1-3 s, la mayor parte es la lista de procesos). Corre en un hilo aparte."""
    d = {"when": time.time(), "uptime_s": None, "fast_startup": None, "ram": None, "disks": [], "procs": [],
         "startup": None, "errors": []}
    if not IS_WINDOWS:
        d["errors"].append("El estado de la PC solo se puede leer en Windows.")
        return d
    import ctypes
    from ctypes import wintypes
    try:
        k32 = ctypes.windll.kernel32
        k32.GetTickCount64.restype = ctypes.c_ulonglong
        d["uptime_s"] = k32.GetTickCount64() / 1000.0
    except Exception:
        log_event("WARN", "PC Manager: no se pudo leer el tiempo encendida", sys.exc_info())
    d["fast_startup"] = pcm_fast_startup()
    try:
        class MSX(ctypes.Structure):
            _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD)] + [
                (n_, ctypes.c_ulonglong) for n_ in ("ullTotalPhys", "ullAvailPhys", "ullTotalPageFile",
                                                    "ullAvailPageFile", "ullTotalVirtual", "ullAvailVirtual",
                                                    "ullAvailExtendedVirtual")]
        m = MSX()
        m.dwLength = ctypes.sizeof(m)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
            mb = 2 ** 20
            d["ram"] = {"total_mb": m.ullTotalPhys / mb, "used_mb": (m.ullTotalPhys - m.ullAvailPhys) / mb,
                        "commit_mb": (m.ullTotalPageFile - m.ullAvailPageFile) / mb, "commit_limit_mb": m.ullTotalPageFile / mb}
    except Exception:
        log_event("WARN", "PC Manager: no se pudo leer la memoria", sys.exc_info())
    try:
        mask = ctypes.windll.kernel32.GetLogicalDrives()
        for i in range(26):
            if mask & (1 << i):
                root_ = "%s:\\" % chr(65 + i)
                if ctypes.windll.kernel32.GetDriveTypeW(ctypes.c_wchar_p(root_)) == 3:       # disco fijo
                    try:
                        u = shutil.disk_usage(root_)
                        d["disks"].append({"letter": root_[:2], "total_gb": u.total / 2 ** 30, "free_gb": u.free / 2 ** 30})  # como el Explorador
                    except OSError:
                        pass
    except Exception:
        log_event("WARN", "PC Manager: no se pudo leer el espacio de los discos", sys.exc_info())
    try:
        d["startup"] = pcm_startup_entries()
    except Exception:
        log_event("WARN", "PC Manager: no se pudieron leer los programas de inicio", sys.exc_info())
    ok, outp = run_ps(PCM_PS, timeout=30)
    if ok:
        try:
            d["procs"] = as_list(json.loads(outp or "[]"))
        except ValueError:
            d["errors"].append("No se pudo leer la lista de programas abiertos.")
    else:
        d["errors"].append("No se pudo leer la lista de programas abiertos.")
        log_event("WARN", "PC Manager: Get-Process falló: %s" % (outp or "")[:300])
    return d


# Licencia de los íconos (Tabler Icons, https://tabler.io/icons):
# MIT License
#
# Copyright (c) 2020-2026 Paweł Kuna
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
ICON_MASKS = {
    "gpu-2fan": "eNrtV01oVFcUPvdn3hiymJkoiBbdCW6kGodGajSZmQRxU7BWuhTTZt3ELlpIqxODO2FcipTQxpWguA2JQSsq1UWxpdUWodBFS5ImkxrFOO/de0/PfTPGybz7IBPBguTbve+d79xzzzvn3PsA1rGO/x+sSaxUC970epLVrQ2QSqczq0c6Q7KXa5K67/psuSnM3yumag4Y2ziOa8Dv71UdcD6JFeU3CeXjzGZGDgScQH8t6/v4HYmBs1tGGTV2ergY4szI8FdDQ8WRkWIdImRpwWjzZKNNffofDMhVk+jDQOsuEAwyCxTKkGiRhCTAwdKdhaeLP1462grJhIwhk7ITlcJCqC+TfhgkOZXQPrG8v18+pr3FkALyVp9f1hetXkDfIvqqallBLNntxZC5qF5Av7XQ988Xz04togrwIhNO0qkX0GtfX94V5uedEcQXRDtJ4dAn2KZp7eOgbQ0pqTAOlXUF3/dmI6TpAi+qb4HT5LsEkjPJJWMefET6q186yBtMRvUi+diYh+JVW3rwLernZYWNZBDshKge9lCgnwMtkj51/VSaMcGyWiPVViPp42cu/SfkuJ0Jzm03jnPOWOufqI2Jkjjm0lNuyxn6jPvQNtc+O5OmUBkHid+79GcQ51MrTSetPkriTZd+ANXSDpoGL0MF5v1q44+SeM2l76QyO85epYrzHb5BVBEywCGHnqenDU6FbVRFAopkQ5XfSPpmv0O/Ab6hAE5QHYalQpa7/g3M3VF62Ug+Sjjq12M7abFn5FoKIahWt/yMS3hss46SxyHp7J8BCsAf8KqRHv6LKveKgMEoyUVM/16kveGj0of5Q8W7ttPuZ6jSHSRz6mkaX7AGtfGq8XaGho2LjPZ/OL/I7acz1sonO6yUEvaAcJKR+fW1TFKCRAK2fvHDU7J+8VvpXRA2aU7SE13L+jY7f8/VjWZvd3ZvqnFeN5KHMVDYQ4Ew+YDOj/n+fCFnUejNd2az2f3dvdVnJ5kvHPmJzo/n22kvEobXdn4pvMltfnjqD8qrqkHHQdWDngJj9oYHMIfs34g1Cx23mlb1HsLB1F+7AHDYOjrXbPTPJjrs6VtzAG0Hw7zkPlhE47A2eDLXk6vHNliWhzVSg5x36jV2RC5QK65cLKwUKTaVY/QFqpl6OC9sYTG69bm6cOMvda+vn9OuEgh09+r0bZWY79WzGj3l/0DOjQywN3IPFzFg678obyX+A7ZrNpY=",
    "gpu-3fan": "eNrtV81LVFEUP/e9N6NC4cxoKH24DNqWaAtL54MyA8FdrVLDP8AKCioc0WVk0EYQpIKWLXRhH2plRFGrAje2KEgrSh0/CHPee/eezps3jm8+3nWeQUH4Yz74zb2/c+8759xz7gDsYAf/HswjstWq4nk9jTnWBigPBILFIxAk2caapO6c+JHwhMU38fK0AcYqHuE2MFNnG1CUcUyaukeYOn6vYmRAhQ7Ut7O+jndJDAp7IUxh3uvpjXvAwJLgYqXCcn1gHg0y5RGdaHDeCCqD4BJt5apapmk+f2lZWanfp6Xhzku0BjRNjKb0CdL3gkaOTMdTtb8lXIWIpY9k9HHQaNa+tp6e9kOWTyH14cpVCOfqS+HggxXLr8arZkjFRcJ9eXoGnSsoKJCGiTgAirYFz9l/P5xHTCIuJ9AaGARol/EhiGXrr1T/4jpOtFVXNgyjSGJr1ZqUNx/O1ncPkfVrtn9bkiafeUw/yngLik29gYOfBT4DODk6eoJBP9IzGjJuiJsGbuo5TutCnGZRy79hpXpJCMppKZ9OOvQC6bW8Bx6K9XUxBmwKza04GeLZ+kRoYxzGrflynqOfNYVRxyKp/bFds8gFl3Ix53x+E+/PC7wDLDYyElPgnO0vCSfifH4dL4+hzlvs+NR84+bCB2FIOF8464yfjhdrSZ/sqwEIdHyhVLh0VM67c/KnD26jLnB16umclaev/XBLxt9CU+75YYM0QIGwsvxliGkg45UQzT2/fjjzyS6Mq3Ef9QRFyvPPv6bA7taBycnhjv2plgIynnf+rfqlZrqh3dokPK9+XddKVFXzl/h89FbTcOd+tTGjD1n194bX+n3KKkQx2hPT3tHZWuyKRMNFIxJte0/9Y62GnKJB7/b6l4nPrYrOlPKPlFtmGtwNphPEDCGOpBqwArVf6TDaM7jbatx0WuA0z+hKXwAU2Du84HX3P5/UZwJKZkLHU34Jt65axSQPAi+EY1kuPODIh0yHA9AWC+o51uddoLKuXMxOELUy4aKPUs44UfDCtlEMC+jDju26X+r+XL/AC6WAwZuK04eSLvGKFaMn/x9zSfkgsL9yD1ddwHb+ovyX+A22GnMu",   # íconos Tabler Icons (licencia MIT, (c) Paweł Kuna): máscara de 64x64, zlib + base64
    "mail": ("eNrtlj9OwzAUxo2aIQqUvT0Bfw7QLKTtCQBV4SSo4gi0cAF2GEiRChJqBSp7Ya6SpeUAIFF20prYarCd2M2zWDLk2/zyfu99dpzo"
        "IVSoUC5Urbsg1asSeKP1tsRALV+PkvjmHdZSzxJw4wlralji+TOsrTaHb3/r8/My409o5HkH9p52RzTdZZEBWf80oC+6EZL8RxZ4"
        "pwXDjgmhzQ7F8YyFJqs9+bVsvOavkics1o8PJdNC3DxSn0U9dqxTB9Q8kifl8eLKUjY/D7GaD8IMC3/NFzMZ77HnMgus+dTxpLyQ"
        "om4eFVfwiSxFcz4/ySssJMuqeZmFdM11fCpdsqe1vEhIN5TBI7MbQ35cKuyaCMwjZAfi3yKw+afZvHhXkxcKwPMWxOZQPrYguc0w"
        "PrIQnZ5vp+NQHhnNpoH+wStU8Pnib8j6Hs4/kPxrtr4k648tKF7+JPkXLODSz2S0B8P3X2h6iys4158fvni7bX3+lLdUGuriA2F+"
        "QlZPD79N/ROOx/D5cXwoO9eKA5tfDyrFrF8oJ/oFVfxq0A=="),
    "bug": ("eNpjYBgFo2CQAm49Ly89bnJ1B2z+/h8Ivm3yI0e36tH/cHBYhWTtTu/+I4G3jiRq1/r4HwV81iNJO+e9/2jgDgd+HaIbvl0JhvPK"
        "wXr+Lbbh5rZd+g/MKYFLBl/5tkEUXf8GkJr1UhAO8ysQ7084hBf1B8R7wQzhSa0H8Tag6/8KtuRDBiOIYwfmNMDkWsBcGxCTMeMD"
        "mPMVXf8VqD8PaQA51eB454HJ8YLTQSWQpXEIquwKRnx9gsr8qGFlmApiHERIgnVNYWCt+QFV9MkJIwAVdsCC+trsRyDq8So4eAzi"
        "P5pxAabigBq2KIh9/Z8o8DoWVxwuIUb7ElHcqcDzASHdDzzxJiOeCX/x6f47gYdAymV6AlZ3986uVUhg1527YHOfMBFK+aZge5ox"
        "JVrBEsaE9INT/i8sQST2GyRTRkj/ZpCqo9hkjoFkNhHSD07HXdhkurGmW3TwGaQqE5tMJrgcwa6rFjXphWFTE4aaCGuRpKLRojkZ"
        "m/5kNEXRCKmFaFIdMAkWR0cWGLsDTdFChP56NKkiqLjA+f//zwtAOUVoiuoR+kHqsPm/Hlkdqv8R5kLcGQoFKPpXgDgrUPTD1CH8"
        "hQpQ9K8CcVah6CcU/5TqBxeDSdj0p4A4HwnpvwlSVY1Nfy2Ic52Q/v3IQYaiH8zZS0j/TJCq72yY+tnBZfd0AtqDX4JDKQ9TfwFY"
        "4mUwPt3qO6GJ4xk7un6OF1Cpneo4WzsdP+Gpawa6/llwqZ8d2FtEYY+Rk2c5qv5yZLnHWPK36C6Y7G8INZMdoZ9jForU//+7sNf/"
        "ILBR4zi0pohhg+hnj3sIETmqvhGmCkf9//+2FwODJMwjH8H16CNYzfxInIHB6/Z/PPX/1xpwuOs9xlb3PNIFJ4Oarzjr/7XysMA4"
        "iKn9mARUUn4t1vpf2FcLweFo/ILWfmtgR2rc+QoTbMFJTP2A0P1hijjpDVg2tyn7Xv/793rfZFe20a7EKMAOAKw0JOE="),
    "device-desktop": ("eNpjYBgFo4CBrfrIl/9Egy+Hq9hQtMtd+k8iuCSLpJ1xz3+SwS5GhH7P/2QAd4T+FnL01yP0rwDxj4cSDY6D1C9H6F8F4q8iPrbQ"
        "1Y/qH9U/qn9U/6j+Uf3k6J9ATv3Xj9AfS47+GIR+gSeka3/Mj+Qhz1+kav/ljhIiRudJ037eCD1MJb0Q9fsxkJJjuPleEqPpExcQ"
        "9sMdfn7CBLU7fcIXbZ+cCOm/gj/erxDS/xW//q+E9G/Ar38DIf2iG37g1v1jg+hoV2cUIAMANLIT/Q=="),
    "wifi-0": ("eNrt0LEJACAMRNGMJIirBhvnDFanE1gYwea//sNxZgAAAADeKN5rJg9ptvvetY1/fXZ/9j8ARwu37hYn"),
    "wifi-1": ("eNpjYBgFo2AUjIJRMApGwSgYREDU0NvLQIRMzYot5/+DwL9zzQqk6xaf+vM/HPycLEaidqNH/1HAMwuStId8/48GvoeQoJ3n038M"
        "8ImHeP26EC2XczS5ubXyrkB4usTr53wDCrRMJgiPKRsUlG84SfCA89P/d20QXJu7/586kxSALOJMyFwmcZYBScAG02YYU6IdmAx+"
        "mpKvfxoo3uYOnH5K3U9p+I2CUTAK8AIAIHKElQ=="),
    "wifi-2": ("eNpjYBgFo2AUjIJRMAqQgFTEpJ133/35/e72jonhkiRqFs4/+R8FHM8TIl63zKQv/zHAl4nSxOlmq8CiGwQ+l7MRoV3t3H+c4Kwq"
        "Qe2Bn+Gqn6xqTo+MTG9Z9RQu9MmfgPb0P1CVj5u0EKLaTY+hwn/S8Gr3hVmdgOZVtiSYI3zx6d8AVvJvEg+mFO+Uf2DJDfj0LweH"
        "sx92yQBw0CzHp9/s+///r0zhXFFDby8DEYTsq///v5vhDQDN1iopKFOx5TzEN+eaFWBpuqpVk8g0KD71JyLef04WIzEDGD1CTTnP"
        "LEjSHvIdPel9DyFBO88nzLT7iYd4/boQLZdzNLm5tfKuQHi6xOvnfAMKtEwmCI8pGxSUbzhJ8IDz0/93bRBcm7v/nzqTFIAs4kzI"
        "XCZxlgEpRA2mzTCmRDswGfw0JV//NFC8zR04/ZS6n9LwGwWjYBTgBQCZTEx1"),
    "refresh": ("eNpjYBgFowAL4AloX3rkybt7V06va/XjJ1Ezf/7uH/+RwJ/tQawEtAj7asGYYm0f/mOA5614HeH06f//LjCLteHrf6zgRTwjbv1X"
        "QCq0gQytM/9xgiPKOPX/BcmHMDCkfoerfrN1allaYXX/jrdwode2uPSDpcMYSv7BvNtiyQyTY7KY9Qkq/DMer/5aqLIHWRxosVkI"
        "C9JkPPoPQZT8m8SFqUB8IUTylytu/RDw0gW7FXGQJPFBB7/+p5q4wsjmNVjBFVZ8+h/hjiMG829gJaV49P+ywpfKgsHR/FUBt/6n"
        "q4BgcTQuA3rAihbjDT8QqMWVKx+BZH+IEtL/CpcDQsDSZRjir4jUz3gbJH2HCV28ljj3MzCUguXNMMSjF6+CA9zhx8Ag8gukv5r8"
        "gu0ISP8W8vW3g/Q/JF9/BDgJka9fBFQWbKCgZHe88m0DRgIS3fDtiiMFhm4AOuqTCPn6wWV2OPn6wfmijXz920D6D5KvH5z+f+EJ"
        "AALp2xycLUrwm48nfzHdBQnfwlnDEczf5f+hNRhR+v9jKBD7CS59eYhzP6Z+hiVg8R784fcMt37Zz+C6KxJfLJn/wq2foQws8c0c"
        "t3a1J3jcz8B6BVLt2+DSrvMcn/8ZGLQhdfQPHHW855v/+PUzuEK9t0gCU457GrRpsQ+3foZkqOkfCnlRJbhyH0KlKsLw6GeIhzX7"
        "Ps+2grdfWGw7X0KF/+Ux4NXPYPsa7sX3uybUlKRVzdj+Di70NR5ag/3FGUfKh3G3306qgUIZ3IbAHcmMcc+x6/5SywJW0AUs6Zzw"
        "tn5bnmHqftcELxy0fIUJlCYsAVt/I2v+vj2Ll8QCidenae3py3ffPDi0qMWXa7Q/MwqwAgASH0ev"),
    "player-play": ("eNpjYBgFowABRDd8uxJKgf4N/4FguzLZ+r+D9P//VstOpv7/UHDDiTL9//8vEadM///3+cwU6f///6wZefoP/4Ia8GcCHzn6w9T2"
        "wJzwLI4c/QyMca9gJuzTIEM/A4PgxL9QA743sJOhn4HB5jLMCbfdyNHPwJL/CWbCZhky9DMwSK8iNTGg6mdg8L1PWmJA18/A1fAT"
        "asDfmXxk6GdgICkxYNFPUmLApp+UxIBdP/GJAZd+YhMDTv0MDPIb4YkhnRz9DAz+D2Em1JKln4G7C1oyvBoQ/ZS5n7LwY8n/DNO+"
        "Spze6QeRfr+RkX4pzD/qeynJvxSWH74PKCm/pFdTUn4iRflmaXrXH8RHOQ3qT5KinPrtB0rbL1RpP1HWfiMhyqnafqW0/Uxp+30U"
        "jCwAALEzhI8="),
    "player-stop": ("eNrtlkEOgjAQRdmAofdAPAHiFbSBbuQCWj0ZyNFgLyZlU+O47QyT6ILF/O2f10ynTeZHkUi0HqmDOaMyZUrTu/7lSU3dlsBvs1+U"
        "syh+9yxhB+Qzj3d5mO89U4/w5GF0wynG5xPrEYaoQmYJZx/pB9JQVIQsA1ZC8xsoMiGrAWvpf0FRI7zwwgsvvPD/4n/dX9/9qWm+"
        "wvenmj7WqIkOkgr29zOcojpufmiR/OKY+SVD2rM8/orezzI6cBdivHk3LeTHNqMfKN3XeH6ti1QSvmhNegPbkefx"),
    "adjustments": ("eNrtlj9KA0EUxjepE0GvoGVEjyDeQEQsQnIEBbFd401E0kjuEBC7QAo9QIhCiugG7ULAZUffJjGzM8/3J4uV+1XfY/g18739doKg"
        "UKGlwigKNbOjuvlWXT67asN5Wz676sB557e50prCPL2qrMXvDs1Cg9oa/M7E/GiyreZLfWOpV9LyxyajIy2f2iTc3Gol4O60/AvY"
        "G3C34J61/AxsA1wT3Ayh/Xwt/g1survX4MY+juRr8Q9g3/eCYP8D3L2HY/la/GV68Dkaxam5cHE0X4uvvtrn0YbLo/na93marE6T"
        "E/zq3XwzeZzHSzw+828PzTeb5+HTHH88QMJD83X2odyFuVvGVgfNl+6DjNB8FTyar4JH81XwaL4aHstXxSP56ng/XyXP9r2Kp/uA"
        "5Zk+4HiuDzie7QOG5/uA5gV9QPKSPqB4UR8QvKgPCF7UBwQv6gNq/yR9QO6/oA/o74/vA+b/z/aB7v3393ze92ve93Pe93uhf6cv"
        "p9cE7w=="),
    "stethoscope": ("eNpjYBgF1AMG06YZwDkC9YuiSdT+/f//7zADWM7///+/liT904A6/k+DchxBnFdE6xUoPfwCpOP/KqhAGJj35coEHWK0R735DwUn"
        "oCLJMIE/U9gIai/8B1P9/wFUqAMu8n8vIQNc/iIUX4GKFSGE/k/Br53pMpLa9Sj+h3pBG69+G7Cit3WHQNRiqKAfiPMr4wxYrg+v"
        "/gaQkp+6DNEgGpZmRD4BORsY2M+CBC/j1T8PpGQPkFH7+jUixThe+bZBlIEhAyT5Ca/+Vcjxjg4g4TCI9EvZB1hwkaufMegUKKl9"
        "XaZOln7utbAk8TOVDP0sO5ASVSrp+iuRtP//qU6qfr4PyPr/LyNVP4S5S4PV5yWI8ZUTqmTpf3BSxQ4iwRkIzOwFMV9yA1k+YJPM"
        "oEp6kcsNdJAOknwPZi4GMTeCWBxg/X5QJcUgzmMc+ntAktfBzKkg5iUQSwus3x7Zif+Vseu/gPBcLlhdEQMD714Q458EVIn0P6g4"
        "FqAA1pMHZitCiqmXjz/9R/XxaRD3LtZSrg+sVBEpoOHAD66oBszPxmb9D5DMOZhDnyFpX4FQJfMNHMgaGNpZD4CVpsP4hggDtiHn"
        "wU6w0C1hNO2MM8Hi11kQmXcppKR/V8KMUvtAqo87WijaORZBrPJHFswGC3Gj2RQEMfZDDitCzOECRPsiYsqjWqi3bpeoQlwUtR0q"
        "cpyDGP2MC+Ah8/75yW2XfsN4tyWJKw8Zy//+xwIOiRJdnga+wdD9p5+FhPKYp+Ebqvbd+piKYkESP3BkNpnq0/Ca/PFUa2xK8gm0"
        "S2whrZBME0bs8lOREzQWwPoTpKASp/wllKIPCzgCUnASl6wy2H85ePTXgz1ghEO2Cyyrjke/OljFJuySUp9BkmfxVqeQPBuKTYoR"
        "Un9l4NXvDlbzGUvcM1SBpZ5y4G9PQWq5B2oYEvGQJB5HoDmnDKmn3rmiCjNDSpn/OxkJNSc9/0BS/xxpJEGTY9AMKUS4OQtrPH6d"
        "ZgcpUISjdkKFPmgS0x5ugGeDr+e2rd57B563X9kQ1x4P+YKtNPh/SZHYBr3hGUzd/xbwEN+bYIy4i6b9oA0DSYAtavsPuOaX0y3I"
        "6FFxOuZMmrdqZluCLiPDKKA+AAB74OCj"),
    "report-analytics": ("eNpjYBgFtAFK+VNWgcGUPEXSdcus+PcfDv4tkyZRu9Gz/yjgmSFptj//jwaeSZGif8V/DLCUOJ1clgGhoTkQv1+ChN9lSBhkhYYG"
        "WHDh162+4hvCxnyYaBFC7OsydTza038hOfgFQvwlkvDPVJza01A8/Bgh8RhFApcBGr9QlH3kgUnwfkKR+KlOXKDv0YKIa+9Fk1iG"
        "PeS/gn3tzQq08D1m/L0DOofVBxwSXzmx6bcAK/MCs8sw9ZeAJXzAbDNs+gPAUmxgNvN2dO3bmMESbGBOADb9YWApmGdWo2pfCUs4"
        "YF4YQf0MDIEn4Bnw3wl/uDDR+hkYJO1CwcBWEkmQBP1Ywaj+oaDfYNo0Awr0G3z///+7Afn6p4FY08jXvwrEWjWI9LM4OrJQoF/g"
        "/P//5wXI118P4teTrx9cMq8gXz8Sn776a1+/rqVAfzSIjiZf/2IQvZh8/eg0vfTD3I1OE6sfFm7oNNHlDzTeMOjBXH6GgKUY8Wtn"
        "BCsKwSblAJbSwK9fC6zIHpuUJLi+38ODTzsvuCn1TwKr5Emw2a83rMIJNrwGKzmB3fCA/0QCPxyuW02c9hU4297bidG+DXcbnLns"
        "PSHd70qY8QZwaM8S3OG3pCeYe7RjSVUAAEtxXSU="),
    "wifi": ("eNpjYBgFo2AUUB3wGoXXdM9cumxmd024ES9pevlCJl38+x8J/L00OZSfSM1sgau//8cCvq8NZiesmyf/0X+c4GWDIH7d7FXv/+MF"
        "H+s48Wj3vo2i+Omp3RvW7z71FEXwfiDOEF+CUPVqZY4RD0yC2zB75UuE3BrsnjCGW/55vhszuiyzy7xPMPkH1li0h/+ABVKtEHb3"
        "CVY+hyr5nYwhmQON718T8aQVzvLPUBM60GSqoOIHVPFHkMIOqMI+FGE5iO1/6hD+loqYtPPuuz+/393eMTFcEi7MWPoLYoAhsn5H"
        "SOQ6w/jC+SdR4/14HjxQLF+DRcKQ9Qt8AIo8hxkpM+kLZsr5MlEaKq1+D8j9IYviAafb/w4oQdN/xRfsae9zORtEheTWv48C0EOG"
        "CUqrncOdes+qoinGBIGf4aqfrGpOj4xMb1mFSMCf/Alkv/Q/UJWPm7QQotpNj6HCf9LwaveFWZ3AhlYoJMEc4YtP/wawkn+TeLDk"
        "rin/wJIb8OlfDg5nP+ySAeCgWY5Pvxmw5HplCueKGnp7GYggZF8BSzEzvAGg2VolBWUqtpyH+OZcswIsTVe1ahJZiopP/YmI95+T"
        "xUgs/Y3QStFnFiRpD8Eowb+HkKCd5xNm2v3EQ7x+XYiWyzma3NxaeVcgPF3i9XO+AQVaJjSXMGWDgvINJwkecH76/64Ngmtz9/9T"
        "Z5ICkEUcJYsyibMMSCPAYNoMY0q0A5PBT1Py9U8DxdvcgdNPqfspDb9RMApGAV4AACZDbZY="),
    "device-gamepad-2": ("eNpjYBgFo2BQASYFC59QDBBgKctGhGb2uBWv/+MAP3dkSOLXzVXx/D9e8HOiKB7tFjf/EwQfM3Fqz/v9nxgwgxW79or/RIKdWA1I"
        "hcp+mOonx4kpzSZj134bqmQ6Fu1aX8FSvxr5cIcPc9IziAHpGFKMZ8ESz03xR5DkCYgbRdAlAsHiL9QJpQ9OiAET0MXPg0T/uhJO"
        "YJLgFPJTAlVUB2zqfDBboH5RNB4DUrCFQBlI7I8KiMkCckotnkAEx8ItVMG9ILHjYKYjiPkKjwPmgR3AhZLlPoKE6oEs0Q2/wNKv"
        "ES5wvPIPJPLviiOEnwVW4I6sXwMutAGeymBhIPIJJvIJEmtaYE4Lsv4osJAYkPUVrn8hVM4HkXB9IFkczN6MrL8PJPIQxLoCV1wP"
        "ldNG6NcGC4iB2ZeR9R8AiawHsZxgrj0vAJPsgmnvgvANwJyvTOjBVwNmC7eAs4EjC1LWCAEVYCFasGwOMU0DoUAdLOCJFF4b8MTf"
        "Poj+KPTgE4XH17cNeEops38Q/d0IoV4Q/xFxpTPzEWho7EGIHQTx1xGnvxsWmu8YsQUfAcBYi4hNRZigGnLw4QVSa5CKwSCYaCQ8"
        "9eG326QbmjovvASRzTCJHmzBF714FRSsv/LgxKpVG46/hFn8Un4HiNoKU7ofnvoQYAru4vuWBkMbuKzEE3wdeEp/QQaGUDBLEjn1"
        "eSBrr8Gp+2EaKN0rg9neuIIvH4fmX7vTIHU44wckJ2MEXzIkhT6Cht/mLxDdK4PgWRISZOuQMi9S6guCVKNP4OlD7gFY4G8kWoq/"
        "j+SWariU+w+w6ldaCNWqkFbBnxC4SAxYAFyeKaKmPufvkNRtgBye+u/Agt9dGFAKJXCB6gBmSkElrCCe/WyB1rL4DBb+YgXLhWBb"
        "4hH6ofWR4Xsw75sjeuJ1/AapOI2gfLCnUxC5JwlSUr2CtHK8MVO/909IvQAJFn0wxw8cfmA9r/VBteBTSDiFYss+oX/Akk9BVTTP"
        "MXCNIokovP//XNGyHBLy/xKw578ESLL41BtVfhfM2g+tkT+hprIcXBk4Gy05wmr7OBTRStwlAGoLay5cvOAvXPBfCb4ipOofQvsm"
        "dqTYuQHL2y74y6AgaAPq/486ZpQK3GvK4QuHp3ozESrEuFI2P/v95kid9Gg/YxQwMDAAALJFZP4="),
    "app-window": ("eNpjYBgFo2BQACn7UKKAvRQWzYzBp/79JxL8OxmArp17zX+SwGouFO0sO/+TCLYzI+uv+E8yKEPSzveBdP3veRH6w8AiuzSIiyfN"
        "PWDloQiRXhD/JTexEc3zGqS+GyGwFMTfAApHR2dWBiQaB9gIUr8EwV8F4q9iYBA4////ZWEEjQvA1KPz60F0G4ImVf9CEL0CQZOq"
        "PxpEJyFoUvUz1L5+08SIRJOqn0gwqn9U/6j+Uf2j+tHqLyIBev3VA+K/4iFWOy96/RkKrpD3aBGnXXsvWHkwkoHvSW8/vEN2bhnp"
        "+kuQncS8nVTt21DaTwxcq0nTvpILPVQCTxDffjzhjy1cJe2Ia7/aSo629UfBIAEAcGyFdg=="),
    "power": ("eNrtl81rE0EYxpttgjSIrmgSY6oHoaUGgkGtCCqhqLQiKlgUJFKKxkq9iF4KltK7olQPSYwitb0VRP8DD6KgqBVNerBqhXoxe/CD"
        "tmltu+O+70Rw5zNG8JT3lud5frs7O+/MTurqalUrWQ1Y1sA/4EniVLJ6fhT40er5MeDH/ivvSY4MmmLeHBxJenR4xiHGvSLeO+78"
        "yKgvYNwBgrSJ+Da0coaKzxEdTzIKvJtGFM/vVJcU3zKDgbch8fsL5dGeaZEN/hX6rwOy+Qu8wcBLySs4hW5xg3z+IxZGTgpx33vw"
        "7MOq/jlogzLpE/EpvPZtdf/R+e0W8Y/BKTWq+cgcSI8EeOMyONd1/X8DpOUIz1/CJ4vp+K0Yu8jzD0Gf0K8/bIL7PD8F+hU9fxW0"
        "Dxxu2oKZFfHYJfZqlm/FcUX1fAyD21g+gfJaPR/C4G6Wb0fZr+dXYXAfyx9BeYVbTIOWdmt+DB5i+T0ob3KL8ZLTkXG3thmDu1h+"
        "I8p7GTWeTjN4eRsKs3z9Isjn9Bv0ecgt8FtAQdJXbD3ALYrXh0D/7tPh3m+Qu8YbHTiu4zr+BMbaeaNhFoxnOv45pGYbBM4tvPJ+"
        "NU7bLCuymnED+bhShfsncftoEpq4A5AhFX+TKGYptoBL84wc70F8Pio77aC9eFSGH1vCQL90bl+gv9QnuftP+n2S90gz/b6Quybv"
        "rRmmXrFJ8X520i8o+XKaaXAjVaTOjx3K+e0o0RiZuvzHEgv3fyrLcwc0/dX6uZwkdj7b25lIdPZmC/ZvbXq7dn2FnxJpPVlfwQnM"
        "6LLE9NcL3srOcMHcPE+XsoHKT4FmT95Nv+tb93dHT0/07L0JHIhVGE61VHmArQ8Gjdq/mFrJ6xeUhLM5"),
    "x": ("eNrtlk0OhCAMRjkSxxgSIrfjqkBcMBocR4V2+jNLvm3zXojYUmNmZmb+ExujVdRtqjV7uO5zrQkRxLqlgAJf9nr8wYOChmO8zYjg"
        "wDP2AV6pCUJfckdpQS8AFNBwUEDFAQEdHwo4+EDAwzsBF38I+PhNIMEvAhl+CtYiw0+BFL8KRPgmaGevqww37sMHGf49f1DhIoG7"
        "31+Q4WVBJhIFR0caBZcIHv88V9C1DE8w6DiOYNiwdAHQ71QBOC5oAmTaUATa91P7fmv3B+3+ot2fZmZmWHkDxszwbA=="),
    "cpu": ("eNrtlzGOwjAQRVOkAqT13iQ9aXwIaHKWKDegTIcglL5MToBAooMDUBA0awciIxjjMcOiXSm/+on9ItljT2aiqNevKFsV4uJEscqC"
        "8RwA6ti4uNY2D+X3GgJpnDRuH8obCKbGTVv7GX6UTq5qoZlxs9Z279ORm/6uzuBVsxQufAskbRwfqICoJb72M5VvhhgvgawU42lx"
        "snHteTeflOpOZRLAJ8fHmB0TOl9iQS+f8Pmhm9U+KoxXltc63GakzM6i8gAZenMsv7Obt8P4yvIFxis7rjC+sOOiDufr2ywQyy5P"
        "kXid12T8JH4+3hf/f8cz948bP+754Z5f7v3h3l92/nhz/uLmz/7/9QKf0uuHMcYPTrz6JVpQ+Tm+NLGh4esvx96IReOnT876UWvo"
        "rV/Hg79cf7+vf+D2L9z+qRdNP6/4FlE="),
    "database": ("eNpjYBgFNACc6i6JDR1TZq5cOXNKR0Oiizon0VqZbQqX3vz3Hw38u7G00JqZoGaOoIVv/uMEbxYEcuDTzZ//5D8B8LJBGJduptKv"
        "/4kAX4qZsGqXO4Cq7ufdMwd3r1mz++CZuz9RZfbJYtGu/Bgu/+PE1ERzSUaEHKOkedLUkz/gCh4pYmhnPQeV+7AomBu7/3hCFn2E"
        "KjrLii6ZBpF4XMSHL4D5iqEBnIIu8xAsPIeXUATzzQMrfIAuDk4w64lJX5vAyQldFGzqTmL07wYrxar//zw+Qrr5F/zHo///01J+"
        "vLrLnv3Hq////49Lw3A4gi9s6Se4Mpz6geDXmRnJllJIqZRJyjJlxtlfyGrw6Yeacv/M4d1r1+4+fOb+L0xZrPq/E5N/vuHWH5//"
        "mHD+TcKtP4yBPWDeK9yaX831Z2cIw6cfVH5Z5C++/hdd699ri/LMweUXIf2QckzVKb6mY9LMFStmTuqoiXdSZYdLEaUfDxjE+iOJ"
        "0R+JW38jMfobcesfzf+j+X80/49I/e9AgtOI0T8TpPItuugR0vL/IXTxVNLyfzJG++0sKfn/FAuGrMIj4vP/Q3ksxsvuJTb/75HB"
        "3n4u/ExM/v+Uz4izcUhM/hfCF8BE5H+C/RcC+Z8ogCf/jwJqAgDc6/MX"),
    "alert-triangle": ("eNpjYBgFOIF0TG1trDS5uuXW/v4PBL/XypKl3fXtfyh440yGdo2P/+HggzrJ2lku/EcCF1hI1Z8H0Xj7DoTOI1G7+AeQrr/hDAwR"
        "f8E+ECdN/0KwrdNAzGlg5kKStNv8A+l5LQRiC70Gsf/ZkKCd+TzYzhQILxXMuUxCEOaCdZxmgvCYjoO5OURrF3sPDjwzGN/4D4j/"
        "UZJY/QvA9k1HCMwAC8wnUrsVOPDeiiBEoEFoR1zgnQPblooslgYWukRUEOaA1Z5hQhZjOgEWzCZCu/AbcOCZo4oag1PhOzHC+ueB"
        "bZoJ4RhMm2YAYc0CC88lqN30L1LgGXz///+7AXIQWhLQznQKbE86hDcNngkYGDLAEueY8evPggQeVNUqEGcV1OSTYKlMYgLPggFT"
        "P4MJJAhF8emfC7ZjFgM2/QyzwZJz8GhHtwJVPyQI4Y7DEngQL2YwYNfPkAmWPoszCDHk0fRjmI8KoO5DimI0/dDEgSsIMcMHXT96"
        "+OINPGz60eIXS+BlMeDTz5CNkr6QQTqW9LkCJLQCS/pOwxF4aPmjHiRWjzt/IQGs+VMAWI6fF8CTv9HKh48S6LWooyN6mSX2Dkv5"
        "QkL5hLV8I6V8hFZOqQxElM+1r980MRIu33HVD9Eg4SSC9QvO+mkhRvxjq9+g9WMuplfB8d+Gq3ECq18jcTZxQPF/WRhn4ygSwjuG"
        "u33A4ujMirt9cRTSyCSjfQJt34BDzA7MVCFNvxpYE9jN3mAmN2n6+cCaPEFMbbyFGg4AKQc0QUx2cOL7PTEylGgQNRncsn7FBjar"
        "+z+ZoAOanJ6Sp/0JrKi0/UqO9i/W8NDQu0W69pu6SMHJGr717h/i9f65uyWMdbR7NwoYGACvhrC6"),
    "clock": ("eNrtV81PE0EUH5cEbrRSbBDuTS2XHsGTFkg8kHjnw0Q00GpCoHqUtPRAKIoHCSucKQc+asvNUPB/aCx6QEwsCBgggRZpNyGszswu"
        "ndmd2R0O3Jjb/N77vZl5896bNwDcjOsZDe0v4rPz87PjobaGq3KlDvm7Soxv0+2SOPtObFs1je3RejH27clTlTlOJ50C9Cd/VO7Y"
        "77VjO5OE+lk2k0plsmcEtOSwpDf/1BXLyX6P5jLJM5Aq6/iWz4J+/0jTyg/V0ZK6Yd2lR618+l+scjxYbRZWD51obuQZaNZW/3yX"
        "LW9cxfJD9hGc+OwXb25xoypygVR+MJ2IPX/+lMRGDg5GyHnfOb4F1r3j1Sl6N4S6KQN4Bz3mqMNhQ60G5iA0R0ERpLZnOsF77Do6"
        "SxYhtkj7ADtxwpgyKOaPDZ5n8EFjAYJFQzLFkNVBYM8HYaQ6Su8qj1K0WoRfswPRnSoS60A2h4AIHwwj5QAJyShl6sT4LgXCUySE"
        "ilUSiPFBGsIbZKlEO+oX5YdQpLkrQDvie0T5XqMDXqJqI4nypRLEgxXgLZxngSgffIV4vDKfgfN1Dn/ZjK9D/GNlnoDzNIevPDbh"
        "KxBP2PNRWKhKpx0f7X/NzPeX2Qa+GPY/wfEfeFRSWUdA/hu3vz+OAdP98eKHY+CeMX5w/A4AQQOm+MX584ldtTsV/KD5affnSJ1p"
        "dv5SBmSL/G1j1w/KgEwXsIcC9evSwP84KPnp+kXf1qjlBoBfli+P/wqpRmmFelS/Txrt+5MmXL9dBvgdsrpq22VJGdUQfNrru4/w"
        "iB0fPxS7tSZBL34/n1nTn+P3s4shWsbvd58lHb/fC8z+YQvvIML1gRTDq2/WMsU+rX9Z5dxCU0brX7wc+61a41kI15iFNa8LWv/U"
        "wj1eq96/7QwbcsEV/q2JDlss/OPb0vtEJR3yao6o8oZWFB3f9Frej2OJaFbLuUw6vZYrE9BCrV2A9Ozx++fdLoEG3DFRZLOLcYfY"
        "D8AVzZvZv6KuK/xfAlMbJDn34cEV/i94uAPBsZlEYmYsGHDf/Cava/wDqse5Cg=="),
    "chevron-right": ("eNrtlsENgDAMxDpSxgCpgu2yatNXQJQBEEbi0fPfVtVPrhQhxLeYuxG9ZUZ973ue9Mp8ELCAgaWNwK6AApMHar8CYTDgP/nw/ev9"
        "f5t06ZPo9H7S+033A90vdD8JIR5xAMIHBNA="),
    "stack-2": ("eNrtlrFugzAQhhlS1BegEumTFLKQ14hUKQtrnwBl7RRlitQ1T2CpUoaw9hHYutA1kTJEAqkTbRpwjvPZ2DhbuQ3O3+/zge/OcQYb"
        "TGL+8nBY+r3pVVn9WrnyLeieCoDuoYBoQwVI57mpwsPrlf56ub97/uSP32+PhvT5lYECQRsoSGhNhVbWYhe73VidyelJRWOF0xR7"
        "sw4aKWTYV9SOY6RKcHSslxXYw3hs6URGT1K+iGGft606FABdbT3R//R+9X8I+QmgV3JGuYIOLVfQpWkFE/ps4Q5kMgxB1nahAptt"
        "FuNGIa0ISxt6vNjMBDxp/dfwFCjyyz1JML9HN6MdA9+7uWV7mqdjQHuTfELczosCQRPxO3PqfgfrdUDVhznxAZQ1RlGbNBS0aKmC"
        "Nk0qGNFipVRXVVA/WJk1fqgg0m6clcwj6xdfA0/RjrzWZpL6mZMxiG+L7vrNY8B7k/Wb6h9/ChRN9A+6f42iaKTXv6z7p33/tp8f"
        "7OcX+/kJx2C2t0TBkLafX0EMPfa+zfw+2D+wHx9EFHM="),
    "brush": ("eNpjYBgF9AZS7r1Xr4STp1codv6d/2BAhgH8GXt+/4eBK6TqNpn/9T8SuEqabpc9/1FBDym6jfb9RweuxOsWnvcXoe/pggVgWpxo"
        "7REv4ZqfdZkzMiwGsW4Qq5tvOVz33gAWoADTcxB7FpHaDW/BdG80g4jYgHmRxGkPgsXZKTuYUD+I+1OAKO2l0ID7lM0EE2IDh8Z2"
        "orS3Qi3fJ4sQCwGLJBOjvRui+08DM5LgIZDQZ14itNdDtH/2Qxa0AIvNJkJ7KkT7E30U0e0gsX+GRIQ8JOgeKKGIOv4nMvTU/kC0"
        "y6OIMp8Di9oR1M5yE5rkZFCEC4i1vg6W6t76IInKfwbHhy7hVPsLnuj/1SEcdfA/cUkf6k0omApLe81g7nNBgvrTwQof74IZABH1"
        "g8RICOFy8hVI3V8bhrgvEANqwWUQhLOY2IQ3E8jSvg9m/vVmYFB9Bmbe4CFs/TuQwnei4LriKiQWZJQegxlf9AhbXwVWWQatbCAu"
        "OPgIkpX88GlkdZ1y7NHPFz9BKl/DcpjOF6SoKMCjmy33JZLKNrh4PEKwHo92g9soxfu3DLjMbkwzsWS3L+gVxDQWiIz1A2hCbMCj"
        "3fU3RgUDSTYSC/5BeH/j8eXW99ByclVRdO6hn1ADMhh4qz9C2fhDHuLFP+2QUpkp6ikkDDrfwtxyXRmfdjewmq/uiCbGeRSf/Kxk"
        "wZtiwBnlH3LGkHqKpP0EgUTHD/bwGhSxKLjuF4lMBBJsGFidKYoYEzQQ31QTLuqrwfU6I6rgYbDHy4mpKKaB6yg0wVyQ4EuiqrmV"
        "mN5nYIgFCf4gSv8qkNJV6FUvuPgnX/9akOBRsvULgov6iWTrh9TdzuTq9wJXfy9YydQf8Q1sfRYDOfoZLTZC0t4NVhL0P14FBQef"
        "QRP+Jx0GEvRjgN/+DJTof+tMrHZI+kcD25WJb18bfEfT/HMH8ZaDDZi2CgEmV4Xwj3YS6QQAFlKBIA=="),
    "sparkles": ("eNrtVr9PwkAUPkCKgy7CADvI2v8HdCAhYUETAurCv1ECK0wslolRCwkkOok6EMMMAgNhYTx7P9rSIvT6GhfDtzR9ve969+599z2E"
        "jjhCFNXFouqDnsE6MnB+i/BbcP4H4Y/A9DKmKLmPlBVFdu69+Yk5PpouOZA3GG/sE1SxDYdPQSFDFFtobufPD/I7ZIgK5/fJkB58"
        "/fRnM2f+3g3yyCV/aTYs5YyXWPzW7fTu2bjKzge6gjc3euiL8cchWP3mjH1egfST+Db40zhAv5GhdUqDiGeNnLYpc7Wmj7bXCRL8"
        "7/kCew7jXtihHN97DaEGL9SiJMpOP/CDw09hhCSNv0zu0gJ6V/sLM23PFyQW1Sy19NWd+8Cpdwu1MItK9e3oRnbRO8cqb8Xzy60P"
        "ihh/XTDDgeJajG9ff4Nn/EwVXb+ev8eeWbZYi5JY7MUMzHqH88eQqoyNCfQMnr/yl3E5KVoBwesZ49RRoMM1lA16qcD4gNdvkT27"
        "MY8CiDD9LFnmWyeeBbit3653ur4F86qfxkD+f2PwszD/lyb84IJA/997fwv6/yXjJ8H+T0t5Cvd/6p8a3D/9+rff/sFv//J7/yTs"
        "//sg6v97Ieb/f9e/+u2f/fbvR/w7/ACQicYV"),
    "rocket": ("eNpjYBgFo4Ag4HBvWXrs+c9H+8tVSNfMk77l638Y+DNHgjTdkm3v/qOAZ+Yk6Obq/vEfHXwj3gDnO/+xgKdEeoF54j+4no/bp5TE"
        "1VyAcGYRF26bYZpfdTmwgoUYM3+BA1GZCO0SZ6G6b6VzIkSzwEJlRNh+HqL7Rx0bsjDjRZDgfsJ+hzr+vBaaRB1I9AFB/RMg2rfy"
        "gN1iY8MNk4gHO4qQdleI9jnMQLbgwr/AIFsgAJEpBYk/J6CdExLv21hA2h9AzLoPMWA6iH2EgP52iN/Bjl8Ii8X5YKldIOZi/Nql"
        "wbH8QwPs97/wrAMKA7bPIGYjfv1tYPX1YLYjIt3agFI0mOWMx+t+nQe+gNTcZkfXbw3k9oIYn9lx6dab9xGmOhOajv7ABH5zAfPj"
        "GxBrEw7d8svhnv3/Dhbj85HDLxvMSsWuPfEjUibthIkK3IcI3AXGH/tdEOsNF9YUOx05j58XgEsILAR64c88fiCzESzXjE07y1qY"
        "1veb6pKcWJDluKHpV/snSP67ODb9M6C6TwThDFxeSPHRjk0OEjD/30TgjlmWHZDigBOLnBI4yv9fkMKjHZKQ/zlik9wEsf7TYltc"
        "2vkgtv/vxyqLqCBuxWJVoH0JIr2RGav0FaSou4JZPHM0/4TIneTC7jqnT0gGfI5EKwqz70JlTovh8p5wSP3WLzAD/tUzImQEOt/D"
        "xNdz4cu1ai8RTlgKTwQs5+Gm9jDh085/HTn9LoG5wAkmctMRf6EBjcJj0Oq2DiqcAq0Gmjjwaw+BqOtgULsNcW04RLwBxPnSRKjK"
        "5HoI1tUCCspjkLQEySZbQOy9BOuLDEh1AQ4hYYgLroBj/gOI2UZQP7ha+yoH4ahDYiwGyAwDs7wJaTf7j2wN4wkw9waQdQZcInAQ"
        "0l8JLuCh1jO0wAvcGDA9k6Dzt4OUHYKwmTpgUb5QDhyZf7UJ6n+OKNcUdyIaLZchaYlwbQ8u5EExrtD5Db259F6WcCMPrLA0uu0o"
        "rAJ4jigRohmI1I8EbmrsgDGnEdFW4kbTvo4XWtT//7+CiZi22ndk3fcDEPlhMjNRbb0NCN3nUsEFtAioRPqcRmRDVXQDqJ37++mW"
        "UkOYkOOVbxsVSWkqi0swjvZ0RhgAADrqpwQ="),
    "arrow-back-up": ("eNpjYBgFo2AUUBcYTJtmQIF2nx///38n3wCfn/+BYBpl2snWD9X+g0z3e34Ha//pN6qdztor//3HC15cXBkvjFu7GgHtYPB7lhQu"
        "/Y3/iQJfM3Do9/9PJJjGgt2As8QaMBW7fsZlEOlnaaFYQc7E+1ADcHiBcSpE+iauMGKKegoJAykyDWCQOg9WMIuBbAPALvgtTLYB"
        "UWD5OAZyDWACB+JKnMmQcSbEgOsCOBRMBsmeYyBoQD0O+RyQ5EsGggYsxCEdCy4dGQgaEI1DthQk+QBvTmase/26FpfkWpD+o2RX"
        "LoKfQfonkq2/Gxw4zuRq9/oDLopYydQe8Q1sfRZZmhktNkKSxg1WktsDq1atOvgMmv0/6ZCq/TtKGepPqsOnIWt/S3rYI+vfrkxG"
        "cwjm/p87nMlsTwHDb3JVCP9o03IUjAIqAgDDmABn"),
    "toggle-left": ("eNpjYBgFo2AUUAtwO+dPXrAKK5g/Kc+ZC69mjtidP//jBT93xLDj0s1a+Pw/EeBZAStW7WZX/xMJrhhh0Z778z/R4GsohvZOuOSX"
        "M1uxh9/Ws19gav41oGlvhkp8mmzNgjt8WWynfIIqLEKRiIUI/u4TJBS/Qv2/wUr/eCAJqnwGiz2xJiaFuL4DK36vgBDaCRa5K09c"
        "ElN9CFa+DC7gAea/VSE2jeqDw/GfMYx/EKw/AMIRKD384uejVYGMeAyIAGvYDeVpgHkbIZyoN9AAPqWMx4BDYAeoQjiNYPWGYHbh"
        "P3g6eKODW78lWEUthHMUxD4JZrr8RUpl93hwG3AGpOAQJNv8ArErQUymyyjJtA63/mqQ/A9wUlMHq7UFMW0gEVEXvRDsjce4w9Ae"
        "rBIcAM5gpjiI2QDO4rpAVj1YUAunfkmwvCOI6Q9msoGY80CsPSCWMFjQA6d+drC8P4gZQKF+iPsl4O7/pQ+PU01i3A8JPzsQ0xrM"
        "fFcfs4RQ+DmAVYJTPOtPRPxdRIm/GtzxV4OIP4Yj4OQKZjr9QdJ+hxu3/rMgBQchbLCv/0PKxAKk9KuNW7sJsvsgAbAJwgl/DdV+"
        "QglP/tkOzj+wDH8ArAFapvIXH3rx88Fyf8L5dx+M6w7mftYntvwwgJTDznCBHWD+AzXitKs9ACvfghBR/gCJeFditLtBy09FJDEP"
        "SLz9mS1NSLfIZKhSNxThIljNNM2OFbdmNofpn6EKC9CkGuAR//XcNuz117Zz3+D1F2bREvKF+PrzSzAWxxmeIVb7RewxzRhxlxjd"
        "j3Nw1rBsUdt/4Nf8fVsUO9744XTMmTQPe/jNm5TjyDnawhwFo4B6AAAiSqif"),
    "toggle-right": ("eNpjYBgFo2AUUAtwO+dPXrAKK5g/Kc+ZC69mjtidP//jBT93xLDj0s1a+Pw/EeBZAStW7WZX/xMJrhhh0Z778z/R4GsohvZOuOSX"
        "M1uxh9/Ws19gav41oGlvhkp8mmzNgjt8WWynfIIqLEKRiIUI/u4TJBS/Qv2/wUr/eCAJqnwGiz2xJiaFuL4DK36vgBDaCRa5K09c"
        "ElN9CFa+DC7gAea/VSE2jeqDw/GfMYx/EKw/AI8OxuBVj36+OFzCD+FGgDXshkpqgHkb8bn4DDTU34RDBA6BHaAK4TSCpQxxa9d9"
        "C08c//LBIpZgTi1E+iiIfRK3dt77SEnvjxNYDOygQ5Bs8wvErsStvwEl7V5kAolVg5g/wElNHSxsizvsnoAdviC6HhLxliBBezAT"
        "HADOYKY4Tv3aYPk6ULz9grEYJMGCjiCmP5jJhlO/J1genLD3glhzQSx2sKA/iBlAlH4hEHMfNv0Q90sQcH89kGWA1f2Q8LMjFH6L"
        "YhreI8LPAcwEp3jWnwTirw4l/s6D468GEX8MR0DsU7j189xFTj8OYLGzIPZB5PRhhNsAnTeI9JsHFjEBc2og0pAA2IQn/yifgmp/"
        "HQIR2A42C5bhD4DlQvHl38CVD34+P1DEh5x/98Fk3cHcz/rElh8GkHLYGS6wA8x/oEacdrUHYOVbkPz3ASzyzpUY7W7Q8lMRSczj"
        "DyRyZksT0i0yGarUDUW4CFYzTbNjxa2ZzWH6Z6jCAvRC4h+8cju3DXv9te3cN3gyqMMwO+QL8fXnl2AsjjM8Q6z2i9hjmjHiLjG6"
        "H+fgrGHZorb/wK/5+7Yodrzxw+mYM2ke9vCbNynHkXO0hTkKRgH1AABGeKib"),
    "settings": ("eNrtV8tPE0EYHyiJYAMkChESw+MgDyMFiXgQDsIfoCgBLrwqCcYTUBOCeIKiCbT2CuFRaIEzUEQoJ3no0Qg3lKjhUSi0JtQDJYGu"
        "O9/MdnfH7aat4cZcdr7vm9/uN997EbpcF7aKDIODhqJo0bmzAY5fgdncqOA5+xxdh7ejgF/b44JrJyVyfAcnWeaI4XHbcPflFbCB"
        "Oy48VIJ+3vt7y3YfoWb4rgGhdtjoESqxffN65hrjVeD5G1Tf1aVz/DjWIqT14d25czVAROv5oeF/OPkawtwRhukL9YKEDebkURpm"
        "p3kY9nqIKzQx544fEn65jxE0KOPfY9lZf90iuelagSAo/ERwzjrzGX7OKeOPsKyf3xR0Toz1PIgRJTFlRttkp47fmcGbyvgDFd1k"
        "d3Qpy36Ajup4Jz6zpSwbh0sWqiY0HLEqC4vBbp0iI7nWODZmrE0SOa8BXxLi7StYOCFQ2ZOnxOynE1kCbxLTK6qXs1HixanocP9z"
        "yrSpmEjTDDFvJJRJHjJ9hNsLufBMo1AuOn6Rk2VANjMhxxENSmlBsqQy8Lwdeu4zhE02Vd41P+8iu5NM0UT82r8jh7uFmNeJduJ2"
        "H/Evi6kkhcwOAp2QC25ZUXUIGUdSJhk+v3uTCDNABT9xY7mXHp35x/Ocb+gGoWuBfCyInwJZTYi0YaJCQNIXoEYFDFqBBjPvBRMo"
        "1iVxDEJX2+BzrSJ+ENPLIm3F9IJIL2J6VKRXMT3A4FfCx68xeAPo3x5Sf+hEPQKpNbD636X2G0kjdA2QlYK4Smq/dCupsgGdxAGz"
        "1Cke4r8k8J8rgwgz4fP+RCAqBP9Ny1rtgTx+Jkj0PYnlla8ifXScFAAhfg5y5L1aHr9ZfhqmHxbom08yRMvxazuHSYAUMw3hUiD1"
        "bP60ALuMftx0XSF/9ecSM/fJ4W8J9w3kb5NGuQIsifdEqOVERJ80UybYZTFU/VkT8wyb3U6N4LdlCLwpTH8MAb8HUdAhMhJruq3W"
        "7upEkdOlVj/tEBYFUdfvn6qXk5jou0r/qgujf+2p9E8TLiddU5O9ZZL+iUp77VOvcMGwgPvV+ve7hiVi9rVgghTRqHPWW6B/O8Kb"
        "H3zlhF/BjjX1yvj4deacB9I53cuwv1wJd34axtxRVq3Q43A+1SCw7IRc8OH5DV56tiR0jq95Ku6Jb3B4tjdHi4UEbEPoJWwa+flx"
        "bNPlcdTHhzm/HoIiq2RsdGsiHoAt0jubIp+/U3f/b35Ht4L/D+786P5fZsj/y3ROtH9AhW0DA626y//IC1x/AVLBeGw="),
    "folder-open": ("eNpjYBgFowAIBEoPv/iPAK/rGEnSHvn2PxqYSYoBhf/+/6fAANe///9TYADTpf//KTHABqz6bV0oDIRdJ8mABpDan7pIIpIkGTAP"
        "pHQPihBJBqwCqVzFgNUATPDiUAk/Yf14DACmrnDC+vEa8C+fsH68BvxxIqyfQfI8bgMuMhHWz8DiGIoJ6t6BDbAiQj92oP8LpL6e"
        "bP0M+0Dq55KvH109tfUL2ITiBcfx6ufs+/qfCHCaB7t+9gP/iQNXxbDqL/tPLJiITT/7G6L1/xDBoj/kP/FAH4v+zSD2J24CMSgJ"
        "1m+DqV/8F1rawg68wfqVMfWXgCXsCOmvAan6yIip/yKIeY9gobcWpOwgZvibgK2vI5iC74GUTcDUPxlcOCkRrGzB1V08hn621yDW"
        "XoLWO4CdqYehHxL5cYSrW3DyYcXQD478zzwE9S8CqTuDkX+IjHwGBnB9OxtDP5GRz8AOticbQz+RkQ+NZSt0/cRGPkMqSN1fRDAt"
        "BfE3QCL/rwJh/dNACm8g+D0g/iuhN8RFPgP7A5DC5QiBULDD7xIZ+aqbwArTECK87/+TDL6KIhlZRrr+NmQnMW8nVfsRNhQ/ca0m"
        "Tfs2PvRQCTzxj2jd56KwpTFJu1CigLP0aG9jFAwSAADGCXcN"),
    "file-text": ("eNpjYBgFVAS8Yb1LV6GB9VfuTiNON0vlh//YwWlGIrRz7/iPE8wkbADj2v//KTEg6P9/igw4BVb2cj1a8B0n0gCpfyBFu7jRxcOI"
        "dIEjWI06A279+A0IASthxKf//yw8BkDU4RK/AjFgLhOZ+sUJGoBfPwNBAwjoZxAjYAAu/cFg8dDQ0JRHEAPWMpGkXxsjJZ4lST/z"
        "ewwD/AnpN5i2atXKegEIJx1DfzsB/QbfwezzLJB8ORNdfzIB/dOg6hyhUt4bn6LoDyNRPxIgSj+q+0nXjxp+ZOjHDUb1E6O/9jV6"
        "kntdS4L+aGzlfzTx+hdi07+QeP312PTXE69f4Dym9vMCJIQfi2MoGnBkGU1/dAs/SuOP0vRDafqlNP9Qmn8HJP5xtZ9QABNYUQg2"
        "KQewlAZ+/VpgRfa42497ePA27/eC1PyTwCp5EhLQG1bhBBvegJUcx2544H8igT8O160iTvsKXL7j2k6M9m1cOIOHuew9Id3vSpjx"
        "BTBPSM8S3OG3pDuEZ7SPSVUAABAYlDM="),
    "player-pause": ("eNrtlr0OgjAUhZmBxLIpj0HcYHEysMukvpJMbgZceRn0AQwm4kvwk5qWNrSNBUdi7pluvp6PhO0YBgQyo7jRjiSwRWgHFEbulL2+"
        "Y5Y2Qxw6147TmzeqRw0eUrIPOE8B1uGI7ryxmKynVwlWSO8fpSZuLfrvnUz3ev8sN3FA4EaBid7PyXtOT1qNyRXTU30HH3zwwQcf"
        "fPD/xE+UqeATGCjwpPcP3/aL2fy8X1AlNS89TSX4WowMsLAWmg/WRKW437ajA9AreLEZ9iNKW04Lb2qBrvr96psitNh+XcK+h8wq"
        "HyxRx10="),
    "circle-check": ("eNrtV81PE0EUL0sCtxZbrFDuTS0XjtSTFkg88BcgmFANtJoQqB7VfhwIRfEgoVJvJuVAsLJcjGnB/6GxiAliIiBggIQvS5sQVuaj"
        "u7OzM7vbGG6827z3+828fV8za7FcyeVIU+ejRGpmJjUW6miqlit0JVckQr5NdQrm2dfjG5JGNmKN5tjXJk4kppxMNJig3/8jcWWn"
        "z4jdkCHgxXxufj6XLxKqOZsuvfVnBVjKDLhxyAT34Hypol/z6tBv7WPU+rBdbbGPVEK67+PT/yLIwVCd1lg3fIjDyNugFZ/+uZlt"
        "d2WRfY/9CQ3o28+f1XCrKnIOIT+YQUSRP+vXi2/gDGWBlXd0er9+fgPIg15t1aGyeW5UIBEI29Z8wWsUOsMuEVAQx+mWgTV/0Gxc"
        "364jgDymmikOdx0y019hCI2pvVqHLVpnhl+/CbCbtaSuC+45bK7BRyDYT6qSsGXsPEbNi91dJTOOMkBPkgA4rDJcegqY78lrESyX"
        "yVEJPRrQpUvvZUUIVppTQXRCgFuXLkVkjYcOwGM4bQRd+ooy/IRToAgqmJdgnSdIbclkG0UnS+sr0CSU9TRYLxH0iwNK3ZD+jkG3"
        "LAHVW2WdBmuRSme5m0e3LABd2oB/sQGHruFD/xcJ/9G4LX9i0y1fKP/H6fjdPSVm/ncXnRMYvzG9/HWXZbrmdG3+GPUje6A93XKT"
        "rh9Uv4MqEPZghXH3a+oX9c9HNQp6wDgdh79AaqZY/dtRKIo3GHRG/3ZUMz/QALvzn/NL3W0x8w48gdCoWtkI5/ehy5jegua3g1K/"
        "grtmje+PnEQVH759d6ghwxF0UWxZNYY+dH8+0Kc/RPdnD8P0Ad3fAV06ur9nme+HNeRBhBsDIY5OX7UyzV78fslystCSw+8XD2d/"
        "H354HoXrGWXz9Ai/n9q5n+ervN82R6hecIR/Y9Neu058vGuVqVEWQx4ciFpPaEEeJ6se3fzY5ojBVSrkRHGxUCJUs1ajAund5r+f"
        "t3pM9Idt/JjNPk7YzDW4I7quZf+KOqr4f/FPLpPkwpvbVfy/IHH6g6PT6fT0aNDvvPqbvCz5B1ZyrOs="),
    "circle-x": ("eNrtV81PGlEQp5jgTagI8eNOKP4D2lMLmNTE1LvRJtJGpU0M0B7boByM0NpDjRbveDCWstwa0P4PpGt7sDapWrWJJgqKbGLc9r15"
        "wNvdtx/UenMu8Gbm93b292bmzZpMN3I90u5/Gl9aXl6aDfraG8Wa+xa/iZR8XfCbjaMdsR1RITvTbcbQt+dORaacztkMwB/9FlXl"
        "YEQPbUtT7uVCPpPJF8qUatWqCe/+UXWspMdchDKzazxTqeq3PBrwu0fEazvUKrW0hquUHvWqw8/A5XjSojRaQieERrUNusnTP3Ww"
        "7Z05sB+yX8EG73758pZqVkUvsct3JonA/MWoFr+BCzgF1rnD00e1zzcAEQwrsw7S5pVegkSx277iDd4CdbpVYgYSE/KSwTl/3KGf"
        "351F5FmSFVMM7zpppL4i2HVaGtU2LlGLEXzzLvLdbaJ1fXjPkLECD2NnL61axCVD57yDK/M++Ovjy5yDMtkF5D1P43GzStMa7q9C"
        "GED/BpA7J7eJG3SrxBGN0T64lNAGGC6e0bYgzjRnXeHHeBftw4uwAcBFnra55QQ8w91Gkjs+wAnkxyc5rXOkm6grXqN1Qcryg/N6"
        "1xIeSm1fkDJeXyfRet2ktoEcblpH2vf1dUqUU1wjvnYMtGSROqWH7ycBCIN6eBz/mgqcscFnWfwJBn/9NH+DDP5m/9/5NZg/d+T5"
        "A/k7/s/5C/Xz0Wj9ZBURLVyxfn2N9A9oYPev2L+knXraeADPseuUVNmG+/dJpz68C/q3XaZ+g3fN6d8feVGWfOT2PcD6qB4eLoq9"
        "FoVhBO7Px9rwJ3B/DjFMH+D+DmjC4f5eYc4PWxBBVJUDcwyevtnCNHvI/JJTOYWuPJlf3Cr795LBsxhpZqTNiyKZn3pUX6+3Or/t"
        "hmXzmz3yi5gOezT48WzVWg4XdBMimtzBrFDVb7o1z8e6Sg2rFT7PcWt8hVKttOglyPC++vy8N2SgPqyJEhtdiluNFbh9aluJ/jll"
        "b+D7xTu/QYP5d/ca+H4BcXonZpKpVHJmwuu8+Zq8LvkDEFHQPA=="),
    "circle-minus": ("eNrtV0tPWkEUttcEd0DBEsU9obhxKV21iH/CaBNpo9AmBmiXbXgsjNDaRY0U97iwloK7BrT/gRTbhaVJkapNNFGwAomRZubMDcPc"
        "1+Bj59nNOd8398x5zdyenlu5GRlwP4utrK6uLPjGBrrlCuOJHy1Kvi+7BX72vehuSyK7kX4+9t3F05asnC4aOeiP/7YU5WBKi21M"
        "U/CzQj6TyRfOKNW6QZU+/EsENtIzNhIywTabaYj6kkOF/uCIoMp+U6fFFBBDeuRUpv8DyPGcTmrU+U9IGJU2GCZf/zIob7fmwH4o"
        "fwQjnP3i1R3FqgpdYMhP2SBC5M+n1eLrOYcsyOUdvj6tnl8PeDAprToom9daBRLCsH3JCd5B6DS7RIAgxtmWwTV/PKhd39YqQtaY"
        "ZoriXed4+iuIoZFOr8q4RXU8/L4KwlZ6ad043tPP1+ABDHbRqgRuGRMf39xE6CVahYdVmnc+ZRF6mx6V2KMZXr4PV5qlrXBjvo2X"
        "b2cD8BxPG+4JK9QR3ttWvEHrAoUYSXxkJDFCmb8hfKy9TqL1FkWvS2dnndpgCyk+tNcptM4y6WQl0bZvoHXq+vjY/01+/78y/scv"
        "E7+F68tfl/Vzn60fqN/ZS9cv9M9nXj4Of5HWLF+xf8e6mR8wwB5dcX51ZivC78ALDA13Kvvx/D6xatOHYH6bGfVbvGtO+/7It5ji"
        "I7fvAdaHtPhwUezpJYYpuD+fqNOfwv05IWP6BPe3R5UO9/ea7PuhBB6EFGMgROHrO3pZs4O8X3IKWRjKk/eLXWF/J3l4VoN9MmXz"
        "skreT6OKx3OK77dKgOkFc/APMR2OqsTHURLHVTPrs5NA9Np9G01Rv2NXzY9hnRp5jWI+m90sNijVml6rQCb3ld/PexMc/WGI1+TZ"
        "tZiBc0CEy1L277C5i/8X19I2TS6+f9jF/wuIxeWdT6ZSyXmvy3L7N3lT8h8gGItG"),
    "download": ("eNpjYBgFowAXqH39upYC7dH/gSCafP2LQfoXk69/FUj/qlH9o/pH9Q8V/cK+Wrj0a/kKE9Tu9On//0mM2PQzTvr//5MTIf1XQFpm"
        "MWLqZ5wF4lwhpP/rfyQDkPRDtP//Skj/hv9IBiD0Q7X/30BIv/h1JAPg+mHar4sTDECxKxClc5kQ+hmnQsRuSBERgUgGQPWTpB3Z"
        "AIh+ErUjDJizGqyfVO0IA+6BiDska0cYgAA3pUjKBZLXUbVflyQx64lfocB2dBeQbDuqC4iyHTnfo7oAw3Zs5QAo33ehu+AlSPsb"
        "dNu7sJUDYMdqowmqf/v//5s6mqA21nLgL0g0BF2Uo7CQA10sBKTyL7oo2KdhxIRrGFjpcNP/DyQYToz+cKzh9wokSlRbtQGk8gW6"
        "6CGQ6Dt9wtoN3oNUHkAXLgH76tfeVQTAvt9ghUXo+nlf/icBvObDDJZ/xGv/F4rFY/l/iNX+Jw971XuROO0XHHAELZNV3TxC4Tev"
        "zoJptF9GPQAAmGvIrg=="),
    "history": ("eNpjYBgFNAGigfXLj125f/fG0aXN/uIkalapu/TvPzK4UKdOtGZG993/McG/XV7EaTc/9h8HOGpNWDfPzH//cYJ/03kJaDe+g1D9"
        "cvfUxvLyquk7XyPE7hni1R76FabwXIkWQlij9DRM/FsUHu2ZULf/W2OGLmW6Cir3NxOn9iyoktPm2GRNoW74h8sA379g+T91LNjl"
        "WWr+QBT4Y5XW/gSW/eiB23/uH8BKvmhikWO/AJZ7b4ovfA1fgRVd5sSUagXLfDbGH78mX8DKWjAklH6AAxfNayyOjmiB4QcO4x+q"
        "6PpXgc3tRxUUOP///3kBVLE+sMLVaNo1wGF/mwNVtB4kWI8qxgFOoX/RgnAW2NQANFNXgARXoAn6gZXORhHjBMfdaayeWoUuCk5H"
        "H7lQ0j3YzHDi9IeBFaPkgyUgkXdsxOlnfwsSXows9BgkMpeBOP0Mc0DCzxkRAopgF0USqz8crFwRIeAFFpAhVr80WLkvQqAAHKIM"
        "xOpnAAdAGYLfAOKfJF7/KZB4D4JvBUrUtTj0r8EU3wYSn48kkPLo02Q2HPp/YhYXa0DiywgX5tPAAfXTB118A0h4IWH9Bj+wG7AP"
        "JDqLiLrI4/t/bF64DRJsIKYy8/kJMcAZJQGDBVMYSDDgCkpJDhayQi69+lYhg6U5LGgGfEXWXwYS+Y2UgaXeoNeU89FcsAFZ/2H0"
        "wqIEo6b9i1TqOV/5tkEUuXHxD71Y68CrHx10g1UY4NU/H0/D6DNIwVkGLPrfYAk/DDAZrDQNm/4/loQj1BRciT7hwKb//00+Qtr5"
        "boIVZjFg1f9/IxN+7czrwMousuDQ/38WI96m3XRI7FgwYOqHNj7m4Ak65jkQNY0MWPSf3w6R3CmCS7vIDoiKXUzY9J8RvAyRfuqJ"
        "XbvnI4j8RYy0BdHPIHETGgjrtTB1a62FSt6WYsChn0HyLCz5bvBmRvG459q/sIYhlrY4TD8Dz3p4RLxammYKdqiQadpiRP5chy2F"
        "NIJkjoAjKOc7cjb48e4dCv97MdboRS7/1Xfibj/vU8MRMyjlv+9J7LrP+hDbg3Ba+g1d84/lTowkdGD4QmZd/wPT++fqvGA+BpIB"
        "h75XfFpagqcu52hvkmYAAM7v8hA="),
    "cloud-download": ("eNpjYBgFo2CQAkFL/8ziOA89FnI06zce//MfAj6sTRcjUbf15n//kcGPmdIk6Bbd+B8DfKtiIla745P/2MBeCeK0R/1F6Hnz8DuC"
        "80iBGO1ev6DKDxbrsgH5Au6996EiN0QIazf4ClG73RwhxppwFyJ4go2QdqZjYIXf81GFeZdBDCglpD8VrOyrFYZEG1jikxR+7Ryv"
        "QKr+emDKMM4HGzAdj2YWo6xVYEUzsMlyPwZJvcUZApp9b6DB/F4Iq4IYsKQ3dt1C0xGxPg2H3z7g9oDNC6SE5oHDheA42IFNJvIH"
        "kvbzuPJrA0j2KhYJd1hO/X1+2/J6AVwhlAZS8tlegxVNXOU9RPfZOG68kZsLKw+WeaGIb4Nk8RxCGbQf4cdDRghhD0iSsyeYNRYi"
        "BdL3GLjwTrBAGOGsFY1SHGRCRcV+g3gbiMnata+R9P9yhAgmgHmm2NW/rsUQFHNfASkbH3CA+V0g9j2c7o3GIuEAcUcxmLMJxFyD"
        "Tf9ikMxibDIm30BS98HsvSDmZGyqwJlxFdaQaAQ7wAAe+7NJ1C8MDvRCEHMpiHWERP0Mp0FyPSBWMTg5CJGofxM8bGzAXikhUf8B"
        "kNxUEIv5AbjMkSBJPys4y1WD2dVgBxzmJEV/GFgPJBsKvQRz9okSr18AXJ98YkcuGP8/TWYmUj//PrCGuTD+EmiWOCNEjH7WMEht"
        "9l0WJsK2C2pAF0H90YsPQksraOiBARfUBZsI6a9F5N81jChl2yfM6hGL/lcI7VxobZaJX3/NYoXn+zpGhH7GOng5ANP/vZoRI1yY"
        "WZHz/UxGmH7GmYhyAOL+T3NlCZeTMxkh+iHa/y+Ehd/kGk92/MVcPcSNMyH6Idr/1xPffBO4DtFyF078/39dgIT2n/gV9LbbTSmS"
        "mp+S11G1X5cksf2K6gISbUd3Acm2o7qADNuRXUCW7WAXgMuVN1IM5AJ1YC3zTZ2CDgxHYSHH4O5iAQCwsVO8"),
    "bolt": ("eNrtl09LAkEYh2dBJQpDWIsuYZCE0KFDh46iBy+Jl2wJ9BNkp+wuSAT5CbKT+gmCiPoAnbxIYBASXoSiQ0YbRIW7k727q6TzR2fw"
        "5nvZmf3NsyzLs+/OIjStiVaqkvNJ4McY45pLGI8ZXR5HRPHF5z8ca4K4co2l+CyW4je/pfi5ByzFl7EUr2EpfvVdindXgbwV5QsA"
        "vq0I8pa3eA+J8QtPwBWRGK9cAnY/K8gfAfW1gcR429sMEuNtb68UQd7ytqWiHv+vzDq7naRhVSeMKDzGup+BB3VYk7enBukCcTru"
        "sb11WmadgJshnrftgDOP6sN8iettsn9GTew6pTUhbHjp/dby9oycZiD82RrFW0Ktf0KaHcnb4Zq5g/RG4Xm7T06LEL4sUXFvA1Y0"
        "td4DS6j9NAmhEaPffYlgWtQJA204UaDjIZOgSt0OXVYjrHrofJxkqmGHeet2ggzx/TrpAlYW7sAkzXzxInWTwqstGJcFvj8wvIDh"
        "47wgf8Dzls3zvWXyfG/Z/DnPWza/Y7WcbcHv//IrHE5F9w+2t26p/cfHmtz+JS23/ykhKX5Mbwf5cb0d5A+RFH+tSPHje9trJ7x+"
        "yylXrcufSPz6+HKV1PT/ccL1C3xOyIc="),
}


# ---- íconos nítidos: se arman una sola vez del tamaño justo para la escala de la pantalla y del color pedido
# (sin Pillow: máscara → PNG en memoria). Así no dependen de que la letra de Windows tenga el símbolo.
_ICON_CACHE = {}
_ICON_ALPHA = {}


def _icon_weights(n_src, n_dst):
    """Para cada píxel de destino: qué píxeles de origen cubre y cuánto (promedio por área, sin serruchos)."""
    s = n_src / float(n_dst)
    out = []
    for d in range(n_dst):
        a, b = d * s, (d + 1) * s
        w = []
        i = int(a)
        while i < b and i < n_src:
            lo, hi = max(a, i), min(b, i + 1)
            if hi > lo:
                w.append((i, (hi - lo) / s))
            i += 1
        out.append(w)
    return out


ICON_LEVEL = {"wifi-l0": "wifi-0", "wifi-l1": "wifi-1", "wifi-l2": "wifi-2"}
ICON_ROTATED = {"chevron-down": "chevron-right"}       # mismo dibujo girado 90° (sin sumar otra máscara)
ICON_BOLD = {"chevron-down-bold": "chevron-down"}      # mismo dibujo con el trazo más grueso


def icon_alpha(name, size):
    """Transparencia del ícono (bytes size×size, 0-255), reducida desde la máscara de 64×64. Lógica pura."""
    key = (name, size)
    if key in _ICON_ALPHA:
        return _ICON_ALPHA[key]
    if name in ICON_BOLD:
        a = icon_alpha(ICON_BOLD[name], size)
        out = bytearray(size * size)
        for y in range(size):
            for x in range(size):
                m_ = a[y * size + x]
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + dx, y + dy
                    if 0 <= X < size and 0 <= Y < size:
                        m_ = max(m_, int(a[Y * size + X] * 0.85))
                out[y * size + x] = m_
        _ICON_ALPHA[key] = bytes(out)
        return _ICON_ALPHA[key]
    if name in ICON_LEVEL:                          # Wi-Fi con rayitas: las que faltan se ven tenues, como en Windows
        a = icon_alpha(ICON_LEVEL[name], size)
        full = icon_alpha("wifi", size)
        _ICON_ALPHA[key] = bytes(max(x, int(y * 0.32)) for x, y in zip(a, full))
        return _ICON_ALPHA[key]
    if name in ICON_ROTATED:
        a = icon_alpha(ICON_ROTATED[name], size)
        out = bytearray(size * size)
        for y in range(size):
            for x in range(size):
                out[y * size + x] = a[(size - 1 - x) * size + y]       # 90° en sentido horario
        _ICON_ALPHA[key] = bytes(out)
        return _ICON_ALPHA[key]
    src = zlib.decompress(base64.b64decode(ICON_MASKS[name]))
    n = int(len(src) ** 0.5)
    W = _icon_weights(n, size)
    rows = []                                      # primero en horizontal, después en vertical
    for y in range(n):
        base = y * n
        rows.append([sum(src[base + i] * w for i, w in W[x]) for x in range(size)])
    out = bytearray(size * size)
    for y in range(size):
        for x in range(size):
            v = sum(rows[j][x] * w for j, w in W[y])
            out[y * size + x] = min(255, int(v + 0.5))
    _ICON_ALPHA[key] = bytes(out)
    return _ICON_ALPHA[key]


def _png_rgba(w, h, rgba):
    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    raw = b"".join(b"\x00" + rgba[y * w * 4:(y + 1) * w * 4] for y in range(h))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


def icon_png(name, size, color, pad=0):
    """PNG (bytes) del ícono en ese tamaño y color ('#rrggbb'); pad = espacio transparente a la derecha (separa el
    ícono del texto en los botones). Lógica pura."""
    a = icon_alpha(name, size)
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    w = size + pad
    px_ = bytearray(w * size * 4)
    for y in range(size):
        for x in range(size):
            o = (y * w + x) * 4
            px_[o:o + 4] = bytes((r, g, b, a[y * size + x]))
    return _png_rgba(w, size, bytes(px_))


def gpu_icon(name):
    """Ícono de la placa de video según el modelo: integrada (chip), gama media (2 ventiladores) o alta (3).
    Es una aproximación por el número de modelo: la mayoría de las placas de esa gama traen esos ventiladores."""
    t = (name or "").upper()
    if re.search(r"\b(UHD|IRIS|VEGA|RADEON\(TM\) GRAPHICS|RADEON GRAPHICS|780M|760M|680M|660M)\b", t) or \
            t.strip() in ("RADEON", "AMD RADEON"):
        return "cpu"
    m = re.search(r"\b(?:RTX|GTX)\s*(\d{2})(\d{2})", t)
    if m:
        return "gpu-3fan" if int(m.group(2)) >= 70 else "gpu-2fan"
    m = re.search(r"\bRX\s*(\d)(\d)(\d)(\d)", t)
    if m:                                         # RX 7800 → gama 8; RX 9070 (RDNA 4) → gama 7
        tier = int(m.group(2)) or int(m.group(3))
        return "gpu-3fan" if tier >= 7 else "gpu-2fan"
    m = re.search(r"\bARC\s*[AB](\d)(\d)0", t)
    if m:
        return "gpu-2fan"
    return "gpu-2fan"


def icon(name, size, color, pad=0):
    """tk.PhotoImage del ícono (queda guardado: Tk borra las imágenes que Python suelta)."""
    import tkinter as tk
    key = (name, size, color, pad, id(getattr(tk, "_default_root", None)))     # una por ventana raíz de Tk
    im = _ICON_CACHE.get(key)
    if im is None:
        try:
            im = tk.PhotoImage(data=base64.b64encode(icon_png(name, size, color, pad)).decode("ascii"))
        except Exception:
            log_event("WARN", "No se pudo armar el ícono %s" % name, sys.exc_info())
            return ""
        _ICON_CACHE[key] = im
    return im


# ---- animaciones cortas (barras, números, fundidos). Solo corren unos milisegundos cuando algo cambia; quietas no
# gastan nada. Si en Windows están desactivadas las animaciones (Accesibilidad → Efectos visuales), se saltean.
ANIM = {"on": None}
ANIM_FRAME_MS = 16


def anim_on():
    if ANIM["on"] is None:
        v = True
        if IS_WINDOWS:
            try:
                import ctypes
                b = ctypes.c_int(1)
                if ctypes.windll.user32.SystemParametersInfoW(0x1042, 0, ctypes.byref(b), 0):   # SPI_GETCLIENTAREAANIMATION
                    v = bool(b.value)
            except Exception:
                pass
        ANIM["on"] = v
    return ANIM["on"]


def ease_out(t):
    return 1.0 - (1.0 - t) ** 3


def tween(widget, key, dur_ms, step, done=None):
    """Llama step(e) con e de 0 a 1 (con freno suave al final) durante dur_ms. Una animación nueva con la misma
    clave reemplaza a la anterior (por ejemplo, si la barra recibe otro valor mientras se movía)."""
    jobs = widget.__dict__.setdefault("_tw", {})
    old = jobs.pop(key, None)
    if old:
        try:
            widget.after_cancel(old)
        except Exception:
            pass
    if not anim_on() or dur_ms <= 0:
        step(1.0)
        if done:
            done()
        return
    t0 = time.perf_counter()

    def tick():
        try:
            t = min(1.0, (time.perf_counter() - t0) * 1000.0 / dur_ms)
            step(ease_out(t))
            if t < 1.0:
                jobs[key] = widget.after(ANIM_FRAME_MS, tick)
            else:
                jobs.pop(key, None)
                if done:
                    done()
        except Exception:                       # la ventana se cerró a mitad de camino
            jobs.pop(key, None)
    tick()


def anim_fill(fill, frac, dur_ms=380):
    """Barrita hecha con un Frame dentro de otro (place relwidth): se desliza hasta frac (0 a 1)."""
    frac = max(0.0, min(1.0, frac))
    cur = fill.__dict__.get("_rel", 0.0)
    fill._rel = frac

    def st(e):
        fill.place(x=0, y=0, relheight=1, relwidth=cur + (frac - cur) * e)
    tween(fill, "fill", dur_ms, st)


def anim_pbar(pbar, value, dur_ms=260):
    """ttk.Progressbar: va hasta value en un movimiento corto en vez de saltar."""
    try:
        cur = float(pbar.cget("value"))
    except Exception:
        cur = 0.0
    if abs(value - cur) < 0.05 * float(pbar.cget("maximum") or 100) / 100:
        pbar.configure(value=value)
        return
    tween(pbar, "pb", dur_ms, lambda e: pbar.configure(value=cur + (value - cur) * e))


_NUM_RX = re.compile(r"^(\d+(?:\.\d+)?)(\D*)$")


def anim_number(label, text, dur_ms=320):
    """Si el texto es un número con unidad ("40 %", "131 GB", "12.4 GB"), lo hace subir desde 0; si no, lo pone."""
    m = _NUM_RX.match(text or "")
    if not m:
        label.configure(text=text)
        return
    target, suf = float(m.group(1)), m.group(2)
    dec = len(m.group(1).split(".")[1]) if "." in m.group(1) else 0
    tween(label, "num", dur_ms, lambda e: label.configure(text=("%." + str(dec) + "f%s") % (target * e, suf)))


SWITCH_FRAMES = 7          # posiciones de la perilla para la animación (0 = apagado, 6 = prendido)
_SWITCH_CACHE = {}


def switch_png(w, h, pos, on_col, off_col, knob_col, bg_col):
    """PNG de un interruptor (pista redondeada + perilla) con bordes suaves (4 muestras por píxel). pos: 0 a 1.
    Se dibuja una sola vez por tamaño y tema; animarlo es solo cambiar de imagen. Lógica pura."""
    tr = [int(c, 16) for c in (mix_color(off_col, on_col, pos)[1:3], mix_color(off_col, on_col, pos)[3:5],
                               mix_color(off_col, on_col, pos)[5:7])]
    kn = [int(knob_col[i:i + 2], 16) for i in (1, 3, 5)]
    r_ = h / 2.0
    kr = r_ - max(2.0, h * 0.14)
    kx = r_ + pos * (w - 2 * r_)
    px_ = bytearray(w * h * 4)
    sub = ((0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75))
    for y in range(h):
        for x in range(w):
            ta = ka = 0
            for dx, dy in sub:
                X, Y = x + dx, y + dy
                cx = min(max(X, r_), w - r_)                    # pista: rectángulo con puntas redondas
                if (X - cx) ** 2 + (Y - r_) ** 2 <= r_ * r_:
                    ta += 1
                if (X - kx) ** 2 + (Y - r_) ** 2 <= kr * kr:
                    ka += 1
            o = (y * w + x) * 4
            if ka:
                f_ = ka / 4.0
                col = [int(t + (k - t) * f_) for t, k in zip(tr, kn)]
                px_[o:o + 4] = bytes(col + [int(255 * max(ta, ka) / 4.0)])
            elif ta:
                px_[o:o + 4] = bytes(tr + [int(255 * ta / 4.0)])
    return _png_rgba(w, h, bytes(px_))


def switch_image(w, h, i, on_col, off_col, knob_col, bg_col="#000000"):
    """tk.PhotoImage del cuadro i (0..SWITCH_FRAMES-1) del interruptor, guardado para no dibujarlo de nuevo."""
    import tkinter as tk
    key = (w, h, i, on_col, off_col, knob_col, id(getattr(tk, "_default_root", None)))
    im = _SWITCH_CACHE.get(key)
    if im is None:
        e_ = i / float(SWITCH_FRAMES - 1)
        e_ = 1 - (1 - e_) ** 2                                   # freno suave al llegar
        im = tk.PhotoImage(data=base64.b64encode(switch_png(w, h, e_, on_col, off_col, knob_col, bg_col)).decode("ascii"))
        _SWITCH_CACHE[key] = im
    return im


def mix_color(c1, c2, e):
    """Color intermedio entre dos '#rrggbb'."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * e) for x, y in zip(a, b))


# ---- diseño de la ventana principal: tarjetas redondeadas y luces de color de fondo. Se dibujan como imágenes con
# transparencia UNA vez (y al cambiar el tamaño de la ventana); quietas no gastan nada.
def _rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def card_rgba(w, h, r, m, top, bot, border, line=None, line_h=0, glow=None, glow_a=0.0, face_a=1.0, bw=1.0):
    """Tarjeta redondeada (ancho w, alto h, radio r) con borde, degradé vertical, línea de color arriba y brillo
    exterior opcional en un margen m. Devuelve (W, H, bytes RGBA) con W = w + 2m. Solo se calcula píxel por píxel
    cerca de las esquinas; los tramos rectos se copian (rápido sin numpy ni Pillow). Lógica pura."""
    W, H = w + 2 * m, h + 2 * m
    T, B, BO = _rgb(top), _rgb(bot), _rgb(border)
    LI = _rgb(line) if line else None
    GL = _rgb(glow) if glow else None
    x0, x1, y0, y1 = m + r, m + w - r, m + r, m + h - r          # zona donde la distancia es "recta"

    def px_(d, face):
        ins = min(1.0, max(0.0, 0.5 - d))                       # cuánto del píxel cae adentro
        fill = min(1.0, max(0.0, 0.5 - (d + bw)))               # adentro del borde
        bor = ins - fill
        if d > 0 and GL and m:
            g = glow_a * (1.0 - min(1.0, d / float(m))) ** 2 * (1.0 - ins)
        else:
            g = 0.0
        a_f, a_b = fill * face_a, bor
        a = a_f + a_b + g
        if a <= 0.0:
            return b"\0\0\0\0"
        col = [0.0, 0.0, 0.0]
        for i in range(3):
            col[i] = (face[i] * a_f + BO[i] * a_b + (GL[i] if GL else 0) * g) / a
        return bytes((int(col[0]), int(col[1]), int(col[2]), min(255, int(a * 255 + 0.5))))

    rows = []
    memo = {}                                     # filas iguales (mismo color y misma distancia) se copian
    for Y in range(H):
        cy = Y + 0.5
        qy = max(0.0, y0 - cy, cy - y1)
        t_ = min(1.0, max(0.0, (cy - m) / float(max(1, h))))
        face = tuple(int(T[i] + (B[i] - T[i]) * t_) for i in range(3))
        if LI and m <= Y < m + line_h:
            face = tuple(LI)
        key = (qy, face)
        if key in memo:
            rows.append(memo[key])
            continue
        left = []
        for X in range(0, x0):
            cx = X + 0.5
            qx = max(0.0, x0 - cx)
            left.append(px_(math.hypot(qx, qy) - r, face))
        mid = px_(qy - r, face) * max(0, x1 - x0)
        row = b"".join(left) + mid + b"".join(left[::-1])           # la derecha es el espejo de la izquierda
        memo[key] = row
        rows.append(row)
    return W, H, b"".join(rows)


def glow_rgba(w, h, color, alpha):
    """Luz difusa elíptica de un color (centro opaco hasta 'alpha', se apaga hacia los bordes). (w, h, RGBA)."""
    c = bytes(_rgb(color))
    cx, cy = w / 2.0, h / 2.0
    xs = [((x + 0.5 - cx) / cx) ** 2 for x in range(w)]
    lut = [c + bytes((int(alpha * 255 * (1.0 - t) ** 2.2),)) if t < 1.0 else b"\0\0\0\0" for t in
           (i / 255.0 for i in range(256))]
    rows = []
    for y in range(h):
        ty = ((y + 0.5 - cy) / cy) ** 2
        rows.append(b"".join(lut[min(255, int((ty + v) * 255))] for v in xs))
    return w, h, b"".join(rows)


def deck_bg_rgba(w, h, glows, fade, edges=(1, 1, 1, 1)):
    """Fondo de luces del lienzo (w×h, se dibuja chico y se amplía): cada luz (cx, cy, rx, ry, color, alpha) en
    proporciones del tamaño; todo se apaga al llegar a los bordes (fade = ancho del borde en píxeles) para que no
    quede un corte recto. (w, h, RGBA). Lógica pura."""
    G = [(cx * w, cy * h, max(1.0, rx * w), max(1.0, ry * h), _rgb(c), a) for cx, cy, rx, ry, c, a in glows]
    fade = max(1.0, float(fade))
    el, et, er, eb = edges                                       # bordes que se apagan (izq, arriba, der, abajo)
    out = bytearray(w * h * 4)
    for y in range(h):
        ey = min(1.0, ((y + 0.5) / fade) if et else 1.0, ((h - y - 0.5) / fade) if eb else 1.0)
        for x in range(w):
            e = min(ey, ((x + 0.5) / fade) if el else 1.0, ((w - x - 0.5) / fade) if er else 1.0)
            if e <= 0:
                continue
            e = e * e * (3 - 2 * e)
            pr = pg = pb = pa = 0.0
            for cx, cy, rx, ry, (r_, g_, b_), a_ in G:
                t = ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2
                if t >= 1.0:
                    continue
                k = a_ * (1.0 - t) ** 2.2
                pr += r_ * k
                pg += g_ * k
                pb += b_ * k
                pa += k
            if pa <= 0:
                continue
            al = min(1.0, pa) * e
            i = (y * w + x) * 4
            out[i], out[i + 1], out[i + 2], out[i + 3] = int(pr / pa), int(pg / pa), int(pb / pa), int(al * 255)
    return w, h, bytes(out)


def photo_rgba(w, h, rgba, zoom=1):
    """tk.PhotoImage desde RGBA (pasando por PNG en memoria). zoom > 1: se amplía (para luces difusas)."""
    import tkinter as tk
    im = tk.PhotoImage(data=base64.b64encode(_png_rgba(w, h, rgba)).decode("ascii"))
    if zoom > 1:
        im = im.zoom(zoom, zoom)
    return im


def anim_bg(widget, to, dur_ms=140):
    """Fundido corto del color de fondo (para el brillo de los botones al pasar el mouse)."""
    try:
        cur = widget.winfo_rgb(widget.cget("bg"))
        frm = "#%02x%02x%02x" % tuple(v // 256 for v in cur)
    except Exception:
        widget.configure(bg=to)
        return
    tween(widget, "bg", dur_ms, lambda e: widget.configure(bg=mix_color(frm, to, e)))


def pcm_collect_quick():
    """Lo instantáneo para el panel de la bandeja: RAM, espacio del disco de Windows y tiempo sin reiniciar."""
    d = {"ram": None, "c": None, "up": None}
    if not IS_WINDOWS:
        return d
    import ctypes
    from ctypes import wintypes
    try:
        k32 = ctypes.windll.kernel32
        k32.GetTickCount64.restype = ctypes.c_ulonglong
        d["up"] = k32.GetTickCount64() / 1000.0
        d["fast"] = pcm_fast_startup()        # con inicio rápido, "Apagar" no reinicia el contador

        class MSX(ctypes.Structure):
            _fields_ = [("dwLength", wintypes.DWORD), ("dwMemoryLoad", wintypes.DWORD)] + [
                (n_, ctypes.c_ulonglong) for n_ in ("ullTotalPhys", "ullAvailPhys", "ullTotalPageFile",
                                                    "ullAvailPageFile", "ullTotalVirtual", "ullAvailVirtual",
                                                    "ullAvailExtendedVirtual")]
        m = MSX()
        m.dwLength = ctypes.sizeof(m)
        if k32.GlobalMemoryStatusEx(ctypes.byref(m)):
            d["ram"] = {"total_mb": m.ullTotalPhys / 2 ** 20, "used_mb": (m.ullTotalPhys - m.ullAvailPhys) / 2 ** 20}
    except Exception:
        log_event("WARN", "Panel: no se pudo leer la memoria", sys.exc_info())
    try:
        sd = (os.environ.get("SystemDrive") or "C:")[:2]
        u = shutil.disk_usage(sd + "\\")
        d["c"] = {"letter": sd.upper(), "total_gb": u.total / 2 ** 30, "free_gb": u.free / 2 ** 30}
    except Exception:
        log_event("WARN", "Panel: no se pudo leer el espacio del disco", sys.exc_info())
    return d


def set_dpi_awareness():
    """Que Windows no "estire" la ventana (eso deja las letras borrosas cuando los monitores tienen distinta escala,
    p. ej. monitor al 100 % y TV 4K al 150 %): el programa dibuja en píxeles reales. Devuelve el modo logrado."""
    if not IS_WINDOWS:
        return None
    import ctypes
    try:
        f_ = ctypes.windll.user32.SetProcessDpiAwarenessContext
        f_.restype = ctypes.c_bool
        f_.argtypes = [ctypes.c_void_p]
        if f_(ctypes.c_void_p(-4)):                 # PER_MONITOR_AWARE_V2 (Windows 10 1703 o más nuevo)
            return "pmv2"
    except Exception:
        pass
    for mode, name in ((2, "pm"), (1, "system")):
        try:
            if ctypes.windll.shcore.SetProcessDpiAwareness(mode) == 0:
                return name
        except Exception:
            pass
    try:
        ctypes.windll.user32.SetProcessDPIAware()
        return "system"
    except Exception:
        return None


def monitor_at(x=None, y=None):
    """Monitor que contiene el punto (o el puntero del mouse): {"rect", "work", "dpi"} en píxeles reales; None si no
    se puede saber."""
    if not IS_WINDOWS:
        return None
    try:
        import ctypes
        from ctypes import wintypes
        u32 = ctypes.windll.user32
        pt = wintypes.POINT()
        if x is None or y is None:
            if not u32.GetCursorPos(ctypes.byref(pt)):
                return None
        else:
            pt.x, pt.y = int(x), int(y)
        u32.MonitorFromPoint.restype = ctypes.c_void_p
        u32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
        hmon = u32.MonitorFromPoint(pt, 2)                      # MONITOR_DEFAULTTONEAREST

        class MI(ctypes.Structure):
            _fields_ = [("cbSize", wintypes.DWORD), ("rcMonitor", wintypes.RECT), ("rcWork", wintypes.RECT),
                        ("dwFlags", wintypes.DWORD)]
        mi = MI()
        mi.cbSize = ctypes.sizeof(MI)
        u32.GetMonitorInfoW.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
        if not u32.GetMonitorInfoW(ctypes.c_void_p(hmon), ctypes.byref(mi)):
            return None
        dpi = None
        try:
            dx, dy = ctypes.c_uint(), ctypes.c_uint()
            if ctypes.windll.shcore.GetDpiForMonitor(ctypes.c_void_p(hmon), 0, ctypes.byref(dx), ctypes.byref(dy)) == 0:
                dpi = int(dy.value)
        except Exception:
            pass
        r_, w_ = mi.rcMonitor, mi.rcWork
        return {"rect": (r_.left, r_.top, r_.right, r_.bottom), "work": (w_.left, w_.top, w_.right, w_.bottom),
                "dpi": dpi}
    except Exception:
        return None


def work_area(win=None):
    """(izq, arriba, der, abajo) del área de trabajo (la pantalla sin la barra de tareas)."""
    if IS_WINDOWS:
        try:
            import ctypes
            from ctypes import wintypes
            r = wintypes.RECT()
            if ctypes.windll.user32.SystemParametersInfoW(0x0030, 0, ctypes.byref(r), 0):     # SPI_GETWORKAREA
                return r.left, r.top, r.right, r.bottom
        except Exception:
            pass
    sw = win.winfo_screenwidth() if win is not None else 1920
    sh = win.winfo_screenheight() if win is not None else 1080
    return 0, 0, sw, sh - 48


def win_no_taskbar(win, owner=None, tool=False):
    """Saca una ventana de la barra de tareas (solo la ventana completa del programa tiene su botón ahí).
    Le da como 'dueña' la ventana principal (las ventanas con dueña no tienen botón propio) y, con tool=True, el
    estilo de ventana de herramientas. Se aplica oculta un instante para que la barra de tareas se entere."""
    if not IS_WINDOWS:
        return
    try:
        import ctypes
        u = ctypes.windll.user32
        LP = ctypes.c_ssize_t
        get_ = getattr(u, "GetWindowLongPtrW", u.GetWindowLongW)
        set_ = getattr(u, "SetWindowLongPtrW", u.SetWindowLongW)
        get_.restype, set_.restype = LP, LP
        get_.argtypes = [ctypes.c_void_p, ctypes.c_int]
        set_.argtypes = [ctypes.c_void_p, ctypes.c_int, LP]
        win.update_idletasks()
        hwnd = u.GetParent(win.winfo_id()) or win.winfo_id()
        u.ShowWindow(hwnd, 0)                                                    # SW_HIDE
        ex = get_(hwnd, -20)                                                     # GWL_EXSTYLE
        ex = (ex & ~0x00040000) | (0x00000080 if tool else 0)                    # sin APPWINDOW; TOOLWINDOW
        set_(hwnd, -20, ex)
        if owner is not None:
            oh = u.GetParent(owner.winfo_id()) or owner.winfo_id()
            set_(hwnd, -8, oh)                                                   # GWLP_HWNDPARENT (dueña)
        u.SetWindowPos(hwnd, None, 0, 0, 0, 0, 0x0001 | 0x0002 | 0x0004 | 0x0010 | 0x0020)
        u.ShowWindow(hwnd, 8)                                                    # SW_SHOWNA
    except Exception:
        log_event("WARN", "No se pudo sacar una ventana de la barra de tareas", sys.exc_info())

def round_corners(win):
    """Esquinas redondeadas en Windows 11 (DWM). En Windows 10 o si no se puede, quedan rectas."""
    if not IS_WINDOWS:
        return
    try:
        import ctypes
        win.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(win.winfo_id()) or win.winfo_id()
        pref = ctypes.c_int(2)                                                       # DWMWCP_ROUND
        ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 33, ctypes.byref(pref), ctypes.sizeof(pref))
    except Exception:
        pass

def pcm_analyze(d, prev=None, own_pid=None, top=6):
    """Arma lo que muestra la ventana: 4 cuadros, la lista de programas y los consejos. Lógica pura.
    prev: el resultado de pcm_group() de la lectura anterior (para ver quién fue sumando memoria)."""
    now = d.get("when") or time.time()
    groups = pcm_group(d.get("procs"), own_pid, now)
    prevmap = {e["name"]: e for e in (prev or [])}
    tiles, advice = [], []
    up = d.get("uptime_s")
    if up is not None:
        lvl = "warn" if up >= PCM_UPTIME_WARN_D * 86400 else "ok"
        tiles.append(("Sin reiniciar hace", _ago(up), "Conviene reiniciar" if lvl == "warn" else (
            "Apagar no cuenta (inicio rápido)" if d.get("fast_startup") and up >= 6 * 3600 else "Bien"), lvl, None))
        if lvl == "warn":
            a = ("Lleva %s sin reiniciar: reiniciá la PC (Inicio → Inicio/apagado → Reiniciar). Es lo que de verdad "
                 "refresca Windows después de muchos días." % _ago(up))
            if d.get("fast_startup"):
                a += (" Ojo: tenés activo el 'inicio rápido' de Windows, así que 'Apagar' no cuenta como reinicio; "
                      "usá 'Reiniciar'.")
            advice.append(a)
    else:
        tiles.append(("Sin reiniciar hace", "—", "No se pudo leer", "na", None))
    ram = d.get("ram")
    if ram and ram.get("total_mb"):
        pct = 100.0 * ram["used_mb"] / ram["total_mb"]
        lvl = "bad" if pct >= 90 else ("warn" if pct >= 80 else "ok")
        tiles.append(("RAM en uso", "%.1f GB" % (ram["used_mb"] / 1024), "de %.1f GB · %.0f %%" % (ram["total_mb"] / 1024, pct), lvl, pct))
        if lvl != "ok":
            big = next((e for e in groups if e["name"] != "Este programa"), None)
            advice.append("La RAM está al %.0f %%: cerrá lo que no estés usando%s." % (
                pct, (" (lo que más usa ahora es %s, %.1f GB)" % (big["name"], big["ws_mb"] / 1024)) if big else ""))
        if ram.get("commit_limit_mb"):
            cp = 100.0 * ram["commit_mb"] / ram["commit_limit_mb"]
            if cp >= 85:
                advice.append("La memoria reservada (RAM + archivo de paginación) está al %.0f %%: si sigue subiendo, "
                              "algún programa puede cerrarse por falta de memoria. Cerrá lo que no uses o reiniciá." % cp)
    else:
        tiles.append(("RAM en uso", "—", "No se pudo leer", "na", None))
    disks = d.get("disks") or []
    c = next((x for x in disks if x["letter"].upper() == "C:"), disks[0] if disks else None)
    if c and c.get("total_gb"):
        fp = 100.0 * c["free_gb"] / c["total_gb"]
        lvl = disk_level(c["free_gb"], c["total_gb"])
        sub = {"bad": "Casi lleno (%.0f %%)" % fp, "warn": "Poco espacio (%.0f %%)" % fp, "ok": "%.0f %% libre" % fp}[lvl]
        tiles.append(("Libre en %s" % c["letter"], "%.0f GB" % c["free_gb"], sub, lvl, 100 - fp))
    else:
        tiles.append(("Libre en C:", "—", "No se pudo leer", "na", None))
    for x in disks:
        fp = 100.0 * x["free_gb"] / x["total_gb"] if x.get("total_gb") else 100
        if x.get("total_gb") and disk_level(x["free_gb"], x["total_gb"]) != "ok":
            advice.append("En %s quedan %.0f GB (%.0f %%): dejá al menos 10 %% o 30 GB libres (un SSD casi lleno escribe más "
                          "lento y Windows necesita lugar). Mirá qué ocupa en Configuración → Sistema → Almacenamiento."
                          % (x["letter"], x["free_gb"], fp))
    stp = d.get("startup")
    if stp is not None:
        n_on = sum(1 for e in stp if (e["on"] if isinstance(e, dict) else e[1]))
        lvl = "warn" if n_on > PCM_STARTUP_MANY else "ok"
        tiles.append(("Arrancan con Windows", str(n_on), "Bastantes" if lvl == "warn" else "Normal", lvl, None))
        if lvl == "warn":
            advice.append("Arrancan %d programas con Windows: los que no uses siempre se pueden desactivar en el "
                          "Administrador de tareas → Aplicaciones de arranque (Windows arranca más rápido)." % n_on)
    else:
        tiles.append(("Arrancan con Windows", "—", "No se pudo leer", "na", None))
    rows = []
    for e in groups[:top]:
        p = prevmap.get(e["name"])
        grow = (e["priv_mb"] - p["priv_mb"]) if p else None
        if grow is not None and grow >= PCM_GROW_MB and grow >= 0.15 * max(p["priv_mb"], 1):
            note, lvl = "▲ creció %.1f GB" % (grow / 1024), "warn"
        elif p is not None:
            note, lvl = "estable", "ok"
        elif e["start"]:
            note, lvl = "abierto hace %s" % _ago(now - e["start"]), "na"
        else:
            note, lvl = "", "na"
        name = e["name"] + (" (%d procesos)" % e["n"] if e["n"] > 1 else "")
        rows.append((name, "%.1f GB" % (e["ws_mb"] / 1024) if e["ws_mb"] >= 1024 else "%.0f MB" % e["ws_mb"], note, lvl))
    for e in groups:
        p = prevmap.get(e["name"])
        if p and e["name"] != "Este programa" and e["priv_mb"] - p["priv_mb"] >= PCM_GROW_MB and \
                e["priv_mb"] - p["priv_mb"] >= 0.15 * max(p["priv_mb"], 1):
            advice.append("%s fue sumando memoria (+%.1f GB desde la lectura anterior): si no lo estás usando, cerralo y "
                          "volvelo a abrir." % (e["name"], (e["priv_mb"] - p["priv_mb"]) / 1024))
    advice.extend(d.get("errors") or [])
    if not advice:
        advice.append("Todo en orden: no hace falta hacer nada.")
    return {"tiles": tiles, "rows": rows, "advice": advice, "groups": groups}


# ---- PC Manager — etapa 2: Limpieza con vista previa (solo carpetas de temporales y cachés que Windows regenera)
CLEAN_MIN_AGE_S = 86400        # solo archivos de más de un día: no se tocan los que un programa o instalador está usando
CLEAN_NOT_TOUCHED = ("No se toca: la caché de sombreadores de los juegos (borrarla causa tirones), los volcados de "
                     "pantallazos azules, Prefetch, el registro ni los navegadores.")


def clean_targets():
    """Qué se puede limpiar. Todas son carpetas de temporales o cachés que Windows y los programas regeneran solos."""
    win = os.environ.get("SystemRoot") or r"C:\Windows"
    pd = os.environ.get("ProgramData") or r"C:\ProgramData"
    tmp = os.environ.get("TEMP") or tempfile.gettempdir()
    wer = os.path.join(pd, r"Microsoft\Windows\WER")
    return [
        {"key": "user_temp", "name": "Temporales de tu usuario", "kind": "files", "admin": False, "default": True,
         "paths": [tmp], "desc": "Lo que dejan programas e instaladores (solo archivos de más de un día)."},
        {"key": "win_temp", "name": "Temporales de Windows", "kind": "files", "admin": True, "default": True,
         "paths": [os.path.join(win, "Temp")], "desc": "Lo mismo, pero de Windows y los servicios."},
        {"key": "wu", "name": "Descargas de Windows Update", "kind": "files", "admin": True, "default": True,
         "paths": [os.path.join(win, r"SoftwareDistribution\Download")],
         "desc": "Instaladores de actualizaciones ya bajados. Si alguno hace falta, Windows lo vuelve a bajar."},
        {"key": "do", "name": "Caché de Optimización de distribución", "kind": "do", "admin": True, "default": True,
         "paths": [os.path.join(win, r"ServiceProfiles\NetworkService\AppData\Local\Microsoft\Windows\DeliveryOptimization\Cache")],
         "desc": "Copias de actualizaciones que Windows comparte con otras PC. Se borra con la herramienta de Windows."},
        {"key": "wer", "name": "Informes de errores ya procesados", "kind": "files", "admin": True, "default": True,
         "paths": [os.path.join(wer, "ReportArchive"), os.path.join(wer, "ReportQueue")],
         "desc": "Copias de informes de fallos de programas. No toca el registro de eventos que usa el chequeo."},
        {"key": "recycle", "name": "Papelera de reciclaje", "kind": "recycle", "admin": False, "default": False,
         "paths": [], "desc": "Lo que borraste. Ojo: una vez vaciada no se puede recuperar."},
    ]


def _is_reparse(entry):
    """Enlaces y 'junctions': nunca se siguen ni se borra lo que hay del otro lado."""
    try:
        if entry.is_symlink():
            return True
        if getattr(entry, "is_junction", None) and entry.is_junction():
            return True
        return bool(getattr(entry.stat(follow_symlinks=False), "st_file_attributes", 0) & 0x400)
    except OSError:
        return True


def clean_walk(root_, min_age, now, dirs_out=None):
    """Archivos (ruta, bytes) de más de min_age segundos dentro de root_, sin seguir enlaces. Ignora lo que no se puede leer."""
    stack = [root_]
    while stack:
        d = stack.pop()
        try:
            it = os.scandir(d)
        except OSError:
            continue
        with it:
            for e in it:
                try:
                    if _is_reparse(e):
                        continue
                    if e.is_dir(follow_symlinks=False):
                        stack.append(e.path)
                        if dirs_out is not None:
                            dirs_out.append(e.path)
                        continue
                    st = e.stat(follow_symlinks=False)
                    newest = max(st.st_mtime, st.st_ctime, getattr(st, "st_birthtime", 0) or 0)
                    if now - newest >= min_age:
                        yield e.path, st.st_size
                except OSError:
                    continue


def recycle_bin_size():
    """(bytes, cantidad) de la papelera de todos los discos, o (None, None) si no se puede leer."""
    if not IS_WINDOWS:
        return None, None
    try:
        import ctypes

        class RB(ctypes.Structure):
            _fields_ = [("cbSize", ctypes.c_ulong), ("i64Size", ctypes.c_longlong), ("i64NumItems", ctypes.c_longlong)]
        rb = RB()
        rb.cbSize = ctypes.sizeof(rb)
        if ctypes.windll.shell32.SHQueryRecycleBinW(None, ctypes.byref(rb)) == 0:
            return rb.i64Size, rb.i64NumItems
    except Exception:
        log_event("WARN", "Limpieza: no se pudo leer la papelera", sys.exc_info())
    return None, None


def clean_scan(targets, admin, cancel=None, on_progress=None, now=None):
    """Vista previa: cuánto liberaría cada categoría. No borra nada. {key: {"bytes", "files", "blocked"}}."""
    now = time.time() if now is None else now
    out = {}
    for i, t in enumerate(targets):
        if cancel is not None and cancel.is_set():
            raise Cancelled()
        if on_progress:
            on_progress(i, len(targets), t["name"])
        r = {"bytes": 0, "files": 0, "blocked": None}
        if t["admin"] and not admin:
            r["blocked"] = "requiere administrador"
        elif t["kind"] == "recycle":
            b, n = recycle_bin_size()
            if b is None:
                r["blocked"] = "no se pudo leer"
            else:
                r["bytes"], r["files"] = b, n
        else:
            age = CLEAN_MIN_AGE_S if t["kind"] == "files" else 0
            for p in t["paths"]:
                for _f, sz in clean_walk(p, age, now):
                    r["bytes"] += sz
                    r["files"] += 1
                    if cancel is not None and r["files"] % 2000 == 0 and cancel.is_set():
                        raise Cancelled()
        out[t["key"]] = r
    if on_progress:
        on_progress(len(targets), len(targets), "")
    return out


def clean_run(targets, keys, scan, cancel=None, on_progress=None, now=None):
    """Borra lo elegido. Lo que está en uso se saltea (sin error). Progreso real por bytes de la vista previa.
    Devuelve {"freed", "skipped", "per": {key: bytes}}."""
    import stat as _stat
    now = time.time() if now is None else now
    total = sum((scan.get(k) or {}).get("bytes", 0) for k in keys) or 1
    done = [0]
    res = {"freed": 0, "skipped": 0, "per": {}}

    def prog(n_bytes, label):
        done[0] += n_bytes
        if on_progress:
            on_progress(min(done[0], total), total, label)
    for t in targets:
        k = t["key"]
        if k not in keys or (scan.get(k) or {}).get("blocked"):
            continue
        if cancel is not None and cancel.is_set():
            raise Cancelled()
        freed = 0
        if t["kind"] == "recycle":
            b, _n = recycle_bin_size()
            try:
                import ctypes
                if ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 0x1 | 0x2 | 0x4) in (0, -2147418113):
                    b2, _n2 = recycle_bin_size()
                    freed = max(0, (b or 0) - (b2 or 0))
            except Exception:
                log_event("WARN", "Limpieza: no se pudo vaciar la papelera", sys.exc_info())
            prog(scan[k]["bytes"], t["name"])
        elif t["kind"] == "do":
            before = sum(sz for p in t["paths"] for _f, sz in clean_walk(p, 0, now))
            ok, out_ = run_ps("Delete-DeliveryOptimizationCache -Force", timeout=300)
            if not ok:
                log_event("WARN", "Limpieza: Delete-DeliveryOptimizationCache falló: %s" % (out_ or "")[:300])
            after = sum(sz for p in t["paths"] for _f, sz in clean_walk(p, 0, now))
            freed = max(0, before - after)
            prog(scan[k]["bytes"], t["name"])
        else:
            for p in t["paths"]:
                dirs = []
                for f, sz in list(clean_walk(p, CLEAN_MIN_AGE_S, now, dirs)):
                    if cancel is not None and cancel.is_set():
                        res["per"][k] = freed
                        res["freed"] += freed
                        raise Cancelled()
                    try:
                        try:
                            os.remove(f)
                        except PermissionError:
                            os.chmod(f, _stat.S_IWRITE)        # archivos de solo lectura
                            os.remove(f)
                        freed += sz
                    except OSError:
                        res["skipped"] += 1
                    prog(sz, t["name"])
                for d in sorted(dirs, key=len, reverse=True):     # carpetas que quedaron vacías (nunca la raíz)
                    try:
                        os.rmdir(d)
                    except OSError:
                        pass
        res["per"][k] = freed
        res["freed"] += freed
    if on_progress:
        on_progress(total, total, "")
    log_event("INFO", "Limpieza: liberados %.0f MB (%s); %d archivos en uso salteados" % (
        res["freed"] / 2 ** 20, ", ".join(sorted(res["per"])), res["skipped"]))
    return res


def fmt_bytes(b):
    if b is None:
        return "—"
    if b >= 2 ** 30:
        return "%.1f GB" % (b / 2 ** 30)
    if b >= 2 ** 20:
        return "%.0f MB" % (b / 2 ** 20)
    return "%.0f KB" % (b / 1024) if b >= 1024 else "%d B" % b


# ---- PC Manager — etapa 3: programas que arrancan con Windows (igual que el Administrador de tareas; reversible)
STARTUP_KEEP = re.compile(r"securityhealth|windows ?defender|realtek|rtkaud|\bamd|radeon|nvidia|intel|synaptics|"
                          r"elan|wacom|logitech|razer|corsair|steelseries|ite ?tech|hd ?audio", re.I)
STARTUP_APPR = r"Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved"


def startup_note(e):
    """Nota corta para la lista: los de controladores y seguridad conviene dejarlos."""
    return "mejor dejarlo (sistema)" if STARTUP_KEEP.search(e.get("name", "") + " " + e.get("cmd", "")) else ""


def startup_set(e, enable):
    """Activa/desactiva un programa de inicio escribiendo su estado en StartupApproved (lo mismo que hace el Administrador
    de tareas: no borra la entrada). Devuelve el valor anterior (bytes o None) para poder deshacerlo."""
    import winreg
    hive = winreg.HKEY_CURRENT_USER if e["hive"] == "HKCU" else winreg.HKEY_LOCAL_MACHINE
    path = STARTUP_APPR + "\\" + e["sub"]
    before = None
    try:
        with winreg.OpenKey(hive, path, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as k:
            before = bytes(winreg.QueryValueEx(k, e["val"])[0])
    except OSError:
        pass
    if enable:
        data = struct.pack("<I", 2) + b"\x00" * 8
    else:
        ft = int((time.time() + 11644473600) * 10 ** 7)          # FILETIME: cuándo se desactivó
        data = struct.pack("<IQ", 3, ft)
    with winreg.CreateKeyEx(hive, path, 0, winreg.KEY_SET_VALUE | winreg.KEY_WOW64_64KEY) as k:
        winreg.SetValueEx(k, e["val"], 0, winreg.REG_BINARY, data)
    return before


def startup_restore(c):
    """Deshace un cambio guardado: vuelve a poner el valor anterior (o lo borra si antes no existía)."""
    import winreg
    hive = winreg.HKEY_CURRENT_USER if c["hive"] == "HKCU" else winreg.HKEY_LOCAL_MACHINE
    path = STARTUP_APPR + "\\" + c["sub"]
    with winreg.CreateKeyEx(hive, path, 0, winreg.KEY_SET_VALUE | winreg.KEY_WOW64_64KEY) as k:
        if c.get("before") is None:
            try:
                winreg.DeleteValue(k, c["val"])
            except OSError:
                pass
        else:
            winreg.SetValueEx(k, c["val"], 0, winreg.REG_BINARY, bytes.fromhex(c["before"]))


def startup_changes_path():
    return os.path.join(DATA_ROOT, "inicio_cambios.json") if DATA_ROOT else None


def startup_changes_load():
    p = startup_changes_path()
    if not p:
        return []
    for cand in (p, p + ".bak"):
        try:
            with open(cand, encoding="utf-8") as f:
                v = json.load(f)
            if isinstance(v, list):
                return v
        except (OSError, ValueError):
            continue
    return []


def startup_changes_save(lst):
    p = startup_changes_path()
    if p:
        atomic_write_text(p, json.dumps(lst, ensure_ascii=False, indent=1), backup=True)


# ---- Liberar RAM (pestaña Estado del PC Manager): les pide a los programas en segundo plano que devuelvan la memoria
# que no están usando (EmptyWorkingSet, lo mismo que hace Windows cuando le falta RAM). No cierra nada: si un programa
# la vuelve a necesitar, la recupera. No toca Windows ni el programa que tenés en primer plano (por ejemplo, el juego).
TRIM_SKIP = {"system", "registry", "smss.exe", "csrss.exe", "wininit.exe", "winlogon.exe", "services.exe",
             "lsass.exe", "lsaiso.exe", "dwm.exe", "audiodg.exe", "memory compression", "msmpeng.exe", "fontdrvhost.exe",
             "secure system", "vmmem", "vmmemwsl", "presentmon.exe"}


def _proc_name(k32, h):
    import ctypes
    buf = ctypes.create_unicode_buffer(1024)
    size = ctypes.c_ulong(1024)
    if k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
        return os.path.basename(buf.value).lower()
    return ""


def ram_used_mb():
    if not IS_WINDOWS:
        return None
    r = (pcm_collect_quick() or {}).get("ram")
    return r["used_mb"] if r else None


def ram_trim(extra_skip=(), cancel=None, only=None):
    """Recorre los procesos y les pide devolver la memoria que no usan. Devuelve {"before", "after", "n", "skipped"}."""
    import ctypes
    from ctypes import wintypes
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    u32 = ctypes.windll.user32
    k32.OpenProcess.restype = wintypes.HANDLE
    k32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
    k32.K32EmptyWorkingSet.argtypes = [wintypes.HANDLE]
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    k32.QueryFullProcessImageNameW.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
                                               ctypes.POINTER(ctypes.c_ulong)]
    fg = wintypes.DWORD(0)
    try:
        u32.GetWindowThreadProcessId(u32.GetForegroundWindow(), ctypes.byref(fg))
    except Exception:
        pass
    skip_names = TRIM_SKIP | {n.lower() for n in extra_skip if n}
    arr = (wintypes.DWORD * 4096)()
    got = wintypes.DWORD(0)
    if not k32.K32EnumProcesses(arr, ctypes.sizeof(arr), ctypes.byref(got)):
        raise OSError("Windows no dio la lista de programas")
    pids = list(arr)[:got.value // ctypes.sizeof(wintypes.DWORD)]
    before = ram_used_mb()
    n = skipped = 0
    for pid in pids:
        if cancel is not None and cancel.is_set():
            break
        if pid in (0, 4, os.getpid(), fg.value):
            continue
        h = k32.OpenProcess(0x0400 | 0x0100 | 0x1000, False, pid)   # QUERY_INFORMATION | SET_QUOTA | QUERY_LIMITED
        if not h:
            skipped += 1
            continue
        try:
            nm_ = _proc_name(k32, h)
            if nm_ in skip_names or (only is not None and nm_ not in only):
                continue
            if k32.K32EmptyWorkingSet(h):
                n += 1
            else:
                skipped += 1
        finally:
            k32.CloseHandle(h)
    time.sleep(1.0)                                   # que Windows termine de contar la memoria liberada
    after = ram_used_mb()
    log_event("INFO", "Liberar RAM: %d programas; %s → %s MB" % (n, int(before or 0), int(after or 0)))
    return {"before": before, "after": after, "n": n, "skipped": skipped}


# ---- MODO JUEGO: mientras está prendido pausa lo que suele causar tirones y, al apagarlo, deja todo como estaba.
# Lo que cambió se guarda en C:\DiagnosticoPC\modo_juego.json, así que si la PC se apaga a mitad, al volver a abrir
# el programa se deshace solo.
GM_SERVICES = (("wuauserv", "Windows Update"), ("UsoSvc", "actualizaciones automáticas"),
               ("DoSvc", "Optimización de distribución"), ("WSearch", "búsqueda de Windows"))
GM_TRIM_ONLY = {"chrome.exe", "msedge.exe", "brave.exe", "firefox.exe", "opera.exe", "opera_gx.exe", "vivaldi.exe",
                "discord.exe", "steamwebhelper.exe", "claude.exe", "spotify.exe", "epicgameslauncher.exe",
                "epicwebhelper.exe", "eadesktop.exe", "battle.net.exe", "onedrive.exe", "msedgewebview2.exe",
                "whatsapp.exe", "teams.exe", "ms-teams.exe", "radeonsoftware.exe", "searchhost.exe", "widgets.exe",
                "phoneexperiencehost.exe", "telegram.exe"}
POWER_SAVER = "a1841308-3541-4fab-bc81-f71556f20b4a"
POWER_BALANCED = "381b4222-f694-41f0-9685-ff5bb260df2e"


def gm_state_path():
    return os.path.join(DATA_ROOT, "modo_juego.json") if DATA_ROOT else None


def gm_state_load():
    p = gm_state_path()
    try:
        with open(p, encoding="utf-8") as f:
            v = json.load(f)
        return v if isinstance(v, dict) else None
    except (OSError, ValueError, TypeError):
        return None


def gm_power_active():
    try:
        r = subprocess.run(["powercfg", "/getactivescheme"], capture_output=True, text=True, errors="replace",
                           timeout=15, creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
        m = re.search(r"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})", r.stdout or "", re.I)
        return m.group(1).lower() if m else None
    except Exception:
        return None


def gm_power_set(guid):
    subprocess.run(["powercfg", "/setactive", guid], capture_output=True, timeout=15, creationflags=CREATE_NO_WINDOW,
                   stdin=subprocess.DEVNULL)


def game_mode_on(trim=True):
    """Prende el modo juego. Devuelve el estado guardado: {"services": [...], "power": guid o None, "freed_mb"}."""
    st = {"on": True, "when": time.time(), "services": [], "power": None, "freed_mb": None}
    if not IS_WINDOWS:
        return st
    if is_admin():
        names = ",".join("'%s'" % n for n, _l in GM_SERVICES)
        ok, out = run_ps("$o=@(); foreach($n in @(%s)){ $s=Get-Service $n -ErrorAction SilentlyContinue; "
                         "if($s -and $s.Status -eq 'Running'){ try { Stop-Service $n -Force -ErrorAction Stop; $o+=$n } "
                         "catch {} } }; ConvertTo-Json -Compress -InputObject $o" % names, timeout=90)
        if ok:
            try:
                st["services"] = [x for x in as_list(json.loads(out or "[]")) if isinstance(x, str)]
            except ValueError:
                pass
        cur = gm_power_active()
        if cur == POWER_SAVER:                         # en "ahorro de energía" el procesador no rinde
            gm_power_set(POWER_BALANCED)
            st["power"] = cur
    p = gm_state_path()
    if p:
        atomic_write_text(p, json.dumps(st))
    if trim:
        try:
            r = ram_trim(only=GM_TRIM_ONLY)
            if r.get("before") is not None and r.get("after") is not None:
                st["freed_mb"] = max(0.0, r["before"] - r["after"])
        except Exception:
            log_event("WARN", "Modo juego: no se pudo liberar RAM", sys.exc_info())
    log_event("INFO", "Modo juego activado", context=json.dumps(st))
    return st


def game_mode_off(st=None):
    """Apaga el modo juego: vuelve a prender lo que se pausó y el plan de energía que había."""
    st = st or gm_state_load()
    if not st:
        return
    if IS_WINDOWS:
        svcs = [n for n in st.get("services") or [] if re.match(r"^[A-Za-z]+$", n)]
        if svcs:
            run_ps("foreach($n in @(%s)){ try { Start-Service $n -ErrorAction Stop } catch {} }"
                   % ",".join("'%s'" % n for n in svcs), timeout=90)
        if st.get("power") and re.match(r"^[0-9a-f-]{36}$", st["power"]):
            gm_power_set(st["power"])
    p = gm_state_path()
    try:
        if p and os.path.exists(p):
            os.remove(p)
    except OSError:
        pass
    log_event("INFO", "Modo juego desactivado (se volvió a como estaba)")


# ---- Ajustes de Windows para juegos (se revisan y se corrigen a pedido; cada cambio se puede deshacer)
GAME_SETTINGS = (
    ("gamemode", "Modo Juego de Windows", r"Software\Microsoft\GameBar", "AutoGameModeEnabled", 1,
     "Le da prioridad al juego y frena actualizaciones mientras jugás."),
    ("bgrec", "Grabación en segundo plano apagada", r"Software\Microsoft\Windows\CurrentVersion\GameDVR",
     "HistoricalCaptureEnabled", 0, "La Xbox Game Bar graba todo el tiempo 'lo que pasó': cuesta rendimiento."),
    ("winopt", "Optimizaciones para juegos en ventana", r"Software\Microsoft\DirectX\UserGpuPreferences",
     "DirectXUserGlobalSettings", "SwapEffectUpgradeEnable=1",
     "Juegos DirectX 10/11 en ventana o 'pantalla completa sin bordes' con menos latencia (Windows 11)."),
)


def _reg_get(path, name):
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, path) as k:
            return winreg.QueryValueEx(k, name)[0]
    except OSError:
        return None


def _dx_has(val, item):
    parts = [p.strip() for p in str(val or "").split(";") if p.strip()]
    return item in parts


def _dx_set(val, item):
    """Agrega 'Clave=valor' a la cadena de DirectX sin tocar las otras opciones que ya tenga."""
    key = item.split("=")[0]
    parts = [p.strip() for p in str(val or "").split(";") if p.strip() and p.split("=")[0].strip() != key]
    return ";".join(parts + [item]) + ";"


def game_settings_check():
    """[(clave, nombre, bien, descripción)] de los ajustes de Windows para juegos."""
    out = []
    if not IS_WINDOWS:
        return out
    build = sys.getwindowsversion().build
    for key, name, path, val, want, desc in GAME_SETTINGS:
        if key == "winopt" and build < 22000:
            continue                                         # solo existe en Windows 11
        cur = _reg_get(path, val)
        if key == "gamemode":
            ok = cur is None or cur == 1                       # sin valor = prendido (lo normal)
        elif key == "bgrec":
            ok = cur is None or cur == 0
        else:
            ok = _dx_has(cur, want)
        out.append((key, name, ok, desc))
    return out


def hvci_state():
    """Integridad de memoria (aislamiento del núcleo): True prendida, False apagada, None no se sabe."""
    if not IS_WINDOWS:
        return None
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                            r"SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity") as k:
            return bool(winreg.QueryValueEx(k, "Enabled")[0])
    except OSError:
        return False             # sin la clave: nunca se prendió
    except Exception:
        return None


def game_settings_fix(keys):
    """Corrige los ajustes pedidos y guarda cómo estaban (game_settings_undo los vuelve atrás)."""
    import winreg
    changes = []
    for key, name, path, val, want, desc in GAME_SETTINGS:
        if key not in keys:
            continue
        before = _reg_get(path, val)
        new = _dx_set(before, want) if key == "winopt" else want
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, path, 0, winreg.KEY_SET_VALUE) as k:
            winreg.SetValueEx(k, val, 0, winreg.REG_SZ if key == "winopt" else winreg.REG_DWORD, new)
        changes.append({"key": key, "path": path, "val": val, "before": before})
    if changes and DATA_ROOT:
        p = os.path.join(DATA_ROOT, "ajustes_juego_cambios.json")
        old = []
        try:
            with open(p, encoding="utf-8") as f:
                old = json.load(f)
        except (OSError, ValueError):
            pass
        atomic_write_text(p, json.dumps((old if isinstance(old, list) else []) + changes), backup=True)
        log_event("INFO", "Ajustes de Windows para juegos corregidos: %s" % ", ".join(c["key"] for c in changes))
    return changes


def game_settings_undo():
    """Deja los ajustes de juegos como estaban antes de corregirlos desde este programa."""
    import winreg
    p = os.path.join(DATA_ROOT or "", "ajustes_juego_cambios.json")
    try:
        with open(p, encoding="utf-8") as f:
            changes = json.load(f)
    except (OSError, ValueError):
        return 0
    n = 0
    for c in reversed(changes if isinstance(changes, list) else []):
        try:
            with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, c["path"], 0, winreg.KEY_SET_VALUE) as k:
                if c.get("before") is None:
                    try:
                        winreg.DeleteValue(k, c["val"])
                    except OSError:
                        pass
                else:
                    winreg.SetValueEx(k, c["val"], 0, winreg.REG_SZ if isinstance(c["before"], str) else winreg.REG_DWORD,
                                      c["before"])
            n += 1
        except OSError:
            log_event("WARN", "No se pudo deshacer el ajuste %s" % c.get("key"), sys.exc_info())
    try:
        os.remove(p)
    except OSError:
        pass
    return n


# ---- Refrescar PC: dejar la PC "como recién arrancada" sin reiniciar. No reemplaza un reinicio completo.
REFRESH_STEPS = (
    # clave, nombre, descripción, marcado por defecto, necesita administrador
    ("hung", "Cerrar programas que no responden",
     "Los que Windows marca como \"No responde\". Se ven en la lista antes de tocar Refrescar.", True, False),
    ("temp", "Borrar temporales viejos", "Temporales de tu usuario y de Windows de más de un día.", True, False),
    ("dns", "Vaciar la caché de DNS", "Arregla páginas o juegos online que no conectan por una dirección vieja guardada.",
     True, False),
    ("ram", "Liberar la RAM de los programas en segundo plano",
     "Les pide que devuelvan la memoria que no usan (no cierra nada). Es lo que más se nota tras horas prendida.",
     True, False),
    ("standby", "Liberar la memoria en espera",
     "Vacía la caché de archivos de la RAM (lo mismo que RAMMap). Puede sacar tirones después de muchos días prendida.",
     True, True),
    ("time", "Sincronizar la hora de Windows",
     "Si el reloj se desfasó, algunos juegos online, Steam y páginas seguras dan error de conexión.", True, True),
    ("audio", "Reiniciar el sonido de Windows", "Arregla sonido trabado o sin audio. El sonido se corta 1-2 segundos.",
     False, True),
    ("bt", "Reiniciar el Bluetooth",
     "Destraba mandos (como el de PS5) que no se reconectan. Los aparatos Bluetooth se desconectan unos segundos y "
     "vuelven solos.", False, True),
    ("net", "Reiniciar la conexión de red",
     "Para cuando internet anda raro o no carga. Corta la conexión 5-10 segundos: no lo uses en medio de una partida.",
     False, True),
    ("search", "Reiniciar la búsqueda de Windows",
     "Arregla el buscador del menú Inicio que no encuentra nada, o 'SearchIndexer' usando mucho procesador.", False, True),
    ("gpu", "Reiniciar el controlador de video",
     "Como Win+Ctrl+Shift+B: la pantalla parpadea 1-2 segundos. No lo uses con un juego abierto.", False, False),
    ("explorer", "Reiniciar el Explorador de Windows",
     "Arregla la barra de tareas o el menú Inicio trabados. Se cierran las carpetas que tengas abiertas.", False, False),
)
REFRESH_QUICK = ("temp", "dns", "ram", "standby", "time")     # el botón Refrescar PC del panel, de un toque
REFRESH_NOTE = ("Hace lo que suele arreglar una PC \"cansada\" sin reiniciar. No reemplaza un reinicio completo: no "
                "recarga Windows ni los controladores desde cero.")
REFRESH_BT_PS = (
    "$ErrorActionPreference='Stop'; Restart-Service -Name bthserv -Force; "
    "$d = @(Get-PnpDevice -Class Bluetooth -ErrorAction SilentlyContinue | Where-Object { $_.Status -eq 'OK' -and "
    "$_.InstanceId -match '^(USB|PCI)\\\\' }); "
    "foreach($x in $d){ & pnputil.exe /restart-device $x.InstanceId | Out-Null; "
    "if($LASTEXITCODE -ne 0){ Disable-PnpDevice -InstanceId $x.InstanceId -Confirm:$false; Start-Sleep -Seconds 2; "
    "Enable-PnpDevice -InstanceId $x.InstanceId -Confirm:$false } }; Start-Sleep -Seconds 3; $d.Count")
REFRESH_BT_HINT = ("Tocá el botón PS del mando. Si no conecta, mantené Create + PS unos 5 segundos (la luz parpadea "
                   "rápido) y agregalo de nuevo en Configuración → Bluetooth.")
REFRESH_HUNG_PS = ("Get-Process | Where-Object { $_.MainWindowHandle -ne 0 -and -not $_.Responding } | "
                   "ForEach-Object { [pscustomobject]@{I=$_.Id; N=$_.ProcessName; T=$_.MainWindowTitle} } | "
                   "ConvertTo-Json -Compress")


def refresh_find_hung():
    """Programas con ventana que no responden: [{"I": pid, "N": nombre, "T": título}]."""
    if not IS_WINDOWS:
        return []
    ok, out = run_ps(REFRESH_HUNG_PS, timeout=40)
    if not ok:
        log_event("WARN", "Refrescar: no se pudo buscar programas colgados", context=(out or "")[:300])
        return []
    try:
        return [p for p in as_list(json.loads(out or "[]")) if p.get("I") and p.get("I") != os.getpid()]
    except ValueError:
        return []


def refresh_purge_standby():
    """Vacía la lista de memoria en espera (NtSetSystemInformation, MemoryPurgeStandbyList). Necesita administrador."""
    import ctypes
    from ctypes import wintypes
    adv = ctypes.WinDLL("advapi32", use_last_error=True)
    ntdll = ctypes.WinDLL("ntdll")
    k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    k32.GetCurrentProcess.restype = wintypes.HANDLE
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    adv.OpenProcessToken.argtypes = [wintypes.HANDLE, wintypes.DWORD, ctypes.POINTER(wintypes.HANDLE)]
    adv.LookupPrivilegeValueW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, ctypes.c_void_p]
    adv.AdjustTokenPrivileges.argtypes = [wintypes.HANDLE, wintypes.BOOL, ctypes.c_void_p, wintypes.DWORD,
                                          ctypes.c_void_p, ctypes.c_void_p]
    ntdll.NtSetSystemInformation.argtypes = [ctypes.c_int, ctypes.c_void_p, wintypes.ULONG]
    ntdll.NtSetSystemInformation.restype = ctypes.c_long

    class LUID(ctypes.Structure):
        _fields_ = [("LowPart", wintypes.DWORD), ("HighPart", wintypes.LONG)]

    class TP(ctypes.Structure):
        _fields_ = [("PrivilegeCount", wintypes.DWORD), ("Luid", LUID), ("Attributes", wintypes.DWORD)]
    tok = wintypes.HANDLE()
    if not adv.OpenProcessToken(k32.GetCurrentProcess(), 0x0020 | 0x0008, ctypes.byref(tok)):   # ADJUST | QUERY
        raise OSError("No se pudo abrir el permiso del proceso")
    try:
        luid = LUID()
        if not adv.LookupPrivilegeValueW(None, "SeProfileSingleProcessPrivilege", ctypes.byref(luid)):
            raise OSError("No se encontró el permiso necesario")
        tp = TP(1, luid, 0x2)                                                          # SE_PRIVILEGE_ENABLED
        ok_ = adv.AdjustTokenPrivileges(tok, False, ctypes.byref(tp), 0, None, None)
        if not ok_ or ctypes.get_last_error() != 0:                                   # 1300 = no se asignó
            raise OSError("Windows no dio el permiso (hace falta administrador)")
    finally:
        k32.CloseHandle(tok)
    cmd = ctypes.c_int(4)                                                              # MemoryPurgeStandbyList
    st = ntdll.NtSetSystemInformation(80, ctypes.byref(cmd), ctypes.sizeof(cmd))      # SystemMemoryListInformation
    if st != 0:
        raise OSError("Windows rechazó la operación (código 0x%08X)" % (st & 0xFFFFFFFF))


def refresh_gpu_reset():
    """Win+Ctrl+Shift+B: Windows reinicia el controlador de video (la pantalla parpadea)."""
    import ctypes
    u = ctypes.windll.user32
    keys = (0x5B, 0x11, 0x10, 0x42)                                                    # Win, Ctrl, Shift, B
    for k in keys:
        u.keybd_event(k, 0, 0, 0)
    for k in reversed(keys):
        u.keybd_event(k, 0, 0x0002, 0)                                                 # KEYEVENTF_KEYUP


def _explorer_running():
    try:
        r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq explorer.exe", "/NH"], capture_output=True, text=True,
                           errors="replace", timeout=15, creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
        return "explorer.exe" in (r.stdout or "").lower()
    except Exception:
        return True


def refresh_explorer():
    """Cierra el Explorador; Windows lo vuelve a abrir solo (como usuario normal, sin permisos de administrador).
    Si a los 10 s no volvió, se abre con el nivel de usuario normal."""
    subprocess.run(["taskkill", "/F", "/IM", "explorer.exe"], capture_output=True, timeout=20,
                   creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
    for _ in range(20):
        time.sleep(0.5)
        if _explorer_running():
            return "volvió solo"
    subprocess.Popen(["runas", "/trustlevel:0x20000", "explorer.exe"], creationflags=CREATE_NO_WINDOW)
    time.sleep(3)
    return "abierto de nuevo"


def refresh_run(keys, hung_pids, admin, game_running=False, cancel=None, on_step=None):
    """Hace los pasos elegidos en orden. on_step(i, n, clave, estado, detalle). Devuelve {clave: (estado, detalle)};
    estado: 'ok', 'skip' (omitido) o 'error'. Un paso que falla no frena a los demás."""
    order = [s[0] for s in REFRESH_STEPS if s[0] in keys]
    need_admin = {s[0] for s in REFRESH_STEPS if s[4]}
    res = {}
    for i, k in enumerate(order):
        if cancel is not None and cancel.is_set():
            raise Cancelled()
        if on_step:
            on_step(i, len(order), k, "run", "")
        st, det = "ok", ""
        try:
            if k in need_admin and not admin:
                st, det = "skip", "necesita administrador"
            elif k == "hung":
                still = {p["I"] for p in refresh_find_hung()}
                todo = [p for p in hung_pids if p in still]
                if not todo:
                    st, det = "skip", "no había programas colgados"
                else:
                    closed = 0
                    for pid in todo:
                        r = subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True, timeout=20,
                                           creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
                        closed += r.returncode == 0
                    det = "%d cerrado(s)" % closed
            elif k == "temp":
                tg = [t for t in clean_targets() if t["key"] in ("user_temp", "win_temp")]
                sc = clean_scan(tg, admin, cancel)
                r = clean_run(tg, [t["key"] for t in tg], sc, cancel)
                det = "%s liberados" % fmt_bytes(r["freed"])
            elif k == "dns":
                r = subprocess.run(["ipconfig", "/flushdns"], capture_output=True, timeout=30,
                                   creationflags=CREATE_NO_WINDOW, stdin=subprocess.DEVNULL)
                if r.returncode != 0:
                    st, det = "error", "ipconfig devolvió %d" % r.returncode
            elif k == "ram":
                if game_running:
                    st, det = "skip", "estás midiendo un juego"
                else:
                    r_ = ram_trim()
                    if r_.get("before") is not None and r_.get("after") is not None:
                        det = "%.1f GB liberados" % (max(0.0, r_["before"] - r_["after"]) / 1024)
            elif k == "standby":
                refresh_purge_standby()
            elif k == "time":
                ok, out = run_ps("$s = Get-Service w32time; if ($s.StartType -eq 'Disabled') { 'desactivado' } else { "
                                 "if ($s.Status -ne 'Running') { Start-Service w32time; Start-Sleep -Seconds 2 }; "
                                 "w32tm /resync /force | Out-Null; if ($LASTEXITCODE -ne 0) { 'fallo' } else { 'ok' } }",
                                 timeout=60)
                if not ok:
                    st, det = "error", (out or "")[:120]
                elif "desactivado" in (out or ""):
                    st, det = "skip", "el servicio de hora de Windows está desactivado"
                elif "fallo" in (out or ""):
                    st, det = "error", "Windows no pudo conectarse al servidor de hora (¿sin internet?)"
            elif k == "net":
                ok, out = run_ps("$a = @(Get-NetAdapter -Physical | Where-Object Status -eq 'Up'); "
                                 "$a | Restart-NetAdapter -Confirm:$false; Start-Sleep -Seconds 6; $a.Count", timeout=90)
                if not ok:
                    st, det = "error", (out or "")[:120]
                else:
                    det = "conexión renovada"
            elif k == "search":
                ok, out = run_ps("$s = Get-Service WSearch -ErrorAction SilentlyContinue; if (-not $s) { 'no' } "
                                 "elseif ($s.StartType -eq 'Disabled') { 'desactivado' } "
                                 "else { Restart-Service WSearch -Force -ErrorAction Stop; 'ok' }", timeout=90)
                if not ok:
                    st, det = "error", (out or "")[:120]
                elif "no" == (out or "").strip() or "desactivado" in (out or ""):
                    st, det = "skip", "la búsqueda de Windows está desactivada en esta PC"
            elif k == "audio":
                ok, out = run_ps("Restart-Service -Name Audiosrv -Force -ErrorAction Stop", timeout=60)
                if not ok:
                    st, det = "error", (out or "")[:120]
            elif k == "bt":
                ok, out = run_ps(REFRESH_BT_PS, timeout=90)
                n_ = (out or "").strip().splitlines()[-1:] if ok else []
                if not ok:
                    st, det = "error", (out or "")[:120]
                elif n_ and n_[0].strip().isdigit() and int(n_[0]) == 0:
                    det = "servicio reiniciado (no se encontró el adaptador)"
                else:
                    det = "servicio y adaptador reiniciados"
            elif k == "gpu":
                if game_running:
                    st, det = "skip", "estás midiendo un juego"
                else:
                    refresh_gpu_reset()
                    time.sleep(3)
            elif k == "explorer":
                det = refresh_explorer()
        except Cancelled:
            raise
        except Exception as e:
            log_event("ERROR", "Refrescar PC: falló el paso '%s'" % k, sys.exc_info())
            st, det = "error", str(e)[:120]
        res[k] = (st, det)
        if on_step:
            on_step(i + 1, len(order), k, st, det)
    log_event("INFO", "Refrescar PC: " + "; ".join("%s=%s %s" % (k, v[0], v[1]) for k, v in res.items()))
    return res


# ---- Monitor: Windows a veces deja el monitor en 60 Hz aunque soporte 144/165 (cable nuevo, driver reinstalado...).
DISPLAY_CHANGES_FILE = "pantalla_cambios.json"


def _norm_hz(hz):
    hz = int(hz or 0)
    if not 24 <= hz <= 1000:
        return None
    return hz + 1 if hz + 1 in (24, 30, 60, 75, 120, 144, 165, 240, 360) else hz


def display_devices():
    """Monitores conectados al escritorio: [(nombre_de_Windows, nombre_del_monitor)]. Vacío fuera de Windows."""
    if not IS_WINDOWS:
        return []
    out = []
    try:
        import ctypes
        from ctypes import wintypes

        class DISPLAY_DEVICEW(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("DeviceName", wintypes.WCHAR * 32),
                        ("DeviceString", wintypes.WCHAR * 128), ("StateFlags", wintypes.DWORD),
                        ("DeviceID", wintypes.WCHAR * 128), ("DeviceKey", wintypes.WCHAR * 128)]
        u32 = ctypes.windll.user32
        for i in range(16):
            dd = DISPLAY_DEVICEW()
            dd.cb = ctypes.sizeof(dd)
            if not u32.EnumDisplayDevicesW(None, i, ctypes.byref(dd), 0):
                break
            if dd.StateFlags & 1:                         # DISPLAY_DEVICE_ATTACHED_TO_DESKTOP
                mon = DISPLAY_DEVICEW()
                mon.cb = ctypes.sizeof(mon)
                name = ""
                if u32.EnumDisplayDevicesW(dd.DeviceName, 0, ctypes.byref(mon), 0):
                    name = mon.DeviceString
                out.append((dd.DeviceName, name or dd.DeviceString))
    except Exception:
        log_event("WARN", "No se pudo listar los monitores", sys.exc_info())
    return out


def display_max_hz(device):
    """Mayor frecuencia que el monitor ofrece en la resolución actual (sin modos entrelazados)."""
    import ctypes
    cur = display_mode(device)
    if not cur:
        return None
    best = 0
    dm = _devmode_cls()()
    dm.dmSize = ctypes.sizeof(dm)
    for i in range(4000):
        if not ctypes.windll.user32.EnumDisplaySettingsW(device, i, ctypes.byref(dm)):
            break
        if (int(dm.dmPelsWidth), int(dm.dmPelsHeight)) == cur[:2] and not dm.dmDisplayFlags & 2 \
                and dm.dmBitsPerPel >= 24:
            best = max(best, _norm_hz(dm.dmDisplayFrequency) or 0)
    return best or None


def monitor_hz_check():
    """[{dev, name, w, h, cur, max}] de los monitores que están por debajo de lo que soportan (10 Hz o más)."""
    out = []
    for dev, name in display_devices():
        try:
            cur = display_mode(dev)
            mx = display_max_hz(dev)
            if cur and cur[2] and mx and mx >= cur[2] + 10:
                out.append({"dev": dev, "name": name, "w": cur[0], "h": cur[1], "cur": cur[2], "max": mx})
        except Exception:
            log_event("WARN", "No se pudo revisar la frecuencia de un monitor", sys.exc_info(), context=dev)
    return out


def monitor_set_hz(dev, hz):
    """Pone el monitor en hz (misma resolución). Primero le pregunta a Windows si se puede; guarda el cambio."""
    import ctypes
    cur = display_mode(dev)
    dm = _devmode_cls()()
    dm.dmSize = ctypes.sizeof(dm)
    found = False
    for i in range(4000):                          # el modo exacto que ofrece el monitor (59,94 → 59, 143,9 → 143...)
        if not ctypes.windll.user32.EnumDisplaySettingsW(dev, i, ctypes.byref(dm)):
            break
        if cur and (int(dm.dmPelsWidth), int(dm.dmPelsHeight)) == cur[:2] and not dm.dmDisplayFlags & 2 \
                and dm.dmBitsPerPel >= 24 and _norm_hz(dm.dmDisplayFrequency) == hz:
            found = True
            break
    if not found:
        raise OSError("el monitor no ofrece %d Hz en esta resolución" % hz)
    dm.dmFields = 0x40000 | 0x80000 | 0x100000 | 0x400000      # BITSPERPEL | PELSWIDTH | PELSHEIGHT | DISPLAYFREQUENCY
    f = ctypes.windll.user32.ChangeDisplaySettingsExW
    if f(dev, ctypes.byref(dm), None, 2, None) != 0:            # CDS_TEST
        raise OSError("Windows no aceptó %d Hz" % hz)
    r = f(dev, ctypes.byref(dm), None, 1, None)                 # CDS_UPDATEREGISTRY: queda guardado
    if r not in (0, 1):                                        # 1 = hace falta reiniciar
        raise OSError("Windows no pudo cambiar a %d Hz (código %d)" % (hz, r))
    _HZ_CACHE.clear()
    try:
        if not DATA_ROOT:
            return r == 1
        p = os.path.join(DATA_ROOT, DISPLAY_CHANGES_FILE)
        hist = []
        try:
            with open(p, encoding="utf-8") as fh:
                hist = json.load(fh)
        except Exception:
            pass
        hist = (hist if isinstance(hist, list) else [])[-19:] + [
            {"when": datetime.datetime.now().isoformat(timespec="seconds"), "dev": dev,
             "before": cur[2] if cur else None, "after": hz}]
        atomic_write_text(p, json.dumps(hist, ensure_ascii=False, indent=1))
    except Exception:
        log_event("WARN", "No se pudo guardar el cambio de frecuencia", sys.exc_info())
    return r == 1


# ---- Driver de video: lo lee del registro (instantáneo). No descarga nada: avisa y abre la página oficial.
GPU_DRIVER_OLD_DAYS = 150
GPU_DRIVER_PAGES = (("nvidia", "https://www.nvidia.com/en-us/geforce/drivers/"),
                    ("geforce", "https://www.nvidia.com/en-us/geforce/drivers/"),
                    ("amd", "https://www.amd.com/en/support/download/drivers.html"),
                    ("radeon", "https://www.amd.com/en/support/download/drivers.html"),
                    ("intel", "https://www.intel.com/content/www/us/en/support/detect.html"),
                    ("arc", "https://www.intel.com/content/www/us/en/support/detect.html"))
_GPU_NOT_DEDICATED = r"Microsoft|Basic|Remote|Virtual|Parsec|Meta|Radeon(\(TM\))? Graphics$|UHD|Iris|HD Graphics|\d{3}M\b"


def gpu_drivers():
    """[{name, date, version}] de las placas de video instaladas (date: datetime.date o None)."""
    out = []
    if not IS_WINDOWS:
        return out
    try:
        import winreg
        base = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as k:
            for i in range(32):
                try:
                    sub = winreg.EnumKey(k, i)
                except OSError:
                    break
                if not sub.isdigit():
                    continue
                try:
                    with winreg.OpenKey(k, sub) as k2:
                        g = {"name": str(winreg.QueryValueEx(k2, "DriverDesc")[0]), "date": None, "version": "", "sw": ""}
                        try:                            # versión "de marketing" de AMD (la que muestra Adrenalin)
                            g["sw"] = str(winreg.QueryValueEx(k2, "RadeonSoftwareVersion")[0]).strip()
                        except OSError:
                            pass
                        for nm_ in ("DriverDate", "DriverVersion"):
                            try:
                                v_ = str(winreg.QueryValueEx(k2, nm_)[0])
                            except OSError:
                                continue
                            if nm_ == "DriverVersion":
                                g["version"] = v_
                            else:
                                try:
                                    m_, d_, y_ = (int(x) for x in v_.split("-"))
                                    g["date"] = datetime.date(y_, m_, d_)
                                except Exception:
                                    pass
                        out.append(g)
                except OSError:
                    continue
    except Exception:
        log_event("WARN", "No se pudo leer el driver de video", sys.exc_info())
    return out


def driver_friendly(name, version, sw=""):
    """La versión del driver como la conoce la gente: AMD → "Adrenalin 26.11.2" (Windows la guarda como
    32.0.32029.2010), NVIDIA → "566.36" (Windows: 32.0.15.6636). Si no se sabe, el número de Windows. Lógica pura."""
    n_ = (name or "").lower()
    if sw and re.match(r"^\d{2}\.\d{1,2}(\.\d+)*$", sw):
        return "Adrenalin %s" % sw
    if "nvidia" in n_ or "geforce" in n_ or "rtx" in n_:
        p_ = (version or "").split(".")
        if len(p_) == 4 and all(x.isdigit() for x in p_):
            d_ = (p_[2] + p_[3].zfill(4))[-5:]
            return "%s.%s" % (d_[:3], d_[3:])
    return version or ""


def _sw_date(sw):
    """Fecha aproximada de un driver de AMD por su versión de Adrenalin (26.11.2 → noviembre de 2026)."""
    m_ = re.match(r"^(\d{2})\.(\d{1,2})", sw or "")
    if not m_:
        return None
    try:
        return datetime.date(2000 + int(m_.group(1)), int(m_.group(2)), 15)
    except ValueError:
        return None


def gpu_driver_check(drivers=None, today=None):
    """None si está todo bien; si no {"kind": "basic"|"old", "name", "date", "version", "days", "url"}."""
    ds = gpu_drivers() if drivers is None else drivers
    if not ds:
        return None
    real = [g for g in ds if not re.search(_GPU_NOT_DEDICATED, g["name"], re.I)]
    if not real:
        if any(re.search(r"Basic Display|Básico", g["name"], re.I) for g in ds):
            return {"kind": "basic", "name": ds[0]["name"], "date": None, "version": "", "days": None, "url": None}
        return None                                # solo la integrada: Windows Update la mantiene
    g = dict(real[0])
    swd = _sw_date(g.get("sw"))
    if swd and (not g["date"] or swd > g["date"]):   # AMD a veces deja una fecha vieja en el driver nuevo
        g["date"] = swd
    if not g["date"]:
        return None
    days = ((today or datetime.date.today()) - g["date"]).days
    if days < GPU_DRIVER_OLD_DAYS:
        return None
    url = next((u for k, u in GPU_DRIVER_PAGES if k in g["name"].lower()), None)
    return dict(g, kind="old", days=days, url=url)


def recent_sessions(n=6, scan=80):
    """[(carpeta, resumen)] de las últimas partidas medidas (al menos 1 minuto jugado), la más nueva primero."""
    root = session_root()
    out = []
    if not root:
        return out
    try:
        names = sorted(os.listdir(root), reverse=True)
    except Exception:
        return out
    for nm_ in names[:scan]:
        d = os.path.join(root, nm_)
        try:
            with open(os.path.join(d, "resumen.json"), encoding="utf-8") as f:
                sm = json.load(f)
        except Exception:
            continue
        if sm.get("game") and (sm.get("play_duration") or 0) >= 60 and sm.get("avg_fps"):
            out.append((d, sm))
            if len(out) >= n:
                break
    return out


def _report_text(title, findings, verdict_ok, verdict_bad, extra=(), how=()):
    """Informe de texto con el mismo formato que los demás (así sale en la tarjeta de resultado)."""
    worst = max((SEV_ORDER.index(x[0]) for x in findings), default=0)
    L = ["INFORME DE DIAGNÓSTICO — %s (%s)" % (datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), title), "=" * 70,
         "VEREDICTO: " + (verdict_bad if worst >= SEV_ORDER.index(WARN) else verdict_ok), "", "HALLAZGOS"]
    for sv, t_, d_, a_ in findings:
        L.append("[%s] %s — %s" % (sv, t_, d_))
        if a_:
            L.append("      → %s" % a_)
    L += [""] + list(extra)
    if how:
        L += ["", "CÓMO LEERLO"] + ["- " + h_ for h_ in how]
    L += ["", "HERRAMIENTA: v%s" % VERSION]
    return "\n".join(L)


def region_finding(name, vals, ref_ms=None):
    """Hallazgo del ping (tiempo de conexión) a la región de los servidores. Lógica pura."""
    st = _net_stats(vals) if vals else None
    if not st or st.get("med") is None:
        return (WARN, "Ping a %s" % name, "No se pudo conectar (%d intento(s))." % (st or {}).get("sent", 0),
                "Puede ser un corte de internet o un firewall que bloquea conexiones salientes.")
    ref = (" Hasta el servidor de Cloudflare más cercano (%s) tarda %.0f ms: el viaje hasta allá suma unos %.0f ms." % (
        NET_INET, ref_ms, max(0.0, st["med"] - ref_ms))) if ref_ms is not None else ""
    det = "%.0f ms normalmente (mejor %.0f, peor %.0f, variación %.1f ms); sin respuesta %d de %d.%s" % (
        st["med"], st["min"], st["max"], st["jitter"], st["lost"], st["sent"], ref)
    # Se juzga con lo que se siente al jugar: cuánto se aleja lo normal del mejor caso y los picos grandes. El salto
    # entre una conexión y la siguiente (variación) también incluye lo que tarda el servidor de Amazon en atender,
    # así que solo cuenta como aviso suave.
    bad = st["lost"] >= 2 or (st["med"] - st["min"]) >= 25 or (st["p95"] - st["min"]) >= 80
    soft = not bad and (st["jitter"] >= 15 or (st["p95"] - st["min"]) >= 40)
    note = ("Es una conexión común: si tu router prioriza el tráfico de juegos (QoS, SQM), la partida puede andar más "
            "pareja que esto.")
    if bad:
        return (WARN, "Ping a %s" % name, det,
                "El camino hasta allá anduvo inestable: si tu red de casa y el ping sin carga están bien, es la ruta del "
                "proveedor. Repetí la prueba en otro horario para ver si cambia. " + note)
    if soft:
        return (INFO, "Ping a %s" % name, det,
                "Algo de variación, normal en hora pico; no debería notarse en el juego. " + note)
    return (OK, "Ping a %s" % name, det, "")


def net_full_report(res, region, dns_rank, dns_current, gw):
    """Informe de la prueba completa de red: carga (bufferbloat), router, San Pablo y DNS."""
    F = []
    P_ = res["phases"]
    word, lvl, tip = res["grade"]
    txt_, _t = net_summary(res)
    F.append(((INFO if res.get("noload") else OK) if lvl == "ok" else
              (CRIT if lvl == "bad" and P_["idle"]["med"] is None else WARN),
              "Para jugar online", txt_, tip))
    gs = res.get("gw_stats")
    if gs and gs.get("med") is not None:
        bad_ = (gs.get("loss") or 0) >= NET_LOSS_WARN
        F.append((WARN if bad_ else OK, "Red de tu casa (PC → router %s)" % (res.get("gw") or "?"),
                  "Responde en %s; perdidos %.0f %%." % (_ms_txt(gs["med"]), gs.get("loss") or 0),
                  "Si usás Wi-Fi probá con cable; si ya es cable, cambiá el cable o el puerto del router." if bad_ else ""))
    for name, vals in region or []:
        F.append(region_finding(name, vals, P_["idle"]["med"]))
    extra = []
    if dns_rank:
        sev, det, act = dns_verdict(dns_rank, dns_current, gw)
        F.append((sev, "DNS (traduce nombres de páginas y servidores a direcciones)", det, act))
        extra = ["DNS MEDIDOS (del más rápido al más lento)"]
        for x in dns_rank:
            extra.append("  %-22s %-15s nombres comunes %s · nombres nuevos %s · sin respuesta %.0f %%%s" % (
                x["name"], x["ip"], ("%.0f ms" % x["cached"]) if x["cached"] is not None else "—",
                ("%.0f ms" % x["uncached"]) if x["uncached"] is not None else "—", x["fail_pct"],
                "   ← el que usás" if x["ip"] == dns_current else ""))
    elif dns_rank is not None:
        F.append((INFO, "DNS (traduce nombres de páginas y servidores a direcciones)",
                  "No se pudo medir (ningún servidor respondió).", ""))
    how = ("Para jugar online: cuánto sube el ping cuando la conexión está cargada (alguien descarga o sube algo). Es lo "
           "que más se nota en una partida.",
           "Ping a San Pablo: los servidores de muchos juegos para Sudamérica están ahí. No responden ping, así que se "
           "mide el tiempo de abrir una conexión con Amazon en esa ciudad (es equivalente).",
           "DNS: solo se usa al conectarse (launcher, login, buscar partida, páginas). No cambia el ping dentro de la "
           "partida.")
    return _report_text("prueba de red", F, "RED BUENA PARA JUGAR.", "LA RED TIENE COSAS PARA MEJORAR (ver avisos).",
                        extra, how)


def net_long_report(meta, planned_s, cut=False):
    """Informe de la prueba larga: router e internet cada segundo, resumido por minuto."""
    rows = (meta or {}).get("rows") or []
    fp_ = {"per_sec": [(int(r[0]), 0) for r in rows]}
    analyze_net_play(fp_, meta)
    F = []
    for sv, t_, d_, a_ in net_findings(fp_):
        F.append((sv, t_.replace("durante el juego", "durante la prueba"), d_, a_))
    dur = (rows[-1][0] - rows[0][0]) if len(rows) > 1 else 0
    F.insert(0, (INFO, "Duración", "%s%s de pings al router y a internet, uno por segundo." % (
        fmt_dur(dur), (" (cortada antes de los %s)" % fmt_dur(planned_s)) if cut else ""), ""))
    extra = ["MINUTO A MINUTO (router: mediana y perdidos · internet: mediana, peor y perdidos)"]
    for k, g, i in net_minutes(rows):
        flag = "  ← casa" if g[1] else ("  ← proveedor" if i[2] or (i[1] or 0) >= (i[0] or 0) + NET_SPIKE_MS else "")
        extra.append("  %s  router %s, %d perdido(s) · internet %s (peor %s), %d perdido(s)%s" % (
            _hms(k), _ms_txt(g[0]) if g[2] else "—", g[1], ("%.0f ms" % i[0]) if i[0] is not None else "—",
            ("%.0f ms" % i[1]) if i[1] is not None else "—", i[2], flag))
    how = ("Router: tu red de casa (cable o Wi-Fi). Si acá se pierde algo, el problema está adentro de tu casa.",
           "Internet: hasta %s. Si el router responde bien y acá se pierde o sube mucho, es el proveedor." % NET_INET,
           "'← casa' y '← proveedor' marcan los minutos con problemas. El informe tiene fecha y hora: sirve como prueba "
           "para un reclamo.")
    return _report_text("estabilidad de la red", F, "RED ESTABLE DURANTE LA PRUEBA.",
                        "HUBO PROBLEMAS DE ESTABILIDAD (ver avisos y minuto a minuto).", extra, how)


def report_summary(text):
    """Del texto del informe: (veredicto, [(gravedad, título, detalle, qué hacer)], cuántos OK). Para la tarjeta de resumen."""
    verdict, items, n_ok, in_f = "", [], 0, False
    last = None
    for ln in (text or "").splitlines():
        if ln.startswith("VEREDICTO:"):
            verdict = ln[len("VEREDICTO:"):].strip()
        elif ln.strip() == "HALLAZGOS":
            in_f = True
        elif in_f and not ln.strip():
            break
        elif in_f:
            m_ = re.match(r"^\[(OK|INFO|AVISO|CRÍTICO)\] (.+?) — (.*)$", ln)
            if m_:
                if m_.group(1) == "OK":
                    n_ok += 1
                last = [m_.group(1), m_.group(2), m_.group(3), ""]
                items.append(last)
            elif last is not None and ln.strip().startswith("→"):
                last[3] = ln.strip()[1:].strip()
    return verdict, [tuple(x) for x in items], n_ok


def sessions_by_game(sessions):
    """Agrupa las partidas por juego: [(carpeta, resumen, cantidad, resumen_anterior)], el juego jugado último primero."""
    out, idx = [], {}
    for d, sm in sessions:
        g = sm.get("game")
        if g in idx:
            e_ = out[idx[g]]
            e_[2] += 1
            if e_[3] is None:
                e_[3] = sm
        else:
            idx[g] = len(out)
            out.append([d, sm, 1, None])
    return [tuple(x) for x in out]


_TOTALS_CACHE = {}


def game_totals(game, latest_dir=None):
    """Tiempo jugado y partidas medidas de un juego (lee los resumen.json una vez; se guarda hasta la próxima partida)."""
    key = (game, latest_dir)
    if key in _TOTALS_CACHE:
        return _TOTALS_CACHE[key]
    secs = n = 0
    for _d, sm in recent_sessions(500, scan=1000):
        if sm.get("game") == game:
            secs += sm.get("play_duration") or 0
            n += 1
    _TOTALS_CACHE.clear()
    _TOTALS_CACHE[key] = {"secs": secs, "n": n}
    return _TOTALS_CACHE[key]


def human_dur(secs):
    """'45 s', '32 min', '1 h 05 min'. Lógica pura."""
    secs = int(round(secs or 0))
    if secs < 60:
        return "%d s" % secs
    m_ = secs // 60
    if m_ < 60:
        return "%d min" % m_
    if m_ >= 600:                                  # 10 h o más: los minutos ya no importan
        return "{:,} h".format(m_ // 60).replace(",", ".")
    return "%d h %02d min" % (m_ // 60, m_ % 60)


def session_when_text(sdir, now=None):
    """'hace 3 h', 'ayer', 'el 24/11'... según el nombre de la carpeta de la sesión. Lógica pura."""
    try:
        t_ = datetime.datetime.strptime(os.path.basename(sdir or "")[:15], "%Y%m%d_%H%M%S")
    except Exception:
        return ""
    now = now or datetime.datetime.now()
    d_ = (now - t_).total_seconds()
    if d_ < 0:
        return ""
    if d_ < 3600:
        return "hace %d min" % max(1, d_ // 60)
    if d_ < 86400 and t_.date() == now.date():
        return "hace %d h" % (d_ // 3600)
    if (now.date() - t_.date()).days == 1:
        return "ayer"
    return "el %s" % t_.strftime("%d/%m")


def gm_compare(game, sessions=None):
    """Compara las partidas de un juego con y sin modo juego (hasta 5 de cada una). None si falta alguna de las dos."""
    ss = recent_sessions(40) if sessions is None else sessions
    w_, wo = [], []
    for _d, sm in ss:
        if sm.get("game") == game:
            (w_ if sm.get("game_mode") else wo).append(sm)

    def agg(lst):
        lst = lst[:5]
        play = sum(s.get("play_duration") or 0 for s in lst)
        return {"n": len(lst), "low1": sum(s.get("low1_fps") or 0 for s in lst) / len(lst),
                "trabas10": 600.0 * sum(s.get("notable_episodes") or 0 for s in lst) / play if play else 0.0}
    if not w_ or not wo:
        return None
    return {"with": agg(w_), "without": agg(wo)}


def gm_compare_text(c):
    if not c:
        return ""
    a, b = c["with"], c["without"]
    better = (a["trabas10"] < b["trabas10"] - 0.3) or (a["low1"] > b["low1"] * 1.05)
    worse = (a["trabas10"] > b["trabas10"] + 0.3) or (a["low1"] < b["low1"] * 0.95)
    verdict = ("te ayuda" if better and not worse else "no se nota diferencia" if not better and not worse
               else "no ayudó (puede ser casualidad: medí alguna partida más)")
    return ("Modo juego %s: trabas que se notan %.1f vs %.1f cada 10 min, 1 %% bajo %.0f vs %.0f FPS "
            "(%d con / %d sin)." % (verdict, a["trabas10"], b["trabas10"], a["low1"], b["low1"], a["n"], b["n"]))


def compress_old_captures(keep_dir=None, root=None):
    """Comprime (gzip) los cuadros_*.csv de las sesiones viejas: ocupan mucho (una partida de 4 horas, unos 400 MB) y
    solo hacen falta para reanalizar la última. Queda cuadros_*.csv.gz (~10 veces más chico), que se puede abrir o
    mandar. Escribe a .tmp, verifica y recién ahí borra el original. Devuelve (archivos, bytes ahorrados)."""
    import gzip
    root = root or session_root()
    n_, saved = 0, 0
    if not root or not os.path.isdir(root):
        return n_, saved
    keep = os.path.normcase(os.path.abspath(keep_dir)) if keep_dir else None
    for d in os.listdir(root):
        sd = os.path.join(root, d)
        if not os.path.isdir(sd) or (keep and os.path.normcase(os.path.abspath(sd)) == keep):
            continue
        for f in os.listdir(sd):
            src = os.path.join(sd, f)
            if f.endswith(".csv.gz.tmp"):                    # quedó a medias (se cerró el programa): se descarta
                try:
                    os.remove(src)
                except OSError:
                    pass
                continue
            if not (f.startswith("cuadros_") and f.endswith(".csv")):
                continue
            dst = src + ".gz"
            tmp = dst + ".tmp"
            try:
                size = os.path.getsize(src)
                with open(src, "rb") as fi, gzip.open(tmp, "wb", compresslevel=5) as fo:
                    shutil.copyfileobj(fi, fo, 1 << 20)
                with gzip.open(tmp, "rb") as fz:                 # verificación: se lee entero y mide lo mismo
                    total = 0
                    while True:
                        b_ = fz.read(1 << 20)
                        if not b_:
                            break
                        total += len(b_)
                if total != size:
                    raise IOError("la copia comprimida no coincide (%d de %d bytes)" % (total, size))
                os.replace(tmp, dst)
                saved += size - os.path.getsize(dst)
                os.remove(src)
                n_ += 1
            except Exception:
                log_event("WARN", "No se pudo comprimir una captura vieja", sys.exc_info(), context=src)
                try:
                    os.remove(tmp)
                except OSError:
                    pass
    if n_:
        log_event("INFO", "Capturas viejas comprimidas: %d (se liberaron %.0f MB)" % (n_, saved / 1048576.0))
    return n_, saved


def save_session(sdir, fp, extra_files=()):
    """Guarda el resumen de la sesión y mueve a la carpeta los archivos de la captura."""
    summ = {k: fp.get(k) for k in SUMMARY_KEYS}
    summ["n_events"] = len(fp.get("events") or [])
    summ["n_spikes"] = len(fp.get("spikes") or [])
    summ["n_episodes"] = len(fp.get("spike_episodes") or [])
    summ["notable_episodes"] = fp.get("notable_episodes")
    summ["when"] = datetime.datetime.now().isoformat(timespec="seconds")
    try:
        summ["matchnet"] = match_net_summary(fp.get("matchnet"))
    except Exception:
        pass
    try:
        summ["game_mode"] = gm_state_load() is not None        # para comparar partidas con y sin modo juego
    except Exception:
        summ["game_mode"] = False
    atomic_write_text(os.path.join(sdir, "resumen.json"), json.dumps(summ, ensure_ascii=False, indent=1))
    for src in extra_files:
        try:
            if src and os.path.exists(src):
                shutil.move(src, os.path.join(sdir, os.path.basename(src)))
        except Exception:
            log_event("WARN", "No se pudo mover %s a la carpeta de la sesión" % src, sys.exc_info())
    return summ


def previous_session(game, current_dir=None):
    """Resumen de la sesión anterior del mismo juego, o None."""
    root = session_root()
    if not root or not game:
        return None
    best = None
    for n in sorted(os.listdir(root)):
        d = os.path.join(root, n)
        if current_dir and os.path.normcase(os.path.abspath(d)) == os.path.normcase(os.path.abspath(current_dir)):
            continue
        try:
            with open(os.path.join(d, "resumen.json"), encoding="utf-8") as f:
                sm = json.load(f)
        except Exception:
            continue
        if (sm.get("metodo") or 1) != ANALYSIS_METHOD or (sm.get("play_duration") or 0) < 60:
            continue        # medida con otro cálculo o casi sin jugar (p. ej. todo en segundo plano): no sirve para comparar
        if (sm.get("game") or "").lower() == game.lower():
            if current_dir is None or n < os.path.basename(current_dir):
                best = (n, sm)
    if best:
        best[1]["_folder"] = best[0]
        return best[1]
    return None


def compare_lines(fp, prev):
    if not prev or not fp or fp.get("error"):
        return []
    L = ["", "COMPARACIÓN CON LA SESIÓN ANTERIOR (%s)" % prev.get("_folder", "")]

    def row(lab, key, unit="", better_up=True, fmt="%.1f"):
        a, b = prev.get(key), fp.get(key)
        if a is None or b is None:
            return
        dlt = b - a
        small = abs(dlt) <= max(abs(a) * 0.03, 0.5) if unit != " %" else abs(dlt) < 2
        good = None if small else ((dlt > 0) == better_up)
        L.append("  %-28s %s → %s%s  (%s%s%s)" % (lab, fmt % a, fmt % b, unit, "+" if dlt >= 0 else "", fmt % dlt,
                                                   " ≈ igual" if good is None else (" mejor" if good else " peor")))
    row("FPS promedio", "avg_fps")
    row("1% bajo", "low1_fps")
    row("0.1% bajo", "low01_fps")
    if prev.get("target") and fp.get("target") and int(prev["target"]) != int(fp["target"]):
        L.append("  Segundos bajo el objetivo     no se compara: el objetivo cambió (%d → %d FPS)" % (
            int(prev["target"]), int(fp["target"])))
    else:
        row("Segundos bajo el objetivo", "below_target_pct", " %", better_up=False, fmt="%.0f")
    row("Variación de cuadros", "var_pct", " %", better_up=False)
    a, b = prev.get("n_events"), len(fp.get("events") or [])
    if a is not None:
        L.append("  %-28s %d → %d" % ("Caídas", a, b))
    pd, cd = prev.get("display"), fp.get("display")
    if pd and cd and (pd.get("w"), pd.get("h")) != (cd.get("w"), cd.get("h")):
        L.append("  Ojo: la resolución cambió (%dx%d → %dx%d): los FPS no son directamente comparables." % (
            pd["w"], pd["h"], cd["w"], cd["h"]))
    if (prev.get("metodo") or 1) != (fp.get("metodo") or 1):
        L.append("  Ojo: la sesión anterior se analizó con el método viejo (contaba también el tiempo fuera de la partida y "
                 "otros tirones); la comparación es aproximada. Para compararla bien, reanalizala.")
    L.append("  Las partidas nunca son idénticas (mapa, jugadores, escenas): tomá diferencias chicas (< 5 %) como empate.")
    return L


HTML_TEMPLATE = r"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Informe de juego</title>
<style>
:root{color-scheme:light;--page:#f9f9f7;--surface:#fcfcfb;--ink:#0b0b0b;--ink2:#52514e;--muted:#898781;--grid:#e1e0d9;
--axis:#c3c2b7;--s1:#2a78d6;--s2:#eb6834;--warn:#fab219;--crit:#d03b3b;--good-text:#006300;--ring:rgba(11,11,11,.10)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;--page:#0d0d0d;--surface:#1a1a19;--ink:#f0efec;
--ink2:#c3c2b7;--muted:#898781;--grid:#2c2c2a;--axis:#383835;--s1:#3987e5;--s2:#d95926;--good-text:#0ca30c;--ring:rgba(255,255,255,.10)}}
:root[data-theme="dark"]{color-scheme:dark;--page:#0d0d0d;--surface:#1a1a19;--ink:#f0efec;--ink2:#c3c2b7;--muted:#898781;
--grid:#2c2c2a;--axis:#383835;--s1:#3987e5;--s2:#d95926;--good-text:#0ca30c;--ring:rgba(255,255,255,.10)}
*{box-sizing:border-box}body{margin:0;background:var(--page);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 48px}h1{font-size:24px;margin:0 0 4px}h2{font-size:17px;margin:28px 0 10px}
.sub{color:var(--ink2);margin:0}.card{background:var(--surface);border:1px solid var(--ring);border-radius:12px;padding:16px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-top:16px}
.tile .lab{color:var(--ink2);font-size:13px}.tile .val{font-size:28px;font-weight:600;font-variant-numeric:tabular-nums}
.tile .dl{font-size:13px;color:var(--ink2)}.up{color:var(--good-text)}.down{color:var(--crit)}
.chart{position:relative}.chart svg{display:block;width:100%;height:auto}.legend{display:flex;gap:16px;color:var(--ink2);font-size:13px;margin-bottom:6px}
.key{display:inline-block;width:14px;height:3px;border-radius:2px;vertical-align:middle;margin-right:6px}
.tip{position:absolute;pointer-events:none;background:var(--surface);border:1px solid var(--ring);border-radius:8px;padding:6px 10px;
font-size:13px;box-shadow:0 2px 8px rgba(0,0,0,.15);display:none;white-space:nowrap;font-variant-numeric:tabular-nums}
table{width:100%;border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--grid)}
th{color:var(--ink2);font-weight:600}.wrap{overflow-x:auto}ul{margin:0;padding-left:20px}li{margin:4px 0}
.lights{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.light{display:flex;align-items:center;gap:6px;padding:6px 12px;
border-radius:999px;background:var(--surface);border:1px solid var(--ring);font-size:13px}.light small{color:var(--ink2)}
.dot{width:12px;height:12px;border-radius:50%;background:var(--muted)}.light.g .dot{background:#1f9d55;box-shadow:0 0 6px #1f9d5588}
.light.y .dot{background:var(--warn);box-shadow:0 0 6px #fab21988}.light.r .dot{background:var(--crit);box-shadow:0 0 6px #d03b3b88}
.sev{font-weight:600}.sev.CRÍTICO{color:var(--crit)}.note{color:var(--muted);font-size:13px}
details summary{cursor:pointer;color:var(--ink2)}.badge{display:inline-block;padding:1px 8px;border-radius:999px;border:1px solid var(--ring);font-size:12px;color:var(--ink2)}
</style></head><body><main>
<h1>__ICON____TITLE__</h1><p class="sub">__SUBTITLE__</p>
__LIGHTS__<div class="tiles">__TILES__</div>
<h2>Qué hacer</h2><div class="card"><ul>__RECS__</ul></div>
<h2 id="c1h">FPS por segundo</h2><div class="card chart" id="c1"><div class="note">Línea punteada: objetivo de __TARGET__ FPS. Bandas amarillas: caídas detectadas. Bandas grises: fuera de la partida, no se cuentan (pasá el mouse para ver el detalle).</div><div class="tip"></div></div>
<h2>Uso de CPU y GPU</h2><div class="card chart" id="c2"><div class="legend"><span><span class="key" style="background:var(--s1)"></span>Hilo del CPU más cargado</span><span><span class="key" style="background:var(--s2)"></span>GPU</span></div><div class="tip"></div></div>
__MEMORY__
<h2>Caídas de FPS</h2><div class="card wrap">__EVENTS__</div>
<h2>Trabas (tirones)</h2><div class="card wrap">__SPIKES__</div>
__COMPARE__
<h2>Sistema y estabilidad</h2><div class="card"><p><b>__VERDICT__</b></p><ul>__FINDINGS__</ul><p class="note">__SYSTEM__</p></div>
<h2>Datos</h2><div class="card"><details><summary>__TABLE_TITLE__</summary><div class="wrap">__TABLE__</div></details></div>
<p class="note">Generado por Diagnóstico de PC y juegos __VERSION__. La causa de cada caída se estima por cuadro (tiempo de CPU y de GPU medido por PresentMon); es una orientación, no una medición exacta.</p>
</main>
<script>
const D=__DATA__;
function css(v){return getComputedStyle(document.documentElement).getPropertyValue(v).trim()}
function hms(t){const d=new Date(t*1000);return d.toLocaleTimeString('es-AR',{hour12:false})}
function draw(id,series,yMax,yLab,bands,target){
 const el=document.getElementById(id),tip=el.querySelector('.tip');el.querySelectorAll('svg').forEach(s=>s.remove());
 const W=Math.max(320,el.clientWidth-32),H=Math.round(Math.min(320,Math.max(200,W*0.32))),m={l:44,r:16,t:12,b:28};
 const xs=D.ps.map(r=>r[0]);if(!xs.length)return;const x0=xs[0],x1=xs[xs.length-1]||x0+1;
 const X=t=>m.l+(t-x0)/(x1-x0||1)*(W-m.l-m.r),Y=v=>m.t+(1-v/yMax)*(H-m.t-m.b);
 const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 '+W+' '+H);
 svg.setAttribute('role','img');svg.setAttribute('aria-label',yLab);
 const add=(tag,a)=>{const e=document.createElementNS(ns,tag);for(const k in a)e.setAttribute(k,a[k]);svg.appendChild(e);return e};
 (D.out||[]).forEach(b=>{add('rect',{x:X(b[0]),y:m.t,width:Math.max(2,X(b[1]+1)-X(b[0])),height:H-m.t-m.b,fill:css('--muted'),'fill-opacity':.16})});
 (bands||[]).forEach(b=>{add('rect',{x:X(b[0]),y:m.t,width:Math.max(2,X(b[1]+1)-X(b[0])),height:H-m.t-m.b,fill:css('--warn'),'fill-opacity':.18})});
 const step=yMax<=100?25:Math.ceil(yMax/4/10)*10;for(let v=0;v<=yMax+0.1;v+=step){add('line',{x1:m.l,x2:W-m.r,y1:Y(v),y2:Y(v),stroke:v?css('--grid'):css('--axis'),'stroke-width':1});
  const t=add('text',{x:m.l-6,y:Y(v)+4,'text-anchor':'end','font-size':11,fill:css('--muted')});t.textContent=v}
 const nt=Math.min(6,Math.floor(W/140));for(let i=0;i<=nt;i++){const t=x0+(x1-x0)*i/nt;const e=add('text',{x:X(t),y:H-8,'text-anchor':i==0?'start':i==nt?'end':'middle','font-size':11,fill:css('--muted')});e.textContent=hms(t).slice(0,5)}
 if(target){add('line',{x1:m.l,x2:W-m.r,y1:Y(target),y2:Y(target),stroke:css('--muted'),'stroke-width':1,'stroke-dasharray':'4 4'})}
 if(id==='c1'&&D.lo){let up='',dn='';D.ps.forEach((r,j)=>{up+=(j?'L':'M')+X(r[0]).toFixed(1)+' '+Y(Math.min(D.hi[j],yMax)).toFixed(1)});
  for(let j=D.ps.length-1;j>=0;j--)dn+='L'+X(D.ps[j][0]).toFixed(1)+' '+Y(Math.min(D.lo[j],yMax)).toFixed(1);
  add('path',{d:up+dn+'Z',fill:css('--s1'),'fill-opacity':.16,stroke:'none'})}
 series.forEach(s=>{let d='',pen=false;D.ps.forEach(r=>{const v=s.get(r);if(v==null){pen=false;return}d+=(pen?'L':'M')+X(r[0]).toFixed(1)+' '+Y(Math.min(v,yMax)).toFixed(1);pen=true});
  add('path',{d:d,fill:'none',stroke:css(s.c),'stroke-width':2,'stroke-linejoin':'round','stroke-linecap':'round'})});
 const cross=add('line',{y1:m.t,y2:H-m.b,stroke:css('--axis'),'stroke-width':1,visibility:'hidden'});
 const dots=series.map(s=>add('circle',{r:4,fill:css(s.c),stroke:css('--surface'),'stroke-width':2,visibility:'hidden'}));
 el.appendChild(svg);
 svg.addEventListener('mousemove',ev=>{const bb=svg.getBoundingClientRect(),px=(ev.clientX-bb.left)*W/bb.width;
  const t=x0+(px-m.l)/(W-m.l-m.r)*(x1-x0);let i=0,best=1e18;D.ps.forEach((r,j)=>{const dd=Math.abs(r[0]-t);if(dd<best){best=dd;i=j}});const r=D.ps[i];
  cross.setAttribute('x1',X(r[0]));cross.setAttribute('x2',X(r[0]));cross.setAttribute('visibility','visible');
  let h='<b>'+hms(r[0])+(D.bin>1?'–'+hms(r[0]+D.bin):'')+'</b>';series.forEach((s,k)=>{const v=s.get(r);if(v==null){dots[k].setAttribute('visibility','hidden');return}
   dots[k].setAttribute('cx',X(r[0]));dots[k].setAttribute('cy',Y(Math.min(v,yMax)));dots[k].setAttribute('visibility','visible');h+='<br>'+s.n+(D.bin>1?' (promedio)':'')+': '+Math.round(v)+s.u});
  if(id==='c1'&&D.lo)h+='<br>Mínimo '+D.lo[i]+' · máximo '+D.hi[i];
  const b=(bands||[]).find(b=>r[0]>=b[0]&&r[0]<=b[1]);if(b)h+='<br>Caída: '+b[3];
  const o=(D.out||[]).find(b=>r[0]>=b[0]&&r[0]<=b[1]);if(o)h+='<br>Fuera de la partida: '+o[2];
  tip.innerHTML=h;tip.style.display='block';const left=X(r[0])/W*bb.width;tip.style.left=Math.min(left+14,bb.width-tip.offsetWidth)+'px';tip.style.top='28px'});
 svg.addEventListener('mouseleave',()=>{tip.style.display='none';cross.setAttribute('visibility','hidden');dots.forEach(d=>d.setAttribute('visibility','hidden'))});
}
function all(){const inOut=t=>(D.out||[]).some(b=>t>=b[0]&&t<=b[1]);const mx=Math.max(D.target*1.15,...D.ps.filter(r=>!inOut(r[0])).map(r=>r[1]));const yMax=Math.ceil(mx/20)*20;
 draw('c1',[{n:'FPS',c:'--s1',u:'',get:r=>r[1]}],yMax,'FPS por segundo',D.ev,D.target);
 draw('c2',[{n:'Hilo del CPU más cargado',c:'--s1',u:' %',get:r=>r[2]},{n:'GPU',c:'--s2',u:' %',get:r=>r[3]}],100,'Uso de CPU y GPU',D.ev,null);
 const c4=document.getElementById('c4');if(c4)draw('c4',[{n:'Internet',c:'--s1',u:' ms',get:r=>r[7]},{n:'Router',c:'--s2',u:' ms',get:r=>r[6]}],+c4.dataset.ymax,'Ping',D.ev,null);
 if(document.getElementById('c3'))draw('c3',[{n:'RAM usada',c:'--s1',u:' %',get:r=>r[4]},{n:'Memoria de video usada',c:'--s2',u:' %',get:r=>r[5]}],100,'Memoria usada',D.ev,null)}
if(D.bin>1){const h=document.getElementById('c1h');if(h)h.textContent='FPS a lo largo de la partida';
 const n=document.querySelector('#c1 .note');if(n)n.textContent='La partida es larga: cada punto resume '+D.bin+' segundos. Línea: el promedio; sombreado: del mínimo al máximo de ese tramo (ahí se ven las caídas). '+n.textContent}
all();let rt;window.addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(all,150)});
window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change',all);
</script></body></html>"""


CAUSE_NOTE = {"cpu": "CPU: el procesador no preparó los cuadros a tiempo (la placa de video esperaba).",
              "gpu": "GPU: la placa de video estuvo al límite (trabajó casi todo el tiempo de cada cuadro).",
              "tiron": "Tirón: un cuadro trabado bajó el promedio de ese segundo; el detalle está en Trabas.",
              "tope": "Tope de FPS: el juego se limitó a sí mismo."}
CAUSE_SHORT = {"gpu": "GPU", "cpu": "CPU", "nogpu": "No es la GPU", "otro": "Otro", "tope": "Tope de FPS", "tiron": "Tirón", "?": "—"}
# En un tirón el cuadro largo casi siempre se ve "del lado del CPU": el juego se trabó cargando datos o sombreadores,
# no es que al procesador le falte potencia. Por eso los tirones usan su propio texto.
SPIKE_TXT = {"gpu": "la GPU tardó en dibujar ese cuadro", "?": "sin datos"}
SPIKE_DEFAULT = "el juego se trabó preparando el cuadro (carga de datos o sombreadores)"
SPIKE_SHORT = {"gpu": "GPU", "?": "—"}


LIGHT_GROUPS = (   # (nombre, prefijos de títulos de hallazgos que cuentan para ese ícono)
    ("CPU", ("VSOC", "Infinity Fabric", "Intel de 13", "Consumo del CPU")),
    ("GPU", ()),
    ("RAM", ("Memoria RAM durante", "Paginación", "Velocidad de la RAM", "Voltaje de RAM alto", "Errores en el test de RAM")),
    ("Video", ("Memoria de video durante",)),
    ("Disco", ("Disco ", "Espacio libre", "Temperatura del disco")),
    ("Temperaturas", ("Temperatura del CPU",)),
    ("Red", ("Red de tu casa", "Internet durante")),
    ("Estabilidad", ("Errores WHEA", "Otros WHEA", "Reinicios", "BugCheck")),
)


def status_lights(fp, findings):
    """Semáforo del informe: [(nombre, 0 verde / 1 amarillo / 2 rojo / None sin datos, motivo)]. Lógica pura:
    usa los hallazgos ya calculados y las caídas por causa; no mide nada nuevo."""
    rank = {WARN: 1, CRIT: 2}            # OK e INFO = verde
    out = []
    ev = (fp or {}).get("events") or []
    for name, prefixes in LIGHT_GROUPS:
        lvl, why = None, []
        for sev, title, detail, _a in findings or []:
            if prefixes and any(title.startswith(p_) for p_ in prefixes):
                r = rank.get(sev, 0)
                if lvl is None or r > lvl:
                    lvl, why = r, []
                if r == lvl and r > 0:
                    why.append(title)
        if name in ("CPU", "GPU") and fp and not fp.get("error"):
            causes = ("cpu", "nogpu") if name == "CPU" else ("gpu",)
            n = sum(1 for e in ev if e["cause"] in causes)
            mins = max(1.0, (fp.get("play_duration") or 60) / 60.0)
            r = 1 if n >= 3 and n / mins >= 2 else 0     # 2+ por minuto; limitar FPS no es falla: como mucho amarillo
            if lvl is None or r > lvl:
                lvl, why = r, []
            if n and r == lvl and r > 0:
                why.append("limitó los FPS en %d caída(s) (no es una falla, es el límite de rendimiento)" % n)
        if lvl is None:
            out.append((name, None, "sin datos en esta sesión"))
        else:
            out.append((name, lvl, "; ".join(why) if why else "bien"))
    if fp and not fp.get("error") and fp.get("spike_episodes") is not None:
        rate = fp.get("spike_rate_after", 0) or 0
        nn = fp.get("notable_episodes") or 0
        r = 2 if (rate >= 3 or (nn >= 50 and rate >= 1)) else (1 if spikes_significant(fp) else 0)
        out.append(("Trabas", r, ("%d que se notan (%.1f por minuto)" % (nn, rate)) if r else "pocas o ninguna"))
    return out


def lights_html(lights):
    if not lights:
        return ""
    E = _html.escape
    txt = {0: "Bien", 1: "Revisar", 2: "Problema", None: "Sin datos"}
    cls = {0: "g", 1: "y", 2: "r", None: "n"}
    return '<div class="lights">%s</div>' % "".join(
        '<div class="light %s" title="%s"><span class="dot"></span><b>%s</b><small>%s</small></div>' % (
            cls[l_], E("%s: %s" % (n_, w_)), E(n_), txt[l_]) for n_, l_, w_ in lights)


def build_html_report(fp, verdict, findings, sysinfo, prev, recs):
    E = _html.escape
    game = fp.get("game") or "juego"
    when = datetime.datetime.fromtimestamp(fp["per_sec"][0][0]).strftime("%d/%m/%Y %H:%M") if fp.get("per_sec") else ""

    def tile(lab, val, dl=""):
        return '<div class="card tile"><div class="lab">%s</div><div class="val">%s</div><div class="dl">%s</div></div>' % (E(lab), E(val), dl)

    def delta(key, better_up=True):
        if not prev or prev.get(key) is None or fp.get(key) is None:
            return ""
        if key == "below_target_pct" and prev.get("target") and int(prev["target"]) != int(fp.get("target") or 0):
            return "La sesión anterior usó otro objetivo (%d FPS)" % int(prev["target"])
        d = fp[key] - prev[key]
        small = abs(d) < 2 if key == "below_target_pct" else abs(d) <= max(abs(prev[key]) * 0.03, 0.5)
        if small:
            return "≈ igual que la sesión anterior"
        good = (d > 0) == better_up
        return '<span class="%s">%s %s%.0f</span> vs sesión anterior' % ("up" if good else "down", "▲" if d > 0 else "▼", "+" if d > 0 else "", d)
    sh = fp.get("share") or {}
    lim = "—"
    if sh:
        k = max(("gpu", "cpu", "nogpu", "otro", "tope"), key=lambda x: sh.get(x, 0))
        lim = CAUSE_SHORT[k]
    tiles = "".join([
        tile("FPS promedio" + (" (reales)" if fp.get("gen_frames") else ""), "%.0f" % fp["avg_fps"],
             E("Se ven ~%.0f con generación de cuadros" % fp["shown_fps"]) if fp.get("gen_frames") else delta("avg_fps")),
        tile("1 % bajo", "%.0f" % fp["low1_fps"], delta("low1_fps")),
        tile("0.1 % bajo", "%.0f" % fp["low01_fps"], delta("low01_fps")),
        tile("Tiempo bajo %d FPS" % fp["target"], "%.0f %%" % fp["below_target_pct"],
             E("Tope del propio juego (tu objetivo: %d)" % fp["target_user"]) if fp.get("target_is_cap")
             else E("Frecuencia de la pantalla (tu objetivo: %d)" % fp["target_user"]) if fp.get("target_is_screen")
             else delta("below_target_pct", better_up=False)),
        tile("Limita la mayoría de los cuadros", lim, "GPU %.0f %% · CPU %.0f %% de los cuadros" % (sh.get("gpu", 0), sh.get("cpu", 0) + sh.get("nogpu", 0)) if sh else ""),
        tile("Trabas que se notan", "%d" % fp.get("notable_episodes", 0),
             E("%d trabas en total · %.1f por minuto después de los 2 primeros minutos" % (
                 len(fp.get("spike_episodes") or []), fp.get("spike_rate_after", 0)))),
    ])
    ev = fp.get("events") or []
    if ev:
        rows = "".join("<tr><td>%s–%s</td><td>%d</td><td>%.0f</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            _hms(e["start"]), _hms(e["end"] + 1), e["min_fps"], e["avg_fps"], E(CAUSE_SHORT.get(e["cause"], e["cause"])),
            ("%.0f %%" % e["gpu_load"]) if e["gpu_load"] is not None else "—", ("%.0f %%" % e["cpu_max"]) if e["cpu_max"] is not None else "—")
            for e in sorted(ev, key=lambda e: e["start"]))
        events = ("<table><tr><th>Hora</th><th>FPS mín.</th><th>FPS prom.</th><th>Causa probable</th><th>GPU</th><th>Hilo CPU</th></tr>%s</table>"
                  '%s') % (rows, ('<p class="note">%s</p>' % " ".join(CAUSE_NOTE[k] for k in CAUSE_NOTE if any(
                      e["cause"] == k for e in ev))) if any(e["cause"] in CAUSE_NOTE for e in ev) else "")
    else:
        events = "<p>No hubo caídas por debajo del 85 % de lo normal.</p>"
    eps = sorted(fp.get("spike_episodes") or [], key=lambda e_: -e_["worst"])
    if eps:
        WHO_SHORT = {"juego": "El juego (video libre)", "gpu": "Placa de video", "otro": "Fuera del juego"}
        sm_h, _m = spike_summary(fp)
        spikes = ("%s<table><tr><th>Hora</th><th>Peor cuadro</th><th>Cuadros lentos</th><th>¿Se nota?</th><th>Quién lo demoró</th>"
                  "<th>Qué pasaba</th></tr>%s</table>"
                  % ((('<p>De las que se notan: %s.</p>' % E(sm_h)) if sm_h else "") + "".join(
                      '<p><b>Tramo inestable</b> %s. Cada tirón que se nota de adentro está en la tabla.</p>' % E(tramo_txt(t_))
                      for t_ in fp.get("spike_tramos") or []),
                     "".join("<tr><td>%s</td><td>%.0f ms</td><td>%d</td><td>%s</td><td title=\"%s\">%s</td><td>%s</td></tr>" % (
                      E(ep_when(e_)), e_["worst"], e_["n"], "Sí" if e_["notable"] else "Apenas",
                      E(e_.get("who_txt") or ""), E(WHO_SHORT.get(e_.get("who"), "—")),
                      E(e_.get("ctx_txt") or SPIKE_SHORT.get(e_["cause"], "Traba del juego (datos/sombreadores)")))
                      for e_ in eps[:12])))
        spikes += ('<p class="note">Traba: uno o más cuadros que tardan 2,5 veces más que los anteriores (y más de 20 ms), '
                   'agrupados si están a menos de 3 s. Peor cuadro: cuánto quedó quieta la imagen (a 60 FPS cada cuadro dura 17 ms; '
                   'a 144, 7 ms). Cuadros lentos: cuántos cuadros lentos tuvo esa traba. Se nota si el peor cuadro dura %d ms o más. %s'
                   '%d en los primeros 2 minutos; después, %.1f por minuto que se notan.</p>') % (
            SPIKE_NOTABLE_MS, "Las 12 peores de %d; la lista completa está en informe.txt. " % len(eps) if len(eps) > 12 else "",
            fp.get("episodes_first2", 0), fp.get("spike_rate_after", 0))
        if spikes_significant(fp):
            fx_ = trabas_fixes(fp, sysinfo)
            if fx_:
                spikes = ('<p><b>Cómo sacarlas</b> (según lo que pasaba en cada una):</p><ol>%s</ol>' % "".join(
                    "<li>%s</li>" % E(f_[len("Trabas: "):]) for f_ in fx_)) + spikes
    else:
        spikes = "<p>Sin tirones.</p>"
    cmp_html = ""
    cl = compare_lines(fp, prev)
    if cl:
        cmp_html = '<h2>Comparación con la sesión anterior</h2><div class="card"><pre style="margin:0;white-space:pre-wrap;font:13px/1.5 ui-monospace,Consolas,monospace">%s</pre></div>' % E("\n".join(cl[2:]))
    fnd = "".join('<li><span class="sev %s">%s</span> %s — %s%s</li>' % (E(sv), E(sv), E(t), E(dt), (" <i>→ %s</i>" % E(ac)) if ac else "")
                  for sv, t, dt, ac in findings if not t.startswith(("FPS en", "Quién limita", "Caídas de FPS", "Tirones")))
    sysl = []
    for c in (sysinfo or {}).get("cpu", []):
        sysl.append(c.get("Name", "").strip())
    for g in (sysinfo or {}).get("gpu", []):
        sysl.append(g.get("Name", ""))
    extra = []
    if fp.get("present_mode"):
        extra.append("Modo de presentación: %s (%.0f %%)" % fp["present_mode"])
    if fp.get("vsync_pct") is not None:
        extra.append("VSync: %.0f %% de los cuadros" % fp["vsync_pct"])
    if fp.get("latency_med") is not None:
        extra.append("Latencia hasta pantalla: mediana %.1f ms" % fp["latency_med"])
    osm = out_summary(fp)
    if fp.get("display"):
        extra.insert(0, "Resolución: " + display_text(fp["display"]))
    sub = "%s · %s · %s jugados · %d cuadros%s%s" % (game, when, fmt_dur(fp.get("play_duration", fp["duration"])),
                                                   fp.get("frames_play", fp["frames"]), (" · " + osm) if osm else "",
                                                   (" · " + " · ".join(extra)) if extra else "")
    sens = fp.get("sens_sec") or {}
    memsec = fp.get("mem_sec") or {}
    ps_full_for_table = []
    netsec = fp.get("net_sec") or {}
    ps = []
    trs = []
    for k, n in fp.get("per_sec") or []:
        sv = sens.get(k) or sens.get(str(k)) or [None, None, None, None]
        mv = memsec.get(k) or memsec.get(str(k)) or [None, None]
        nv = netsec.get(k) or netsec.get(str(k)) or [None, None]
        ps.append([k, n, sv[0], sv[1], mv[0], mv[1], nv[0] if (nv[0] is None or nv[0] >= 0) else None,
                   nv[1] if (nv[1] is None or nv[1] >= 0) else None])
        ps_full_for_table.append(ps[-1])
        trs.append("<tr><td>%s</td><td>%d</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            _hms(k), n, *[("%.0f" % v) if v is not None else "—" for v in (sv[0], sv[1], sv[2])]))
    table = "<table><tr><th>Hora</th><th>FPS</th><th>Hilo CPU %</th><th>GPU %</th><th>CPU °C</th></tr>" + "".join(trs) + "</table>"
    table_title = "Ver la tabla por segundo"
    lo_ = hi_ = None
    bin_ = 1
    if len(ps) > REPORT_PS_MAX:
        # partida larga: un punto cada pocos segundos (línea = promedio, banda = mín–máx) y tabla por minuto;
        # miles de puntos apretados se ven como una tira confusa y hacen pesado el informe
        bin_ = int(math.ceil(len(ps) / float(REPORT_PS_TARGET)))
        ps, lo_, hi_ = bucket_per_sec(ps, bin_)
        mins_, _l, _h = bucket_per_sec([[r[0], r[1], r[2], r[3]] for r in ps_full_for_table], 60)
        trs = []
        for r, l_, h_ in zip(mins_, _l, _h):
            trs.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
                _hms(r[0])[:5], ("%.0f" % r[1]) if r[1] is not None else "—", l_ if l_ is not None else "—",
                *[("%.0f" % v) if v is not None else "—" for v in (r[2], r[3])]))
        table = ("<table><tr><th>Minuto</th><th>FPS prom.</th><th>FPS mín.</th><th>Hilo CPU %</th><th>GPU %</th></tr>"
                 + "".join(trs) + "</table>")
        table_title = "Ver la tabla por minuto"
    spl = fp.get("sysplay") or {}
    mem_html = ""
    if memsec:
        rows_ = [f_ for f_ in sysplay_findings(fp)]
        mem_html = ('<h2>Memoria y disco</h2><div class="card chart" id="c3"><div class="legend"><span><span class="key" '
                    'style="background:var(--s1)"></span>RAM usada</span>%s</div><div class="tip"></div></div>'
                    '<div class="card" style="margin-top:12px"><ul>%s</ul></div>') % (
            '<span><span class="key" style="background:var(--s2)"></span>Memoria de video usada</span>'
            if spl.get("vram_total_mb") else "",
            "".join("<li><b>%s</b> — %s%s</li>" % (E(t_), E(d_), (" <i>→ %s</i>" % E(a_)) if a_ else "") for _s, t_, d_, a_ in rows_))
    if netsec:
        nst = (fp.get("netplay") or {}).get("inet_st") or {}
        rows_ = net_findings(fp)
        mem_html += ('<h2>Red durante el juego</h2><div class="card chart" id="c4" data-ymax="%d"><div class="legend"><span><span '
                     'class="key" style="background:var(--s1)"></span>Ping a internet (ms)</span><span><span class="key" '
                     'style="background:var(--s2)"></span>Ping al router (ms)</span></div><div class="note">Los cortes en la '
                     'línea son pings sin respuesta (perdidos).</div><div class="tip"></div></div>'
                     '<div class="card" style="margin-top:12px"><ul>%s</ul></div>') % (
            min(300, max(40, int((max((nst.get("p95") or 20) * 2, nst.get("max") or 0) + 19) // 20 * 20))),
            "".join("<li><b>%s</b> — %s%s</li>" % (E(t_), E(d_), (" <i>→ %s</i>" % E(a_)) if a_ else "") for _s, t_, d_, a_ in rows_))
    data = {"ps": ps, "bin": bin_, "target": fp["target"], "ev": [[e["start"], e["end"], e["min_fps"],
                                                      "mín %d FPS, %s" % (e["min_fps"], CAUSE_TXT.get(e["cause"], e["cause"]))] for e in ev],
            "out": [[a, b, OUT_REASON_TXT.get(r, r)] for a, b, r in (fp.get("out_ranges") or [])]}
    if lo_ is not None:
        data.update(lo=lo_, hi=hi_)
    out = HTML_TEMPLATE
    icon_html = ""
    try:
        if fp.get("_icon") and os.path.isfile(fp["_icon"]):
            with open(fp["_icon"], "rb") as f_:
                icon_html = ('<img src="data:image/png;base64,%s" alt="" width="32" height="32" '
                             'style="vertical-align:-5px;margin-right:10px">' % base64.b64encode(f_.read()).decode("ascii"))
    except Exception:
        log_event("WARN", "No se pudo poner el ícono del juego en el informe", sys.exc_info())
    out = out.replace("__ICON__", icon_html)
    for k, v in (("__LIGHTS__", lights_html(status_lights(fp, findings))), ("__TITLE__", E("Informe de rendimiento — %s" % game)), ("__SUBTITLE__", E(sub)), ("__TILES__", tiles),
                 ("__RECS__", "".join("<li>%s</li>" % E(r) for r in recs)), ("__TARGET__", str(fp["target"])),
                 ("__EVENTS__", events), ("__SPIKES__", spikes), ("__MEMORY__", mem_html), ("__COMPARE__", cmp_html), ("__VERDICT__", E(verdict)),
                 ("__FINDINGS__", fnd), ("__SYSTEM__", E(" · ".join(x for x in sysl if x))), ("__TABLE__", table), ("__TABLE_TITLE__", table_title),
                 ("__VERSION__", "v" + VERSION), ("__DATA__", json.dumps(data).replace("</", "<\\/"))):
        out = out.replace(k, v)
    return out


def fps_findings(fp):
    F = []
    if not fp:
        return F
    if fp.get("error"):
        act = ("Repetí la sesión de juego un poco más larga (5-10 minutos jugando)." if fp.get("error_kind") == "short"
               else "Probá 'Reanalizar última captura de FPS'; si sigue igual, pasame este informe y el error_log.txt.")
        F.append((WARN, "Medición de FPS", fp["error"], act))
        return F
    F.append((INFO, "FPS en %s" % (fp.get("game") or "el juego"),
              "Promedio %.0f, 1%% bajo %.0f, 0.1%% bajo %.0f. Por debajo de %d FPS%s el %.0f %% de los segundos jugados.%s" % (
                  fp["avg_fps"], fp["low1_fps"], fp["low01_fps"], fp["target"],
                  " (el tope del propio juego)" if fp.get("target_is_cap") else
                  " (la frecuencia de la pantalla donde jugaste)" if fp.get("target_is_screen") else "", fp["below_target_pct"],
                  (" " + out_summary(fp)[:1].upper() + out_summary(fp)[1:] + ".") if out_summary(fp) else ""), ""))
    if fp.get("gen_frames"):
        F.append((INFO, "Generación de cuadros activa",
                  "Se ven unos %.0f FPS, pero %d cuadros fueron generados (no los dibujó el juego). Los números de este "
                  "informe son de los cuadros reales: %.0f FPS." % (fp["shown_fps"], fp["gen_frames"], fp["avg_fps"]),
                  "La sensación de respuesta depende de los FPS reales."))
    if fp.get("share"):
        sh = fp["share"]
        if sh.get("tope", 0) >= 50:
            hint = "El juego se limita a sí mismo casi todo el tiempo: a la PC le sobra potencia para este juego."
        elif sh["gpu"] >= 60:
            hint = "La mayor parte del tiempo el límite es la GPU: para subir FPS ayudan más los ajustes gráficos que el BIOS."
        elif sh["cpu"] + sh.get("nogpu", 0) >= 40 or \
                (sh["cpu"] + sh.get("nogpu", 0) >= 30 and sh["cpu"] + sh.get("nogpu", 0) >= sh["gpu"]):
            hint = "Una parte importante del tiempo el límite es el CPU: influyen el boost del procesador, la RAM y los ajustes del juego que cargan el CPU."
        elif sh["gpu"] > sh["cpu"] + sh.get("nogpu", 0):
            hint = "Limita más la GPU que el CPU: para subir FPS ayudan más los ajustes gráficos que el BIOS."
        else:
            hint = "Sin un límite dominante."
        parts = ["GPU al límite: %.0f %% de los cuadros" % sh["gpu"]]
        for k, lab in (("cpu", "CPU"), ("nogpu", "no es la GPU"), ("tope", "tope de FPS del juego"), ("otro", "otro")):
            if sh.get(k, 0) >= 0.5:
                parts.append("%s: %.0f %%" % (lab, sh[k]))
        F.append((INFO, "Quién limita los cuadros (medido por cuadro)", "; ".join(parts) + ".", hint))
    ev = fp.get("events") or []
    if ev:
        ec = fp.get("event_causes", {})
        F.append((INFO, "Caídas de FPS", "%d caída(s) por debajo del 85 %% de lo normal. Causa probable: %s." % (
            len(ev), ", ".join("%s x%d" % (CAUSE_TXT.get(k, k), v) for k, v in sorted(ec.items(), key=lambda kv: -kv[1]))),
                  "El detalle con hora está en la sección FPS del informe."))
    eps = fp.get("spike_episodes") or []
    if eps:
        w = max(eps, key=lambda e_: e_["worst"])
        F.append((WARN if spikes_significant(fp) else INFO, "Trabas (tirones)",
                  "%d trabas (%d que se notan, el resto saltitos de menos de %d ms); %d en los primeros 2 minutos; después "
                  "%.1f por minuto que se notan. La peor: %.0f ms a las %s.%s" % (
                      len(eps), fp.get("notable_episodes", 0), SPIKE_NOTABLE_MS, fp.get("episodes_first2", 0),
                      fp.get("spike_rate_after", 0), w["worst"], _hms(w["worst_t"]),
                      (" De las que se notan: %s." % spike_summary(fp)[0]) if spike_summary(fp)[0] else ""),
                  ("Cómo sacarlas, paso por paso según lo medido: mirá 'Qué hacer'." if spikes_significant(fp) else None) or
                  {"juego": "Vienen del propio juego, no de tu PC: mirá 'Qué hacer'.",
                   "gpu": "La placa de video se atrasó en esos cuadros: bajá un poco la calidad gráfica y medí de nuevo.",
                   "otro": "Se demoraron fuera del juego: driver de video al día y cerrá overlays y programas de fondo."}.get(
                      spike_summary(fp)[1], "Si coinciden con cargas del mapa o momentos puntuales suele ser el juego; si "
                                            "son frecuentes y parejos, revisá controladores y programas de fondo.")))
    for t_ in fp.get("spike_tramos") or []:
        F.append((WARN, "Tramo inestable",
                  "%s. Los cuadros lentos no pararon en todo ese rato: la imagen se sintió despareja, no fue un tirón "
                  "suelto. Cada tirón que se nota de adentro está contado en las trabas." % tramo_txt(t_),
                  "Si te pasa siempre en la misma zona o misión, es el juego en ese lugar. Un tope de FPS lo hace menos "
                  "notorio; los pasos están en 'Qué hacer'."))
    if fp.get("pm_lost"):
        F.append((INFO, "Cuadros sin registrar",
                  "PresentMon perdió %d eventos (pasa con muchas apps dibujando a la vez: navegador, Steam, Discord). "
                  "Alguna traba corta puede ser un cuadro que no se anotó y no una traba real." % fp["pm_lost"],
                  "Para la medición más limpia, cerrá el navegador y Discord mientras medís."))
    F.extend(sysplay_findings(fp))
    F.extend(net_findings(fp))
    F.extend(match_net_lines(fp.get("matchnet"), (fp.get("netplay") or {}).get("inet_st"), fp.get("out_ranges")))
    if fp.get("admin") is False:
        F.append((WARN, "Medido sin permisos de administrador",
                  "PresentMon no pudo identificar algunos procesos (aparecen como <unknown>) y puede perder cuadros del juego.",
                  "Cerrá el programa y abrilo con 'Abrir como administrador' antes de medir."))
    return F


def fps_report_lines(fp):
    L = ["", "FPS (PresentMon)"]
    if not fp:
        return []
    if fp.get("error"):
        L.append(fp["error"])
        return L
    L.append("Juego: %s | jugado %.0f s de %.0f s | cuadros: %d | objetivo: %d FPS%s" % (
        fp.get("game"), fp.get("play_duration", fp["duration"]), fp["duration"], fp.get("frames_play", fp["frames"]), fp["target"],
        (" | archivo: %s" % fp["source_file"]) if fp.get("source_file") else ""))
    L.append("Promedio %.1f | mediana %.1f | 1%% bajo %.1f | 0.1%% bajo %.1f | segundos bajo el objetivo: %.0f %%" % (
        fp["avg_fps"], fp["median_fps"], fp["low1_fps"], fp["low01_fps"], fp["below_target_pct"]))
    if fp.get("share"):
        L.append("Límite por cuadro: " + " | ".join("%s %.0f %%" % (lab, fp["share"].get(k, 0)) for k, lab in (
            ("gpu", "GPU"), ("cpu", "CPU"), ("nogpu", "no es la GPU"), ("tope", "tope del juego"), ("otro", "otro"))
            if k in ("gpu", "cpu") or fp["share"].get(k, 0) >= 0.5))
    else:
        L.append("PresentMon no informó el trabajo de la GPU por cuadro; no se puede clasificar la causa.")
    if fp.get("display"):
        L.append("Resolución de la ventana del juego: %s. La resolución interna de render (escalado FSR/DLSS/XeSS o "
                 "la del propio juego) no se puede leer desde afuera." % display_text(fp["display"]))
    if fp.get("gen_frames"):
        L.append("Generación de cuadros: %d cuadros generados; se ven ~%.0f FPS. Todo lo de arriba es de los cuadros reales." % (
            fp["gen_frames"], fp["shown_fps"]))
    if fp.get("target_is_cap"):
        L.append("Objetivo usado: %d FPS, el tope del propio juego (tu objetivo configurado es %d)." % (
            fp["target"], fp["target_user"]))
    if fp.get("target_is_screen"):
        L.append("Objetivo usado: %d FPS, la frecuencia de la pantalla donde jugaste (tu objetivo configurado es %d; "
                 "esa pantalla no muestra más de %d)." % (fp["target"], fp["target_user"], fp["target"]))
    if out_summary(fp):
        L.append("Excluido: " + out_summary(fp) + ".")
        for a, b, r in (fp.get("out_ranges") or [])[:20]:
            L.append("  %s–%s | %s" % (_hms(a), _hms(b + 1), OUT_REASON_TXT.get(r, r)))
    if fp.get("note"):
        L.append("Nota: " + fp["note"])
    other = sorted(((a, n) for a, n in fp.get("per_app", {}).items() if a != fp.get("game")), key=lambda x: -x[1])[:4]
    if other:
        L.append("Otras apps con cuadros: " + ", ".join("%s (%d)" % x for x in other))
    ev = fp.get("events") or []
    L.append("Caídas (peores primero, normal ~%.0f FPS):" % fp.get("median_sec_fps", 0))
    if not ev:
        L.append("  ninguna")

    def fmt(v, f):
        return (f % v) if v is not None else "—"
    for e in ev[:15]:
        L.append("  %s–%s | mín %d FPS, prom %.0f | causa: %s%s | GPU %s, hilo CPU más cargado %s, CPU %s" % (
            _hms(e["start"]), _hms(e["end"] + 1), e["min_fps"], e["avg_fps"], CAUSE_TXT.get(e["cause"], e["cause"]),
            (" (%.0f %% de los cuadros)" % e["cause_pct"]) if e["cause_pct"] is not None else "",
            fmt(e["gpu_load"], "%.0f %%"), fmt(e["cpu_max"], "%.0f %%"), fmt(e["cpu_temp"], "%.0f °C")))
    if len(ev) > 15:
        L.append("  ... y %d más" % (len(ev) - 15))
    sp = fp.get("spikes") or []
    eps = fp.get("spike_episodes") or []
    L.append("Trabas: %d (%d que se notan, >= %d ms) con %d cuadros lentos en total (2,5 veces los anteriores y > 20 ms) | "
             "primeros 2 min: %d | después: %.1f por minuto que se notan" % (
                 len(eps), fp.get("notable_episodes", 0), SPIKE_NOTABLE_MS, len(sp), fp.get("episodes_first2", 0),
                 fp.get("spike_rate_after", 0)))
    sm_, _m = spike_summary(fp)
    if sm_:
        L.append("  De las que se notan: %s." % sm_)
    for t_ in fp.get("spike_tramos") or []:
        L.append("  Tramo inestable %s." % tramo_txt(t_))
    for e_ in sorted(eps, key=lambda e_: e_["start"])[:40]:
        L.append("  %s | peor %.0f ms | %d cuadro(s) lento(s) | %s | %s%s" % (
            ep_when(e_), e_["worst"], e_["n"], "se nota" if e_["notable"] else "apenas",
            e_.get("ctx_txt") or SPIKE_TXT.get(e_["cause"], SPIKE_DEFAULT),
            (" | " + e_["who_txt"]) if e_.get("who_txt") else ""))
    if len(eps) > 40:
        L.append("  ... y %d más" % (len(eps) - 40))
    for sev, title, detail, action in sysplay_findings(fp) + net_findings(fp) + match_net_lines(
            fp.get("matchnet"), (fp.get("netplay") or {}).get("inet_st"), fp.get("out_ranges")):
        L.append("%s: %s%s" % (title, detail, (" → " + action) if action else ""))
    return L


# ----------------------------------------------------------------------------------------------
# ANÁLISIS (lógica pura, sin interfaz: se puede probar sin Windows)
# ----------------------------------------------------------------------------------------------
OK, INFO, WARN, CRIT = "OK", "INFO", "AVISO", "CRÍTICO"
SEV_ORDER = [OK, INFO, WARN, CRIT]

# Códigos de BugCheck frecuentes: (nombre, pista orientativa). El código solo NO determina la causa.
BUGCHECKS = {
    0x0A: ("IRQL_NOT_LESS_OR_EQUAL", "Suele ser un controlador (driver); a veces memoria inestable."),
    0x1A: ("MEMORY_MANAGEMENT", "Problema de gestión de memoria: RAM/controlador de memoria inestable o un driver."),
    0x1E: ("KMODE_EXCEPTION_NOT_HANDLED", "Normalmente un controlador."),
    0x3B: ("SYSTEM_SERVICE_EXCEPTION", "Normalmente un controlador o software; a veces memoria."),
    0x50: ("PAGE_FAULT_IN_NONPAGED_AREA", "Memoria defectuosa/inestable o un controlador."),
    0x7E: ("SYSTEM_THREAD_EXCEPTION_NOT_HANDLED", "Normalmente un controlador."),
    0x9C: ("MACHINE_CHECK_EXCEPTION", "Error de hardware informado por el CPU (núcleo, caché, RAM o buses). Compatible con ajustes de CPU o RAM al límite (overclock, undervolt, Curve Optimizer, voltajes)."),
    0xC2: ("BAD_POOL_CALLER", "Normalmente un controlador."),
    0xD1: ("DRIVER_IRQL_NOT_LESS_OR_EQUAL", "Normalmente un controlador."),
    0xEF: ("CRITICAL_PROCESS_DIED", "Un proceso crítico murió: puede ser disco, memoria o software."),
    0x101: ("CLOCK_WATCHDOG_TIMEOUT", "Un núcleo del CPU no respondió a tiempo: es la firma típica de un undervolt/Curve Optimizer o un boost demasiado agresivos."),
    0x109: ("CRITICAL_STRUCTURE_CORRUPTION", "Corrupción en el kernel: memoria inestable o un controlador."),
    0x116: ("VIDEO_TDR_FAILURE", "Fallo de la GPU o de su controlador."),
    0x117: ("VIDEO_TDR_TIMEOUT_DETECTED", "La GPU dejó de responder."),
    0x119: ("VIDEO_SCHEDULER_INTERNAL_ERROR", "Fallo de la GPU o de su controlador."),
    0x124: ("WHEA_UNCORRECTABLE_ERROR", "Error de hardware fatal informado por el CPU. Compatible con CPU (undervolt/overclock), RAM o voltajes inestables."),
    0x133: ("DPC_WATCHDOG_VIOLATION", "Un controlador o el almacenamiento tardó demasiado."),
    0x139: ("KERNEL_SECURITY_CHECK_FAILURE", "Corrupción de datos: controlador o memoria inestable."),
    0x154: ("UNEXPECTED_STORE_EXCEPTION", "Problema de almacenamiento (SSD/controlador)."),
}
HARDWARE_BUGCHECKS = (0x9C, 0x101, 0x124)


def bugcheck_codes(ev):
    """Cuenta los códigos de BugCheck del evento 1001 (texto) y del 41 (decimal). Devuelve (codigos, sin_codigo, boton)."""
    from_bsod, from_kp = {}, {}
    for e in ev.get("bsod", []):
        m = re.search(r"0x[0-9a-fA-F]{8}", e.get("msg") or "")
        if m:
            c = int(m.group(0), 16)
            from_bsod[c] = from_bsod.get(c, 0) + 1
    no_code = 0
    button = 0
    for e in ev.get("kp41", []):
        try:
            n = int(str(e.get("bug")), 10)
        except Exception:
            n = None
        if n:
            from_kp[n] = from_kp.get(n, 0) + 1
        elif n == 0:
            no_code += 1
        try:
            if int(str(e.get("btn")), 10) != 0:
                button += 1
        except Exception:
            pass
    codes = {}
    for c in set(from_bsod) | set(from_kp):
        codes[c] = max(from_bsod.get(c, 0), from_kp.get(c, 0))
    return codes, no_code, button



def classify_whea(msg):
    m = (msg or "").lower()
    if "pci express" in m or "pcie" in m:
        return "pcie"
    if "processor core" in m or "cache" in m or "tlb" in m:
        return "cpu"
    if "interconnect" in m or "bus or" in m:
        return "fabric"
    if "dram" in m or "memory" in m:
        return "mem"
    if "machine check" in m or "processor apic" in m:
        return "cpu"
    return "otro"


def _num(x):
    try:
        return float(x)
    except Exception:
        return None


def analyze(sysinfo, events, mon, ctx):
    """Devuelve (veredicto, hallazgos). Cada hallazgo: (severidad, título, detalle, acción)."""
    F = []
    pi = platform_info(sysinfo)
    prof = mem_profile_name(pi)
    exp = ctx.get("expected_mts") or pi["rated_mts"]          # None = no se sabe a cuánto debería ir
    exp_src = "elegida a mano" if ctx.get("expected_mts") else "según el número de parte del kit"
    if sysinfo:
        kind = ("notebook" if pi["laptop"] else "PC de escritorio")
        plat = {"AM5": "AMD AM5", "AM4": "AMD AM4", "Intel": "Intel de escritorio"}.get(pi["socket"]) or (
            "procesador de notebook" if pi["mobile"] else "plataforma no reconocida")
        F.append((INFO, "Equipo detectado", "%s · %s · %s · RAM %s%s." % (
            kind, pi["cpu"] or "CPU desconocido", plat, pi["ram_type"] or "de tipo desconocido",
            (", kit de %d MT/s" % pi["rated_mts"]) if pi["rated_mts"] else ""),
            "" if pi["socket"] or pi["mobile"] else "Los chequeos específicos de BIOS (voltajes, Infinity Fabric) no se aplican."))

    # --- Sensores disponibles
    stats = (mon or {}).get("stats", {})
    cpu_sensors = {k: v for k, v in stats.items()
                   if re.search(r"cpu|ryzen|threadripper|athlon|epyc|core\(tm\)|core i\d|core ultra|xeon|intel", k[0], re.I)}
    if not cpu_sensors and (not ctx.get("sensors_ok") or mon is not None):   # hubo lecturas del CPU: no avisar
        F.append((WARN, "Sin lecturas de sensores del CPU",
                  "No se obtuvieron temperaturas/consumos del procesador.",
                  "Abrí el programa como administrador (botón 'Abrir como administrador') y, si sigue igual, instalá el "
                  "driver PawnIO desde una consola de administrador con: winget install PawnIO. También podés usar "
                  "HWiNFO como fuente (con 'Shared Memory Support' activado). Mientras tanto, "
                  "el informe solo se basa en los datos de Windows."))

    # --- RAM
    rams = (sysinfo or {}).get("ram", [])
    if not rams:
        F.append((INFO, "RAM", "No se pudo leer la información de los módulos.", "Repetí el análisis del sistema."))
    else:
        speeds = []
        for r in rams:
            v = _num(r.get("ConfiguredClockSpeed")) or 0
            if v and v < 1600 or (v and pi["ram_type"] == "DDR5" and v < 3200):
                v *= 2   # algunos equipos informan el reloj real y no las MT/s
            speeds.append(int(v))
        n = len(rams)
        if pi["laptop"]:
            F.append((INFO, "Módulos de RAM", "%d módulo(s). Total: %.0f GB." % (
                n, sum((_num(r.get("Capacity")) or 0) for r in rams) / 2 ** 30),
                "" if n != 1 else "Con un solo módulo la memoria trabaja en un canal: si la notebook tiene una ranura libre, "
                                  "agregar un módulo igual suele subir los FPS con gráficos integrados."))
        else:
            F.append((INFO if n in (2, 4) else WARN, "Módulos de RAM", "%d módulo(s). Total: %.0f GB." % (
                n, sum((_num(r.get("Capacity")) or 0) for r in rams) / 2 ** 30),
                "" if n in (2, 4) else "Para doble canal conviene usar 2 módulos en las ranuras que indica el manual de la placa "
                                       "(normalmente A2 y B2)."))
        known = [x for x in speeds if x]
        if not known:
            F.append((INFO, "Velocidad de la RAM", "Windows no informó la velocidad configurada.",
                      "Verificala en el BIOS o en HWiNFO."))
        elif not exp:
            base = {"DDR5": 5600, "DDR4": 2666}.get(pi["ram_type"])
            F.append((INFO, "Velocidad de la RAM", "Configurada a %d MT/s. No pude saber la velocidad de tu kit por su número "
                      "de parte." % min(known),
                      ("Si tu kit es más rápido (mirá la etiqueta), activá el perfil %s en el BIOS." % prof)
                      if base and min(known) <= base and not pi["laptop"] else
                      "Si sabés la velocidad de tu kit, elegila en Opciones avanzadas para comprobarla."))
        elif abs(min(known) - exp) <= 1:
            F.append((OK, "Velocidad de la RAM", "Configurada a %d MT/s (objetivo %d, %s)." % (min(known), exp, exp_src), ""))
        elif min(known) > exp:
            F.append((INFO, "Velocidad de la RAM", "Configurada a %d MT/s, por encima del objetivo (%d, %s)." % (
                min(known), exp, exp_src), "Si querés validar %d, bajala en el BIOS y repetí." % exp))
        else:
            if pi["laptop"]:
                act = "En notebooks la velocidad la fija el fabricante y casi nunca se puede cambiar: es informativo."
            elif pi["socket"] == "AM5":
                act = ("Revisá en el BIOS que el perfil %s esté aplicado. Si el BIOS la baja solo, el entrenamiento de memoria "
                       "falló: subí VSOC de a 0.025 V sin pasar de %.2f V, o probá una velocidad más baja." % (prof, VSOC_LIMIT_V))
            else:
                act = "Revisá en el BIOS que el perfil %s esté activado. Si no arranca estable, probá un escalón más bajo." % prof
            F.append((WARN if ctx.get("expected_mts") or not pi["laptop"] else INFO,
                      "RAM por debajo de lo esperado (%d MT/s, %s)" % (exp, exp_src),
                      "Velocidad configurada: %d MT/s." % min(known), act))
        volts = [(_num(r.get("ConfiguredVoltage")) or 0) for r in rams]
        volts = [x for x in volts if x > 0]
        if volts:
            vmax = max(volts)
            lim = 1450 if pi["ram_type"] == "DDR5" else 1400
            if vmax > lim:
                F.append((WARN, "Voltaje de RAM alto", "Windows informa %.0f mV." % vmax,
                          "Es más de lo habitual para %s con perfil %s. Volvé al perfil sin voltaje extra." % (
                              pi["ram_type"] or "esta memoria", prof)))
            else:
                F.append((INFO, "Voltaje de RAM (según Windows)",
                          "%.0f mV. Suele ser el valor base del módulo y no el voltaje real en uso." % vmax,
                          "Para el voltaje real mirá HWiNFO o el BIOS." if vmax <= 1250 else ""))
    if pi["intel_raptor"]:
        F.append((INFO, "Intel de 13.ª/14.ª generación",
                  "Algunos modelos de escritorio de estas generaciones tuvieron un problema de degradación por voltaje.",
                  "Asegurate de tener un BIOS con el microcódigo 0x12B o posterior y los ajustes 'Intel Default Settings'."))
    if pi["laptop"]:
        bat = (sysinfo or {}).get("battery") or []
        if any(int(b_.get("BatteryStatus") or 0) == 1 for b_ in bat):
            F.append((WARN, "Notebook usando la batería", "Cuando se leyó el sistema, la notebook no estaba enchufada.",
                      "Para jugar y para medir, enchufala: con batería el procesador y la placa de video rinden mucho menos."))
        pw = ((sysinfo or {}).get("power") or "")
        m_ = re.search(r"\(([^)]+)\)\s*$", pw.strip())
        if m_:
            F.append((INFO, "Plan de energía", "Activo: %s." % m_.group(1),
                      "Para jugar conviene el modo de máximo rendimiento (o el del programa del fabricante)."))

    # --- Discos: salud (lo que el disco le informa a Windows) y espacio libre
    F.extend(disk_findings(sysinfo))

    # --- Eventos del sistema
    ev = events or {}
    whea = ev.get("whea", [])
    if events is None:
        F.append((INFO, "Eventos de Windows", "No se pudieron leer.", "Ejecutá como administrador y repetí."))
    else:
        if not whea:
            F.append((OK, "Errores WHEA", "Ninguno en el período analizado (%s)." % ctx.get("window_desc", ""), ""))
        else:
            by = {}
            critical = 0
            cores = set()
            for e in whea:
                c = classify_whea(e.get("msg", ""))
                by[c] = by.get(c, 0) + 1
                lvl = (e.get("LevelDisplayName") or "").lower()
                if lvl in ("error", "crítico", "critico", "critical") or "fatal" in (e.get("msg") or "").lower():
                    critical += 1
                m = re.search(r"Processor APIC ID:\s*(\d+)", e.get("msg") or "", re.I)
                if m:
                    cores.add(int(m.group(1)) // 2)
            sev = CRIT if critical else WARN
            F.append((sev, "Errores WHEA detectados",
                      "%d evento(s) (%d fatal/error). Tipos: %s. Período: %s." % (
                          len(whea), critical, ", ".join("%s×%d" % kv for kv in sorted(by.items())), ctx.get("window_desc", "")),
                      "Esto indica inestabilidad real. Ver acciones por tipo más abajo."))
            if by.get("cpu"):
                cs = ("Núcleo(s) probable(s): %s (se asume APIC ID ÷ 2, habitual con SMT; confirmalo con CoreCycler). " %
                      ", ".join("Core %d" % c for c in sorted(cores))) if cores else ""
                if pi["vendor"] == "amd" and not pi["mobile"]:
                    F.append((WARN, "Tipo CPU/caché", cs + "Suele deberse a Curve Optimizer demasiado agresivo o a un Boost Override alto.",
                              "En el BIOS: para ese núcleo reducí el valor negativo (por ejemplo de -15 a -10). Si persiste, "
                              "poné Boost Clock Override en 0. Confirmá con CoreCycler."))
                elif pi["vendor"] == "intel" and not pi["mobile"]:
                    F.append((WARN, "Tipo CPU/caché", cs + "Suele deberse a overclock/undervolt del procesador o, en 13.ª/14.ª "
                              "generación, a la degradación por voltaje.",
                              "Volvé el procesador a 'Intel Default Settings', actualizá el BIOS (microcódigo al día) y probá "
                              "con OCCT o Prime95."))
                else:
                    F.append((WARN, "Tipo CPU/caché", cs + "Error de hardware informado por el procesador.",
                              "Deshacé cualquier undervolt u overclock, actualizá el BIOS y, si sigue, consultá al fabricante."))
            if by.get("fabric") or by.get("mem"):
                if pi["socket"] == "AM5":
                    act = ("Verificá FCLK 2000 y UCLK=MEMCLK. Subí VSOC de a 0.025 V (máx %.2f V) y volvé a probar; si no se "
                           "corrige, bajá la RAM un escalón (por ejemplo a 6000)." % VSOC_LIMIT_V)
                elif pi["socket"] == "AM4":
                    act = "Verificá que FCLK sea la mitad de la velocidad de la RAM (1:1); si no se corrige, bajá la RAM un escalón."
                else:
                    act = "Probá con el perfil %s desactivado o un escalón más bajo; si sigue, probá los módulos de a uno." % prof
                F.append((WARN, "Tipo memoria / bus", "Errores de bus o memoria.", act))
            if by.get("pcie"):
                F.append((WARN, "Tipo PCIe", "Errores en el bus PCI Express (GPU/NVMe).",
                          "No se relaciona con Curve Optimizer. Probá fijar el slot de la GPU en Gen4 en el BIOS "
                          "y revisá que la GPU y los cables estén bien asentados."))
            if by.get("otro"):
                F.append((INFO, "Otros WHEA", "%d evento(s) sin clasificar." % by["otro"], "Revisá el detalle en el informe."))
        n41 = len(ev.get("kp41", []))
        nbs = len(ev.get("bsod", []))
        if n41 or nbs:
            F.append((WARN, "Reinicios inesperados / pantallazos azules",
                      "Kernel-Power 41: %d. BugCheck: %d (período: %s)." % (n41, nbs, ctx.get("window_desc", "")),
                      "Pueden venir de inestabilidad o de cortes de energía/apagados forzados. Si coinciden con errores "
                      "WHEA o con un cambio reciente de BIOS, deshacé ese último cambio."))
        else:
            F.append((OK, "Reinicios inesperados", "Ninguno en el período analizado.", ""))
        codes, no_code, button = bugcheck_codes(ev)
        for c in sorted(codes):
            name, hint = BUGCHECKS.get(c, ("código sin catalogar", "Buscá este código en la documentación de Microsoft."))
            F.append((CRIT if c in HARDWARE_BUGCHECKS else WARN, "BugCheck 0x%08X (%s)" % (c, name),
                      "%d vez/veces en el período (%s)." % (codes[c], ctx.get("window_desc", "")),
                      hint + " Orientativo: el código solo no determina la causa. Si fue antes de tus últimos cambios de BIOS, "
                             "repetí el análisis acotado desde una marca."))
        if no_code:
            F.append((WARN, "Reinicios sin código de error",
                      "%d evento(s) 41 con BugcheckCode 0%s." % (no_code, (", %d con el botón de encendido presionado" % button) if button else ""),
                      "Windows no registró un pantallazo azul: puede ser un corte de energía, un apagado cortando la corriente, un reinicio forzado o un cuelgue total. "
                      "Ojo: la hora que figura es la del arranque siguiente, no la del momento del problema. "
                      "Microsoft lo asocia a menudo con la fuente de alimentación, aunque también puede ser memoria inestable. "
                      "Si fueron cuelgues que cortaste con el botón, cuenta como inestabilidad."))

    # --- Sensores: temperatura, consumo, voltajes
    if cpu_sensors:
        temps = {k: v for k, v in cpu_sensors.items() if k[2].lower() == "temperature"}
        if temps and not any(v["max"] > 0 for v in temps.values()):
            F.append((WARN, "Temperatura del CPU inválida",
                      "Todas las lecturas fueron 0 °C: la fuente de sensores no está leyendo bien.",
                      "Cambiá la fuente a HWiNFO (abierto con 'Shared Memory Support' activado) o ejecutá como "
                      "administrador con el driver PawnIO. No uses esta temperatura para decidir nada."))
        elif temps:
            tmax = max(v["max"] for v in temps.values())
            tavg = max(v["avg"] for v in temps.values())
            tj = pi["tjmax"] or 95
            if tmax >= tj:
                sev, act = CRIT, ("Llegó al límite del procesador (%d °C): se frena para protegerse. %s" % (
                    tj, "En notebooks: limpiá ventiladores y usá una base con ventilación." if pi["laptop"]
                    else "Revisá el cooler (montaje, pasta, ventiladores)."))
            elif tmax >= tj - 5:
                sev, act = WARN, "Cerca del límite del procesador (%d °C). Revisá flujo de aire y curva de ventiladores." % tj
            else:
                sev, act = OK, ""
            F.append((sev, "Temperatura del CPU", "Máx %.0f °C, promedio %.0f °C durante %.0f s%s (límite del procesador: %s)." % (
                tmax, tavg, (mon or {}).get("duration", 0), " (con carga sintética)" if (mon or {}).get("stress") else "",
                ("%d °C" % pi["tjmax"]) if pi["tjmax"] else "desconocido, se usa 95 °C"), act))
        powers = [v["max"] for k, v in cpu_sensors.items() if k[2].lower() == "power" and "package" in k[3].lower()]
        if powers:
            F.append((INFO, "Consumo del CPU", "Pico del paquete: %.0f W." % max(powers), ""))
        def _soc_pool(cpu_side):
            out = []
            for k, v in stats.items():
                n = k[3].lower()
                if k[2].lower() != "voltage" or "soc" not in n or "12v" in n or "gpu" in k[0].lower():
                    continue
                if not (0.5 < v["max"] < 2.0):
                    continue
                if (k[0].lower() == "cpu") == cpu_side:
                    out.append((k, v))
            return out
        soc_cpu, soc_board = _soc_pool(True), _soc_pool(False)
        if pi["socket"] != "AM5":
            soc_cpu, soc_board = [], []      # el límite de VSOC de AM5 no aplica a otras plataformas
            if pi["socket"] == "AM4":
                F.append((INFO, "VSOC", "No se evalúa en AM4 con el límite de AM5.", ""))
        board_txt = ""
        if soc_board:
            board_txt = " La placa (sensor externo) lee %.2f–%.2f V; ambos miden puntos distintos y no sé cuál es más exacto." % (
                min(v["min"] for k, v in soc_board), max(v["max"] for k, v in soc_board))
        if soc_cpu:
            vm = max(v["max"] for k, v in soc_cpu)
            vmin = min(v["min"] for k, v in soc_cpu)
            if vm > VSOC_LIMIT_V:
                F.append((WARN, "VSOC por encima del límite", "Telemetría del CPU: máx %.3f V (límite recomendado %.2f V).%s" % (vm, VSOC_LIMIT_V, board_txt),
                          "Bajá VSOC en el BIOS."))
            else:
                over = bool(soc_board) and max(v["max"] for k, v in soc_board) > VSOC_LIMIT_V
                F.append((INFO if over else OK, "VSOC",
                          "Telemetría del CPU: %.3f–%.3f V (límite recomendado %.2f V).%s" % (vmin, vm, VSOC_LIMIT_V, board_txt),
                          "Si querés margen, bajalo de a 0.025 V como cambio aparte, después de que el test de RAM pase "
                          "limpio." if over else ""))
        elif soc_board:
            vm = max(v["max"] for k, v in soc_board)
            F.append((INFO, "VSOC (solo sensor de la placa)", "%.2f–%.2f V (límite recomendado %.2f V)." % (
                min(v["min"] for k, v in soc_board), vm, VSOC_LIMIT_V), "Confirmalo con la telemetría del CPU en HWiNFO."))
        elif pi["socket"] == "AM5":
            F.append((INFO, "VSOC", "La fuente de sensores actual no lo expone (con HWiNFO sí suele aparecer).",
                      "Elegí la fuente HWiNFO o verificalo en el BIOS (PC Health Status)."))
        clocks = [v["max"] for k, v in cpu_sensors.items() if k[2].lower() == "clock" and "core" in k[3].lower()]
        if clocks:
            F.append((INFO, "Frecuencias (referencia)", "Máx informada: %.0f MHz.%s" % (
                max(clocks), " Hay reportes de lecturas de reloj imprecisas en Ryzen 9000, así que no uses este dato para decidir."
                if pi["vendor"] == "amd" and pi["gen"] == 9 else ""), ""))

    def _find_load(hw_kind, must, exclude=()):
        out = []
        for k, v in stats.items():
            n = k[3].lower()
            if k[0].lower().startswith(hw_kind) and k[2].lower() == "load" and any(m in n for m in must) and not any(x in n for x in exclude):
                out.append(v)
        return out
    cpu_tot = _find_load("cpu", ("uso total", "total cpu usage", "cpu total"), ("utiliz",))
    gpu_ut = _find_load("gpu", ("gpu core", "utiliz", "utilization", "uso", "usage"), ("memoria", "memory", "bus", "d3d", "video", "copy", "vram"))
    if cpu_tot and (mon or {}).get("duration", 0) > 0:
        c = cpu_tot[0]
        txt = "CPU total: prom %.0f %%, máx %.0f %%." % (c["avg"], c["max"])
        hint = ""
        if gpu_ut:
            g = max(gpu_ut, key=lambda v: v["avg"])
            txt += " GPU (mayor lectura de uso): prom %.0f %%, máx %.0f %%." % (g["avg"], g["max"])
            if g["avg"] >= 95:
                hint = "Orientativo: la GPU está casi al máximo, así que el límite de FPS sería la GPU."
            elif g["avg"] < 85 and c["avg"] >= 60:
                hint = "Orientativo: la GPU no está al máximo y el CPU trabaja mucho, compatible con un límite por CPU."
        else:
            hint = "No pude identificar el uso de la GPU en los sensores; sin ese dato no se puede distinguir si el límite es CPU o GPU."
        F.append((INFO, "Carga durante la sesión", txt, hint))

    usable = [(t, m) for t, m in ((mon or {}).get("series") or []) if m.get("gpu_load") is not None and m.get("cpu_max") is not None]
    if len(usable) >= 30:
        n = len(usable)
        pg = 100.0 * sum(1 for t, m in usable if m["gpu_load"] >= 95) / n
        pc = 100.0 * sum(1 for t, m in usable if m["gpu_load"] < 85 and m["cpu_max"] >= 90) / n
        hints = []
        if pg >= 50:
            hints.append("Gran parte del tiempo el límite parece ser la GPU: bajar resolución/calidad o usar escalado suele ayudar más que tocar el BIOS.")
        if pc >= 20:
            hints.append("Hay tramos que parecen limitados por el CPU: ahí influyen el boost del procesador, la RAM y la configuración del juego.")
        if not hints:
            hints.append("No hay un patrón dominante.")
        hints.append("Orientativo: no sé en qué momentos cayeron tus FPS; anotá la hora de las caídas y compará con la serie por segundo.")
        F.append((INFO, "Reparto CPU/GPU durante la sesión",
                  "Sobre %d s con datos: GPU al límite (>=95 %%): %.0f %% del tiempo; GPU <85 %% con algún hilo del CPU >=90 %% "
                  "(compatible con límite de CPU): %.0f %%; resto: %.0f %%." % (n, pg, pc, max(0.0, 100 - pg - pc)),
                  " ".join(hints)))

    fclk = [v["avg"] for k, v in stats.items() if k[2].lower() == "clock" and "fclk" in k[3].lower() and v["avg"] > 0
            and "cpu" in k[0].lower() and "gpu" not in (k[0] + " " + k[1] + " " + k[3]).lower()]   # la GPU también tiene "FCLK"
    if fclk and pi["socket"] == "AM5":
        f = max(fclk)
        if 1990 <= f <= 2010:
            F.append((OK, "Infinity Fabric (FCLK)", "%.0f MHz (valor de referencia en AM5)." % f, ""))
        else:
            F.append((INFO, "Infinity Fabric (FCLK)",
                      "%.0f MHz. Para la validación base conviene 2000." % f,
                      "Si lo subiste a propósito, probalo como un experimento aparte, después de que 2000 pase los tests."))
    elif fclk and pi["socket"] == "AM4":
        f = max(fclk)
        cfg = [x for x in ((_num(r.get("ConfiguredClockSpeed")) or 0) for r in (sysinfo or {}).get("ram", [])) if x]
        if cfg:
            mclk = min(cfg) / 2.0 if min(cfg) > 1600 else min(cfg)
            if abs(f - mclk) <= 0.02 * mclk:
                F.append((OK, "Infinity Fabric (FCLK)", "%.0f MHz, sincronizado 1:1 con la RAM." % f, ""))
            else:
                F.append((INFO, "Infinity Fabric (FCLK)", "%.0f MHz y la RAM a %.0f MHz: no están 1:1." % (f, mclk),
                          "En AM4 rinde mejor con FCLK igual a la mitad de la velocidad de la RAM (hasta ~1800-1900 MHz)."))

    rt = ctx.get("ram_test")
    if rt:
        gb = rt["workers"] * rt["mb_each"] / 1024.0
        minutes = rt["duration"] / 60.0
        if rt["errors"] > 0:
            det = "; ".join("%s (%d palabras, ~%.0f MB)" % (d.get("pattern"), d.get("count", 0), d.get("offset_mb", 0))
                            for d in rt["details"][:3])
            F.append((CRIT, "Errores en el test de RAM integrado",
                      "%d palabra(s) leídas distintas de lo escrito en %.0f min sobre %.1f GB. %s" % (rt["errors"], minutes, gb, det),
                      "Es una señal real de inestabilidad de la memoria o de su controlador. Cambiá UNA sola cosa y repetí: " +
                      ("FCLK a 2000 si no lo está, VSOC +0.025 V (máx %.2f V), o bajá la frecuencia de la RAM." % VSOC_LIMIT_V
                       if pi["socket"] == "AM5" else
                       "desactivá el perfil %s o bajá la frecuencia de la RAM; si sigue, probá los módulos de a uno." % prof)))
        elif rt["fatal"] and not rt["passes"]:
            F.append((WARN, "Test de RAM integrado sin ejecutarse", "; ".join(rt["fatal"]),
                      "Cerrá programas para liberar memoria y repetí."))
        else:
            sev = OK if (minutes >= 30 and not rt["stopped_early"]) else INFO
            F.append((sev, "Test de RAM integrado",
                      "%.0f min, %d procesos x %d MB (%.1f GB), %d pasadas completas, 0 errores. Es un filtro: "
                      "no equivale a TestMem5 ni a MemTest86." % (minutes, rt["workers"], rt["mb_each"], gb, rt["passes"]),
                      "" if sev == OK else "Duró poco o se detuvo antes: para más confianza repetilo 30 min o más."))

    if ctx.get("cc_on"):
        F.extend(corecycler_findings(ctx.get("cc"), events, ctx.get("co_values"), ctx.get("cc_dir", "")))
    F.extend(fps_findings(ctx.get("fps")))

    # --- Veredicto
    sevs = [f[0] for f in F]
    dur = (mon or {}).get("duration", 0)
    if sysinfo is None or events is None:
        verdict = "NO SE PUDO EVALUAR: faltan datos de Windows (sistema o eventos). Probá como administrador y repetí."
    elif CRIT in [f[0] for f in F if "WHEA" in f[1] or "Temperatura" in f[1] or "test de RAM" in f[1] or "BugCheck" in f[1]
                  or "CoreCycler" in f[1]]:
        verdict = "NO ESTABLE: hay errores graves. Seguí las acciones indicadas y repetí el análisis."
    elif any(f[0] == WARN and ("WHEA" in f[1] or "Reinicios" in f[1] or "Tipo" in f[1] or "BugCheck" in f[1]) for f in F):
        verdict = "CON INDICIOS DE INESTABILIDAD: aplicá los cambios sugeridos de a uno y repetí."
    elif WARN in sevs:
        verdict = "SIN ERRORES DE ESTABILIDAD, pero hay puntos a corregir (ver avisos)."
    else:
        verdict = "SIN ERRORES DETECTADOS en esta sesión."
        if dur < 600 or not ctx.get("ram_test_marked"):
            verdict += (" Ojo: esto NO prueba que sea estable. %s" % (
                "El monitoreo duró menos de 10 minutos. " if dur < 600 else "") +
                ("" if ctx.get("ram_test_marked") else "No se registró ningún test de RAM."))
    return verdict.strip(), F


def event_detail_lines(ev):
    """Líneas legibles con los códigos de BugCheck encontrados (para el registro en pantalla)."""
    out = []
    codes, no_code, button = bugcheck_codes(ev)
    for c in sorted(codes):
        name, hint = BUGCHECKS.get(c, ("código sin catalogar", "Buscá este código en la documentación de Microsoft."))
        out.append("  BugCheck 0x%08X (%s) x%d — %s" % (c, name, codes[c], hint))
    if no_code:
        out.append("  Reinicios sin código de error (BugcheckCode 0): %d%s" % (
            no_code, (", %d con el botón de encendido presionado" % button) if button else ""))
    if (ev.get("kp41") or ev.get("bsod")) and not codes and not no_code:
        out.append("  No se pudo leer el código de los reinicios; generá el informe para ver el detalle.")
    return out


def ram_summary_line(sysinfo):
    speeds = []
    for r in (sysinfo or {}).get("ram", []):
        v = _num(r.get("ConfiguredClockSpeed")) or 0
        if v and v < 4000:
            v *= 2
        speeds.append(int(v))
    if not speeds or not any(speeds):
        return "RAM: Windows no informó la velocidad configurada."
    return "RAM configurada: %s MT/s." % " / ".join(str(x) for x in speeds)


def build_report(sysinfo, events, mon, ctx):
    verdict, F = analyze(sysinfo, events, mon, ctx)
    L = []
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    L.append("INFORME DE DIAGNÓSTICO — %s" % now)
    L.append("=" * 70)
    L.append("VEREDICTO: " + verdict)
    _pi = platform_info(sysinfo)
    _exp = ctx.get("expected_mts") or _pi["rated_mts"]
    L.append("Velocidad de RAM esperada: %s" % (("%d MT/s (%s)" % (_exp, "elegida a mano" if ctx.get("expected_mts") else
                                                                      "según el número de parte")) if _exp else "desconocida"))
    L.append("")
    L.append("HALLAZGOS")
    for sev, title, detail, action in F:
        L.append("[%s] %s — %s" % (sev, title, detail))
        if action:
            L.append("      → %s" % action)
    L.append("")
    L.append("SISTEMA")
    if sysinfo:
        for c in sysinfo.get("cpu", []):
            L.append("CPU: %s (%s núcleos / %s hilos)" % (c.get("Name", "?"), c.get("NumberOfCores", "?"), c.get("NumberOfLogicalProcessors", "?")))
        for b in sysinfo.get("board", []):
            L.append("Placa: %s %s" % (b.get("Manufacturer", ""), b.get("Product", "")))
        for b in sysinfo.get("bios", []):
            L.append("BIOS: %s (%s)" % (b.get("SMBIOSBIOSVersion", "?"), b.get("ReleaseDate", "")))
        for r in sysinfo.get("ram", []):
            L.append("RAM %s: %s %s | %.0f GB | velocidad %s | configurada %s | voltaje %s mV" % (
                r.get("DeviceLocator", ""), (r.get("Manufacturer") or "").strip(), (r.get("PartNumber") or "").strip(),
                (_num(r.get("Capacity")) or 0) / 2 ** 30, r.get("Speed"), r.get("ConfiguredClockSpeed"), r.get("ConfiguredVoltage")))
        try:
            sw_by = {d_["name"]: d_.get("sw") for d_ in gpu_drivers()}
        except Exception:
            sw_by = {}
        for g in sysinfo.get("gpu", []):
            nm_, dv_ = g.get("Name", "?"), g.get("DriverVersion", "?")
            fv_ = driver_friendly(nm_, dv_, sw_by.get(nm_, ""))
            L.append("GPU: %s (driver %s)" % (nm_, ("%s · Windows %s" % (fv_, dv_)) if fv_ and fv_ != dv_ else dv_))
        for d_ in (sysinfo or {}).get("disks") or []:
            L.append("DISCO %s: %s | %s %s | %.0f GB | salud %s" % (
                d_.get("Id"), d_.get("Name"), d_.get("Media"), d_.get("Bus"), (d_.get("Size") or 0) / 1e9, d_.get("Health")))
    else:
        L.append("(no disponible)")
    if events:
        L.append("")
        L.append("EVENTOS (%s)" % ctx.get("window_desc", ""))
        for e in events.get("whea", [])[:15]:
            L.append("WHEA %s id=%s nivel=%s: %s" % (e.get("t"), e.get("Id"), e.get("LevelDisplayName"), (e.get("msg") or "")[:350]))
        if len(events.get("whea", [])) > 15:
            L.append("... y %d más" % (len(events["whea"]) - 15))
        for e in events.get("kp41", [])[:10]:
            try:
                bug = int(str(e.get("bug")), 10)
            except Exception:
                bug = None
            L.append("Kernel-Power 41 (registrado al arrancar de nuevo) %s | BugcheckCode=%s | botón=%s" % (
                e.get("t"), ("0x%08X" % bug) if bug else (bug if bug is not None else "?"), e.get("btn")))
        for e in events.get("bsod", [])[:10]:
            L.append("BugCheck 1001 %s: %s" % (e.get("t"), (e.get("msg") or "")[:200]))
    if mon and mon.get("stats"):
        L.append("")
        L.append("SENSORES (fuente %s, duración %.0f s%s%s)" % (ctx.get("source") or "?", mon["duration"],
                                                          ", con carga sintética" if mon.get("stress") else "",
                                                          ", monitoreo aún en curso (instantánea)" if mon.get("running") else ""))
        wanted = ("temperature", "power", "voltage", "load", "clock")
        for k in sorted(mon["stats"]):
            v = mon["stats"][k]
            if k[2].lower() in wanted and ("cpu" in k[0].lower() or "gpu" in k[0].lower() or k[2].lower() == "voltage"):
                L.append("%s | %s | %s: mín %.2f  prom %.2f  máx %.2f" % (k[1], k[2], k[3], v["min"], v["avg"], v["max"]))
    L.extend(fps_report_lines(ctx.get("fps")))
    if ctx.get("fps") and not ctx["fps"].get("error"):
        fpx = ctx["fps"]
        ex = []
        if fpx.get("present_mode"):
            ex.append("Modo de presentación: %s (%.0f %% de los cuadros)" % fpx["present_mode"])
        if fpx.get("vsync_pct") is not None:
            ex.append("VSync activo en el %.0f %% de los cuadros" % fpx["vsync_pct"])
        if fpx.get("latency_med") is not None:
            ex.append("Latencia hasta pantalla: mediana %.1f ms, p95 %.1f ms" % (fpx["latency_med"], fpx["latency_p95"]))
        ex.append("Fluidez: desvío del tiempo de cuadro %.2f ms; cuadros > 1.5x lo normal: %.1f %%" % (fpx["ft_std"], fpx["var_pct"]))
        L.extend(ex)
        L.extend(compare_lines(fpx, ctx.get("prev_session")))
        L.append("")
        L.append("QUÉ HACER (según lo medido)")
        L.extend("- " + r for r in fps_recommendations(fpx, sysinfo))
    rt = ctx.get("ram_test")
    if rt:
        L.append("")
        L.append("TEST DE RAM INTEGRADO")
        L.append("Duración %.0f s | %d procesos x %d MB | pasadas completas: %d | errores: %d%s" % (
            rt["duration"], rt["workers"], rt["mb_each"], rt["passes"], rt["errors"], " | detenido antes de tiempo" if rt["stopped_early"] else ""))
        for d in rt["details"]:
            L.append("  error: patrón %s, %s palabra(s), cerca de %s MB (proceso %s)" % (d.get("pattern"), d.get("count"), d.get("offset_mb"), d.get("w")))
        for m in rt["fatal"]:
            L.append("  aviso: %s" % m)
    L.append("")
    L.append("PENDIENTE DE COMPROBAR A MANO (esta herramienta no lo puede medir)")
    L.append("- Para más confianza en la RAM: TestMem5, OCCT o MemTest86 (el test integrado es un filtro, no los reemplaza).")
    _pi = platform_info(sysinfo)
    if _pi["vendor"] == "amd" and not _pi["mobile"] and (_pi["gen"] or 0) >= 5:
        L.append("- Curve Optimizer: CoreCycler es la verificación fiable núcleo por núcleo.")
    else:
        L.append("- Estabilidad del procesador: OCCT o Prime95 (y CoreCycler si usás undervolt por núcleo).")
    L.append("- Resizable BAR: " + REBAR_TXT.get(gpu_vendor(sysinfo), "en el BIOS (Above 4G Decoding y Re-Size BAR) "
                                                                     "y en el programa de tu placa de video."))
    if _pi["socket"] in ("AM5", "AM4"):
        L.append("- VSOC/FCLK reales: BIOS o HWiNFO.")
    L.append("")
    L.append("HERRAMIENTA: v%s | Python %s | admin=%s | sensores=%s (fuente: %s) | %s" % (
        VERSION, sys.version.split()[0], ctx.get("admin"), ctx.get("sensors_ok"), ctx.get("source") or "ninguna", _where_log()))
    return "\n".join(L), verdict


# ----------------------------------------------------------------------------------------------
# INTERFAZ
# ----------------------------------------------------------------------------------------------
HELP_TEXT = (
    "Cómo usarlo:\n"
    " • Medir un juego: presionalo, jugá unos 10 minutos y volvé a presionarlo. Se abre un informe con gráficos.\n"
    " • Chequeo de la PC: revisa en un minuto errores de hardware, reinicios, pantallazos azules y la RAM.\n"
    " • Test de memoria RAM: unos 30 minutos, con todo lo demás cerrado.\n"
    " • Ver resultados: abre el último informe.\n"
    "Para ver temperaturas y voltajes completos, dejá HWiNFO abierto (Solo sensores, con la memoria compartida activada).\n"
)


SETTINGS_KEYS = {"theme": "Oscuro", "tray": True, "autostart": False, "ask_admin": True, "target": 0, "game": "", "source": "Automática", "expected": "Automático", "days": 7,
                 "ram_min": 30, "ram_pct": 70, "hud": True,
                 "hud_mode": HUD_MODES[0], "hud_corner": HUD_CORNERS[0], "hud_size": "Normal",
                 "cc_on": False, "cc_dir": "", "co_values": "", "upd_checked": 0.0, "last_version": "", "upd_seen": "", "gm_auto": True,
                 "details": False, "drv_skip": "", "hz_skip": [],
                 "meas_net": True,
                 "icon_v": 0, "autostart_v": 0}


def settings_path():
    return os.path.join(data_dir(), "ajustes.json")


def load_settings():
    """Ajustes guardados. Si el archivo está dañado, prueba el respaldo; si tampoco sirve, usa los valores por defecto."""
    st = dict(SETTINGS_KEYS)
    pth = settings_path()
    if not pth:
        return st
    for cand in (pth, pth + ".bak"):
        if not os.path.exists(cand):
            continue
        try:
            with open(cand, encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, dict):
                raise ValueError("formato inesperado")
            for k in SETTINGS_KEYS:
                if k in data and isinstance(data[k], type(SETTINGS_KEYS[k])):
                    st[k] = data[k]
            if cand != pth:
                log_event("WARN", "Ajustes dañados: se usó la copia de respaldo", context=cand)
            return st
        except Exception:
            log_event("WARN", "No se pudieron leer los ajustes (%s)" % os.path.basename(cand), sys.exc_info())
    return st


def save_settings(st):
    pth = settings_path()
    try:
        if pth:
            os.makedirs(os.path.dirname(pth), exist_ok=True)
            atomic_write_text(pth, json.dumps(st, ensure_ascii=False, indent=1), backup=True)
    except Exception:
        log_event("WARN", "No se pudieron guardar los ajustes", sys.exc_info())


def find_latest_html():
    best = None
    cands = []
    root_ = session_root()
    if root_:
        try:
            cands += [os.path.join(root_, n, "informe.html") for n in os.listdir(root_)]
        except Exception:
            pass
    try:
        inf = data_dir("informes")
        cands += [os.path.join(inf, n) for n in os.listdir(inf) if n.startswith("informe_juego_") and n.endswith(".html")]
    except Exception:
        pass
    for c in cands:
        try:
            mt = os.path.getmtime(c)
        except Exception:
            continue
        if best is None or mt > best[0]:
            best = (mt, c)
    return best[1] if best else None


HANG = {"f": None}


def hang_watch(seconds, where):
    """Si la interfaz no vuelve a responder en 'seconds', Python anota en error_log.txt en qué línea quedó cada
    hilo (para encontrar la causa de un cuelgue). Es un solo aviso con tiempo límite, no algo que corre siempre."""
    try:
        import faulthandler
        hang_ok()
        if not LOG_PATH:
            return
        f = open(LOG_PATH, "a", encoding="utf-8")       # abrir no escribe nada: solo si se traba
        HANG["f"] = f
        faulthandler.dump_traceback_later(seconds, repeat=False, file=f, exit=False)
    except Exception:
        pass


def hang_ok():
    try:
        import faulthandler
        faulthandler.cancel_dump_traceback_later()
    except Exception:
        pass
    f, HANG["f"] = HANG["f"], None
    if f is not None:
        try:
            f.close()
        except Exception:
            pass


DISK_WORD = {"ok": "Bien", "warn": "Poco espacio", "bad": "Casi lleno"}


def disk_level(free_gb, total_gb):
    """Cómo está el espacio libre del disco: la misma regla en la ventana y en el panel. Cuenta el porcentaje y
    también los GB (en un disco grande, 13 % libre son más de 100 GB: está bien)."""
    fr = free_gb / total_gb if total_gb else 1.0
    if fr < 0.05 or free_gb < 15:
        return "bad"
    if fr < 0.10 or free_gb < 30:
        return "warn"
    return "ok"


ICON_V = 2                         # cambia si cambia el logo: el .ico de los accesos directos se rehace una vez


def icon_file_refresh():
    """El instalador dejó un icono.ico (el de los accesos directos del escritorio y del menú Inicio). Si el logo
    cambió en una actualización, se rehace desde las imágenes de este archivo y se le avisa a Windows que refresque
    los íconos. Necesita permiso de administrador (la carpeta del programa); si no lo hay, queda el anterior."""
    if not IS_WINDOWS or not is_admin():
        return False
    try:
        import io
        from PIL import Image
        imgs = [Image.open(io.BytesIO(base64.b64decode("".join(a)))).convert("RGBA")
                for a in (APP_ICON_96, APP_ICON_48, APP_ICON_32)]
        tmp = ICON_PATH + ".tmp"
        imgs[0].save(tmp, format="ICO", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (96, 96)],
                     append_images=imgs[1:])
        os.replace(tmp, ICON_PATH)
        import ctypes
        ctypes.windll.shell32.SHChangeNotify(0x08000000, 0, None, None)      # SHCNE_ASSOCCHANGED: refrescar íconos
        log_event("INFO", "Logo nuevo aplicado a los accesos directos (icono.ico)")
        return True
    except Exception:
        log_event("WARN", "No se pudo actualizar icono.ico", sys.exc_info())
        return False


def trim_memory():
    """Devuelve al sistema la memoria que quedó libre adentro del proceso (sobre todo la que usó Python para leer
    este archivo al arrancar: unos 50 MB que ya no se usan). Una sola llamada; no corre nada de fondo."""
    try:
        import gc
        gc.collect()
        import ctypes
        if IS_WINDOWS:
            k32 = ctypes.windll.kernel32
            k32.GetProcessHeap.restype = ctypes.c_void_p
            k32.GetCurrentProcess.restype = ctypes.c_void_p
            k32.HeapCompact.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
            ps_ = ctypes.windll.psapi
            ps_.EmptyWorkingSet.argtypes = [ctypes.c_void_p]
            k32.HeapCompact(k32.GetProcessHeap(), 0)
            ps_.EmptyWorkingSet(k32.GetCurrentProcess())
        elif sys.platform.startswith("linux"):
            ctypes.CDLL("libc.so.6").malloc_trim(0)
    except Exception:
        pass


def build_ui():
    import tkinter as tk
    from tkinter import ttk, filedialog

    DPI_MODE = set_dpi_awareness()

    if IS_WINDOWS:
        # identidad propia en la barra de tareas: así Windows usa nuestro ícono y no el de Python
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Vildoza.DiagnosticoPC")
        except Exception:
            log_event("WARN", "No se pudo fijar la identidad del programa en la barra de tareas", sys.exc_info())
    root = tk.Tk()
    root.title(WINDOW_TITLE)
    LOGO = {}
    root._logo_refs = LOGO      # si Python suelta las imágenes, Tk las borra y quedan en blanco
    try:
        LOGO["i32"] = tk.PhotoImage(data="".join(APP_ICON_32))
        LOGO["i48"] = tk.PhotoImage(data="".join(APP_ICON_48))
        LOGO["i96"] = tk.PhotoImage(data="".join(APP_ICON_96))
        root.iconphoto(True, LOGO["i96"], LOGO["i48"], LOGO["i32"])     # True: también las demás ventanas
    except Exception:
        log_event("WARN", "No se pudo cargar el logo del programa", sys.exc_info())
    # sin iconbitmap(icono.ico): el .ico del instalador trae las imágenes en PNG, Tk no las lee y pisaba el logo
    # con un ícono en blanco en la barra de tareas. iconphoto (arriba) ya lo pone en todas las ventanas.
    # La escala sale del monitor donde está el mouse al abrir (ahí está mirando el usuario) y la ventana se abre en
    # ese monitor. Con varios monitores a distinta escala, cada uno se ve nítido (antes Windows estiraba la imagen).
    # Al iniciar con Windows no hay nadie mirando y el mouse puede estar en otra pantalla (p. ej. la TV al 150 %):
    # ahí se usa el monitor principal, que es donde está la bandeja y se abre el panel chico.
    START_MON = (monitor_at(0, 0) if START_HIDDEN[0] else monitor_at()) if DPI_MODE in ("pmv2", "pm") else None
    if START_MON and START_MON.get("dpi"):
        try:
            from tkinter import font as tkfont
            sys_dpi = float(root.tk.call("tk", "scaling")) * 72.0
            if abs(sys_dpi - START_MON["dpi"]) > 1:
                # las letras estándar de Tk vienen en píxeles del monitor principal: pasarlas a puntos para que
                # sigan la escala del monitor donde se abre la ventana
                for nm_ in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont", "TkCaptionFont",
                            "TkSmallCaptionFont", "TkIconFont", "TkTooltipFont", "TkFixedFont"):
                    try:
                        f_ = tkfont.nametofont(nm_, root=root)
                        sz_ = int(f_.cget("size"))
                        if sz_ < 0:
                            f_.configure(size=max(6, int(round(-sz_ * 72.0 / sys_dpi))))
                    except Exception:
                        pass
                root.tk.call("tk", "scaling", START_MON["dpi"] / 72.0)
        except Exception:
            log_event("WARN", "No se pudo ajustar la escala al monitor", sys.exc_info())
    try:
        UI_SCALE = float(root.tk.call("tk", "scaling")) / (96.0 / 72.0)     # 1.0 = 100 %, 1.5 = 150 %...
    except Exception:
        UI_SCALE = 1.0
    UI_SCALE = max(1.0, min(4.0, UI_SCALE))
    if "--panel" in sys.argv:                 # reabierto para ajustar la escala: se muestra el panel que se pidió
        root.after(500, lambda: (q.put(("tray", "panel")), ensure_poll()))
    log_event("INFO", "Escala de pantalla %.0f %%%s" % (UI_SCALE * 100, " (monitor principal, inicio con Windows)"
                                                          if START_HIDDEN[0] else ""))

    def px(n):
        """Tamaño en píxeles reales para un tamaño pensado al 100 % de escalado."""
        return int(round(n * UI_SCALE))
    if START_MON:
        ml_, mt_, mr_, mb_ = START_MON["work"]
    else:
        ml_, mt_, mr_, mb_ = 0, 0, root.winfo_screenwidth(), root.winfo_screenheight()
    sw, sh = mr_ - ml_, mb_ - mt_
    w = min(max(int(sw * 0.6), px(820)), max(sw - px(40), 400))
    h = min(max(int(sh * 0.7), px(560)), max(sh - px(80), 300))
    root.geometry("%dx%d+%d+%d" % (w, h, ml_ + max((sw - w) // 2, 0), mt_ + max((sh - h) // 3, 0)))
    root.minsize(min(px(420), sw), min(px(320), sh))

    def scr(widget):
        """(izq, arriba, der, abajo) del monitor donde está la ventana (para que los menús y ventanitas no se vayan a
        otra pantalla)."""
        try:
            m_ = monitor_at(widget.winfo_rootx() + widget.winfo_width() // 2,
                            widget.winfo_rooty() + widget.winfo_height() // 2) if START_MON else None
        except Exception:
            m_ = None
        if m_:
            return m_["work"]
        return 0, 0, widget.winfo_screenwidth(), widget.winfo_screenheight()
    try:
        ttk.Style().theme_use("vista" if IS_WINDOWS else "clam")
    except Exception:
        pass

    q = queue.Queue()
    S = {"sysinfo": None, "events": None, "mon_summary": None, "monitor": None, "mark": None,
         "deps": None, "lhm": SensorReader(), "hw": HwinfoReader(), "reader": None, "active": None,
         "lhm_open": False, "hw_open": False, "sensors_ok": False, "busy": False,
         "ramtest": None, "ram_summary": None, "auto_monitor": False, "pending_report": False,
         "pm": None, "fps": None, "session_dir": None, "prev_session": None, "last_html": None}

    ST = load_settings()
    TRAY = {"icon": None, "want": bool(ST.get("tray", True)) or START_HIDDEN[0] or bool(ST.get("autostart"))}
    style = ttk.Style()
    base_font = ("Segoe UI" if IS_WINDOWS else "TkDefaultFont")
    DK = ST.get("theme", THEMES[0]) == "Oscuro"
    note_fg = DARK["muted"] if DK else "#666"
    card_colors = CARD_COLORS_DARK if DK else CARD_COLORS
    if DK:
        try:
            style.theme_use("clam")        # el tema nativo de Windows no deja pintar botones ni campos
            D = DARK
            root.configure(bg=D["bg"])
            style.configure(".", background=D["bg"], foreground=D["fg"], fieldbackground=D["surf"],
                            bordercolor=D["border"], lightcolor=D["surf"], darkcolor=D["surf"], troughcolor=D["trough"],
                            selectbackground="#24476b", selectforeground=D["fg"], insertcolor=D["fg"],
                            arrowcolor=D["fg"], focuscolor=D["neon"])
            style.map(".", foreground=[("disabled", D["disabled"])])
            style.configure("TButton", background=D["surf"], foreground=D["fg"], bordercolor=D["border"])
            style.map("TButton", background=[("pressed", D["head"]), ("active", D["surf2"])],
                      foreground=[("disabled", D["disabled"])])
            for w_ in ("TEntry", "TCombobox", "TSpinbox"):
                style.configure(w_, fieldbackground=D["surf"], foreground=D["fg"], background=D["surf2"])
                style.map(w_, fieldbackground=[("readonly", D["surf"])], foreground=[("readonly", D["fg"])])
            root.option_add("*TCombobox*Listbox.background", D["surf"])
            root.option_add("*TCombobox*Listbox.foreground", D["fg"])
            root.option_add("*TCombobox*Listbox.selectBackground", "#24476b")
            root.option_add("*TCombobox*Listbox.selectForeground", D["fg"])
            style.configure("TCheckbutton", background=D["bg"], foreground=D["fg"], indicatorbackground=D["surf"])
            style.map("TCheckbutton", background=[("active", D["bg"])], indicatorbackground=[("selected", D["neon"])])
            style.configure("TLabelframe", background=D["bg"], bordercolor=D["border"])
            style.configure("Horizontal.TProgressbar", background=D["neon"], troughcolor=D["trough"],
                            bordercolor=D["border"], lightcolor=D["neon"], darkcolor=D["neon"])
            style.configure("Vertical.TScrollbar", background=D["surf2"], troughcolor=D["head"], bordercolor=D["border"],
                            arrowcolor=D["muted"], lightcolor=D["surf2"], darkcolor=D["surf2"])
            style.map("Vertical.TScrollbar", background=[("active", D["border"]), ("!active", D["surf2"])])
        except Exception:
            log_event("WARN", "No se pudo aplicar el modo oscuro", sys.exc_info())
            DK = False
    if not DK:
        # tema claro: gris suave en vez de blanco puro (encandila menos) y texto gris oscuro
        try:
            root.configure(bg=LIGHT_BG)
            style.configure(".", background=LIGHT_BG)
            style.configure("TFrame", background=LIGHT_BG)
            style.configure("TLabel", background=LIGHT_BG)
            style.configure("TCheckbutton", background=LIGHT_BG)
            style.configure("TLabelframe", background=LIGHT_BG)
            style.configure("TLabelframe.Label", background=LIGHT_BG)
        except Exception:
            log_event("WARN", "No se pudo aplicar el tono del modo claro", sys.exc_info())
    if DK and IS_WINDOWS:
        try:
            root.attributes("-alpha", 0.0)      # se hace visible recién con la barra ya oscura
        except Exception:
            pass
        if not START_HIDDEN[0]:
            root.after(30, lambda: show_dark(root))
    FIRST_SHOW = {"pending": bool(START_HIDDEN[0] and DK and IS_WINDOWS)}     # la barra oscura se aplica al mostrarla
    try:
        style.configure("Big.TButton", font=(base_font, 11, "bold"), padding=(px(10), px(10)))
        style.configure("Title.TLabel", font=(base_font, 15, "bold"))
        style.configure("Desc.TLabel", foreground=DARK["muted"] if DK else "#52514e")
        style.configure("Warn.TFrame", background=DARK["warn_bg"] if DK else "#fff4d6")
        style.configure("Okb.TFrame", background="#0f2e1c" if DK else "#e3f4ea")
        style.configure("Okb.TLabel", background="#0f2e1c" if DK else "#e3f4ea", foreground="#c9f7da" if DK else "#123d24")
        style.configure("Warn.TLabel", background=DARK["warn_bg"] if DK else "#fff4d6",
                        foreground=DARK["warn_fg"] if DK else "#000000")
        style.configure("Horizontal.TProgressbar", thickness=px(14))
        hb = DARK["head"] if DK else UI_ACCENT
        style.configure("Head.TFrame", background=hb)
        style.configure("Head.TLabel", background=hb, foreground="#ffffff", font=(base_font, 15, "bold"))
        style.configure("HeadSub.TLabel", background=hb, foreground=DARK["muted"] if DK else UI_ACCENT_SUB,
                        font=(base_font, 10))
        style.configure("TLabelframe.Label", foreground=DARK["neon"] if DK else UI_ACCENT,
                        background=DARK["bg"] if DK else "", font=(base_font, 10, "bold"))
    except Exception:
        pass

    root.columnconfigure(0, weight=1)
    root.rowconfigure(6, weight=1)

    def title_block(parent, bg_, big, small):
        """'Diagnóstico' en blanco y, debajo y chiquito en celeste, 'PC' y 'JUEGOS' con su ícono, desde la 'n'."""
        import tkinter.font as tkfont
        box = tk.Frame(parent, bg=bg_)
        tk.Label(box, text="Diagnóstico", bg=bg_, fg="#ffffff", font=(base_font, big, "bold"), bd=0, padx=0,
                 pady=0).pack(anchor="w")
        cyan = DARK["neon"] if DK else "#9fe3ff"
        sf = (base_font, small, "bold")
        try:
            gap = tkfont.Font(root=root, family=base_font, size=big, weight="bold").measure("Diag")
        except Exception:
            gap = px(20)
        sub = tk.Frame(box, bg=bg_)
        sub.pack(anchor="w", padx=(max(px(6), gap), 0))
        isz = px(13 if big > 12 else 11)
        for i_, (t_, ic_) in enumerate((("PC", "device-desktop"), ("JUEGOS", "device-gamepad-2"))):
            tk.Label(sub, text=t_, image=icon(ic_, isz, cyan, pad=px(3)), compound="left", bg=bg_, fg=cyan, font=sf,
                     bd=0, padx=0, pady=0).pack(side="left", padx=(px(10) if i_ else 0, 0))
        return box

    head = ttk.Frame(root, style="Head.TFrame", padding=(px(14), px(10)))
    # (la cabecera ahora se dibuja en el lienzo de arriba; este marco queda armado pero sin mostrarse)
    head.columnconfigure(1, weight=1)
    hb_ = DARK["head"] if DK else UI_ACCENT
    logo_img = LOGO.get("i96" if UI_SCALE >= 1.5 else "i48")
    if logo_img:
        tk.Label(head, image=logo_img, bg=hb_, bd=0).grid(row=0, column=0, rowspan=3, sticky="nw", padx=(px(0), px(12)))
    tfr = title_block(head, hb_, 17, 8)
    tfr.grid(row=0, column=1, sticky="w")
    tk.Label(head, text="RENDIMIENTO  ·  ESTABILIDAD  ·  SENSORES", bg=hb_, fg="#5fb8c8" if DK else UI_ACCENT_SUB,
             font=(base_font, 8, "bold"), bd=0).grid(row=1, column=1, sticky="w", pady=(px(4), 0))
    ver_lbl = tk.Label(head, text="v" + VERSION, bg=hb_, fg=DARK["muted"] if DK else UI_ACCENT_SUB, font=(base_font, 9),
                       padx=px(8), pady=px(1), highlightthickness=1, cursor="hand2",
                       highlightbackground=DARK["border"] if DK else "#5a7fb3")
    ver_lbl.grid(row=0, column=2, sticky="ne")
    VER_FG = DARK["muted"] if DK else UI_ACCENT_SUB
    # la versión, arriba a la derecha, es también el botón (discreto) de buscar actualizaciones
    ver_lbl.bind("<Button-1>", lambda e: upd_corner_click())
    ver_lbl.bind("<Enter>", lambda e: ver_lbl.configure(fg="#ffffff") if not upd_available() else None)
    ver_lbl.bind("<Leave>", lambda e: upd_refresh_ui())
    bfr_all = tk.Frame(head, bg=hb_)
    bfr_all.grid(row=2, column=1, columnspan=2, sticky="w", pady=(px(6), px(0)))
    bfr = tk.Frame(bfr_all, bg=hb_)
    bfr.grid(row=0, column=0, sticky="w")
    # chips sobrios: todos del mismo tono (el color queda solo para lo que pide atención)
    CHIP_BG = mix_color(hb_, "#ffffff", 0.05 if DK else 0.13)
    CHIP_LINE = DARK["border"] if DK else mix_color(hb_, "#ffffff", 0.30)
    CHIP_FG = "#c9d1d9" if DK else "#ffffff"
    CHIP_IC = DARK["muted"] if DK else "#d6e6fa"

    def hw_icon(t_):
        if t_.endswith("RAM"):
            return "stack-2"
        if re.search(r"\b(RX|RTX|GTX|GT|Arc|Radeon|GeForce|Iris|UHD|Vega)\b", t_, re.I):
            return gpu_icon(t_)
        return "cpu"
    HW_BADGES = hw_badges()
    HW_CHIPS = [tk.Label(bfr, text=t_, bg=CHIP_BG, fg=CHIP_FG, font=(base_font, 9, "bold"), padx=px(8), pady=px(1),
                         compound="left", highlightthickness=1, highlightbackground=CHIP_LINE) for t_, c_ in HW_BADGES]
    HW_COL = [c_ for t_, c_ in HW_BADGES]
    for l_ in HW_CHIPS:
        l_.pack(side="left", padx=(px(0), px(6)))     # los íconos se ponen apenas existe I() (más abajo)
    # Tarjeta al pasar el mouse por un chip de hardware: se arma recién al apoyar el mouse (nada corre de fondo) y el
    # detalle fijo se lee una sola vez; la RAM en uso se lee en el momento (es instantáneo).
    HWT = {"win": None, "after": None, "det": None, "det_si": None}

    def hw_kind(t_):
        if t_.endswith("RAM"):
            return "ram"
        return "gpu" if re.search(r"\b(RX|RTX|GTX|GT|Arc|Radeon|GeForce|Iris|UHD|Vega)\b", t_, re.I) else "cpu"

    def hw_tip_hide(e=None):
        if HWT["after"]:
            try:
                root.after_cancel(HWT["after"])
            except Exception:
                pass
            HWT["after"] = None
        if HWT["win"] is not None:
            try:
                HWT["win"].destroy()
            except Exception:
                pass
            HWT["win"] = None

    def hw_tip_show(lbl, col):
        HWT["after"] = None
        if not lbl.winfo_exists():
            return
        if HWT["det"] is None or (HWT["det_si"] is None and S.get("sysinfo")):
            HWT["det"], HWT["det_si"] = hw_details(S.get("sysinfo")), S.get("sysinfo")
        kind = hw_kind(lbl.cget("text"))
        title, rows = (HWT["det"] or {}).get(kind) or (lbl.cget("text"), [])
        rows = list(rows)
        if kind == "ram":
            rn = ram_now()
            if rn:
                rows.insert(0, ("En uso ahora", "%.1f de %.1f GB (%.0f %%)" % (rn[0], rn[1], 100.0 * rn[0] / rn[1])))
            if not S.get("sysinfo"):
                rows.append(("Velocidad y módulos", "aparecen después del primer diagnóstico"))
        bg_ = DARK["surf"] if DK else "#ffffff"
        fg_ = DARK["fg"] if DK else "#1d1d1b"
        mut = DARK["muted"] if DK else "#5f5e5a"
        w_ = tk.Toplevel(root)
        w_.withdraw()
        w_.overrideredirect(True)
        try:
            w_.attributes("-topmost", True)
        except Exception:
            pass
        w_.configure(bg=col)
        box = tk.Frame(w_, bg=bg_, padx=px(12), pady=px(9))
        box.pack(fill="both", expand=True, padx=px(2), pady=px(2))
        tk.Label(box, text=title, bg=bg_, fg=fg_, font=(base_font, 10, "bold"), justify="left",
                 image=I(hw_icon(lbl.cget("text")), 15, col if col != "#2d3e55" else (DARK["neon"] if DK else UI_ACCENT),
                         gap=6), compound="left").grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, px(5)))
        for i_, (k_, v_) in enumerate(rows):
            tk.Label(box, text=k_, bg=bg_, fg=mut, font=(base_font, 9)).grid(row=2 + i_, column=0, sticky="w",
                                                                              padx=(0, px(14)))
            tk.Label(box, text=v_, bg=bg_, fg=fg_, font=(base_font, 9, "bold")).grid(row=2 + i_, column=1, sticky="w")
        w_.update_idletasks()
        x_ = lbl.winfo_rootx()
        y_ = lbl.winfo_rooty() + lbl.winfo_height() + px(6)
        l_s, _t, r_s, _b = scr(lbl)
        x_ = max(l_s, min(x_, r_s - w_.winfo_reqwidth() - px(8)))
        w_.geometry("+%d+%d" % (x_, y_))
        w_.deiconify()
        HWT["win"] = w_

    def hw_chip_enter(lbl, col):
        hw_tip_hide()
        lbl.configure(bg=col, highlightbackground=col, fg="#ffffff",
                      image=I(hw_icon(lbl.cget("text")), 13, "#ffffff", gap=5))
        HWT["after"] = root.after(250, lambda: hw_tip_show(lbl, col))

    def hw_chip_leave(lbl):
        hw_tip_hide()
        lbl.configure(bg=CHIP_BG, highlightbackground=CHIP_LINE, fg=CHIP_FG,
                      image=I(hw_icon(lbl.cget("text")), 13, CHIP_IC, gap=5))

    for l_, c_ in zip(HW_CHIPS, HW_COL):
        hc_ = c_ if c_ != "#2d3e55" else ("#1f6feb" if DK else "#2d5fa8")      # RAM: azul (no tiene marca)
        l_.bind("<Enter>", lambda e, l=l_, c=hc_: hw_chip_enter(l, c))
        l_.bind("<Leave>", lambda e, l=l_: hw_chip_leave(l))
    # chips de estado (sensores, administrador, modo juego): reemplazan la línea de texto de antes
    chips_fr = tk.Frame(bfr_all, bg=hb_)
    chips_fr.grid(row=0, column=1, sticky="w", padx=(px(6), px(0)))

    def chips_reflow(width):
        """Los chips van al lado de los de hardware si entran; si no, en una segunda línea."""
        need = bfr.winfo_reqwidth() + chips_fr.winfo_reqwidth() + px(110)
        if width >= need:
            chips_fr.grid_configure(row=0, column=1, padx=(px(6), px(0)), pady=0)
        else:
            chips_fr.grid_configure(row=1, column=0, padx=0, pady=(px(5), 0))
    # (fondo, texto, borde, ícono): bien = sobrio con el ícono verde; aviso = ámbar entero (pide atención)
    CHIP = ({"ok": (CHIP_BG, CHIP_FG, CHIP_LINE, "#39d98a"), "warn": ("#33270a", "#ffb000", "#ffb000", "#ffb000"),
             "info": (CHIP_BG, CHIP_FG, CHIP_LINE, "#c79bff")} if DK else
            {"ok": (CHIP_BG, CHIP_FG, CHIP_LINE, "#9ff0c0"), "warn": ("#fdf1d8", "#8a5300", "#fdf1d8", "#8a5300"),
             "info": (CHIP_BG, CHIP_FG, CHIP_LINE, "#e2d6ff")})
    CHIPS = {"key": None}

    def set_chips(items):
        """items: [(texto, 'ok'|'warn'|'info', ícono, acción o None)]. Solo se redibuja si cambiaron."""
        key = tuple(x[:3] for x in items)
        if CHIPS["key"] == key:
            return
        CHIPS["key"] = key
        HEAD["status"] = list(items)
        deck_render()
    status_var = tk.StringVar(value="Iniciando...")
    live_var = tk.StringVar(value="")
    msg_var = tk.StringVar(value="Iniciando...")      # último mensaje (lo técnico queda en 'Detalles técnicos')
    lbl_status = ttk.Label(root, textvariable=msg_var, anchor="w", justify="left", style="Desc.TLabel")
    # (el mensaje se muestra dentro del lienzo de arriba)

    # avisos (administrador, monitor, driver de video): uno debajo del otro, solo si hacen falta
    alerts_fr = ttk.Frame(root)              # va dentro del lienzo de arriba (solo si hay avisos)
    adm = ttk.Frame(alerts_fr, style="Warn.TFrame", padding=(px(10), px(6)))
    if IS_WINDOWS and not is_admin():
        adm.pack(fill="x", pady=(px(0), px(6)))
    adm.columnconfigure(0, weight=1)
    adm_lbl = ttk.Label(adm, text="Para medir juegos hace falta abrir el programa como administrador.", style="Warn.TLabel", justify="left")
    adm_lbl.grid(row=0, column=0, sticky="w")

    # las acciones principales (tarjetas)
    try:
        DECK_BG = ttk.Style().lookup("TFrame", "background") or root.cget("bg")
        root.winfo_rgb(DECK_BG)
    except Exception:
        DECK_BG = root.cget("bg")
    deck = tk.Canvas(root, bg=DECK_BG, highlightthickness=0, bd=0, height=px(200))
    deck.grid(row=3, column=0, sticky="nsew", padx=0, pady=0)
    cards = []
    root._deck_cards = cards
    root._deck_hits = lambda: DECK.get("hits", ())
    root._fly_zones = lambda: list(FLY.get("zones", {}).values())
    root._state = S
    root._restore = lambda: restore_window()
    root._deck_render = lambda w_=None: deck_render(w_)

    ICO = DARK["neon"] if DK else UI_ACCENT              # color de los íconos de los botones
    LVL_COL_MAIN = ({"ok": "#39ff88", "warn": "#ffb000", "bad": "#ff5c5c"} if DK else
                    {"ok": "#1f9d55", "warn": "#b36b00", "bad": "#c0392b"})
    ICO_MUT = DARK["muted"] if DK else "#5f5e5a"

    def I(name, pt=18, color=None, gap=0):
        """Ícono nítido del tamaño justo para la escala de la pantalla (gap: espacio hasta el texto)."""
        return icon(name, max(12, px(pt)), color or ICO, px(gap) if gap else 0)

    for l_ in HW_CHIPS:
        l_.configure(image=I(hw_icon(l_.cget("text")), 13, CHIP_IC, gap=5))

    def btn_text(bt, text, **kw):
        """Cambia el texto de un botón principal junto con su ícono."""
        bt.configure(text=text, image=I(BTN_ICON[text], 20, gap=8) if text in BTN_ICON else "", **kw)

    CARD_BG = DARK["surf"] if DK else "#ffffff"
    CARD_HOVER = DARK["surf2"] if DK else "#eef3fb"
    CARD_LINE = DARK["border"] if DK else "#cfcdc6"
    CARD_FG = DARK["fg"] if DK else "#232833"
    CARD_MUT = DARK["muted"] if DK else "#5a6271"
    CARD_SPLIT = mix_color(CARD_BG, CARD_FG, 0.05)       # fondo de la flechita de opciones (se distingue del resto)

    # ---- tarjetas de acción dibujadas en un lienzo: redondeadas, con su color, y luces difusas de fondo. Las
    # imágenes se arman al abrir y al cambiar el ancho de la ventana (y se guardan); quietas no gastan nada.
    from tkinter import font as tkfont
    F_TITLE = tkfont.Font(root=root, family=base_font, size=11, weight="bold")
    F_DESC = tkfont.Font(root=root, family=base_font, size=9)
    F_DESCB = tkfont.Font(root=root, family=base_font, size=9, weight="bold")
    # progreso dentro de la tarjeta que lo lanzó (en vez de una barra abajo de la ventana)
    PGC = {"card": None, "next": None, "done": None, "anim": None, "hide": None}
    DK_FACE = (("#1b2436", "#121926", "#2a3850") if DK else ("#f4f6f9", "#eceff3", "#c8cfd9"))
    DECK = {"imgs": {}, "use": {}, "gen": 0, "glow": [], "w": 0, "hover": None, "zone": None}
    GLOWS = ((("#00c2d4", 0.55), ("#7a3cf0", 0.55), ("#ff2f8a", 0.40)) if DK else
             (("#3fa9c4", 0.34), ("#8a72d6", 0.28), ("#d4689a", 0.22)))     # claro: tonos apagados, se ven sin encandilar

    def deck_img(key, make):
        im = DECK["imgs"].get(key)
        if im is None:
            try:
                im = make()
            except Exception:
                log_event("WARN", "No se pudo dibujar una tarjeta", sys.exc_info())
                im = ""
            DECK["imgs"][key] = im
        DECK["use"][key] = DECK["gen"]
        return im

    def deck_img_trim():
        """Después de redibujar todo: si se juntaron muchas imágenes (por cambiar el tamaño), se tiran solo las que
        no se usaron en este dibujo. Nunca una que está a la vista (eso dejaba tarjetas en blanco)."""
        if len(DECK["imgs"]) <= 120:
            return
        g_ = DECK["gen"]
        for k_ in [k_ for k_, u_ in DECK["use"].items() if u_ < g_]:
            DECK["imgs"].pop(k_, None)
            DECK["use"].pop(k_, None)

    def face_img(w, h, color, hover, on=True):
        r_, m_ = px(16), px(12)
        def make():
            top, bot, line = DK_FACE
            if hover:
                top = mix_color(top, color, 0.06)
            return photo_rgba(*card_rgba(w, h, r_, m_, top, bot, color if hover else line,
                                         line=color if on else line, line_h=max(2, px(3)),
                                         glow=color if hover else None, glow_a=0.45 if DK else 0.30,
                                         face_a=0.80 if DK else 0.96, bw=max(1.0, px(1.2))))
        return deck_img(("face", w, h, color, hover, on), make)

    def icobox_img(color, on=True):
        sz = px(44)
        def make():
            base = DK_FACE[0]
            tint = mix_color(base, color if on else CARD_MUT, 0.20 if DK else 0.13)
            return photo_rgba(*card_rgba(sz, sz, px(12), 0, tint, tint, tint, bw=0.0))
        return deck_img(("ibox", sz, color, on), make)

    class DeckAnchor:
        """Zona de la flechita de una tarjeta, con lo que necesita un menú para ubicarse (como si fuera un botón)."""

        def __init__(s, card_):
            s.c = card_

        def winfo_rootx(s):
            return deck.winfo_rootx() + s.c._box[2] - s.c._more_w

        def winfo_rooty(s):
            return deck.winfo_rooty() + s.c._box[1] - int(deck.canvasy(0))

        def winfo_width(s):
            return s.c._more_w

        def winfo_height(s):
            return s.c._box[3] - s.c._box[1]

        def winfo_screenwidth(s):
            return deck.winfo_screenwidth()

        def winfo_screenheight(s):
            return deck.winfo_screenheight()

        def winfo_ismapped(s):
            return deck.winfo_ismapped()

        def winfo_exists(s):
            return deck.winfo_exists()

    class ActionCard:
        """Tarjeta de acción en el lienzo. Se usa como un botón: configure(text=..., state=...), cget('text'),
        invoke(). more: función que abre las opciones (flechita a la derecha)."""

        def __init__(s, text, desc, cmd, color, more=None):
            s._text, s._desc, s._cmd, s._color, s._state = text, desc, cmd, color, "normal"
            s._base_text, s._more_fn = text, more
            s._more = DeckAnchor(s) if more else None
            s._more_w = px(44) if more else 0
            s._box = (0, 0, 0, 0)
            s._tag = "card%d" % id(s)
            s._items = {}

        def _more_shown(s):
            return (s._more is not None and s._state == "normal" and s._text == s._base_text
                    and PGC["card"] is not s)

        def _prog(s):
            """'run' (tarea en curso), 'done' (terminó, se ve unos segundos) o None."""
            if PGC["card"] is not s:
                return None
            return "done" if PGC["done"] else "run"

        def _cancel_shown(s):
            return s._prog() == "run" and bool(PG.get("cancel"))

        def _paint(s, hover=None):
            """Redibuja la tarjeta en su lugar (hover: None, 'main' o 'more')."""
            x0, y0, x1, y1 = s._box
            if x1 <= x0:
                return
            on = s._state == "normal" or s._prog() is not None
            w_, h_ = x1 - x0, y1 - y0
            it = s._items
            m_ = px(12)
            fimg = face_img(w_, h_, s._color, hover == "main" and on, on)
            if "face" not in it:
                it["face"] = deck.create_image(x0 - m_, y0 - m_, anchor="nw", tags=(s._tag,))
                it["ibox"] = deck.create_image(0, 0, anchor="nw", tags=(s._tag,))
                it["ic"] = deck.create_image(0, 0, anchor="center", tags=(s._tag,))
                it["t"] = deck.create_text(0, 0, anchor="nw", font=F_TITLE, tags=(s._tag,))
                it["d"] = deck.create_text(0, 0, anchor="nw", font=F_DESC, tags=(s._tag,))
                it["sep"] = deck.create_line(0, 0, 0, 0, tags=(s._tag,))
                it["chev"] = deck.create_image(0, 0, anchor="center", tags=(s._tag,))
            deck.coords(it["face"], x0 - m_, y0 - m_)
            deck.itemconfigure(it["face"], image=fimg)
            pad = px(16)
            deck.coords(it["ibox"], x0 + pad, y0 + pad)
            deck.itemconfigure(it["ibox"], image=icobox_img(s._color, on))
            ic_ = BTN_ICON.get(s._text)
            deck.coords(it["ic"], x0 + pad + px(22), y0 + pad + px(22))
            deck.itemconfigure(it["ic"], image=I(ic_, 22, s._color if on else CARD_MUT) if ic_ else "")
            tx = x0 + pad + px(44) + px(14)
            cz_ = px(44) if s._cancel_shown() else 0
            tw = max(px(80), x1 - tx - pad - (s._more_w if s._more_shown() else 0) - cz_)
            deck.coords(it["t"], tx, y0 + px(15))
            deck.itemconfigure(it["t"], text=s._text, width=tw, fill=CARD_FG if on else CARD_MUT)
            tb = deck.bbox(it["t"]) or (0, 0, 0, y0 + px(36))
            deck.coords(it["d"], tx, tb[3] + px(3))
            deck.itemconfigure(it["d"], text=s._desc, width=tw, fill=CARD_MUT,
                               state="hidden" if s._prog() else "normal")
            s._paint_prog(tx, tb[3] + px(3), tw, hover)
            if "mh" not in it:
                it["mh"] = deck.create_image(0, 0, anchor="nw", tags=(s._tag,), state="hidden")
                deck.tag_raise(it["chev"])
            if s._more_shown():
                xs = x1 - s._more_w
                deck.coords(it["sep"], xs, y0 + px(12), xs, y1 - px(12))
                deck.itemconfigure(it["sep"], fill=DK_FACE[2], state="normal")
                deck.coords(it["chev"], xs + s._more_w // 2, (y0 + y1) // 2)
                deck.itemconfigure(it["chev"], state="normal", image=I(
                    "chevron-down-bold", 18, s._color if hover == "more" else CARD_MUT))
                if hover == "more":                   # la zona de la flecha se ilumina sola (se distingue del botón)
                    zw, zh = s._more_w - px(8), (y1 - y0) - px(16)
                    zc = mix_color(DK_FACE[0], s._color, 0.18 if DK else 0.12)
                    deck.coords(it["mh"], xs + px(4), y0 + px(8))
                    deck.itemconfigure(it["mh"], state="normal", image=deck_img(
                        ("mh", zw, zh, zc), lambda: photo_rgba(*card_rgba(zw, zh, px(10), 0, zc, zc, zc, bw=0.0))))
                else:
                    deck.itemconfigure(it["mh"], state="hidden", image="")
            elif s._cancel_shown():
                deck.itemconfigure(it["mh"], state="hidden", image="")
                xs = x1 - px(44)
                deck.coords(it["sep"], xs, y0 + px(12), xs, y1 - px(12))
                deck.itemconfigure(it["sep"], fill=DK_FACE[2], state="normal")
                deck.coords(it["chev"], xs + px(22), (y0 + y1) // 2)
                deck.itemconfigure(it["chev"], state="normal", image=I(
                    "x", 18, LVL_COL_MAIN["bad"] if hover == "cancel" else CARD_MUT))
            else:
                deck.itemconfigure(it["sep"], state="hidden")
                deck.itemconfigure(it["chev"], state="hidden")
                deck.itemconfigure(it["mh"], state="hidden", image="")

        def _paint_prog(s, tx, ty, tw, hover=None):
            """Estado de la tarea dentro de la tarjeta: qué hace, el detalle y una barra fina con brillo."""
            it = s._items
            mode = s._prog()
            names = ("pt", "pd", "pr", "tr0", "tr1", "tr2", "f0", "f1", "f2", "g0", "g1", "g2")
            if not mode:
                for n_ in names:
                    if n_ in it:
                        deck.itemconfigure(it[n_], state="hidden")
                        if deck.type(it[n_]) == "image":
                            deck.itemconfigure(it[n_], image="")      # sin imágenes viejas colgadas
                return
            if "pt" not in it:
                it["pt"] = deck.create_text(0, 0, anchor="nw", font=F_DESCB, tags=(s._tag,))
                it["pd"] = deck.create_text(0, 0, anchor="nw", font=F_DESC, tags=(s._tag,))
                it["pr"] = deck.create_text(0, 0, anchor="e", font=F_DESCB, tags=(s._tag,))
                for n_ in ("tr", "f", "g"):
                    it[n_ + "1"] = deck.create_rectangle(0, 0, 0, 0, width=0, tags=(s._tag,))
                    it[n_ + "0"] = deck.create_image(0, 0, anchor="nw", tags=(s._tag,))
                    it[n_ + "2"] = deck.create_image(0, 0, anchor="nw", tags=(s._tag,))
            x0, y0, x1, y1 = s._box
            if mode == "done":
                st_, msg_, det_ = PGC["done"]
                col = {"ok": LVL_COL_MAIN["ok"], "cancel": LVL_COL_MAIN["warn"]}.get(st_, LVL_COL_MAIN["bad"])
                t1 = {"ok": "✓ ", "cancel": "■ "}.get(st_, "✖ ") + (msg_ or "")
                t2 = det_ or ""
                frac = 1.0 if st_ == "ok" else 0.0
                rt = ""
            else:
                col = s._color
                t1, t2 = prog_title.get(), live_var.get()
                frac = (PGC.get("pct", 0.0) / 100.0) if PG["det"] else None
                rt = ""
                if t1.split(" — ")[0].rstrip(". ") == s._base_text:
                    t1 = "En curso" + ((" — " + t1.split(" — ", 1)[1]) if " — " in t1 else "")
                if " — " in t1:                            # "Prueba de estabilidad — 01:00 de 05:00": el reloj va
                    t1, rt = t1.split(" — ", 1)            # al lado de la barra, siempre a la vista
                elif frac is not None:
                    rt = "%d %%" % round(frac * 100)
            deck.coords(it["pt"], tx, ty)
            deck.itemconfigure(it["pt"], text=fit_txt(t1, F_DESCB, tw), fill=col, state="normal")
            deck.coords(it["pd"], tx, ty + F_DESC.metrics("linespace") + px(1))
            deck.itemconfigure(it["pd"], text=fit_txt(t2, F_DESC, tw), fill=CARD_MUT, state="normal")
            bh = max(4, px(6))
            by = y1 - px(16) - bh
            bx1 = tx + tw
            if rt:
                deck.coords(it["pr"], bx1, by + bh // 2)
                deck.itemconfigure(it["pr"], text=rt, fill=CARD_FG, state="normal")
                bx1 -= F_DESCB.measure(rt) + px(10)
            else:
                deck.itemconfigure(it["pr"], state="hidden")
            s._bar = (tx, by, bx1, bh)
            seg_set(it, "tr", tx, bx1, by, bh, mix_color(DK_FACE[0], CARD_FG, 0.12 if DK else 0.10))
            if frac is None:
                seg_hide(it, "f")
                pc_anim_start()
            else:
                if frac > 0:
                    seg_set(it, "f", tx, tx + max(bh, int((bx1 - tx) * min(1.0, frac))), by, bh, col)
                else:
                    seg_hide(it, "f")
                seg_hide(it, "g")
            if frac is None:
                pc_anim_step()

        def _need_h(s, w_):
            """Alto que necesita la tarjeta con ese ancho (título y descripción pueden bajar de renglón)."""
            pad = px(16)
            tw = max(px(80), w_ - 2 * pad - px(58) - (s._more_w if s._more_shown() else 0))
            def lines(txt, f_):
                n__ = 0
                for par in txt.split("\n"):
                    cur = ""
                    n__ += 1
                    for wd in par.split(" "):
                        t2 = (cur + " " + wd) if cur else wd
                        if f_.measure(t2) > tw and cur:
                            n__ += 1
                            cur = wd
                        else:
                            cur = t2
                return max(1, n__)
            th = lines(s._text, F_TITLE) * F_TITLE.metrics("linespace")
            dh = lines(s._desc, F_DESC) * F_DESC.metrics("linespace")
            hh = max(px(44) + 2 * pad, px(15) + th + px(3) + dh + px(20))
            if s._prog():
                hh = max(hh, px(15) + th + px(3) + 2 * F_DESC.metrics("linespace") + px(12) + max(4, px(6)) + px(16))
            return hh

        def invoke(s):
            if s._state == "normal" and s._cmd:
                return s._cmd()

        def configure(s, cnf=None, **kw):
            kw = dict(cnf or {}, **kw)
            for k_ in ("text", "state", "command"):
                if k_ in kw:
                    v_ = kw[k_]
                    if k_ == "text":
                        s._text = str(v_)
                    elif k_ == "state":
                        s._state = "disabled" if str(v_) == "disabled" else "normal"
                    else:
                        s._cmd = v_
            if s._state != "normal" and DECK["hover"] is s:
                DECK["hover"], DECK["zone"] = None, None
                deck.configure(cursor="")
            s._paint(DECK["zone"] if DECK["hover"] is s else None)
        config = configure

        def cget(s, key):
            return {"text": s._text, "state": s._state}.get(key, "")
        __getitem__ = cget

    def deck_hit(x, y):
        for c_ in cards:
            x0, y0, x1, y1 = c_._box
            if x0 <= x < x1 and y0 <= y < y1:
                if c_._cancel_shown() and x >= x1 - px(44):
                    return c_, "cancel"
                return c_, ("more" if c_._more_shown() and x >= x1 - c_._more_w else "main")
        return None, None

    def deck_hit2(x, y):
        for (x0, y0, x1, y1), kind, data in list(DECK.get("foot_hits", ())) + list(DECK.get("hits", ())):
            if x0 <= x < x1 and y0 <= y < y1:
                return kind, data, (x0, y0, x1, y1)
        return None, None, None

    HOVT = {"job": None}

    def deck_motion2(e):
        """Chips de la cabecera y filas de últimas partidas: color al pasar el mouse (y detalle en los de hardware)."""
        kind, data, box = deck_hit2(deck.canvasx(e.x), deck.canvasy(e.y)) if e is not None else (None, None, None)
        key = data[0] if kind == "chip" else ((kind, data[0]) if kind in ("row", "tile", "foot") else None)
        if key == HEAD["hover"]:
            return kind is not None
        was_foot = isinstance(HEAD["hover"], tuple) and HEAD["hover"][0] == "foot"
        HEAD["hover"] = key
        if kind == "foot" or was_foot:
            foot_draw()
        if HOVT["job"]:
            root.after_cancel(HOVT["job"])
            HOVT["job"] = None
        hw_tip_hide()
        if kind == "chip" and data[6] == "hw":
            col_ = data[7] if data[7] != "#2d3e55" else ("#1f6feb" if DK else "#2d5fa8")
            HOVT["job"] = root.after(250, lambda: hw_tip_show(HoverAnchor(box, data[0]), col_))
        hover_draw()
        return kind is not None

    def hover_draw():
        """Solo la capa del resaltado (chip o fila bajo el mouse): el resto del lienzo no se toca, así no titila."""
        deck.delete("hov")
        key = HEAD["hover"]
        if key is None:
            return
        for (x0, y0, x1, y1), kind, data in DECK.get("hits", ()):
            if kind == "chip" and data[0] == key:
                draw_chip(x0, y0, data, hover=True, tag="hov")
                return
            if kind == "tile" and key == ("tile", data[0]):
                im_, m_ = tile_hover_img(x1 - x0, y1 - y0, data[2])
                it = deck.create_image(x0 - m_, y0 - m_, anchor="nw", image=im_, tags=("hov",))
                try:
                    deck.tag_lower(it)
                    deck.tag_raise(it, data[1])
                except tk.TclError:
                    deck.delete(it)
                return
            if kind == "row" and key == ("row", data[0]):
                it = deck.create_image(x0 + px(4), y0 + px(4), anchor="nw", tags=("hov",), image=pill_img(
                    x1 - x0 - px(8), y1 - y0 - px(8), mix_color(DK_FACE[0], CARD_FG, 0.06),
                    mix_color(DK_FACE[0], CARD_FG, 0.06)))
                try:
                    deck.tag_lower(it)
                    deck.tag_raise(it, DECK["rowpanel"])
                except (tk.TclError, KeyError):
                    deck.delete(it)
                return

    def deck_motion(e=None):
        over2 = deck_motion2(e)
        c_, z_ = deck_hit(deck.canvasx(e.x), deck.canvasy(e.y)) if e is not None else (None, None)
        if over2 and c_ is None:
            clickable = HEAD["hover"] is not None and not (isinstance(HEAD["hover"], str) and any(
                ch[0] == HEAD["hover"] and ch[6] == "hw" for ch in chip_list()))
            set_cursor("hand2" if clickable else "")
        if c_ is not None and c_._state != "normal" and z_ != "cancel":
            c_, z_ = None, None
        if (c_, z_) == (DECK["hover"], DECK["zone"]):
            return
        old = DECK["hover"]
        DECK["hover"], DECK["zone"] = c_, z_
        if old is not None and old is not c_:
            old._paint(None)
        if c_ is not None:
            c_._paint(z_)
        if not over2:
            set_cursor("hand2" if c_ is not None else "")

    def set_cursor(cur):
        if DECK.get("cur") != cur:
            DECK["cur"] = cur
            deck.configure(cursor=cur)

    def deck_click(e):
        ex, ey = deck.canvasx(e.x), deck.canvasy(e.y)
        kind, data, _b = deck_hit2(ex, ey)
        if kind == "row":
            open_report(data[1])
            return
        if kind == "tile":
            data[3]()
            return
        if kind == "foot":
            data[1]()
            return
        if kind == "chip":
            if data[6] == "st" and data[7]:
                data[7]()
            elif data[6] == "ver":
                upd_corner_click()
            return
        c_, z_ = deck_hit(ex, ey)
        if z_ == "cancel":
            on_cancel_click()
            return
        if c_ is None or c_._state != "normal":
            return
        PGC["next"] = (c_, time.time() + (120 if z_ == "more" else 5))
        if z_ == "more":
            c_._more_fn(c_._more)
        else:
            c_.invoke()

    deck.bind("<Motion>", deck_motion)
    deck.bind("<Leave>", lambda e: deck_motion(None))
    deck.bind("<ButtonRelease-1>", deck_click)

    # ---- toda la parte de arriba es un solo lienzo: cabecera con chips, estado al instante, tarjetas y últimas
    # partidas, sobre las luces de fondo. Se redibuja al abrir, al cambiar el tamaño y cuando cambian los datos.
    F_H1 = tkfont.Font(root=root, family=base_font, size=19, weight="bold")
    F_SUB = tkfont.Font(root=root, family=base_font, size=8, weight="bold")
    F_CHIP = tkfont.Font(root=root, family=base_font, size=9, weight="bold")
    F_TLBL = tkfont.Font(root=root, family=base_font, size=8)
    F_TVAL = tkfont.Font(root=root, family=base_font, size=17, weight="bold")
    F_SEC = tkfont.Font(root=root, family=base_font, size=9, weight="bold")
    F_ROWB = tkfont.Font(root=root, family=base_font, size=10, weight="bold")
    F_ROW = tkfont.Font(root=root, family=base_font, size=9)
    F_PILL = tkfont.Font(root=root, family=base_font, size=8, weight="bold")
    UI_MUT = "#8b97ab" if DK else "#5f6673"
    PILL_FILL, PILL_LINE = (("#141b27", "#2a3850") if DK else ("#f3f5f8", "#c8cfd9"))
    HEAD = {"status": [], "ver": ("v" + VERSION, None), "hover": None, "tiles": {}, "tiles_t": 0.0}

    def pill_img(w, h, fill, line, alpha=1.0):
        return deck_img(("pill", w, h, fill, line, alpha), lambda: photo_rgba(*card_rgba(
            w, h, h // 2, 0, fill, fill, line, bw=max(1.0, px(1.0)) if line != fill else 0.0, face_a=alpha)))

    def panel_img(w, h):
        top, bot, line = DK_FACE
        return deck_img(("panel", w, h), lambda: photo_rgba(*card_rgba(
            w, h, px(14), 0, top, bot, line, face_a=0.82 if DK else 0.96, bw=max(1.0, px(1.0)))))

    def bar_img(w, h, col):
        return deck_img(("bar", w, h, col), lambda: photo_rgba(*card_rgba(w, h, h // 2, 0, col, col, col, bw=0.0)))

    def deck_bg(W, H=None):
        """Luces difusas de fondo: tres imágenes de tamaño fijo (cian arriba a la izquierda, violeta arriba a la
        derecha, rosa apoyada abajo) que se calculan una sola vez. Cambiar el tamaño de la ventana o abrir los
        detalles solo las corre de lugar: no se recalcula nada."""
        if not DECK["glow"]:
            z = 8
            # solo la parte que se ve de cada luz (la cian y la violeta asoman desde las esquinas, la rosa desde
            # abajo): la imagen ocupa un cuarto o la mitad de la elipse entera, mucha menos memoria
            ox, oy, vx, vy = px(40), px(50), px(30), px(10)
            specs = [(px(620), px(500), GLOWS[0], px(620) + ox, px(500) + oy, ox, oy, "nw"),
                     (px(640), px(500), GLOWS[1], px(640) + vx, px(500) + vy, px(640), vy, "ne"),
                     (px(780), px(430), GLOWS[2], 2 * px(780), px(430), px(780), px(430), "s")]
            for rx_, ry_, (col_, a_), gw, gh, cx_, cy_, anc in specs:
                w_, h_ = max(4, gw // z), max(4, gh // z)
                im_ = deck_img(("glowimg", rx_, ry_, col_, anc), lambda w_=w_, h_=h_, col_=col_, a_=a_, gw=gw, gh=gh,
                               cx_=cx_, cy_=cy_, rx_=rx_, ry_=ry_: photo_rgba(*deck_bg_rgba(
                                   w_, h_, [(cx_ / gw, cy_ / gh, rx_ / gw, ry_ / gh, col_, a_)], 1, (0, 0, 0, 0)),
                                   zoom=z))
                DECK["glow"].append(deck.create_image(0, 0, anchor=anc, image=im_, tags=("glow",)))
            deck.tag_lower("glow")
        for k_ in [k_ for k_ in DECK["imgs"] if k_[0] == "glowimg"]:
            DECK["use"][k_] = DECK["gen"]
        DECK["bg_w"] = W
        glow_place()

    def glow_place():
        """Cian y violeta en las esquinas de arriba; la rosa pegada al borde de abajo de lo que se ve."""
        if len(DECK["glow"]) > 2:
            try:
                W = DECK.get("bg_w") or deck.winfo_width()
                deck.coords(DECK["glow"][0], 0, 0)
                deck.coords(DECK["glow"][1], W, 0)
                deck.coords(DECK["glow"][2], W // 2, int(deck.canvasy(0)) + deck.winfo_height())
            except Exception:
                pass
        foot_draw()
        log_place()

    def log_place():
        """Recuadro de los detalles técnicos: encima de las tarjetas, arriba de los botones de abajo."""
        if "logw" not in DECK:
            return
        if not ST.get("details"):
            deck.itemconfigure(DECK["logw"], state="hidden")
            return
        try:
            vis_h = deck.winfo_height()
            W = DECK.get("bg_w") or deck.winfo_width()
            lh = int(max(px(150), min(px(340), vis_h * 0.42)))
            deck.coords(DECK["logw"], px(16), int(deck.canvasy(0)) + vis_h - px(58))
            deck.itemconfigure(DECK["logw"], width=max(px(200), W - 2 * px(16)), height=lh, state="normal")
        except Exception:
            pass

    # botones de abajo (opciones, reportar, detalles): dibujados sobre las luces, así la rosa llega hasta el borde
    FOOT = {"items": None}

    def foot_draw():
        deck.delete("foot")
        DECK["foot_hits"] = []
        its = FOOT["items"]
        if not its:
            return
        try:
            vb = int(deck.canvasy(0)) + deck.winfo_height()
        except Exception:
            return
        h_ = px(34)
        y_ = vb - px(12) - h_
        Wv = DECK.get("w") or deck.winfo_width()
        xl, xr = px(12), Wv - px(12)
        for side, text_fn, icon, fn in its:
            t_ = text_fn()
            w_ = px(14) + px(16) + px(8) + F_CHIP.measure(t_) + px(14)
            x_ = xl if side == "l" else xr - w_
            if side == "l":
                xl += w_ + px(8)
            else:
                xr -= w_ + px(8)
            hov = HEAD["hover"] == ("foot", t_)
            fill = mix_color(PILL_FILL, CARD_FG, 0.10) if hov else PILL_FILL
            line = mix_color(PILL_LINE, CARD_FG, 0.35) if hov else PILL_LINE
            deck.create_image(x_, y_, anchor="nw", tags=("foot",), image=pill_img(w_, h_, fill, line, 0.85))
            deck.create_image(x_ + px(14) + px(8), y_ + h_ // 2, image=I(icon, 16, CARD_FG if hov else UI_MUT),
                              tags=("foot",))
            deck.create_text(x_ + px(14) + px(16) + px(8), y_ + h_ // 2, anchor="w", text=t_, font=F_CHIP,
                             fill=CARD_FG, tags=("foot",))
            DECK["foot_hits"].append(((x_, y_, x_ + w_, y_ + h_), "foot", (t_, fn)))
        deck.tag_raise("foot")

    def foot_set(items):
        FOOT["items"] = items
        foot_draw()

    class HoverAnchor:
        """Lo que necesita la tarjetita de detalle (o un menú) para ubicarse debajo de algo dibujado en el lienzo."""

        def __init__(s, box, text=""):
            s.box, s.text = box, text

        def winfo_rootx(s):
            return deck.winfo_rootx() + s.box[0]

        def winfo_rooty(s):
            return deck.winfo_rooty() + s.box[1] - int(deck.canvasy(0))

        def winfo_width(s):
            return s.box[2] - s.box[0]

        def winfo_height(s):
            return s.box[3] - s.box[1]

        def winfo_screenwidth(s):
            return deck.winfo_screenwidth()

        def winfo_screenheight(s):
            return deck.winfo_screenheight()

        def winfo_exists(s):
            return deck.winfo_exists()

        def cget(s, key):
            return s.text if key == "text" else ""

    class VerProxy:
        """La versión (arriba a la derecha) es también el botón de actualizar: guarda texto y color y redibuja."""

        def configure(s, text=None, fg=None, **_kw):
            t0, f0 = HEAD["ver"]
            HEAD["ver"] = (t0 if text is None else text, f0 if fg is None else fg)
            deck_render()
        config = configure

        def bind(s, *a, **k):
            pass

        def grid(s, *a, **k):
            pass

    def chip_list():
        """[(texto, ícono, color del ícono, relleno, borde, color del texto, tipo, dato)] de la cabecera."""
        out = []
        for t_, c_ in HW_BADGES:
            out.append((t_, hw_icon(t_), UI_MUT, PILL_FILL, PILL_LINE, CARD_FG, "hw", c_))
        for t_, k_, ic_, cmd_ in HEAD["status"]:
            bg_, fg_, ln_, icc_ = CHIP[k_]
            if k_ != "warn":
                bg_, ln_, fg_ = PILL_FILL, PILL_LINE, CARD_FG
                if not DK:
                    icc_ = {"ok": "#1f9d55", "info": "#6b4fd8"}.get(k_, icc_)
            out.append((t_, ic_, icc_, bg_, ln_, fg_, "st", cmd_))
        vt, vf = HEAD["ver"]
        if not DK or not vf:
            vf = (ICO if DK else UI_ACCENT) if vt.startswith(("Actualizar", "Instalando")) else UI_MUT
        out.append((vt, None, None, PILL_FILL, PILL_LINE, vf, "ver", None))
        return out

    def draw_chip(x, y, ch, hover=False, tag="dyn"):
        t_, ic_, icc_, fill, line, fg_, kind, data = ch
        h_ = px(28)
        isz = (px(17) if ic_.startswith("gpu-") else px(13)) if ic_ else 0
        w_ = px(12) + (isz + px(6) if ic_ else 0) + F_CHIP.measure(t_) + px(12)
        if hover and kind == "hw":
            col_ = data if data != "#2d3e55" else ("#1f6feb" if DK else "#2d5fa8")
            fill, line, fg_, icc_ = col_, mix_color(col_, "#ffffff", 0.35), "#ffffff", "#ffffff"
        elif hover:
            line = mix_color(line, CARD_FG, 0.35)
        deck.create_image(x, y, anchor="nw", image=pill_img(w_, h_, fill, line), tags=(tag,))
        tx = x + px(12)
        if ic_:
            deck.create_image(tx + isz // 2, y + h_ // 2, image=I(ic_, 17 if ic_.startswith("gpu-") else 13, icc_),
                              tags=(tag,))
            tx += isz + px(6)
        deck.create_text(tx, y + h_ // 2, anchor="w", text=t_, font=F_CHIP, fill=fg_, tags=(tag,))
        return w_, h_

    def chip_w(ch):
        isz = (px(17) if ch[1].startswith("gpu-") else px(13)) if ch[1] else 0
        return px(12) + (isz + px(6) if ch[1] else 0) + F_CHIP.measure(ch[0]) + px(12)

    def tiles_data():
        """Estado al instante para la fila de arriba (lecturas instantáneas de Windows; nada corre de fondo)."""
        d_ = {}
        try:
            q_ = pcm_collect_quick()
        except Exception:
            q_ = {}
        ram = q_.get("ram")
        if ram and ram.get("total_mb"):
            pc_ = 100.0 * ram["used_mb"] / ram["total_mb"]
            lv_ = "bad" if pc_ >= 90 else ("warn" if pc_ >= 80 else "ok")
            d_["ram"] = ("%.0f %%" % pc_, "%.1f de %.1f GB" % (ram["used_mb"] / 1024.0, ram["total_mb"] / 1024.0),
                         pc_ / 100.0, LVL_COL_MAIN[lv_], {"ok": "Bien", "warn": "Alta", "bad": "Muy alta"}[lv_])
        c_ = q_.get("c")
        if c_ and c_.get("total_gb"):
            fr_ = c_["free_gb"] / c_["total_gb"]
            lv_ = disk_level(c_["free_gb"], c_["total_gb"])
            d_["c"] = ("%.0f GB" % c_["free_gb"], "%.0f %% libre de %.0f GB" % (fr_ * 100, c_["total_gb"]),
                       1.0 - fr_, LVL_COL_MAIN[lv_], DISK_WORD[lv_])
            d_["c_letter"] = c_.get("letter") or "C:"
        try:
            nl = NET.get("last")
        except Exception:
            nl = None
        if nl and nl.get("phases", {}).get("idle", {}).get("med") is not None:
            word, lvl, _t = nl["grade"]
            ms_ = nl["phases"]["idle"]["med"]
            d_["net"] = ("%.0f ms" % ms_, "ping a internet", max(0.08, 1.0 - min(1.0, ms_ / 120.0)),
                         LVL_COL_MAIN.get({"ok": "ok", "warn": "warn", "bad": "bad"}.get(lvl, "warn")),
                         NET_SHORT.get(word, word))
        rows = LAST.get("rows") or []
        if rows:
            r0 = rows[0]
            gp_ = r0.get("grade_pill") or ""
            d_["game"] = (r0["name"], r0["fps_big"], r0["grade_col"], gp_.split("·", 1)[-1].strip(),
                          (r0.get("meta") or "").split(" · ")[0])
        return d_

    def tiles_refresh(force=False):
        now_ = time.time()
        if not force and now_ - HEAD["tiles_t"] < 3:
            return
        HEAD["tiles_t"] = now_
        HEAD["tiles"] = tiles_data()
        deck_render()

    def tile_img(w, h, col):
        def make():
            top, bot, line = DK_FACE
            top = mix_color(top, col, 0.05 if DK else 0.03)
            return photo_rgba(*card_rgba(w, h, px(14), 0, top, bot, mix_color(line, col, 0.25), line=col,
                                         line_h=max(2, px(3)), face_a=0.82 if DK else 0.96,
                                         bw=max(1.0, px(1.0))))
        return deck_img(("tile", w, h, col), make)

    def draw_tile(x, y, w_, h_, label, val, sub, frac, col, word="", icon=None):
        """Cuadro de estado: línea de color arriba y ícono según cómo está (como en el panel chico)."""
        acc = col or (ICO if DK else UI_ACCENT)
        base_ = deck.create_image(x, y, anchor="nw", image=tile_img(w_, h_, col or (PILL_LINE if DK else "#d5dae2")),
                                  tags=("dyn",))
        p_ = px(16)
        if icon and F_ROWB.measure(val) > w_ - 2 * p_ - px(42):
            icon = None                                   # texto largo en un cuadro angosto: primero el texto
        if icon:
            isz = px(34)
            deck.create_image(x + w_ - p_ - isz, y + px(14), anchor="nw", tags=("dyn",), image=deck_img(
                ("tibox", isz, acc), lambda: photo_rgba(*card_rgba(isz, isz, px(10), 0, *(
                    [mix_color(DK_FACE[0], acc, 0.20 if DK else 0.13)] * 3), bw=0.0))))
            deck.create_image(x + w_ - p_ - isz // 2, y + px(14) + isz // 2, image=I(icon, 18, acc), tags=("dyn",))
        deck.create_text(x + p_, y + px(14), anchor="nw", text=label.upper(), font=F_TLBL, fill=UI_MUT, tags=("dyn",))
        room = w_ - 2 * p_ - (px(42) if icon else 0)
        vfont = F_TVAL if F_TVAL.measure(val) <= room else F_ROWB
        while vfont.measure(val) > room and len(val) > 4:
            val = val[:-2].rstrip() + "…"
        deck.create_text(x + p_, y + px(28), anchor="nw", text=val, font=vfont, fill=CARD_FG, tags=("dyn",))
        sy = y + px(28) + F_TVAL.metrics("linespace")
        sx = x + p_
        if word and col:
            wt = "● " + word
            deck.create_text(sx, sy, anchor="nw", text=wt, font=F_PILL, fill=col, tags=("dyn",))
            sx += F_PILL.measure(wt) + px(8)
        if sub:
            deck.create_text(sx, sy, anchor="nw", text=sub, font=F_TLBL, fill=UI_MUT, tags=("dyn",))
        return base_

    def tile_hover_img(w, h, col):
        m_ = px(12)
        def make():
            top, bot, line = DK_FACE
            top = mix_color(top, col, 0.10 if DK else 0.06)
            return photo_rgba(*card_rgba(w, h, px(14), m_, top, bot, col, line=col, line_h=max(2, px(3)), glow=col,
                                         glow_a=0.45 if DK else 0.30, face_a=0.86 if DK else 0.96,
                                         bw=max(1.0, px(1.2))))
        return deck_img(("tileh", w, h, col), make), m_

    def card_go(name):
        for c_ in cards:
            if c_._base_text == name and c_._state == "normal":
                PGC["next"] = (c_, time.time() + 5)
                c_.invoke()
                return
        if frac is not None:
            bw_, bh_ = w_ - 2 * p_, max(4, px(6))
            deck.create_image(x + p_, y + h_ - px(14), anchor="nw", image=bar_img(bw_, bh_, PILL_LINE if DK else
                                                                                   "#e3e7ee"), tags=("dyn",))
            fw_ = max(bh_, int(bw_ * min(1.0, max(0.0, frac))))
            deck.create_image(x + p_, y + h_ - px(14), anchor="nw", image=bar_img(fw_, bh_, col), tags=("dyn",))

    DECK["hits"] = []
    DECK["res"] = False

    def deck_render(width=None):
        """Dibuja todo el lienzo de arriba a abajo. Las imágenes ya hechas se reutilizan."""
        try:
            W = int(width or deck.winfo_width())
        except Exception:
            return
        if W < 100:
            W = root.winfo_width() if root.winfo_width() > 1 else px(1000)
        DECK["w"] = W
        DECK["gen"] += 1
        X0 = px(16)                                   # margen a los costados (las luces llegan hasta el borde)
        W_full, W = W, W - 2 * X0
        # medidas de lo que va embebido ANTES de borrar: update_idletasks redibuja la pantalla, y si se llama con
        # el lienzo a medio armar se ve un parpadeo (pasaba al activar el modo juego o probar la red)
        try:
            alerts_fr.update_idletasks()
            ah = alerts_fr.winfo_reqheight() if any(w__.winfo_manager() for w__ in alerts_fr.winfo_children()) else 0
        except Exception:
            ah = 0
        rh_ = res_fr.winfo_reqheight() if DECK["res"] else 0
        deck.delete("dyn")
        deck.delete("hov")
        hits = []
        y = px(14)
        # cabecera: logo, título, subtítulo y chips (a la derecha si entran; si no, abajo)
        lg = LOGO.get("i96" if UI_SCALE >= 1.5 else "i48")
        L = px(52)
        if lg:
            deck.create_image(0, y + L // 2, anchor="w", image=lg, tags=("dyn",))
        tx = (lg.width() if lg else 0) + px(14)
        deck.create_text(tx, y + px(2), anchor="nw", text="Diagnóstico", font=F_H1, fill=CARD_FG, tags=("dyn",))
        sub_ = "PC · JUEGOS — RENDIMIENTO · ESTABILIDAD · SENSORES"
        deck.create_text(tx, y + px(2) + F_H1.metrics("linespace") + px(1), anchor="nw", text=sub_, font=F_SUB,
                         fill=ICO, tags=("dyn",))
        title_w = tx + max(F_H1.measure("Diagnóstico"), F_SUB.measure(sub_)) + px(24)
        chips = chip_list()
        gap = px(8)
        total = sum(chip_w(c_) for c_ in chips) + gap * (len(chips) - 1)
        ch_h = px(28)
        if title_w + total <= W:
            cx, cy = W - total, y + (L - ch_h) // 2
            y_after = y + L
        else:
            cx, cy = 0, y + L + px(10)
            y_after = cy + ch_h
            for i_, c_ in enumerate(chips):              # si tampoco entran en una línea, siguen abajo
                pass
        for c_ in chips:
            cw_ = chip_w(c_)
            if cx + cw_ > W and cx > 0:
                cx, cy = 0, cy + ch_h + px(6)
                y_after = cy + ch_h
            draw_chip(cx, cy, c_)
            hits.append(((cx, cy, cx + cw_, cy + ch_h), "chip", c_))
            cx += cw_ + gap
        y = y_after + px(10)
        # mensaje de estado ("Listo para usar", "Probando la red...")
        DECK["msg"] = deck.create_text(px(2), y, anchor="nw", text=msg_var.get(), font=F_ROW, fill=UI_MUT,
                                       width=W - px(4), tags=("dyn",))
        y += F_ROW.metrics("linespace") + px(10)
        # avisos (administrador, monitor, driver): van en su recuadro, solo si hay
        if "alerts" not in DECK:
            DECK["alerts"] = deck.create_window(0, 0, anchor="nw", window=alerts_fr)
        if ah > 2:
            deck.coords(DECK["alerts"], X0, y)
            deck.itemconfigure(DECK["alerts"], width=W, height=ah, state="normal")
            y += ah + px(8)
        else:
            deck.itemconfigure(DECK["alerts"], state="hidden")
        # estado al instante
        T = HEAD["tiles"]
        tl = [("RAM en uso",) + (T["ram"] if "ram" in T else ("—", "", None, None, "")) + ("stack-2",),
              ("Libre en %s" % T.get("c_letter", "C:"),) + (T["c"] if "c" in T else ("—", "", None, None, "")) +
              ("database",),
              ("Red",) + (T["net"] if "net" in T else ("—", "tocá Probar la red", None, None, "")) + ("wifi",)]
        g_ = T.get("game")
        tl.append(("Último juego", ("%s · %s" % (g_[0], g_[1])) if g_ else "—", g_[4] if g_ else "medí un juego",
                   None, g_[2] if g_ else None, g_[3] if g_ else "", "device-gamepad-2"))
        cols_t = 4 if W >= px(760) else 2
        tg = px(12)
        tw_ = (W - tg * (cols_t - 1)) // cols_t
        th_ = px(98)
        acts = [lambda: card_go("PC Manager"), lambda: card_go("PC Manager"), lambda: card_go("Probar la red"),
                (lambda d_=(LAST.get("rows") or [{}])[0].get("dir"): open_report(d_)) if (
                    LAST.get("rows") and LAST["rows"][0].get("has_rep")) else None]
        for i_, (lb_, v_, sb_, fr_, co_, wd_, ic_) in enumerate(tl):
            x_ = (i_ % cols_t) * (tw_ + tg)
            y_ = y + (i_ // cols_t) * (th_ + tg)
            base_ = draw_tile(x_, y_, tw_, th_, lb_, v_, sb_, fr_, co_, wd_, ic_)
            if acts[i_]:
                hits.append(((x_, y_, x_ + tw_, y_ + th_), "tile", (i_, base_, co_ or (ICO if DK else UI_ACCENT),
                                                                     acts[i_])))
        y += ((len(tl) + cols_t - 1) // cols_t) * (th_ + tg) + px(4)
        # tarjetas de acción (3 por fila, 2 o 1 si la ventana es angosta)
        n_ = len(cards)
        cols = 3 if W >= px(640) else (2 if W >= px(420) else 1)
        gap_c = px(14)
        cw = (W - gap_c * (cols - 1)) // cols
        for r0 in range(0, n_, cols):
            row_ = cards[r0:r0 + cols]
            rh = max(c_._need_h(cw) for c_ in row_)
            for j, c_ in enumerate(row_):
                x_ = X0 + j * (cw + gap_c)
                c_._box = (x_, y, x_ + cw, y + rh)
                try:
                    c_._paint(DECK["zone"] if DECK["hover"] is c_ else None)
                except Exception:                     # una tarjeta con problema no rompe el resto de la ventana
                    log_event("WARN", "No se pudo dibujar la tarjeta " + c_._base_text, sys.exc_info())
            y += rh + gap_c
        y += px(4)
        # resultado del último informe (tarjeta con el veredicto)
        if "resw" not in DECK:
            DECK["resw"] = deck.create_window(0, 0, anchor="nw", window=res_fr)
        if DECK["res"]:
            deck.coords(DECK["resw"], X0, y)
            deck.itemconfigure(DECK["resw"], width=W, height=rh_, state="normal")
            y += rh_ + px(14)
        else:
            deck.itemconfigure(DECK["resw"], state="hidden")
        # últimas partidas
        deck.create_text(px(2), y, anchor="nw", text="ÚLTIMAS PARTIDAS", font=F_SEC, fill=UI_MUT, tags=("dyn",))
        y += F_SEC.metrics("linespace") + px(8)
        rows = LAST.get("rows")
        if not rows:
            ph = px(56)
            deck.create_image(0, y, anchor="nw", image=panel_img(W, ph), tags=("dyn",))
            deck.create_text(px(16), y + ph // 2, anchor="w", font=F_ROW, fill=UI_MUT, width=W - px(32), tags=("dyn",),
                             text="Todavía no mediste ningún juego. Tocá 'Medir un juego', jugá unos 10 minutos y "
                                  "volvé a tocarlo: acá vas a ver cada partida.")
            y += ph + px(8)
        else:
            rh = px(50)
            ph = rh * len(rows)
            DECK["rowpanel"] = deck.create_image(0, y, anchor="nw", image=panel_img(W, ph), tags=("dyn",))
            for i_, r_ in enumerate(rows):
                ry = y + i_ * rh
                if i_:
                    deck.create_line(px(14), ry, W - px(14), ry, fill=DK_FACE[2], tags=("dyn",))
                cy_ = ry + rh // 2
                deck.create_image(px(16) + px(16), cy_, image=r_["icon"], tags=("dyn",))
                nx = px(60)
                deck.create_text(nx, cy_, anchor="w", text=r_["name"], font=F_ROWB, fill=CARD_FG, tags=("dyn",))
                deck.create_text(nx + F_ROWB.measure(r_["name"]) + px(12), cy_, anchor="w", text=r_["meta"],
                                 font=F_ROW, fill=UI_MUT, tags=("dyn",))
                rx = W - px(16)
                if r_["has_rep"]:
                    deck.create_image(rx - px(7), cy_, image=I("chevron-right", 14, UI_MUT), tags=("dyn",))
                rx -= px(24)
                gt_ = r_["grade_pill"]
                gw_ = F_PILL.measure(gt_) + px(20)
                gcol = r_["grade_col"]
                deck.create_image(rx - gw_, cy_ - px(12), anchor="nw", tags=("dyn",), image=pill_img(
                    gw_, px(24), mix_color(DK_FACE[0], gcol, 0.20 if DK else 0.14),
                    mix_color(DK_FACE[0], gcol, 0.20 if DK else 0.14)))
                deck.create_text(rx - gw_ // 2, cy_, text=gt_, font=F_PILL, fill=gcol, tags=("dyn",))
                rx -= gw_ + px(12)
                if r_["fps_small"]:
                    deck.create_text(rx, cy_, anchor="e", text=r_["fps_small"], font=F_ROW, fill=UI_MUT, tags=("dyn",))
                    rx -= F_ROW.measure(r_["fps_small"]) + px(12)
                if r_["gm"]:
                    gmt = "modo juego"
                    mw_ = F_PILL.measure(gmt) + px(34)
                    deck.create_image(rx - mw_, cy_ - px(12), anchor="nw", tags=("dyn",),
                                      image=pill_img(mw_, px(24), PILL_GM[0], PILL_GM[0]))
                    deck.create_image(rx - mw_ + px(15), cy_, image=I("device-gamepad-2", 12, PILL_GM[1]), tags=("dyn",))
                    deck.create_text(rx - mw_ + px(25), cy_, anchor="w", text=gmt, font=F_PILL, fill=PILL_GM[1],
                                     tags=("dyn",))
                if r_["has_rep"]:
                    hits.append(((0, ry, W, ry + rh), "row", (i_, r_["dir"])))
            y += ph + px(8)
        for nt_ in (LAST.get("note_gm"), LAST.get("note_steam")):
            if nt_:
                deck.create_image(px(9), y + px(8), image=I("device-gamepad-2", 13, UI_MUT), tags=("dyn",))
                deck.create_text(px(22), y, anchor="nw", text=nt_, font=F_ROW, fill=UI_MUT, width=W - px(30),
                                 tags=("dyn",))
                y += F_ROW.metrics("linespace") * (1 + F_ROW.measure(nt_) // max(1, W - px(30))) + px(4)
        H = y + px(16) + px(52)                         # lugar para los botones de abajo
        DECK["Hc"] = H
        deck.move("dyn", X0, 0)
        hits = [((b_[0] + X0, b_[1], b_[2] + X0, b_[3]), k_, d_) for b_, k_, d_ in hits]
        want_h = H
        if int(deck.cget("height")) != want_h:          # cambiar el alto reacomoda la ventana: solo si hace falta
            deck.configure(height=want_h)
        try:
            vis_ = max(H, deck.winfo_height())
        except Exception:
            vis_ = H
        sr_ = "0 0 %d %d" % (W_full, vis_)
        if deck.cget("scrollregion") != sr_:
            deck.configure(scrollregion=(0, 0, W_full, vis_))
        DECK["hits"] = hits
        DECK["H"] = H
        hover_draw()
        try:
            ch_ = max(H, deck.winfo_height())
        except Exception:
            ch_ = H
        deck_bg(W_full, ch_)
        deck_img_trim()

    DECK_RS = {"job": None, "size": None}

    def deck_on_configure(e):
        # el lienzo crece hacia abajo (luces hasta el fondo): solo se rehace el fondo, y una vez al terminar
        sz_ = (e.width, e.height)
        if sz_ == DECK_RS["size"]:
            return
        DECK_RS["size"] = sz_
        if DECK_RS["job"]:
            deck.after_cancel(DECK_RS["job"])
        glow_place()                                      # el alto solo corre la luz rosa (instantáneo)
        DECK_RS["job"] = deck.after(80, lambda: (DECK_RS.update(job=None), deck_bg(DECK["w"] or e.width)))
    deck.bind("<Configure>", deck_on_configure, add="+")

    def deck_wheel(e):
        """Si la ventana es chica y no entra todo, la rueda del mouse baja y sube."""
        try:
            if DECK.get("H", 0) <= deck.winfo_height() + 2:
                return
            step = -1 if (getattr(e, "num", 0) == 4 or getattr(e, "delta", 0) > 0) else 1
            deck.yview_scroll(step * 3, "units")
            glow_place()
        except Exception:
            pass
    deck.configure(yscrollincrement=px(20))
    for ev_ in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
        deck.bind(ev_, deck_wheel, add="+")

    def deck_layout(width):
        deck_render(width + px(24))           # el lienzo ocupa todo el ancho de la ventana

    ver_lbl = VerProxy()

    def _msg_changed(*_a):
        try:
            if DECK.get("msg"):
                deck.itemconfigure(DECK["msg"], text=msg_var.get())
        except Exception:
            pass
    msg_var.trace_add("write", _msg_changed)
    # el estado al instante (RAM, disco) se relee al volver a la ventana, como mucho cada 3 s; nada corre de fondo
    root.bind("<FocusIn>", lambda e: tiles_refresh() if e.widget is root else None, add="+")

    def card(text, desc, cmd, more=None):
        c_ = ActionCard(text, desc, cmd, card_colors[len(cards) % len(card_colors)], more=more)
        cards.append(c_)
        return c_

    prog_fr = ttk.Frame(root, padding=(px(12), px(4), px(12), px(4)))
    prog_fr.columnconfigure(0, weight=1)
    prog_title = tk.StringVar(value="")
    prog_lbl = ttk.Label(prog_fr, textvariable=prog_title, font=(base_font, 10, "bold"), compound="left")
    prog_lbl.grid(row=0, column=0, sticky="w")
    btn_cancel = ttk.Button(prog_fr, text="Cancelar")
    btn_cancel.grid(row=0, column=1, rowspan=2, sticky="e", padx=(px(8), px(0)))
    pbar = ttk.Progressbar(prog_fr, orient="horizontal", mode="indeterminate", maximum=100)
    pbar.grid(row=1, column=0, sticky="ew", pady=(px(3), px(2)))
    lbl_live = ttk.Label(prog_fr, textvariable=live_var, anchor="w", style="Desc.TLabel")
    lbl_live.grid(row=2, column=0, columnspan=2, sticky="ew")
    PG = {"det": False, "hide": None, "cancel": None, "running": False}

    def fit_txt(t_, f_, w_):
        t_ = (t_ or "").replace("\n", " ")
        if f_.measure(t_) <= w_:
            return t_
        while len(t_) > 3 and f_.measure(t_ + "…") > w_:
            t_ = t_[:-1]
        return t_.rstrip() + "…"

    def seg_set(it, n_, xa, xb, y_, h_, col):
        """Barra redondeada: un rectángulo y dos puntas (imágenes chicas con borde suave), sin imagen por ancho."""
        r_ = h_ // 2
        xb = max(xb, xa + h_)
        cap = deck_img(("cap", h_, col), lambda: photo_rgba(*card_rgba(h_, h_, r_, 0, col, col, col, bw=0.0)))
        deck.coords(it[n_ + "0"], xa, y_)
        deck.coords(it[n_ + "2"], xb - h_, y_)
        deck.itemconfigure(it[n_ + "0"], image=cap, state="normal")
        deck.itemconfigure(it[n_ + "2"], image=cap, state="normal")
        deck.coords(it[n_ + "1"], xa + r_, y_, xb - r_, y_ + h_)
        deck.itemconfigure(it[n_ + "1"], fill=col, state="normal" if xb - xa > h_ else "hidden")

    def seg_hide(it, n_):
        for k_ in ("0", "1", "2"):
            if n_ + k_ in it:
                deck.itemconfigure(it[n_ + k_], state="hidden")
                if k_ != "1":
                    deck.itemconfigure(it[n_ + k_], image="")

    def pc_anim_start():
        if PGC["anim"] is None:
            PGC["anim"] = root.after(40, pc_anim_tick)

    def pc_anim_tick():
        PGC["anim"] = None
        c_ = PGC["card"]
        if c_ is None or not PG["running"] or PG["det"] or PGC["done"]:
            return
        if root.state() == "iconic":
            PGC["anim"] = root.after(500, pc_anim_tick)        # minimizada: casi nada
            return
        pc_anim_step()
        PGC["anim"] = root.after(40, pc_anim_tick)

    def pc_anim_step():
        """Sin porcentaje: un tramo brillante que va y viene suave por la barra (solo mueve 3 objetos)."""
        c_ = PGC["card"]
        if c_ is None or not hasattr(c_, "_bar") or "g0" not in c_._items:
            return
        xa, y_, xb, h_ = c_._bar
        sw = max(h_ * 3, int((xb - xa) * 0.28))
        u = (time.time() * 0.55) % 2.0
        u = u if u < 1.0 else 2.0 - u
        u = u * u * (3 - 2 * u)
        x_ = xa + int((xb - xa - sw) * u)
        seg_set(c_._items, "g", x_, x_ + sw, y_, h_, c_._color)

    def pc_pick(title):
        """Qué tarjeta muestra la tarea: la que tocaste; si no, la que corresponde por el nombre."""
        nx = PGC.get("next")
        PGC["next"] = None
        if nx and nx[1] >= time.time():
            return nx[0]
        tl = (title or "").lower()
        if tl.startswith("preparando"):
            return None
        for keys, name in ((("partida", "juego", "sensores"), "Medir un juego"),
                           (("red", "estabilidad", "dns"), "Probar la red"),
                           (("memoria",), "Test de memoria RAM"),
                           (("revisando", "chequeo"), "Chequeo de la PC"),
                           (("informe",), "Ver resultados")):
            if any(k_ in tl for k_ in keys):
                for c_ in cards:
                    if c_._base_text == name:
                        return c_
        return None

    def pc_set_card(c_):
        old = PGC["card"]
        PGC["card"] = c_
        if old is not c_ or c_ is not None:
            deck_render()                         # el alto de la tarjeta cambia: una sola vez al empezar/terminar

    def pc_text(*_a):
        c_ = PGC["card"]
        if c_ is not None and not PGC["done"]:
            c_._paint(DECK["zone"] if DECK["hover"] is c_ else None)
        elif c_ is None and PG["running"]:
            msg_var.set(prog_title.get())

    def pc_end_view():
        PGC["hide"] = None
        if not PG["running"]:
            PGC["done"] = None
            pc_set_card(None)

    def prog_show(title, det=False, cancel=None, detail=""):
        if PG["hide"]:
            root.after_cancel(PG["hide"])
            PG["hide"] = None
        if PGC["hide"]:
            root.after_cancel(PGC["hide"])
            PGC["hide"] = None
        PGC["done"] = None
        PGC["pct"] = 0.0
        prog_title.set(title)
        prog_lbl.configure(image="")
        live_var.set(detail)
        PG["running"] = True
        _mode(det)
        if det:
            anim_pbar(pbar, 0, 0)
        PG["cancel"] = cancel
        pc_set_card(pc_pick(title))
        _cancelable(cancel)

    def _mode(det):
        """det=True: barra con porcentaje real. det=False: indicador de 'trabajando' (sin porcentaje)."""
        pbar.configure(mode="determinate", value=0)
        PG["det"] = det

    def _cancelable(cancel):
        PG["cancel"] = cancel
        c_ = PGC["card"]
        if c_ is not None:
            c_._paint(DECK["zone"] if DECK["hover"] is c_ else None)

    def prog_set(pct=None, title=None, detail=None, det=None):
        if not PG["running"]:
            return
        if det is not None and det != PG["det"]:
            _mode(det)
        if pct is not None and PG["det"]:
            PGC["pct"] = max(0.0, min(100.0, pct))
            pbar.configure(value=PGC["pct"])
        if title is not None and title != prog_title.get():
            prog_title.set(title)
        if detail is not None and detail != live_var.get():
            live_var.set(detail)
        if pct is not None and title is None and detail is None:
            pc_text()

    def prog_done(status, msg, detail=""):
        PG["running"] = False
        pbar.configure(mode="determinate", value=100 if status == "ok" else 0)
        PG["det"] = True
        PG["cancel"] = None
        PGC["done"] = (status, msg, detail)
        prog_title.set(msg)
        live_var.set(detail)
        c_ = PGC["card"]
        if c_ is None:
            return
        deck_render()                                         # sin la cruz de cancelar: vuelve a acomodar
        if PGC["hide"]:
            root.after_cancel(PGC["hide"])
        PGC["hide"] = root.after(8000 if status == "ok" else 15000, pc_end_view)

    def on_cancel_click():
        c = PG["cancel"]
        if c:
            live_var.set("Cancelando...")
            c()
    root._prog = (prog_show, prog_set, prog_done)
    prog_title.trace_add("write", pc_text)
    live_var.trace_add("write", pc_text)
    btn_cancel.configure(command=on_cancel_click)

    def P(**kw):
        """Desde un hilo: pedir un cambio en el panel de progreso (lo aplica el hilo de la interfaz)."""
        q.put(("prog", kw))

    # "Últimas partidas": una fila por medición (juego, cuándo, FPS, cómo anduvo, si tenía el modo juego);
    # se arma al abrir y al terminar cada medición (lee los resumen.json, que son chicos)
    last_fr = ttk.Frame(root, padding=(px(12), px(6), px(12), px(2)))
    last_fr.columnconfigure(0, weight=1)
    res_fr = tk.Frame(root, bg=CARD_BG, highlightthickness=1, highlightbackground=CARD_LINE)   # último informe (va en el lienzo)

    def res_hide():
        DECK["res"] = False
        deck_render()
    ttk.Label(last_fr, text="Últimas partidas", font=(base_font, 11, "bold")).grid(row=1, column=0, sticky="w",
                                                                                    padx=px(2), pady=(0, px(4)))
    steam_lbl = ttk.Label(last_fr, text="", style="Desc.TLabel", compound="left")   # último juego según Steam

    def main_steam_line():
        try:
            sd_, sm0_ = latest_session()
            top = steam_top_newer(sd_, sm0_)
        except Exception:
            top = None
        if not top:
            if LAST.get("note_steam"):
                LAST["note_steam"] = None
                deck_render()
            return
        hrs_ = (" · %s en total en Steam" % (human_dur(top["mins"] * 60) if top.get("mins") else "sin horas")
                if top.get("src") == "steam" else "")
        LAST["note_steam"] = "%s: %s%s (%s)" % (
            "Jugando ahora" if top.get("running") else "Último juego abierto " + ago_text(top["last"]),
            steam_name(top), hrs_, "sin medir" if top.get("running") else "esa partida no se midió")
        deck_render()
    last_list = tk.Frame(last_fr, bg=CARD_BG)      # (la lista se dibuja en el lienzo de arriba)
    last_desc = ttk.Label(last_fr, style="Desc.TLabel", justify="left", compound="left", wraplength=px(600))
    LAST = {"imgs": [], "dir": None}
    GRADE_KIND = {"#1f9d55": "ok", "#d03b3b": "bad"}
    PILL_GM = ("#2a1846", "#c79bff") if DK else ("#ece6fe", "#5b3fd0")

    def open_report(d):
        p_ = os.path.join(d or "", "informe.html")
        if os.path.isfile(p_):
            S["last_html"] = p_
            on_open_html()

    def game_icon(sessions):
        """{juego: PhotoImage} con el ícono de cada juego (sacado del .exe la primera vez que se midió)."""
        out, found = {}, {}
        for d, sm in sessions:
            g = sm["game"]
            if g not in found and os.path.isfile(os.path.join(d, "icono.png")):
                found[g] = os.path.join(d, "icono.png")
        missing = {sm["game"] for d, sm in sessions} - set(found)
        if missing and session_root():
            try:
                for n in sorted(os.listdir(session_root()), reverse=True)[:200]:
                    for g in list(missing):
                        if n.lower().endswith("_" + _safe(g).lower()):
                            c_ = os.path.join(session_root(), n, "icono.png")
                            if os.path.isfile(c_):
                                found[g] = c_
                                missing.discard(g)
                    if not missing:
                        break
            except Exception:
                pass
        for g, pth in found.items():
            try:
                img = tk.PhotoImage(file=pth)
                if img.width() >= 32 and UI_SCALE < 1.5:
                    img = img.subsample(max(1, img.width() // 24))
                elif UI_SCALE >= 1.5 and img.width() <= 32:
                    img = img.zoom(max(1, int(round(UI_SCALE * 0.75))))
                out[g] = img
            except Exception:
                log_event("WARN", "No se pudo mostrar el ícono del juego", sys.exc_info(), context=pth)
        return out

    def refresh_last():
        """Últimas partidas: una fila por juego (cuándo, FPS, cómo anduvo, si tenía el modo juego). Arma los datos y
        los dibuja en el lienzo de arriba."""
        try:
            all_ = recent_sessions(40, scan=150)
            byg = sessions_by_game(all_)
            ss = [(d, sm) for d, sm, n, prev in byg[:5]]
            info = {d: (n, prev) for d, sm, n, prev in byg}
        except Exception:
            log_event("WARN", "No se pudieron leer las últimas partidas", sys.exc_info())
            ss, info, all_ = [], {}, []
        LAST["dir"] = ss[0][0] if ss else None
        if ss:
            S["last_html"] = S.get("last_html") or os.path.join(ss[0][0], "informe.html")
        icons = game_icon(ss) if ss else {}
        LAST["imgs"] = list(icons.values())
        compact = LAST["compact"] = (root.winfo_width() if root.winfo_width() > 1 else px(1100)) < px(820)
        rows = []
        for d, sm in ss:
            when = ""
            try:
                when = datetime.datetime.strptime(os.path.basename(d)[:15], "%Y%m%d_%H%M%S").strftime("%d/%m %H:%M")
            except Exception:
                pass
            n_, prev_ = info.get(d, (1, None))
            cnt_ = (" · %d partidas" % n_) if n_ > 1 else ""
            color, word = session_grade(sm)
            fps_big = "%.0f FPS" % (sm.get("avg_fps") or 0)
            before_ = (" (antes %.0f)" % prev_["low1_fps"]) if prev_ and prev_.get("low1_fps") else ""
            rows.append({
                "dir": d, "name": game_label(sm["game"]),
                "icon": icons.get(sm["game"]) or I("device-gamepad-2", 20, CARD_MUT),
                "meta": ("%s%s" % (when.split(" ")[0], cnt_)) if compact else
                        "%s · %s jugados%s" % (when, human_dur(sm.get("play_duration") or 0), cnt_),
                "gm": bool(sm.get("game_mode")) and not compact,
                "fps_small": "" if compact else "1 %% bajo %.0f%s" % (sm.get("low1_fps") or 0, before_),
                "fps_big": fps_big, "grade_pill": "%s · %s" % (fps_big, word),
                "grade_col": LVL_COL_MAIN[GRADE_KIND.get(color, "warn")],
                "has_rep": os.path.isfile(os.path.join(d, "informe.html"))})
        LAST["rows"] = rows
        cmp_ = ""
        if ss:
            try:
                cmp_ = gm_compare_text(gm_compare(ss[0][1]["game"], all_))
            except Exception:
                log_event("WARN", "No se pudo comparar con y sin modo juego", sys.exc_info())
        LAST["note_gm"] = cmp_ or None
        tiles_refresh(True)

    def open_last():
        open_report(LAST["dir"])
    root.after(300, refresh_last)
    root.after(1500, lambda: steam_refresh_async())

    REP = {"path": None, "html": None}
    SEV_UI = {"CRÍTICO": ("bad", "alert-triangle"), "AVISO": ("warn", "alert-triangle"), "OK": ("ok", "circle-check"),
              "INFO": ("mut", "circle-minus")}

    def show_result(text, path):
        """Tarjeta chica con el resultado del último informe (chequeo o partida): el veredicto y los avisos."""
        for w__ in res_fr.winfo_children():
            w__.destroy()
        verdict, items, n_ok = report_summary(text)
        if not verdict:
            res_hide()
            return
        REP["path"], REP["html"] = path, S.get("last_html")
        conn = [x for x in items if x[1].startswith(("Conexión de la partida", "Para jugar online", "Ping a ", "DNS ",
                                                       "Internet durante la prueba"))]     # siempre a la vista
        bad = conn + [x for x in items if x[0] in ("CRÍTICO", "AVISO") and x not in conn]
        res_fr.columnconfigure(1, weight=1)
        kind = "bad" if any(x[0] == "CRÍTICO" for x in bad) else (
            "warn" if any(x[0] == "AVISO" for x in bad) else "ok")
        col_ = LVL_COL_MAIN[kind]
        tk.Label(res_fr, image=I("wifi" if str(S.get("report_kind")).startswith("red") else
                                 "stethoscope" if not (S.get("fps") or {}).get("per_sec") else "player-play", 20, col_),
                 bg=CARD_BG).grid(row=0, column=0, rowspan=2, sticky="nw", padx=(px(12), px(10)), pady=(px(10), 0))
        when = datetime.datetime.now().strftime("%H:%M")
        title = "Resultado del chequeo · %s" % when
        fp_ = S.get("fps") or {}
        kind_ = S.pop("report_kind", None)
        if kind_ == "red":
            title = "Resultado de la red de la partida · %s" % when
        elif kind_ == "red_test":
            title = "Resultado de la prueba de red · %s" % when
        elif kind_ == "red_long":
            title = "Resultado de la prueba de estabilidad · %s" % when
        elif fp_.get("per_sec") and fp_.get("game"):
            title = "Resultado de la partida (%s) · %s" % (game_label(fp_["game"]), when)
        top = tk.Frame(res_fr, bg=CARD_BG)
        top.grid(row=0, column=1, sticky="ew", pady=(px(9), 0))
        tk.Label(top, text=title, bg=CARD_BG, fg=CARD_FG, font=(base_font, 10, "bold")).pack(side="left")
        x_ = tk.Label(top, image=I("x", 14, CARD_MUT), bg=CARD_BG, cursor="hand2")
        x_.pack(side="right", padx=(0, px(10)))
        x_.bind("<Button-1>", lambda e: res_hide())
        wl = max(px(300), (root.winfo_width() or px(1000)) - px(110))
        tk.Label(res_fr, text=verdict, bg=CARD_BG, fg=col_, font=(base_font, 9, "bold"), justify="left", anchor="w",
                 wraplength=wl).grid(row=1, column=1, sticky="w")
        body = tk.Frame(res_fr, bg=CARD_BG)
        body.grid(row=2, column=1, sticky="ew", pady=(px(4), 0))
        for sev, t_, d_, a_ in bad[:4]:
            k_, ic_ = SEV_UI.get(sev, ("mut", "circle-minus"))
            c2 = LVL_COL_MAIN.get(k_, CARD_MUT)
            tk.Label(body, text="%s: %s" % (t_, d_ or a_), image=I(ic_, 13, c2, gap=6), compound="left", bg=CARD_BG,
                     fg=CARD_FG, font=(base_font, 9), justify="left", anchor="w", wraplength=wl).pack(anchor="w", pady=1)
        extra = []
        if len(bad) > 4:
            extra.append("%d aviso(s) más" % (len(bad) - 4))
        if n_ok:
            extra.append("%d cosa(s) revisadas sin problemas" % n_ok)
        foot = tk.Frame(res_fr, bg=CARD_BG)
        foot.grid(row=3, column=1, sticky="ew", pady=(px(6), px(10)))
        if extra:
            tk.Label(foot, text=" · ".join(extra), bg=CARD_BG, fg=CARD_MUT, font=(base_font, 9)).pack(side="left")
        lk = tk.Label(foot, text="Ver informe completo", bg=CARD_BG, fg=ICO, font=(base_font, 9, "bold"),
                      cursor="hand2", image=I("chevron-right", 12, ICO, gap=2), compound="right")
        lk.pack(side="right", padx=(0, px(10)))
        lk.bind("<Button-1>", lambda e: open_full_report())
        DECK["res"] = True
        tiles_refresh(True)
        root.after(1500, lambda: prog_fr.grid_remove() if not PG["running"] else None)   # el resumen ya lo dice

    def open_full_report():
        h_ = REP.get("html")
        if h_ and os.path.isfile(h_):
            S["last_html"] = h_
            on_open_html()
        elif REP.get("path") and os.path.isfile(REP["path"]):
            open_target(REP["path"])
        else:
            details_show(True)

    txt_frame = ttk.Frame(root)
    txt_frame.grid(row=6, column=0, sticky="nsew", padx=px(12), pady=px(4))
    txt_frame.columnconfigure(0, weight=1)
    txt_frame.rowconfigure(0, weight=1)
    txt = tk.Text(txt_frame, wrap="word", height=8, font=("Consolas" if IS_WINDOWS else "TkFixedFont", 10))
    if DK:
        txt.configure(bg=DARK["text_bg"], fg=DARK["text_fg"], insertbackground=DARK["fg"], selectbackground="#24476b",
                      highlightthickness=1, highlightbackground=DARK["trough"], highlightcolor=DARK["border"], relief="flat")
    sb = ttk.Scrollbar(txt_frame, orient="vertical", command=txt.yview)
    txt.configure(yscrollcommand=sb.set)
    txt.grid(row=0, column=0, sticky="nsew")
    sb.grid(row=0, column=1, sticky="ns")
    bot_r = ttk.Frame(root)
    bot_r.grid(row=7, column=0, sticky="e", padx=px(12), pady=(px(2), px(8)))
    det_btn = ttk.Button(bot_r, text="Detalles técnicos", image=I("file-text", 16, ICO_MUT, gap=6), compound="left")
    det_btn.pack(side="right")
    rep_btn = ttk.Button(bot_r, text="Reportar un problema", image=I("bug", 16, ICO_MUT, gap=6),
                         compound="left", command=lambda: report_open())
    rep_btn.pack(side="right", padx=(0, px(8)))
    PRB = {"win": None, "log": "", "after": None}

    def report_info():
        """Lo del equipo que sirve para corregir un error (nada personal)."""
        L = ["Programa: v%s (%s)" % (VERSION, "instalado" if INSTALLED else "archivo .pyw")]
        try:
            import platform
            wv = sys.getwindowsversion() if IS_WINDOWS else None
            L.append("Windows: %s%s" % (platform.release(), (" (compilación %d)" % wv.build) if wv else ""))
        except Exception:
            pass
        L.append("Abierto como administrador: %s" % ("sí" if is_admin() else "no"))
        try:
            hw_ = [t_ for t_, _c in hw_badges()]
            if hw_:
                L.append("Equipo: " + " · ".join(hw_))
        except Exception:
            pass
        L.append("Escala de pantalla: %.0f %% · tema %s" % (UI_SCALE * 100, "oscuro" if DK else "claro"))
        L.append("Python: %s" % sys.version.split()[0])
        return L

    def report_open():
        w_ = PRB.get("win")
        if w_ is not None:
            try:
                w_.deiconify()
                w_.lift()
                w_.focus_force()
                return
            except Exception:
                PRB["win"] = None
        PRB["log"] = error_log_tail()                  # se lee una sola vez, al abrir
        info = report_info()
        win = tk.Toplevel(root)
        win.withdraw()
        win.title("Reportar un problema — " + APP_TITLE)
        win.configure(bg=PBG)
        win.transient(root)
        PRB["win"] = win
        WRAP = px(640)
        fr = tk.Frame(win, bg=PBG, padx=px(16), pady=px(14))
        fr.pack(fill="both", expand=True)
        tk.Label(fr, text="Reportar un problema", bg=PBG, fg=PFG, font=(base_font, 14, "bold"), anchor="w",
                 image=I("bug", 22, gap=10), compound="left").pack(fill="x")
        tk.Label(fr, text="Contá qué pasó. Abajo ves exactamente lo que se manda: no lleva tu nombre de usuario, el "
                          "nombre de tu PC, direcciones IP ni mails. No se envía nada hasta que vos lo mandes.",
                 bg=PBG, fg=PMUT, font=(base_font, 9), justify="left", anchor="w", wraplength=WRAP).pack(
            fill="x", pady=(px(2), px(10)))
        tk.Label(fr, text="¿Qué pasó? ¿Qué estabas haciendo?", bg=PBG, fg=PFG, font=(base_font, 10, "bold"),
                 anchor="w").pack(fill="x")
        tcol = dict(bg=DARK["text_bg"], fg=DARK["text_fg"], insertbackground=DARK["fg"], selectbackground="#24476b",
                    highlightthickness=1, highlightbackground=DARK["trough"], highlightcolor=DARK["border"],
                    relief="flat") if DK else dict(relief="solid", bd=1)
        ent = tk.Text(fr, height=4, wrap="word", font=(base_font, 10), **tcol)
        ent.pack(fill="x", pady=(px(3), px(10)))
        tk.Label(fr, text="Lo que se va a enviar:", bg=PBG, fg=PFG, font=(base_font, 10, "bold"), anchor="w").pack(
            fill="x")
        pf = tk.Frame(fr, bg=PBG)
        pf.pack(fill="both", expand=True, pady=(px(3), px(8)))
        prev = tk.Text(pf, height=13, width=72, wrap="word", font=("Consolas" if IS_WINDOWS else "TkFixedFont", 9),
                       **tcol)
        psb = ttk.Scrollbar(pf, orient="vertical", command=prev.yview)
        prev.configure(yscrollcommand=psb.set)
        prev.pack(side="left", fill="both", expand=True)
        psb.pack(side="right", fill="y")
        st = tk.Label(fr, text="", bg=PBG, fg=PMUT, font=(base_font, 9), justify="left", anchor="w", wraplength=WRAP)
        st.pack(fill="x", pady=(0, px(8)))

        def body():
            return build_problem_report(ent.get("1.0", "end"), info, PRB["log"])

        def refresh(*_a):
            PRB["after"] = None
            prev.configure(state="normal")
            prev.delete("1.0", "end")
            prev.insert("1.0", body())
            prev.configure(state="disabled")

        def later(_e=None):
            if PRB.get("after"):
                try:
                    win.after_cancel(PRB["after"])
                except Exception:
                    pass
            PRB["after"] = win.after(300, refresh)

        def title_():
            first = (ent.get("1.0", "end").strip().splitlines() or [""])[0].strip()
            return "[v%s] %s" % (VERSION, sanitize_report(first[:70]) if first else "Problema en el programa")

        def copy_(msg=True):
            try:
                root.clipboard_clear()
                root.clipboard_append(body())
                if msg:
                    st.configure(text="Copiado. Pegalo (Ctrl+V) en un mail a %s." % REPORT_EMAIL, fg=LVL_COL["ok"])
                return True
            except Exception:
                log_event("WARN", "No se pudo copiar el reporte", sys.exc_info())
                st.configure(text="No se pudo copiar.", fg=LVL_COL["warn"])
                return False

        def github_():
            b_ = body()
            url, cut = report_issue_url(title_(), b_)
            copy_(msg=False)
            try:
                import webbrowser
                webbrowser.open(url)
            except Exception:
                log_event("WARN", "No se pudo abrir el navegador para el reporte", sys.exc_info())
                st.configure(text="No se pudo abrir el navegador. Usá 'Copiar' y mandalo a %s." % REPORT_EMAIL,
                             fg=LVL_COL["warn"])
                return
            st.configure(text="Se abrió GitHub en tu navegador: revisá y tocá 'Create' para mandarlo (necesitás una "
                              "cuenta de GitHub, es gratis). " +
                              ("Como era largo se recortó: el reporte completo quedó copiado, pegalo abajo con Ctrl+V."
                               if cut else "El reporte también quedó copiado, por si hace falta."), fg=LVL_COL["ok"])

        def mail_send(kind):
            copy_(msg=False)
            try:
                if kind == "app":
                    url, cut = report_mailto_url(title_(), body())
                    if IS_WINDOWS:
                        os.startfile(url)
                    else:
                        import webbrowser
                        webbrowser.open(url)
                else:
                    url, cut = report_webmail_url(kind, title_(), body())
                    import webbrowser
                    webbrowser.open(url)
            except Exception:
                log_event("WARN", "No se pudo abrir el mail para el reporte", sys.exc_info())
                st.configure(text="No se pudo abrir. El reporte quedó copiado: escribí a %s y pegalo con Ctrl+V."
                             % REPORT_EMAIL, fg=LVL_COL["warn"])
                return
            where = {"gmail": "Gmail", "outlook": "Outlook"}.get(kind)
            st.configure(text=(("Se abrió %s en tu navegador con el mail ya escrito: revisá y tocá Enviar. Si te pide "
                                "iniciar sesión, entrá con tu cuenta y volvé a tocar el botón. " % where) if where else
                               "Se abrió tu programa de mail con el reporte: tocá Enviar. Si Windows te preguntó con qué "
                               "abrirlo o no apareció el mail escrito, mejor usá la opción de Gmail u Outlook. ") +
                         ("Era largo: va recortado, pegá el completo con Ctrl+V (ya quedó copiado)." if cut else
                          "El reporte también quedó copiado, por si hace falta."), fg=LVL_COL["ok"])

        def mail_():
            m_ = tk.Menu(win, tearoff=0)
            if DK:
                m_.configure(bg=DARK["surf"], fg=DARK["fg"], activebackground=DARK["border"],
                             activeforeground=DARK["fg"], bd=0)
            m_.add_command(label="Con Gmail (en el navegador)", command=lambda: mail_send("gmail"))
            m_.add_command(label="Con Outlook / Hotmail (en el navegador)", command=lambda: mail_send("outlook"))
            m_.add_command(label="Con el programa de mail de Windows", command=lambda: mail_send("app"))
            m_.add_separator()
            m_.add_command(label="Solo copiar (lo pego yo en un mail a %s)" % REPORT_EMAIL, command=copy_)
            try:
                m_.tk_popup(mail_btn.winfo_rootx(), mail_btn.winfo_rooty() + mail_btn.winfo_height())
            finally:
                m_.grab_release()

        def close_():
            PRB["win"] = None
            try:
                win.destroy()
            except Exception:
                pass
        ent.bind("<KeyRelease>", later)
        bts = tk.Frame(fr, bg=PBG)
        bts.pack(fill="x")
        ttk.Button(bts, text="Cerrar", command=close_).pack(side="right")
        ttk.Button(bts, text="Copiar", command=copy_, image=I("file-text", 16, gap=6), compound="left").pack(
            side="right", padx=(0, px(8)))
        ttk.Button(bts, text="Abrir en GitHub", command=github_, image=I("bug", 16, gap=6), compound="left").pack(
            side="right", padx=(0, px(8)))
        mail_btn = ttk.Button(bts, text="Mandar por mail  ▾", command=mail_, image=I("mail", 16, gap=6),
                              compound="left")
        mail_btn.pack(side="right", padx=(0, px(8)))
        win.protocol("WM_DELETE_WINDOW", close_)
        win.bind("<Escape>", lambda e: close_())
        refresh()
        win.update_idletasks()
        try:
            x_ = root.winfo_rootx() + max(0, (root.winfo_width() - win.winfo_reqwidth()) // 2)
            y_ = root.winfo_rooty() + px(40)
            win.geometry("+%d+%d" % (max(0, x_), max(0, y_)))
        except Exception:
            pass

        def show_():
            win.deiconify()
            ent.focus_set()
        if DK and IS_WINDOWS:
            show_dark(win, show_)
        else:
            show_()
    root._report_open = report_open

    def details_show(on=None):
        """El registro de texto (lo técnico) se muestra solo si se pide; abajo a la derecha."""
        on = (not ST.get("details")) if on is None else bool(on)
        ST["details"] = on
        # el registro aparece como un recuadro encima de las tarjetas, justo arriba de los botones de abajo: la
        # ventana no se reacomoda, las luces y los botones quedan donde están
        txt_frame.grid_remove()
        root.rowconfigure(6, weight=0)
        root.rowconfigure(3, weight=1)
        if "logw" not in DECK:
            DECK["logw"] = deck.create_window(0, 0, anchor="sw", window=txt_frame, state="hidden")
        if on:
            txt.see("end")
        det_btn.configure(text="Ocultar detalles" if on else "Detalles técnicos")
        log_place()
        if FOOT["items"]:
            foot_draw()
    det_btn.configure(command=lambda: details_show())
    details_show(ST.get("details", False))

    # ---- avisos de arriba (monitor por debajo de su frecuencia, driver de video viejo o ausente)
    ALERTS = {}

    def alert_row(key, text, buttons=(), kind="warn"):
        """Muestra (o reemplaza) un aviso. buttons: [(texto, acción)]."""
        old = ALERTS.pop(key, None)
        if old is not None:
            old.destroy()
        sty = "Okb" if kind == "ok" else "Warn"
        fr_ = ttk.Frame(alerts_fr, style=sty + ".TFrame", padding=(px(10), px(6)))
        fr_.columnconfigure(1, weight=1)
        col_ = LVL_COL_MAIN["ok"] if kind == "ok" else LVL_COL_MAIN["warn"]
        ttk.Label(fr_, image=I("circle-check" if kind == "ok" else "alert-triangle", 16, col_), style=sty + ".TLabel").grid(
            row=0, column=0, sticky="nw", padx=(0, px(8)), pady=(px(1), 0))
        lb_ = ttk.Label(fr_, text=text, style=sty + ".TLabel", justify="left",
                        wraplength=max(px(200), root.winfo_width() - px(60 + 140 * len(buttons))))
        lb_.grid(row=0, column=1, sticky="w")
        fr_._lbl, fr_._nb = lb_, len(buttons)
        for j_, (bt_, cmd_) in enumerate(buttons):
            ttk.Button(fr_, text=bt_, command=cmd_).grid(row=0, column=2 + j_, sticky="e", padx=(px(8), 0))
        fr_.pack(fill="x", pady=(0, px(6)))
        ALERTS[key] = fr_
        return fr_

    def alert_close(key):
        w__ = ALERTS.pop(key, None)
        if w__ is not None:
            w__.destroy()

    def alerts_wrap(width):
        for fr_ in ALERTS.values():
            try:
                fr_._lbl.configure(wraplength=max(px(200), width - px(60 + 140 * fr_._nb)))
            except Exception:
                pass

    def show_alerts(hz_list, drv):
        for m_ in hz_list or []:
            tag = "%s:%s" % (m_["name"], m_["max"])
            if tag in (ST.get("hz_skip") or []):
                continue
            alert_row("hz" + m_["dev"], "El monitor %s está en %d Hz pero soporta %d Hz: los juegos se ven menos fluidos "
                      "de lo que podrían." % (m_["name"] or "", m_["cur"], m_["max"]),
                      [("Pasar a %d Hz" % m_["max"], lambda m_=m_: hz_fix(m_)),
                       ("No avisar más", lambda m_=m_, t_=tag: (ST.__setitem__("hz_skip", (ST.get("hz_skip") or []) + [t_]),
                                                               save_settings(current_settings()),
                                                               alert_close("hz" + m_["dev"])))])
        if drv and drv["kind"] == "basic":
            alert_row("drv", "Windows está usando el 'Adaptador de pantalla básico': falta el driver de la placa de video "
                      "y los juegos van a andar muy mal. Instalalo desde Windows Update o la página de la marca.",
                      [("Abrir Windows Update", lambda: open_target("ms-settings:windowsupdate"))])
        elif drv and drv["kind"] == "old" and ST.get("drv_skip") != drv["version"]:
            months = max(1, int(round(drv["days"] / 30.4)))
            btns = []
            if drv.get("url"):
                btns.append(("Abrir página oficial", lambda: open_target(drv["url"])))
            btns.append(("No avisar más", lambda: (ST.__setitem__("drv_skip", drv["version"]),
                                                   save_settings(current_settings()), alert_close("drv"))))
            fv_ = driver_friendly(drv["name"], drv["version"], drv.get("sw"))
            alert_row("drv", "El driver de video (%s%s) es de %s, hace %d meses. Uno nuevo suele corregir tirones y "
                      "cuelgues en juegos recientes (en notebooks, mejor el de la página de la marca de la notebook)."
                      % (_short_gpu(drv["name"]), (", " + fv_) if fv_ else "", drv["date"].strftime("%m/%Y"), months),
                      btns)

    def sensors_help():
        """Explica por qué no hay temperatura del CPU y deja probar de nuevo sin reiniciar el programa."""
        if S.get("hw_proc") and not S.get("hw_open"):
            txt_ = ("HWiNFO está abierto pero no comparte sus datos. La versión gratis apaga la 'memoria compartida' "
                    "cada 12 horas: en HWiNFO abrí Configuración (Settings), tildá 'Compatibilidad con memoria "
                    "compartida' (Shared Memory Support), Aceptar, y tocá 'Probar de nuevo'.")
        else:
            txt_ = ("No hay temperatura del CPU. Abrí HWiNFO en 'Solo sensores' con 'Compatibilidad con memoria "
                    "compartida' activada, o dejá que el programa use LibreHardwareMonitor al medir. Después tocá "
                    "'Probar de nuevo'.")
        alert_row("sens", txt_, [("Probar de nuevo", sensors_retry), ("Cerrar", lambda: alert_close("sens"))])

    def sensors_retry():
        alert_close("sens")
        if S["busy"]:
            say("Esperá a que termine lo que está corriendo y probá de nuevo.")
            return
        bg(lambda: task_sources(False, source_var.get(), need_lhm=False, quiet=False), "Buscando sensores",
           done_msg="Sensores revisados")

    def open_target(t_):
        try:
            if IS_WINDOWS:
                os.startfile(t_)
            else:
                say("Abrir: %s" % t_)
        except Exception:
            log_event("ERROR", "No se pudo abrir", sys.exc_info(), context=t_)
            say("No se pudo abrir automáticamente: %s" % t_)

    # ---- menú de "Medir un juego" (la flechita): qué más se hace al medir, y medir solo la red de la partida
    MM = {"win": None}

    def meas_menu(anchor, topmost=False, pos=None, kind="game"):
        """Ventanita con las opciones de la medición. Se cierra al tocar afuera o con Esc."""
        if MM["win"] is not None and pos is None:
            meas_menu_close()
            return
        bg_ = DARK["surf"] if DK else "#ffffff"
        hov = DARK["surf2"] if DK else "#eef3fb"
        line = DARK["border"] if DK else "#cfcdc6"
        fg_ = DARK["fg"] if DK else "#1d1d1b"
        mut = DARK["muted"] if DK else "#5f5e5a"
        acc = DARK["neon"] if DK else UI_ACCENT
        w_ = tk.Toplevel(root)
        w_.withdraw()
        w_.overrideredirect(True)
        try:
            w_.attributes("-topmost", True)
        except Exception:
            pass
        w_.configure(bg=line)
        MM["win"] = w_
        box = tk.Frame(w_, bg=bg_, padx=px(6), pady=px(6))
        box.pack(fill="both", expand=True, padx=1, pady=1)
        net_ok, net_why = mn_available()

        SW_W, SW_H = px(34), px(18)
        knob = "#ffffff" if not DK else "#0d1117"
        off_c = DARK["border"] if DK else "#b4b2a9"

        def sw_img(i, enabled=True):
            return switch_image(SW_W, SW_H, i, acc if enabled else off_c, off_c, knob)

        for i_ in range(SWITCH_FRAMES):              # se dibujan antes, así la animación no se traba
            sw_img(i_)

        def row(icon_, title, sub, cmd, on=None, enabled=True, sub_col=None):
            r_ = tk.Frame(box, bg=bg_, padx=px(8), pady=px(6), cursor="hand2" if enabled else "arrow")
            r_.pack(fill="x")
            col_ = acc if enabled else mut
            if on is not None:                       # interruptor que se desliza (imágenes ya dibujadas)
                ic_ = tk.Label(r_, bg=bg_, image=sw_img(SWITCH_FRAMES - 1 if on else 0, enabled))
                ic_._pos = SWITCH_FRAMES - 1 if on else 0
                ic_.pack(side="left", anchor="n", padx=(0, px(10)), pady=(px(2), 0))
            else:
                ic_ = tk.Label(r_, bg=bg_, image=I(icon_, 18, col_))
                ic_.pack(side="left", anchor="n", padx=(0, px(10)))
            tx = tk.Frame(r_, bg=bg_)
            tx.pack(side="left", fill="x", expand=True)
            t1 = tk.Label(tx, text=title, bg=bg_, fg=fg_ if enabled else mut, font=(base_font, 9, "bold"), anchor="w")
            t1.pack(fill="x")
            t2 = tk.Label(tx, text=sub, bg=bg_, fg=sub_col or mut, font=(base_font, 8), anchor="w", justify="left",
                          wraplength=px(250))
            t2.pack(fill="x")
            parts = [r_, ic_, tx, t1, t2]
            if enabled:
                for p_ in parts:
                    p_.bind("<Button-1>", lambda e: cmd(ic_) if on is not None else cmd())
                    p_.bind("<Enter>", lambda e: [x.configure(bg=hov) for x in parts])
                    p_.bind("<Leave>", lambda e: [x.configure(bg=bg_) for x in parts])

        def toggle(var, sw_):
            """Cambia la opción en el lugar (sin rehacer la ventana) y desliza la perilla en ~0,15 s."""
            var.set(not var.get())
            target = SWITCH_FRAMES - 1 if var.get() else 0
            start = getattr(sw_, "_pos", 0)

            def st(e):
                i = int(round(start + (target - start) * e))
                if i != getattr(sw_, "_pos", None):
                    sw_._pos = i
                    sw_.configure(image=sw_img(i))
            tween(sw_, "sw", 150, st)
            w_.after(200, lambda: save_settings(current_settings()))

        if kind == "net":
            busy_n = net_busy_msg()
            tk.Label(box, text="Prueba de estabilidad: router e internet, un ping por segundo", bg=bg_, fg=mut,
                     font=(base_font, 8), anchor="w").pack(fill="x", padx=px(8), pady=(px(2), px(2)))
            for mins_, sub_ in ((5, "Para ver cómo está la conexión ahora"),
                                (15, "Para cortes o lag que aparecen cada tanto"),
                                (30, "Para dejarla mientras jugás o en el horario en que anda mal")):
                row("clock", "%d minutos" % mins_, busy_n or sub_, lambda m=mins_: (meas_menu_close(), on_net_long(m)),
                    enabled=not busy_n, sub_col=LVL_COL_MAIN["warn"] if busy_n else None)
        else:
            tk.Label(box, text="Al medir un juego, también:", bg=bg_, fg=mut, font=(base_font, 8),
                     anchor="w").pack(fill="x", padx=px(8), pady=(px(2), px(2)))
            row("toggle-right" if gm_auto_var.get() else "toggle-left", "Prender el modo juego",
                "Pausa actualizaciones y búsqueda, y libera RAM de programas de fondo", lambda sw_: toggle(gm_auto_var, sw_),
                on=gm_auto_var.get())
            row("toggle-right" if (meas_net_var.get() and net_ok) else "toggle-left", "Medir la conexión de la partida",
                "Ping y cortes con el rival o el servidor" if net_ok else "No disponible: %s" % net_why,
                lambda sw_: toggle(meas_net_var, sw_), on=bool(meas_net_var.get() and net_ok), enabled=net_ok,
                sub_col=None if net_ok else LVL_COL_MAIN["warn"])
            tk.Frame(box, bg=line, height=1).pack(fill="x", padx=px(8), pady=px(4))
            busy_ = S["pm"] is not None or S["busy"] or NO["mn"] is not None
            row("wifi", "Medir solo la red de la partida",
                ("Sin FPS: para probar con quién o desde dónde jugás" if not busy_ else "Esperá a que termine lo que está corriendo")
                if net_ok else "No disponible: %s" % net_why,
                lambda: (meas_menu_close(), netonly_start()), enabled=net_ok and not busy_,
                sub_col=None if net_ok else LVL_COL_MAIN["warn"])
        w_.update_idletasks()
        W_, H_ = w_.winfo_reqwidth(), w_.winfo_reqheight()
        l_s, t_s, r_s, b_s = scr(anchor)
        if pos is not None:
            x_, y_ = pos
        else:
            x_ = anchor.winfo_rootx() + anchor.winfo_width() - W_
            y_ = anchor.winfo_rooty() + anchor.winfo_height() + px(4)
            if y_ + H_ > b_s - px(8):
                y_ = anchor.winfo_rooty() - H_ - px(4)         # no entra abajo (por ejemplo, desde el panel): arriba
        x_ = max(l_s + px(4), min(x_, r_s - W_ - px(4)))
        w_.geometry("+%d+%d" % (x_, max(t_s, y_)))
        w_.deiconify()
        try:
            round_corners(w_)
        except Exception:
            pass
        w_.bind("<Escape>", lambda e: meas_menu_close())
        w_.bind("<FocusOut>", lambda e: w_.after(120, meas_menu_focus_check))
        w_.focus_force()

    def meas_menu_focus_check():
        w_ = MM["win"]
        if w_ is None:
            return
        try:
            f_ = w_.focus_get()
            if f_ is not None and str(f_).startswith(str(w_)):
                return
        except Exception:
            pass
        meas_menu_close()

    def meas_menu_close(refocus=True):
        w_ = MM["win"]
        MM["win"] = None
        if w_ is not None:
            try:
                w_.destroy()
            except Exception:
                pass
        if refocus and FLY.get("win") is not None:
            try:
                FLY["win"].focus_force()               # vuelve al panel (que se cierra solo al tocar afuera)
            except Exception:
                pass

    # ---- medir solo la red de la partida (sin FPS ni sensores)
    NO = {"mn": None, "ns": None, "t0": None, "clock": None}
    BTN_NET_STOP = "Terminar medición de red"
    BTN_ICON[BTN_NET_STOP] = "player-stop"

    def netonly_start():
        if S["pm"] is not None or S["busy"] or NO["mn"] is not None:
            say("Esperá a que termine lo que está corriendo.")
            return
        ok_, why_ = mn_available()
        if not ok_:
            say("No se puede medir la red de la partida: %s." % why_)
            return

        def work():
            mn_ = MatchNet()
            if not mn_.start():
                q.put(("log", "No se pudo empezar a medir la red: %s." % mn_.error))
                return
            ns_ = None
            try:
                ns_ = NetSampler()
                ns_.start()
            except Exception:
                log_event("WARN", "No se pudo medir el ping al router e internet", sys.exc_info())
            P(op="handoff")                     # la barra la sigue la medición (no "listo")
            q.put(("netonly_start", mn_, ns_))
        bg(work, "Preparando la medición de red")

    def netonly_started(mn_, ns_):
        NO.update(mn=mn_, ns=ns_, t0=time.time())
        btn_text(btn_game, BTN_NET_STOP, state="normal")
        btn_check.configure(state="disabled")
        btn_ram.configure(state="disabled")
        prog_show("Midiendo la red de la partida — 00:00", det=False, cancel=netonly_cancel,
                  detail="Abrí el juego y jugá online. Al terminar volvé y presioná 'Terminar medición de red'.")
        say("Medición de red iniciada. Jugá online normalmente; al terminar presioná 'Terminar medición de red'.")
        netonly_clock()

    def netonly_clock():
        if NO["mn"] is None:
            return
        try:
            if PG["running"] and not S["busy"]:
                p_ = NO["mn"].current_peer()
                prog_set(title="Midiendo la red de la partida — %s" % fmt_dur(time.time() - NO["t0"]),
                         detail=("Conexión de juego: %s (%s, %.0f paquetes/s)%s" % (
                             p_[0], p_[2] or "?", p_[3], (" · ping %.0f ms" % netonly_last_ping(p_[0]))
                             if netonly_last_ping(p_[0]) is not None else ""))
                         if p_ else "Esperando el tráfico del juego… (empezá una partida online)")
        except Exception:
            log_event("WARN", "No se pudo actualizar la medición de red", sys.exc_info())
        NO["clock"] = root.after(1000, netonly_clock)

    def netonly_last_ping(ip):
        v = [x for _t, x in (NO["mn"].peer_pings.get(ip) or [])[-5:] if x >= 0] if NO["mn"] else []
        return v[-1] if v else None

    def netonly_halt():
        mn_, ns_ = NO["mn"], NO["ns"]
        NO.update(mn=None, ns=None)
        if NO["clock"]:
            try:
                root.after_cancel(NO["clock"])
            except Exception:
                pass
            NO["clock"] = None
        btn_text(btn_game, BTN_GAME, state="normal")
        btn_check.configure(state="normal")
        btn_ram.configure(state="normal")
        return mn_, ns_

    def netonly_cancel():
        mn_, ns_ = netonly_halt()
        for x in (mn_, ns_):
            try:
                if x is not None:
                    x.stop()
            except Exception:
                pass
        prog_done("cancel", "Medición de red cancelada")

    def netonly_stop():
        t0_ = NO["t0"]
        mn_, ns_ = netonly_halt()
        if mn_ is None:
            return

        def work():
            P(det=False, title="Analizando la conexión de la partida...", detail="")
            mn_.stop()
            if ns_ is not None:
                ns_.stop()
            res = mn_.result(None)
            text, path = netonly_report(res, ns_.meta() if ns_ is not None else None, t0_, mn_)
            S["report_kind"] = "red"
            q.put(("report", text, path))
        bg(work, "Analizando la red de la partida", done_msg="Red de la partida analizada")

    def netonly_report(res, net, t0_, mn_):
        """Informe de texto de la medición de red (mismo formato que los otros, así sale en el resumen)."""
        fp_ = {"per_sec": [(int(r[0]), 0) for r in (net or {}).get("rows") or []]}
        try:
            analyze_net_play(fp_, net)
        except Exception:
            log_event("WARN", "No se pudo analizar el ping al router e internet", sys.exc_info())
        inet = (fp_.get("netplay") or {}).get("inet_st")
        F = match_net_lines(res, inet) + net_findings(fp_)
        worst = max((SEV_ORDER.index(x[0]) for x in F), default=0)
        peers = res.get("peers") or []
        if not peers:
            verdict = "NO SE ENCONTRÓ LA CONEXIÓN DEL JUEGO (ver abajo)."
        elif worst >= SEV_ORDER.index(WARN):
            verdict = "LA CONEXIÓN TUVO PROBLEMAS (ver avisos)."
        else:
            verdict = "CONEXIÓN BUENA PARA JUGAR."
        L = ["INFORME DE DIAGNÓSTICO — %s (red de la partida)" % datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
             "=" * 70, "VEREDICTO: " + verdict,
             "Medido: %s · %s" % (fmt_dur(time.time() - (t0_ or time.time())), "Packet Monitor de Windows + ping"), "",
             "HALLAZGOS"]
        for sv, t_, d_, a_ in F:
            L.append("[%s] %s — %s" % (sv, t_, d_))
            if a_:
                L.append("      → %s" % a_)
        L += ["", "CÓMO LEERLO",
              "- Ping: lo que tarda ir y volver hasta el rival o el servidor. Si su router no responde pings, no hay número "
              "(no es un error).",
              "- Cortes: momentos de %.0f ms o más sin paquetes del juego en medio de la partida; se sienten como lag o "
              "teletransportes. Las pausas de más de %.0f s (menús, entre rounds) no cuentan." % (MN_GAP_MS, MN_PAUSE_S),
              "- País y proveedor: aproximados (ipwho.is). 'Servidor o relay' = el juego pasa por un servidor y no va "
              "directo al rival.", "",
              "HERRAMIENTA: v%s | admin=%s | líneas de Packet Monitor: %d (reconocidas %d)" % (
                  VERSION, is_admin(), res.get("lines", 0), res.get("parsed", 0))]
        text = "\n".join(L)
        path = None
        try:
            d_ = data_dir("informes")
            path = os.path.join(d_, "informe_red_%s.txt" % datetime.datetime.now().strftime("%Y%m%d_%H%M%S"))
            atomic_write_text(path, text)
            if not peers and mn_.sample:
                atomic_write_text(path[:-4] + "_muestra.txt", "\n".join(mn_.sample))
        except Exception:
            log_event("WARN", "No se pudo guardar el informe de red", sys.exc_info())
        return text, path

    # ---- Probar la red (tarjeta de la ventana principal): prueba completa y prueba larga de estabilidad
    def net_busy_msg():
        if S["pm"] is not None or NO["mn"] is not None:
            return "Terminá la medición antes de probar la red."
        if S["busy"]:
            return "Esperá a que termine lo que está corriendo."
        if NET["busy"]:
            return "Ya hay un test de red corriendo (desde el panel)."
        return ""

    def net_save(text, prefix):
        try:
            path = os.path.join(data_dir("informes"), "%s_%s.txt" % (prefix, datetime.datetime.now().strftime(
                "%Y%m%d_%H%M%S")))
            atomic_write_text(path, text)
            return path
        except Exception:
            log_event("WARN", "No se pudo guardar el informe de red", sys.exc_info())
            return None

    def on_net_full():
        m_ = net_busy_msg()
        if m_:
            say(m_)
            return

        def work():
            S["net_task"] = True
            try:
                allow_cancel()
                ev = S["bg_cancel"]
                P(det=True, pct=0, title="Probando la red — ping sin carga",
                  detail="Tarda alrededor de 1 minuto. Mientras tanto no descargues ni mires videos.")
                r = net_quick_test(ev, lambda d, n, lb: P(pct=62.0 * d / max(n, 1), title="Probando la red — %s" % lb))
                NET["last"] = r                  # también para el cuadro "Red" de arriba
                region = []
                for name, host, port in REGION_TARGETS:
                    P(pct=62, title="Probando la red — ping a %s" % name.split(" (")[0])
                    _ip, vals = tcp_rtt(host, port, cancel=ev)
                    region.append((name, vals))
                P(pct=70, title="Probando la red — servidores DNS")
                cur = dns_system_servers()
                gw = r.get("gw")
                known = dict((ip, n_) for n_, ip in DNS_PUBLIC)
                servers = [(known.get(ip) or ("Tu router" if ip == gw else ip), ip) for ip in cur[:1]]
                servers += [(n_, ip) for n_, ip in DNS_PUBLIC if ip not in [x[1] for x in servers]]
                if gw and gw not in [x[1] for x in servers] and dns_query(gw, "google.com")[0] is not None:
                    servers.append(("Tu router", gw))
                rank = dns_bench(servers, ev, lambda d, n: P(pct=70 + 30.0 * d / max(n, 1)))
                text = net_full_report(r, region, rank, cur[0] if cur else None, gw)
                S["report_kind"] = "red_test"
                q.put(("report", text, net_save(text, "informe_red_prueba")))
            finally:
                S["net_task"] = False
        bg(work, "Probando la red", done_msg="Prueba de red terminada")

    def on_net_long(minutes):
        m_ = net_busy_msg()
        if m_:
            say(m_)
            return

        def work():
            S["net_task"] = True
            ns_ = None
            try:
                allow_cancel()
                ev = S["bg_cancel"]
                ns_ = NetSampler()
                ns_.start()
                t0, total = time.time(), minutes * 60
                P(det=True, pct=0, title="Prueba de estabilidad — 00:00 de %s" % fmt_dur(total),
                  detail="Podés usar la PC o jugar. Si la cortás antes, se guarda lo medido (si pasó al menos 1 minuto).")
                while not ev.wait(1.0):
                    el = time.time() - t0
                    if el >= total:
                        break
                    rows = ns_.rows
                    last = rows[-1] if rows else None
                    lost = sum(1 for r_ in rows if r_[2] is not None and r_[2] < 0)
                    lost_g = sum(1 for r_ in rows if r_[1] is not None and r_[1] < 0)
                    P(pct=100.0 * el / total, title="Prueba de estabilidad — %s de %s" % (fmt_dur(el), fmt_dur(total)),
                      detail="Router %s · internet %s · perdidos: casa %d, internet %d" % (
                          (("%.0f ms" % last[1]) if last[1] >= 1 else "<1 ms") if last and last[1] is not None and
                          last[1] >= 0 else "—",
                          ("%.0f ms" % last[2]) if last and last[2] is not None and last[2] >= 0 else "—", lost_g, lost))
                ns_.stop()
                cut = ev.is_set()
                if cut:
                    if time.time() - t0 < 60:
                        raise Cancelled()
                    ev.clear()                  # cortada después del minuto: vale lo medido
                text = net_long_report(ns_.meta(), total, cut)
                S["report_kind"] = "red_long"
                q.put(("report", text, net_save(text, "informe_red_estabilidad")))
            finally:
                if ns_ is not None:
                    try:
                        ns_.stop()
                    except Exception:
                        pass
                S["net_task"] = False
        bg(work, "Prueba de estabilidad de la red", done_msg="Prueba de estabilidad terminada")

    HZ = {"job": None, "busy": False}

    def hz_fix(m_, target=None, back=False):
        target = target or m_["max"]
        alert_row("hz" + m_["dev"], "Cambiando a %d Hz… (la pantalla puede quedar negra un segundo)" % target)
        HZ["busy"] = True

        def work():
            try:
                q.put(("hz_done", m_, target, back, monitor_set_hz(m_["dev"], target), None))
            except Exception as e:
                log_event("ERROR", "No se pudo cambiar la frecuencia del monitor", sys.exc_info())
                q.put(("hz_done", m_, target, back, False, str(e)[:120]))
        threading.Thread(target=work, name="monitor_hz", daemon=True).start()
        ensure_poll()

    def hz_done(m_, target, back, restart, err):
        HZ["busy"] = False
        key = "hz" + m_["dev"]
        if HZ["job"]:
            root.after_cancel(HZ["job"])
            HZ["job"] = None
        if err:
            alert_row(key, "No se pudo pasar a %d Hz (%s). Probá desde Configuración → Pantalla → Pantalla avanzada."
                      % (target, err), [("Cerrar", lambda: alert_close(key))])
            return
        if back:
            alert_close(key)
            say("El monitor volvió a %d Hz." % target)
            return
        left = [15]

        def keep():
            if HZ["job"]:
                root.after_cancel(HZ["job"])
                HZ["job"] = None
            alert_row(key, "Listo: el monitor quedó en %d Hz%s." % (
                target, " (se termina de aplicar al reiniciar)" if restart else ""), [("Cerrar", lambda: alert_close(key))],
                kind="ok")
            root.after(10000, lambda: alert_close(key) if key in ALERTS and ALERTS[key]._nb == 1 else None)
            say("Monitor en %d Hz (antes %d Hz). Se puede volver desde Configuración → Pantalla." % (target, m_["cur"]))

        def tick():
            left[0] -= 1
            if left[0] <= 0:                     # nadie tocó nada: quizás la pantalla quedó negra → vuelve sola
                HZ["job"] = None
                hz_fix(m_, m_["cur"], back=True)
                return
            ask.configure(text="¿Se ve bien la pantalla a %d Hz? Si no tocás nada, vuelve sola a %d Hz en %d s."
                          % (target, m_["cur"], left[0]))
            HZ["job"] = root.after(1000, tick)
        fr_ = alert_row(key, "", [("Se ve bien", keep), ("Volver a %d Hz" % m_["cur"],
                                                         lambda: hz_fix(m_, m_["cur"], back=True))])
        ask = fr_._lbl
        left[0] += 1
        tick()

    # opciones avanzadas: ventana aparte, creada una vez y oculta hasta que se pide
    adv_toggle = ttk.Button(root, text=ADV_BUTTON, image=I("settings", 16, ICO_MUT, gap=6), compound="left")
    adv_toggle.grid(row=7, column=0, sticky="w", padx=px(12), pady=(px(2), px(8)))
    adv = tk.Toplevel(root)
    adv.withdraw()
    adv.title("Opciones avanzadas — " + WINDOW_TITLE)
    if DK:
        adv.configure(bg=DARK["bg"])
    adv.transient(root)
    # contenido con barra de desplazamiento: si la ventana queda chica, se baja con la rueda del mouse
    adv_canvas = tk.Canvas(adv, highlightthickness=0, bd=0,
                           bg=DARK["bg"] if DK else (style.lookup("TFrame", "background") or root.cget("bg")))
    adv_vsb = ttk.Scrollbar(adv, orient="vertical", command=adv_canvas.yview)
    adv_canvas.configure(yscrollcommand=adv_vsb.set)
    adv_canvas.pack(side="left", fill="both", expand=True)
    adv_body = ttk.Frame(adv_canvas, padding=px(12))
    adv_win_id = adv_canvas.create_window(0, 0, window=adv_body, anchor="nw")

    def adv_scroll_update(_e=None):
        adv_canvas.configure(scrollregion=(0, 0, adv_body.winfo_reqwidth(), adv_body.winfo_reqheight()))
        need = adv_body.winfo_reqheight() > adv_canvas.winfo_height() + 2
        if need and not adv_vsb.winfo_ismapped():
            adv_vsb.pack(side="right", fill="y", before=adv_canvas)
        elif not need and adv_vsb.winfo_ismapped():
            adv_vsb.pack_forget()
            adv_canvas.yview_moveto(0)
    adv_body.bind("<Configure>", adv_scroll_update)
    adv_canvas.bind("<Configure>", lambda e: (adv_canvas.itemconfigure(adv_win_id, width=e.width), adv_scroll_update()))

    def adv_wheel(e):
        """Rueda del mouse en cualquier parte de la ventana de opciones (menos en listas y casillas numéricas)."""
        try:
            w_ = e.widget
            if w_.winfo_toplevel() is not adv or not adv_vsb.winfo_ismapped():
                return None
            if w_.winfo_class() in ("Listbox", "Text"):
                return None
        except Exception:
            return None
        adv_canvas.yview_scroll(int(-e.delta / 120) or (-1 if e.delta > 0 else 1), "units")
        return "break"

    def wheel_keep_value(e):
        """La rueda del mouse NO cambia listas desplegables ni casillas numéricas (así no se cambia un ajuste sin
        querer al bajar por la ventana de opciones): mueve la página."""
        adv_wheel(e)
        return "break"
    for cls_ in ("TCombobox", "TSpinbox"):
        root.bind_class(cls_, "<MouseWheel>", wheel_keep_value)
        root.bind_class(cls_, "<Button-4>", lambda e: (setattr(e, "delta", 120), wheel_keep_value(e))[1])
        root.bind_class(cls_, "<Button-5>", lambda e: (setattr(e, "delta", -120), wheel_keep_value(e))[1])
    root.bind_all("<MouseWheel>", adv_wheel, add="+")
    root.bind_all("<Button-4>", lambda e: (setattr(e, "delta", 120), adv_wheel(e))[1], add="+")
    root.bind_all("<Button-5>", lambda e: (setattr(e, "delta", -120), adv_wheel(e))[1], add="+")
    sections = {}
    for key_, title_ in ADV_SECTIONS:
        lf = ttk.LabelFrame(adv_body, text=title_, padding=(px(10), px(6)))
        lf.pack(fill="x", pady=(px(0), px(8)))
        sections[key_] = (lf, [])
    # opciones de experto: plegadas hasta que se piden (o si ya estaban en uso)
    exp_btn = ttk.Button(adv_body, text=EXPERT_SHOW)
    exp_btn.pack(anchor="w", pady=(px(0), px(6)))
    sections[EXPERT_SECTION[0]] = (ttk.LabelFrame(adv_body, text=EXPERT_SECTION[1], padding=(px(10), px(6))), [])

    def toggle_expert(show=None):
        lf_ = sections[EXPERT_SECTION[0]][0]
        show = (not lf_.winfo_ismapped() and not getattr(lf_, "_on", False)) if show is None else show
        lf_._on = show
        if show:
            lf_.pack(fill="x", pady=(px(0), px(8)))
            exp_btn.configure(text=EXPERT_HIDE)
        else:
            lf_.pack_forget()
            exp_btn.configure(text=EXPERT_SHOW)
        if adv.state() != "withdrawn":
            adv.after(60, fit_adv)
    exp_btn.configure(command=toggle_expert)

    def opt_row(label, widget_fn, sec="juego"):
        fr = ttk.Frame(sections[sec][0])
        sections[sec][1].append(fr)
        ttk.Label(fr, text=label).pack(side="left")
        widget_fn(fr).pack(side="left", padx=px(6))
        return fr
    target_var = tk.StringVar(value=str(ST["target"]) if ST["target"] else TARGET_AUTO_LABEL)
    game_var = tk.StringVar(value=ST["game"])
    source_var = tk.StringVar(value=ST["source"] if ST["source"] in SOURCE_CHOICES else SOURCE_CHOICES[0])
    exp_var = tk.StringVar(value=ST["expected"] if ST["expected"].isdigit() else TARGET_AUTO_LABEL)
    days_var = tk.IntVar(value=ST["days"])
    ramtest_min_var = tk.IntVar(value=ST["ram_min"])
    ramtest_pct_var = tk.IntVar(value=ST["ram_pct"])
    stress_var = tk.BooleanVar(value=False)
    hud_mode0 = ST.get("hud_mode") if ST.get("hud_mode") in HUD_MODES else (HUD_MODES[0] if ST.get("hud", True)
                                                                            else HUD_MODES[2])
    hud_var = tk.StringVar(value=hud_mode0)
    hud_corner_var = tk.StringVar(value=ST.get("hud_corner") if ST.get("hud_corner") in HUD_CORNERS else HUD_CORNERS[0])
    size_names = [n_ for n_, _ in HUD_SIZES]
    hud_size_var = tk.StringVar(value=ST.get("hud_size") if ST.get("hud_size") in size_names else "Normal")
    cmb_holder = {}

    def mk_combo(fr):
        c = ttk.Combobox(fr, values=SOURCE_CHOICES, textvariable=source_var, state="readonly", width=18)
        cmb_holder["c"] = c
        return c
    opt_items = [
        opt_row("Objetivo de FPS%s:" % (" (monitor: %d Hz)" % monitor_refresh_hz() if monitor_refresh_hz() else ""),
            lambda fr: ttk.Combobox(fr, values=(TARGET_AUTO_LABEL, "60", "75", "120", "144", "165", "240", "360"),
                                    textvariable=target_var, width=11)),
        opt_row("Juego (.exe, vacío = automático):", lambda fr: ttk.Entry(fr, textvariable=game_var, width=16)),
        opt_row("Fuente de sensores:", mk_combo, "sens"),
        opt_row("RAM esperada (MT/s):",
                lambda fr: ttk.Combobox(fr, values=(TARGET_AUTO_LABEL, "2666", "3200", "3600", "4800", "5200", "5600",
                                                    "6000", "6400", "7200", "8000"), textvariable=exp_var, width=11), "ram"),
        opt_row("Test de RAM — minutos:", lambda fr: ttk.Spinbox(fr, from_=RAMTEST_MIN_MINUTES, to=240, width=5, textvariable=ramtest_min_var), "ram"),
        opt_row("Test de RAM — % de la memoria libre:", lambda fr: ttk.Spinbox(fr, from_=30, to=85, width=4, textvariable=ramtest_pct_var), "ram"),
        opt_row("Días de historial de errores:", lambda fr: ttk.Spinbox(fr, from_=1, to=90, width=4, textvariable=days_var), "hist"),
    ]

    def opt_check(text, var, sec):
        c = ttk.Checkbutton(sections[sec][0], text=text, variable=var)
        sections[sec][1].append(c)
        return c
    theme_var = tk.StringVar(value=ST.get("theme") if ST.get("theme") in THEMES else THEMES[0])
    opt_row("Tema:", lambda fr: ttk.Combobox(fr, values=THEMES, textvariable=theme_var, state="readonly", width=10), "vista")
    tray_var = tk.BooleanVar(value=bool(ST.get("tray", True)))
    opt_check("Al minimizar, ir a la bandeja", tray_var, "vista")
    ask_admin_var = tk.BooleanVar(value=bool(ST.get("ask_admin", True)))
    opt_check("Pedir permiso de administrador al abrir", ask_admin_var, "vista")
    autostart_var = tk.BooleanVar(value=bool(ST.get("autostart", False)))
    opt_check("Iniciar con Windows", autostart_var, "vista").configure(
        command=lambda: on_autostart())
    upd_fr = ttk.Frame(sections["upd"][0])
    upd_fr._full = True
    sections["upd"][1].append(upd_fr)
    upd_note = ttk.Label(upd_fr, text="Tenés la versión %s." % VERSION, wraplength=px(760), justify="left")
    upd_note.pack(fill="x")
    upd_b1 = ttk.Frame(upd_fr)
    upd_b1.pack(fill="x", pady=(px(6), 0))
    upd_btn_inst = ttk.Button(upd_b1, text="Instalar", image=I("download", 16, gap=6), compound="left",
                              command=lambda: upd_install())
    ttk.Button(upd_b1, text="Buscar ahora", image=I("refresh", 16, gap=6), compound="left",
               command=lambda: upd_scan(force_online=True)).pack(side="left", padx=(0, px(8)))
    ttk.Button(upd_b1, text="Instalar desde archivo…", image=I("folder-open", 16, gap=6), compound="left",
               command=lambda: upd_from_file()).pack(side="left")
    upd_b2 = ttk.Frame(upd_fr)
    upd_b2.pack(fill="x", pady=(px(8), 0))
    ttk.Label(upd_b2, text="Versiones guardadas:").pack(side="left")
    upd_ver_var = tk.StringVar(value="")
    upd_ver_cb = ttk.Combobox(upd_b2, textvariable=upd_ver_var, state="readonly", width=16, values=[])
    upd_ver_cb.pack(side="left", padx=px(6))
    ttk.Button(upd_b2, text="Volver a esta versión", image=I("history", 16, gap=6), compound="left",
               command=lambda: upd_rollback()).pack(side="left")
    upd_info = ttk.Label(upd_fr, foreground=note_fg, wraplength=px(760), justify="left",
                         text=("Busca versiones nuevas al abrir el programa (en GitHub, una vez por día, y en tu carpeta "
                               "Descargas). " if UPDATE_REPO else "Busca versiones nuevas en tu carpeta Descargas al "
                               "abrir el programa o el panel. ") + "Antes de instalar guarda la versión actual en "
                               "%s (las últimas %d), para poder volver atrás." % (os.path.join(DATA_ROOT or "", "versiones"),
                                                                                  UPDATE_KEEP))
    upd_info.pack(fill="x", pady=(px(8), 0))
    gm_auto_var = tk.BooleanVar(value=bool(ST.get("gm_auto", True)))
    meas_net_var = tk.BooleanVar(value=bool(ST.get("meas_net", True)))
    gm_fr = ttk.Frame(sections["gm"][0])
    gm_fr._full = True
    sections["gm"][1].append(gm_fr)
    ttk.Checkbutton(gm_fr, text="Prender el modo juego al medir un juego (y apagarlo al terminar)",
                    variable=gm_auto_var).pack(anchor="w")
    ttk.Label(gm_fr, text="Ajustes de Windows para juegos:", font=(base_font, 9, "bold")).pack(anchor="w",
                                                                                              pady=(px(8), px(2)))
    gm_set_fr = ttk.Frame(gm_fr)
    gm_set_fr.pack(fill="x")
    gm_b = ttk.Frame(gm_fr)
    gm_b.pack(fill="x", pady=(px(6), 0))
    gm_fix_btn = ttk.Button(gm_b, text="Corregir los que faltan", image=I("bolt", 16, gap=6), compound="left",
                            command=lambda: gm_settings_fix_ui())
    gm_fix_btn.pack(side="left", padx=(0, px(8)))
    ttk.Button(gm_b, text="Deshacer mis cambios", image=I("arrow-back-up", 16, gap=6), compound="left",
               command=lambda: gm_settings_undo_ui()).pack(side="left")
    ttk.Label(gm_fr, foreground=note_fg, justify="left", text=(
        "El modo juego (en el panel de la bandeja) pausa Windows Update, la Optimización de distribución y la búsqueda "
        "de Windows, libera la RAM de navegadores y programas de fondo, y saca el plan de energía de 'ahorro'. Al "
        "apagarlo, todo vuelve a como estaba. No sube los FPS: busca menos tirones. Medí una partida con y otra sin "
        "él para comparar.")).pack(fill="x", pady=(px(8), 0))
    vista_note = ttk.Label(sections["vista"][0], foreground=note_fg,
                           text="El cambio de tema se ve al volver a abrir el programa. Bandeja: al minimizar, la ventana "
                                "queda como ícono al lado del reloj. Permiso de administrador: hace falta para medir juegos "
                                "y varias funciones. Iniciar con Windows: arranca en la bandeja y la X solo oculta la "
                                "ventana (para cerrarlo: Salir en el panel).")
    sections["vista"][1].append(vista_note)
    opt_row("Indicador en pantalla:", lambda fr: ttk.Combobox(fr, values=HUD_MODES, textvariable=hud_var,
                                                              state="readonly", width=30), "hud")
    opt_row("Esquina:", lambda fr: ttk.Combobox(fr, values=HUD_CORNERS, textvariable=hud_corner_var,
                                                state="readonly", width=20), "hud")
    opt_row("Tamaño:", lambda fr: ttk.Combobox(fr, values=size_names, textvariable=hud_size_var,
                                               state="readonly", width=8), "hud")
    hud_note = ttk.Label(sections["hud"][0], foreground=note_fg,
                         text="Con dos pantallas va en la que no está el juego. 'Fijo' en la misma pantalla que el juego "
                              "puede sumar latencia (Windows pasa a mezclar la imagen); en ese caso te avisa.")
    sections["hud"][1].append(hud_note)

    cc_var = tk.BooleanVar(value=bool(ST.get("cc_on")))
    cc_dir_var = tk.StringVar(value=ST.get("cc_dir", ""))
    co_var = tk.StringVar(value=ST.get("co_values", ""))

    def cc_settings():
        return {"on": bool(cc_var.get()), "dir": cc_dir_var.get().strip(), "co": co_var.get()}

    def on_cc_toggle():
        if cc_var.get() and not cc_dir_var.get().strip():
            found = find_corecycler_dir()
            if found:
                cc_dir_var.set(found)
                say("CoreCycler encontrado en: %s" % found)
            else:
                say("No encontré CoreCycler en Descargas, Escritorio, Documentos ni en C:\\ o D:\\. Elegí la carpeta "
                    "con el botón 'Elegir…'.")

    def on_cc_pick():
        from tkinter import filedialog
        d_ = filedialog.askdirectory(parent=adv, title="Carpeta de CoreCycler",
                                     initialdir=cc_dir_var.get() or os.path.expanduser("~"))
        if d_:
            cc_dir_var.set(os.path.normpath(d_))
            if not corecycler_logs_dir(d_):
                say("En esa carpeta no hay registros de CoreCycler todavía (se guardan en su subcarpeta 'logs').")

    def on_cc_view():
        cfg = cc_settings()
        lp = latest_corecycler_log(cfg["dir"]) if cfg["dir"] else None
        if not lp:
            say("No hay registros de CoreCycler de los últimos 14 días%s." % (
                " en " + cfg["dir"] if cfg["dir"] else " (elegí la carpeta primero)"))
            return
        try:
            res = parse_corecycler_log(lp)
        except Exception as e:
            say("No se pudo leer %s: %s" % (lp, e))
            return
        say("CoreCycler — %s" % os.path.basename(lp))
        for sev_, t_, d_, a_ in corecycler_findings(res, S.get("events"), parse_co_values(cfg["co"]), cfg["dir"]):
            say("[%s] %s — %s" % (sev_, t_, d_) + (("\n      → " + a_) if a_ else ""))


    def mk_cc_dir(fr):
        box = ttk.Frame(fr)
        ttk.Entry(box, textvariable=cc_dir_var, width=22).pack(side="left")
        ttk.Button(box, text="Elegir…", command=on_cc_pick).pack(side="left", padx=(px(4), px(0)))
        return box
    opt_row("Carpeta:", mk_cc_dir, "cc")
    chk_cc = ttk.Checkbutton(sections["cc"][0], text="Leer el registro de CoreCycler en los informes", variable=cc_var,
                             command=on_cc_toggle)
    sections["cc"][1].append(chk_cc)
    opt_row("Tus valores actuales (opcional):",
            lambda fr: ttk.Entry(fr, textvariable=co_var, width=24), "cc")
    btn_cc = ttk.Button(sections["cc"][0], text="Ver resultado de CoreCycler", command=on_cc_view)
    sections["cc"][1].append(btn_cc)
    cc_note = ttk.Label(sections["cc"][0], foreground=note_fg,
                        text="Lee solo el registro más nuevo (últimos 14 días). Valores en orden Core 0, 1, 2…, por ejemplo: "
                             "-10 -5 -15 -5 -15 -10. "
                             "Con ellos te digo el número exacto al que subir un núcleo que falle.")
    sections["cc"][1].append(cc_note)
    if ST.get("cc_on"):
        toggle_expert(True)
    opt_check("Carga sintética de CPU en 'Solo sensores' (máx. 30 min)", stress_var, "sens")
    cmb_source = cmb_holder["c"]

    def close_adv():
        try:
            save_settings(current_settings())
        except Exception:
            log_event("WARN", "No se pudieron guardar los ajustes al cerrar Opciones avanzadas", sys.exc_info())
        adv.withdraw()

    def open_adv():
        """Abre (o trae al frente) la ventana de opciones, del tamaño justo y dentro de la pantalla."""
        if adv.state() == "withdrawn":
            gm_settings_refresh()
            l_s, t_s, r_s, b_s = scr(root)
            sw, sh = r_s - l_s, b_s - t_s
            wd = min(px(820), int(sw * 0.92))
            adv_reflow(wd - px(24))
            adv.update_idletasks()
            ht = min(adv_body.winfo_reqheight() + px(8), sh - px(80))
            x = min(max(l_s, root.winfo_x() + px(40)), r_s - wd)
            y = min(max(t_s, root.winfo_y() + px(40)), b_s - ht - px(60))
            adv.geometry("%dx%d+%d+%d" % (wd, ht, max(l_s, x), max(t_s, y)))
            if DK and IS_WINDOWS:   # el marco de Windows existe recién al mostrarse: se muestra transparente,
                show_dark(adv, adv.deiconify)     # se oscurece y después se ve (sin destello claro)
            else:
                adv.deiconify()
            adv.after(150, fit_adv)
        adv.lift()
        adv.focus_set()
    def fit_adv():
        """Ajusta el alto al contenido ya acomodado (sin pasarse de la pantalla)."""
        adv.update_idletasks()
        ht = min(adv_body.winfo_reqheight() + px(8), adv.winfo_screenheight() - px(80))
        if abs(ht - adv.winfo_height()) > px(4):
            adv.geometry("%dx%d" % (adv.winfo_width(), ht))
    adv.protocol("WM_DELETE_WINDOW", close_adv)
    adv_toggle.configure(command=open_adv)
    adv_toggle.grid_remove()
    bot_r.grid_remove()
    foot_set([("l", lambda: adv_toggle.cget("text"), "settings", adv_toggle.invoke),
              ("r", lambda: det_btn.cget("text"), "file-text", det_btn.invoke),
              ("r", lambda: rep_btn.cget("text"), "bug", rep_btn.invoke)])

    # ---- PC Manager: ventana aparte, creada la primera vez que se abre; solo lee datos al abrir o al tocar Actualizar
    PCM = {"win": None, "prev": None, "reading": False, "w": {}, "cols": None, "job": None}
    LVL_COL = ({"ok": "#39ff88", "warn": "#ffb000", "bad": "#ff5c5c", "na": DARK["muted"]} if DK else
               {"ok": "#1f9d55", "warn": "#b36b00", "bad": "#c0392b", "na": "#666666"})
    LVL_MARK = {"ok": "●", "warn": "▲", "bad": "✖", "na": "·"}
    PBG = DARK["bg"] if DK else root.cget("bg")
    PSURF = DARK["surf"] if DK else "#ffffff"
    PFG = DARK["fg"] if DK else "#1d1d1b"
    PMUT = DARK["muted"] if DK else "#5f5e5a"
    PLINE = DARK["surf2"] if DK else "#dddcd6"
    if DK:
        try:
            style.configure("TNotebook", background=DARK["bg"], bordercolor=DARK["border"], tabmargins=(0, 0, 0, 0))
            style.configure("TNotebook.Tab", background=DARK["bg"], foreground=DARK["muted"], bordercolor=DARK["border"],
                            lightcolor=DARK["bg"], padding=(px(12), px(5)))
            style.map("TNotebook.Tab", background=[("selected", DARK["surf"])],
                      foreground=[("selected", DARK["neon"]), ("disabled", DARK["disabled"])])
        except Exception:
            pass

    # ---- pestaña Limpieza
    CL = {"targets": clean_targets(), "scan": None, "vars": {}, "rows": {}, "busy": False, "cancel": None,
          "auto": False, "w": {}}
    STP = {"entries": [], "w": {}}
    if DK:
        try:
            style.configure("Treeview", background=DARK["surf"], fieldbackground=DARK["surf"], foreground=DARK["fg"],
                            bordercolor=DARK["border"], rowheight=px(24))
            style.map("Treeview", background=[("selected", "#24476b")], foreground=[("selected", DARK["fg"])])
            style.configure("Treeview.Heading", background=DARK["head"], foreground=DARK["muted"],
                            bordercolor=DARK["border"], relief="flat")
            style.map("Treeview.Heading", background=[("active", DARK["surf2"])])
        except Exception:
            pass
    else:
        try:
            style.configure("Treeview", rowheight=px(24))
        except Exception:
            pass

    def cl_build(tab):
        tab.columnconfigure(0, weight=1)
        intro = tk.Label(tab, text="Elegí qué limpiar. Primero se mide cuánto se libera; no se borra nada hasta que tocás "
                         "\"Limpiar\". Lo que esté en uso se saltea.", bg=PBG, fg=PFG, font=(base_font, 10),
                         justify="left", anchor="w")
        intro.grid(row=0, column=0, sticky="ew")
        lst = tk.Frame(tab, bg=PBG)
        lst.grid(row=1, column=0, sticky="ew", pady=(px(10), px(0)))
        lst.columnconfigure(0, weight=1)
        adm_ = is_admin()
        for i, t in enumerate(CL["targets"]):
            v = tk.BooleanVar(value=t["default"] and (adm_ or not t["admin"]))
            CL["vars"][t["key"]] = v
            cb = tk.Checkbutton(lst, text=t["name"], variable=v, bg=PBG, fg=PFG, selectcolor=PSURF,
                                activebackground=PBG, activeforeground=PFG, font=(base_font, 10, "bold"), anchor="w",
                                bd=0, highlightthickness=0, command=cl_total)
            cb.grid(row=2 * i, column=0, sticky="w", pady=(px(6), px(0)))
            sz = tk.Label(lst, text="…", bg=PBG, fg=PFG, font=(base_font, 10, "bold"), anchor="e")
            sz.grid(row=2 * i, column=1, sticky="e", pady=(px(6), px(0)))
            ds = tk.Label(lst, text=t["desc"], bg=PBG, fg=PMUT, font=(base_font, 9), justify="left", anchor="w")
            ds.grid(row=2 * i + 1, column=0, columnspan=2, sticky="ew", padx=(px(24), px(0)))
            if t["admin"] and not adm_:
                cb.configure(state="disabled")
            CL["rows"][t["key"]] = (cb, sz, ds)
        nt = tk.Label(tab, text=CLEAN_NOT_TOUCHED, bg=PBG, fg=PMUT, font=(base_font, 8), justify="left", anchor="w")
        nt.grid(row=2, column=0, sticky="ew", pady=(px(10), px(0)))
        foot = tk.Frame(tab, bg=PBG)
        foot.grid(row=3, column=0, sticky="ew", pady=(px(12), px(0)))
        foot.columnconfigure(0, weight=1)
        st = tk.Label(foot, text="", bg=PBG, fg=PMUT, font=(base_font, 9), anchor="w", justify="left")
        st.grid(row=0, column=0, columnspan=4, sticky="ew")
        pb = ttk.Progressbar(foot, mode="determinate", maximum=1000)
        pb.grid(row=1, column=0, sticky="ew", pady=(px(4), px(0)))
        b_scan = ttk.Button(foot, text="Medir de nuevo", command=cl_scan, image=I("refresh", 16, gap=6),
                            compound="left")
        b_scan.grid(row=1, column=1, sticky="e", padx=(px(8), px(0)), pady=(px(4), px(0)))
        b_go = ttk.Button(foot, text="Limpiar", command=lambda: cl_confirm_and_run(), image=I("brush", 16, gap=6),
                          compound="left")
        b_go.grid(row=1, column=2, sticky="e", padx=(px(8), px(0)), pady=(px(4), px(0)))
        b_cancel = ttk.Button(foot, text="Cancelar", command=lambda: CL["cancel"] and CL["cancel"].set())
        CL["w"] = {"intro": intro, "st": st, "pb": pb, "scan": b_scan, "go": b_go, "cancel": b_cancel, "nt": nt, "lst": lst}

    def cl_wrap(width):
        if not CL["w"]:
            return
        for _cb, _sz, ds in CL["rows"].values():
            ds.configure(wraplength=max(px(200), width - px(40)))
        CL["w"]["nt"].configure(wraplength=max(px(200), width - px(10)))
        CL["w"]["intro"].configure(wraplength=max(px(200), width - px(10)))
        if STP["w"]:
            STP["w"]["intro"].configure(wraplength=max(px(200), width - px(10)))
        CL["w"]["st"].configure(wraplength=max(px(200), width - px(10)))

    def cl_selected():
        sc = CL["scan"] or {}
        return [k for k, v in CL["vars"].items() if v.get() and not (sc.get(k) or {}).get("blocked")]

    def cl_total():
        if CL["busy"] or not CL["scan"]:
            return
        tot = sum(CL["scan"][k]["bytes"] for k in cl_selected() if k in CL["scan"])
        CL["w"]["st"].configure(text="Seleccionado: %s para liberar." % fmt_bytes(tot), fg=PFG)

    def cl_set_busy(on, label=""):
        CL["busy"] = on
        W = CL["w"]
        W["scan"].configure(state="disabled" if on else "normal")
        W["go"].configure(state="disabled" if on else "normal")
        if on:
            W["cancel"].grid(row=1, column=3, sticky="e", padx=(px(8), px(0)), pady=(px(4), px(0)))
            anim_pbar(W["pb"], 0, 0)
            W["st"].configure(text=label, fg=PMUT)
        else:
            W["cancel"].grid_forget()
        ensure_poll()

    def cl_scan():
        if CL["busy"]:
            return
        cl_set_busy(True, "Midiendo cuánto se puede liberar…")
        for _cb, sz, _ds in CL["rows"].values():
            sz.configure(text="…", fg=PFG)
        ev = threading.Event()
        CL["cancel"] = ev
        adm_ = is_admin()

        def work():
            try:
                r = clean_scan(CL["targets"], adm_, ev,
                               lambda i, n, name: q.put(("cl_prog", i, n, ("Midiendo: %s" % name) if name else "")))
                q.put(("cl_scan", r))
            except Cancelled:
                q.put(("cl_scan", "cancel"))
            except Exception:
                log_event("ERROR", "Limpieza: falló la medición", sys.exc_info())
                q.put(("cl_scan", None))
        threading.Thread(target=work, name="limpieza", daemon=True).start()

    def cl_scan_done(r):
        cl_set_busy(False)
        W = CL["w"]
        if r == "cancel" or r is None:
            W["st"].configure(text="Medición cancelada." if r == "cancel" else
                              "No se pudo medir. Detalle en error_log.txt.", fg=LVL_COL["warn"])
            CL["auto"] = False
            return
        CL["scan"] = r
        anim_pbar(W["pb"], 1000)
        for k, (cb, sz, _ds) in CL["rows"].items():
            x = r.get(k) or {}
            if x.get("blocked"):
                sz.configure(text=x["blocked"], fg=PMUT)
            else:
                sz.configure(text=fmt_bytes(x["bytes"]), fg=LVL_COL["warn"] if x["bytes"] >= 2 ** 30 else PFG)
        cl_total()
        if CL["auto"]:
            CL["auto"] = False
            cl_confirm_and_run()

    def cl_confirm_and_run():
        from tkinter import messagebox
        if CL["busy"]:
            return
        if not CL["scan"]:
            CL["auto"] = True
            cl_scan()
            return
        keys = cl_selected()
        tot = sum(CL["scan"][k]["bytes"] for k in keys)
        if not keys or tot <= 0:
            CL["w"]["st"].configure(text="No hay nada seleccionado para limpiar (o ya está todo limpio).", fg=PFG)
            return
        names = [t["name"] for t in CL["targets"] if t["key"] in keys]
        msg = "Se van a borrar unos %s de:\n\n• %s\n\nLo que esté en uso se saltea. ¿Limpiar ahora?" % (
            fmt_bytes(tot), "\n• ".join(names))
        if "recycle" in keys:
            msg += "\n\nOjo: la papelera vaciada no se puede recuperar."
        if not messagebox.askyesno("Limpiar", msg, parent=PCM["win"]):
            return
        cl_set_busy(True, "Limpiando…")
        ev = threading.Event()
        CL["cancel"] = ev
        targets, scan = CL["targets"], dict(CL["scan"])
        c_before = None
        try:
            c_before = shutil.disk_usage(os.environ.get("SystemDrive", "C:") + "\\").free
        except Exception:
            pass

        def work():
            t0 = time.time()

            def prog(d, n, name):
                eta = eta_seconds(d, n, t0)
                q.put(("cl_prog", d, n, ("Limpiando: %s" % name if name else "") +
                       ((" · faltan %s" % fmt_dur(eta)) if eta else "")))
            try:
                r = clean_run(targets, keys, scan, ev, prog)
                r["status"] = "ok"
            except Cancelled:
                r = {"status": "cancel"}
            except Exception:
                log_event("ERROR", "Limpieza: falló", sys.exc_info())
                r = {"status": "error"}
            r["c_before"] = c_before
            q.put(("cl_done", r))
        threading.Thread(target=work, name="limpieza", daemon=True).start()

    def cl_prog(d, n, label):
        W = CL["w"]
        if not W:
            return
        anim_pbar(W["pb"], int(1000 * d / max(n, 1)))
        if label:
            W["st"].configure(text=label, fg=PMUT)

    def cl_done(r):
        cl_set_busy(False)
        W = CL["w"]
        if r.get("status") == "cancel":
            W["st"].configure(text="Limpieza cancelada: lo que ya se borró, quedó borrado; el resto quedó igual.",
                              fg=LVL_COL["warn"])
        elif r.get("status") == "error":
            W["st"].configure(text="La limpieza falló. Detalle en error_log.txt.", fg=LVL_COL["bad"])
        else:
            txt_ = "Listo: se liberaron %s." % fmt_bytes(r["freed"])
            try:
                after = shutil.disk_usage(os.environ.get("SystemDrive", "C:") + "\\").free
                if r.get("c_before") is not None:
                    txt_ += " Libre en C: %.0f GB → %.0f GB." % (r["c_before"] / 2 ** 30, after / 2 ** 30)
            except Exception:
                pass
            if r.get("skipped"):
                txt_ += " %d archivo(s) estaban en uso y se saltearon (es normal)." % r["skipped"]
            W["st"].configure(text=txt_, fg=LVL_COL["ok"])
            say("PC Manager: " + txt_)
        CL["scan"] = None
        PCM["win"].after(400, cl_scan)          # volver a medir lo que quedó
        pcm_refresh()

    def pcm_ram_free():
        """Botón 'Liberar RAM' de la pestaña Estado."""
        if PCM.get("ram_busy") or PCM["reading"]:
            return
        if S["pm"] is not None:
            PCM["w"]["when"].configure(text="Mientras medís un juego no se libera RAM (podría causar tirones).")
            return
        PCM["ram_busy"] = True
        W = PCM["w"]
        W["opt"].configure(state="disabled")
        W["when"].configure(text="Liberando RAM…")
        W["pbar"].grid(row=0, column=2, sticky="e")
        W["pbar"].start(15)
        game_ = (S.get("fps") or {}).get("game")

        def work():
            try:
                q.put(("ram_done", ram_trim(extra_skip=[game_] if game_ else ())))
            except Exception as e:
                log_event("ERROR", "Liberar RAM falló", sys.exc_info())
                q.put(("ram_done", {"error": str(e)[:150]}))
        threading.Thread(target=work, name="liberar_ram", daemon=True).start()
        ensure_poll()

    def pcm_ram_done(r):
        PCM["ram_busy"] = False
        W = PCM["w"]
        W["pbar"].stop()
        W["pbar"].grid_forget()
        W["opt"].configure(state="normal")
        short = "no se pudo liberar RAM"
        if r.get("error"):
            msg = "No se pudo liberar RAM: %s" % r["error"]
        elif r.get("before") is not None and r.get("after") is not None:
            fr_ = max(0.0, r["before"] - r["after"])
            short = ("RAM liberada: %.1f GB" % (fr_ / 1024)) if fr_ >= 100 else "la RAM ya estaba liviana"
            msg = ("Liberados %.1f GB de RAM (%d programas). Los que la necesiten la van a recuperar de a poco; si un "
                   "programa vuelve a crecer mucho, cerralo y abrilo." % (fr_ / 1024, r["n"])) if fr_ >= 100 else (
                "La RAM ya estaba liviana: no había mucho para liberar.")
        else:
            msg = "Listo."
        say("PC Manager: " + msg)
        tray_notify(msg)
        PCM["ram_msg"] = short
        pcm_refresh()

    def pcm_optimize_all():
        """Botón 'Optimizar todo': va a Limpieza, mide si hace falta y pide confirmación con lo marcado."""
        PCM["nb"].select(1)
        cl_confirm_and_run()

    # ---- pestaña Inicio de Windows
    def stp_build(tab):
        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(1, weight=1)
        intro = tk.Label(tab, text="Programas que arrancan solos con Windows. Desactivar uno es lo mismo que en el Administrador "
                 "de tareas: no se borra nada, se aplica al próximo inicio y se puede volver a activar o deshacer.",
                 bg=PBG, fg=PFG, font=(base_font, 10), justify="left", anchor="w")
        intro.grid(row=0, column=0, sticky="ew")
        fr = tk.Frame(tab, bg=PBG)
        fr.grid(row=1, column=0, sticky="nsew", pady=(px(10), px(0)))
        fr.columnconfigure(0, weight=1)
        fr.rowconfigure(0, weight=1)
        tv = ttk.Treeview(fr, columns=("est", "name", "where", "note"), show="headings", height=10, selectmode="browse")
        for c_, t_, w_ in (("est", "Estado", 110), ("name", "Programa", 220), ("where", "Para", 130), ("note", "", 170)):
            tv.heading(c_, text=t_, anchor="w")
            tv.column(c_, width=px(w_), anchor="w", stretch=(c_ in ("name", "note")))
        tv.tag_configure("off", foreground=PMUT)
        sb_ = ttk.Scrollbar(fr, orient="vertical", command=tv.yview)
        tv.configure(yscrollcommand=sb_.set)
        tv.grid(row=0, column=0, sticky="nsew")
        sb_.grid(row=0, column=1, sticky="ns")
        foot = tk.Frame(tab, bg=PBG)
        foot.grid(row=2, column=0, sticky="ew", pady=(px(10), px(0)))
        foot.columnconfigure(0, weight=1)
        st = tk.Label(foot, text="", bg=PBG, fg=PMUT, font=(base_font, 9), anchor="w", justify="left")
        st.grid(row=0, column=0, sticky="ew")
        b_off = ttk.Button(foot, text="Desactivar", command=lambda: stp_toggle(False),
                           image=I("toggle-left", 16, gap=6), compound="left")
        b_on = ttk.Button(foot, text="Activar", command=lambda: stp_toggle(True),
                          image=I("toggle-right", 16, gap=6), compound="left")
        b_undo = ttk.Button(foot, text="Deshacer mis cambios", command=stp_undo, image=I("arrow-back-up", 16, gap=6),
                            compound="left")
        for i, b_ in enumerate((b_off, b_on, b_undo)):
            b_.grid(row=0, column=1 + i, sticky="e", padx=(px(8), px(0)))
        tv.bind("<Double-1>", lambda e: stp_toggle(None))
        STP["w"] = {"intro": intro, "tv": tv, "st": st, "undo": b_undo}

    def stp_load():
        try:
            STP["entries"] = pcm_startup_entries()
        except Exception:
            log_event("ERROR", "Inicio de Windows: no se pudo leer la lista", sys.exc_info())
            STP["entries"] = []
        tv = STP["w"]["tv"]
        sel = tv.selection()
        tv.delete(*tv.get_children())
        ents = sorted(STP["entries"], key=lambda e: (not e["on"], e["name"].lower()))
        STP["entries"] = ents
        for i, e in enumerate(ents):
            tv.insert("", "end", iid=str(i), values=("● Activo" if e["on"] else "○ Desactivado", e["name"], e["where"],
                                                     startup_note(e)), tags=() if e["on"] else ("off",))
        if sel and sel[0] in tv.get_children():
            tv.selection_set(sel[0])
        n_on = sum(1 for e in ents if e["on"])
        ch = startup_changes_load()
        STP["w"]["undo"].configure(text="Deshacer mis cambios (%d)" % len(ch), state="normal" if ch else "disabled")
        if not IS_WINDOWS:
            STP["w"]["st"].configure(text="Solo disponible en Windows.")
        else:
            STP["w"]["st"].configure(text="%d activos de %d. Doble clic para cambiar uno." % (n_on, len(ents)), fg=PMUT)

    def stp_toggle(enable):
        tv = STP["w"]["tv"]
        sel = tv.selection()
        if not sel:
            STP["w"]["st"].configure(text="Elegí un programa de la lista.", fg=LVL_COL["warn"])
            return
        e = STP["entries"][int(sel[0])]
        if enable is None:
            enable = not e["on"]
        if enable == e["on"]:
            return
        if e["hive"] == "HKLM" and not is_admin():
            STP["w"]["st"].configure(text="'%s' es para todos los usuarios: hace falta abrir el programa como "
                                     "administrador para cambiarlo." % e["name"], fg=LVL_COL["warn"])
            return
        try:
            before = startup_set(e, enable)
            ch = startup_changes_load()
            ch.append({"name": e["name"], "hive": e["hive"], "sub": e["sub"], "val": e["val"],
                       "before": before.hex() if before is not None else None, "enable": enable,
                       "when": time.strftime("%Y-%m-%d %H:%M:%S")})
            startup_changes_save(ch)
            log_event("INFO", "Inicio de Windows: %s '%s'" % ("activado" if enable else "desactivado", e["name"]))
            stp_load()
            STP["w"]["st"].configure(text="'%s' %s. Se aplica la próxima vez que arranque Windows." % (
                e["name"], "activado" if enable else "desactivado"), fg=LVL_COL["ok"])
        except Exception:
            log_event("ERROR", "Inicio de Windows: no se pudo cambiar '%s'" % e["name"], sys.exc_info())
            STP["w"]["st"].configure(text="No se pudo cambiar '%s'. Detalle en error_log.txt." % e["name"],
                                     fg=LVL_COL["bad"])

    def stp_undo():
        from tkinter import messagebox
        ch = startup_changes_load()
        if not ch:
            return
        if not messagebox.askyesno("Deshacer", "¿Volver a dejar como estaban los %d cambio(s) que hiciste desde este "
                                   "programa?" % len(ch), parent=PCM["win"]):
            return
        fail = []
        for c in reversed(ch):
            if c["hive"] == "HKLM" and not is_admin():
                fail.append(c)
                continue
            try:
                startup_restore(c)
            except Exception:
                log_event("ERROR", "Inicio de Windows: no se pudo deshacer '%s'" % c.get("name"), sys.exc_info())
                fail.append(c)
        startup_changes_save(list(reversed(fail)))      # quedan solo los que no se pudieron deshacer
        stp_load()
        STP["w"]["st"].configure(text=("Cambios deshechos." if not fail else
                                       "Se deshizo lo que se pudo; %d necesitan abrir el programa como administrador."
                                       % len(fail)), fg=LVL_COL["ok"] if not fail else LVL_COL["warn"])

    def pcm_tab_changed(_e=None):
        i = PCM["nb"].index(PCM["nb"].select())
        if i == 1 and CL["scan"] is None and not CL["busy"]:
            cl_scan()
        elif i == 2:
            stp_load()

    # ---- Refrescar PC: ventana chica propia (se abre desde el panel de la bandeja, sin abrir el programa completo)
    RF = {"win": None, "busy": False, "vars": {}, "rows": {}, "hung": [], "cancel": None, "w": {}, "step": ""}

    def rf_open():
        if RF["win"] is not None:
            try:
                RF["win"].deiconify()
                RF["win"].lift()
                RF["win"].focus_force()
                return
            except Exception:
                RF["win"] = None
        win = tk.Toplevel(root)
        win.withdraw()
        win.title("Refrescar PC — " + APP_TITLE)
        win.configure(bg=PBG)
        win.resizable(False, False)
        try:
            win.attributes("-topmost", True)
        except Exception:
            pass
        RF["win"] = win
        fr = tk.Frame(win, bg=PBG, padx=px(16), pady=px(14))
        fr.pack(fill="both", expand=True)
        WRAP = px(470)
        tk.Label(fr, text="Refrescar PC", bg=PBG, fg=PFG, font=(base_font, 14, "bold"), anchor="w",
                 image=I("refresh", 22, gap=10), compound="left").pack(fill="x")
        tk.Label(fr, text=REFRESH_NOTE, bg=PBG, fg=PMUT, font=(base_font, 9), justify="left", anchor="w",
                 wraplength=WRAP).pack(fill="x", pady=(px(2), px(8)))
        adm_ = is_admin()
        for k, name, desc, dflt, need_adm in REFRESH_STEPS:
            row = tk.Frame(fr, bg=PBG)
            row.pack(fill="x", pady=(px(4), 0))
            v = tk.BooleanVar(value=dflt and (adm_ or not need_adm))
            RF["vars"][k] = v
            cb = tk.Checkbutton(row, text=name, variable=v, bg=PBG, fg=PFG, selectcolor=PSURF, activebackground=PBG,
                                activeforeground=PFG, font=(base_font, 10, "bold"), anchor="w", bd=0, highlightthickness=0)
            cb.pack(side="left")
            stl = tk.Label(row, text="", bg=PBG, fg=PMUT, font=(base_font, 9), anchor="e")
            stl.pack(side="right")
            dl = tk.Label(fr, text=desc + ("  (necesita administrador)" if need_adm and not adm_ else ""), bg=PBG,
                          fg=PMUT, font=(base_font, 9), justify="left", anchor="w", wraplength=WRAP - px(24))
            dl.pack(fill="x", padx=(px(24), 0))
            if need_adm and not adm_:
                cb.configure(state="disabled")
            RF["rows"][k] = (cb, stl, dl)
        RF["rows"]["hung"][1].configure(text="buscando…")
        foot = tk.Frame(fr, bg=PBG)
        foot.pack(fill="x", pady=(px(14), 0))
        st = tk.Label(foot, text="", bg=PBG, fg=PMUT, font=(base_font, 9), anchor="w", justify="left", wraplength=WRAP)
        st.pack(fill="x")
        pb = ttk.Progressbar(foot, mode="determinate", maximum=1000)
        pb.pack(fill="x", pady=(px(4), px(8)))
        bts = tk.Frame(foot, bg=PBG)
        bts.pack(fill="x")
        b_close = ttk.Button(bts, text="Cerrar", command=rf_close)
        b_close.pack(side="right")
        b_go = ttk.Button(bts, text="Refrescar", command=rf_start, image=I("refresh", 16, gap=6), compound="left")
        b_go.pack(side="right", padx=(0, px(8)))
        RF["w"] = {"st": st, "pb": pb, "go": b_go, "close": b_close}
        win.protocol("WM_DELETE_WINDOW", rf_close)
        win.bind("<Escape>", lambda e: rf_close())
        win.update_idletasks()
        W_, H_ = win.winfo_reqwidth(), win.winfo_reqheight()
        l_, t_, r_, b_ = work_area(win)
        win.geometry("+%d+%d" % (max(l_, r_ - W_ - px(360)), max(t_, b_ - H_ - px(40))))   # al lado del panel
        def show_():
            win.deiconify()
            win_no_taskbar(win, root)            # tampoco la ventanita de Refrescar PC (todavía invisible)
        if DK and IS_WINDOWS:
            show_dark(win, show_)
        else:
            show_()
        win.lift()
        rf_scan_hung()

    def rf_close():
        if RF["busy"]:
            RF["w"]["st"].configure(text="Esperá a que termine (o seguí usando la PC: te aviso al terminar).",
                                    fg=LVL_COL["warn"])
            RF["win"].withdraw()           # sigue trabajando; el aviso llega por la bandeja
            return
        w_ = RF["win"]
        RF["win"] = None
        if w_ is not None:
            w_.destroy()

    def rf_scan_hung():
        def work():
            try:
                q.put(("rf_hung", refresh_find_hung()))
            except Exception:
                log_event("WARN", "Refrescar: falló la búsqueda de programas colgados", sys.exc_info())
                q.put(("rf_hung", []))
        RF["scan"] = True
        threading.Thread(target=work, name="refrescar", daemon=True).start()
        ensure_poll()

    def rf_hung_done(lst):
        RF["scan"] = False
        RF["hung"] = lst
        if RF["win"] is None:
            return
        cb, stl, dl = RF["rows"]["hung"]
        if lst:
            names = ", ".join(sorted({(p.get("T") or p.get("N") or "?")[:40] for p in lst}))
            stl.configure(text="%d colgado(s)" % len(lst), fg=LVL_COL["warn"])
            dl.configure(text="Se van a cerrar: %s. Lo que no hayas guardado en esos programas se pierde." % names)
        else:
            stl.configure(text="ninguno ahora", fg=PMUT)

    def rf_start():
        if RF["busy"]:
            return
        keys = [k for k, v in RF["vars"].items() if v.get()]
        if not keys:
            RF["w"]["st"].configure(text="Marcá al menos una opción.", fg=LVL_COL["warn"])
            return
        RF["busy"] = True
        RF["w"]["go"].configure(state="disabled")
        anim_pbar(RF["w"]["pb"], 0, 0)
        for k in RF["rows"]:
            if k in keys:
                RF["rows"][k][1].configure(text="en espera", fg=PMUT)
        ev = threading.Event()
        RF["cancel"] = ev
        pids = [p["I"] for p in RF["hung"]]
        adm_, game_ = is_admin(), S["pm"] is not None

        def work():
            try:
                r = refresh_run(keys, pids, adm_, game_, ev, lambda i, n, k, st, det: q.put(("rf_step", i, n, k, st, det)))
                q.put(("rf_done", r))
            except Cancelled:
                q.put(("rf_done", None))
            except Exception:
                log_event("ERROR", "Refrescar PC falló", sys.exc_info())
                q.put(("rf_done", None))
        threading.Thread(target=work, name="refrescar", daemon=True).start()
        ensure_poll()

    def rf_quick():
        """Toque en 'Refrescar PC' del panel: el combo que no molesta (temporales, DNS, RAM, memoria en espera y hora),
        sin abrir ninguna ventana. Lo demás (Bluetooth, sonido, Explorador...) se elige con la flechita."""
        if RF["busy"]:
            return
        adm_ = is_admin()
        need = {s_[0] for s_ in REFRESH_STEPS if s_[4]}
        keys = [k for k in REFRESH_QUICK if adm_ or k not in need]
        RF["busy"] = True
        RF["quick"] = True
        RF["step"] = "Refrescando la PC…"
        ev = threading.Event()
        RF["cancel"] = ev
        game_ = S["pm"] is not None

        def work():
            try:
                r = refresh_run(keys, [], adm_, game_, ev, lambda i, n, k, st, det: q.put(("rf_step", i, n, k, st, det)))
                q.put(("rf_done", r))
            except Exception:
                log_event("ERROR", "Refrescar PC (rápido) falló", sys.exc_info())
                q.put(("rf_done", None))
        threading.Thread(target=work, name="refrescar", daemon=True).start()
        ensure_poll()
        hero_sub_update()

    RF_MARK = {"ok": ("listo", "ok"), "skip": ("omitido", "na"), "error": ("falló", "bad")}
    RF_ICO = {"ok": "circle-check", "skip": "circle-minus", "error": "circle-x"}

    def rf_step(i, n, k, st, det):
        name = next((s[1] for s in REFRESH_STEPS if s[0] == k), k)
        RF["step"] = "Refrescando la PC: %s (%d de %d)" % (name, min(i + 1, n), n) if st == "run" else RF["step"]
        hero_sub_update()
        if RF["win"] is None or k not in RF["rows"]:
            return
        anim_pbar(RF["w"]["pb"], int(1000 * i / max(n, 1)))
        stl = RF["rows"][k][1]
        if st == "run":
            stl.configure(text="haciendo…", fg=PFG)
            RF["w"]["st"].configure(text=name + "…", fg=PMUT)
        else:
            t_, lvl = RF_MARK.get(st, ("", "na"))
            col_ = LVL_COL[lvl] if lvl != "na" else PMUT
            stl.configure(text=t_ + ((" · " + det) if det else ""), fg=col_, image=I(RF_ICO.get(st, "circle-minus"), 13,
                                                                                    col_, gap=4), compound="left")

    def rf_done(r):
        RF["busy"] = False
        RF["step"] = ""
        if r is None:
            msg = "Refrescar PC no pudo terminar (detalle en error_log.txt)."
        else:
            ok_n = sum(1 for v in r.values() if v[0] == "ok")
            err_n = sum(1 for v in r.values() if v[0] == "error")
            msg = "PC refrescada: %d paso(s) hechos%s." % (ok_n, (", %d con error" % err_n) if err_n else "")
            if (r.get("bt") or ("",))[0] == "ok":
                msg += " " + REFRESH_BT_HINT
        say(msg)
        quick_ = RF.pop("quick", False)
        RF["last_msg"] = msg
        hero_sub_update(done=True)
        if not (quick_ and FLY.get("win") is not None):
            tray_notify(msg)
        if RF["win"] is not None:
            anim_pbar(RF["w"]["pb"], 1000)
            RF["w"]["st"].configure(text=msg + " Si algo sigue fallando, ahí sí conviene reiniciar.",
                                    fg=LVL_COL["ok"] if r else LVL_COL["bad"])
            RF["w"]["go"].configure(state="normal")
            RF["w"]["close"].configure(text="Listo")

    def hero_sub_update(done=False):
        """Subtítulo del botón Refrescar PC del panel: qué hace, cómo va o cómo terminó."""
        h_ = FLY.get("hero_sub")
        if h_ is None:
            return
        try:
            if not h_.winfo_exists():
                return
            if RF["busy"]:
                h_.configure(text=(RF.get("step") or "Refrescando la PC…").replace("Refrescando la PC: ", ""))
            elif done and RF.get("last_msg"):
                h_.configure(text=RF["last_msg"].split(" Tocá")[0])
                h_.after(6000, lambda: (not RF["busy"]) and h_.winfo_exists() and h_.configure(text=HERO_SUB))
            else:
                h_.configure(text=HERO_SUB)
        except Exception:
            pass
        fly_relayout()

    def tray_notify(msg, title=APP_TITLE):
        """Aviso de Windows desde el ícono de la bandeja, solo si la ventana principal no está a la vista."""
        ic = TRAY.get("icon")
        if ic is None:
            return
        try:
            if root.state() == "normal" and root.winfo_viewable():
                return
        except Exception:
            pass
        ic.notify(msg, title)

    def pcm_build():
        win = tk.Toplevel(root)
        win.withdraw()
        win.title("PC Manager — " + WINDOW_TITLE)
        win.configure(bg=PBG)
        win.protocol("WM_DELETE_WINDOW", win.withdraw)
        nb = ttk.Notebook(win)
        nb.pack(fill="both", expand=True, padx=px(10), pady=(px(10), px(0)))
        tab = tk.Frame(nb, bg=PBG, padx=px(12), pady=px(12))
        nb.add(tab, text="Estado de la PC", image=I("cpu", 15, gap=6), compound="left")
        t2 = tk.Frame(nb, bg=PBG, padx=px(12), pady=px(12))
        nb.add(t2, text="Limpieza", image=I("brush", 15, gap=6), compound="left")
        t3 = tk.Frame(nb, bg=PBG, padx=px(12), pady=px(12))
        nb.add(t3, text="Inicio de Windows", image=I("rocket", 15, gap=6), compound="left")
        PCM["nb"] = nb
        cl_build(t2)
        stp_build(t3)
        nb.bind("<<NotebookTabChanged>>", pcm_tab_changed)
        tab.columnconfigure(0, weight=1)
        tiles = tk.Frame(tab, bg=PBG)
        tiles.grid(row=0, column=0, sticky="ew")
        tw = []
        for i in range(4):
            f = tk.Frame(tiles, bg=PSURF)
            bar = tk.Frame(f, bg=LVL_COL["na"], height=max(3, px(3)))
            bar.pack(fill="x")
            inner = tk.Frame(f, bg=PSURF, padx=px(10), pady=px(8))
            inner.pack(fill="both", expand=True)
            lb = tk.Label(inner, text="", bg=PSURF, fg=PMUT, font=(base_font, 9), anchor="w")
            val = tk.Label(inner, text="…", bg=PSURF, fg=PFG, font=(base_font, 16, "bold"), anchor="w")
            sub = tk.Label(inner, text="", bg=PSURF, fg=PMUT, font=(base_font, 9), anchor="w")
            for x_ in (lb, val, sub):
                x_.pack(fill="x")
            meter = tk.Frame(inner, bg=DARK["trough"] if DK else "#e6e4dd", height=max(4, px(5)))
            fill = tk.Frame(meter, bg=LVL_COL["na"], height=max(4, px(5)))
            tw.append({"f": f, "bar": bar, "lb": lb, "val": val, "sub": sub, "meter": meter, "fill": fill})
        tk.Label(tab, text="Lo que más memoria usa ahora", bg=PBG, fg=PMUT, font=(base_font, 9, "bold"),
                 anchor="w").grid(row=1, column=0, sticky="ew", pady=(px(14), px(4)))
        tbl = tk.Frame(tab, bg=PBG)
        tbl.grid(row=2, column=0, sticky="ew")
        tbl.columnconfigure(0, weight=1)
        for c_, t_ in enumerate(("Programa", "RAM", "")):
            tk.Label(tbl, text=t_, bg=PBG, fg=PMUT, font=(base_font, 9), anchor="w" if c_ != 1 else "e").grid(
                row=0, column=c_, sticky="ew", padx=(px(0), px(14)))
        rows = []
        for r_ in range(6):
            rw = []
            for c_ in range(3):
                l_ = tk.Label(tbl, text="", bg=PBG, fg=PFG, font=(base_font, 10), anchor="w" if c_ != 1 else "e")
                l_.grid(row=1 + r_, column=c_, sticky="ew", padx=(px(0), px(14)), pady=px(2))
                rw.append(l_)
            rows.append(rw)
        adv_fr = tk.Frame(tab, bg=PSURF)
        adv_fr.grid(row=3, column=0, sticky="ew", pady=(px(14), px(0)))
        tk.Frame(adv_fr, bg=DARK["neon"] if DK else UI_ACCENT, width=max(3, px(3))).pack(side="left", fill="y")
        adv_txt = tk.Label(adv_fr, text="", bg=PSURF, fg=PFG, font=(base_font, 10), justify="left", anchor="w",
                           padx=px(10), pady=px(8))
        adv_txt.pack(side="left", fill="both", expand=True)
        foot = tk.Frame(tab, bg=PBG)
        foot.grid(row=4, column=0, sticky="ew", pady=(px(12), px(0)))
        foot.columnconfigure(1, weight=1)
        when_lbl = tk.Label(foot, text="", bg=PBG, fg=PMUT, font=(base_font, 9), anchor="w")
        when_lbl.grid(row=0, column=0, sticky="w")
        pbar = ttk.Progressbar(foot, mode="indeterminate", length=px(120))
        b_upd = ttk.Button(foot, text="Actualizar", command=pcm_refresh, image=I("refresh", 16, gap=6), compound="left")
        b_upd.grid(row=0, column=3, sticky="e", padx=(px(8), px(0)))
        b_opt = ttk.Button(foot, text="Liberar RAM", command=lambda: pcm_ram_free(), image=I("bolt", 16, gap=6),
                           compound="left")
        b_opt.grid(row=0, column=4, sticky="e", padx=(px(8), px(0)))
        note_l = tk.Label(tab, text="Los datos se leen al abrirla o al tocar Actualizar; el programa no queda vigilando en "
                 "segundo plano. 'Liberar RAM' les pide a los programas en segundo plano que devuelvan la memoria que no "
                 "usan (no cierra nada ni toca el programa que tenés adelante, como un juego).", bg=PBG, fg=PMUT,
                 font=(base_font, 8), justify="left", anchor="w")
        note_l.grid(row=5, column=0, sticky="ew", pady=(px(10), px(0)))
        PCM["w"] = {"opt": b_opt, "note": note_l, "tiles": tw, "tiles_fr": tiles, "rows": rows, "adv": adv_txt, "when": when_lbl, "pbar": pbar,
                    "upd": b_upd, "tab": tab, "foot": foot}
        PCM["win"] = win
        win.bind("<Configure>", pcm_on_resize)
        pcm_layout(px(700))

    def pcm_layout(width):
        """4 cuadros por fila si entra; si no, 2 (notebooks o ventanas angostas)."""
        cols = 4 if width >= px(640) else 2
        W = PCM["w"]
        W["adv"].configure(wraplength=max(px(200), width - px(60)))
        W["note"].configure(wraplength=max(px(200), width - px(10)))
        cl_wrap(width)
        if cols == PCM["cols"]:
            return
        PCM["cols"] = cols
        for i in range(4):
            W["tiles_fr"].columnconfigure(i, weight=0, uniform="")
        for i, t_ in enumerate(W["tiles"]):
            t_["f"].grid_forget()
            t_["f"].grid(row=i // cols, column=i % cols, sticky="nsew", padx=(px(0) if i % cols == 0 else px(8), px(0)),
                         pady=(px(0) if i < cols else px(8), px(0)))
        for c_ in range(cols):
            W["tiles_fr"].columnconfigure(c_, weight=1, uniform="pcm")

    def pcm_on_resize(event):
        if event.widget is not PCM["win"]:
            return
        if PCM["job"]:
            PCM["win"].after_cancel(PCM["job"])
        PCM["job"] = PCM["win"].after(80, lambda w_=event.width: (PCM.update(job=None), pcm_layout(w_ - px(44))))

    def pcm_show(res):
        W = PCM["w"]
        for t_, (lab, val, sub, lvl, frac) in zip(W["tiles"], res["tiles"]):
            col = LVL_COL.get(lvl, LVL_COL["na"])
            t_["bar"].configure(bg=col)
            t_["lb"].configure(text=lab)
            anim_number(t_["val"], val)
            t_["sub"].configure(text=("%s %s" % (LVL_MARK.get(lvl, ""), sub)).strip(), fg=col if lvl != "na" else PMUT)
            if frac is not None:
                t_["meter"].pack(fill="x", pady=(px(6), px(0)))
                anim_fill(t_["fill"], frac / 100.0)
                t_["fill"].configure(bg=col)
            else:
                t_["meter"].pack_forget()
        for i, rw in enumerate(W["rows"]):
            if i < len(res["rows"]):
                name, ram_, note, lvl = res["rows"][i]
                rw[0].configure(text=name)
                rw[1].configure(text=ram_)
                rw[2].configure(text=note, fg=LVL_COL["warn"] if lvl == "warn" else PMUT)
            else:
                for l_ in rw:
                    l_.configure(text="")
        W["adv"].configure(text="Qué conviene:\n" + "\n".join("• " + a for a in res["advice"]))
        W["when"].configure(text="Leído a las %s" % time.strftime("%H:%M:%S"))

    def pcm_refresh():
        if PCM["reading"] or PCM["win"] is None:
            return
        PCM["reading"] = True
        W = PCM["w"]
        W["upd"].configure(state="disabled")
        W["when"].configure(text="Leyendo el estado de la PC…")
        W["pbar"].grid(row=0, column=2, sticky="e")
        W["pbar"].start(15)
        prev, pid = PCM["prev"], os.getpid()

        def work():
            try:
                res = pcm_analyze(pcm_collect(), prev, pid)
            except Exception:
                log_event("ERROR", "PC Manager: falló la lectura", sys.exc_info())
                res = None
            q.put(("pcm", res))
        threading.Thread(target=work, name="pcmanager", daemon=True).start()
        ensure_poll()

    def pcm_done(res):
        PCM["reading"] = False
        W = PCM["w"]
        W["pbar"].stop()
        W["pbar"].grid_forget()
        W["upd"].configure(state="normal")
        if res is None:
            W["when"].configure(text="No se pudo leer el estado. Detalle en error_log.txt.")
            return
        PCM["prev"] = res["groups"]
        pcm_show(res)
        rm_ = PCM.pop("ram_msg", None)
        if rm_:
            W["when"].configure(text="Leído a las %s · %s" % (time.strftime("%H:%M:%S"), rm_))
        win = PCM["win"]          # con los textos ya puestos: que entre todo (sin pasarse de la pantalla)
        win.update_idletasks()
        need = min(win.winfo_reqheight() + px(12), win.winfo_screenheight() - px(80))
        if need > win.winfo_height():
            win.geometry("%dx%d" % (win.winfo_width(), need))

    def open_pcm():
        if PCM["win"] is None:
            pcm_build()
        win = PCM["win"]
        if win.state() == "withdrawn":
            l_s, t_s, r_s, b_s = scr(root)
            sw_, sh_ = r_s - l_s, b_s - t_s
            wd = min(px(760), int(sw_ * 0.92))
            pcm_layout(wd - px(44))
            win.update_idletasks()
            ht = min(win.winfo_reqheight() + px(20), sh_ - px(80))
            x = min(max(l_s, root.winfo_x() + px(60)), max(l_s, r_s - wd))
            y = min(max(t_s, root.winfo_y() + px(60)), max(t_s, b_s - ht - px(60)))
            win.geometry("%dx%d+%d+%d" % (wd, ht, x, y))
            if DK and IS_WINDOWS:
                show_dark(win, win.deiconify)
            else:
                win.deiconify()
            pcm_refresh()
        win.lift()
        win.focus_set()

    def current_settings():
        st = dict(ST)
        tv = target_var.get().strip()
        st["target"] = int(tv) if tv.isdigit() and 20 <= int(tv) <= 1000 else 0
        st["theme"] = theme_var.get()
        st["tray"] = bool(tray_var.get())
        st["autostart"] = bool(autostart_var.get())
        st["ask_admin"] = bool(ask_admin_var.get())
        st["gm_auto"] = bool(gm_auto_var.get())
        st["meas_net"] = bool(meas_net_var.get())
        st["hud_mode"] = hud_var.get()
        st["hud"] = hud_var.get() != HUD_MODES[2]
        st["hud_corner"] = hud_corner_var.get()
        st["hud_size"] = hud_size_var.get()
        st["cc_on"] = bool(cc_var.get())
        st["cc_dir"] = cc_dir_var.get().strip()
        st["co_values"] = co_var.get().strip()
        for k, var in (("days", days_var), ("ram_min", ramtest_min_var), ("ram_pct", ramtest_pct_var)):
            try:
                st[k] = int(var.get())
            except Exception:
                pass
        st["game"] = game_var.get().strip()
        st["source"] = source_var.get()
        ev_ = exp_var.get().strip()
        st["expected"] = ev_ if ev_.isdigit() and 1600 <= int(ev_) <= 12000 else TARGET_AUTO_LABEL
        return st

    def say(msg):
        m_ = (msg or "").strip()
        if m_ and not m_.startswith(("»", "•", "Python ", "Registro de errores:")):
            msg_var.set(m_.split("\n")[0])
        txt.insert("end", msg + "\n")
        if int(txt.index("end-1c").split(".")[0]) > 3000:     # tope: no crece sin límite
            txt.delete("1.0", "1001.0")
        txt.see("end")

    def set_status():
        d = S["deps"] or {}
        if S["sensors_ok"] and S["reader"]:
            sens = "listos (%s)" % S["reader"].name
        elif S.get("lhm_pending"):
            sens = "se conectan al medir"
        else:
            sens = "sin temperatura del CPU (abrí HWiNFO)"
        parts = ["Sensores: %s" % sens,
                 "Administrador: %s" % ("sí" if is_admin() else "no")]
        if LOG_IS_ALTERNATE or LOG_PATH is None:
            parts.append(_where_log())
        parts.append("Carpeta: %s" % (DATA_ROOT or "no disponible"))
        status_var.set(" | ".join(parts))
        items = []
        if S["sensors_ok"] and S["reader"]:
            items.append(("Sensores: %s" % S["reader"].name, "ok", "circle-check", None))
        elif S.get("hw_proc") and not S.get("hw_open"):
            items.append(("HWiNFO sin memoria compartida", "warn", "alert-triangle", sensors_help))
        elif S.get("lhm_pending"):
            items.append(("Sensores al medir", "info", "clock", sensors_help))
        else:
            items.append(("Sin temperatura del CPU", "warn", "alert-triangle", sensors_help))
        items.append(("Administrador", "ok", "circle-check", None) if is_admin() else
                     ("Sin administrador", "warn", "alert-triangle", None))
        if GM["on"]:
            items.append(("Modo juego", "info", "device-gamepad-2", None))
        if LOG_IS_ALTERNATE or LOG_PATH is None:
            items.append(("Registro de errores en otra carpeta", "warn", "file-text", lambda: details_show(True)))
        set_chips(items)

    # ---- tareas en segundo plano
    def bg(fn, label, done_msg=None):
        if S["busy"]:
            say("Hay otra tarea en curso; esperá a que termine.")
            return
        S["busy"] = True
        ensure_poll()
        ev = threading.Event()
        S["bg_cancel"] = ev
        S["handoff"] = False
        say("» %s ..." % label)
        prog_show(label + "...", det=False)

        def runner():
            status = "ok"
            try:
                fn()
                if ev.is_set():
                    status = "cancel"
            except Cancelled:
                status = "cancel"
            except Exception:
                status = "error"
                log_event("ERROR", "Falló la tarea: %s" % label, sys.exc_info())
                q.put(("log", "Error en '%s'. Detalle en error_log.txt." % label))
            finally:
                q.put(("idle", status, label, done_msg))
        threading.Thread(target=runner, name="tarea", daemon=True).start()

    def allow_cancel():
        """Desde la tarea en curso: habilitar el botón Cancelar."""
        P(op="cancelable")

    def cancelled():
        ev = S.get("bg_cancel")
        return ev is not None and ev.is_set()

    def task_startup(pref):
        if DATA_ROOT_NOTE:
            q.put(("log", DATA_ROOT_NOTE))
        clean_temporales(max_age_s=86400)
        try:
            t0 = time.time()

            def mig_prog(done, total, i, n):
                if i == 0 and done == 0:
                    allow_cancel()
                e_ = eta_seconds(done, total, t0)
                P(det=True, pct=100.0 * done / total, title="Copiando tus archivos a %s — %d %%" % (DATA_ROOT, 100.0 * done / total),
                  detail="Archivo %d de %d%s" % (min(i + 1, n), n, (" · faltan %s" % fmt_dur(e_)) if e_ is not None else ""))
            res = migrate_legacy(lambda m_: q.put(("log", m_)), progress=mig_prog, cancel=S.get("bg_cancel"))
            P(det=False, title="Preparando...", detail="")
            for line in migration_message(res):
                q.put(("log", line))
        except Exception:
            log_event("ERROR", "Falló la migración de archivos", sys.exc_info())
            q.put(("log", "No se pudo completar la copia de tus archivos anteriores (detalle en error_log.txt). Siguen donde estaban."))
        if DATA_ROOT and not INSTALLED and not _same_dir(APP_DIR, DATA_ROOT):
            q.put(("log", "Sugerencia: guardá este programa (%s) dentro de %s para tener todo junto."
                   % (os.path.basename(__file__), DATA_ROOT)))
        task_sources(True, pref)
        try:
            left_ = gm_state_load()
            if left_:                                # quedó prendido (se cortó la luz, se cerró mal): se deshace
                game_mode_off(left_)
                q.put(("log", "El modo juego había quedado prendido: se volvió todo a como estaba."))
        except Exception:
            log_event("WARN", "No se pudo deshacer un modo juego anterior", sys.exc_info())
        try:
            pktmon_etl_cleanup()                     # archivo de captura de red que haya quedado (hasta 128 MB)
            if mn_cleanup_leftover():
                q.put(("log", "Había quedado prendida una medición de red (el programa se cerró mal): se apagó."))
        except Exception:
            log_event("WARN", "No se pudo revisar una medición de red anterior", sys.exc_info())
        try:                                         # monitor y driver de video: lecturas instantáneas, una vez al abrir
            q.put(("alerts", monitor_hz_check(), gpu_driver_check()))
        except Exception:
            log_event("WARN", "No se pudieron revisar el monitor y el driver de video", sys.exc_info())
        try:
            upd_scan(wait=True)                      # Descargas siempre; GitHub como mucho una vez por día
        except Exception:
            log_event("WARN", "No se pudo buscar actualizaciones", sys.exc_info())
        if IS_WINDOWS:
            try:
                if ST.get("icon_v") != ICON_V and icon_file_refresh():
                    ST["icon_v"] = ICON_V
                    try:
                        save_settings(dict(ST))
                    except Exception:
                        pass
                ex_ = autostart_exists()
                if ex_ and is_admin() and ST.get("autostart_v") != AUTOSTART_V:
                    ok_a, _m = autostart_enable()          # tarea vieja (30 s de espera): se actualiza una vez
                    if ok_a:
                        ST["autostart_v"] = AUTOSTART_V
                        try:
                            save_settings(dict(ST))           # que no se rehaga en cada inicio
                        except Exception:
                            pass
                        log_event("INFO", "Inicio con Windows actualizado: arranca %d s después de iniciar sesión"
                                  % AUTOSTART_DELAY_S)
                q.put(("autostart_state", ex_))
            except Exception:
                log_event("WARN", "No se pudo consultar el inicio con Windows", sys.exc_info())
        if IS_WINDOWS and TRAY["want"]:
            try:
                if not tray_available():
                    ok_, err_ = pip_install("pystray", lambda m_: q.put(("log", m_)))
                    if not ok_:
                        q.put(("log", "No se pudo instalar el ícono de la bandeja (%s); el programa sigue en la barra "
                                      "de tareas." % err_))
                if tray_available():
                    q.put(("tray_ready",))
            except Exception:
                log_event("WARN", "No se pudo preparar el ícono de la bandeja", sys.exc_info())

    def _probe(rd, opened):
        snap = {}
        if opened:
            try:
                snap = rd.snapshot()
            except Exception:
                log_event("ERROR", "Falló la lectura de %s" % rd.name, sys.exc_info())
        return {"opened": opened, "valid": has_valid_cpu_temp(snap), "n_cpu": sum(1 for k in snap if "cpu" in k[0].lower())}

    def task_sources(first, pref, need_lhm=False, quiet=False):
        """Elige la fuente de sensores. HWiNFO se consulta siempre (es liviano y no queda nada abierto).
        LibreHardwareMonitor (carga .NET) se abre solo si hace falta para una medición (need_lhm)."""
        if first:
            q.put(("log", "Python %s en %s" % (sys.version.split()[0], sys.platform)))
        P(detail="Buscando sensores...")
        S["hw_open"] = S["hw"].open()
        try:
            S["hw_proc"] = process_running(("hwinfo64.exe", "hwinfo32.exe", "hwinfo.exe", "hwinfoarm64.exe"))
        except Exception:
            S["hw_proc"] = False
        hw = _probe(S["hw"], S["hw_open"])
        lhm = {"opened": S["lhm_open"], "valid": False, "n_cpu": 0}
        want_lhm = pref == "LibreHardwareMonitor" or (pref == "Automática" and not hw["valid"])
        if want_lhm and need_lhm:
            if not S["lhm_open"]:
                P(detail="Preparando LibreHardwareMonitor (la primera vez puede instalarlo y tardar unos minutos)...")
                S["deps"] = ensure_dependencies(lambda m: q.put(("log", m)))
                if S["deps"]["hardwaremonitor"]:
                    S["lhm_open"] = S["lhm"].open()
                    if not S["lhm_open"]:
                        q.put(("log", "LibreHardwareMonitor no se pudo abrir: %s" % S["lhm"].error))
                else:
                    q.put(("log", "LibreHardwareMonitor no disponible: %s" % S["deps"]["hm_error"]))
            lhm = _probe(S["lhm"], S["lhm_open"])
        key, valid, msg = choose_source(pref, lhm, hw)
        S["active"] = key
        S["reader"] = {"lhm": S["lhm"], "hwinfo": S["hw"]}.get(key)
        S["sensors_ok"] = valid
        S["lhm_pending"] = want_lhm and not need_lhm
        if not quiet:
            q.put(("log", "HWiNFO: %s | temperatura válida: %s" % ("publicando datos" if S["hw_open"] else "no detectado",
                                                                  "sí" if hw["valid"] else "no")))
            if need_lhm and want_lhm:
                q.put(("log", "LibreHardwareMonitor: %s | temperatura válida: %s" % (
                    "abierto" if S["lhm_open"] else "no disponible", "sí" if lhm["valid"] else "no")))
            if msg and (need_lhm or pref == "HWiNFO"):
                q.put(("log", msg))
            if valid:
                q.put(("log", "Fuente de sensores: %s." % S["reader"].name))
            elif S["lhm_pending"]:
                q.put(("log", "HWiNFO no está publicando datos. Al medir se va a probar LibreHardwareMonitor "
                              "(o abrí HWiNFO en 'Solo sensores' con la memoria compartida activada)."))
            else:
                q.put(("log", "Para HWiNFO: abrilo en 'Solo sensores' y activá 'Compatibilidad con memoria compartida' "
                              "en sus ajustes. Para LibreHardwareMonitor: abrí el programa como administrador y, si hace falta, "
                              "instalá el driver PawnIO (winget install PawnIO; chequeo: %s)." % (
                                  {True: "presente", False: "no detectado", None: "desconocido"}[check_pawnio()])))
        q.put(("status",))

    def ensure_sensors(pref):
        """Desde la preparación de una medición: deja una fuente lista (abre LibreHardwareMonitor solo si hace falta)."""
        if S["sensors_ok"] and S["reader"] is not None:
            try:
                if has_valid_cpu_temp(S["reader"].snapshot()):
                    return True
            except Exception:
                pass
        task_sources(False, pref, need_lhm=True, quiet=False)
        return S["sensors_ok"]

    def release_sensors():
        """Cierra LibreHardwareMonitor cuando ya nada lo usa (HWiNFO no deja nada abierto)."""
        busy_ = (S["pm"] is not None or (S["monitor"] is not None and S["monitor"].is_alive())
                 or (S["ramtest"] is not None and S["ramtest"].is_alive()))
        if busy_ or not S["lhm_open"]:
            return
        try:
            S["lhm"].close()
        except Exception:
            log_event("WARN", "No se pudo cerrar LibreHardwareMonitor", sys.exc_info())
        S["lhm_open"] = False
        if S["reader"] is S["lhm"]:
            S["reader"] = None
            S["sensors_ok"] = False
            S["lhm_pending"] = True
        set_status()

    def task_dump():
        parts = []
        if not S["lhm_open"]:
            P(detail="Abriendo LibreHardwareMonitor para el volcado...")
            S["deps"] = ensure_dependencies(lambda m: q.put(("log", m)))
            if S["deps"]["hardwaremonitor"]:
                S["lhm_open"] = S["lhm"].open()
        for rd, opened in ((S["lhm"], S["lhm_open"]), (S["hw"], S["hw"].open())):
            if not opened:
                parts.append("%s: no disponible (%s)" % (rd.name, rd.error or "sin abrir"))
                continue
            try:
                parts.append(format_dump(rd.snapshot(), rd.name))
            except Exception:
                log_event("ERROR", "Falló el volcado de %s" % rd.name, sys.exc_info())
                parts.append("%s: error al leer (ver error_log.txt)" % rd.name)
        text = "\n\n".join(parts)
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path = None
        for d in (data_dir("informes"), tempfile.gettempdir()):
            try:
                pth = os.path.join(d, "sensores_%s.txt" % stamp)
                with open(pth, "w", encoding="utf-8") as f:
                    f.write(text)
                path = pth
                break
            except Exception:
                continue
        q.put(("dump", text, path))

    def window_since():
        if S["mark"]:
            return S["mark"], "desde la marca (%s)" % S["mark"].strftime("%H:%M:%S")
        d = max(1, int(days_var.get() or 7))
        return datetime.datetime.now() - datetime.timedelta(days=d), "últimos %d día(s)" % d

    def task_scan():
        info, err = collect_sysinfo()
        if info is None:
            q.put(("log", "No se pudo leer el sistema: %s" % err))
        else:
            S["sysinfo"] = info
            q.put(("log", "Sistema leído (%d módulo(s) de RAM)." % len(info["ram"])))
            q.put(("log", ram_summary_line(info)))
        since, desc = window_since()
        ev, err = collect_events(since)
        if ev is None:
            q.put(("log", "No se pudieron leer eventos: %s" % err))
        else:
            S["events"] = ev
            S["events_desc"] = desc
            q.put(("log", "Eventos %s: WHEA=%d, Kernel-Power 41=%d, BugCheck=%d" % (
                desc, len(ev["whea"]), len(ev["kp41"]), len(ev["bsod"]))))
            for line in event_detail_lines(ev):
                q.put(("log", line))

    def task_report(expected, cc=None):
        if S["sysinfo"] is None:
            info, _ = collect_sysinfo()
            S["sysinfo"] = info
        since, desc = window_since()
        ev, _ = collect_events(since)
        S["events"] = ev
        ctx = {"admin": is_admin(), "sensors_ok": S["sensors_ok"], "window_desc": desc,
               "source": S["reader"].name if S["reader"] else None,
               "ram_test_marked": (S["mark"] is not None) or (S["ram_summary"] is not None),
               "expected_mts": expected, "ram_test": S["ram_summary"], "fps": S["fps"], "prev_session": S["prev_session"]}
        if cc and cc.get("on"):
            ctx.update(cc_on=True, cc_dir=cc.get("dir", ""), co_values=parse_co_values(cc.get("co")))
            try:
                lp = latest_corecycler_log(cc.get("dir"))
                ctx["cc"] = parse_corecycler_log(lp) if lp else None
            except Exception as e:
                ctx["cc"] = {"error": str(e)}
                log_event("WARN", "No se pudo leer el registro de CoreCycler", sys.exc_info())
        mon_now = S["mon_summary"]
        m_ = S["monitor"]
        if m_ is not None and m_.is_alive():
            mon_now = m_.summary()
        if not ctx["sensors_ok"] and mon_now and mon_now.get("stats"):
            # LibreHardwareMonitor se cierra al terminar de medir; las lecturas de la medición siguen valiendo
            ctx["sensors_ok"], ctx["source"] = True, ctx["source"] or S.get("last_source")
        text, verdict = build_report(S["sysinfo"], ev, mon_now, ctx)
        S["verdict"] = verdict
        if mon_now and mon_now.get("series") and not S["session_dir"]:
            csv_path = write_series_csv(mon_now["series"])
            if csv_path:
                try:
                    dst = os.path.join(data_dir("informes"), os.path.basename(csv_path))
                    shutil.move(csv_path, dst)
                    csv_path = dst
                except Exception:
                    log_event("WARN", "No se pudo mover la serie a informes", sys.exc_info())
            text += "\n\nSERIE POR SEGUNDO (CPU/GPU): %s" % (csv_path or "no se pudo guardar el archivo")
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path = None
        fp_ = S["fps"]
        if fp_ and not fp_.get("error") and fp_.get("per_sec"):
            try:
                verdict2, findings2 = analyze(S["sysinfo"], ev, mon_now, ctx)
                html_text = build_html_report(fp_, verdict2, findings2, S["sysinfo"], S["prev_session"], fps_recommendations(fp_, S["sysinfo"]))
                hdir = S["session_dir"] or data_dir("informes")
                hp = os.path.join(hdir, "informe.html" if S["session_dir"] else "informe_juego_%s.html" % stamp)
                atomic_write_text(hp, html_text)
                S["last_html"] = hp
                text += "\n\nINFORME VISUAL: %s" % hp
            except Exception:
                log_event("ERROR", "No se pudo generar el informe visual", sys.exc_info())
        dirs_ = ([S["session_dir"]] if S["session_dir"] else []) + [data_dir("informes"), tempfile.gettempdir()]
        for d in dirs_:
            try:
                p = os.path.join(d, "informe.txt" if d == S["session_dir"] else "informe_diagnostico_%s.txt" % stamp)
                atomic_write_text(p, text)
                path = p
                break
            except Exception:
                continue
        q.put(("report", text, path))

    def on_scan():
        bg(task_scan, "Analizando sistema y eventos")

    def on_check():
        expected = int(exp_var.get()) if exp_var.get().strip().isdigit() else None    # None = automático
        cc_cfg = cc_settings()

        def task():
            allow_cancel()
            P(detail="Leyendo el sistema y los errores de Windows...")
            task_scan()
            if cancelled():
                return
            P(detail="Armando el informe...")
            task_report(expected, cc_cfg)
        bg(task, "Revisando la PC", done_msg="Chequeo de la PC terminado")

    def on_results():
        pth = S["last_html"] if S["last_html"] and os.path.exists(S["last_html"]) else find_latest_html()
        if pth:
            S["last_html"] = pth
            on_open_html()
        else:
            say("Todavía no hay informes de juegos. Usá 'Medir un juego'. Los informes de texto se guardan en: %s" % data_dir("informes"))
            on_open_sessions()

    def on_report():
        expected = int(exp_var.get()) if exp_var.get().strip().isdigit() else None    # None = automático
        cc_cfg = cc_settings()
        bg(lambda: task_report(expected, cc_cfg), "Armando el informe", done_msg="Informe listo")

    def on_mark():
        S["mark"] = datetime.datetime.now()
        say("Marca guardada: %s. Corré ahora el test externo; al terminar usá 'Generar informe'." % S["mark"].strftime("%H:%M:%S"))

    def on_ext():
        p = filedialog.askopenfilename(title="Elegí la herramienta externa (TestMem5, OCCT, CoreCycler...)",
                                       filetypes=[("Programas", "*.exe"), ("Todos", "*.*")])
        if p:
            try:
                subprocess.Popen([p], cwd=os.path.dirname(p))
                say("Herramienta lanzada: %s" % os.path.basename(p))
            except Exception:
                log_event("ERROR", "No se pudo lanzar la herramienta externa", sys.exc_info())
                say("No se pudo lanzar esa herramienta (ver error_log.txt). Probá abrirla a mano como administrador.")

    def on_monitor():
        m = S["monitor"]
        if m is not None and m.is_alive():
            m.stop_event.set()
            btn_mon.configure(state="disabled")
            return
        secs = 1800 if stress_var.get() else 0
        pref = source_var.get()

        def prep():
            if not ensure_sensors(pref):
                q.put(("log", "No hay una fuente con temperatura válida del CPU; no se puede registrar. Probá 'Volcar sensores' "
                              "o abrí HWiNFO."))
                return
            P(op="handoff")
            q.put(("monitor_start", secs))
        bg(prep, "Preparando los sensores")

    def start_monitor(secs):
        S["monitor"] = Monitor(S["reader"], q, stress_seconds=secs)
        S["monitor"].start()
        S["mon_panel"] = True
        btn_mon.configure(text="Detener monitoreo")
        prog_show("Registrando sensores — 00:00", det=False, cancel=lambda: S["monitor"].stop_event.set())
        say("Registrando sensores (sin FPS). Presioná 'Detener monitoreo' en Opciones avanzadas al terminar.")

    def on_source(event=None):
        m = S["monitor"]
        if m is not None and m.is_alive():
            say("Detené el monitoreo antes de cambiar la fuente de sensores.")
            return
        pref = source_var.get()

        def task():
            task_sources(False, pref, need_lhm=(pref != "HWiNFO"))
            q.put(("release",))
        bg(task, "Probando la fuente de sensores (%s)" % pref, done_msg="Fuente de sensores revisada")

    def on_dump():
        bg(task_dump, "Leyendo todos los sensores", done_msg="Volcado de sensores listo")

    def on_game():
        if NO["mn"] is not None:
            netonly_stop()
            return
        pm = S["pm"]
        if pm is not None:
            btn_game.configure(state="disabled")
            target = resolve_target(target_var.get())
            target_auto = not target_var.get().strip().isdigit()     # se lee acá, en el hilo de la interfaz
            chosen_game = game_var.get().strip()

            def finish():
                P(detail="Cerrando PresentMon...")
                pm.stop()
                q.put(("log", "Captura de cuadros terminada. Analizando..."))
                t0 = time.time()

                def rd_prog(done, total):
                    e_ = eta_seconds(done, total, t0)
                    P(det=True, pct=100.0 * done / total, title="Leyendo la partida — %d %%" % (100.0 * done / total),
                      detail=(("Faltan %s" % fmt_dur(e_)) if e_ is not None else "Calculando el tiempo restante..."))
                mon_ = S["monitor"]
                series = []
                if S["auto_monitor"] and mon_ is not None and mon_.is_alive():
                    S["auto_monitor"] = False
                    mon_.stop_event.set()
                    mon_.join(timeout=8)
                if mon_ is not None:
                    S["mon_summary"] = mon_.summary()
                    series = S["mon_summary"].get("series") or []
                try:
                    frames, per_app, game, note = parse_presentmon_csv(pm.csv_path, pm.qpc0_ms, pm.wall0, pm.wall1,
                                                                       game=chosen_game or None, progress=rd_prog)
                    P(det=False, title="Analizando caídas y tirones...", detail="")
                    disp = pick_display(pm.display_samples(), game)
                    tgt = target
                    if disp and disp.get("hz") and target_auto:
                        tgt = disp["hz"]           # automático: la frecuencia del monitor donde estaba el juego
                    S["fps"] = analyze_fps(frames, series, tgt, game, per_app, note, display=disp,
                                           overlay=[list(x) for x in getattr(pm, "hud_vis", [])])
                    S["fps"]["admin"] = bool(is_admin())
                    S["fps"]["pm_lost"] = pm.lost_events()
                    try:
                        pm.disk_temp_end = disk_temps()
                        pm._write_meta()
                    except Exception:
                        log_event("WARN", "No se pudo leer la temperatura de los discos al terminar", sys.exc_info())
                    try:
                        analyze_system_play(S["fps"], {"sys": pm.sys_rows, "game_mem": pm.game_mem,
                                                       "game_paths": pm.game_paths, "vram_total_mb": pm.vram_total_mb,
                                                       "disk_temp_start": pm.disk_temp_start,
                                                       "disk_temp_end": pm.disk_temp_end})
                    except Exception:
                        log_event("ERROR", "No se pudo analizar memoria/disco de la partida", sys.exc_info())
                    try:
                        analyze_net_play(S["fps"], pm.net_meta() if hasattr(pm, "net_meta") else None)
                    except Exception:
                        log_event("ERROR", "No se pudo analizar la red de la partida", sys.exc_info())
                    if getattr(pm, "mn", None) is not None:
                        P(det=False, title="Analizando la conexión de la partida...", detail="")
                        try:
                            S["fps"]["matchnet"] = pm.mn.result(game)
                        except Exception:
                            log_event("ERROR", "No se pudo analizar la conexión de la partida", sys.exc_info())
                    elif getattr(pm, "mn_why", ""):
                        S["fps"]["matchnet"] = {"error": pm.mn_why}
                    if not frames:
                        S["fps"]["error"] = note + " Registro de PresentMon: " + pm.log_tail()
                    else:
                        try:
                            sdir = finalize_capture_dir(pm.out_dir, game)
                            if series:
                                sp_ = write_series_csv(series)
                                if sp_:
                                    shutil.move(sp_, os.path.join(sdir, "serie.csv"))
                            S["prev_session"] = previous_session(game, sdir)
                            save_session(sdir, S["fps"])
                            mn_ = getattr(pm, "mn", None)
                            if mn_ is not None and not (S["fps"].get("matchnet") or {}).get("peers") and mn_.sample:
                                atomic_write_text(os.path.join(sdir, "red_muestra.txt"), "\n".join(mn_.sample))
                            S["session_dir"] = sdir
                            S["fps"]["_icon"] = ensure_game_icon(game, (pm.game_paths or {}).get(game), sdir)
                            q.put(("log", "Sesión guardada en: %s" % sdir))
                            threading.Thread(target=compress_old_captures, args=(sdir,), name="comprimir_capturas",
                                             daemon=True).start()
                        except Exception:
                            log_event("ERROR", "No se pudo guardar la carpeta de la sesión", sys.exc_info())
                except Exception as e:
                    log_event("ERROR", "No se pudo analizar el CSV de PresentMon", sys.exc_info(), context=pm.csv_path)
                    S["fps"] = {"error": "No se pudo leer la captura de cuadros (%s). Registro de PresentMon: %s" % (e, pm.log_tail())}
                q.put(("game_done",))
            bg(finish, "Analizando la partida", done_msg="Partida analizada")
            return

        pref = source_var.get()
        want_net = bool(meas_net_var.get())

        def prep():
            allow_cancel()
            t0 = time.time()

            def dl_prog(done, total):
                mb = done / 1048576.0
                if total:
                    e_ = eta_seconds(done, total, t0)
                    P(det=True, pct=100.0 * done / total, title="Descargando PresentMon — %d %%" % (100.0 * done / total),
                      detail="%.1f de %.1f MB%s" % (mb, total / 1048576.0, (" · faltan %s" % fmt_dur(e_)) if e_ is not None else ""))
                else:
                    P(det=False, title="Descargando PresentMon...", detail="%.1f MB descargados" % mb)
            exe, err = ensure_presentmon(lambda m_: q.put(("log", m_)), progress=dl_prog, cancel=S.get("bg_cancel"))
            if cancelled():
                return
            P(det=False, title="Iniciando la medición...", detail="")
            if exe:
                ensure_sensors(pref)
            if not exe:
                q.put(("log", "No se pudo preparar la medición de FPS: %s" % err))
                return
            cap = PresentMonCapture(exe)
            if not cap.start():
                h_ = presentmon_start_help(cap.error)
                q.put(("log", cap.error + ((" → " + h_) if h_ else "")))
                return
            try:
                cap.disk_temp_start = disk_temps()        # una sola lectura al empezar (y otra al terminar)
            except Exception:
                log_event("WARN", "No se pudo leer la temperatura de los discos al empezar", sys.exc_info())
            if want_net:
                mn_ = MatchNet()
                if mn_.start():
                    cap.mn = mn_
                    q.put(("log", "Midiendo también la conexión de la partida (Packet Monitor de Windows)."))
                else:
                    cap.mn_why = mn_.error
                    q.put(("log", "La conexión de la partida no se mide: %s." % mn_.error))
            P(op="handoff")
            q.put(("game_start", cap))
        bg(prep, "Preparando la medición de FPS")

    def game_clock():
        """Reloj de la medición: 1 actualización por segundo, solo mientras se mide."""
        if S["pm"] is None:
            return
        if PG["running"] and not S["busy"]:
            prog_set(title="Midiendo el juego — %s" % fmt_dur(time.time() - S.get("game_t0", time.time())))
        S["clock_n"] = S.get("clock_n", 0) + 1
        try:
            S["pm"].sample_system()            # memoria y disco: pocas llamadas a Windows, solo mientras se mide
        except Exception:
            log_event("WARN", "No se pudo leer memoria/disco", sys.exc_info())
        hud_tick()
        if S["clock_n"] % 5 == 0 and getattr(S["pm"], "mn", None) is not None and PG["running"] and not S["busy"]:
            try:
                p_ = S["pm"].mn.current_peer()
                if p_:
                    pv = [x for _t, x in (S["pm"].mn.peer_pings.get(p_[0]) or [])[-5:] if x >= 0]
                    prog_set(detail="Jugá normalmente. Conexión de la partida: %s (%.0f paquetes/s)%s" % (
                        p_[0], p_[3], (" · ping %.0f ms" % pv[-1]) if pv else ""))
            except Exception:
                log_event("WARN", "No se pudo mostrar la conexión de la partida", sys.exc_info())
        if S["clock_n"] % 5 == 0:
            try:
                S["pm"].sample_display()       # resolución de la ventana del juego (barato, solo al medir)
            except Exception:
                log_event("WARN", "No se pudo leer la resolución del juego", sys.exc_info())
        S["game_clock_id"] = root.after(1000, game_clock)

    def hud_tick():
        h = S.get("hud")
        if h is None:
            return
        try:
            pm_, mon_ = S["pm"], S["monitor"]
            sens = mon_.series[-1][1] if (mon_ is not None and mon_.series) else None
            if sens and time.time() - sens.get("_wall", 0) > 5:
                sens = None
            net_ = getattr(pm_, "_net", None)
            t0 = time.perf_counter()
            if S.get("hud_tail") is None and getattr(pm_, "csv_path", None):
                S["hud_tail"] = FrameTail(pm_.csv_path)
            spike = S["hud_tail"].poll() if S.get("hud_tail") else 0.0
            t1 = time.perf_counter()
            h.tick(sens, pm_.sys_rows[-1] if pm_.sys_rows else None, pm_.vram_total_mb,
                   net_.rows[-1] if (net_ and net_.rows) else None, spike)
            if h.same_screen and not S.get("hud_warned"):
                S["hud_warned"] = True
                say("Aviso: el indicador fijo está en la misma pantalla que el juego. Windows puede pasar el juego a "
                    "'compuesto' y sumar unos ms de latencia. Si te molesta, poné el indicador en 'Automático' en "
                    "Opciones avanzadas.")
            t2 = time.perf_counter()
            S["hud_n"] = S.get("hud_n", 0) + 1
            if S["hud_n"] > 3:                   # los primeros segundos (crear ventana, primer archivo) no cuentan
                S["hud_ms"] = max(S.get("hud_ms", 0.0), (t1 - t0) * 1000)
                S["hud_ms2"] = max(S.get("hud_ms2", 0.0), (t2 - t1) * 1000)
                S["hud_sum"] = S.get("hud_sum", 0.0) + (t2 - t0) * 1000
                S["hud_slow"] = S.get("hud_slow", 0) + ((t2 - t0) * 1000 > 20)
        except Exception:
            log_event("WARN", "Falló el indicador en pantalla; se apaga para esta medición", sys.exc_info())
            hud_close()

    def hud_close():
        h = S.pop("hud", None)
        S.pop("hud_tail", None)
        S.pop("hud_warned", None)
        if h is not None:
            h.close()
            if S.get("hud_n"):
                n_ = max(1, S["hud_n"] - 3)
                log_event("INFO", "Indicador en pantalla: %d actualizaciones; promedio %.1f ms; %d tardaron más de 20 ms; "
                          "la más lenta %.1f ms leyendo cuadros y %.1f ms dibujando (es el programa de diagnóstico, no el "
                          "juego)" % (S.pop("hud_n"), S.pop("hud_sum", 0.0) / n_, S.pop("hud_slow", 0),
                                      S.pop("hud_ms", 0.0), S.pop("hud_ms2", 0.0)))

    def cancel_game(confirm=True):
        from tkinter import messagebox
        pm_ = S["pm"]
        if pm_ is None:
            return
        if confirm and not messagebox.askyesno(
                APP_TITLE, "¿Cancelar la medición?\n\nLos datos grabados hasta ahora quedan guardados sin analizar.",
                parent=root):
            btn_cancel.configure(state="normal")
            return

        def stop_only():
            pm_.stop()
            mon_ = S["monitor"]
            if S["auto_monitor"] and mon_ is not None and mon_.is_alive():
                S["auto_monitor"] = False
                mon_.stop_event.set()
                mon_.join(timeout=8)
            P(op="handoff")
            q.put(("game_cancelled", getattr(pm_, "out_dir", "")))
        bg(stop_only, "Cancelando la medición")

    def on_reanalyze():
        target = resolve_target(target_var.get())

        chosen = game_var.get().strip()

        def task():
            pth = find_last_capture()
            if not pth:
                q.put(("log", "No encontré capturas de FPS guardadas (archivos cuadros_*.csv en la carpeta 'herramientas')."))
                return
            q.put(("log", "Reanalizando %s ..." % os.path.basename(pth)))
            try:
                t0 = time.time()

                def rd_prog(done, total):
                    e_ = eta_seconds(done, total, t0)
                    P(det=True, pct=100.0 * done / total, title="Leyendo la captura — %d %%" % (100.0 * done / total),
                      detail=(("Faltan %s" % fmt_dur(e_)) if e_ is not None else ""))
                S["fps"] = reanalyze_capture(pth, target, chosen or None, progress=rd_prog)
                P(det=False, title="Analizando...", detail="")
                g_ = S["fps"].get("game")
                sd = os.path.dirname(pth) if os.path.exists(os.path.join(os.path.dirname(pth), "resumen.json")) else None
                S["session_dir"] = sd
                S["prev_session"] = previous_session(g_, sd) if g_ else None
            except Exception as e:
                log_event("ERROR", "Falló el reanálisis de la captura", sys.exc_info(), context=pth)
                S["fps"] = {"error": "No se pudo leer la captura (%s)." % e}
            S["report_after_idle"] = True
            S["open_html_after"] = True
        bg(task, "Reanalizando la última captura de FPS", done_msg="Captura reanalizada")

    def on_open_html():
        pth = S["last_html"]
        if not pth or not os.path.exists(pth):
            say("Todavía no hay un informe visual. Usá 'Medir un juego'.")
            return
        try:
            if IS_WINDOWS:
                os.startfile(pth)
            else:
                say("Informe visual: %s" % pth)
        except Exception:
            log_event("ERROR", "No se pudo abrir el informe visual", sys.exc_info())
            say("No se pudo abrir automáticamente. Está en: %s" % pth)

    def on_open_folder():
        d = DATA_ROOT or data_dir()
        try:
            if IS_WINDOWS:
                os.startfile(d)
            else:
                say("Carpeta del programa: %s" % d)
        except Exception:
            say("La carpeta del programa es: %s" % d)

    def on_open_sessions():
        root_ = session_root()
        if not root_:
            say("No se pudo crear la carpeta de sesiones.")
            return
        try:
            if IS_WINDOWS:
                os.startfile(root_)
            else:
                say("Sesiones: %s" % root_)
        except Exception:
            say("Las sesiones están en: %s" % root_)

    def on_ramtest():
        r = S["ramtest"]
        if r is not None and r.is_alive():
            r.stop_event.set()
            btn_ram.configure(state="disabled")
            return
        try:
            minutes = int(ramtest_min_var.get())
            pct = int(ramtest_pct_var.get())
        except Exception:
            say("Revisá los valores de minutos y porcentaje.")
            return
        minutes = max(RAMTEST_MIN_MINUTES, min(240, minutes))
        pct = max(30, min(85, pct))
        pref = source_var.get()

        def prep():
            P(detail="Verificando componentes (la primera vez puede instalar numpy)")
            ok, err = ensure_numpy(lambda m: q.put(("log", m)))
            if not ok:
                q.put(("log", "No se pudo preparar el test de RAM: %s" % err))
                return
            ensure_sensors(pref)
            P(op="handoff")
            q.put(("ramtest_start", minutes, pct))
        bg(prep, "Preparando el test de RAM")

    def on_admin():
        if relaunch_as_admin():
            close()
        else:
            say("No se pudo reiniciar como administrador (¿cancelaste el aviso de Windows?).")

    def close():
        if GM["on"] or gm_state_load():
            try:
                game_mode_off(GM["state"])            # nunca queda nada pausado al cerrar
            except Exception:
                log_event("ERROR", "No se pudo apagar el modo juego al cerrar", sys.exc_info())
        if TRAY["icon"] is not None:
            TRAY["icon"].stop()
            TRAY["icon"] = None
        try:
            save_settings(current_settings())
            clean_temporales()
        except Exception:
            pass
        try:
            m = S["monitor"]
            if m is not None and m.is_alive():
                m.stop_event.set()
                m.join(timeout=3)
            if S["pm"] is not None:
                S["pm"].stop()
            for x_ in (NO.get("mn"), NO.get("ns")):
                if x_ is not None:
                    x_.stop()                  # captura de red: nunca queda prendida al cerrar
            r_ = S["ramtest"]
            if r_ is not None and r_.is_alive():
                r_.stop_event.set()
                r_.join(timeout=8)
            S["lhm"].close()
        except Exception:
            log_event("ERROR", "Error al cerrar", sys.exc_info())
        try:
            root.after_cancel(S.get("poll_id"))
        except Exception:
            pass
        root.destroy()

    btn_game = card(BTN_GAME, "FPS, caídas y tirones. Tocalo, jugá y volvé a tocarlo.", on_game,
                    more=lambda w__: meas_menu(w__))
    # orden: lo que más se usa primero; "Ver resultados" al final
    btn_pcm = card(BTN_PCM, "Estado de la PC, limpieza y programas que arrancan con Windows.", lambda: open_pcm())
    btn_net = card(BTN_NET, "Ping con la conexión cargada, San Pablo y DNS. Tarda 1 minuto.", on_net_full,
                   more=lambda w__: meas_menu(w__, kind="net"))
    btn_check = card(BTN_CHECK, "Errores de hardware, reinicios, pantallazos azules y RAM. Tarda un minuto.", on_check)
    btn_ram = card(BTN_RAM, "Prueba la memoria (unos 30 min). Cerrá todo lo demás antes.", on_ramtest)
    btn_html = card(BTN_HTML, "Abre el último informe con gráficos.", on_results)
    btn_adm = ttk.Button(adm, text="Abrir como administrador", command=on_admin)
    btn_adm.grid(row=0, column=1, sticky="e", padx=(px(8), px(0)))

    def adv_button(text, cmd, sec):
        b = ttk.Button(sections[sec][0], text=text, command=cmd)
        sections[sec][1].append(b)
        return b
    btn_reana = adv_button("Reanalizar última captura de FPS", on_reanalyze, "juego")
    btn_mon = adv_button("Solo sensores (sin FPS)", on_monitor, "sens")
    btn_dump = adv_button("Volcar sensores", on_dump, "sens")
    btn_rep = adv_button("Generar informe ahora", on_report, "hist")
    btn_sess = adv_button("Abrir carpeta del programa", on_open_folder, "hist")
    cmb_source.bind("<<ComboboxSelected>>", on_source)

    ADV_RF = {"w": None, "oc": None, "job": None}

    def adv_reflow(width):
        """Dentro de cada sección: 1, 2 o 3 columnas según el ancho de la ventana de opciones.
        Solo vuelve a acomodar si cambió el número de columnas; si no, ajusta el corte de los textos."""
        oc = 1 if width < px(560) else (2 if width < px(1200) else 3)
        regrid = oc != ADV_RF["oc"]
        ADV_RF["w"], ADV_RF["oc"] = width, oc
        for lf, items in sections.values():
            for i, it in enumerate(items):
                if getattr(it, "_full", False):        # bloque a todo el ancho (actualizaciones)
                    if regrid:
                        it.grid_forget()
                        it.grid(row=i, column=0, columnspan=oc, sticky="ew", pady=px(3))
                    for ch in it.winfo_children():
                        if isinstance(ch, ttk.Label):
                            ch.configure(wraplength=max(px(200), width - px(60)))
                    continue
                if isinstance(it, ttk.Label):          # nota: fila propia a todo el ancho (va última)
                    if regrid:
                        it.grid_forget()
                        it.grid(row=(i + oc - 1) // oc, column=0, columnspan=oc, sticky="w", pady=(px(4), px(0)))
                    it.configure(wraplength=max(px(200), width - px(60)))
                    continue
                if regrid:
                    it.grid_forget()
                    it.grid(row=i // oc, column=i % oc, sticky="w", padx=(px(0), px(18)), pady=px(3))
                if isinstance(it, ttk.Frame):
                    for ch in it.winfo_children():
                        if isinstance(ch, ttk.Label):
                            ch.configure(wraplength=max(px(180), width // oc - px(140)))

    def on_adv_resize(event):
        # <Configure> llega también al mover la ventana y por cada widget hijo: se ignora si el ancho no cambió
        # y se espera a que el usuario suelte el borde (80 ms) para no recalcular en cada píxel.
        if event.widget is not adv or adv.state() == "withdrawn" or event.width <= px(200):
            return
        wd_ = event.width - px(24)
        if wd_ == ADV_RF["w"]:
            return
        if ADV_RF["job"]:
            adv.after_cancel(ADV_RF["job"])
        ADV_RF["job"] = adv.after(80, lambda: (ADV_RF.update(job=None), adv_reflow(wd_)))
    adv.bind("<Configure>", on_adv_resize)

    def reflow(width=None):
        if width is None:
            width = (root.winfo_width() if root.winfo_width() > 1 else w) - px(24)
        # tarjetas principales: todas en una fila si entran; si no, 3, 2 o 1 por fila según el ancho
        deck_layout(width)
        # aviso de administrador: botón al costado o debajo según el ancho
        if width < px(640):
            btn_adm.grid_configure(row=1, column=0, sticky="w", padx=px(0), pady=(px(6), px(0)))
            adm_lbl.configure(wraplength=max(px(160), width - px(40)))
        else:
            btn_adm.grid_configure(row=0, column=1, sticky="e", padx=(px(8), px(0)), pady=px(0))
            adm_lbl.configure(wraplength=max(px(200), width - px(280)))

    MAIN_RF = {"w": None, "job": None}

    def on_resize(event):
        # igual que en opciones avanzadas: nada al mover la ventana, y una sola vez al terminar de cambiar el ancho
        if event.widget is not root or event.width == MAIN_RF["w"]:
            return
        MAIN_RF["w"] = event.width
        if MAIN_RF["job"]:
            root.after_cancel(MAIN_RF["job"])

        def run_(w_=event.width):
            MAIN_RF["job"] = None
            lbl_status.configure(wraplength=max(px(200), w_ - px(30)))
            last_desc.configure(wraplength=max(px(200), w_ - px(40)))
            alerts_wrap(w_)
            chips_reflow(w_)
            if (w_ < px(820)) != LAST.get("compact"):
                refresh_last()
            reflow(w_ - px(24))
        MAIN_RF["job"] = root.after(60, run_)
    root.bind("<Configure>", on_resize)

    def poll():
        try:
            while True:
                m = q.get_nowait()
                kind = m[0]
                if kind == "log":
                    say(m[1])
                elif kind == "cl_prog":
                    cl_prog(m[1], m[2], m[3])
                elif kind == "cl_scan":
                    cl_scan_done(m[1])
                elif kind == "cl_done":
                    cl_done(m[1])
                elif kind == "autostart_state":
                    autostart_var.set(bool(m[1]))
                elif kind == "autostart_done":
                    ok_, msg_, want_ = m[1], m[2], m[3]
                    AUTO["busy"] = False
                    if not ok_:
                        autostart_var.set(not want_)
                    say(msg_)
                    try:
                        save_settings(current_settings())
                    except Exception:
                        pass
                elif kind == "rf_hung":
                    rf_hung_done(m[1])
                elif kind == "rf_step":
                    rf_step(*m[1:])
                elif kind == "rf_done":
                    rf_done(m[1])
                elif kind == "net_prog":
                    NET["prog"] = (m[1], m[2], m[3])
                elif kind == "net_done":
                    net_done(m[1])
                elif kind == "upd_state":
                    upd_state(m[1], m[2], m[3], m[4])
                elif kind == "upd_done":
                    upd_done(m[1], m[2])
                elif kind == "ram_done":
                    pcm_ram_done(m[1])
                elif kind == "fly_ram":
                    fly_ram_done(m[1])
                elif kind == "fly_disk":
                    fly_disk_done(m[1])
                elif kind == "gm_done":
                    gm_done(m[1], m[2])
                elif kind == "netonly_start":
                    netonly_started(m[1], m[2])
                elif kind == "steam_info":
                    steam_info_done(m[1])
                elif kind == "link_info":
                    link_done(m[1])
                elif kind == "alerts":
                    show_alerts(m[1], m[2])
                elif kind == "hz_done":
                    hz_done(m[1], m[2], m[3], m[4], m[5])
                elif kind == "pcm":
                    pcm_done(m[1])
                elif kind == "tray_ready":
                    start_tray()
                elif kind == "tray":
                    if m[1] == "open":
                        fly_close()                  # doble clic: se cierra el panel del primer clic
                        restore_window()
                    elif m[1] == "game":
                        btn_game.invoke()
                    elif m[1] == "panel":
                        try:
                            fly_open()
                        except Exception:
                            fly_close()
                            log_event("ERROR", "No se pudo abrir el panel de la bandeja", sys.exc_info())
                            say("No se pudo abrir el panel de la bandeja (detalle en error_log.txt).")
                    elif m[1] == "pcm":
                        open_pcm()
                    elif m[1] == "refresh":
                        rf_open()
                    elif m[1] == "quit":
                        close()
                        return
                elif kind == "status":
                    set_status()
                elif kind == "release":
                    release_sensors()
                elif kind == "tick":
                    t, p, l, secs = m[1][0], m[1][1], m[1][2], m[2]
                    sens_txt = "CPU: %s · %s · carga %s" % (
                        ("%.0f °C" % t) if t is not None else "—", ("%.0f W" % p) if p is not None else "— W",
                        ("%.0f %%" % l) if l is not None else "—")
                    if S.get("mon_panel"):
                        prog_set(title="Registrando sensores — %s" % fmt_dur(secs), detail=sens_txt)
                    elif S["pm"] is not None and PG["running"] and not S["busy"]:
                        prog_set(detail="Sensores: " + sens_txt)
                elif kind == "monitor_done":
                    mon = S["monitor"]
                    S["mon_summary"] = mon.summary() if mon else None
                    btn_mon.configure(text="Solo sensores (sin FPS)", state="normal")
                    root.after(0, release_sensors)
                    if S.pop("mon_panel", False):
                        prog_done("ok", "Registro de sensores detenido", "%s registrados." % fmt_dur(
                            S["mon_summary"]["duration"] if S["mon_summary"] else 0))
                    say("Monitoreo detenido (%.0f s registrados). Ya podés generar el informe." % (
                        S["mon_summary"]["duration"] if S["mon_summary"] else 0))
                    if S["pending_report"]:
                        S["pending_report"] = False
                        on_report()
                elif kind == "report":
                    txt.delete("1.0", "end")
                    say(m[1])
                    try:
                        show_result(m[1], m[2])
                    except Exception:
                        log_event("WARN", "No se pudo armar el resumen del informe", sys.exc_info())
                    root.clipboard_clear()
                    root.clipboard_append(m[1])
                    say("")
                    say("Informe copiado al portapapeles%s." % ((" y guardado en: %s" % m[2]) if m[2] else " (no se pudo guardar el archivo)"))
                    if S.pop("open_html_after", False) and S["last_html"]:
                        say("Abriendo el informe visual...")
                        on_open_html()
                elif kind == "monitor_start":
                    start_monitor(m[1])
                elif kind == "game_start":
                    S["pm"] = m[1]
                    S["fps"] = None
                    S["session_dir"] = None
                    S["prev_session"] = None
                    S["mark"] = datetime.datetime.now()
                    m_ = S["monitor"]
                    if S["sensors_ok"] and S["reader"] is not None and not (m_ is not None and m_.is_alive()):
                        S["monitor"] = Monitor(S["reader"], q)
                        S["last_source"] = S["reader"].name
                        S["monitor"].start()
                        S["auto_monitor"] = True
                        btn_mon.configure(text="Detener monitoreo")
                    btn_text(btn_game, BTN_GAME_STOP, state="normal")
                    btn_check.configure(state="disabled")
                    btn_ram.configure(state="disabled")
                    if gm_auto_var.get() and not GM["on"]:
                        gm_toggle(True, auto=True)
                    prog_show("Midiendo el juego — 00:00", det=False, cancel=cancel_game,
                              detail="Jugá normalmente. Al terminar volvé y presioná 'Terminar y ver resultado'.")
                    S["game_t0"] = time.time()
                    if hud_var.get() != HUD_MODES[2]:
                        try:
                            tj_ = (platform_info(S["sysinfo"]) if S.get("sysinfo") else {}).get("tjmax") or 95
                            mult = dict(HUD_SIZES).get(hud_size_var.get(), 1.0)
                            S["hud"] = LiveHud(root, scale=max(1.0, px(100) / 100.0) * mult, tjmax=tj_,
                                               vis_log=getattr(S["pm"], "hud_vis", None),
                                               fixed=hud_var.get() == HUD_MODES[1], corner=hud_corner_var.get())
                        except Exception:
                            S["hud"] = None
                            log_event("WARN", "No se pudo mostrar el indicador en pantalla", sys.exc_info())
                    game_clock()
                    say("Sesión de juego iniciada a las %s. Abrí o volvé al juego y jugá normalmente; anotá la hora si "
                        "notás una caída fuerte. Al terminar, presioná 'Terminar y ver resultado'." % S["mark"].strftime("%H:%M:%S"))
                elif kind == "game_cancelled":
                    hud_close()
                    S["pm"] = None
                    if GM["on"] and GM["auto"]:
                        gm_toggle(False)
                    release_sensors()
                    btn_text(btn_game, BTN_GAME, state="normal")
                    btn_check.configure(state="normal")
                    btn_ram.configure(state="normal")
                    btn_mon.configure(text="Solo sensores (sin FPS)", state="normal")
                    prog_done("cancel", "Medición cancelada", "Los datos quedaron sin analizar en: %s" % m[1])
                    say("Medición cancelada. Los datos quedaron en %s; podés analizarlos con 'Reanalizar última captura de FPS'." % m[1])
                elif kind == "game_done":
                    hud_close()
                    S["pm"] = None
                    if GM["on"] and GM["auto"]:
                        gm_toggle(False)
                    release_sensors()
                    btn_text(btn_game, BTN_GAME, state="normal")
                    btn_check.configure(state="normal")
                    btn_ram.configure(state="normal")
                    btn_mon.configure(text="Solo sensores (sin FPS)", state="normal")
                    say("Sesión de juego analizada. Generando el informe...")
                    refresh_last()
                    steam_refresh_async()
                    S["report_after_idle"] = True
                    S["open_html_after"] = True
                elif kind == "ramtest_start":
                    S["mark"] = datetime.datetime.now()
                    S["ram_summary"] = None
                    S["ramtest"] = RamTest(q, m[1], m[2] / 100.0)
                    S["ramtest"].start()
                    btn_text(btn_ram, BTN_RAM_STOP, state="normal")
                    btn_game.configure(state="disabled")
                    btn_check.configure(state="disabled")
                    prog_show("Test de memoria RAM — 0 %", det=True, cancel=lambda: S["ramtest"].stop_event.set(),
                              detail="Preparando la memoria...")
                    m_ = S["monitor"]
                    if S["sensors_ok"] and S["reader"] is not None and not (m_ is not None and m_.is_alive()):
                        S["monitor"] = Monitor(S["reader"], q)
                        S["last_source"] = S["reader"].name
                        S["monitor"].start()
                        S["auto_monitor"] = True
                        btn_mon.configure(text="Detener monitoreo")
                    say("Test de RAM iniciado (%d min, %d %% de la RAM libre). No uses la PC para otra cosa." % (m[1], m[2]))
                elif kind == "ramtick":
                    secs, passes, errs, dur = m[1], m[2], m[3], (m[4] if len(m) > 4 else 0)
                    if dur:
                        pct = min(100.0, 100.0 * secs / dur)
                        prog_set(pct=pct, title="Test de memoria RAM — %d %%" % pct,
                                 detail="Faltan %s · pasadas completas: %d · errores: %d" % (fmt_dur(dur - secs), passes, errs))
                elif kind == "ramtest_done":
                    rt = S["ramtest"]
                    S["ram_summary"] = rt.summary() if rt else None
                    btn_text(btn_ram, BTN_RAM, state="normal")
                    btn_game.configure(state="normal")
                    btn_check.configure(state="normal")
                    sm = S["ram_summary"] or {}
                    if sm.get("errors"):
                        prog_done("error", "Test de RAM: %d error(es) de memoria" % sm["errors"], "Mirá el informe.")
                    elif sm.get("stopped_early"):
                        prog_done("cancel", "Test de RAM detenido antes de tiempo", "%d pasadas sin errores hasta ahí." % sm.get("passes", 0))
                    elif sm.get("fatal") and not sm.get("passes"):
                        prog_done("error", "El test de RAM no pudo ejecutarse", "; ".join(sm["fatal"])[:160])
                    else:
                        prog_done("ok", "Test de RAM terminado sin errores", "%d pasadas completas." % sm.get("passes", 0))
                    flash_taskbar(root)
                    say("Test de RAM terminado: %d pasadas, %d error(es). Generando el informe..." % (sm.get("passes", 0), sm.get("errors", 0)))
                    mon_ = S["monitor"]
                    if S["auto_monitor"] and mon_ is not None and mon_.is_alive():
                        S["auto_monitor"] = False
                        S["pending_report"] = True
                        mon_.stop_event.set()
                    else:
                        on_report()
                elif kind == "dump":
                    release_sensors()
                    txt.delete("1.0", "end")
                    say(m[1])
                    root.clipboard_clear()
                    root.clipboard_append(m[1])
                    say("")
                    say("Volcado copiado al portapapeles%s." % ((" y guardado en: %s" % m[2]) if m[2] else ""))
                elif kind == "idle":
                    S["busy"] = False
                    status, label, done_msg = (m[1], m[2], m[3]) if len(m) > 3 else ("ok", "", None)
                    if not S.pop("handoff", False):
                        if status == "ok" and label == "Preparando":
                            prog_done("ok", done_msg)                   # al abrir: no queda la barra llena a la vista
                            prog_fr.grid_remove()
                            msg_var.set("Listo para usar.")
                        elif status == "ok":
                            prog_done("ok", done_msg or (label + ": listo"))
                        elif status == "cancel":
                            prog_done("cancel", label + ": cancelado")
                        else:
                            prog_done("error", label + ": falló", "Detalle en error_log.txt.")
                    if status == "ok" and done_msg and label in ("Revisando la PC", "Armando el informe"):
                        v_ = S.get("verdict") if label == "Revisando la PC" else None
                        tray_notify(done_msg + ((": " + v_.split(".")[0].capitalize()) if v_ else "."))
                    elif status == "error":
                        tray_notify(label + ": falló (detalle en error_log.txt).")
                    if S.pop("report_after_idle", False):
                        on_report()
                elif kind == "prog":
                    kw = m[1]
                    op = kw.pop("op", "set")
                    if op == "cancelable":
                        ev_ = S.get("bg_cancel")
                        if ev_ is not None and S["busy"]:
                            _cancelable(ev_.set)
                    elif op == "handoff":
                        S["handoff"] = True
                    else:
                        prog_set(**kw)
        except queue.Empty:
            pass
        S["poll_id"] = root.after(120, poll) if activity() else None

    def activity():
        return (S["busy"] or S["pm"] is not None or not q.empty() or PCM["reading"] or CL["busy"] or AUTO["busy"] or RF["busy"] or RF.get("scan") or NET["busy"] or UPD["busy"] or UPD["scan"] or PCM.get("ram_busy") or FLY.get("ram_busy") or FLY.get("disk_busy") or GM["busy"] or HZ["busy"] or NO["mn"] is not None or STEAM_UI["busy"] or LINK["busy"]
                or (S["monitor"] is not None and S["monitor"].is_alive())
                or (S["ramtest"] is not None and S["ramtest"].is_alive()))

    def ensure_poll():
        if S.get("poll_id") is None:
            S["poll_id"] = root.after(30, poll)

    def tray_event(kind_):
        """Desde el hilo de la bandeja: deja el pedido en la cola y avisa a la interfaz con un evento virtual."""
        q.put(("tray", kind_))
        try:
            root.event_generate("<<TrayEvent>>", when="tail")
        except Exception:
            pass
    root.bind("<<TrayEvent>>", lambda e: ensure_poll())

    def start_tray():
        if TRAY["icon"] is not None or not IS_WINDOWS:
            return
        try:
            TRAY["icon"] = TrayIcon(tray_event, lambda: "Terminar medición" if S["pm"] is not None else "Medir un juego")
            TRAY["icon"].start()
            if UPD.get("just_updated"):
                root.after(1500, lambda: TRAY["icon"] and TRAY["icon"].notify(
                    "Actualizado a la versión %s." % VERSION, APP_TITLE))
                UPD["just_updated"] = None
        except Exception:
            TRAY["icon"] = None
            log_event("WARN", "No se pudo crear el ícono de la bandeja", sys.exc_info())
            say("No se pudo crear el ícono de la bandeja; el programa sigue en la barra de tareas.")

    def restore_window():
        BOOT["user"] = True
        if FIRST_SHOW["pending"]:            # arrancó oculto con Windows: primera vez que se ve, con la barra oscura
            FIRST_SHOW["pending"] = False
            show_dark(root, root.deiconify)
            return
        root.deiconify()
        root.state("normal")
        root.lift()
        try:
            root.focus_force()
        except Exception:
            pass

    # ---- panel de la bandeja (clic en el ícono): se crea al abrirlo y se destruye al cerrarlo; mientras está
    # cerrado no existe. Lee RAM, disco y tiempo encendida en el momento (llamadas instantáneas de Windows).
    FLY = {"win": None, "closed_at": 0.0}
    # panel de la bandeja: mismo estilo que la ventana principal (tarjetas redondeadas sobre luces de color)
    FC = ({"bg": "#0e1118", "surf": "#172031", "head": DARK["head"], "fg": DARK["fg"], "mut": "#8b97ab",
           "line": "#2a3850", "acc": DARK["neon"], "acc_fg": "#04222a", "hover": "#1f2b42", "trough": "#26324a",
           "ico": DARK["neon"], "hero_sq": DARK["neon"], "hero_ic": "#04222a", "hero_sub": "#9fdbe6",
           "acc_hover": "#5cefff"}
          if DK else
          {"bg": LIGHT_BG, "surf": "#f4f6f9", "head": UI_ACCENT, "fg": "#232833", "mut": "#5a6271", "line": "#c8cfd9",
           "acc": "#1f6fb8", "acc_fg": "#ffffff", "hover": "#e7ebf1", "trough": "#d6dce5",
           "ico": "#1f6fb8", "hero_sq": "#1f6fb8", "hero_ic": "#ffffff", "hero_sub": "#3f5f80", "acc_hover": "#2c63ad"})
    FC["hero"] = mix_color(FC["surf"], FC["acc"], 0.14 if DK else 0.10)
    FC["hero_h"] = mix_color(FC["surf"], FC["acc"], 0.22 if DK else 0.16)
    FIMG = {}                                     # imágenes del panel (se arman una vez y se reusan)

    def fly_img(key, make):
        im = FIMG.get(key)
        if im is None:
            try:
                im = make()
            except Exception:
                log_event("WARN", "No se pudo dibujar una parte del panel", sys.exc_info())
                im = ""
            FIMG[key] = im
            if len(FIMG) > 160:                       # tamaños viejos que ya no se usan (el panel es de ancho fijo)
                for k_ in [k_ for k_ in FIMG if k_[0] == "card"][:40]:
                    if k_ not in FLY.get("live", ()):
                        FIMG.pop(k_, None)
        return im

    def fly_ibox(name, col, box=None, size=26, ipt=15, pad=0):
        """Ícono dentro de un cuadradito redondeado teñido de su color (como en la ventana principal)."""
        box = box or mix_color(FC["surf"], col, 0.22 if DK else 0.16)
        def make():
            sz = px(size)
            w_ = sz + px(pad)
            _w, _h, base = card_rgba(sz, sz, px(8), 0, box, box, box, bw=0.0)
            isz = max(10, px(ipt))
            am = icon_alpha(name, isz)
            ir, ig, ib_ = (int(col[i:i + 2], 16) for i in (1, 3, 5))
            out = bytearray(w_ * sz * 4)
            for y in range(sz):
                out[y * w_ * 4:(y * w_ + sz) * 4] = base[y * sz * 4:(y + 1) * sz * 4]
            o_ = (sz - isz) // 2
            for y in range(isz):
                for x in range(isz):
                    a_ = am[y * isz + x] / 255.0
                    if a_ <= 0:
                        continue
                    i = ((y + o_) * w_ + x + o_) * 4
                    r0, g0, b0 = out[i], out[i + 1], out[i + 2]
                    out[i] = int(r0 + (ir - r0) * a_)
                    out[i + 1] = int(g0 + (ig - g0) * a_)
                    out[i + 2] = int(b0 + (ib_ - b0) * a_)
            return photo_rgba(w_, sz, bytes(out))
        return fly_img(("ibox", name, col, box, size, ipt, pad), make)

    def fly_close(_e=None):
        w_ = FLY["win"]
        FLY["win"] = None
        FLY["cv"] = None
        FLY["closed_at"] = time.time()
        if w_ is not None:
            def gone():
                try:
                    w_.destroy()
                except Exception:
                    pass
            try:                                  # se desvanece en una décima de segundo
                tween(w_, "fade", 110, lambda e: w_.attributes("-alpha", 1.0 - e), gone)
            except Exception:
                gone()

    def fly_do(fn):
        fly_close()
        root.after(10, fn)

    def fly_hover(widgets, normal, over):
        """Al pasar el mouse por un grupo de partes que forman un solo botón: se ilumina toda la tarjeta (fondo y
        borde a la vez, sin fundido para que no se note el rectángulo de adentro)."""
        def owner():
            w__ = widgets[0]
            while w__ is not None and not hasattr(w__, "_fly"):
                w__ = getattr(w__, "master", None)
            return w__

        st_ = {"on": False, "job": None}

        def set_(on):
            if st_["job"] is not None:
                try:
                    widgets[0].after_cancel(st_["job"])
                except Exception:
                    pass
                st_["job"] = None
            if on == st_["on"]:
                return                                  # ya estaba así: no se toca nada (así no titila)
            st_["on"] = on
            for x in widgets:
                try:
                    x.configure(bg=over if on else normal)
                except Exception:
                    pass
            o_ = owner()
            if o_ is not None:
                fly_card_hover(o_, on)

        def leave_check():
            st_["job"] = None
            try:
                if FLY.get("win") is not None and FLY["win"].winfo_containing(*FLY["win"].winfo_pointerxy()) in widgets:
                    return
            except Exception:
                pass
            set_(False)

        def leave(_e):
            # al pasar de una parte a otra de la misma tarjeta llega "salió" y enseguida "entró": se espera un
            # instante para no apagar y prender (eso era el titileo)
            if st_["job"] is None:
                try:
                    st_["job"] = widgets[0].after(40, leave_check)
                except Exception:
                    set_(False)
        for w__ in widgets:
            w__.bind("<Enter>", lambda e: set_(True), add="+")
            w__.bind("<Leave>", leave, add="+")

    def fly_click(widgets, fn):
        for w__ in widgets:
            w__.bind("<Button-1>", lambda e: fn())
            try:
                w__.configure(cursor="hand2")
            except Exception:
                pass

    def fly_btn(parent, text, cmd, ico, keep=False, col=None):
        col = col or FC["ico"]
        b_ = tk.Label(parent, text=text, bg=FC["surf"], fg=FC["fg"], font=(base_font, 9, "bold"), anchor="w",
                      padx=px(2), pady=px(5), image=fly_ibox(ico, col, size=24, ipt=13, pad=6), compound="left")
        fly_click([b_], cmd if keep else (lambda: fly_do(cmd)))
        fly_hover([b_], FC["surf"], FC["hover"])
        return b_

    def fly_hero(parent, quick, more):
        """Botón grande de Refrescar PC: un toque hace el combo rápido ahí mismo; la flechita de la derecha abre la
        lista para elegir pasos (Bluetooth, sonido, Explorador...)."""
        bg_ = FC["hero"]
        f = tk.Frame(parent, bg=bg_)
        main = tk.Frame(f, bg=bg_, padx=px(8), pady=px(6))
        main.pack(side="left", fill="both", expand=True)
        sq = tk.Label(main, bg=bg_, image=fly_ibox("refresh", FC["hero_ic"], box=FC["hero_sq"], size=34, ipt=19))
        sq.pack(side="left")
        tx = tk.Frame(main, bg=bg_)
        tx.pack(side="left", padx=(px(11), 0), fill="x", expand=True)
        t1 = tk.Label(tx, text="Refrescar PC", bg=bg_, fg=FC["fg"], font=(base_font, 11, "bold"), anchor="w")
        t1.pack(fill="x")
        t2 = tk.Label(tx, text=HERO_SUB, bg=bg_, fg=FC["hero_sub"], font=(base_font, 8), anchor="w", justify="left",
                      wraplength=px(225))
        t2.pack(fill="x")
        FLY["hero_sub"] = t2
        mparts = [f, main, sq, tx, t1, t2]
        fly_click(mparts, quick)
        fly_hover(mparts, bg_, FC["hero_h"])
        f._more = {"fn": lambda: fly_do(more), "show": lambda: True, "icon": "chevron-right", "col": FC["acc"],
                   "rest": FC["acc"]}
        hero_sub_update()
        return f

    def fly_tile(parent, label, value, sub, frac, lvl, ico):
        """Cuadro de estado (RAM, disco): etiqueta, valor grande, '● Bien' en su color, barra fina e ícono."""
        col = LVL_COL.get(lvl, LVL_COL["na"])
        word = {"ok": "Bien", "warn": DISK_WORD["warn"] if ico == "database" else "Alta", "bad": DISK_WORD["bad"] if ico == "database"
                else "Muy alta"}.get(lvl, "")
        f = tk.Frame(parent, bg=FC["surf"], padx=px(8), pady=px(5))
        top = tk.Frame(f, bg=FC["surf"])
        top.pack(fill="x")
        ib = tk.Label(top, bg=FC["surf"], image=fly_ibox(ico, col if lvl != "na" else FC["mut"], size=26, ipt=14))
        ib.pack(side="right", anchor="n")
        ll = tk.Label(top, text=label.upper(), bg=FC["surf"], fg=FC["mut"], font=(base_font, 7), anchor="w")
        ll.pack(fill="x", anchor="n")
        vl = tk.Label(top, text=value, bg=FC["surf"], fg=FC["fg"], font=(base_font, 15, "bold"), anchor="w")
        vl.pack(fill="x")
        f.after(60, lambda: anim_number(vl, value, 380))
        sr = tk.Frame(f, bg=FC["surf"])
        sr.pack(fill="x")
        wl = tk.Label(sr, text=("● " + word) if word else "", bg=FC["surf"], fg=col, font=(base_font, 8, "bold"))
        wl.pack(side="left")
        sl = tk.Label(sr, text=(" · " + sub) if word else sub, bg=FC["surf"], fg=FC["mut"], font=(base_font, 8),
                      anchor="w", compound="left")
        sl.pack(side="left", fill="x")
        m_ = tk.Frame(f, bg=FC["trough"], height=max(4, px(5)))
        m_.pack(fill="x", pady=(px(6), px(0)))
        fl = tk.Frame(m_, bg=col)
        fl.place(x=0, y=0, relheight=1, relwidth=0)
        f.after(60, lambda: anim_fill(fl, frac, 480))
        f._parts = {"label": ll, "value": vl, "sub": sl, "word": wl, "fill": fl, "meter": m_, "pct": frac * 100,
                    "top": top, "sr": sr, "ib": ib}
        f._col = col if lvl != "na" else None
        return f

    def fly_ram_tile(tile):
        """El cuadro de RAM del panel se puede tocar: libera la RAM de los programas en segundo plano ahí mismo."""
        P_ = tile._parts
        parts = [tile, P_["label"], P_["value"], P_["sub"], P_["word"], P_["top"], P_["sr"], P_["ib"]]
        FLY["ram_tile"] = tile

        def enter(_e=None):
            if not FLY.get("ram_busy"):
                P_["label"].configure(text="TOCÁ PARA LIBERAR", fg=FC["acc"])

        def leave(_e=None):
            if not FLY.get("ram_busy"):
                P_["label"].configure(text="RAM EN USO", fg=FC["mut"])
        for w__ in parts:
            w__.bind("<Enter>", enter, add="+")
            w__.bind("<Leave>", leave, add="+")
        fly_hover(parts, FC["surf"], FC["hover"])
        fly_click(parts, fly_ram_free)

    def fly_ram_free():
        if FLY.get("ram_busy") or PCM.get("ram_busy"):
            return
        t_ = FLY.get("ram_tile")
        if S["pm"] is not None:
            if t_ is not None:
                t_._parts["word"].configure(text="")
                t_._parts["sub"].configure(text="No mientras medís un juego")
            return
        FLY["ram_busy"] = True
        if t_ is not None:
            t_._parts["label"].configure(text="LIBERANDO…", fg=FC["acc"])

        def work():
            try:
                q.put(("fly_ram", ram_trim()))
            except Exception as e:
                log_event("ERROR", "Liberar RAM (panel) falló", sys.exc_info())
                q.put(("fly_ram", {"error": str(e)[:120]}))
        threading.Thread(target=work, name="liberar_ram", daemon=True).start()
        ensure_poll()

    def fly_ram_done(r):
        FLY["ram_busy"] = False
        fr_ = None
        if not r.get("error") and r.get("before") is not None and r.get("after") is not None:
            fr_ = max(0.0, r["before"] - r["after"])
        msg = ("RAM liberada: %.1f GB" % (fr_ / 1024)) if fr_ is not None and fr_ >= 100 else (
            "La RAM ya estaba liviana" if fr_ is not None else "No se pudo liberar RAM")
        t_ = FLY.get("ram_tile")
        try:
            if t_ is not None and t_.winfo_exists() and fr_ is not None:
                P_ = t_._parts
                tot = P_.get("total") or 1
                old_p, new_p = P_["pct"], 100.0 * r["after"] / tot
                P_["pct"] = new_p
                tween(P_["value"], "num", 450, lambda e: P_["value"].configure(text="%.0f %%" % (old_p + (new_p - old_p) * e)))
                anim_fill(P_["fill"], new_p / 100.0, 500)
                P_["word"].configure(text="✓ ", fg=LVL_COL["ok"])
                P_["sub"].configure(text=msg, fg=LVL_COL["ok"])
                P_["label"].configure(text="RAM EN USO", fg=FC["mut"])
            else:
                tray_notify(msg)
        except Exception:
            tray_notify(msg)
        say("Panel: " + msg)

    def fly_disk_tile(tile):
        """El cuadro 'Libre en C:' se puede tocar: borra temporales y cachés que Windows regenera (lo mismo que la
        Limpieza del PC Manager, sin la papelera) y muestra cuánto espacio quedó."""
        P_ = tile._parts
        parts = [tile, P_["label"], P_["value"], P_["sub"], P_["word"], P_["top"], P_["sr"], P_["ib"]]
        FLY["disk_tile"] = tile
        lab0 = P_["label"].cget("text")

        def enter(_e=None):
            if not FLY.get("disk_busy"):
                P_["label"].configure(text="TOCÁ PARA LIBERAR", fg=FC["acc"])

        def leave(_e=None):
            if not FLY.get("disk_busy"):
                P_["label"].configure(text=lab0, fg=FC["mut"])
        for w__ in parts:
            w__.bind("<Enter>", enter, add="+")
            w__.bind("<Leave>", leave, add="+")
        fly_hover(parts, FC["surf"], FC["hover"])
        fly_click(parts, fly_disk_free)

    def fly_disk_free():
        if FLY.get("disk_busy") or CL["busy"]:
            return
        t_ = FLY.get("disk_tile")
        FLY["disk_busy"] = True
        if t_ is not None:
            t_._parts["label"].configure(text="LIBERANDO ESPACIO…", fg=FC["acc"])
        adm_ = is_admin()

        def work():
            try:
                tg = [x for x in clean_targets() if x["kind"] != "recycle"]
                sc = clean_scan(tg, adm_)
                r = clean_run(tg, [x["key"] for x in tg], sc)
                q.put(("fly_disk", r))
            except Exception as e:
                log_event("ERROR", "Liberar espacio (panel) falló", sys.exc_info())
                q.put(("fly_disk", {"error": str(e)[:120]}))
        threading.Thread(target=work, name="liberar_disco", daemon=True).start()
        ensure_poll()

    def fly_disk_done(r):
        FLY["disk_busy"] = False
        if r.get("error"):
            msg = "No se pudo liberar espacio"
        else:
            msg = ("Liberados %s" % fmt_bytes(r["freed"])) if r.get("freed", 0) >= 50 * 2 ** 20 else (
                "No había mucho para borrar")
        t_ = FLY.get("disk_tile")
        try:
            if t_ is not None and t_.winfo_exists():
                P_ = t_._parts
                old_ = P_.get("free_gb") or 0
                try:
                    new_ = shutil.disk_usage(P_["letter"] + "\\").free / 2 ** 30
                except Exception:
                    new_ = old_ + (r.get("freed", 0) / 2 ** 30)
                P_["free_gb"] = new_
                tween(P_["value"], "num", 450, lambda e: P_["value"].configure(text="%.0f GB" % (old_ + (new_ - old_) * e)))
                if P_.get("total_gb"):
                    anim_fill(P_["fill"], 1 - new_ / P_["total_gb"], 500)
                okc = LVL_COL["ok"] if not r.get("error") else LVL_COL["bad"]
                P_["word"].configure(text="✓ " if not r.get("error") else "✖ ", fg=okc)
                P_["sub"].configure(text=msg, fg=okc)
                P_["label"].configure(text="LIBRE EN %s" % P_["letter"], fg=FC["mut"])
            else:
                tray_notify(msg)
        except Exception:
            tray_notify(msg)
        say("Panel: " + msg + ".")

    def fly_data():
        d_ = {"ram": None, "c": None, "up": None}
        try:
            r_ = pcm_collect_quick()
            d_.update(r_)
        except Exception:
            log_event("WARN", "Panel de la bandeja: no se pudieron leer los datos", sys.exc_info())
        return d_

    def fly_scale_restart():
        """El panel se abre en el monitor de la bandeja. Si la escala con la que arrancó el programa es de otra pantalla
        (la TV, o la pantalla virtual de Apollo al jugar desde el celu) el panel saldría gigante o chiquito: si no hay
        nada en curso, el programa se reabre solo en la bandeja con la escala de ese monitor y muestra el panel."""
        if DPI_MODE not in ("pmv2", "pm"):
            return False
        m_ = monitor_at(0, 0)
        if not m_ or not m_.get("dpi"):
            return False
        want = max(1.0, min(4.0, m_["dpi"] / 96.0))
        if abs(want - UI_SCALE) < 0.05:
            return False
        if "--panel" in sys.argv and proc_age_s() < 60:
            return False                          # recién reabierto por esto: no entrar en un bucle
        busy_ = activity() or GM["on"] or root.state() == "normal"
        log_event("INFO", "Panel: la escala del programa (%.0f %%) no es la de la pantalla de la bandeja (%.0f %%)%s"
                  % (UI_SCALE * 100, want * 100, "; hay algo en curso, no se reabre" if busy_ else "; se reabre"))
        if busy_:
            return False
        try:
            save_settings(current_settings())
            relaunch_after_update(True, ["--panel"])
        except Exception:
            log_event("ERROR", "No se pudo reabrir el programa para ajustar la escala", sys.exc_info())
            return False
        close()
        return True

    def fly_open():
        if FLY["win"] is not None:
            fly_close()
            return
        if time.time() - FLY["closed_at"] < 0.4:      # el clic en el ícono que lo cerró no lo vuelve a abrir
            return
        if fly_scale_restart():
            return
        hang_watch(20, "abrir el panel")
        root.after(1500, hang_ok)
        d_ = fly_data()
        win = tk.Toplevel(root)
        win.withdraw()
        win.overrideredirect(True)
        win.configure(bg=FC["line"])
        try:
            win.attributes("-topmost", True)
        except Exception:
            pass
        W_ = px(368)
        cv = tk.Canvas(win, bg=FC["bg"], highlightthickness=0, bd=0, width=W_ - 2, height=px(400))
        cv.pack(fill="both", expand=True, padx=1, pady=1)
        FLY.update(cv=cv, W=W_ - 2, sects=[], items={}, hov=set(), live=set(), sig=None, zones={}, zh=None)
        body = cv                                     # todo lo de adentro son tarjetas sobre el lienzo

        def sect(frames, kind="card", colors=None, key=None, visible=True):
            s_ = {"frames": frames, "kind": kind, "colors": colors or [None] * len(frames), "key": key,
                  "visible": visible}
            for i_, f_ in enumerate(frames):
                f_._fly = (s_, i_)
            FLY["sects"].append(s_)
            return s_
        # aviso de versión nueva (solo aparece si hay una)
        uw = tk.Frame(cv, bg=FC["surf"], padx=px(6), pady=px(4))
        urow = tk.Frame(uw, bg=FC["surf"])
        urow.pack(fill="x")
        uic = tk.Label(urow, bg=FC["surf"], image=fly_ibox("cloud-download", FC["acc"], size=28, ipt=16))
        uic.pack(side="left", padx=(0, px(10)))
        ucol = tk.Frame(urow, bg=FC["surf"])
        ucol.pack(side="left", fill="x", expand=True)
        ut = tk.Label(ucol, text="", bg=FC["surf"], fg=FC["fg"], font=(base_font, 9, "bold"), anchor="w")
        ut.pack(fill="x")
        us = tk.Label(ucol, text="", bg=FC["surf"], fg=FC["mut"], font=(base_font, 8), anchor="w", justify="left",
                      wraplength=W_ - px(90))
        us.pack(fill="x")
        uparts = [uw, urow, uic, ucol, ut, us]
        fly_click(uparts, lambda: upd_install())
        fly_hover(uparts, FC["surf"], FC["hover"])
        sect([uw], colors=[FC["acc"]], key="upd", visible=False)
        FLY["upd"] = {"wrap": uw, "title": ut, "sub": us, "before": None}
        # RAM y disco
        ram = d_.get("ram")
        if ram and ram.get("total_mb"):
            pct = 100.0 * ram["used_mb"] / ram["total_mb"]
            rt_ = fly_tile(cv, "RAM en uso", "%.0f %%" % pct, "%.1f de %.1f GB" % (ram["used_mb"] / 1024,
                                                                                  ram["total_mb"] / 1024),
                           pct / 100, "bad" if pct >= 90 else ("warn" if pct >= 80 else "ok"), "stack-2")
            rt_._parts["total"] = ram["total_mb"]
            fly_ram_tile(rt_)
        else:
            rt_ = fly_tile(cv, "RAM en uso", "—", "no se pudo leer", 0, "na", "stack-2")
        c_ = d_.get("c")
        if c_ and c_.get("total_gb"):
            fp = 100.0 * c_["free_gb"] / c_["total_gb"]
            lvl = disk_level(c_["free_gb"], c_["total_gb"])
            dt_ = fly_tile(cv, "Libre en %s" % c_["letter"], "%.0f GB" % c_["free_gb"], "%.0f %% libre" % fp,
                           1 - fp / 100, lvl, "database")
            dt_._parts.update(total_gb=c_["total_gb"], free_gb=c_["free_gb"], letter=c_["letter"])
            fly_disk_tile(dt_)
        else:
            dt_ = fly_tile(cv, "Libre en C:", "—", "no se pudo leer", 0, "na", "database")
        sect([rt_, dt_], colors=[rt_._col, dt_._col])
        upd_row_update()
        upd_scan()
        # Refrescar PC
        hero_ = fly_hero(cv, rf_quick, rf_open)
        sect([hero_], kind="hero")
        up = d_.get("up")
        if up is not None:
            warn_ = up >= PCM_UPTIME_WARN_D * 86400
            t_up = "Windows sin reiniciar hace %s%s" % (_ago(up), " · conviene reiniciar" if warn_ else "")
            if d_.get("fast") and up >= 6 * 3600:
                # con el "inicio rápido" de Windows, apagar y prender no cuenta: solo "Reiniciar" pone el contador a 0
                t_up += " · apagar no cuenta (inicio rápido): solo 'Reiniciar'"
            FLY["uptime"] = (t_up, LVL_COL["warn"] if warn_ else FC["mut"])
        else:
            FLY["uptime"] = None
        # lo que está haciendo el programa (aparece solo con una tarea en curso)
        sf = tk.Frame(cv, bg=FC["surf"], padx=px(8), pady=px(6))
        st_l = tk.Label(sf, text="", bg=FC["surf"], fg=FC["fg"], font=(base_font, 9, "bold"), anchor="w",
                        justify="left", wraplength=W_ - px(50))
        st_l.pack(fill="x", pady=(0, px(5)))
        st_bar = tk.Frame(sf, bg=FC["trough"], height=max(3, px(4)))
        st_bar.pack(fill="x")
        st_fill = tk.Frame(st_bar, bg=FC["acc"])
        FLY["status"] = (sf, st_l, st_bar, st_fill)
        FLY["st_on"] = False
        sect([sf], colors=[FC["acc"]], key="status", visible=False)
        # los 4 botones
        measuring = S["pm"] is not None
        gt_, gi_, _ge = fly_game_state()
        cols4 = (card_colors[0], card_colors[1], card_colors[3], card_colors[5])
        gfr = tk.Frame(cv, bg=FC["surf"], padx=px(2), pady=px(2))
        b__ = fly_btn(gfr, gt_, fly_game_click, gi_, keep=True, col=cols4[0])
        b__.pack(side="left", fill="both", expand=True)
        fly_hover([gfr, b__], FC["surf"], FC["hover"])
        # la flechita se dibuja en el lienzo, dentro de la misma tarjeta (mismo fondo, zona redondeada propia)
        gfr._more = {"fn": lambda a_=gfr: meas_menu(a_, topmost=True), "icon": "chevron-down-bold", "col": cols4[0],
                     "rest": FC["mut"], "show": lambda: bool(FLY.get("game_more_on"))}
        FLY["game_btn"], FLY["game_more"], FLY["game_fr"] = b__, None, gfr
        FLY["game_more_on"], FLY["game_mode"] = None, "?"         # fly_game_refresh decide flecha o cruz
        btns = [gfr]
        for t_, c_fn, ic_, col_ in (("PC Manager", open_pcm, "adjustments", cols4[1]),
                                    ("Chequeo de la PC", lambda: btn_check.invoke(), "stethoscope", cols4[2]),
                                    ("Último informe", lambda: btn_html.invoke(), "report-analytics", cols4[3])):
            fr_ = tk.Frame(cv, bg=FC["surf"], padx=px(2), pady=px(2))
            bl_ = fly_btn(fr_, t_, c_fn, ic_, col=col_)
            bl_.pack(fill="both", expand=True)
            fly_hover([fr_, bl_], FC["surf"], FC["hover"])
            fly_click([fr_], lambda f_=c_fn: fly_do(f_))
            btns.append(fr_)
        sect(btns[:2], colors=list(cols4[:2]))
        sect(btns[2:], colors=list(cols4[2:]))
        FLY["bx"] = None
        fly_game_refresh()
        # fila del modo juego
        grow = tk.Frame(cv, bg=FC["surf"], padx=px(6), pady=px(4))
        gic = tk.Label(grow, bg=FC["surf"])
        gic.pack(side="left", anchor="n", padx=(0, px(10)), pady=(px(1), 0))
        gcol = tk.Frame(grow, bg=FC["surf"])
        gcol.pack(side="left", fill="x", expand=True)
        gtop = tk.Frame(gcol, bg=FC["surf"])
        gtop.pack(fill="x")
        gti = tk.Label(gtop, text="Modo juego", bg=FC["surf"], fg=FC["fg"], font=(base_font, 9, "bold"))
        gti.pack(side="left")
        gpill = tk.Label(gtop, text="", font=(base_font, 8, "bold"), padx=px(7), pady=0)
        gsub = tk.Label(gcol, text="", bg=FC["surf"], fg=FC["mut"], font=(base_font, 8), anchor="w", justify="left",
                        wraplength=W_ - px(90))
        gsub.pack(fill="x")
        gparts = [grow, gic, gcol, gtop, gti, gsub]
        fly_click(gparts + [gpill], lambda: gm_toggle())
        fly_hover(gparts, FC["surf"], FC["hover"])
        FLY["gm"] = {"ic": gic, "pill": gpill, "sub": gsub, "title": gti}
        sect([grow])
        gm_row_update()
        # fila de la red: ícono, "Red", etiqueta con la calificación, ping a la derecha y el porqué abajo
        nrow = tk.Frame(cv, bg=FC["surf"], padx=px(6), pady=px(4))
        nic = tk.Label(nrow, bg=FC["surf"])
        nic.pack(side="left", anchor="n", padx=(0, px(10)), pady=(px(1), 0))
        ncol = tk.Frame(nrow, bg=FC["surf"])
        ncol.pack(side="left", fill="x", expand=True)
        ntop = tk.Frame(ncol, bg=FC["surf"])
        ntop.pack(fill="x")
        nti = tk.Label(ntop, text="Red", bg=FC["surf"], fg=FC["fg"], font=(base_font, 9, "bold"))
        nti.pack(side="left")
        nlink = tk.Label(ntop, text="", bg=FC["surf"], fg=FC["mut"], font=(base_font, 8))
        npill = tk.Label(ntop, text="", font=(base_font, 8, "bold"), padx=px(7), pady=0)
        nping = tk.Label(ntop, text="", bg=FC["surf"], fg=FC["mut"], font=(base_font, 8))
        nping.pack(side="right")
        nsub = tk.Label(ncol, text="", bg=FC["surf"], fg=FC["mut"], font=(base_font, 8), anchor="w", justify="left",
                        wraplength=W_ - px(90))
        nsub.pack(fill="x")
        nparts = [nrow, nic, ncol, ntop, nti, nlink, nping, nsub]
        fly_click(nparts + [npill], net_start)
        fly_hover(nparts, FC["surf"], FC["hover"])
        FLY["net"] = {"ic": nic, "pill": npill, "ping": nping, "sub": nsub, "title": nti, "after": nlink, "link": nlink}
        sect([nrow])
        net_row_update()
        link_refresh_async()
        lfc = tk.Frame(cv, bg=FC["surf"], padx=px(2), pady=px(2))
        FLY["last_fr"] = lfc
        sect([lfc], key="last")
        fly_last_render()
        steam_refresh_async()                     # Steam en un hilo: si hay un juego más nuevo, la fila se actualiza
        FLY["foot"] = [("Abrir ventana", restore_window, "app-window"),
                       ("Salir", lambda: q.put(("tray", "quit")) or ensure_poll(), "power")]

        class _VerProxy:
            def configure(s_, text=None, fg=None, **_k):
                it_ = FLY["items"].get("ver")
                if it_ is not None:
                    kw_ = {}
                    if text is not None:
                        kw_["text"] = text
                    if fg is not None:
                        kw_["fill"] = fg
                    cv.itemconfigure(it_, **kw_)
                else:
                    FLY["ver_txt"] = (text, fg)
            config = configure

            def after(s_, ms, fn):
                return cv.after(ms, fn)
        FLY["ver"] = _VerProxy()
        cv.after(10, upd_refresh_ui)
        fly_layout()
        win.bind("<Escape>", fly_close)
        win.bind("<FocusOut>", lambda e: win.after(150, fly_check_focus))
        l_, t_, r_, b_ = work_area(win)
        mg = px(12)
        top_bar = t_ > 0 and b_ >= win.winfo_screenheight()                 # barra de tareas arriba
        x_pos = (l_ + mg) if l_ > 0 and r_ >= win.winfo_screenwidth() else (r_ - W_ - mg)
        FLY["place"] = (W_, max(0, x_pos), (t_ + mg) if top_bar else None, b_ - mg)
        FLY["win"] = win
        FLY["opened_at"] = time.time()
        fly_tick(first=True)
        fly_place()
        try:
            win.attributes("-alpha", 0.0)
        except Exception:
            pass
        win.deiconify()
        win_no_taskbar(win, root, tool=True)          # el panel no lleva botón en la barra de tareas
        W0, H0, x0, y0 = FLY["geo"]
        slide = px(14) * (1 if FLY["place"][2] is None else -1)       # sube desde la barra de tareas

        def open_step(e):
            win.attributes("-alpha", e)
            win.geometry("%dx%d+%d+%d" % (W0, H0, x0, y0 + int(slide * (1.0 - e))))
        tween(win, "open", 170, open_step)
        round_corners(win)
        win.lift()
        try:
            win.focus_force()
        except Exception:
            pass

    def fly_relayout():
        """Si un texto del panel cambió de largo, el panel se reacomoda (una vez, cuando Tk termina de dibujar)."""
        w_ = FLY.get("win")
        if w_ is None or FLY.get("relayout"):
            return
        FLY["relayout"] = True

        def go():
            FLY["relayout"] = False
            try:
                if FLY.get("win") is None:
                    return
                if time.time() - FLY.get("opened_at", 0) > 0.25:
                    fly_place()
                else:                                   # todavía se está abriendo: se reacomoda apenas termine
                    FLY["win"].after(300, fly_relayout)
            except Exception:
                pass
        w_.after_idle(go)

    # ---- último juego (panel y ventana): lo medido + lo que anota Steam (leído en un hilo, solo al abrir)
    STEAM_UI = {"st": None, "match": None, "pf": None, "busy": False}

    def steam_refresh_async():
        """Lee Steam en un hilo (no traba la interfaz) y avisa por la cola. Si ya está leyendo, no repite."""
        if STEAM_UI["busy"]:
            return
        STEAM_UI["busy"] = True

        def work():
            info = {"st": [], "match": None, "pf": []}
            try:
                sess = recent_sessions(60, scan=200)
                known = {}                                  # juego medido -> su última medición
                for d_, sm_ in sess:
                    known.setdefault(sm_.get("game"), (d_, sm_))
                info["st"] = steam_recent(3)
                top = info["st"][0] if info["st"] else None
                if top:
                    for d_, sm_ in sess:
                        if steam_matches_session(top, sm_.get("game")):
                            info["match"] = (d_, sm_)
                            break
                # juegos de otras apps (Epic, EA, Battle.net...): solo los que ya mediste alguna vez
                others = [g_ for g_ in known if g_ and not any(steam_matches_session(a_, g_) for a_ in info["st"])]
                runs = prefetch_last_runs(others)
                live = running_names() if runs else set()
                for g_ in others:
                    if g_.lower() in runs:
                        info["pf"].append({"name": game_label(g_), "exe": g_, "last": runs[g_.lower()], "mins": 0,
                                           "running": g_.lower() in live, "src": "pf", "match": known[g_]})
                info["pf"].sort(key=lambda a_: -a_["last"])
                info["pf"] = info["pf"][:3]
            except Exception:
                log_event("WARN", "No se pudo leer el último juego jugado", sys.exc_info())
            q.put(("steam_info", info))
        threading.Thread(target=work, name="steam_ultimo", daemon=True).start()
        ensure_poll()

    def steam_info_done(info):
        STEAM_UI["busy"] = False
        changed = ((info.get("st"), info.get("match"), info.get("pf")) !=
                   (STEAM_UI["st"], STEAM_UI["match"], STEAM_UI["pf"]))
        STEAM_UI.update(st=info.get("st"), match=info.get("match"), pf=info.get("pf"))
        if changed:
            fly_last_render()
            main_steam_line()

    def steam_top_newer(sd_, sm_=None):
        """El último juego abierto (Steam, o uno ya medido de otra app según Prefetch), si se abrió después de que
        terminó la última medición o está abierto ahora. None si lo último que jugaste es lo medido."""
        cands = []
        st_ = STEAM_UI.get("st") or []
        if st_:
            m0 = STEAM_UI.get("match")
            if m0 and sd_ and os.path.normcase(m0[0]) == os.path.normcase(sd_):
                return None               # lo último de Steam es justo la partida medida: se muestra la medición
            cands.append(dict(st_[0], src="steam", match=m0))
        cands += STEAM_UI.get("pf") or []
        if not cands or S.get("pm") is not None:         # midiendo ahora: se muestra lo de siempre
            return None
        end_ = session_end_ts(sd_, sm_) if sd_ else 0
        ok_ = [c_ for c_ in cands if c_.get("running") or c_["last"] > end_ + 30]
        if not ok_:
            return None
        return max(ok_, key=lambda c_: (bool(c_.get("running")), c_["last"]))

    def steam_name(a_):
        return re.sub(r"[™®©]", "", a_.get("name") or "").strip()

    def fly_last_render():
        lf = FLY.get("last_fr")                  # (se llama también mientras se arma el panel, antes de FLY["win"])
        if lf is None:
            return
        try:
            if not lf.winfo_exists():
                return
        except Exception:
            return
        for w__ in lf.winfo_children():
            w__.destroy()
        FLY["imgs"] = []
        try:
            sd_, sm_ = latest_session()
        except Exception:
            sd_, sm_ = None, None
        top = steam_top_newer(sd_, sm_)
        if top is not None:
            fly_last_steam(lf, top, top.get("match"))
        elif sm_:
            fly_last_measured(lf, sd_, sm_)
        fly_relayout()

    def _game_img(sd_, size_pt=30):
        try:
            gp = os.path.join(sd_, "icono.png") if sd_ else None
            if gp and os.path.isfile(gp):
                im_ = tk.PhotoImage(file=gp)
                k_ = max(1, int(round(max(im_.width(), im_.height()) / float(px(size_pt)))))
                if k_ > 1:
                    im_ = im_.subsample(k_, k_)
                FLY.setdefault("imgs", []).append(im_)
                return im_
        except Exception:
            pass
        return None

    def _pill(parent, text, kind):
        c_ = {"gm": ("#2a1846", "#c79bff") if DK else ("#ece6fe", "#5b3fd0"),
              "now": ("#0f3a24", "#7dffb5") if DK else ("#dff5e7", "#1f7a45")}[kind]
        l_ = tk.Label(parent, text=text, bg=c_[0], fg=c_[1], font=(base_font, 7, "bold"), padx=px(6))
        l_.pack(side="right", padx=(px(4), 0))
        return l_

    def fly_last_steam(lf, top, mt):
        """Fila del último juego según Steam (aunque no se haya medido)."""
        row_ = tk.Frame(lf, bg=FC["surf"], padx=px(10), pady=px(8))
        row_.pack(fill="x")
        md_, msm_ = mt if mt else (None, None)
        img = _game_img(md_)
        gl_ = tk.Label(row_, bg=FC["surf"], image=img or I("device-gamepad-2", 22, FC["mut"]))
        gl_.pack(side="left", anchor="n", padx=(0, px(10)), pady=(px(2), 0))
        has_rep = bool(md_) and os.path.isfile(os.path.join(md_, "informe.html"))
        ch_ = tk.Label(row_, bg=FC["surf"], image=I("chevron-right", 14, FC["mut"] if has_rep else FC["surf"]))
        ch_.pack(side="right", padx=(px(6), 0))
        gc = tk.Frame(row_, bg=FC["surf"])
        gc.pack(side="left", fill="x", expand=True)
        gt = tk.Frame(gc, bg=FC["surf"])
        gt.pack(fill="x")
        g1 = tk.Label(gt, text=steam_name(top), bg=FC["surf"], fg=FC["fg"], font=(base_font, 9, "bold"), anchor="w")
        g1.pack(side="left")
        pills = []
        if top.get("running"):
            pills.append(_pill(gt, "jugando ahora", "now"))
        when_ = "Abierto ahora" if top.get("running") else "Última vez " + ago_text(top["last"])
        if top.get("src") == "steam":
            when_ += " · %s en total (Steam)" % (human_dur(top["mins"] * 60) if top.get("mins") else "sin horas")
        g2 = tk.Label(gc, text=when_,
            bg=FC["surf"], fg=FC["mut"], font=(base_font, 8), anchor="w")
        g2.pack(fill="x")
        parts_ = [row_, gl_, ch_, gc, gt, g1, g2]
        if msm_:
            color, word = session_grade(msm_)
            g3f = tk.Frame(gc, bg=FC["surf"])
            g3f.pack(fill="x")
            g3 = tk.Label(g3f, text="Medido %s · %.0f FPS · " % (session_when_text(md_), msm_["avg_fps"]),
                          bg=FC["surf"], fg=FC["mut"], font=(base_font, 8))
            g3.pack(side="left")
            g4 = tk.Label(g3f, text=word, bg=FC["surf"], font=(base_font, 8, "bold"),
                          fg=LVL_COL.get({"#1f9d55": "ok", "#d03b3b": "bad"}.get(color, "warn"), FC["fg"]))
            g4.pack(side="left")
            parts_ += [g3f, g3, g4]
        else:
            g3 = tk.Label(gc, text="Sin medir · usá 'Medir un juego' la próxima vez", bg=FC["surf"], fg=FC["mut"],
                          font=(base_font, 8), anchor="w")
            g3.pack(fill="x")
            parts_.append(g3)
        if has_rep:
            fly_click(parts_, lambda d_=md_: fly_do(lambda: open_report(d_)))
            fly_hover([w__ for w__ in parts_ if w__ not in pills], FC["surf"], FC["hover"])

    def fly_last_measured(lf, sd_, sm_):
        """Fila de la última partida medida."""
        color, word = session_grade(sm_)
        gcol_ = LVL_COL.get({"#1f9d55": "ok", "#d03b3b": "bad"}.get(color, "warn"), FC["fg"])
        tot_ = game_totals(sm_["game"], sd_)
        st_ = next((a_ for a_ in (STEAM_UI.get("st") or []) if steam_matches_session(a_, sm_["game"])), None)
        row_ = tk.Frame(lf, bg=FC["surf"], padx=px(10), pady=px(8))
        row_.pack(fill="x")
        gimg = None
        try:                                         # el ícono del propio juego, si se guardó en la sesión
            gp = os.path.join(sd_, "icono.png") if sd_ else None
            if gp and os.path.isfile(gp):
                gimg = tk.PhotoImage(file=gp)
                k_ = max(1, int(round(max(gimg.width(), gimg.height()) / float(px(30)))))
                if k_ > 1:
                    gimg = gimg.subsample(k_, k_)
                FLY.setdefault("imgs", []).append(gimg)
        except Exception:
            gimg = None
        gl_ = tk.Label(row_, bg=FC["surf"], image=gimg or I("device-gamepad-2", 22, FC["mut"]))
        gl_.pack(side="left", anchor="n", padx=(0, px(10)), pady=(px(2), 0))
        has_rep = bool(sd_) and os.path.isfile(os.path.join(sd_, "informe.html"))
        ch_ = tk.Label(row_, bg=FC["surf"], image=I("chevron-right", 14, FC["mut"] if has_rep else FC["surf"]))
        ch_.pack(side="right", padx=(px(6), 0))
        gc = tk.Frame(row_, bg=FC["surf"])
        gc.pack(side="left", fill="x", expand=True)
        gt = tk.Frame(gc, bg=FC["surf"])
        gt.pack(fill="x")
        g1 = tk.Label(gt, text=game_label(sm_["game"]), bg=FC["surf"], fg=FC["fg"], font=(base_font, 9, "bold"),
                      anchor="w")
        g1.pack(side="left")
        parts_ = [row_, gl_, ch_, gc, gt, g1]
        gpl = None
        if sm_.get("game_mode"):                     # en la esquina, igual que en la ventana principal
            pm_c = ("#2a1846", "#c79bff") if DK else ("#ece6fe", "#5b3fd0")
            gpl = tk.Label(gt, text="modo juego", bg=pm_c[0], fg=pm_c[1], font=(base_font, 7, "bold"), padx=px(6),
                           image=I("device-gamepad-2", 11, pm_c[1], gap=3), compound="left")
            gpl.pack(side="right")
            parts_.append(gpl)
        when_ = session_when_text(sd_)
        g2 = tk.Label(gc, text="Última partida%s · %s jugados" % ((" " + when_) if when_ else "",
                                                                 human_dur(sm_.get("play_duration") or 0)),
                      bg=FC["surf"], fg=FC["mut"], font=(base_font, 8), anchor="w")
        g2.pack(fill="x")
        g3f = tk.Frame(gc, bg=FC["surf"])
        g3f.pack(fill="x")
        g3 = tk.Label(g3f, text="%.0f FPS · 1 %% bajo %.0f · " % (sm_["avg_fps"], sm_.get("low1_fps") or 0),
                      bg=FC["surf"], fg=FC["mut"], font=(base_font, 8))
        g3.pack(side="left")
        g4 = tk.Label(g3f, text=word, bg=FC["surf"], fg=gcol_, font=(base_font, 8, "bold"))
        g4.pack(side="left")
        parts_ += [g2, g3f, g3, g4]
        if st_ and st_.get("mins"):
            g5 = tk.Label(gc, text="En total: %s en Steam · %d partida(s) medidas" % (
                human_dur(st_["mins"] * 60), (tot_ or {}).get("n", 1)),
                          bg=FC["surf"], fg=FC["mut"], font=(base_font, 8), anchor="w")
            g5.pack(fill="x")
            parts_.append(g5)
        elif tot_ and tot_["n"] > 1:
            g5 = tk.Label(gc, text="En total: %s en %d partidas" % (human_dur(tot_["secs"]), tot_["n"]),
                          bg=FC["surf"], fg=FC["mut"], font=(base_font, 8), anchor="w")
            g5.pack(fill="x")
            parts_.append(g5)
        if has_rep:                                  # un clic: su informe (como en la ventana principal)
            fly_click(parts_, lambda d_=sd_: fly_do(lambda: open_report(d_)))
            fly_hover([w__ for w__ in parts_ if w__ is not gpl], FC["surf"], FC["hover"])

    def fly_card_img(w, h, kind, col, hover):
        """Fondo redondeado de una tarjeta del panel (la de Refrescar PC lleva borde y brillo celeste)."""
        mg = px(10) if kind == "hero" else 0
        key = ("card", w, h, kind, col, hover)

        def make():
            if kind == "hero":
                face = FC["hero_h"] if hover else FC["hero"]
                return photo_rgba(*card_rgba(w, h, px(12), mg, face, face, FC["acc"], glow=FC["acc"],
                                             glow_a=((0.55 if hover else 0.38) if DK else (0.30 if hover else 0.20)),
                                             face_a=1.0, bw=max(1.0, px(1.2))))
            face = FC["hover"] if hover else FC["surf"]
            border = mix_color(FC["line"], col or FC["fg"], 0.40) if hover else FC["line"]
            return photo_rgba(*card_rgba(w, h, px(12), 0, face, face, border, line=col,
                                         line_h=max(2, px(2)) if col else 0, face_a=1.0, bw=max(1.0, px(1.0))))
        FLY.setdefault("live", set()).add(key)
        return fly_img(key, make), mg

    def fly_zone(f_, zx, y, zw, h, kind):
        """Zona de la flechita a la derecha de una tarjeta: línea fina, flecha y, al pasar el mouse, un fondo
        redondeado solo ahí (así se ve clarito si vas a tocar el botón o la flecha)."""
        cv = FLY["cv"]
        mz = f_._more
        z = mz.setdefault("ids", {})
        if not zw:
            for k_ in ("hl", "ch"):
                if k_ in z:
                    cv.itemconfigure(z[k_], state="hidden")
            return
        face = FC["hero"] if kind == "hero" else FC["surf"]
        # la flecha va en un cuadradito redondeado del mismo tamaño y a la misma distancia del borde que el ícono de
        # la izquierda (simétrico): apenas marcado en reposo, con el color del botón al pasar el mouse
        bs = px(34) if kind == "hero" else px(24)
        mr = px(12) if kind == "hero" else px(8)
        hc = mix_color(face, mz["col"], 0.30 if DK else 0.18)
        rc = mix_color(face, FC["fg"], 0.07 if DK else 0.05)
        on_im = fly_img(("zbox", bs, hc), lambda: photo_rgba(*card_rgba(bs, bs, px(8), 0, hc, hc, hc, bw=0.0)))
        off_im = fly_img(("zbox", bs, rc), lambda: photo_rgba(*card_rgba(bs, bs, px(8), 0, rc, rc, rc, bw=0.0)))
        mz["im"] = (off_im, on_im)
        if "hl" not in z:
            z["hl"] = cv.create_image(0, 0, anchor="nw")
            z["ch"] = cv.create_image(0, 0)
        bx0 = zx + zw - mr - bs
        by0 = y + (h - bs) // 2
        on_ = FLY.get("zh") is mz
        cv.coords(z["hl"], bx0, by0)
        cv.coords(z["ch"], bx0 + bs // 2, by0 + bs // 2)
        cv.itemconfigure(z["hl"], image=on_im if on_ else off_im, state="normal")
        cv.itemconfigure(z["ch"], image=I(mz["icon"], 14, mz["col"] if on_ else mz["rest"]), state="normal")
        for k_ in ("hl", "ch"):
            cv.tag_raise(z[k_])
        FLY.setdefault("zones", {})[id(mz)] = ((zx, y, zx + zw, y + h), mz)

    def fly_zone_hover(mz):
        """Ilumina la zona de la flecha bajo el mouse. Se decide por posición (movimiento del mouse sobre el
        lienzo), sin eventos de entrar/salir de cada dibujo: cambiar un dibujo bajo el mouse no genera eventos
        nuevos, así no puede quedar rebotando."""
        cv = FLY.get("cv")
        old = FLY.get("zh")
        if old is mz or cv is None:
            return
        FLY["zh"] = mz
        for m_, on_ in ((old, False), (mz, True)):
            if m_ is None or "ids" not in m_ or "hl" not in m_["ids"]:
                continue
            z = m_["ids"]
            cv.itemconfigure(z["hl"], image=m_["im"][1 if on_ else 0])
            cv.itemconfigure(z["ch"], image=I(m_["icon"], 14, m_["col"] if on_ else m_["rest"]))
        cv.configure(cursor="hand2" if mz is not None else "")

    def fly_zone_at(x, y):
        for (x0, y0, x1, y1), mz in FLY.get("zones", {}).values():
            if x0 <= x <= x1 and y0 <= y <= y1 and mz["show"]():
                return mz
        return None

    def fly_sect_vis(key, on):
        for s_ in FLY.get("sects", ()):
            if s_["key"] == key:
                s_["visible"] = bool(on)

    def fly_card_hover(frame, on):
        """Ilumina solo esa tarjeta (cambia su imagen de fondo; no se reacomoda nada)."""
        cv = FLY.get("cv")
        s_, i_ = frame._fly
        k_ = (id(s_), i_)
        (FLY["hov"].add if on else FLY["hov"].discard)(k_)
        try:
            b_ = s_.get("boxes", {}).get(i_)
            ids = s_.get("ids")
            if cv is None or b_ is None or not ids or ids[i_] is None:
                return
            im_, _mg = fly_card_img(b_[2], b_[3], s_["kind"], s_["colors"][i_], on)
            cv.itemconfigure(ids[i_][0], image=im_)
        except Exception:
            pass

    def fly_glow(rx, ry, col, a_):
        z = 8
        return fly_img(("glow", rx, ry, col, a_), lambda: photo_rgba(*deck_bg_rgba(
            max(4, 2 * rx // z), max(4, 2 * ry // z), [(0.5, 0.5, 0.5, 0.5, col, a_)], 1, (0, 0, 0, 0)), zoom=z))

    def fly_layout():
        """Acomoda las tarjetas del panel una debajo de la otra sobre el lienzo (cabecera y pie dibujados en él).
        Se llama al abrir y cuando algo cambia de tamaño; quieto no hace nada."""
        cv = FLY.get("cv")
        if cv is None:
            return
        try:
            cv.update_idletasks()
        except Exception:
            return
        W = FLY["W"]
        m, gap, pad = px(12), px(8), px(4)
        it = FLY["items"]
        try:
            sig = tuple((s_["visible"] or (s_["key"] == "last" and bool(s_["frames"][0].winfo_children())),
                         tuple(f_.winfo_reqheight() for f_ in s_["frames"])) for s_ in FLY["sects"])
        except Exception:
            sig = None
        if sig is not None and sig == FLY.get("sig") and "f0" in it:
            return                                    # nada cambió de tamaño: no se mueve nada (sin titileo)
        FLY["sig"] = sig
        FLY["live"] = set()
        if "title" not in it:
            if LOGO.get("i32"):
                it["logo"] = cv.create_image(m, px(12), anchor="nw", image=LOGO["i32"])
            tx_ = m + (LOGO["i32"].width() + px(10) if LOGO.get("i32") else 0)
            it["title"] = cv.create_text(tx_, px(11), anchor="nw", text="Diagnóstico", fill=FC["fg"],
                                         font=(base_font, 13, "bold"))
            it["sub"] = cv.create_text(tx_ + px(1), px(33), anchor="nw", text="PC · JUEGOS", fill=FC["acc"],
                                       font=(base_font, 7, "bold"))
            xs = px(28)
            xb = lambda hv: fly_img(("xbtn", xs, hv), lambda: photo_rgba(*card_rgba(
                xs, xs, px(8), 0, FC["hover"] if hv else FC["surf"], FC["hover"] if hv else FC["surf"],
                mix_color(FC["line"], FC["fg"], 0.3) if hv else FC["line"], face_a=1.0, bw=max(1.0, px(1.0)))))
            it["xb"] = cv.create_image(W - m - xs, px(12), anchor="nw", image=xb(False), tags=("xbtn",))
            it["xi"] = cv.create_image(W - m - xs // 2, px(12) + xs // 2, image=I("x", 15, FC["mut"]), tags=("xbtn",))
            cv.tag_bind("xbtn", "<Button-1>", fly_close)
            cv.bind("<Motion>", lambda e: fly_zone_hover(fly_zone_at(e.x, e.y)), add="+")
            cv.bind("<Leave>", lambda e: fly_zone_hover(None), add="+")
            cv.bind("<Button-1>", lambda e: (lambda mz: mz and mz["fn"]())(fly_zone_at(e.x, e.y)), add="+")
            cv.tag_bind("xbtn", "<Enter>", lambda e: (cv.itemconfigure(it["xb"], image=xb(True)),
                                                      cv.itemconfigure(it["xi"], image=I("x", 15, FC["fg"]))))
            cv.tag_bind("xbtn", "<Leave>", lambda e: (cv.itemconfigure(it["xb"], image=xb(False)),
                                                      cv.itemconfigure(it["xi"], image=I("x", 15, FC["mut"]))))
        y = px(12) + px(40) + px(8)
        for s_ in FLY["sects"]:
            frames = s_["frames"]
            vis = s_["visible"]
            if s_["key"] == "last":
                vis = bool(frames[0].winfo_children())
            ids = s_.setdefault("ids", [None] * len(frames))
            s_.setdefault("boxes", {})
            if not vis:
                for t_ in ids:
                    if t_ is not None:
                        cv.itemconfigure(t_[0], state="hidden")
                        cv.itemconfigure(t_[1], state="hidden")
                continue
            k_ = len(frames)
            cw = (W - 2 * m - gap * (k_ - 1)) // k_
            h = max(f_.winfo_reqheight() for f_ in frames) + 2 * pad
            for i_, f_ in enumerate(frames):
                x = m + i_ * (cw + gap)
                im_, mg = fly_card_img(cw, h, s_["kind"], s_["colors"][i_], (id(s_), i_) in FLY["hov"])
                if ids[i_] is None:
                    ids[i_] = (cv.create_image(0, 0, anchor="nw", tags=("card",)),
                               cv.create_window(0, 0, anchor="nw", window=f_))
                mz = getattr(f_, "_more", None)
                zw = (px(50) if s_["kind"] == "hero" else px(34)) if (mz and mz["show"]()) else 0
                cv.coords(ids[i_][0], x - mg, y - mg)
                cv.itemconfigure(ids[i_][0], image=im_, state="normal")
                cv.coords(ids[i_][1], x + pad, y + pad)
                cv.itemconfigure(ids[i_][1], width=cw - 2 * pad - zw, height=h - 2 * pad, state="normal")
                s_["boxes"][i_] = (x, y, cw, h)
                if mz:
                    fly_zone(f_, x + cw - zw, y, zw, h, s_["kind"])
            y += h + gap
            if s_["kind"] == "hero" and FLY.get("uptime"):
                t_up, c_up = FLY["uptime"]
                if "up" not in it:
                    it["upi"] = cv.create_image(0, 0, anchor="nw", image=I("clock", 12, c_up))
                    it["up"] = cv.create_text(0, 0, anchor="nw", text=t_up, fill=c_up, font=(base_font, 8),
                                              width=W - 2 * m - px(18))
                cv.coords(it["upi"], m + px(2), y - px(2))
                cv.coords(it["up"], m + px(18), y - px(3))
                bb = cv.bbox(it["up"])
                y = (bb[3] if bb else y + px(14)) + gap
        # pie: Abrir ventana · versión · Salir (pastillas dibujadas, como en la ventana principal)
        ph = px(28)
        if "f0" not in it:
            fnt = (base_font, 8, "bold")
            import tkinter.font as tkfont_
            fm_ = tkfont_.Font(root=root, family=base_font, size=8, weight="bold")
            for j_, (t_, fn_, ic_) in enumerate(FLY["foot"]):
                pw = px(12) + px(14) + px(6) + fm_.measure(t_) + px(12)
                pim = lambda hv, pw=pw: fly_img(("pill", pw, ph, hv), lambda: photo_rgba(*card_rgba(
                    pw, ph, ph // 2, 0, FC["hover"] if hv else FC["surf"], FC["hover"] if hv else FC["surf"],
                    mix_color(FC["line"], FC["fg"], 0.3) if hv else FC["line"], face_a=1.0, bw=max(1.0, px(1.0)))))
                tg = "f%d" % j_
                x0 = m if j_ == 0 else W - m - pw
                it[tg] = (cv.create_image(x0, 0, anchor="nw", image=pim(False), tags=(tg,)),
                          cv.create_image(x0 + px(12) + px(7), 0, image=I(ic_, 13, FC["mut"]), tags=(tg,)),
                          cv.create_text(x0 + px(12) + px(14) + px(6), 0, anchor="w", text=t_, fill=FC["fg"], font=fnt,
                                         tags=(tg,)))
                cv.tag_bind(tg, "<Button-1>", lambda e, f_=fn_: fly_do(f_))
                cv.tag_bind(tg, "<Enter>", lambda e, tg=tg, pim=pim: cv.itemconfigure(it[tg][0], image=pim(True)))
                cv.tag_bind(tg, "<Leave>", lambda e, tg=tg, pim=pim: cv.itemconfigure(it[tg][0], image=pim(False)))
                cv.tag_bind(tg, "<Enter>", lambda e: cv.configure(cursor="hand2"), add="+")
                cv.tag_bind(tg, "<Leave>", lambda e: cv.configure(cursor=""), add="+")
            vt, vf = FLY.pop("ver_txt", ("v" + VERSION, None))
            it["ver"] = cv.create_text(W // 2, 0, text=vt or ("v" + VERSION), fill=vf or FC["mut"],
                                       font=(base_font, 8), tags=("ver",))
            cv.tag_bind("ver", "<Button-1>", lambda e: upd_corner_click())
        for j_ in range(len(FLY["foot"])):
            a_, b_, c_ = it["f%d" % j_]
            x0 = cv.coords(a_)[0]
            cv.coords(a_, x0, y)
            cv.coords(b_, x0 + px(12) + px(7), y + ph // 2)
            cv.coords(c_, x0 + px(12) + px(14) + px(6), y + ph // 2)
        cv.coords(it["ver"], W // 2, y + ph // 2)
        y += ph + m
        # luces de fondo: celeste y violeta arriba, rosa abajo (imágenes fijas, se calculan una vez)
        if "g0" not in it:
            g_ = ((("#00c2d4", 0.45), ("#7a3cf0", 0.45), ("#ff2f8a", 0.32)) if DK else
                  (("#3fa9c4", 0.30), ("#8a72d6", 0.24), ("#d4689a", 0.20)))
            it["g0"] = cv.create_image(px(10), px(10), image=fly_glow(px(230), px(190), *g_[0]), tags=("glow",))
            it["g1"] = cv.create_image(W - px(10), px(10), image=fly_glow(px(230), px(190), *g_[1]), tags=("glow",))
            it["g2"] = cv.create_image(W // 2, 0, image=fly_glow(px(260), px(150), *g_[2]), tags=("glow",))
            cv.tag_lower("glow")
        cv.coords(it["g2"], W // 2, y)
        if int(cv.cget("height")) != y:
            cv.configure(height=y)

    def fly_place():
        """Tamaño justo para el contenido, pegado a la barra de tareas (crece hacia arriba si aparece el estado)."""
        w_ = FLY.get("win")
        if w_ is None:
            return
        fly_layout()
        w_.update_idletasks()
        W_, x_, y_top, y_bottom = FLY["place"]
        H_ = w_.winfo_reqheight()
        y_ = y_top if y_top is not None else y_bottom - H_
        geo_ = (W_, H_, x_, max(0, y_))
        if geo_ != FLY.get("geo") or FLY.get("win_geo_set") is not w_:
            w_.geometry("%dx%d+%d+%d" % geo_)
            FLY["win_geo_set"] = w_
        FLY["geo"] = geo_

    # ---- test de red rápido (desde el panel)
    NET = {"busy": False, "last": None, "prog": None, "note": "", "cancel": None}

    NET_SHORT = {"Excelente para jugar": "Excelente", "Bien para jugar": "Bien", "Regular": "Regular",
                 "Mal para jugar online": "Mal", "Sin internet": "Sin internet"}
    PILL = ({"ok": ("#0f3a24", "#7dffb5"), "warn": ("#3d2f05", "#ffcf5c"), "bad": ("#3d1010", "#ff8a8a"),
             "run": ("#04323b", DARK["neon"])} if DK else
            {"ok": ("#dff5e7", "#1f7a45"), "warn": ("#fff1cc", "#8a5a00"), "bad": ("#fde2e2", "#a32d2d"),
             "run": ("#e3ecf8", UI_ACCENT)})

    LINK = {"info": None, "t": 0.0, "busy": False}

    def link_refresh_async():
        """Cable o Wi-Fi (y banda): en un hilo, como mucho cada 15 s (no se vigila nada de fondo)."""
        if LINK["busy"] or time.time() - LINK["t"] < 15:
            return
        LINK["busy"] = True

        def work():
            try:
                info = net_link()
            except Exception:
                info = None
            q.put(("link_info", info))
        threading.Thread(target=work, name="red_tipo", daemon=True).start()
        ensure_poll()

    def link_done(info):
        LINK.update(info=info, t=time.time(), busy=False)
        net_row_update()

    def link_look():
        """(ícono, texto chico) de la conexión: el ícono de cable de Windows, o el de Wi-Fi con las rayitas de señal."""
        li = LINK.get("info") or {}
        k_ = li.get("kind")
        if k_ == "cable":
            return "device-desktop", "Cable"
        if k_ == "wifi":
            sg = li.get("signal")
            ic_ = "wifi" if sg is None or sg >= 75 else "wifi-l2" if sg >= 50 else "wifi-l1" if sg >= 25 else "wifi-l0"
            b_ = li.get("band")
            bt = (" %s GHz" % ("%g" % b_).replace(".", ",")) if b_ else ""
            return ic_, "Wi-Fi%s%s" % (bt, (" · señal %d %%" % sg) if sg is not None else "")
        if k_ == "movil":
            return "wifi", "Datos móviles"
        return "wifi", ""

    def net_row_update():
        N = FLY.get("net")
        if not N:
            return
        try:
            nic_name, link_txt = link_look()
            if N.get("link") is not None:
                N["link"].configure(text=link_txt)
                if link_txt:
                    N["link"].pack(side="left", padx=(px(6), 0), after=N["title"])
                else:
                    N["link"].pack_forget()
            def pill(text, kind):
                if not text:
                    N["pill"].pack_forget()
                    return
                bgp, fgp = PILL[kind]
                N["pill"].configure(text=text, bg=bgp, fg=fgp)
                N["pill"].pack(side="left", padx=(px(7), 0),
                               after=N["link"] if N["link"].winfo_manager() else N["title"])
            if NET["busy"]:
                N["ic"].configure(image=fly_ibox(nic_name, FC["acc"], size=28, ipt=16))
                N["ping"].configure(text="")
                if NET.get("cancel") is not None and NET["cancel"].is_set():
                    pill("Cancelando…", "run")
                    N["sub"].configure(text="Cortando las descargas de prueba…", fg=FC["mut"])
                else:
                    pill("Probando…", "run")
                    N["sub"].configure(text="30 s · tocá de nuevo para cancelar (o cerrá el panel: te aviso al "
                                            "terminar)", fg=FC["mut"])
            elif NET["note"]:
                N["ic"].configure(image=fly_ibox(nic_name, LVL_COL["warn"], size=28, ipt=16))
                pill("", "warn")
                N["ping"].configure(text="")
                N["sub"].configure(text=NET["note"], fg=LVL_COL["warn"])
            elif NET["last"]:
                word, lvl, _tip = NET["last"]["grade"]
                P3 = NET["last"]["phases"]
                why = net_reason(P3["idle"], P3["down"], P3["up"])
                N["ic"].configure(image=fly_ibox(nic_name, LVL_COL.get(lvl, FC["mut"]), size=28, ipt=16))
                pill(NET_SHORT.get(word, word), lvl if lvl in PILL else "warn")
                N["ping"].configure(text=("%.0f ms" % P3["idle"]["med"]) if P3["idle"]["med"] is not None else "")
                N["sub"].configure(text="%s · tocá para repetir" % (why[:1].upper() + why[1:]), fg=FC["mut"])
            else:
                N["ic"].configure(image=fly_ibox(nic_name, "#2ee6c8" if DK else "#0f8b8d", size=28, ipt=16))
                pill("", "ok")
                N["ping"].configure(text="")
                N["sub"].configure(text="Probar la red para jugar online (30 s)", fg=FC["mut"])
        except Exception:
            log_event("WARN", "No se pudo actualizar la fila de la red", sys.exc_info())
        fly_relayout()

    def upd_row_update():
        U_ = FLY.get("upd")
        if not U_:
            return
        try:                                       # el panel ya se cerró: sus widgets no existen más
            if FLY.get("win") is None or not U_["wrap"].winfo_exists():
                return
        except Exception:
            return
        try:
            av = upd_available()
            if UPD["busy"]:
                U_["title"].configure(text="Instalando la versión nueva…")
                U_["sub"].configure(text="El programa se va a reiniciar solo.")
            elif av:
                U_["title"].configure(text="Versión nueva %s" % av[2])
                U_["sub"].configure(text=(UPD["note"] if "No se pudo" in UPD["note"] or "Esperá" in UPD["note"]
                                          else "Tocá para instalarla (el programa se reinicia solo)."))
            want_ = bool(UPD["busy"] or av)
            cur_ = next((s_["visible"] for s_ in FLY.get("sects", ()) if s_["key"] == "upd"), want_)
            if cur_ != want_:
                fly_sect_vis("upd", want_)
                if FLY.get("geo"):
                    fly_place()
        except Exception:
            log_event("WARN", "No se pudo actualizar el aviso de versión nueva", sys.exc_info())

    def net_start():
        if NET["busy"]:                              # tocar de nuevo mientras prueba: cancela
            c_ = NET.get("cancel")
            if c_ is not None and not c_.is_set():
                c_.set()
                net_row_update()
            return
        if S["pm"] is not None:
            NET["note"] = "Terminá la medición del juego antes de probar la red."
            net_row_update()
            return
        if S.get("net_task"):
            NET["note"] = "Ya hay una prueba de red corriendo en la ventana principal."
            net_row_update()
            return
        cev = threading.Event()
        NET.update(busy=True, note="", prog=(0, 3 * NETTEST_PHASE_S, "ping sin carga"), cancel=cev)
        net_row_update()
        say("» Probando la red (30 s: sin carga, descargando y subiendo)...")

        def work():
            try:
                r = net_quick_test(cev, lambda d, n, lb: q.put(("net_prog", d, n, lb)))
                q.put(("net_done", r))
            except Cancelled:
                q.put(("net_done", "cancel"))
            except Exception:
                log_event("ERROR", "Falló el test de red", sys.exc_info())
                q.put(("net_done", None))
        threading.Thread(target=work, name="test_red", daemon=True).start()
        ensure_poll()

    def net_done(r):
        NET["busy"] = False
        NET["prog"] = None
        NET["cancel"] = None
        if r == "cancel":                            # queda lo que había antes (el último resultado, si hubo)
            say("Test de red cancelado.")
        elif r is None:
            NET["note"] = "No se pudo hacer el test de red (detalle en error_log.txt)."
            say(NET["note"])
            tray_notify(NET["note"])
        else:
            NET["last"] = r
            tiles_refresh(True)                      # el cuadro "Red" de la ventana muestra lo mismo que el panel
            txt_, tip_ = net_summary(r)
            say("Test de red: " + txt_ + ((" " + tip_) if tip_ else ""))
            tray_notify("Red: " + txt_[:200])
        net_row_update()

    def fly_status_text():
        """Lo que está haciendo el programa ahora (medición, chequeo, Refrescar PC...), o '' si nada."""
        if NET["busy"] and NET["prog"]:
            d_, n_, lb_ = NET["prog"]
            return "Probando la red: %s" % lb_, 100.0 * d_ / max(n_, 1)
        if RF["busy"] and RF["step"]:
            return RF["step"], None
        if PG["running"]:
            t_ = prog_title.get()
            pct = float(pbar.cget("value")) if PG["det"] else None
            if S["pm"] is not None and not t_.lower().startswith("midiendo"):
                t_ = "Midiendo: " + t_
            return t_, pct
        if S["pm"] is not None:
            return "Midiendo un juego…", None
        return "", None

    def fly_sweep():
        """Franja que va y viene suave (30 cuadros por segundo), solo con el panel abierto y una tarea sin porcentaje."""
        w_ = FLY.get("win")
        if w_ is None or not FLY.get("sweep") or "status" not in FLY:
            FLY["sweep"] = False
            return
        st_fill = FLY["status"][3]
        ph = (time.time() % 1.6) / 1.6
        x = 0.5 - 0.5 * math.cos(ph * 2 * math.pi)            # ida y vuelta con freno en los extremos
        try:
            st_fill.place(relx=x * 0.72, y=0, relheight=1, relwidth=0.28)
            w_.after(33 if anim_on() else 250, fly_sweep)
        except Exception:
            FLY["sweep"] = False

    def fly_game_state():
        """Botón de medir en el panel: (texto, ícono, se puede tocar). El mismo botón empieza y termina."""
        if S["pm"] is not None or NO["mn"] is not None:
            return "Terminar y ver", "player-stop", True
        if S["busy"]:
            return "Esperá…", "player-pause", False
        return "Medir un juego", "player-play", True

    def fly_game_click():
        """Empieza o termina la medición sin cerrar el panel (la línea de estado muestra cómo va)."""
        if not fly_game_state()[2]:
            return
        btn_game.invoke()
        if FLY.get("win") is not None:
            FLY["win"].after(150, fly_game_refresh)

    def fly_game_cancel():
        """Cancelar la medición desde el panel. Sin ventanita aparte (el panel se cierra al perder el foco y se
        llevaba la pregunta con él): el primer toque en la cruz pide confirmar en el mismo botón, el segundo
        (dentro de 4 s) cancela."""
        c_ = PG.get("cancel")
        if not c_:
            return
        if time.time() - FLY.get("cancel_arm", 0) > 4:
            FLY["cancel_arm"] = time.time()
            fly_game_refresh()
            if FLY.get("win") is not None:
                FLY["win"].after(4100, fly_game_refresh)
            return
        FLY["cancel_arm"] = 0
        live_var.set("Cancelando...")
        try:
            c_(confirm=False)
        except TypeError:
            c_()
        fly_game_refresh()

    def fly_game_refresh():
        gb_ = FLY.get("game_btn")
        if gb_ is None:
            return
        try:
            if not gb_.winfo_exists():
                return
            gt_, gi_, ge_ = fly_game_state()
            # la zona de la derecha: flecha de opciones sin medir; cruz para cancelar mientras se mide
            mode_ = "menu" if (gt_ == "Medir un juego" and ge_) else (
                "cancel" if (gt_ == "Terminar y ver" and PG.get("cancel")) else None)
            if FLY.get("game_mode") != mode_:         # solo si cambió (nada de redibujar seguido)
                FLY["game_mode"] = mode_
                FLY["game_more_on"] = mode_ is not None
                mz_ = getattr(FLY.get("game_fr"), "_more", None)
                if mz_ is not None:
                    if mode_ == "cancel":
                        mz_.update(icon="x", col=LVL_COL["bad"], rest=mix_color(FC["mut"], LVL_COL["bad"], 0.35),
                                   fn=fly_game_cancel)
                    else:
                        mz_.update(icon="chevron-down-bold", col=card_colors[0], rest=FC["mut"],
                                   fn=lambda a_=FLY["game_fr"]: meas_menu(a_, topmost=True))
                FLY["sig"] = None
                fly_relayout()
            armed_ = mode_ == "cancel" and time.time() - FLY.get("cancel_arm", 0) <= 4
            txt_ = "¿Cancelar?" if armed_ else gt_
            if gb_.cget("text") != txt_:
                gb_.configure(text=txt_, image=fly_ibox(gi_, card_colors[0] if ge_ else FC["mut"], size=24, ipt=13,
                                                        pad=6),
                              fg=LVL_COL["bad"] if armed_ else (FC["fg"] if ge_ else FC["mut"]),
                              cursor="hand2" if ge_ else "")
        except Exception:
            pass

    def fly_tick(first=False):
        """Actualiza la línea de estado del panel cada medio segundo, solo mientras el panel está abierto."""
        w_ = FLY.get("win")
        if w_ is None or "status" not in FLY:
            return
        sf, st_l, st_bar, st_fill = FLY["status"]
        t_, pct = fly_status_text()
        fly_game_refresh()
        try:
            if t_:
                if st_l.cget("text") != t_:
                    st_l.configure(text=t_)
                if not FLY.get("st_on"):
                    FLY["st_on"] = True
                    fly_sect_vis("status", True)
                    if not first:
                        fly_place()
                if pct is not None:
                    FLY["sweep"] = False
                    anim_fill(st_fill, pct / 100.0)
                else:
                    if not FLY.get("sweep"):                 # sin porcentaje real: una franja que va y viene
                        FLY["sweep"] = True
                        fly_sweep()
            elif FLY.get("st_on") or first:
                was = FLY.get("st_on")
                FLY["st_on"] = False
                fly_sect_vis("status", False)
                if was and not first:
                    fly_place()
            w_.after(500, fly_tick)
        except Exception:
            pass

    def fly_check_focus():
        w_ = FLY["win"]
        if w_ is None:
            return
        if time.time() - FLY.get("opened_at", 0) < 0.6:      # recién abierto: Windows a veces le saca el foco un instante
            try:
                w_.focus_force()
            except Exception:
                pass
            return
        try:
            f_ = w_.focus_get()
        except Exception:
            f_ = None
        mm_ = MM.get("win")
        if mm_ is not None and f_ is not None and str(f_).split(".")[1:2] == str(mm_).split(".")[1:2]:
            return                                   # se abrió el menú de la medición desde el panel: sigue abierto
        if f_ is None or str(f_).split(".")[1:2] != str(w_).split(".")[1:2]:
            fly_close()

    root._fly_open = fly_open          # para las pruebas automáticas
    root._rf_open = rf_open
    root._net_start = net_start

    AUTO = {"busy": False, "told": False}

    def on_autostart():
        if AUTO["busy"]:
            return
        AUTO["busy"] = True
        want = bool(autostart_var.get())
        ensure_poll()

        def work():
            try:
                ok_, msg_ = autostart_enable() if want else autostart_disable()
            except Exception:
                log_event("ERROR", "Falló el cambio de inicio con Windows", sys.exc_info())
                ok_, msg_ = False, "No se pudo cambiar el inicio con Windows (detalle en error_log.txt)."
            q.put(("autostart_done", ok_, msg_, want))
        threading.Thread(target=work, name="inicio_windows", daemon=True).start()
        if want and TRAY["icon"] is None and IS_WINDOWS:
            TRAY["want"] = True
            bg(lambda: (pip_install("pystray", lambda m_: q.put(("log", m_))) if not tray_available() else None,
                        q.put(("tray_ready",)) if tray_available() else None), "Preparando el ícono de la bandeja")

    def on_close_button():
        """La X: con 'Iniciar con Windows' activo (y el ícono en la bandeja) solo oculta la ventana; si no, cierra."""
        if autostart_var.get() and TRAY["icon"] is not None:
            save_settings(current_settings())
            root.withdraw()
            root.after(1500, trim_memory)
            if not AUTO["told"]:
                AUTO["told"] = True
                log_event("INFO", "Ventana oculta en la bandeja con la X (modo inicio con Windows)")
            return
        close()

    # ---- actualizaciones (ver update_* más arriba)
    UPD = {"local": (None, None), "online": None, "busy": False, "note": "", "scan": False}

    def upd_available():
        """('local', ruta, versión) o ('online', info, versión) con la versión más nueva disponible, o None."""
        lp, lv = UPD["local"]
        on = UPD["online"]
        best = None
        if lp and lv and version_tuple(lv) > version_tuple(VERSION):
            best = ("local", lp, lv)
        if on and version_tuple(on["version"]) > version_tuple(VERSION) and (
                best is None or version_tuple(on["version"]) > version_tuple(best[2])):
            best = ("online", on, on["version"])
        return best

    def upd_scan(force_online=False, wait=False):
        """Mira Descargas (instantáneo) y, si toca (una vez por día o 'Buscar ahora'), GitHub. En un hilo aparte."""
        if UPD["scan"]:
            return
        UPD["scan"] = True
        due = force_online or (time.time() - float(ST.get("upd_checked") or 0) >= UPDATE_CHECK_EVERY_S)

        def work():
            local, online, err = (None, None), None, ""
            try:
                local = update_find_local()
            except Exception:
                log_event("WARN", "Actualizaciones: no se pudo mirar Descargas", sys.exc_info())
            if UPDATE_REPO and due:
                try:
                    online = update_check_online()
                except Exception as e:
                    err = "No se pudo consultar GitHub (%s)." % str(e)[:80]
                    log_event("INFO", "Actualizaciones: sin respuesta de GitHub", context=str(e)[:200])
            q.put(("upd_state", local, online, err, due and not err))
        if wait:
            work()
        else:
            threading.Thread(target=work, name="actualizaciones", daemon=True).start()
            ensure_poll()

    def upd_state(local, online, err, checked):
        UPD["scan"] = False
        UPD["local"] = local or (None, None)
        if online is not None or checked:
            UPD["online"] = online
        if checked:
            ST["upd_checked"] = time.time()
        av = upd_available()
        msg = ("Hay una versión nueva: %s (tenés la %s)." % (av[2], VERSION)) if av else (
            "Tenés la última versión (%s)." % VERSION if (checked or not UPDATE_REPO) else "")
        if err:
            msg = (msg + " " if msg else "") + err
        UPD["note"] = msg
        if UPD.pop("user_check", False):          # buscó a pedido: decir el resultado un momento
            UPD["corner"] = "Sin conexión" if err else ("Al día ✓" if not av else "")
            root.after(4000, lambda: (UPD.update(corner=""), upd_refresh_ui()))
        upd_refresh_ui()
        if av and ST.get("upd_seen") != av[2]:
            ST["upd_seen"] = av[2]
            say("Actualización disponible: versión %s. Instalala desde el panel de la bandeja o en Opciones "
                "avanzadas → Actualizaciones." % av[2])
            tray_notify("Versión nueva %s lista para instalar: tocá el ícono de la bandeja." % av[2])

    def upd_install(src=None, allow_older=False):
        """Instala la versión disponible (o el archivo src) y reinicia el programa."""
        if UPD["busy"]:
            return
        if S["pm"] is not None or S["busy"] or RF["busy"] or CL["busy"]:
            UPD["note"] = "Esperá a que termine lo que se está haciendo (medición, chequeo o limpieza) y probá de nuevo."
            upd_refresh_ui()
            return
        av = None if src else upd_available()
        if src is None and av is None:
            return
        UPD["busy"] = True
        UPD["note"] = "Instalando…"
        upd_refresh_ui()

        def work():
            try:
                if src:
                    with open(src, "rb") as f:
                        data = f.read()
                    from_dl = None
                elif av[0] == "local":
                    with open(av[1], "rb") as f:
                        data = f.read()
                    from_dl = av[1]
                else:
                    data = update_download(av[1])
                    from_dl = None
                ver = update_apply(data, allow_older=allow_older)
                if from_dl:                       # ya quedó guardada en 'versiones': se saca de Descargas
                    try:
                        os.remove(from_dl)
                    except OSError:
                        pass
                q.put(("upd_done", ver, ""))
            except Exception as e:
                log_event("ERROR", "No se pudo actualizar", sys.exc_info())
                q.put(("upd_done", None, str(e)[:200]))
        threading.Thread(target=work, name="actualizar", daemon=True).start()
        ensure_poll()

    def upd_done(ver, err):
        UPD["busy"] = False
        if not ver:
            UPD["note"] = "No se pudo actualizar: %s. El programa quedó como estaba." % err
            say(UPD["note"])
            tray_notify(UPD["note"])
            upd_refresh_ui()
            return
        say("Versión %s instalada. Reiniciando el programa…" % ver)
        hidden = root.state() != "normal"
        try:
            save_settings(current_settings())
            relaunch_after_update(hidden)
        except Exception:
            log_event("ERROR", "No se pudo reabrir el programa después de actualizar", sys.exc_info())
            say("Quedó instalada la versión %s: cerrá y abrí el programa para usarla." % ver)
            return
        close()

    def upd_from_file():
        from tkinter import filedialog, messagebox
        p_ = filedialog.askopenfilename(title="Elegí el archivo del programa (diagnostico_bios.pyw)",
                                        initialdir=downloads_dir() or APP_DIR,
                                        filetypes=[("Programa", "*.pyw"), ("Todos", "*.*")])
        if not p_:
            return
        try:
            with open(p_, "rb") as f:
                ver, err = update_check_source(f.read())
        except OSError as e:
            ver, err = None, str(e)
        if err:
            messagebox.showerror(APP_TITLE, "Ese archivo no sirve: %s." % err)
            return
        older = version_tuple(ver) <= version_tuple(VERSION)
        if older and not messagebox.askyesno(APP_TITLE, "Ese archivo es la versión %s y tenés la %s. ¿Instalarla igual?"
                                             % (ver, VERSION)):
            return
        upd_install(p_, allow_older=older)

    def upd_rollback():
        from tkinter import messagebox
        sel = upd_ver_var.get().split(" ")[0]
        p_ = next((p for v, p in versions_list() if v == sel), None)
        if not p_:
            return
        if not messagebox.askyesno(APP_TITLE, "¿Volver a la versión %s? La que tenés ahora (%s) queda guardada."
                                   % (sel, VERSION)):
            return
        upd_install(p_, allow_older=True)

    def upd_corner_click():
        """Clic en la versión (ventana o panel): si hay una nueva, la instala; si no, busca ahora."""
        if upd_available():
            upd_install()
            return
        UPD["user_check"] = True
        UPD["corner"] = "Buscando…"
        upd_refresh_ui()
        upd_scan(force_online=True)

    def upd_refresh_ui():
        av_ = upd_available()
        try:
            if UPD["busy"]:
                ver_lbl.configure(text="Instalando…", fg=DARK["neon"] if DK else "#ffffff")
            elif av_:
                ver_lbl.configure(text="Actualizar a v%s" % av_[2], fg=DARK["neon"] if DK else "#ffffff")
            elif UPD.get("corner"):
                ver_lbl.configure(text=UPD["corner"], fg=VER_FG)
            else:
                ver_lbl.configure(text="v" + VERSION, fg=VER_FG)
        except Exception:
            pass
        try:
            F_ = FLY.get("ver")
            if F_ is not None:
                F_.configure(text=("Actualizar a v%s" % av_[2]) if av_ else (UPD.get("corner") or "v" + VERSION),
                             fg=FC["acc"] if av_ else FC["mut"])
        except Exception:
            pass
        try:
            upd_note.configure(text=UPD["note"] or ("Tenés la versión %s." % VERSION))
            av = upd_available()
            if av:
                upd_btn_inst.configure(text="Instalar la versión %s" % av[2], state="normal")
                upd_btn_inst.pack(side="left", padx=(0, px(8)))
            else:
                upd_btn_inst.pack_forget()
            vs = ["%s%s" % (v, " (la actual)" if v == VERSION else "") for v, _p in versions_list()]
            upd_ver_cb.configure(values=vs)
            if vs and not upd_ver_var.get():
                upd_ver_var.set(vs[0])
        except Exception:
            pass
        upd_row_update()
    root._upd_install = upd_install              # para las pruebas automáticas

    # ---- modo juego (ver game_mode_on/off)
    GM = {"on": False, "auto": False, "busy": False, "state": None, "msg": ""}

    def gm_toggle(on=None, auto=False):
        """Prende o apaga el modo juego en un hilo aparte (parar servicios tarda unos segundos)."""
        if GM["busy"]:
            return
        on = (not GM["on"]) if on is None else on
        if on == GM["on"]:
            return
        GM["busy"] = True
        GM["auto"] = auto if on else False
        gm_row_update()
        measuring = S["pm"] is not None

        def work():
            try:
                if on:
                    st = game_mode_on(trim=not measuring)          # midiendo: no se toca la RAM (el juego ya corre)
                    q.put(("gm_done", True, st))
                else:
                    game_mode_off(GM["state"])
                    q.put(("gm_done", False, None))
            except Exception:
                log_event("ERROR", "Modo juego: falló el cambio", sys.exc_info())
                q.put(("gm_done", None, None))
        threading.Thread(target=work, name="modo_juego", daemon=True).start()
        ensure_poll()

    def gm_done(on, st):
        GM["busy"] = False
        if on is None:
            GM["msg"] = "No se pudo cambiar el modo juego (detalle en error_log.txt)."
        elif on:
            GM["on"], GM["state"] = True, st
            names = [lbl for n, lbl in GM_SERVICES if n in (st or {}).get("services", [])]
            parts = []
            if names:
                parts.append("pausado: " + ", ".join(names))
            if (st or {}).get("freed_mb"):
                parts.append("%.1f GB de RAM liberados" % (st["freed_mb"] / 1024))
            if (st or {}).get("power"):
                parts.append("energía en 'Equilibrado'")
            if not is_admin():
                parts.append("sin permiso de administrador no se pausan servicios")
            GM["msg"] = ("Modo juego activado" + (": " + "; ".join(parts) if parts else "") + ".")
            bad = [x for x in game_settings_check() if not x[2]]
            if bad:
                GM["msg"] += " Hay %d ajuste(s) de Windows para mejorar en Opciones avanzadas → Modo juego." % len(bad)
        else:
            GM["on"], GM["state"], GM["auto"] = False, None, False
            GM["msg"] = "Modo juego apagado: todo volvió a como estaba."
        say(GM["msg"])
        if FLY.get("win") is None:
            tray_notify(GM["msg"])
        gm_row_update()
        set_status()

    def gm_row_update():
        G_ = FLY.get("gm")
        if not G_:
            return
        try:
            if not G_["sub"].winfo_exists():
                return
            if GM["busy"]:
                G_["ic"].configure(image=fly_ibox("device-gamepad-2", FC["acc"], size=28, ipt=16))
                G_["pill"].configure(text="…", bg=PILL["run"][0], fg=PILL["run"][1])
                G_["pill"].pack(side="left", padx=(px(7), 0), after=G_["title"])
                G_["sub"].configure(text="Apagando…" if GM["on"] else "Prendiendo…", fg=FC["mut"])
            elif GM["on"]:
                G_["ic"].configure(image=fly_ibox("device-gamepad-2", LVL_COL["ok"], size=28, ipt=16))
                G_["pill"].configure(text="Activado", bg=PILL["ok"][0], fg=PILL["ok"][1])
                G_["pill"].pack(side="left", padx=(px(7), 0), after=G_["title"])
                names = [lbl for n, lbl in GM_SERVICES if n in (GM["state"] or {}).get("services", [])]
                G_["sub"].configure(text=("Pausado: %s · " % ", ".join(names) if names else "") +
                                    ("se apaga al terminar la medición" if GM["auto"] else "tocá para apagar"),
                                    fg=FC["mut"])
            else:
                G_["ic"].configure(image=fly_ibox("device-gamepad-2", "#b26bff" if DK else "#7a5af5", size=28, ipt=16))
                G_["pill"].pack_forget()
                G_["sub"].configure(text="Pausa actualizaciones y búsqueda, y libera RAM · tocá para prender",
                                    fg=FC["mut"])
        except Exception:
            log_event("WARN", "No se pudo actualizar la fila del modo juego", sys.exc_info())
        fly_relayout()

    def gm_settings_refresh():
        try:
            for w__ in gm_set_fr.winfo_children():
                w__.destroy()
            items = game_settings_check()
            if not items:
                ttk.Label(gm_set_fr, text="(Solo en Windows)").pack(anchor="w")
            for key, name, ok, desc in items:
                col_ = LVL_COL_MAIN["ok"] if ok else LVL_COL_MAIN["warn"]
                ttk.Label(gm_set_fr, text="%s — %s" % (name, "bien" if ok else "conviene corregirlo"),
                          image=I("circle-check" if ok else "alert-triangle", 14, col_, gap=6), compound="left",
                          foreground=col_).pack(anchor="w")
                ttk.Label(gm_set_fr, text=desc, foreground=note_fg).pack(anchor="w", padx=(px(20), 0))
            gm_fix_btn.configure(state="normal" if any(not x[2] for x in items) else "disabled")
            hv = hvci_state()
            if hv is not None:          # es seguridad: solo se informa y se abre la pantalla de Windows; decide el usuario
                col_ = LVL_COL_MAIN["ok"] if not hv else note_fg
                ttk.Label(gm_set_fr, text="Integridad de memoria (aislamiento del núcleo) — %s" % (
                    "prendida" if hv else "apagada"), image=I("circle-check" if not hv else "alert-triangle", 14,
                                                               LVL_COL_MAIN["ok"] if not hv else LVL_COL_MAIN["warn"],
                                                               gap=6), compound="left",
                          foreground=LVL_COL_MAIN["ok"] if not hv else LVL_COL_MAIN["warn"]).pack(anchor="w", pady=(px(4), 0))
                ttk.Label(gm_set_fr, wraplength=px(560), justify="left", foreground=note_fg, text=(
                    "Protege contra controladores maliciosos. Microsoft reconoce que en algunas PC le resta rendimiento "
                    "a los juegos. Si querés probar: apagala, reiniciá y medí el mismo juego para comparar; si no "
                    "cambia nada, volvé a prenderla." if hv else
                    "No le resta rendimiento a los juegos. Si la prendés por seguridad, medí un juego antes y después.")
                          ).pack(anchor="w", padx=(px(20), 0))
                ttk.Button(gm_set_fr, text="Abrir Aislamiento del núcleo",
                           command=lambda: open_target("windowsdefender://coreisolation")).pack(
                    anchor="w", padx=(px(20), 0), pady=(px(3), 0))
        except Exception:
            log_event("WARN", "No se pudieron revisar los ajustes de juegos", sys.exc_info())

    def gm_settings_fix_ui():
        try:
            ch = game_settings_fix([x[0] for x in game_settings_check() if not x[2]])
            say("Ajustes de Windows para juegos corregidos (%d). Se aplican al abrir el próximo juego; si alguno trae "
                "problemas, tocá 'Deshacer mis cambios'." % len(ch))
        except Exception:
            log_event("ERROR", "No se pudieron corregir los ajustes de juegos", sys.exc_info())
            say("No se pudieron corregir los ajustes de juegos (detalle en error_log.txt).")
        gm_settings_refresh()

    def gm_settings_undo_ui():
        n_ = game_settings_undo()
        say("Ajustes de juegos: %s." % ("se deshicieron %d cambio(s)" % n_ if n_ else "no había cambios hechos desde "
                                        "este programa"))
        gm_settings_refresh()

    def on_unmap(event):
        # minimizar con la bandeja activa: la ventana se oculta y queda solo el ícono al lado del reloj
        if event.widget is root and TRAY["icon"] is not None and tray_var.get():
            root.after(10, lambda: root.withdraw() if root.state() == "iconic" else None)
    root.bind("<Unmap>", on_unmap)

    def tk_exc(exc, val, tb):
        log_event("ERROR", "Excepción en la interfaz", (exc, val, tb))
        say("Error en la interfaz (detalle en error_log.txt).")
    root.report_callback_exception = tk_exc
    root.protocol("WM_DELETE_WINDOW", on_close_button)
    # si otra copia (o Windows) muestra la ventana mientras estaba oculta en la bandeja, Tk se pone al día
    BOOT = {"t0": time.time(), "user": False, "logged": False}

    def on_map(e):
        if e.widget is not root:
            return
        if START_HIDDEN[0] and not BOOT["user"] and time.time() - BOOT["t0"] < 60:
            # arrancó con Windows y nadie pidió la ventana: se vuelve a la bandeja (y se anota quién la mostró)
            if not BOOT["logged"]:
                BOOT["logged"] = True
                import traceback
                log_event("INFO", "Al iniciar con Windows algo mostró la ventana: se volvió a ocultar en la bandeja",
                          context="".join(traceback.format_stack(limit=8))[-1500:])
            root.after(10, root.withdraw)
            return
        if root.state() == "withdrawn":
            root.deiconify()
        if FIRST_SHOW["pending"]:            # la mostró otra copia: oscurecer la barra y hacerla visible
            FIRST_SHOW["pending"] = False
            dark_title_bar(root)
            try:
                root.attributes("-alpha", 1.0)
            except Exception:
                pass
    root.bind("<Map>", on_map, add="+")

    say(HELP_TEXT)
    say(_where_log())
    set_status()
    reflow()
    S["poll_id"] = None
    root.after(300, lambda: bg(lambda: task_startup(source_var.get()), "Preparando", done_msg="Listo para usar"))
    if ST.get("last_version") != VERSION:          # recién actualizado (o primera vez)
        if ST.get("last_version"):
            say("Programa actualizado: %s → %s." % (ST["last_version"], VERSION))
            UPD["just_updated"] = ST["last_version"]
        ST["last_version"] = VERSION
    if START_HIDDEN[0]:             # arrancó con Windows: directo a la bandeja, sin mostrar la ventana
        root.withdraw()

        def _fallback():            # si el ícono de la bandeja no pudo crearse, que quede minimizada en la barra
            if TRAY["icon"] is None and root.state() == "withdrawn":
                FIRST_SHOW["pending"] = False
                try:
                    root.attributes("-alpha", 1.0)
                except Exception:
                    pass
                root.iconify()
        root.after(45000, _fallback)
    root.after(6000, trim_memory)                  # ya arrancó: se suelta lo que quedó de leer el programa
    return root


def selftest():
    """Prueba de la lógica sin interfaz ni Windows."""
    sysinfo = {"cpu": [{"Name": "AMD Ryzen 5 9600X", "NumberOfCores": 6, "NumberOfLogicalProcessors": 12}],
               "ram": [{"DeviceLocator": "A2", "Manufacturer": "G.Skill", "PartNumber": "F5-6400J3039G16GX2-TZ5NRW",
                        "Capacity": 17179869184, "Speed": 6400, "ConfiguredClockSpeed": 6400, "ConfiguredVoltage": 1400}] * 2,
               "bios": [{"SMBIOSBIOSVersion": "F12e", "ReleaseDate": "2026-01-01"}], "board": [], "gpu": []}
    events = {"whea": [{"t": "2026-11-21T10:00:00", "Id": 19, "LevelDisplayName": "Advertencia",
                        "msg": "Reported by component: Processor Core Error Source: Corrected Machine Check Processor APIC ID: 5"}],
              "kp41": [], "bsod": []}
    mon = {"duration": 900, "stress": False, "stats": {
        ("Cpu", "AMD Ryzen 5 9600X", "Temperature", "Core (Tctl/Tdie)"): {"min": 40, "max": 71, "avg": 62, "n": 900, "last": 60},
        ("Cpu", "AMD Ryzen 5 9600X", "Power", "Package"): {"min": 30, "max": 101, "avg": 80, "n": 900, "last": 90},
        ("Cpu", "AMD Ryzen 5 9600X", "Voltage", "SoC"): {"min": 1.2, "max": 1.28, "avg": 1.27, "n": 900, "last": 1.27}}}
    text, verdict = build_report(sysinfo, events, mon, {"admin": True, "sensors_ok": True,
                                                        "window_desc": "últimos 7 día(s)", "ram_test_marked": False})
    print(text)
    return verdict


def main():
    log_event("INFO", "Inicio del programa", context="Python %s, %s, admin=%s" % (sys.version.split()[0], sys.platform, is_admin()))
    if "--selftest" in sys.argv:
        selftest()
        return
    if sys.version_info < MIN_PYTHON:
        notify_error(APP_TITLE, "Se necesita Python %d.%d o superior." % MIN_PYTHON)
        return
    if not IS_WINDOWS:
        notify_error(APP_TITLE, "Este programa está pensado para Windows (usa PowerShell y el registro de eventos de Windows).")
        return
    START_HIDDEN[0] = AUTOSTART_ARG in sys.argv
    if not is_admin() and "--relanzado" not in sys.argv and "--sin-admin" not in sys.argv:
        try:
            want_admin = bool(load_settings().get("ask_admin", True))
        except Exception:
            want_admin = True
        if want_admin:
            if relaunch_as_admin([a for a in sys.argv[1:] if a.startswith("--")]):
                log_event("INFO", "Se pidió permiso de administrador al abrir; sigue la copia con permisos")
                return
            log_event("INFO", "No se dio permiso de administrador al abrir; el programa sigue sin esos permisos")
    if not acquire_single_instance(wait_s=15.0 if "--relanzado" in sys.argv else 0.0):
        if START_HIDDEN[0]:          # ya estaba abierto: el inicio de Windows no hace nada más
            return
        if not bring_existing_to_front():
            notify_error(APP_TITLE, "El programa ya está abierto. Buscalo en la barra de tareas.")
        log_event("INFO", "Se intentó abrir una segunda copia; se trajo al frente la existente")
        return
    hang_watch(45, "arranque")
    root = build_ui()
    root.after(800, hang_ok)                       # el bucle de la ventana ya responde: se deja de vigilar
    root.after(0, lambda: log_event("INFO", "Listo en %.1f s desde que Windows lo abrió%s" % (
        proc_age_s(), " (inicio con Windows)" if START_HIDDEN[0] else "")))
    root.mainloop()


def proc_age_s():
    """Segundos desde que se creó este proceso (para saber cuánto tarda en abrir)."""
    try:
        import ctypes
        from ctypes import wintypes
        k32 = ctypes.windll.kernel32
        k32.GetCurrentProcess.restype = ctypes.c_void_p
        k32.GetProcessTimes.argtypes = [ctypes.c_void_p] + [ctypes.POINTER(wintypes.FILETIME)] * 4
        c_, e_, k_, u_ = (wintypes.FILETIME() for _ in range(4))
        if not k32.GetProcessTimes(k32.GetCurrentProcess(), ctypes.byref(c_), ctypes.byref(e_), ctypes.byref(k_),
                                   ctypes.byref(u_)):
            return 0.0
        ft = (c_.dwHighDateTime << 32) | c_.dwLowDateTime
        return max(0.0, time.time() - (ft / 1e7 - 11644473600))
    except Exception:
        return 0.0


if __name__ == "__main__":
    try:
        main()
    except Exception:
        log_event("ERROR", "Fallo al iniciar", sys.exc_info())
        notify_error(APP_TITLE, "No se pudo iniciar el programa.\n\n%s" % _where_log())
