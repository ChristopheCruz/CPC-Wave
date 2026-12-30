"""lz.py : la compression des images et des partitions (repris de CPC-MIDI).

Jetons, décompressés par src/demarrage.asm (delz) et src/loader.asm (ld_unlz) :
    c = 0 à 127    : c + 1 octets bruts suivent
    c = 128 à 255  : copie de c - 125 octets (3 à 130), pris d octets en arrière
                     dans ce qui est déjà écrit (d : 2 octets, poids faible d'abord)
"""
LZ_MIN, LZ_MAX, LZ_FENETRE = 3, 130, 4096


def lz_pack(data):
    out, brut, vus = bytearray(), bytearray(), {}      # vus : 3 octets -> positions

    def vider():
        nonlocal brut
        while brut:
            out.append(min(len(brut), 128) - 1)
            out.extend(brut[:128])
            brut = brut[128:]

    def noter(pos):
        if pos + 3 <= len(data):
            vus.setdefault(data[pos:pos + 3], []).append(pos)

    data, i = bytes(data), 0
    while i < len(data):
        mieux, dist = 0, 0
        for j in reversed(vus.get(data[i:i + 3], [])[-64:]):
            if i - j > LZ_FENETRE:
                break
            n = 0
            while i + n < len(data) and n < LZ_MAX and data[j + n] == data[i + n]:
                n += 1
            if n > mieux:
                mieux, dist = n, i - j
        if mieux >= LZ_MIN:
            vider()
            out.append(128 + mieux - LZ_MIN)
            out += dist.to_bytes(2, "little")
            for k in range(mieux):
                noter(i + k)
            i += mieux
        else:
            brut.append(data[i])
            noter(i)
            i += 1
    vider()
    return bytes(out)


def lz_unpack(packed, size=0x4000):
    out, i = bytearray(), 0
    while len(out) < size:
        c = packed[i]
        i += 1
        if c < 128:
            out += packed[i:i + c + 1]
            i += c + 1
        else:
            d = packed[i] | packed[i + 1] << 8
            i += 2
            for _ in range(c - 128 + LZ_MIN):
                out.append(out[-d])
    return bytes(out)
