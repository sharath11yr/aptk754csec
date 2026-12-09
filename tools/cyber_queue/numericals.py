"""GATE / placement / certification numericals. Every number is computed here and re-checked in verify()."""
import itertools, math, random
from .common import ep

PR = [p for p in range(3, 60) if all(p % k for k in range(2, int(p ** 0.5) + 1))]


def M(lines, title=None):
    return {"kind": "math", "title": title, "lines": [{"t": t, "at": a, **({"c": c} if c else {})} for t, a, c in lines]}


def rsa_d():
    out = []
    for p, q in itertools.combinations(PR[:12], 2):
        n, ph = p * q, (p - 1) * (q - 1)
        e = next((e for e in (3, 5, 7, 11, 13, 17) if math.gcd(e, ph) == 1 and e < ph), None)
        if not e:
            continue
        d = pow(e, -1, ph); assert (e * d) % ph == 1
        out.append(ep(f"n_rsa_d_{p}_{q}_{e}", f"RSA: p = {p}, q = {q}, e = {e}. Find the private key d.",
            M([(f"n = p × q = {n}", 1, None), (f"φ(n) = ({p}-1)({q}-1) = {ph}", 1, None), (f"e × d ≡ 1 (mod {ph})", 2, "gold"),
               (f"{e} × {d} = {e * d} = {(e * d) // ph}×{ph} + 1", 3, "green"), (f"d = {d}", 3, "green")], "RSA key generation"),
            [(f"n = {n}, φ(n) = {ph}", f"First, n is p times q, {n}. Phi of n is p minus one times q minus one, {ph}.", 1),
             ("d = e⁻¹ mod φ(n)", f"d is the inverse of e modulo {ph}: e times d must leave remainder one.", 2)],
            f"d = {d}", "Why must e and φ(n) be coprime?", tags=["rsa", "rsa numerical", "gate cse"],
            think=("d = ?", 2), ans_say=f"d equals {d}. Check: {e} times {d} is {e * d}, which is one more than a multiple of {ph}."))
    return out


def rsa_enc():
    out = []
    for p, q in itertools.combinations(PR[:10], 2):
        n, ph = p * q, (p - 1) * (q - 1)
        e = next((e for e in (3, 5, 7) if math.gcd(e, ph) == 1), None)
        if not e:
            continue
        m = (p + q) % n or 2
        if m < 2 or math.gcd(m, n) != 1:
            m = 2
        c = pow(m, e, n); d = pow(e, -1, ph); assert pow(c, d, n) == m
        out.append(ep(f"n_rsa_enc_{p}_{q}_{e}_{m}", f"RSA: n = {n}, e = {e}. Encrypt m = {m}. Ciphertext?",
            M([(f"c = m^e mod n", 1, "gold"), (f"c = {m}^{e} mod {n}", 1, None), (f"{m}^{e} = {m ** e}", 2, None),
               (f"{m ** e} mod {n} = {c}", 3, "green"), (f"check: {c}^{d} mod {n} = {m}", 3, "dim")], "RSA encryption"),
            [("c = m^e mod n", "Encryption raises the message to the power e, then takes the remainder mod n.", 1),
             (f"{m}^{e} = {m ** e}", f"{m} to the power {e} is {m ** e}.", 2)],
            f"c = {c}", f"With d = {d}, what does decryption give back?", tags=["rsa", "rsa numerical"], think=("c = ?", 2)))
    return out


def dh():
    out = []
    roots = {p: next(g for g in range(2, p) if len({pow(g, k, p) for k in range(1, p)}) == p - 1) for p in PR if p > 7}
    rnd = random.Random(7)
    for p, g in roots.items():
        for _ in range(6):
            a, b = rnd.randint(2, p - 2), rnd.randint(2, p - 2)
            A, B = pow(g, a, p), pow(g, b, p); K1, K2 = pow(B, a, p), pow(A, b, p); assert K1 == K2
            out.append(ep(f"n_dh_{p}_{g}_{a}_{b}", f"Diffie-Hellman: p = {p}, g = {g}. Alice picks {a}, Bob picks {b}. Shared key?",
                {"kind": "story", "actors": {"A": {"label": "Alice", "x": 150, "y": 600, "color": "blue"}, "B": {"label": "Bob", "x": 850, "y": 600, "color": "green"},
                                             "E": {"label": "Eve", "icon": "hacker", "x": 500, "y": 280, "color": "violet"}},
                 "acts": [[{"a": "say", "who": "A", "text": f"secret a = {a}", "dx": 60}, {"a": "say", "who": "B", "text": f"secret b = {b}", "dx": -60}],
                          [{"a": "send", "from": "A", "to": "B", "msg": f"A = {A}", "copy": "E"}, {"a": "send", "from": "A", "to": "B", "msg": f"B = {B}", "back": True, "c": "green", "t0": 0.2}],
                          [{"a": "key", "who": "A", "c": "gold", "label": f"K = {K1}"}, {"a": "key", "who": "B", "c": "gold", "label": f"K = {K2}", "dx": -90}, {"a": "mark", "who": "E", "text": "only sees A, B", "c": "violet"}]]},
                [("Private numbers stay home", f"Alice keeps {a} secret, Bob keeps {b} secret.", 0),
                 (f"A = {g}^{a} mod {p} = {A}, B = {g}^{b} mod {p} = {B}", f"Alice sends {g} to the power {a} mod {p}, which is {A}. Bob sends {g} to the power {b} mod {p}, which is {B}. Eve sees both.", 1),
                 (f"K = B^a mod p = A^b mod p", "Each side raises the other's number to their own secret.", 2)],
                f"K = {K1}", "Which attack breaks plain Diffie-Hellman?", tags=["diffie hellman", "key exchange"], think=("K = ?", 2),
                ans_say=f"The shared key is {K1}. Both get the same number, and Eve never sees it."))
    return out


def modinv():
    out = []; seen = set()
    for m in [7, 11, 13, 17, 19, 23, 26, 29, 31, 37, 40, 41, 43, 47]:
        for a in range(3, m, max(1, m // 6)):
            if math.gcd(a, m) != 1 or (a, m) in seen:
                continue
            seen.add((a, m)); x = pow(a, -1, m); assert a * x % m == 1
            out.append(ep(f"n_inv_{a}_{m}", f"Find the multiplicative inverse of {a} mod {m}.",
                M([(f"{a} × x ≡ 1 (mod {m})", 1, "gold"), (f"try x = {x}: {a} × {x} = {a * x}", 2, None), (f"{a * x} = {a * x // m}×{m} + 1", 2, "green")], "modular inverse"),
                [(f"{a} × x ≡ 1 (mod {m})", f"We need x so that {a} times x leaves remainder one when divided by {m}.", 1)],
                f"{a}⁻¹ mod {m} = {x}", "Does an inverse exist when gcd(a, m) ≠ 1?", tags=["modular arithmetic", "cryptography math"], think=("x = ?", 1)))
    return out


def modexp():
    out = []; rnd = random.Random(11)
    for m in [7, 11, 13, 17, 19, 23, 29, 31, 37, 41]:
        for _ in range(7):
            a, b = rnd.randint(2, 12), rnd.randint(5, 40)
            r = pow(a, b, m); half = pow(a, b // 2, m)
            out.append(ep(f"n_pow_{a}_{b}_{m}", f"Without a calculator: {a}^{b} mod {m} = ?",
                M([(f"square and multiply", 1, "gold"), (f"{a}^{b // 2} mod {m} = {half}", 1, None), (f"{a}^{b} = ({a}^{b // 2})² {'× ' + str(a) if b % 2 else ''}", 2, None),
                   (f"{half}² {'× ' + str(a) + ' ' if b % 2 else ''}mod {m} = {r}", 2, "green")], "fast modular exponentiation"),
                [("Square and multiply", f"Halve the exponent: {a} to the {b // 2} mod {m} is {half}.", 1),
                 ("Square it back up", f"Square that{', multiply by ' + str(a) if b % 2 else ''}, and reduce mod {m}.", 2)],
                f"{a}^{b} mod {m} = {r}", "How many multiplications does square-and-multiply need here?", tags=["modular exponentiation", "rsa"], think=("= ?", 1)))
    return out


def phi():
    out = []
    for n in list(range(12, 170, 2)):
        ph = sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)
        fs = sorted({p for p in range(2, n + 1) if n % p == 0 and all(p % k for k in range(2, int(p ** 0.5) + 1))})
        prod = n
        for p in fs:
            prod = prod // p * (p - 1)
        assert prod == ph
        out.append(ep(f"n_phi_{n}", f"Euler's totient: φ({n}) = ?",
            M([(f"{n} has prime factors {', '.join(map(str, fs))}", 1, None), ("φ(n) = n × Π(1 - 1/p)", 1, "gold"),
               (f"φ({n}) = {n}" + "".join(f" × ({p - 1}/{p})" for p in fs), 2, None), (f"= {ph}", 2, "green")], "Euler's totient"),
            [(f"primes: {', '.join(map(str, fs))}", f"Factor {n}: its prime factors are {', and '.join(map(str, fs))}.", 1),
             ("Remove each prime's multiples", "Multiply n by one minus one over p, for each prime p.", 2)],
            f"φ({n}) = {ph}", "Why is φ(p) = p - 1 for a prime p?", tags=["euler totient", "rsa math"], think=("φ = ?", 1)))
    return out


def caesar():
    words = ["ATTACK", "SECRET", "CIPHER", "HELLO", "GATE", "VIRUS", "ALICE", "ROUTER", "PACKET", "MALWARE", "SERVER", "TOKEN"]
    out = []
    for i, w in enumerate(words):
        for k in (3, 5, 7, 11, 13):
            c = "".join(chr((ord(ch) - 65 + k) % 26 + 65) for ch in w)
            assert "".join(chr((ord(ch) - 65 - k) % 26 + 65) for ch in c) == w
            dec = (i + k) % 2 == 1
            q = f"Caesar cipher, shift {k}: decrypt {c}" if dec else f"Caesar cipher, shift {k}: encrypt {w}"
            out.append(ep(f"n_caesar_{w}_{k}_{'d' if dec else 'e'}", q,
                {"kind": "table", "head": ["plain", "→", "cipher"], "rows": [[a, f"+{k}", b] for a, b in zip(w[:6], c[:6])], "hl": 0},
                [(f"shift each letter {'back ' if dec else ''}by {k}", f"Each letter moves {k} places {'back' if dec else 'forward'} in the alphabet, wrapping from Z to A.", 1)],
                w if dec else c, "How many keys does a Caesar cipher have?", tags=["caesar cipher", "classical cipher"], think=("?", 1),
                ans_say=" ".join(w if dec else c)))
    return out


def key_count():
    out = []
    for n in [4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 20, 24, 25, 30, 32, 40, 45, 50, 60, 64, 75, 80, 100, 120, 150, 200, 250, 300, 500, 1000]:
        s, a = n * (n - 1) // 2, 2 * n
        out.append(ep(f"n_keys_{n}", f"{n} people all talk privately. How many keys: symmetric vs public-key?",
            M([(f"symmetric: one key per pair", 1, None), (f"n(n-1)/2 = {n}×{n - 1}/2 = {s}", 1, "gold"), ("public key: one pair per person", 2, None), (f"2n = {a} keys", 2, "green")], "number of keys"),
            [("Every pair needs a key", f"With symmetric keys every pair shares its own key: n times n minus one over two, that is {s}.", 1),
             ("One key pair each", f"With public key crypto, each person has just a public and a private key: {a}.", 2)],
            f"{s} symmetric vs {a} public-key", "Which scales better for the internet?", tags=["key management", "symmetric vs asymmetric"], think=("?", 1),
            ans_say=f"{s} symmetric keys, versus {a} keys with public key cryptography."))
    return out


def keyspace():
    out = []
    for chars, name in [(10, "digits"), (26, "lowercase letters"), (36, "lowercase letters and digits"), (62, "letters and digits")]:
        for L in [4, 5, 6, 7, 8, 10]:
            n = chars ** L; rate = 10 ** 6; sec = n / rate
            t = f"{sec:.2f} s" if sec < 120 else f"{sec / 60:.0f} min" if sec < 7200 else f"{sec / 3600:.0f} h" if sec < 172800 else f"{sec / 86400:.0f} days" if sec < 3.2e7 * 2 else f"{sec / 3.156e7:.0f} years"
            out.append(ep(f"n_space_{chars}_{L}", f"Password of {L} {name}. How many guesses to try them all?",
                M([(f"{chars} choices per position", 1, None), (f"{chars}^{L} = {n:,}", 1, "gold"), (f"at 1 million guesses/s", 2, None), (f"≈ {t}", 2, "green")], "brute-force keyspace"),
                [(f"{chars}^{L}", f"Each of the {L} positions has {chars} choices, so multiply: {chars} to the power {L}.", 1),
                 ("At a million guesses a second", f"At a million guesses a second, that takes about {t}.", 2)],
                f"{n:,} guesses (≈ {t})", "Longer password or more symbols: which helps more?", tags=["brute force", "password strength"], think=("?", 1),
                ans_say=f"{n:,} guesses, about {t} at a million a second."))
    return out


def build():
    return [*rsa_d(), *rsa_enc(), *dh(), *modinv(), *modexp(), *phi(), *caesar(), *key_count(), *keyspace()]
