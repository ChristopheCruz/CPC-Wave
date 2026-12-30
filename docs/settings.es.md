# Los ajustes del editor

[English](settings.md) · [Français](settings.fr.md) · **Español**

RETURN abre el editor con el sonido actual. f1 a f7 eligen una página, ↑↓ un ajuste, ←→ cambian su valor. Los nombres son los de la pantalla.

El camino del sonido: los dos osciladores se suman y pasan por la saturación, el filtro y el volumen. La segunda envolvente y el LFO no suenan: mueven todo lo demás.

## Los sonidos ricos (bancos 1 a 6)

### f1. Ondas

Dos osciladores leen cada uno un cuadro de una onda. Una familia es una serie de cuadros: recorrerla cambia el timbre.

| Ajuste | Lo que hace | Valores |
|---|---|---|
| Onda A | la familia de cuadros del oscilador A (ver [las ondas](#ondes)) | 11 familias |
| Cuadr.A | el cuadro inicial, dentro de esa familia | según la familia |
| Onda B | la familia del oscilador B | 11 familias |
| Cuadr.B | su cuadro inicial | según la familia |
| B sigue | el cuadro de B se mueve con el de A | no · sí |
| Oct. B | +1: B toca una octava más arriba | 0 · +1 |
| Desaf. | la desafinación entre A y B, en batidos por segundo | 0,06 a 6,6 Hz o - |
| Fase B | el desfase de B; 32 es media vuelta. Con las ondas «sierr» y «sier-», es el ancho del pulso | 0 a 63 |
| LFO>Fa. | cuánto mueve el LFO ese desfase | -63 a +63 |
| Satur. | la saturación, antes del filtro | no · suave · dura · plieg |

### f2. Movimiento

Lo que mueve el cuadro leído, durante la nota. Dos unidades son un cuadro. Los tres primeros ajustes, sin su signo, no pueden sumar más de 63.

| Ajuste | Lo que hace | Valores |
|---|---|---|
| LFO | por el LFO | -63 a +63 |
| Env. 2 | por la segunda envolvente | -63 a +63 |
| Rueda | por la rueda de modulación | -63 a +63 |
| Nota | por la altura de la nota | -32 a +32 |

### f3. Filtro

Un paso de corte es algo más de un semitono. Env. 2, LFO y Rueda, sin su signo, no pueden sumar más de 63.

| Ajuste | Lo que hace | Valores |
|---|---|---|
| Tipo | grave: pasa lo que está por debajo del corte; banda: solo lo que lo rodea | grave · banda |
| Corte | la frecuencia de corte; 54: el filtro está abierto | 0 a 54 |
| Reson. | la resonancia: el pico en el punto de corte | 0 a 14 |
| Env. 2 | lo que la segunda envolvente suma al corte | -63 a +63 |
| LFO | lo que le suma el LFO | -63 a +63 |
| Rueda | lo que le suma la rueda de modulación | -63 a +63 |
| Fuerza | lo que le suma una pulsación fuerte | -40 a +40 |
| Seguim. | cuánto sigue el corte la altura de la nota; 27: por completo | 0 a 27 |

### f4. Envolv.

| Ajuste | Lo que hace | Valores |
|---|---|---|
| Ataque | el tiempo para llegar al volumen máximo | 1,0ms a 16s |
| Caída | el tiempo para bajar hasta el sostén | 1,0ms a 16s |
| Sostén | el volumen mientras la tecla está pulsada, en dB; «no»: el sonido se apaga solo | 0 a -47 o no |
| Relaj. | el tiempo para apagarse al soltar la tecla | 1,0ms a 16s |
| Ataque2 | la subida de la segunda envolvente | 1,0ms a 16s |
| Caída 2 | su bajada | 1,0ms a 16s |
| Sosten2 | su nivel de sostén | 0 a 63 |
| Relaj.2 | su final, al soltar la tecla | 1,0ms a 16s |

### f5. LFO, nota

| Ajuste | Lo que hace | Valores |
|---|---|---|
| LFO Hz | la velocidad del LFO, en ciclos por segundo | 0,06 a 31 Hz |
| Forma | su forma; las tres últimas: baja, salta entre dos valores, salta al azar | seno · trian · sube · baja · cuadr · azar |
| Reinic. | «sí»: empieza de nuevo en cada nota | no · sí |
| Entrada | el tiempo que tarda en alcanzar toda su fuerza al principio de cada nota | 1,0ms a 16s |
| Vibrato | la profundidad del vibrato; 63: un semitono | 0 a 63 |
| Vib.rue | el vibrato que añade la rueda de modulación | 0 a 63 |
| Trémolo | la profundidad del trémolo, en pasos de 1,5 dB | 0 a 16 |
| Transp. | la altura, en semitonos | -24 a +24 |
| Glide | el tiempo por semitono para deslizarse de una nota ligada a otra; «-»: sin deslizamiento | 1,0ms a 128ms o - |
| Ligado | «sí»: las envolventes no se reinician entre dos notas ligadas | no · sí |

### f6. Niveles

| Ajuste | Lo que hace | Valores |
|---|---|---|
| Volumen | la reducción de volumen, en dB | 0 a -30 |
| Fuerza | cuánto baja el volumen una pulsación suave | 0 a 63 |
| Ganan. | la fuerza de la señal enviada al chip; si es excesiva, recorta los picos | bajo · medio · alto |
| Sub | el volumen del subgrave, una onda cuadrada en otro canal del chip | 0 a 15 |
| Sub oct | -1: toca una octava más abajo | 0 · -1 |
| Ruido | el volumen del ruido, en el último canal del chip | 0 a 15 |
| Grano | el ruido va del más fino (0) al más grave (31) | 0 a 31 |
| Duració | su duración tras el ataque; «-»: tanto como la nota | 1,0ms a 16s o - |

<a id="ondes"></a>

### Las ondas

Las dos primeras familias van juntas, y las otras nueve también: si pasas de un grupo al otro, cambian los dos osciladores.

| Familia | Cuadros | Qué es |
|---|---|---|
| base | 32 | de la más redonda a la más rica: seno, triángulo, sierra, cuadrada, pulso |
| FM | 32 | modulación de frecuencia, de la más pura a la más metálica |
| voz | 32 | vocales: a, e, i, o, u |
| sierr | 8 | una sierra cada vez más suave, para las notas agudas |
| sier- | 8 | la misma, al revés; con «sierr» en el otro oscilador, forma un pulso |
| 4 cic | 1 | cuatro ciclos: la base de un acorde mayor, con «acor.» en el otro oscilador |
| acor. | 1 | las otras dos notas de ese acorde |
| 2 cic | 1 | dos ciclos: la base de una quinta, con «3 cic» en el otro oscilador |
| 3 cic | 1 | la otra nota de esa quinta |
| órgan | 4 | un órgano, con cada vez más registros |
| campa | 8 | una campana, cada vez más metálica |

## Los sonidos de acordes (banco 7)

Cada nota es una onda cuadrada en su propio canal del chip: sin tablas de ondas ni filtro.

### f1. Voces

| Ajuste | Lo que hace | Valores |
|---|---|---|
| Motivo | cuatro alturas tocadas en bucle (ver [los motivos](#motifs)) | no · 8 · 8 8 · 5 8 · menor · mayor · 8 -8 · trino |
| Mot. Hz | cuántas veces por segundo pasa el motivo | 0,06 a 31 Hz |
| Salto | la nota empieza a tantos semitonos de su altura y luego la alcanza | -24 a +24 |
| Duració | el tiempo que tarda en alcanzarla | 1,0ms a 16s |
| Desaf. | la separación entre las tres voces, en dieciseisavos de semitono | 0 a 15 |
| Transp. | la altura, en semitonos | -24 a +24 |

### f2. Envolv.

| Ajuste | Lo que hace | Valores |
|---|---|---|
| Ataque | el tiempo para llegar al volumen máximo | 1,0ms a 16s |
| Caída | el tiempo para bajar hasta el sostén | 1,0ms a 16s |
| Sostén | el volumen mientras la tecla está pulsada, en dB; «no»: el sonido se apaga solo | 0 a -47 o no |
| Relaj. | el tiempo para apagarse al soltar la tecla | 1,0ms a 16s |

### f3. LFO

| Ajuste | Lo que hace | Valores |
|---|---|---|
| LFO Hz | la velocidad del LFO, en ciclos por segundo | 0,06 a 31 Hz |
| Forma | su forma; las tres últimas: baja, salta entre dos valores, salta al azar | seno · trian · sube · baja · cuadr · azar |
| Reinic. | «sí»: empieza de nuevo en cada nota | no · sí |
| Entrada | el tiempo que tarda en alcanzar toda su fuerza al principio de cada nota | 1,0ms a 16s |
| Vibrato | la profundidad del vibrato; 63: un semitono | 0 a 63 |
| Vib.rue | el vibrato que añade la rueda de modulación | 0 a 63 |
| Trémolo | la profundidad del trémolo, en pasos de 1,5 dB | 0 a 16 |

### f4. Niveles

| Ajuste | Lo que hace | Valores |
|---|---|---|
| Volumen | la reducción de volumen, en dB | 0 a -30 |
| Fuerza | cuánto baja el volumen una pulsación suave | 0 a 63 |
| Soplo | ruido en el ataque: con la nota, o solo en su lugar | no · con · solo |
| Grano | el ruido va del más fino (0) al más grave (31) | 0 a 31 |
| Duració | su duración tras el ataque; «-»: tanto como la nota | 1,0ms a 16s o - |

<a id="motifs"></a>

### Los motivos

| Motivo | Partiendo de do |
|---|---|
| 8 | do, do agudo, do, do agudo |
| 8 8 | do, do agudo, do muy agudo, do agudo |
| 5 8 | do, sol, do agudo, sol |
| menor | do, mi b, sol, do agudo |
| mayor | do, mi, sol, do agudo |
| 8 -8 | do, do agudo, do, do grave |
| trino | do, do #, do, do # |

## La última página: Sonido

f7 para un sonido rico, f5 para uno de acordes.

| Línea | Lo que hace |
|---|---|
| (el nombre) | RETURN para escribirlo, RETURN para terminar |
| Lugar | el lugar en el banco 8, de 1 a 16 |
| → | lo que ya hay ahí, y que será reemplazado |
| Guardar | RETURN: el sonido se escribe en el disco |
| Deshacer | RETURN: el sonido vuelve a ser como antes |

*Página escrita por [tools/gen_docs.py](../tools/gen_docs.py), a partir del programa.*
