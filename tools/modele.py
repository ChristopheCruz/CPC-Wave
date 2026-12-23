"""modele.py : le moteur en Python, avec exactement les mêmes calculs que le Z80.

Il sert de référence aux essais : chaque onde calculée par le programme, dans
le CPC simulé, doit être identique à celle du modèle."""
from ondes import NF, NQ, octets, signe, table_f, table_forme, table_q, table_sortie


class Modele:
    def __init__(self, images, forme, gain):
        self.ondes = [octets(o) for o in images]
        self.forme, self.sortie = table_forme(*forme), table_sortie(gain)
        self.F, self.Q = [table_f(i) for i in range(NF)], [table_q(i) for i in range(NQ)]
        self.band = self.low = self.err = self.debord = 0

    def _add(self, e, d):
        r = e + (d - 65536 if d > 32767 else d)
        if not -32768 <= r <= 32767:
            self.debord += 1
            r = (r + 32768) % 65536 - 32768
        return r

    def cycle(self, L):
        """Les M niveaux (0 à 15) de la ligne L."""
        A, B = self.ondes[L["a"]], self.ondes[L["b"]]
        niv, er = self.sortie
        (lo, hi), q = self.F[L["f"]], self.Q[L["q"]]
        debut = 256 - L["M"]
        pa, pb, brut = L["pa"] << 8, L["pb"] << 8, {}
        for i in range(debut & 254, 256):             # par paires, comme le Z80
            pa, pb = (pa + L["sa"]) & 0xFFFF, (pb + L["sb"]) & 0xFFFF
            brut[i] = self.forme[(A[pa >> 8] + B[pb >> 8]) & 255]
        out = []
        for i in range(debut, 256):
            bh = (self.band >> 8) & 255
            self.low = self._add(self.low, lo[bh] | hi[bh] << 8)
            h = signe(brut[i]) - (self.low >> 8) + signe(q[bh])
            self.debord += not -128 <= h <= 127
            h &= 255
            self.band = self._add(self.band, lo[h] | hi[h] << 8)
            v = ((self.low >> 8) + signe(self.err)) & 255
            out.append(niv[v])
            self.err = er[v]
        return out
