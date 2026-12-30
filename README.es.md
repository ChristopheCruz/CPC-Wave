<div align="center">

# CPC-Wave

**Un sintetizador de tablas de ondas para el Amstrad CPC 6128**

Se toca con un teclado MIDI, o con las teclas del CPC.
Trae 112 sonidos listos para tocar, acordes de tres notas y un editor para crear los tuyos.

<img src="docs/img/chargement-es.png" width="50%" alt="La imagen de carga: un mar de ondas bajo una puesta de sol"> <img src="docs/img/jeu-es.png" width="48%" alt="El sintetizador mientras se toca: los sonidos, las dos ondas, el filtro, la envolvente, la salida y un piano">

🎧 **[Escuchar los 112 sonidos](https://christophecruz.github.io/CPC-Wave/es/#sounds)** · 💾 **[Descargar el disco](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-es.dsk)** · 📖 **[Leer la guía de uso](docs/guide.es.md)**

🇪🇸 Español · [🇬🇧 English](README.md) · [🇫🇷 Français](README.fr.md)

</div>

## 🧰 Lo que necesitas

| Para… | Necesitas |
|---|---|
| **escucharlo** | nada: todos los sonidos suenan en [la web](https://christophecruz.github.io/CPC-Wave/es/) |
| **tocarlo con las teclas del CPC** | un CPC 6128, con un Gotek o su lector de discos |
| **tocarlo con un teclado MIDI** | lo mismo, más un módulo MIDI 6N138, un Pro Micro de 5 V, dos resistencias de 470 Ω y un conector para el puerto de impresora |

> **Funciona en un CPC 6128 real** ([las pruebas](#pruebas)). La V6 cambia toda la pantalla: **aún espera su primera prueba en el CPC real.** Algunos sonidos todavía chisporrotean: se está mejorando.

## 💾 Empezar

1. **Disco.** Copia [`cpc-wave-v6-es.dsk`](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-es.dsk) en tu Gotek o en un disco real. También existe en [inglés](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-en.dsk) y en [francés](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-fr.dsk).
2. **Arranque.** Escribe `RUN"WAVE`. El sintetizador aparece al cabo de unos veinte segundos.
3. **A tocar.** La fila inferior del teclado toca las notas blancas. `↑` `↓` eligen un sonido, `←` `→` un banco. `f2` a `f5` abren sus ajustes, `f6` lo guarda.

**Para tocar con un teclado MIDI**, haz antes esto:

1. **Cableado.** Conecta el módulo y el Pro Micro al puerto de impresora, como se ve [más abajo](#wiring). El CPC ni se abre ni se modifica.
2. **Firmware.** Descomprime [`promicro-v3.0.zip`](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/promicro-v3.0.zip), abre `promicro.ino` en el IDE de Arduino, elige la placa «Arduino Leonardo» y súbelo. Los acordes necesitan esta versión 3.0.
3. **Alimentación.** Enciende el Pro Micro y escribe `RUN"WAVE`. `MIDI:SI` aparece arriba en la pantalla.

En un Gotek con el firmware HxC, [da siempre un nombre nuevo a cada disco nuevo](docs/guide.es.md#gotek): si no, la carga puede fallar.

## 🎹 Lo que sabe hacer

| ![Un sonido de acordes: tres voces, tres notas](docs/img/accords-es.png) | ![La página del filtro](docs/img/reglages-es.png) | ![La página que guarda un sonido](docs/img/enregistrer-es.png) |
|---|---|---|
| **Acordes de tres notas**, con las ondas cuadradas del chip. | **Todos los ajustes en la pantalla.** Cada cambio se oye y se ve mientras tocas. | **Tus propios sonidos**, guardados en el disco: dieciséis lugares. |

- **Sonidos ricos, una nota a la vez:** dos osciladores de tablas de ondas, una saturación, un filtro resonante, dos envolventes y un LFO.
- **Sigue a tu teclado:** fuerza de pulsación, ruedas de tono y de modulación, pedal, programas 1 a 128.
- **Responde rápido:** de 11 a 14 ms entre la tecla y el sonido, de 4 a 6 ms en los acordes (valores medianos, en simulación).

## 🎵 Los bancos de sonidos

| N.º | Banco | Para |
|---|---|---|
| 1 | Esenciales | empezar: un sonido de cada tipo |
| 2 | Bajos | ácido, FM, wobble, subgrave… |
| 3 | Solos | tocar una melodía |
| 4 | Fondos | notas largas que se mueven |
| 5 | Teclados | pianos, órganos, campanas |
| 6 | Voces y FX | vocales, viento, sirenas, láseres |
| 7 | Acordes | tres notas a la vez |
| 8 | Usuario | tus propios sonidos |

Dos páginas de referencia: [los 112 sonidos](docs/sounds.es.md), con el efecto de la rueda en cada uno, y [los ajustes de un sonido](docs/settings.es.md).

<a id="wiring"></a>

## 🔌 El cableado

![Esquema de cableado: teclado MIDI, módulo 6N138, Pro Micro y puerto de impresora del CPC 6128](docs/img/cablage-es.png)

| De | A | |
|---|---|---|
| Pro Micro **VCC** | módulo **VCC** | 5 V |
| Pro Micro **GND** | módulo **GND** | masa |
| módulo **RX** | Pro Micro **RXI** (pin 0) | las notas del teclado |
| Pro Micro **GND** | CPC, un pin del **19 al 26** | masa |
| Pro Micro **TXO** (pin 1) | CPC **11** (BUSY), con 470 Ω | las notas, cuando el CPC las pide |
| CPC **1** (STROBE), con 470 Ω | Pro Micro **2** | **la petición del CPC** |

Es el montaje de [CPC-MIDI](https://cpc-midi.slr-ai.com/es/tutorial.html), cuyo tutorial muestra cada paso. **El cable STROBE, opcional allí, aquí es imprescindible.**

## 🧠 Cómo funciona

El chip de sonido del CPC solo sabe hacer ondas cuadradas y ruido. Pero tiene un control de volumen: cambiándolo 15 625 veces por segundo, se dibuja la onda que se quiera.

- **Todo se calcula en directo.** Mientras suena una onda, el Z80 calcula la siguiente, filtro incluido.
- **Es el CPC quien pide las notas.** No puede escuchar una línea MIDI mientras toca. El Pro Micro las guarda y las entrega cuando el CPC envía un impulso por STROBE.

Para saber más (en francés): [el motor de sonido](docs/moteur.md) y [la conexión con el Pro Micro](docs/liaison.md).

<a id="pruebas"></a>

## 🧪 Las pruebas

| | Lo que se probó | En el CPC 6128 real |
|---|---|---|
| 1 | [El motor](docs/essai-1/README.md), con seis demos calculadas de antemano | 🟢 el mismo sonido que la simulación (24 de diciembre de 2026) |
| 2 | El sintetizador con un teclado MIDI, dieciséis sonidos | 🟢 funciona (29 de diciembre de 2026) |
| 3 | [Los bancos, el editor, los acordes](docs/essai.md) | 🟢 funciona, pero algunos sonidos chisporrotean (30 de diciembre de 2026) |
| 4 | Los mismos sonidos con menos chisporroteo (V5) | 🟢 chisporrotean menos, pero todavía (30 de diciembre de 2026) |
| 5 | La nueva pantalla, al estilo de SEQ-16 (V6) | ⏳ por probar |

Las pruebas automáticas comparan el Z80 simulado con un modelo escrito aparte, punto por punto. El disco real también funciona en el emulador Caprice32, con las ROM originales.

<a id="dev"></a>

## 🛠️ Para desarrolladores

Hacen falta [RASM](https://github.com/EdouardBERGE/rasm), Python con `numpy` y `z80`, y el proyecto [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK) en la carpeta de al lado.

```bash
RASM=/ruta/rasm PYTHON=python3 ./build.sh        # los tres discos (Linux, o WSL en Windows)

python tools/test_moteur.py       # los sonidos ricos, comparados con el modelo
python tools/test_accords.py      # los acordes
python tools/test_filtre.py       # el filtro no se desborda nunca
python tools/test_tranches.py     # un punto cada 64 µs, por todos los caminos
python tools/test_ecran.py        # la pantalla punto por punto, los ajustes, las teclas
python tools/test_disque.py       # el disco, desde RUN"WAVE hasta guardar un sonido
python tools/test_liaison.py      # el firmware, en un Pro Micro simulado
python tools/test_ensemble.py     # toda la cadena: bytes MIDI, Pro Micro, disco, CPC
python tools/test_docs.py         # los enlaces, las imágenes, las páginas de referencia
python tools/test_site.py         # la web
```

`test_liaison` y `test_ensemble` necesitan también `node` y `avr8js` (`npm install avr8js`, y `AVR8JS` = su carpeta).

La web se fabrica con este repositorio: `tools/gen_audio.py` graba los 112 sonidos con el motor real, `tools/gen_site.py` escribe las páginas.

| Carpeta | Contenido |
|---|---|
| `build/` | los discos listos para usar, uno por idioma |
| `promicro/` | el firmware del Pro Micro (Arduino) |
| `src/` | el programa del CPC (ensamblador Z80, rasm); `moteur.asm` lo escribe `tools/gen_moteur.py` |
| `tools/` | los sonidos, lo que fabrica el disco y la web, el CPC simulado y las pruebas |
| `docs/` | la guía de uso, las referencias, las notas técnicas y la web |

## 🔗 Otros proyectos CPC

- **[SEQ-16](https://seq16.slr-ai.com/es/):** un secuenciador chiptune de cuatro voces, para componer tus canciones en el CPC ([código](https://github.com/ChristopheCruz/CPC-SEQ-16)).
- **[CPC-MIDI](https://cpc-midi.slr-ai.com/es/):** para tocar el chip de sonido del CPC con un teclado MIDI. CPC-Wave usa el mismo cableado, más el cable STROBE ([código](https://github.com/ChristopheCruz/CPC-MIDI)).
- **[CPC DISK](https://github.com/ChristopheCruz/CPC-DISK):** un editor de discos para el PC. Abre y modifica imágenes `.dsk`, y prepara la memoria USB de un Gotek ([presentación](https://seq16.slr-ai.com/es/#pc)).

## 📜 Licencia

[MIT](LICENSE). Los títulos usan la tipografía Press Start 2P y la web usa también VT323, ambas con licencia OFL ([1](docs/OFL-PressStart2P.txt), [2](docs/OFL-VT323.txt)).

La idea viene de los sintetizadores de tablas de ondas como Serum, un producto de Xfer Records. Este proyecto no tiene ninguna relación con ellos ni contiene nada de su programa. Amstrad, Schneider, CPC y Arduino son marcas de sus respectivos propietarios.
