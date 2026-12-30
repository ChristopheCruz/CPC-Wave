# Guía de uso

[English](guide.md) · [Français](guide.fr.md) · **Español**

CPC-Wave es un sintetizador para el Amstrad CPC 6128. Se toca con un teclado MIDI o con las teclas del CPC.

![El sintetizador mientras se toca](img/jeu-es.png)

## 1. El material

- Un CPC 6128: hacen falta los 128 KB.
- El montaje de [CPC-MIDI](https://cpc-midi.slr-ai.com/es/tutorial.html): un módulo MIDI y un Pro Micro, en el puerto de impresora.
- **El cable STROBE es imprescindible aquí:** pin 1 del puerto de impresora, resistencia de 470 Ω, pin 2 del Pro Micro. MIDITEST podía funcionar sin él.

Sin este montaje, el sintetizador también funciona: las teclas del CPC tocan las notas.

## 2. Actualizar el Pro Micro

**Los acordes con el teclado MIDI necesitan la versión 3.0.** Con la 2.0 funciona todo lo demás, pero un sonido de acordes solo toca una nota a la vez. MIDITEST funciona con las dos.

1. Conecta el Pro Micro al PC por USB.
2. Descomprime [promicro-v3.0.zip](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/promicro-v3.0.zip) y abre `promicro.ino` en el IDE de Arduino.
3. En **Herramientas**, elige la placa **Arduino Leonardo** y su puerto.
4. Haz clic en **Subir**.
5. Abre el monitor serie y escribe `c`. La respuesta debe empezar por `CPC-MIDI v3.0`.

Con `arduino-cli`, usa mejor [promicro-v3.0.hex](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/promicro-v3.0.hex) y sustituye COM10 por tu puerto:

```
arduino-cli upload -b arduino:avr:leonardo -p COM10 -i promicro-v3.0.hex
```

Si el IDE no ve la placa, une RST con GND dos veces seguidas: espera un programa durante 8 segundos.

<a id="gotek"></a>

## 3. Poner el disco en un Gotek

El disco existe en [español](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-es.dsk), en [inglés](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-en.dsk) y en [francés](https://github.com/ChristopheCruz/CPC-Wave/releases/download/v6/cpc-wave-v6-fr.dsk).

Con el firmware HxC, el Gotek recuerda **el lugar** de cada imagen en la memoria USB, no su nombre. Si sustituyes una imagen por otra con el mismo nombre, la lectura se vuelve imprevisible: un programa puede funcionar y otro no ([explicación, en inglés](https://github.com/keirf/flashfloppy/wiki/Image-Navigation-Modes)).

1. Copia el disco en la memoria USB **con un nombre nuevo**, sin sobrescribir el anterior.
2. En el CPC, abre el cargador HxC: `RUN"HXC`.
3. Elige una casilla con Ctrl + flecha izquierda o derecha.
4. Ve a la nueva imagen y pulsa ESPACIO.
5. Pulsa ESC, y después Y cuando pregunte «Save ?».

Si aun así has sustituido una imagen, repite los pasos 2 a 5 antes de usarla.

## 4. Arrancar

1. Alimenta el Pro Micro.
2. Escribe `RUN"WAVE`. Aparece la imagen de abajo y después el sintetizador, al cabo de unos veinte segundos. El número de versión está arriba a la derecha, y una barra avanza bajo la imagen.
3. Mira la segunda línea de la pantalla: **MIDI:NO** pasa a **MIDI:SI** en cuanto el Pro Micro responde.

![La imagen de carga](img/chargement-es.png)

Si un archivo no se puede leer, el cargador lo intenta cuatro veces y después muestra su nombre y el error. Con un Gotek, elige entonces la imagen otra vez ([parte 3](#gotek)).

Mientras el Pro Micro no reciba nada del teclado MIDI, toca do, mi, sol cada 4 segundos. Es normal, y práctico para comprobar el montaje.

## 5. Elegir un sonido

El sintetizador tiene **112 sonidos listos para usar**, en siete bancos de dieciséis. El octavo es para los tuyos.

| N.º | Banco | Programas MIDI |
|---|---|---|
| 1 | Esenciales | 1 a 16 |
| 2 | Bajos | 17 a 32 |
| 3 | Solos | 33 a 48 |
| 4 | Fondos | 49 a 64 |
| 5 | Teclados | 65 a 80 |
| 6 | Voces y FX | 81 a 96 |
| 7 | Acordes | 97 a 112 |
| 8 | Usuario | 113 a 128 |

- **En el CPC:** ↑ y ↓ eligen el sonido, ← y → el banco.
- **En el teclado MIDI:** los programas 1 a 128.

La lista completa, con el efecto de la rueda en cada sonido: [los 112 sonidos](sounds.es.md).

## 6. Tocar con el teclado MIDI

| Gesto | Efecto |
|---|---|
| Una tecla | La nota. Cuanto más fuerte tocas, más fuerte es el sonido, y a menudo más brillante. |
| Una segunda tecla sin soltar la primera | La nueva nota ocupa su lugar. Algunos sonidos se deslizan de una a otra. |
| Rueda de tono | Dos semitonos hacia arriba o hacia abajo. |
| Rueda de modulación | Abre el filtro, cambia la onda o añade vibrato, según el sonido. |
| Pedal | Mantiene las notas. |

Al soltar la última tecla el sonido se para, aunque haya otras pulsadas. Los acordes son la excepción: cada nota tiene su propia voz.

Si tu teclado tiene mandos, también funcionan: volumen (controlador 7), resonancia (71), relajación (72), ataque (73), corte del filtro (74). Se escuchan todos los canales MIDI.

## 7. Tocar acordes

![Tres voces, tres notas](img/accords-es.png)

Los sonidos del banco 7 tocan **hasta tres notas a la vez**, una por canal del chip. Una cuarta tecla ocupa el lugar de la nota más antigua.

Estos sonidos son más sencillos que los demás: ondas cuadradas, sin tablas de ondas ni filtro. Tienen su envolvente, un vibrato, un pequeño motivo que se repite, un salto de altura al principio y ruido en el ataque.

## 8. Tocar con las teclas del CPC

- **Fila de abajo del teclado:** las notas blancas, a partir de un do. La fila de encima hace las negras.
- **Fila bajo los números:** la octava siguiente. Los números hacen las negras.
- **SHIFT + ↑ o ↓:** una octava más arriba, una octava más abajo.
- **ESPACIO:** corta el sonido.
- **ESC:** sale. El sintetizador pide confirmación: ESC otra vez para reiniciar el CPC, otra tecla para quedarte.

## 9. Ajustar un sonido

![La página del filtro](img/reglages-es.png)

**f2 a f5** abren los ajustes del sonido actual: sus ondas, su filtro, su volumen, su LFO. Estas teclas están en el teclado numérico. Puedes seguir tocando: cada cambio se oye y se ve al momento.

| Tecla | Efecto |
|---|---|
| ↑ ↓ | elegir un ajuste |
| ← → | cambiar su valor; más deprisa si mantienes la tecla |
| SHIFT + ← → | ir de diez en diez |
| f1 a f6, o TAB | cambiar de página |
| DEL | volver al sonido original |
| ESC | volver a tocar |

En un sonido de acordes, f2 y f3 se llaman ARP y RUIDO.

Una estrella después del nombre recuerda que el sonido ha cambiado. Se queda así hasta que elijas otro.

Cada ajuste está explicado en [los ajustes de un sonido](settings.es.md).

<a id="save"></a>

## 10. Guardar un sonido

![La página del disco](img/enregistrer-es.png)

1. Deja el disco del sintetizador en la unidad A. No debe estar protegido contra escritura.
2. Pulsa **f6**. La página DISCO muestra los dieciséis lugares del banco 8.
3. Elige un lugar con ↑ y ↓. Si ya hay un sonido ahí, será reemplazado.
4. Para cambiar el nombre, pulsa **COPY**, escribe diez letras como máximo y pulsa ENTER.
5. Pulsa **ENTER** (o RETURN) para guardar.

El sonido se corta de tres a seis segundos, el tiempo de escribir. El mensaje «GUARDADO» lo confirma. El sonido está ahora en el banco 8, y ahí seguirá la próxima vez que arranques.

Los sonidos originales no cambian nunca. **DEL** anula tus ajustes.

Para llevar tus sonidos a una nueva versión del sintetizador, copia el archivo `USER.BNK` de un disco a otro.

## 11. La pantalla

- **Arriba:** las seis páginas, luego el sonido elegido, el enlace MIDI y la nota que suena.
- **ONDA A, ONDA B:** el cuadro que lee cada oscilador. Cambia cuando el sonido recorre sus ondas.
- **FILTRO:** lo que pasa, de los graves a la izquierda a los agudos a la derecha. El pico es la resonancia.
- **ENVOLVENTE:** el volumen durante la vida de una nota. En amarillo, lo que ocurre al soltar la tecla.
- **SALIDA:** la onda enviada al chip.
- **VOZ 1, 2, 3:** en un sonido de acordes, la nota y la onda cuadrada de cada voz.
- **VOLUMEN y LFO**, en las páginas f4 y f5: su movimiento en directo.
- **Piano:** las notas que suenan.

## 12. Si no funciona

| Lo que ves | Qué comprobar |
|---|---|
| «Archivo ilegible o danado.» | En un Gotek HxC, elige la imagen otra vez ([parte 3](#gotek)). |
| MIDI:NO sigue en la pantalla | ¿El Pro Micro está alimentado? ¿Tiene la versión 3.0? ¿El cable STROBE está bien conectado? |
| MIDI:SI, pero no suena ninguna nota | ¿Parpadea el led RX del Pro Micro cuando tocas? Si no, es el módulo MIDI o su cable. |
| Un sonido de acordes solo toca una nota | El Pro Micro aún tiene la versión 2.0 ([parte 2](#2-actualizar-el-pro-micro)). |
| «DISCO PROTEGIDO» | Quita la protección del disco, o de la imagen en la memoria USB. |
| «SIN DISCO» | La unidad A está vacía, o no hay ninguna imagen elegida en el Gotek. |
| «SIN USER.BNK» | No es el disco del sintetizador. |
| «ERROR DE DISCO» | La escritura ha fallado. Inténtalo otra vez, o con una copia del disco. |
| «Hace falta un CPC de 128 KB (6128).» | El programa no funciona en un 464 ni en un 664. |

Para estar seguro del cable STROBE: mientras el sintetizador funciona, escribe `c` varias veces en el monitor serie. El número de impulsos (`impulsions`) debe aumentar.
