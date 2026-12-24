#!/bin/bash
# Fabrique build/serum.dsk (RUN"SERUM : le synthé ; RUN"NOEL : la démo de Noël).
#   RASM=/chemin/rasm  PYTHON=python3  ./build.sh
# Il faut Python avec numpy et z80, RASM, et le projet CPC-DISK à côté (tools/cpcdisk.py).
set -e
cd "$(dirname "$0")"
export RASM=${RASM:-rasm}
PYTHON=${PYTHON:-python3}
mkdir -p build
$PYTHON tools/gen_moteur.py          # src/moteur.asm : le moteur et la démo, coupés en tranches de 64 µs
$PYTHON tools/gen_screen.py          # l'image de chargement
$PYTHON tools/gen_disque.py          # les ondes, les tables, les sons, l'écran, la démo ; tout sur la disquette
