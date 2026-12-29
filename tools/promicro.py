"""promicro.py : le Pro Micro dans les essais.

    ProMicro   le vrai programme (.hex) dans un ATmega32U4 simulé (tools/avr/puce.js)
    lire(p, t) un échange complet vu du CPC, une impulsion toutes les 64 µs

Il faut node et avr8js (npm install avr8js ; AVR8JS = son dossier), et le .hex
fabriqué par arduino-cli (PROMICRO_HEX = son chemin).
"""
import json
import os
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HEX = os.environ.get("PROMICRO_HEX", os.path.join(ROOT, "promicro", "promicro-v3.0.hex"))
NODE = os.environ.get("NODE") or shutil.which("node") or "node"
OCTET = 320                   # µs par octet MIDI


def controle(a, b):
    """CRC-8 des deux premiers octets (le troisième du message)."""
    r = 0x5A ^ a
    for i in range(16):
        if i == 8:
            r ^= b
        r = (r << 1 ^ 0x107) & 255 if r & 0x80 else r << 1
    return r


class ProMicro:
    def __init__(self, programme=HEX):
        self.p = subprocess.Popen([NODE, os.path.join(HERE, "avr", "puce.js"), programme], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, text=True, bufsize=1 << 16)

    def _dire(self, s):
        self.p.stdin.write(s + "\n")

    def _demander(self, s):
        self._dire(s)
        self.p.stdin.flush()
        return self.p.stdout.readline().strip()

    def midi(self, t, octets):
        """Des octets MIDI qui se suivent à partir de t (µs) ; rend l'instant de la fin."""
        for o in octets:
            self._dire("M %.2f %d" % (t, o))
            t += OCTET
        return t

    def impulsion(self, t):
        self._dire("S %.2f" % t)

    def busy(self, t):
        return int(self._demander("B %.2f" % t))

    def avancer(self, t):
        return float(self._demander("A %.2f" % t))

    def rebrancher(self):
        self._dire("Z")

    def finir(self):
        r = json.loads(self._demander("Q"))
        self.p.wait()
        return r


def echange(p, t, force=False, coupe=None, accords=False):
    """Un échange, comme le fait le CPC : (message ou None, bon, instant de la fin).
    force : lit les 24 bits quoi que dise la première réponse.  coupe : abandonne après n bits.
    accords : une impulsion de plus à la fin (le CPC joue un son à accords)."""
    p.impulsion(t)
    if p.busy(t + 40) and not force:
        if accords:
            p.impulsion(t + 128)
        return None, True, t + 64 + 128 * accords
    v = 0
    for i in range(24):
        if i == coupe:
            return None, False, t
        t += 64
        p.impulsion(t)
        v = v << 1 | p.busy(t + 40)
    m = v >> 16, v >> 8 & 255, v & 255
    if controle(m[0], m[1]) != m[2]:
        return m, False, t + 64
    p.impulsion(t + 128)
    if accords:
        p.impulsion(t + 192)
    return m, True, t + 192 + 64 * accords
