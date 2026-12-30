"""lecteur.py : le lecteur de disquette du CPC simulé et son contrôleur (µPD765), avec leurs délais.

Seulement ce qui sert au synthé (src/disque.asm) : SPECIFY, RECALIBRATE, SEEK, SENSE
INTERRUPT, READ DATA, WRITE DATA, un secteur à la fois.  Un octet passe toutes les
32 µs ; servi trop tard, il est perdu, comme sur la machine.

    c.fdc = Lecteur(amsdsk.Disk(octets du .dsk))        (tools/cpcsim.py)
"""
TOUR = 200_000                                # µs
OCTET, SERVICE = 32, 27                       # un octet, et le temps qu'il attend
PAS = 12_000                                  # une piste
LONGUEURS = {0x03: 3, 0x07: 2, 0x0F: 3, 0x08: 1, 0x46: 9, 0x45: 9}


class Lecteur:
    def __init__(self, disque, present=True, protege=False, tourne=True, rates=None, unite=0):
        """disque : amsdsk.Disk ; tourne = False : présent, mais aucun secteur ne passe ;
        rates : {(piste, secteur) : combien de lectures échouent d'abord}"""
        self.disque, self.present, self.protege, self.tourne = disque, present, protege, tourne
        self.rates, self.unite = dict(rates or {}), unite
        self.moteur, self.piste, self.fin_pas, self.recu, self.a_rendre = None, 17, None, [], []
        self.pret = 0                         # le contrôleur est occupé jusque-là
        self.op = None                        # transfert en cours : [écrire ?, début, octets, rang]
        self.fautes, self.journal = [], []

    # --- les deux ports ---------------------------------------------------------------------
    def ecrit(self, port, v, t):
        if port >> 8 == 0xFA:
            self.moteur = (t if self.moteur is None else self.moteur) if v & 1 else None
            self.journal.append((t, "moteur", v & 1))
            if self.op and self.moteur is None:
                self._finir(0x48, 0, 0)
        elif port & 1:
            self._avancer(t)
            if self.op and self.op[0]:
                return self._octet(t, v)
            if not self.etat(t) & 0x80 or self.a_rendre or self.op:
                self.fautes.append("octet #%02X envoyé trop tôt, à %d" % (v, t))
                return
            self.recu.append(v)
            self.pret = t + 12
            if v == self.recu[0] and v not in LONGUEURS:
                self.fautes.append("ordre #%02X inconnu" % v)
                self.recu = []
            elif len(self.recu) == LONGUEURS[self.recu[0]]:
                ordre, self.recu = self.recu, []
                self._ordre(ordre, t)

    def lit(self, port, t):
        self._avancer(t)
        if not port & 1:
            return self.etat(t)
        if self.op and not self.op[0]:
            return self._octet(t)
        if not self.a_rendre or not self.etat(t) & 0x80:
            self.fautes.append("rien à lire, à %d" % t)
            return 0xFF
        self.pret = t + 12
        return self.a_rendre.pop(0)

    def etat(self, t):
        if self.op:
            ecrire, debut, _, i = self.op
            return 0x30 | (0 if ecrire else 0x40) | (0x80 if debut is not None and t >= debut + OCTET * i else 0)
        if t < self.pret:
            return 0x10
        return 0xD0 if self.a_rendre else 0x90 if self.recu else 0x80

    # --- le transfert --------------------------------------------------------------------------
    def _avancer(self, t):
        """Un octet que personne n'a pris (ou donné) à temps : le transfert s'arrête là."""
        if self.op and self.op[1] is not None and t > self.op[1] + OCTET * self.op[3] + SERVICE:
            self.fautes.append("octet %d perdu, servi après %d µs" % (self.op[3], t - self.op[1] - OCTET * self.op[3]))
            self._finir(0x40, 0x10, 0)

    def _octet(self, t, v=None):
        ecrire, debut, octets, i = self.op
        if debut is None or t < debut + OCTET * i:
            self.fautes.append("octet %d : trop tôt" % i)
            return 0xFF
        if ecrire:
            octets[i] = v
        self.op[3] += 1
        r = octets[i]
        if self.op[3] == 512:
            piste, secteur = self.ou
            if ecrire:
                a = self.disque.sect_off[piste, secteur]
                self.disque.raw[a:a + 512] = octets
                self.journal.append((t, "écrit", piste, secteur))
            rate = 0 if ecrire else self.rates.get(self.ou, 0)
            if rate:
                self.rates[self.ou] = rate - 1
            self._finir(0x40, 0x20 if rate else 0x80, 0x20 if rate else 0)
            self.pret = t + 60
        return r

    def _finir(self, st0, st1, st2):
        self.op = None
        self.a_rendre = [st0 | self.unite, st1, st2, 0, 0, 0, 2]

    # --- les ordres ------------------------------------------------------------------------------
    def _ordre(self, o, t):
        self.journal.append((t, "ordre", bytes(o).hex(" ")))
        prets = self.present and self.moteur is not None and (len(o) < 2 or o[1] & 3 == self.unite)
        if o[0] == 0x03:
            if o[1:] != [0xA1, 0x03]:
                self.fautes.append("réglage inhabituel")
        elif o[0] in (0x07, 0x0F):
            but = o[2] if o[0] == 0x0F else 0
            self.fin_pas = t + PAS * abs(but - self.piste), 0x20 if prets else 0x68
            self.piste = but
        elif o[0] == 0x08:
            if self.fin_pas and t >= self.fin_pas[0]:
                self.a_rendre, self.fin_pas = [self.fin_pas[1] | self.unite, self.piste], None
            else:
                self.a_rendre = [0x80]
        else:
            _, _, c, h, r, n, eot, _, dtl = o
            if (h, n, eot, dtl) != (0, 2, r, 0xFF) or c != self.piste:
                self.fautes.append("ordre bizarre : " + bytes(o).hex(" "))
            ecrire, self.ou = o[0] == 0x45, (c, r)
            if not prets:
                return self._finir(0x48, 0, 0)
            if t - self.moteur < 800_000:
                self.fautes.append("%d ms après le départ du moteur" % ((t - self.moteur) // 1000))
            if self.fin_pas:
                self.fautes.append("la tête bouge encore")
            if ecrire and self.protege:
                return self._finir(0x40, 0x02, 0)
            if not self.tourne:
                self.op = [ecrire, None, bytearray(512), 0]
                return
            a = self.disque.sect_off.get(self.ou)
            if a is None:
                self._finir(0x40, 0x04, 0)
                self.pret = t + 2 * TOUR
                return
            angle = 8_000 + (r - 0xC1) * 21_000                        # où passe ce secteur
            attente = (angle - t) % TOUR
            self.op = [ecrire, t + max(300, attente), bytearray(self.disque.raw[a:a + 512]) if not ecrire else bytearray(512), 0]
