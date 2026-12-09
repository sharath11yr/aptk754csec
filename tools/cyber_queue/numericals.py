"""GATE / placement / certification numericals, explained from zero in 60-90 seconds.
Every number is computed here and asserted, never typed by hand."""
import itertools, math, random
from .common import ep

PR = [p for p in range(3, 60) if all(p % k for k in range(2, int(p ** 0.5) + 1))]
RSA_INTRO = [("Two keys", "First, the idea. RSA gives every person two keys. A public key, which anyone can use to lock a message, and a private key, which only the owner keeps, to unlock it.", 0),
             ("Built from two primes", "Both keys are built from two secret prime numbers, p and q. Multiplying them is easy. Splitting the product back into p and q is extremely hard for big numbers. That is the whole security of RSA.", 0)]


def M(lines, title=None):
    return {"kind": "math", "title": title, "lines": [{"t": t, "at": a, **({"c": c} if c else {})} for t, a, c in lines]}


def rsa_d():
    out = []
    for p, q in itertools.combinations(PR[:14], 2):
        n, ph = p * q, (p - 1) * (q - 1)
        e = next((e for e in (3, 5, 7, 11, 13, 17) if math.gcd(e, ph) == 1 and e < ph), None)
        if not e:
            continue
        d = pow(e, -1, ph); k = (e * d) // ph; assert (e * d) % ph == 1
        out.append(ep(f"n_rsa_d_{p}_{q}_{e}", f"RSA: p = {p}, q = {q}, e = {e}. Find the private key d.",
            M([(f"n = p × q = {p} × {q} = {n}", 1, None), (f"φ(n) = (p-1)(q-1) = {p - 1} × {q - 1} = {ph}", 2, None), (f"public key = (e, n) = ({e}, {n})", 3, "blue"),
               (f"e × d ≡ 1 (mod {ph})", 4, "gold"), (f"{e} × {d} = {e * d} = {k} × {ph} + 1", 5, "green"), (f"private key = (d, n) = ({d}, {n})", 6, "green")], "RSA key generation"),
            RSA_INTRO[:1] + [
             (f"Step 1: n = {n}", f"Step one. Multiply the primes. n equals {p} times {q}, which is {n}. n is part of both keys.", 1),
             (f"Step 2: φ(n) = {ph}", f"Step two. Compute phi of n, Euler's totient. For two primes it is p minus one, times q minus one. That is {p - 1} times {q - 1}, which is {ph}.", 2),
             (f"Step 3: e = {e}", f"Step three. The public exponent e is given: {e}. It must share no factor with {ph}, otherwise no private key would exist. So the public key is {e} and {n}.", 3),
             ("Step 4: e × d leaves remainder 1", f"Step four. The private key d is the number that undoes e. That means e times d, divided by {ph}, must leave remainder one.", 4),
             (f"Try d = {d}", f"Try d equals {d}. {e} times {d} is {e * d}. And {e * d} is {k} times {ph}, plus one. Remainder one. It works.", 5)],
            f"d = {d}", "Why must e and φ(n) share no common factor?", tags=["rsa", "rsa numerical", "gate cse"],
            ans_say=f"The private key d is {d}. This is RSA key generation."))
    return out


def rsa_enc():
    out = []
    for p, q in itertools.combinations(PR[:12], 2):
        n, ph = p * q, (p - 1) * (q - 1)
        e = next((e for e in (3, 5, 7) if math.gcd(e, ph) == 1), None)
        if not e:
            continue
        m = (p + q) % n
        if m < 2 or math.gcd(m, n) != 1:
            m = 2
        c = pow(m, e, n); d = pow(e, -1, ph); assert pow(c, d, n) == m
        out.append(ep(f"n_rsa_enc_{p}_{q}_{e}_{m}", f"RSA: n = {n}, e = {e}. Encrypt m = {m}. Ciphertext?",
            M([("c = m^e mod n", 1, "gold"), (f"c = {m}^{e} mod {n}", 2, None), (f"{m}^{e} = {m ** e}", 3, None), (f"{m ** e} = {m ** e // n} × {n} + {c}", 4, None),
               (f"c = {c}", 4, "green"), (f"decrypt: {c}^{d} mod {n} = {m}", 5, "blue")], "RSA encryption"),
            RSA_INTRO[:1] + [
             ("The public key: e and n", f"Here the public key is e equals {e} and n equals {n}. Anyone can use it to lock a message for the owner.", 0),
             ("Messages become numbers", f"In RSA, a message is first turned into a number smaller than n. Our message is m equals {m}.", 1),
             ("The rule: c = m^e mod n", "The encryption rule: raise m to the power e, then keep only the remainder after dividing by n. That remainder is the ciphertext c.", 1),
             (f"{m}^{e} = {m ** e}", f"So we compute {m} to the power {e}. That is {m ** e}.", 3),
             (f"Remainder after ÷ {n}", f"Now divide {m ** e} by {n}. {n} goes in {m ** e // n} times, and {c} is left over. So c equals {c}.", 4),
             ("Only the private key undoes it", f"To read it, the owner uses the private key d equals {d}: {c} to the power {d}, mod {n}, gives back {m}. Without d, the number {c} reveals nothing.", 5)],
            f"c = {c}", f"Encrypt m = {m + 1 if math.gcd(m + 1, n) == 1 else m + 2} with the same key. What do you get?", tags=["rsa", "rsa numerical"],
            ans_say=f"The ciphertext is {c}. This is RSA encryption."))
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
                 "acts": [[{"a": "link", "from": "A", "to": "B", "dash": True, "label": f"public: p = {p}, g = {g}"}],
                          [{"a": "say", "who": "A", "text": f"secret a = {a}", "dx": 60}, {"a": "say", "who": "B", "text": f"secret b = {b}", "dx": -60}],
                          [{"a": "send", "from": "A", "to": "B", "msg": f"A = {A}", "copy": "E"}],
                          [{"a": "send", "from": "A", "to": "B", "msg": f"B = {B}", "back": True, "c": "green", "copy": "E"}],
                          [{"a": "key", "who": "A", "c": "gold", "label": f"K = {K1}"}, {"a": "key", "who": "B", "c": "gold", "label": f"K = {K2}", "dx": -90}, {"a": "mark", "who": "E", "text": "sees only A, B", "c": "violet"}]]},
                [("The problem", "Alice and Bob want a shared secret key, but every message between them can be read by Eve. How can they agree on a secret in public?", 0),
                 (f"Public numbers: p = {p}, g = {g}", f"First they agree, openly, on a prime p equals {p} and a base g equals {g}.", 0),
                 ("Each keeps a secret", f"Now each picks a private number and never sends it. Alice picks {a}. Bob picks {b}.", 1),
                 (f"A = {g}^{a} mod {p} = {A}", f"Alice computes g to the power of her secret, mod p. {g} to the {a}, mod {p}, is {A}. She sends {A} to Bob. Eve sees it.", 2),
                 (f"B = {g}^{b} mod {p} = {B}", f"Bob does the same with his secret. {g} to the {b}, mod {p}, is {B}. He sends {B}. Eve sees that too.", 3),
                 ("Mix with your own secret", f"Now each raises the number they received to their own secret, mod {p}.", 4),
                 (f"Both get {K1}", f"Both land on {K1}, because both equal g to the power a times b. Eve has only {A} and {B}, and undoing the power is very hard for large primes.", 4)],
                f"K = {K1}", "Can Eve still attack by sitting in the middle?", tags=["diffie hellman", "key exchange"],
                ans_say=f"The shared key is {K1}. This is the Diffie-Hellman key exchange."))
    return out


def modinv():
    out = []; seen = set()
    for m in [7, 11, 13, 17, 19, 23, 26, 29, 31, 37, 40, 41, 43, 47]:
        for a in range(3, m, max(1, m // 4)):
            if math.gcd(a, m) != 1 or (a, m) in seen:
                continue
            seen.add((a, m)); x = pow(a, -1, m); assert a * x % m == 1
            tries = [(t, a * t % m) for t in range(1, x + 1)][-4:]
            out.append(ep(f"n_inv_{a}_{m}", f"Find the multiplicative inverse of {a} mod {m}.",
                M([(f"{a} × x ≡ 1 (mod {m})", 1, "gold")] + [(f"x = {t}: {a}×{t} = {a * t} → remainder {r}", 3, "green" if r == 1 else None) for t, r in tries] + [(f"{a}⁻¹ mod {m} = {x}", 4, "green")], "modular inverse"),
                [("Clock arithmetic", f"First, what does mod mean? Think of a clock with {m} hours. After {m - 1}, you wrap back to zero. A number mod {m} is just its remainder after dividing by {m}.", 0),
                 ("What is an inverse?", f"In normal maths, the inverse of {a} is one over {a}, because {a} times that is one. On a clock there are no fractions, so we look for a whole number x where {a} times x lands exactly on one.", 1),
                 ("It must exist", f"This only works when {a} and {m} share no common factor. Here they don't, so an inverse exists.", 1),
                 ("Try values of x", f"Let's try x values and look at the remainder after dividing by {m}.", 2),
                 (f"x = {x}", f"At x equals {x}: {a} times {x} is {a * x}. {a * x} divided by {m} is {a * x // m}, remainder one. Found it.", 3),
                 ("Why it matters", "This is exactly how RSA finds the private key from the public key. For big numbers, computers use the extended Euclidean algorithm instead of trying one by one.", 4)],
                f"{a}⁻¹ mod {m} = {x}", "Does 4 have an inverse mod 8?", tags=["modular arithmetic", "cryptography math"],
                ans_say=f"The inverse is {x}. This is the modular multiplicative inverse."))
    return out


def modexp():
    out = []; rnd = random.Random(11)
    for m in [7, 11, 13, 17, 19, 23, 29, 31, 37, 41]:
        for _ in range(7):
            a, b = rnd.randint(2, 12), rnd.randint(9, 40)
            bits = bin(b)[2:]; r = pow(a, b, m)
            sq = [(1 << k, pow(a, 1 << k, m)) for k in range(len(bits))]
            used = [(e, v) for e, v in sq if b & e]
            prod = 1
            for _, v in used:
                prod = prod * v % m
            assert prod == r
            out.append(ep(f"n_pow_{a}_{b}_{m}", f"Without a calculator: {a}^{b} mod {m} = ?",
                M([(f"{b} = " + " + ".join(str(e) for e, _ in used), 1, "gold")] + [(f"{a}^{e} ≡ {v}", 2, None) for e, v in sq[-4:]] +
                  [(" × ".join(str(v) for _, v in used) + f" mod {m} = {r}", 3, "green")], "square and multiply"),
                [("Too big to compute", f"{a} to the power {b} is a huge number. RSA uses powers with hundreds of digits, so nobody computes them directly.", 0),
                 ("Trick 1: reduce as you go", f"Trick one. In mod {m} we only care about remainders, so after every multiplication we can reduce mod {m}. The numbers stay small.", 1),
                 (f"Trick 2: {b} in binary", f"Trick two. Write the exponent as a sum of powers of two. {b} is " + " plus ".join(str(e) for e, _ in used) + ".", 1),
                 ("Square, square, square", f"Now keep squaring: {a} to the 1, to the 2, to the 4, to the 8, each time reducing mod {m}. Each square needs just one multiplication.", 2),
                 ("Multiply the needed ones", "Multiply only the squares whose powers appear in the binary sum, reducing mod " + str(m) + " each time.", 3),
                 (f"= {r}", f"The result is {r}. A handful of small multiplications instead of a {len(str(a ** b))} digit number.", 3)],
                f"{a}^{b} mod {m} = {r}", f"How many squarings for an exponent of {2 ** len(bits)}?", tags=["modular exponentiation", "rsa"],
                ans_say=f"The answer is {r}. This method is called square and multiply, or fast modular exponentiation."))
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
        co = [k for k in range(1, n + 1) if math.gcd(k, n) == 1][:6]
        out.append(ep(f"n_phi_{n}", f"Euler's totient: φ({n}) = ?",
            M([("φ(n) = how many of 1…n share no factor with n", 1, None), (f"e.g. {', '.join(map(str, co))}, …", 1, "blue"), (f"{n} = " + " × ".join(f"{p}^{e}" if (e := next(k for k in range(1, 8) if n % (p ** (k + 1)))) > 1 else str(p) for p in fs), 2, None),
               ("φ(n) = n × Π(1 - 1/p)", 3, "gold"), (f"φ({n}) = {n}" + "".join(f" × {p - 1}/{p}" for p in fs), 4, None), (f"= {ph}", 4, "green")], "Euler's totient"),
            [("What φ counts", f"Euler's totient, phi of n, counts how many numbers from 1 to n share no common factor with n except one. They are called coprime to n.", 0),
             ("Examples", f"For {n}, numbers like " + ", ".join(map(str, co[:4])) + " are coprime. Any even number is not, because it shares the factor two.", 1),
             ("Step 1: prime factors", f"Counting one by one is slow. Instead, find the prime factors of {n}: " + " and ".join(map(str, fs)) + ".", 2),
             ("Step 2: remove multiples", "Each prime p removes one in every p numbers. So we keep the fraction one minus one over p, for every prime factor.", 3),
             (f"= {ph}", f"{n}" + "".join(f" times {p - 1} over {p}" for p in fs) + f" gives {ph}.", 4),
             ("Why security cares", "RSA needs phi of n to build its keys. Knowing the primes makes phi easy. Without them, it is practically impossible for huge n.", 4)],
            f"φ({n}) = {ph}", "What is φ of a prime p?", tags=["euler totient", "rsa math"],
            ans_say=f"phi of {n} is {ph}. This is Euler's totient function."))
    return out


def caesar():
    words = ["ATTACK", "SECRET", "CIPHER", "HELLO", "VIRUS", "ROUTER", "PACKET", "MALWARE", "SERVER", "TOKEN"]
    out = []
    for i, w in enumerate(words):
        for k in (3, 7, 13):
            c = "".join(chr((ord(ch) - 65 + k) % 26 + 65) for ch in w)
            assert "".join(chr((ord(ch) - 65 - k) % 26 + 65) for ch in c) == w
            dec = (i + k) % 2 == 1; src, dst = (c, w) if dec else (w, c)
            out.append(ep(f"n_caesar_{w}_{k}_{'d' if dec else 'e'}", f"Caesar cipher, shift {k}: {'decrypt' if dec else 'encrypt'} {src}",
                {"kind": "table", "head": ["in", "shift", "out"], "rows": [[x, f"{'-' if dec else '+'}{k}", y] for x, y in zip(src[:6], dst[:6])], "hl": 0, "hl_at": 2},
                [("The oldest cipher", "Julius Caesar hid his messages by moving every letter a fixed number of places in the alphabet.", 0),
                 ("The key is the shift", f"The key is that number. Here it is {k}. To {'decrypt' if dec else 'encrypt'}, move each letter {k} places {'back' if dec else 'forward'}.", 1),
                 ("Wrap around", "When you pass Z, you wrap around to A again, like a circle.", 1),
                 (f"{src[0]} → {dst[0]}", f"So {src[0]} becomes {dst[0]}, {src[1]} becomes {dst[1]}, and so on, letter by letter.", 2),
                 ("Easy to break", "It is easy to break. There are only 25 useful shifts, so an attacker simply tries them all. That is a brute force attack.", 2),
                 ("Substitution", "Each letter is replaced by another letter, so this is a substitution cipher. Modern ciphers like AES mix and substitute bits many times over, with keys too large to try.", 2),
                 ("Letter frequency", "Or they count letters: E is the most common letter in English, so the most common cipher letter is probably E.", 2)],
                dst, "How many keys does a Caesar cipher really have?", tags=["caesar cipher", "classical cipher"],
                ans_say=" ".join(dst) + ". This is the Caesar cipher, a substitution cipher."))
    return out


def key_count():
    out = []
    for n in [4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 75, 100, 150, 200, 500, 1000]:
        s, a = n * (n - 1) // 2, 2 * n
        out.append(ep(f"n_keys_{n}", f"{n} people all talk privately. How many keys: symmetric vs public-key?",
            M([("symmetric: one shared key per pair", 1, None), ("pairs = n(n-1)/2", 2, "gold"), (f"{n}×{n - 1}/2 = {s}", 3, "green"), ("public key: one pair per person", 4, None), (f"2 × {n} = {a}", 4, "green")], "number of keys"),
            [("Symmetric: one key per pair", "With symmetric encryption, two people share one secret key. If you talk to three people privately, you need three different keys.", 0),
             ("Count the pairs", f"So we count pairs. Each of the {n} people pairs with {n - 1} others: {n} times {n - 1}. But that counts every pair twice, so divide by two.", 2),
             (f"= {s} keys", f"{n} times {n - 1}, over two, is {s} keys to create and keep secret.", 3),
             ("Public key: one pair each", "With public key cryptography, each person has just one key pair: a public key everyone can see, and a private key.", 4),
             (f"= {a} keys", f"That is two times {n}, only {a} keys. Anyone can message anyone using their public key.", 4),
             ("Real life uses both", "In practice, public keys are used to share a fast symmetric key, which then encrypts the data.", 4)],
            f"{s} symmetric vs {a} public-key", "Why don't we use public-key crypto for all the data?", tags=["key management", "symmetric vs asymmetric"],
            ans_say=f"{s} symmetric keys, versus {a} with public key cryptography. This is the key distribution problem."))
    return out


def keyspace():
    out = []
    for chars, name in [(10, "digits"), (26, "lowercase letters"), (36, "lowercase letters and digits"), (62, "letters and digits")]:
        for L in [4, 6, 8, 10]:
            n = chars ** L; sec = n / 1e9
            t = f"{sec * 1000:.1f} ms" if sec < 1 else f"{sec:.0f} s" if sec < 120 else f"{sec / 60:.0f} min" if sec < 7200 else f"{sec / 3600:.0f} hours" if sec < 172800 else f"{sec / 86400:.0f} days" if sec < 6.3e7 else f"{sec / 3.156e7:,.0f} years"
            out.append(ep(f"n_space_{chars}_{L}", f"Password of {L} {name}. How many guesses to try them all?",
                M([(f"{chars} choices per position", 1, None), (f"{L} positions", 1, None), (f"{chars}^{L} = {n:,}", 2, "gold"), ("at 1 billion guesses/s", 3, None), (f"≈ {t}", 3, "green")], "brute-force keyspace"),
                [("Brute force", "A brute force attack tries every possible password until one works. How long that takes depends on how many passwords exist.", 0),
                 (f"{chars} choices each", f"Each position can be any of {chars} {name}.", 1),
                 ("Multiply per position", f"With {L} positions, multiply {chars} by itself {L} times. That is {chars} to the power {L}.", 2),
                 (f"= {n:,}", f"{chars} to the {L} is {n:,} possible passwords.", 2),
                 ("Fast attackers", f"A strong graphics card can test about a billion fast hashes a second. At that speed, trying them all takes about {t}.", 3),
                 ("Slow hashes help", "Good websites store passwords with deliberately slow hashes, so each guess costs the attacker much more time.", 3),
                 ("Length wins", "Adding length grows the count much faster than adding symbols. Use long passphrases, and sites should use slow hashes like bcrypt.", 3)],
                f"{n:,} guesses (≈ {t})", "8 characters or 12: how much stronger is 12?", tags=["brute force", "password strength"],
                ans_say=f"{n:,} guesses, about {t}. This is the keyspace of the password."))
    return out


def entropy():
    out = []
    for chars, name in [(10, "digits only"), (26, "lowercase letters"), (52, "upper and lowercase letters"), (62, "letters and digits"), (94, "all keyboard symbols")]:
        for L in [6, 8, 10, 12]:
            per = math.log2(chars); bits = per * L
            out.append(ep(f"n_entropy_{chars}_{L}", f"Password entropy: {L} characters from {name}. How many bits?",
                M([(f"choices per character = {chars}", 1, None), (f"bits per character = log₂({chars}) ≈ {per:.2f}", 2, "gold"), (f"total = {L} × {per:.2f}", 3, None), (f"≈ {bits:.1f} bits", 3, "green"), (f"2^{bits:.0f} ≈ {2 ** bits:.2e} guesses", 4, "blue")], "password entropy"),
                [("Measuring strength", "Security people measure password strength in bits of entropy: how many yes or no questions an attacker would need to guess it.", 0),
                 ("One bit doubles the work", "Every extra bit doubles the number of possible passwords, so doubles the attacker's work.", 0),
                 (f"{chars} choices", f"Each character here can be any of {chars} {name}.", 1),
                 ("Bits per character", f"The bits per character is log base two of {chars}, about {per:.2f}. That's how many times you must halve {chars} choices to reach one.", 2),
                 ("Multiply by length", f"For {L} characters, multiply: {L} times {per:.2f} is about {bits:.1f} bits.", 3),
                 ("What that means", f"That's about 2 to the {bits:.0f} possible passwords. Experts suggest at least 70 to 80 bits for important accounts.", 4),
                 ("Length beats symbols", "Notice: adding characters adds bits faster than adding symbol types. Long passphrases win.", 4)],
                f"≈ {bits:.1f} bits of entropy", "How many bits for a 4-word random passphrase from 7,776 words?", tags=["password entropy", "password strength"],
                ans_say=f"About {bits:.0f} bits. This is password entropy."))
    return out


def build():
    return [*rsa_d(), *rsa_enc(), *dh(), *modinv(), *modexp(), *phi(), *caesar(), *key_count(), *keyspace(), *entropy()]
