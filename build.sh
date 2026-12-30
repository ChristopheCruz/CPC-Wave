#!/bin/bash
# Fabrique une disquette par langue : build/cpc-wave-fr.dsk, -en, -es (RUN"WAVE).
#   RASM=/chemin/rasm  PYTHON=python3  ./build.sh [fr] [en] [es]
# Il faut Python avec numpy et z80, RASM, et le projet CPC-DISK à côté (tools/cpcdisk.py).
set -e
cd "$(dirname "$0")"
export RASM=${RASM:-rasm}
PYTHON=${PYTHON:-python3}
mkdir -p build
$PYTHON tools/gen_moteur.py                     # src/moteur.asm : le moteur, coupé en tranches de 64 µs ; le même dans les trois langues
for l in "${@:-fr en es}"; do for l in $l; do
    LANGUE=$l $PYTHON tools/gen_disque.py       # les ondes, les tables, les sons, l'écran, l'image ; tout sur la disquette
done; done
