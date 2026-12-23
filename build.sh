#!/bin/bash
# Fabrique build/serum-essai.dsk (RUN"SERUM).
#   RASM=/chemin/rasm  PYTHON=python3  ./build.sh
# Il faut Python avec numpy, RASM, et le projet CPC-DISK à côté (tools/cpcdisk.py).
set -e
cd "$(dirname "$0")"
export RASM=${RASM:-rasm}
PYTHON=${PYTHON:-python3}
mkdir -p build
$PYTHON tools/gen_moteur.py                        # src/moteur.asm : le moteur, entrelacé
$PYTHON tools/gen_donnees.py                       # les ondes, les six sons
$PYTHON tools/gen_screen.py                        # l'image de chargement
"$RASM" src/serum.asm -fq -o build/serum -s -sq    # build/serum.bin (-fq : textes en UTF-8)
"$RASM" src/loader.asm -fq -o build/loader -s -sq  # build/loader.bin
$PYTHON tools/gen_disque.py                        # build/serum-essai.dsk
