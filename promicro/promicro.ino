/* ============================================================================
   CPC-MIDI v3.0 - le Pro Micro entre le module MIDI (6N138) et le CPC
   (licence MIT)

   Un seul programme, deux façons de parler au CPC.  Il choisit tout seul :
   - MIDITEST (et au repos) : comme la v1.1, les messages MIDI repartent un par
     un, espacés, en série sur BUSY ;
   - le synthé CPC-WAVE : le CPC demande chaque bit par une impulsion sur STROBE, sans
     arrêter le son.  Seize impulsions régulières font passer dans ce mode ;
     sans impulsion pendant 0,6 s, retour au premier.
     Un son riche n'a qu'une voix : on dit la dernière note.  Pour un son à
     accords, on dit chaque touche ; c'est le CPC qui annonce le genre du son.

   Carte à choisir dans l'IDE Arduino : « Arduino Leonardo »
   (Pro Micro 5 V / 16 MHz, puce ATmega32U4).

   Branchement
     module VCC   <-  VCC
     module GND   --  GND  --  masse de la prise imprimante (19 à 26)
     module RX    ->  RXI (broche 0)            module TX : rien
     TXO (broche 1)  ->  470 ohms  ->  prise imprimante 11 (BUSY)
     prise imprimante 1 (STROBE)  ->  470 ohms  ->  broche 2

   Pour vérifier (alimenter le Pro Micro avant de lancer le programme du CPC)
   - Sans clavier, il joue do mi sol toutes les 4 s.  Au premier octet reçu du
     clavier, il s'arrête.
   - Voyant RX : message reçu du clavier.  Voyant TX : message donné au CPC.
   - Moniteur série de l'IDE : les messages reçus ; « t » rejoue do mi sol,
     « c » donne la version et les compteurs.
   ========================================================================= */

const byte VERSION_PM = 3;              // annoncée au synthé, et par la commande « c »

// Rythme d'envoi, réglé sur le récepteur de MIDITEST v1.1.  Après le dernier
// octet reçu, le CPC attend 0,45 ms, traite (moins de 1 ms), puis écoute sans
// interruption pendant 7 ms.  Passé ce délai il va lire son clavier et peut
// manquer un début de message : on le réveille d'abord.
const unsigned long PAUSE   = 2000;     // µs : le CPC traite, ne rien envoyer
const unsigned long FENETRE = 6000;     // µs : au-delà, réveil avant le message
const unsigned long VEILLE  = 900000;   // µs : le CPC dessine peut-être son écran
const unsigned long DESSIN  = 5000;     // µs : le temps qu'il l'abandonne

// Réveil : un statut Note Off sans données.  Il est sans effet, et la ligne
// reste à 0 pendant 80 % de l'octet.  Un seul suffit d'habitude ; une série
// interrompt l'affichage en cours.
const byte REVEIL = 0x80;
const byte SERIE  = 12;

struct Message { byte statut, d1, d2; };       // (avant la première fonction)
struct Touche { byte note, etat; };

unsigned long recus = 0, envoyes = 0, regroupes = 0, perdus = 0;
unsigned long horloge = 0, timecode = 0;

byte donnees(byte statut) {             // nombre d'octets de données
  byte type = statut & 0xF0;
  return (type == 0xC0 || type == 0xD0) ? 1 : 2;
}

// --- file d'attente (MIDITEST) ----------------------------------------------
const byte TAILLE = 128;
Message file[TAILLE];
byte tete = 0, nb = 0;

// Molettes, pédales progressives, pression : elles envoient jusqu'à 1000
// messages par seconde.  Si une valeur attend encore, la nouvelle la remplace.
bool memeReglage(const Message &a, const Message &b) {
  if (a.statut != b.statut) return false;
  switch (a.statut & 0xF0) {
    case 0xE0:                          // molette de hauteur
    case 0xD0: return true;             // pression du canal
    case 0xA0: return a.d1 == b.d1;     // pression d'une note
    case 0xB0:                          // contrôleurs progressifs, sauf banque
      return a.d1 == b.d1 && a.d1 < 64  //   et réglages RPN (l'ordre compte)
             && (a.d1 & 31) != 0 && (a.d1 & 31) != 6;
  }
  return false;                         // notes, programmes : jamais regroupés
}

void ranger(byte statut, byte d1, byte d2) {
  Message m = { statut, d1, d2 };
  for (byte i = 0; i < nb; i++) {
    Message &a = file[(tete + i) % TAILLE];
    if (memeReglage(a, m)) {
      a = m;
      regroupes++;
      return;
    }
  }
  if (nb == TAILLE) {
    perdus++;
    return;
  }
  file[(tete + nb) % TAILLE] = m;
  nb++;
}

// --- voyants de la carte (allumés à l'état bas) ------------------------------
unsigned long voyantRX = 0, voyantTX = 0;

void allumerRX() { RXLED1; voyantRX = millis(); }
void allumerTX() { TXLED1; voyantTX = millis(); }

void eteindre() {
  if (millis() - voyantRX > 40) RXLED0;
  if (millis() - voyantTX > 40) TXLED0;
}

// --- le synthé : chaque impulsion sur STROBE demande un bit --------------------
// BUSY au repos : haut, ou bas si une note attend (le CPC vient aussitôt).
//   1re impulsion     bas : un message suit ; haut : rien à dire
//   24 impulsions     le message, bit de poids fort d'abord
//   la dernière       le CPC accuse réception ; sinon le message est redonné
//   une de plus       le CPC joue un son à accords (aucune : un son riche)
// Trois octets :
//   0nnnnnnn  gttvvvvv  contrôle    note n, enfoncée ou non (g), vélocité v
//   1kkkkkkk  valeur    contrôle    réglage k
// Son riche, une seule voix : on ne donne que le dernier état ; rien ne s'accumule,
// même en jouant très vite.  Le compteur t change à chaque note jouée.
// Son à accords : chaque touche, enfoncée ou relâchée, dans l'ordre ; t change à
// chaque message.
enum { MOLETTE, MODULATION, PROGRAMME, VOLUME, COUPURE, RESONANCE, ATTAQUE, RELACHE, CARTE, REGLAGES };
const byte NOTE = 0xFE, FIN_NOTE = 0xFD, TOUCHE = 0xFC;     // ce que dit le message (ou un réglage)

#define LIGNE_HAUTE() (PORTD |= _BV(PD3))
#define LIGNE_BASSE() (PORTD &= ~_BV(PD3))
#define SILENCE 60                      // x 4 µs : au-delà, un nouvel échange commence

volatile bool synthe = false;           // des impulsions régulières sont arrivées
volatile byte suite = 0;
volatile unsigned int derniere = 0;     // instant de la dernière impulsion
volatile byte rang = 0;                 // 0 : au repos ; 1 à 24 : bit suivant ; 25 : l'accusé
volatile byte pret[3];                  // le message qui attend, s'il y en a un
volatile bool aDonner = false, donne = false;
const byte EN_COURS = 0xFF;
volatile byte enPlus = EN_COURS;        // les impulsions venues après la fin de l'échange
volatile bool accords = false;          // le CPC joue un son à accords
volatile byte attendre = 0;             // un autre son : les échanges à laisser finir pour savoir son genre
volatile unsigned long impulsions = 0;
bool enSynthe = false;                  // la ligne BUSY est à nous
byte sujet = 0;                         // ce que dit le message prêt
unsigned long donnes = 0, redonnes = 0, vue = 0;

inline void conclure() {                // plus rien depuis 0,24 ms : l'échange est fini
  if (enPlus == EN_COURS) return;
  if (enPlus < 2) accords = enPlus;     // (davantage : le CPC lisait à l'aveugle)
  if (attendre) attendre--;
  enPlus = EN_COURS;
}

ISR(INT1_vect) {
  static byte a, b, c;                  // les bits qui restent à donner
  unsigned int t = TCNT1, ecart = t - derniere;
  derniere = t;
  impulsions++;
  if (!synthe) {                        // seize impulsions à 64 µs : le synthé est là
    if (ecart >= 10 && ecart <= 40) { if (++suite == 16) { synthe = true; enPlus = 2; } }
    else suite = 0;
    return;
  }
  if (ecart > SILENCE) { rang = 0; conclure(); }
  if (rang == 0) {
    if (enPlus != EN_COURS) { if (enPlus < 2) enPlus++; return; }
    if (!aDonner) { LIGNE_HAUTE(); enPlus = 0; return; }
    LIGNE_BASSE();
    a = pret[0]; b = pret[1]; c = pret[2];
    rang = 1;
  } else if (rang <= 24) {
    if (a & 0x80) LIGNE_HAUTE(); else LIGNE_BASSE();
    a <<= 1; if (b & 0x80) a |= 1;
    b <<= 1; if (c & 0x80) b |= 1;
    c <<= 1;
    rang++;
  } else {
    LIGNE_HAUTE();
    rang = 0;
    aDonner = false;
    donne = true;
    enPlus = 0;
    if (pret[0] == (0x80 | PROGRAMME)) attendre = 2;    // celui-ci, puis un échange à vide
  }
}

byte reglages[REGLAGES] = { 128, 0, 0, 127, 64, 64, 64, 64, VERSION_PM };
unsigned int reglagesADire = 0;         // un bit par réglage

void regler(byte k, byte v) {
  if (reglages[k] == v && k != PROGRAMME) return;
  reglages[k] = v;
  reglagesADire |= 1 << k;
}

// Un son riche : la dernière note jouée.  La relâcher arrête le son, même si
// d'autres touches restent enfoncées (elles ne reviennent pas).
byte note = 60, velocite = 0;
byte compteur = 0;                      // celui du dernier message de note reçu par le CPC
bool noteADire = false, finADire = false, pedale = false, tenue = false;

// Un son à accords : les touches qui restent à dire.  La file se remplit aussi
// pendant un son riche ; chaque note dite la vide de ce qui précède.  Si le genre
// du son change, rien n'est oublié.
const byte TOUCHES = 64;
Touche touches[TOUCHES];
byte premiere = 0, combien = 0;
byte couvertes = 0;                     // combien le message prêt en dit
byte retenues[16], aLacher[16];         // un bit par note : relâchée mais tenue par la pédale ; à relâcher
byte dernieres[4];                      // les dernières notes enfoncées

inline byte bitDe(byte n) { return 1 << (n & 7); }

void toutLacher() {                     // le CPC relâche tout quand la carte s'annonce
  combien = couvertes = 0;
  memset(aLacher, 0, sizeof aLacher);
  memset(retenues, 0, sizeof retenues);
  reglagesADire |= _BV(CARTE);
}

void pousser(byte n, byte etat) {
  if (combien == TOUCHES) {             // 64 touches en retard : on repart de zéro
    if (accords) toutLacher();
    combien = couvertes = 0;
  }
  Touche &t = touches[(premiere + combien) % TOUCHES];
  t.note = n;
  t.etat = etat;
  combien++;
}

void enfoncer(byte n, byte force) {
  retenues[n >> 3] &= ~bitDe(n);
  aLacher[n >> 3] &= ~bitDe(n);
  for (byte i = 3; i; i--) dernieres[i] = dernieres[i - 1];
  dernieres[0] = n;
  pousser(n, 0x80 | force);
}

void lacher() {
  tenue = false;
  finADire = true;
}

void leverPedale() {
  for (byte i = 0; i < 4; i++) {        // les dernières notes d'abord : ce sont elles qui sonnent
    byte n = dernieres[i];
    if (retenues[n >> 3] & bitDe(n)) {
      retenues[n >> 3] &= ~bitDe(n);
      pousser(n, 0);
    }
  }
  for (byte i = 0; i < 16; i++) {       // les autres quand il n'y aura rien de plus pressé
    if (accords) aLacher[i] |= retenues[i];
    retenues[i] = 0;
  }
  if (tenue) lacher();
}

void jouer(byte statut, byte d1, byte d2) {
  byte type = statut & 0xF0;
  if (type == 0x90 && !d2) type = 0x80;                 // vélocité 0 : note relâchée
  switch (type) {
    case 0x90:
      note = d1;
      velocite = d2 >> 2;
      noteADire = true;
      finADire = tenue = false;
      enfoncer(d1, velocite);
      break;
    case 0x80:
      if (pedale) {
        retenues[d1 >> 3] |= bitDe(d1);
        if (d1 == note) tenue = true;
      } else {
        pousser(d1, 0);
        if (d1 == note) lacher();
      }
      break;
    case 0xB0:
      switch (d1) {
        case 1:  regler(MODULATION, d2); break;
        case 7:  regler(VOLUME, d2); break;
        case 64: pedale = d2 >= 64; if (!pedale) leverPedale(); break;
        case 71: regler(RESONANCE, d2); break;
        case 72: regler(RELACHE, d2); break;
        case 73: regler(ATTAQUE, d2); break;
        case 74: regler(COUPURE, d2); break;
        case 120:                                       // tout couper
        case 123: pedale = false; lacher(); toutLacher(); break;
      }
      break;
    case 0xC0: regler(PROGRAMME, d1); break;
    case 0xE0: regler(MOLETTE, d2 << 1 | d1 >> 6); break;
  }
}

byte controle(byte a, byte b) {         // CRC-8 (0x07) ; 00 00 00 et FF FF FF sont faux
  byte r = 0x5A ^ a;
  for (byte i = 0; i < 16; i++) {
    if (i == 8) r ^= b;
    r = r & 0x80 ? r << 1 ^ 0x07 : r << 1;
  }
  return r;
}

void preparer() {                       // le message le plus pressé
  byte a, b, s, suivant = (compteur + 1) & 3;
  bool genre = accords;
  if (genre && !combien) {              // après les touches, une de celles que la pédale tenait
    for (byte i = 0; i < 16; i++) if (aLacher[i]) {
      byte n = i << 3;
      while (!(aLacher[i] & bitDe(n))) n++;
      aLacher[i] &= ~bitDe(n);
      pousser(n, 0);
      break;
    }
  }
  if (reglagesADire & _BV(CARTE)) s = CARTE;            // « me voici » : le CPC oublie les notes d'avant
  else if (attendre) return;                            // à accords ou non ? on le saura bientôt
  else if (reglagesADire & _BV(PROGRAMME)) s = PROGRAMME;     // avant les notes : elles sont pour ce son-là
  else if (genre && combien) s = TOUCHE;
  else if (!genre && noteADire) s = NOTE;
  else if (!genre && finADire) s = FIN_NOTE;
  else if (reglagesADire) for (s = 0; !(reglagesADire >> s & 1); s++) ;
  else return;
  switch (s) {
    case TOUCHE:   a = touches[premiere].note; b = touches[premiere].etat | suivant << 5; break;
    case NOTE:     a = note; b = 0x80 | suivant << 5 | velocite; break;
    case FIN_NOTE: a = note; b = compteur << 5 | velocite; break;
    default:       a = 0x80 | s; b = reglages[s];
  }
  if (aDonner && a == pret[0] && b == pret[1]) return;
  byte c = controle(a, b);
  noInterrupts();
  if (rang == 0 && !donne && genre == accords) {        // (sinon le CPC lit le précédent : au tour suivant)
    pret[0] = a; pret[1] = b; pret[2] = c;
    sujet = s;
    couvertes = s == TOUCHE ? 1 : s >= FIN_NOTE ? combien : 0;
    aDonner = true;
  }
  interrupts();
}

void appeler() {                        // une note attend : BUSY descend, le CPC vient
  if (accords ? !combien : !noteADire) return;
  noInterrupts();                       // (pas juste après une impulsion : il lit la réponse)
  if (rang == 0 && (aDonner || attendre) && TCNT1 - derniere > 15) LIGNE_BASSE();
  interrupts();
}

void messageDonne() {                   // le CPC a accusé réception
  donne = false;
  donnes++;
  allumerTX();
  byte a = pret[0], b = pret[1];
  if (a & 0x80) {
    if (reglages[a & 0x7F] == b) reglagesADire &= ~(1 << (a & 0x7F));
    return;
  }
  compteur = b >> 5 & 3;
  premiere = (premiere + couvertes) % TOUCHES;          // (0 si tout a été relâché entre-temps)
  combien -= couvertes;
  couvertes = 0;
  if (sujet == TOUCHE) {
    if (!combien) noteADire = finADire = false;         // tout est dit
  } else if (sujet == FIN_NOTE) {
    finADire = false;
  } else if (a == note && (b & 31) == velocite) {       // (sinon une autre note est arrivée depuis)
    noteADire = false;
  }
}

void entrerSynthe() {
  Serial1.flush();                      // fin du dernier octet, puis BUSY est à nous
  UCSR1B &= ~_BV(TXEN1);
  LIGNE_HAUTE();
  DDRD |= _BV(PD3);
  nb = 0;
  noteADire = finADire = tenue = pedale = false;
  toutLacher();
  reglagesADire = _BV(CARTE) | _BV(MOLETTE) | _BV(MODULATION);
  noInterrupts();
  aDonner = donne = accords = false;
  attendre = rang = 0;
  enPlus = 2;                           // (l'appel du CPC continue peut-être)
  interrupts();
  vue = millis();
  enSynthe = true;
}

void quitterSynthe() {
  noInterrupts();
  synthe = false;
  suite = 0;
  interrupts();
  LIGNE_HAUTE();
  UCSR1B |= _BV(TXEN1);                 // la liaison série reprend la ligne
  nb = 0;
  enSynthe = false;
}

void donner() {
  static unsigned long avant = 0;
  noInterrupts();
  unsigned int ecart = TCNT1 - derniere;
  unsigned long n = impulsions;
  if (ecart > SILENCE + 15) {
    if (rang) {                         // échange abandonné : le message attend encore
      rang = 0;
      redonnes++;
      LIGNE_HAUTE();
    }
    conclure();
  }
  interrupts();
  if (n != avant) { avant = n; vue = millis(); }
  if (donne) messageDonne();
  preparer();
  appeler();
  if (millis() - vue > 600) quitterSynthe();
}

// --- moniteur série (USB) ---------------------------------------------------
// Rien n'est écrit si le moniteur est fermé ou ne suit pas : jamais d'attente.
void montrer(byte statut, byte d1, byte d2) {
  static const char NOTES[] = "C C#D D#E F F#G G#A A#B ";
  if (!Serial.dtr() || Serial.availableForWrite() < 50) return;
  char ligne[48];
  byte type = statut & 0xF0, canal = (statut & 0x0F) + 1;
  if (type == 0x80 || type == 0x90) {
    const char *n = NOTES + 2 * (d1 % 12);
    snprintf_P(ligne, sizeof ligne, PSTR("%02X %02X %02X  %s %c%c%d vel %d canal %d"),
               statut, d1, d2, (type == 0x90 && d2) ? "NOTE ON " : "NOTE OFF",
               n[0], n[1], d1 / 12 - 1, d2, canal);
  } else {
    snprintf_P(ligne, sizeof ligne, PSTR("%02X %02X %02X  canal %d"), statut, d1, d2, canal);
  }
  Serial.println(ligne);
}

void compteurs() {
  Serial.print(F("CPC-MIDI v"));
  Serial.print(VERSION_PM);
  Serial.println(F(".0"));
  Serial.print(F("recus "));
  Serial.print(recus);
  Serial.print(F(", envoyes "));
  Serial.print(envoyes);
  Serial.print(F(", regroupes "));
  Serial.print(regroupes);
  Serial.print(F(", perdus "));
  Serial.print(perdus);
  Serial.print(F(", jetes : horloge "));
  Serial.print(horloge);
  Serial.print(F(", time code "));
  Serial.println(timecode);
  noInterrupts();
  unsigned long n = impulsions;
  interrupts();
  Serial.print(!enSynthe ? F("MIDITEST ; STROBE : ") : accords ? F("SYNTHE, accords : ") : F("SYNTHE : "));
  Serial.print(n);
  Serial.print(F(" impulsions, "));
  Serial.print(donnes);
  Serial.print(F(" messages donnes, "));
  Serial.print(redonnes);
  Serial.println(F(" redonnes"));
}

// --- réception : du module MIDI ---------------------------------------------
bool clavier = false;                   // un octet est déjà arrivé

void aiguiller(byte statut, byte d1, byte d2) {
  if (enSynthe) jouer(statut, d1, d2);
  else ranger(statut, d1, d2);
}

void recevoir(byte statut, byte d1, byte d2) {
  recus++;
  allumerRX();
  aiguiller(statut, d1, d2);
  if (enSynthe) {                       // la note d'abord, le moniteur ensuite
    preparer();
    appeler();
  }
  montrer(statut, d1, d2);
}

void lireOctet(byte o) {
  static byte statut = 0, d1 = 0, aSauter = 0;
  static bool attendD2 = false, sysex = false;

  clavier = true;
  if (o >= 0xF8) {                      // temps réel : peut tomber n'importe où,
    if (o == 0xF8) horloge++;           //   même au milieu d'un message
    return;
  }
  if (o >= 0x80) {                      // statut : un nouveau message commence
    attendD2 = false;
    aSauter = 0;
    sysex = (o == 0xF0);
    if (o < 0xF0) statut = o;
    if (o == 0xF1) timecode++;
    if (o == 0xF1 || o == 0xF3) aSauter = 1;
    if (o == 0xF2) aSauter = 2;
    return;
  }
  if (sysex) return;                    // donnée d'un SysEx : jetée
  if (aSauter) {                        // donnée d'un message système : jetée
    aSauter--;
    return;
  }
  if (!statut) return;                  // branché au milieu d'un message
  if (donnees(statut) == 1) {
    recevoir(statut, o, 0);
  } else if (!attendD2) {
    d1 = o;
    attendD2 = true;
  } else {
    attendD2 = false;                   // le statut reste valable pour la suite
    recevoir(statut, d1, o);            //   (statut implicite)
  }
}

// --- MIDITEST : envoi en série sur BUSY ----------------------------------------
unsigned long finEnvoi = 0;             // µs : fin du dernier octet
unsigned long pause = PAUSE;            // µs : à respecter ensuite

void ecrire(const byte *octets, byte n, unsigned long ensuite) {
  Serial1.write(octets, n);
  Serial1.flush();                      // attend la fin du dernier bit
  finEnvoi = micros();
  pause = ensuite;
}

void envoyer() {
  if (!nb) return;
  unsigned long silence = micros() - finEnvoi;
  if (silence < pause) return;
  if (silence > FENETRE) {              // réveil ; le message suivra la pause
    byte serie[SERIE];
    memset(serie, REVEIL, SERIE);
    if (silence > VEILLE) ecrire(serie, SERIE, DESSIN);
    else ecrire(serie, 1, PAUSE);
    return;
  }
  Message m = file[tete];
  tete = (tete + 1) % TAILLE;
  nb--;
  byte octets[3] = { m.statut, m.d1, m.d2 };    // toujours avec son statut
  ecrire(octets, 1 + donnees(m.statut), PAUSE);
  envoyes++;
  allumerTX();
}

// --- essai sans clavier : do mi sol -----------------------------------------
const byte ESSAI[] = { 60, 64, 67 };
byte etape = 0;                         // paire : note, impaire : relâchement,
unsigned long prochaine = 1000;         //   6 : fini ; prochaine étape en ms
bool demande = false;                   // « t » : même si le clavier est là

void jouerEssai() {
  if ((long)(millis() - prochaine) < 0) return;
  if (clavier && !demande && !(etape & 1)) etape = 6;
  if (etape == 6) {
    demande = false;
    if (clavier) return;
    etape = 0;
  }
  aiguiller(etape & 1 ? 0x80 : 0x90, ESSAI[etape / 2], 100);
  etape++;
  prochaine = millis() + (etape == 6 ? 2750 : 250);
}

void commandes() {                      // tapées dans le moniteur série
  if (!Serial.available()) return;
  char c = Serial.read();
  if (c == 'c') compteurs();
  if (c == 't') {
    demande = true;
    etape = 0;
    prochaine = millis();
  }
}

// ----------------------------------------------------------------------------
void setup() {
  Serial.begin(115200);
  pinMode(2, INPUT_PULLUP);             // STROBE du CPC
  TCCR1A = 0;                           // une horloge de 4 µs pour les impulsions
  TCCR1B = _BV(CS11) | _BV(CS10);
  EICRA = (EICRA & ~(_BV(ISC10) | _BV(ISC11))) | _BV(ISC11);    // INT1 (broche 2) quand
  EIFR = _BV(INTF1);                                            //   STROBE descend
  EIMSK |= _BV(INT1);
  Serial1.begin(31250);
  pinMode(0, INPUT_PULLUP);             // si le module n'a pas de résistance de
}                                       //   rappel sur RX

void loop() {
  while (Serial1.available()) lireOctet(Serial1.read());
  if (synthe && !enSynthe) entrerSynthe();
  jouerEssai();
  if (enSynthe) donner();
  else envoyer();
  eteindre();
  commandes();
}
