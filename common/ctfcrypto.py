"""Small pure-Python AES (CBC / CTR / GCM) so the solve scripts need no packages."""
import struct


def _xt(a):
    return ((a << 1) ^ 0x1B) & 0xFF if a & 0x80 else a << 1


def _tables():
    sbox, p, q = [0] * 256, 1, 1
    while True:
        p = p ^ _xt(p)
        q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xFF
        if q & 0x80:
            q ^= 0x09
        x = q
        for i in range(1, 5):
            x ^= ((q << i) | (q >> (8 - i))) & 0xFF
        sbox[p] = x ^ 0x63
        if p == 1:
            break
    sbox[0] = 0x63
    t0 = []
    for s in sbox:
        s2 = _xt(s)
        t0.append((s2 << 24) | (s << 16) | (s << 8) | (s2 ^ s))
    ror = lambda w, n: ((w >> n) | (w << (32 - n))) & 0xFFFFFFFF
    return sbox, [t0] + [[ror(w, n) for w in t0] for n in (8, 16, 24)]


SBOX, (T0, T1, T2, T3) = _tables()
INV = [0] * 256
for _i, _s in enumerate(SBOX):
    INV[_s] = _i


def _mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a, b = _xt(a), b >> 1
    return r


_M = {k: [_mul(x, k) for x in range(256)] for k in (9, 11, 13, 14)}


class AES:
    def __init__(self, key):
        nk = len(key) // 4
        self.nr = nk + 6
        w = list(struct.unpack(">%dI" % nk, key))
        sub = lambda t: int.from_bytes(bytes(SBOX[b] for b in t.to_bytes(4, "big")), "big")
        rcon = 1
        for i in range(nk, 4 * (self.nr + 1)):
            t = w[-1]
            if i % nk == 0:
                t = sub(((t << 8) | (t >> 24)) & 0xFFFFFFFF) ^ (rcon << 24)
                rcon = _xt(rcon)
            elif nk > 6 and i % nk == 4:
                t = sub(t)
            w.append(w[i - nk] ^ t)
        self.w = w

    def enc(self, block):
        w = self.w
        a, b, c, d = (x ^ k for x, k in zip(struct.unpack(">4I", block), w))
        for r in range(4, 4 * self.nr, 4):
            a, b, c, d = (
                T0[a >> 24] ^ T1[b >> 16 & 255] ^ T2[c >> 8 & 255] ^ T3[d & 255] ^ w[r],
                T0[b >> 24] ^ T1[c >> 16 & 255] ^ T2[d >> 8 & 255] ^ T3[a & 255] ^ w[r + 1],
                T0[c >> 24] ^ T1[d >> 16 & 255] ^ T2[a >> 8 & 255] ^ T3[b & 255] ^ w[r + 2],
                T0[d >> 24] ^ T1[a >> 16 & 255] ^ T2[b >> 8 & 255] ^ T3[c & 255] ^ w[r + 3])
        s, k = SBOX, w[4 * self.nr:]
        f = lambda e, g, h, i: s[e >> 24] << 24 | s[g >> 16 & 255] << 16 | s[h >> 8 & 255] << 8 | s[i & 255]
        return struct.pack(">4I", f(a, b, c, d) ^ k[0], f(b, c, d, a) ^ k[1], f(c, d, a, b) ^ k[2], f(d, a, b, c) ^ k[3])

    def dec(self, block):
        rk = [struct.pack(">4I", *self.w[i:i + 4]) for i in range(0, len(self.w), 4)]
        s = [x ^ y for x, y in zip(block, rk[-1])]
        for r in range(self.nr - 1, -1, -1):
            s = [INV[s[(i - 4 * (i % 4)) % 16]] ^ rk[r][i] for i in range(16)]
            if r:
                n, m = [], _M
                for c in range(0, 16, 4):
                    a, b, d, e = s[c:c + 4]
                    n += [m[14][a] ^ m[11][b] ^ m[13][d] ^ m[9][e], m[9][a] ^ m[14][b] ^ m[11][d] ^ m[13][e],
                          m[13][a] ^ m[9][b] ^ m[14][d] ^ m[11][e], m[11][a] ^ m[13][b] ^ m[9][d] ^ m[14][e]]
                s = n
        return bytes(s)


def cbc_decrypt(key, iv, ct):
    aes, out = AES(key), b""
    for i in range(0, len(ct), 16):
        out += bytes(x ^ y for x, y in zip(aes.dec(ct[i:i + 16]), iv))
        iv = ct[i:i + 16]
    if not 1 <= out[-1] <= 16 or out[-out[-1]:] != bytes([out[-1]]) * out[-1]:
        raise ValueError("bad padding")
    return out[:-out[-1]]


def ctr(key, iv, data, bits=128):
    aes, n, mask = AES(key), int.from_bytes(iv, "big"), (1 << bits) - 1
    ks = b"".join(aes.enc(((n & ~mask) | ((n + i) & mask)).to_bytes(16, "big")) for i in range((len(data) + 15) // 16))
    return (int.from_bytes(data, "big") ^ int.from_bytes(ks[:len(data)], "big")).to_bytes(len(data), "big")


def gcm_decrypt(key, nonce, ct_tag, aad=b""):
    """12-byte nonce, 16-byte tag appended. Raises ValueError if the tag is wrong."""
    aes, ct, tag = AES(key), ct_tag[:-16], ct_tag[-16:]
    h, y = int.from_bytes(aes.enc(bytes(16)), "big"), 0
    pad = lambda b: b + bytes(-len(b) % 16)
    blob = pad(aad) + pad(ct) + struct.pack(">QQ", len(aad) * 8, len(ct) * 8)
    for i in range(0, len(blob), 16):
        x, v, z = y ^ int.from_bytes(blob[i:i + 16], "big"), h, 0
        for bit in range(127, -1, -1):
            if x >> bit & 1:
                z ^= v
            v = (v >> 1) ^ (0xE1 << 120 if v & 1 else 0)
        y = z
    j0 = nonce + b"\0\0\0\1"
    if (y ^ int.from_bytes(aes.enc(j0), "big")).to_bytes(16, "big") != tag:
        raise ValueError("GCM tag mismatch")
    return ctr(key, nonce + b"\0\0\0\2", ct, 32)
