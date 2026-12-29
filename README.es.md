<div align="center">

![CPC-WAVE: un mar de ondas bajo una puesta de sol](docs/img/chargement-es.png)

```
Ready
RUN"WAVE
█
```

**Un sintetizador de tablas de ondas para el Amstrad CPC 6128, tocado con un teclado MIDI.**
El Z80 calcula la onda mientras tocas: dos osciladores, un filtro resonante, dos envolventes y un LFO. Trae 112 sonidos listos para usar y un editor para crear los tuyos.

![Plataforma](https://img.shields.io/badge/Amstrad-CPC%206128-000080?style=flat-square&labelColor=FFFF00)
![Motor](https://img.shields.io/badge/15%20625%20puntos-por%20segundo-000080?style=flat-square&labelColor=00FFFF)
![Sonidos](https://img.shields.io/badge/112%20sonidos-listos%20para%20tocar-000080?style=flat-square&labelColor=FF8000)
![Lenguaje](https://img.shields.io/badge/Z80-ensamblador%20rasm-000080?style=flat-square&labelColor=00FF00)
![Firmware](https://img.shields.io/badge/firmware-Pro%20Micro%20v3.0-000080?style=flat-square&labelColor=FF00FF)

🇪🇸 Español · [🇬🇧 English](README.md) · [🇫🇷 Français](README.fr.md)

📖 **[La guía de uso](docs/guide.es.md)** · 🎵 [Los 112 sonidos](docs/sounds.es.md) · 🎛️ [Los ajustes del editor](docs/settings.es.md)

</div>

> **¿En qué punto está?** El sintetizador se toca en un CPC 6128 real desde el 29 de diciembre de 2026. Los bancos de sonidos, el editor y los acordes llegaron después: por ahora solo han funcionado en simulación ([las pruebas](#pruebas)).

## 🎹 Lo que sabe hacer

| ![Un sonido rico mientras se toca: las dos ondas, el filtro, las envolventes, la salida](docs/img/jeu-es.png) | ![Un sonido de acordes: tres voces, tres notas](docs/img/accords-es.png) |
|---|---|
| **Sonidos ricos, una nota a la vez.** La pantalla muestra las ondas, el filtro y las envolventes tal como se calculan. | **Acordes de tres notas**, con las ondas cuadradas del chip, un motivo y un vibrato. |
| ![El editor, página del filtro](docs/img/reglages-es.png) | ![La página que guarda un sonido](docs/img/enregistrer-es.png) |
| **Un editor.** RETURN lo abre, y cada cambio se oye mientras tocas. | **Tus sonidos en el disco.** Dieciséis lugares, en un banco propio. |

- **Responde rápido:** de 11 a 14 ms entre la tecla y el sonido, de 3 a 5 ms en los acordes (valores medianos, en simulación).
- **Sigue a tu teclado:** fuerza de pulsación, ruedas de tono y de modulación, pedal, programas 1 a 128.
- **También se toca sin material**, con las teclas del CPC.
- **Existe en tres idiomas:** español, inglés y francés.

## 🎵 Los bancos de sonidos

| Tecla | Banco | Para |
|---|---|---|
| `f1` | Esenciales | empezar: un sonido de cada tipo |
| `f2` | Bajos | ácido, FM, wobble, subgrave… |
| `f3` | Solos | tocar una melodía |
| `f4` | Fondos | notas largas que se mueven |
| `f5` | Teclados | pianos, órganos, campanas |
| `f6` | Voces y FX | vocales, viento, sirenas, láseres |
| `f7` | Acordes | tres notas a la vez |
| `f8` | Usuario | tus propios sonidos |

La lista completa, con el efecto de la rueda en cada uno: [los 112 sonidos](docs/sounds.es.md).

## 🔌 El montaje

Es el de [CPC-MIDI](https://cpc-midi.slr-ai.com/es/tutorial.html), **más el cable STROBE**, que aquí es imprescindible.

| De | A | |
|---|---|---|
| Pro Micro **VCC** | módulo **VCC** | 5 V |
| Pro Micro **GND** | módulo **GND** | masa |
| módulo **RX** | Pro Micro **RXI** (pin 0) | las notas del teclado |
| Pro Micro **GND** | CPC, un pin del **19 al 26** | masa |
| Pro Micro **TXO** (pin 1) | CPC **11** (BUSY), con 470 Ω | las notas, cuando el CPC las pide |
| CPC **1** (STROBE), con 470 Ω | Pro Micro **2** | **la petición del CPC** |

## 💾 Empezar

1. **Firmware.** Pon [`promicro/promicro.ino`](promicro/promicro.ino) en el Pro Micro con el IDE de Arduino (placa «Arduino Leonardo»). Los acordes necesitan la versión 3.0.
2. **Disco.** Copia [`cpc-wave-es.dsk`](build/cpc-wave-es.dsk) en tu Gotek o en un disco real. También existe en [inglés](build/cpc-wave-en.dsk) y en [francés](build/cpc-wave-fr.dsk). En un Gotek con el firmware HxC, [dale siempre un nombre nuevo](docs/guide.es.md#gotek).
3. **Arranque.** Alimenta el Pro Micro y escribe `RUN"WAVE`.
4. **A tocar.** `f1` a `f8` eligen un banco, `↑` `↓` un sonido.

📖 **[La guía de uso](docs/guide.es.md)** detalla cada paso y las averías posibles.

## 🧠 Cómo funciona

El chip de sonido del CPC solo sabe hacer ondas cuadradas y ruido. Pero tiene un control de volumen: cambiándolo 15 625 veces por segundo, se dibuja la onda que se quiera.

- **Todo se calcula en directo.** Mientras suena una onda, el Z80 calcula la siguiente, filtro incluido. No falta ni un punto, aunque la pantalla se mueva.
- **Sin soplo.** Cada onda contiene un número entero de ciclos de la nota y suena en bucle.
- **Es el CPC quien pide las notas.** No puede escuchar una línea MIDI mientras toca. El Pro Micro las guarda y las entrega cuando el CPC envía un impulso por STROBE.

Para saber más (en francés): [el motor de sonido](docs/moteur.md) y [la conexión con el Pro Micro](docs/liaison.md).

<a id="pruebas"></a>

## 🧪 Las pruebas

| | Lo que se probó | En el CPC 6128 real |
|---|---|---|
| 1 | [El motor](docs/essai-1/README.md), con seis demos calculadas de antemano | 🟢 el mismo sonido que la simulación (24 de diciembre de 2026) |
| 2 | El sintetizador con un teclado MIDI, dieciséis sonidos | 🟢 funciona (29 de diciembre de 2026) |
| 3 | [Los bancos, el editor, los acordes](docs/essai.md) | ⚪ por hacer |

Las pruebas automáticas comparan el Z80 simulado con un modelo escrito aparte, punto por punto. El disco real también funciona en el emulador Caprice32, con las ROM originales.

## 🛠️ Compilar y probar

Hacen falta [RASM](https://github.com/EdouardBERGE/rasm), Python con `numpy` y `z80`, y el proyecto [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK) en la carpeta de al lado.

```bash
RASM=/ruta/rasm PYTHON=python3 ./build.sh        # los tres discos (Linux, o WSL en Windows)

python tools/test_moteur.py       # los sonidos ricos, comparados con el modelo
python tools/test_accords.py      # los acordes
python tools/test_filtre.py       # el filtro no se desborda nunca
python tools/test_tranches.py     # un punto cada 64 µs, por todos los caminos
python tools/test_ecran.py        # la pantalla punto por punto, el editor, las teclas
python tools/test_disque.py       # el disco, desde RUN"WAVE hasta guardar un sonido
python tools/test_liaison.py      # el firmware, en un Pro Micro simulado
python tools/test_ensemble.py     # toda la cadena: bytes MIDI, Pro Micro, disco, CPC
python tools/test_docs.py         # los enlaces, las imágenes, las páginas de referencia
```

`test_liaison` y `test_ensemble` necesitan también `node` y `avr8js` (`npm install avr8js`, y `AVR8JS` = su carpeta).

## 📁 Organización

| Carpeta | Contenido |
|---|---|
| `build/` | los discos listos para usar, uno por idioma |
| `promicro/` | el firmware del Pro Micro (Arduino) |
| `src/` | el programa del CPC (ensamblador Z80, rasm); `moteur.asm` lo escribe `tools/gen_moteur.py` |
| `tools/` | los sonidos, lo que fabrica el disco, el CPC simulado y las pruebas |
| `docs/` | la guía de uso, las referencias, las notas técnicas |

Ver también [CPC-MIDI](https://github.com/ChristopheCruz/CPC-MIDI), la interfaz MIDI, [SEQ-16](https://github.com/ChristopheCruz/CPC-SEQ-16), el secuenciador chiptune, y [CPC-DISK](https://github.com/ChristopheCruz/CPC-DISK), el editor de discos.

## 📜 Licencia

[MIT](LICENSE). Las letras del título vienen de Press Start 2P, con licencia [OFL](docs/OFL-PressStart2P.txt).

La idea viene de los sintetizadores de tablas de ondas como Serum, un producto de Xfer Records. Este proyecto no tiene ninguna relación con ellos ni contiene nada de su programa. Amstrad, Schneider, CPC y Arduino son marcas de sus respectivos propietarios.
