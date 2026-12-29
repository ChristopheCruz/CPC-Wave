// Exécute le vrai programme du Pro Micro (.hex) sur un ATmega32U4 simulé (avr8js),
// en suivant l'horloge de l'essai : tools/promicro.py envoie ses ordres sur
// l'entrée standard, une ligne chacun, dans l'ordre du temps (en µs).
//   M t o   l'octet MIDI o commence à t        S t   le CPC baisse STROBE 4 µs
//   B t     état de BUSY à t : répond 0 ou 1   A t   avance ; répond le temps
//   Z       la puce est débranchée puis rebranchée
//   Q       fin : répond les octets envoyés en série (mode MIDITEST)
const fs = require('fs');
const { CPU, avrInstruction, AVRTimer, timer0Config, timer1Config, AVRUSART, usart0Config, AVRIOPort, portDConfig, INT0, INT1 } =
  require(process.env.AVR8JS || 'avr8js');

const prog = new Uint16Array(0x4000), octets = new Uint8Array(prog.buffer);
for (const l of fs.readFileSync(process.argv[2], 'latin1').split('\n')) {
  if (l[0] !== ':' || l.slice(7, 9) !== '00') continue;
  const n = parseInt(l.slice(1, 3), 16), a = parseInt(l.slice(3, 7), 16);
  for (let i = 0; i < n; i++) octets[a + i] = parseInt(l.slice(9 + 2 * i, 11 + 2 * i), 16);
}

let cpu, portD, uart, depart = 0;
const serie = [], midi = [];
let k = 0, monte = Infinity;

function allumer(t) {                                    // sous tension à l'instant t (µs)
  cpu = new CPU(prog, 2560);
  depart = t;
  cpu.readHooks[0x49] = () => cpu.data[0x49] | 1;        // PLL de l'USB verrouillée
  new AVRTimer(cpu, { ...timer0Config, compAInterrupt: 42, compBInterrupt: 44, ovfInterrupt: 46 });
  new AVRTimer(cpu, { ...timer1Config, captureInterrupt: 32, compAInterrupt: 34, compBInterrupt: 36, ovfInterrupt: 40 });
  portD = new AVRIOPort(cpu, {                           // 32U4 : INT0 à INT3 sur PD0 à PD3
    ...portDConfig, externalInterrupts: [INT0, INT1, { ...INT1, index: 2, iscOffset: 4, interrupt: 6 },
                                         { ...INT1, index: 3, iscOffset: 6, interrupt: 8 }] });
  uart = new AVRUSART(cpu, {
    ...usart0Config, rxCompleteInterrupt: 50, dataRegisterEmptyInterrupt: 52, txCompleteInterrupt: 54,
    UCSRA: 0xC8, UCSRB: 0xC9, UCSRC: 0xCA, UBRRL: 0xCC, UBRRH: 0xCD, UDR: 0xCE }, 16e6);
  // Dans avr8js, écrire UCSRA ou UCSRB (le programme émet) efface un octet reçu et pas encore lu.  La vraie puce le garde.
  let attend = false;
  const lire = cpu.readHooks[0xCE];
  uart.onRxComplete = () => { attend = true; };
  cpu.readHooks[0xCE] = a => { attend = false; return lire(a); };
  for (const reg of [0xC8, 0xC9]) {
    const ecrire = cpu.writeHooks[reg];
    cpu.writeHooks[reg] = (v, avant, a, m) => {
      const r = ecrire(v, avant, a, m);
      if (attend) cpu.setInterruptFlag(uart.RXC);
      return r;
    };
  }
  uart.onByteTransmit = v => { octetFini = temps(); serie.push([octetFini, v]); };
  portD.setPin(1, true);                                 // STROBE au repos
  portD.setPin(2, true);
}
let octetFini = 0;
const temps = () => depart + cpu.cycles / 16;

function avancer(t) {
  const fin = (t - depart) * 16;
  while (cpu.cycles < fin) {
    avrInstruction(cpu);
    cpu.tick();
    if (cpu.cycles >= monte) { portD.setPin(1, true); monte = Infinity; }
    if (k < midi.length && temps() >= midi[k][0] && uart.writeByte(midi[k][1])) k++;
  }
}

function busy() {                                        // la ligne TXO, vue par le CPC
  if (cpu.data[0xC9] & 8) return 1;                      // USART : repos (les octets : voir serie)
  return cpu.data[0x2A] & 8 ? (cpu.data[0x2B] & 8 ? 1 : 0) : 1;
}

allumer(0);
let tampon = '';
const bloc = Buffer.alloc(65536);
for (;;) {
  const n = fs.readSync(0, bloc, 0, bloc.length, null);
  if (!n) break;
  const lignes = (tampon + bloc.toString('latin1', 0, n)).split('\n');
  tampon = lignes.pop();
  let rep = '';
  for (const l of lignes) {
    const o = l[0], x = l.slice(2).split(' ').map(Number);
    if (o === 'M') midi.push(x);
    else if (o === 'S') { avancer(x[0]); portD.setPin(1, false); monte = cpu.cycles + 64; }
    else if (o === 'B') { avancer(x[0]); rep += busy() + '\n'; }
    else if (o === 'A') { avancer(x[0]); rep += temps().toFixed(1) + '\n'; }
    else if (o === 'Z') allumer(temps());
    else if (o === 'Q') { fs.writeSync(1, rep + JSON.stringify(serie) + '\n'); process.exit(0); }
  }
  if (rep) fs.writeSync(1, rep);
}
