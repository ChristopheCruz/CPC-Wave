# Los ajustes de un sonido

[English](settings.md) · [Français](settings.fr.md) · **Español**

f2 a f6 abren las páginas del sonido actual. Puedes seguir tocando: cada cambio se oye al instante. Los nombres son los de la pantalla.

| Tecla | Efecto |
|---|---|
| ↑ ↓ | elegir un ajuste |
| ← → | cambiar su valor; más rápido si mantienes la tecla, de diez en diez con SHIFT |
| DEL | volver al sonido original |
| f1 o ESC | volver a tocar |

El camino del sonido: los dos osciladores se suman y pasan por la saturación, el filtro y el volumen. La segunda envolvente y el LFO no suenan: mueven todo lo demás.

## Los sonidos ricos (bancos 1 a 6)

### f2. ONDA

Dos osciladores leen cada uno un cuadro de una onda. Una familia es una serie de cuadros: recorrerla cambia el timbre. MOVIMIENTO mueve el cuadro leído, durante la nota; dos unidades son un cuadro. En MOVIMIENTO, los ajustes LFO, ENVOLVENTE 2 y RUEDA, sin su signo, no pueden sumar más de 63.

![La página ONDA](img/ondes-es.png)

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **ONDA A** | FAMILIA | la familia de cuadros del oscilador A (ver [las ondas](#ondes)) | 11 familias |
|  | IMAGEN | el cuadro inicial, dentro de esa familia | según la familia |
| **ONDA B** | FAMILIA | la familia del oscilador B | 11 familias |
|  | IMAGEN | su cuadro inicial | según la familia |
|  | SIGUE A A | el cuadro de B se mueve con el de A | NO · SI |
|  | OCTAVA | +1: B toca una octava más arriba | 0 · +1 |
|  | DESAFINADO | la desafinación entre A y B, en batidos por segundo | 0,06 a 6,6 Hz o - |
|  | FASE | el desfase de B; 32 es media vuelta. Con las ondas SIERRA y SIERRA-, es el ancho del pulso | 0 a 63 |
|  | LFO > FASE | cuánto mueve el LFO ese desfase | -63 a +63 |
| **MOVIMIENTO** | LFO | el LFO lo mueve | -63 a +63 |
|  | ENVOLVENTE 2 | la segunda envolvente lo mueve | -63 a +63 |
|  | RUEDA | la rueda de modulación lo mueve | -63 a +63 |
|  | NOTA | la altura de la nota lo mueve | -32 a +32 |
| **A + B** | SATURACION | la saturación, antes del filtro | NO · SUAVE · FUERTE · PLIEGUE |

### f3. FILT

Un paso de corte es algo más de un semitono. En FILTRO, los ajustes LFO, ENVOLVENTE 2 y RUEDA, sin su signo, no pueden sumar más de 63.

![La página FILT](img/reglages-es.png)

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **FILTRO** | TIPO | GRAVE: pasa lo que está por debajo del corte; BANDA: solo lo que lo rodea | GRAVE · BANDA |
|  | CORTE | la frecuencia de corte; 54: el filtro está abierto | 0 a 54 |
|  | RESONANCIA | la resonancia: el pico en el punto de corte | 0 a 14 |
|  | ENVOLVENTE 2 | lo que la segunda envolvente suma al corte | -63 a +63 |
|  | LFO | lo que le suma el LFO | -63 a +63 |
|  | RUEDA | lo que le suma la rueda de modulación | -63 a +63 |
|  | FUERZA | lo que le suma una pulsación fuerte | -40 a +40 |
|  | SEGUIMIENTO | cuánto sigue el corte la altura de la nota; 27: por completo | 0 a 27 |
| **ENVOLVENTE 2** | ATAQUE | la subida de la segunda envolvente | 1,0 ms a 16 s |
|  | CAIDA | su bajada | 1,0 ms a 16 s |
|  | SOSTEN | su nivel de sostén | 0 a 63 |
|  | RELAJACION | su final, al soltar la tecla | 1,0 ms a 16 s |

### f4. VOL

![La página VOL](img/volume-es.png)

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **ENVOLVENTE** | ATAQUE | el tiempo para llegar al volumen máximo | 1,0 ms a 16 s |
|  | CAIDA | el tiempo para bajar hasta el sostén | 1,0 ms a 16 s |
|  | SOSTEN | el volumen mientras la tecla está pulsada, en dB; NO: el sonido se apaga solo | 0 a -47 dB o NO |
|  | RELAJACION | el tiempo para apagarse al soltar la tecla | 1,0 ms a 16 s |
| **NIVEL** | VOLUMEN | la reducción de volumen, en dB | 0 a -30 dB |
|  | FUERZA | cuánto baja el volumen una pulsación suave | 0 a 63 |
|  | GANANCIA | la fuerza de la señal enviada al chip; si es excesiva, recorta los picos | BAJO · MEDIO · ALTO |
| **SUBGRAVE** | VOLUMEN | el volumen del subgrave, una onda cuadrada en otro canal del chip | 0 a 15 |
|  | OCTAVA | -1: toca una octava más abajo | 0 · -1 |
| **RUIDO** | VOLUMEN | el volumen del ruido, en el último canal del chip | 0 a 15 |
|  | GRANO | el ruido va del más fino (0) al más grave (31) | 0 a 31 |
|  | DURACION | su duración tras el ataque; -: tanto como la nota | 1,0 ms a 16 s o - |

### f5. LFO

![La página LFO](img/lfo-es.png)

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **LFO** | VELOCIDAD | la velocidad del LFO, en ciclos por segundo | 0,06 a 31 Hz |
|  | FORMA | su forma; CUADR.: salta entre dos valores, AZAR: salta al azar | SENO · TRIANG. · SUBE · BAJA · CUADR. · AZAR |
|  | REINICIO | SI: empieza de nuevo en cada nota | NO · SI |
|  | ENTRADA | el tiempo que tarda en alcanzar toda su fuerza al principio de cada nota | 1,0 ms a 16 s |
| **VIBRATO** | PROFUNDIDAD | la profundidad del vibrato; 63: un semitono | 0 a 63 |
|  | RUEDA | el vibrato que añade la rueda de modulación | 0 a 63 |
| **TREMOLO** | PROFUNDIDAD | la profundidad del trémolo, en pasos de 1,5 dB | 0 a 16 |
| **NOTA** | TRANSPOSICION | la altura, en semitonos | -24 a +24 |
|  | GLIDE | el tiempo por semitono para deslizarse de una nota ligada a otra; -: sin deslizamiento | 1,0 a 128 ms o - |
|  | LIGADO | SI: las envolventes no se reinician entre dos notas ligadas | NO · SI |

<a id="ondes"></a>

### Las ondas

Las dos primeras familias van juntas, y las otras nueve también: si pasas de un grupo al otro, cambian los dos osciladores.

| Familia | Cuadros | Qué es |
|---|---|---|
| BASE | 32 | de la más redonda a la más rica: seno, triángulo, sierra, cuadrada, pulso |
| FM | 32 | modulación de frecuencia, de la más pura a la más metálica |
| VOZ | 32 | vocales: a, e, i, o, u |
| SIERRA | 8 | una sierra cada vez más suave, para las notas agudas |
| SIERRA- | 8 | la misma, al revés; con SIERRA en el otro oscilador, forma un pulso |
| 4 CIC | 1 | cuatro ciclos: la base de un acorde mayor, con ACORDE en el otro oscilador |
| ACORDE | 1 | las otras dos notas de ese acorde |
| 2 CIC | 1 | dos ciclos: la base de una quinta, con 3 CIC en el otro oscilador |
| 3 CIC | 1 | la otra nota de esa quinta |
| ORGANO | 4 | un órgano, con cada vez más registros |
| CAMPANA | 8 | una campana, cada vez más metálica |

## Los sonidos de acordes (banco 7)

Cada nota es una onda cuadrada en su propio canal del chip: sin tablas de ondas ni filtro.

### f2. ARP

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **ARPEGIO** | NOTAS | cuatro alturas tocadas en bucle (ver [los motivos](#motifs)) | NO · 8 · 8 8 · 5 8 · MENOR · MAYOR · 8 -8 · TRINO |
|  | VELOCIDAD | cuántas veces por segundo pasa el motivo | 0,06 a 31 Hz |
| **SALTO** | INICIO | la nota empieza a tantos semitonos de su altura y luego la alcanza | -24 a +24 |
|  | DURACION | el tiempo que tarda en alcanzarla | 1,0 ms a 16 s |
| **NOTA** | DESAFINADO | la separación entre las tres voces, en dieciseisavos de semitono | 0 a 15 |
|  | TRANSPOSICION | la altura, en semitonos | -24 a +24 |

### f3. RUIDO

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **RUIDO** | MODO | ruido en el ataque: con la nota, o solo en su lugar | NO · CON · SOLO |
|  | GRANO | el ruido va del más fino (0) al más grave (31) | 0 a 31 |
|  | DURACION | su duración tras el ataque; -: tanto como la nota | 1,0 ms a 16 s o - |

### f4. VOL

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **ENVOLVENTE** | ATAQUE | el tiempo para llegar al volumen máximo | 1,0 ms a 16 s |
|  | CAIDA | el tiempo para bajar hasta el sostén | 1,0 ms a 16 s |
|  | SOSTEN | el volumen mientras la tecla está pulsada, en dB; NO: el sonido se apaga solo | 0 a -47 dB o NO |
|  | RELAJACION | el tiempo para apagarse al soltar la tecla | 1,0 ms a 16 s |
| **NIVEL** | VOLUMEN | la reducción de volumen, en dB | 0 a -30 dB |
|  | FUERZA | cuánto baja el volumen una pulsación suave | 0 a 63 |

### f5. LFO

| Título | Ajuste | Lo que hace | Valores |
|---|---|---|---|
| **LFO** | VELOCIDAD | la velocidad del LFO, en ciclos por segundo | 0,06 a 31 Hz |
|  | FORMA | su forma; CUADR.: salta entre dos valores, AZAR: salta al azar | SENO · TRIANG. · SUBE · BAJA · CUADR. · AZAR |
|  | REINICIO | SI: empieza de nuevo en cada nota | NO · SI |
|  | ENTRADA | el tiempo que tarda en alcanzar toda su fuerza al principio de cada nota | 1,0 ms a 16 s |
| **VIBRATO** | PROFUNDIDAD | la profundidad del vibrato; 63: un semitono | 0 a 63 |
|  | RUEDA | el vibrato que añade la rueda de modulación | 0 a 63 |
| **TREMOLO** | PROFUNDIDAD | la profundidad del trémolo, en pasos de 1,5 dB | 0 a 16 |

<a id="motifs"></a>

### Los motivos

| Motivo | Partiendo de do |
|---|---|
| 8 | do, do agudo, do, do agudo |
| 8 8 | do, do agudo, do muy agudo, do agudo |
| 5 8 | do, sol, do agudo, sol |
| MENOR | do, mi b, sol, do agudo |
| MAYOR | do, mi, sol, do agudo |
| 8 -8 | do, do agudo, do, do grave |
| TRINO | do, do #, do, do # |

## f6. DISCO

Esta página guarda el sonido en el disco, en uno de los dieciséis lugares del banco 8 ([guía de uso, parte 10](guide.es.md#save)).

| Tecla | Efecto |
|---|---|
| ↑ ↓ | elegir el lugar; lo que haya ahí será reemplazado |
| COPY | escribir el nombre, diez letras como máximo; ENTER para terminar |
| ENTER | guardar |
| DEL | volver al sonido original |

*Página escrita por [tools/gen_docs.py](../tools/gen_docs.py), a partir del programa.*
