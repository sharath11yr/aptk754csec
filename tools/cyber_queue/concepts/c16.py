"""GATE-level cryptography maths, with every number computed and asserted here."""
import math
from ..dsl import V, C


def M(lines, title):
    return {"kind": "math", "title": title, "lines": [{"t": t, "at": a, **({"c": c} if c else {})} for t, a, c in lines]}


def euclid_steps(a, b):
    out = []
    while b:
        out.append((a, b, a // b, a % b)); a, b = b, a % b
    return out, a


def items():
    I = []
    a, b = 252, 105; st, g = euclid_steps(a, b); assert g == math.gcd(a, b)
    I.append(V("m_gcd_euclid", f"GCD of {a} and {b}, without factoring. How?",
        M([(f"{x} = {q}×{y} + {r}", i + 1 if i < 3 else 3, "green" if r == 0 else None) for i, (x, y, q, r) in enumerate(st)] + [(f"gcd = {g}", 3, "green")], "Euclid's algorithm"),
        [(0, "What GCD means", "The greatest common divisor is the largest number that divides both numbers exactly."),
         (0, "Factoring is slow", "For huge numbers, factoring them first is far too slow. Euclid found a shortcut over 2,000 years ago."),
         (1, "Divide, keep the remainder", f"Divide the bigger by the smaller. {a} divided by {b} is {st[0][2]}, remainder {st[0][3]}."),
         (2, "Repeat", f"Now repeat with {b} and the remainder {st[0][3]}: the GCD hasn't changed, because any common divisor divides the remainder too."),
         (3, "Stop at zero", f"When the remainder hits zero, the last non zero remainder is the answer: {g}."),
         (3, "Why cryptography cares", "RSA uses it to check that e and phi share no factor, and its extended version finds the private key.")],
        f"gcd({a}, {b}) = {g}", "Find gcd(48, 18) the same way.", ["gcd", "euclidean algorithm", "gate cse"], ans_say=f"The GCD is {g}. This is Euclid's algorithm."))
    e, ph = 7, 40; d = pow(e, -1, ph); assert e * d % ph == 1
    I.append(V("m_ext_euclid", f"Extended Euclid: find x with {e}·x ≡ 1 (mod {ph}).",
        M([(f"{ph} = 5×{e} + 5", 1, None), (f"{e} = 1×5 + 2", 1, None), ("5 = 2×2 + 1", 1, None), ("1 = 5 - 2×2 = 3×5 - 2×7", 2, None),
           (f"= 3×({ph} - 5×7) - 2×7 = 3×{ph} - 17×7", 2, None), (f"x ≡ -17 ≡ {d} (mod {ph})", 3, "green")], "extended Euclidean algorithm"),
        [(0, "The goal", f"We need the inverse of {e} modulo {ph}: a number x so that {e} times x leaves remainder one. That's how RSA finds d."),
         (1, "Run Euclid forwards", f"First run normal Euclid on {ph} and {e}, writing each division down, until the remainder is one."),
         (2, "Then work backwards", "Then substitute back up the chain, writing one as a combination of the original two numbers."),
         (2, "A combination", f"We get: one equals 3 times {ph}, minus 17 times {e}."),
         (3, "Read the inverse", f"So minus 17 is an inverse of {e}. Adding {ph} makes it positive: {d}."),
         (3, "Check", f"{e} times {d} is {e * d}, which is one more than {e * d // ph} times {ph}. Correct."),
         (3, "Fast for huge numbers", "This works in a few steps even for numbers with hundreds of digits.")],
        f"x = {d}", "Find the inverse of 3 mod 11.", ["extended euclidean algorithm", "modular inverse"], ans_say=f"x is {d}. This is the extended Euclidean algorithm."))
    p, a2 = 13, 5; r = pow(a2, p - 1, p); assert r == 1; big = pow(a2, 100, p)
    I.append(V("m_fermat", f"Fermat's little theorem: what is {a2}^100 mod {p}, in your head?",
        M([(f"a^(p-1) ≡ 1 (mod p), p prime", 1, "gold"), (f"{a2}^12 ≡ 1 (mod {p})", 2, None), ("100 = 8×12 + 4", 2, None), (f"{a2}^100 ≡ {a2}^4 = {a2 ** 4} ≡ {big}", 3, "green")], "Fermat's little theorem"),
        [(0, "A rule for primes", "Fermat's little theorem says: if p is prime and a isn't a multiple of p, then a to the power p minus one leaves remainder one when divided by p."),
         (1, "Here", f"With p equals {p}, {a2} to the power 12 is congruent to one, mod {p}."),
         (2, "Shrink the exponent", f"So powers repeat every 12. Write 100 as 8 times 12, plus 4."),
         (2, "Throw away the cycles", f"The 8 full cycles each give one, so only {a2} to the power 4 is left."),
         (3, "Finish", f"{a2} to the 4 is {a2 ** 4}, and {a2 ** 4} mod {p} is {big}."),
         (3, "Uses", "It's the basis of fast primality tests, and of why RSA decryption works.")],
        f"{a2}^100 mod {p} = {big}", f"What is 3^12 mod 13?", ["fermat little theorem", "gate cse"], ans_say=f"The answer is {big}. This uses Fermat's little theorem."))
    n, a3 = 10, 3; phn = 4; assert pow(a3, phn, n) == 1; r3 = pow(a3, 22, n)
    I.append(V("m_euler_theorem", f"Euler's theorem: {a3}^22 mod {n} = ?",
        M([(f"φ({n}) = {phn}", 1, None), (f"gcd({a3}, {n}) = 1 → {a3}^{phn} ≡ 1", 2, "gold"), (f"22 = 5×{phn} + 2", 2, None), (f"{a3}^22 ≡ {a3}^2 = {a3 ** 2} ≡ {r3}", 3, "green")], "Euler's theorem"),
        [(0, "Fermat, generalised", "Euler's theorem works for any modulus n, not just primes: if a and n share no factor, a to the power phi of n is congruent to one."),
         (1, "phi of 10", f"Phi of {n} counts numbers below {n} sharing no factor with it: 1, 3, 7 and 9. So phi is {phn}."),
         (2, "Cycle of 4", f"So {a3} to the {phn} is one, mod {n}, and powers repeat every {phn}."),
         (2, "Reduce the exponent", f"22 is 5 times {phn}, plus 2. Only {a3} squared is left."),
         (3, "Answer", f"{a3} squared is 9. So the answer is {r3}."),
         (3, "Why RSA works", "This is exactly why RSA decryption returns the original message: e times d is one more than a multiple of phi of n.")],
        f"{a3}^22 mod {n} = {r3}", "Why must gcd(a, n) = 1?", ["euler theorem", "rsa math"], ans_say=f"The answer is {r3}. This is Euler's theorem."))
    m1, m2, r1, r2 = 3, 5, 2, 3; x = next(v for v in range(15) if v % 3 == 2 and v % 5 == 3)
    I.append(V("m_crt", f"Find x: x ≡ {r1} (mod {m1}) and x ≡ {r2} (mod {m2}).",
        M([(f"x ≡ {r1} (mod {m1}): 2, 5, 8, 11, 14", 1, None), (f"x ≡ {r2} (mod {m2}): 3, 8, 13", 2, None), (f"common: x = {x} (mod {m1 * m2})", 3, "green")], "Chinese remainder theorem"),
        [(0, "Two clues", f"We want a number that leaves remainder {r1} when divided by {m1}, and remainder {r2} when divided by {m2}."),
         (1, "List the first", f"Numbers with remainder {r1} mod {m1}: 2, 5, 8, 11, 14."),
         (2, "List the second", f"Numbers with remainder {r2} mod {m2}: 3, 8, 13."),
         (3, "The match", f"The common one is {x}. And because {m1} and {m2} share no factor, it's the only answer below {m1 * m2}."),
         (3, "The theorem", "The Chinese remainder theorem guarantees exactly one solution modulo the product, when the moduli are coprime."),
         (3, "In RSA", "RSA uses it to decrypt about four times faster, working mod p and mod q separately, then combining.")],
        f"x = {x} (mod {m1 * m2})", "Solve x ≡ 1 (mod 2), x ≡ 2 (mod 3).", ["chinese remainder theorem", "gate cse"], ans_say=f"x is {x}, modulo {m1 * m2}. This is the Chinese remainder theorem."))
    p5, g5 = 7, 3; pw = [pow(g5, k, p5) for k in range(1, p5)]; assert sorted(pw) == list(range(1, p5))
    I.append(V("m_primitive_root", f"Is {g5} a primitive root modulo {p5}?",
        M([(f"{g5}^1..{g5}^6 mod {p5}:", 1, None), (", ".join(map(str, pw)), 2, "gold"), (f"all of 1..{p5 - 1} appear → yes", 3, "green")], "primitive roots"),
        [(0, "Generators", f"A primitive root modulo a prime p is a number whose powers produce every value from 1 to p minus 1."),
         (1, "Compute the powers", f"Let's compute {g5} to the 1, 2, 3, up to 6, each mod {p5}."),
         (2, "The list", "We get " + ", ".join(map(str, pw)) + "."),
         (3, "Every value appears", f"Every number from 1 to 6 appears exactly once. So {g5} is a primitive root of {p5}."),
         (3, "Not every number", f"2 is not: its powers mod {p5} are only 2, 4 and 1."),
         (3, "Why it matters", "Diffie Hellman uses a primitive root as its base g, so shared keys can take any value, which keeps them hard to guess.")],
        f"Yes: {g5} is a primitive root mod {p5}", f"Is 2 a primitive root mod 5?", ["primitive root", "diffie hellman"], ans_say=f"Yes. {g5} is a primitive root modulo {p5}."))
    p6, g6, y6 = 11, 2, 9; xs = next(k for k in range(1, 11) if pow(g6, k, p6) == y6)
    I.append(V("m_discrete_log", f"Find x: {g6}^x ≡ {y6} (mod {p6}). Why is this hard for big numbers?",
        M([(f"{g6}^1..: " + ", ".join(str(pow(g6, k, p6)) for k in range(1, 11)), 1, None), (f"{g6}^{xs} ≡ {y6} → x = {xs}", 2, "green"), ("big p: ~2^(n/2)+ steps", 3, "red")], "discrete logarithm"),
        [(0, "The forward way is easy", f"Computing {g6} to some power mod {p6} is fast, even for huge numbers, using square and multiply."),
         (0, "The reverse question", f"But given the result, {y6}, finding the exponent x is the discrete logarithm problem."),
         (1, "Small numbers: just try", f"For tiny numbers we can list the powers: " + ", ".join(str(pow(g6, k, p6)) for k in range(1, 11)) + "."),
         (2, "Found", f"{y6} appears at power {xs}. So x is {xs}."),
         (3, "Huge numbers", "With a 2048 bit prime, there are more possibilities than atoms in the universe, and no fast method is known."),
         (3, "Security rests on it", "Diffie Hellman, ElGamal and DSA all rely on this being hard. Quantum computers running Shor's algorithm would break it.")],
        f"x = {xs}", "Which key exchange relies on discrete logs?", ["discrete logarithm", "gate cse"], ans_say=f"x is {xs}. This is the discrete logarithm problem."))
    p7, q7, e7 = 5, 11, 3; n7, ph7 = 55, 40; d7 = pow(e7, -1, ph7); m7 = 9; s7 = pow(m7, d7, n7); assert pow(s7, e7, n7) == m7
    I.append(V("m_rsa_signature", f"RSA signature: n = {n7}, e = {e7}, d = {d7}. Sign the hash h = {m7}.",
        M([(f"signature s = h^d mod n", 1, "gold"), (f"s = {m7}^{d7} mod {n7} = {s7}", 2, "green"), (f"verify: s^e = {s7}^{e7} mod {n7} = {m7} ✔", 3, "blue")], "RSA digital signature"),
        [(0, "Encryption reversed", "To encrypt for someone, you use their public key. To sign, you use your own private key."),
         (1, "Sign", f"The signer raises the message hash to the private exponent d, mod n. {m7} to the {d7}, mod {n7}."),
         (2, "The signature", f"That gives s equals {s7}."),
         (3, "Anyone verifies", f"Anyone can verify with the public key: {s7} to the power {e7}, mod {n7}, gives back {m7}, the hash."),
         (3, "Matches", "If it matches the hash of the received message, the signature is valid: it came from the private key holder, unchanged."),
         (3, "Real systems", "Real signatures hash the message first, and use padding schemes like PSS for safety.")],
        f"s = {s7}", "Which key verifies an RSA signature?", ["rsa signature", "digital signature"], ans_say=f"The signature is {s7}. This is an RSA digital signature."))
    p8, g8, x8, k8, m8 = 23, 5, 6, 3, 10; y8 = pow(g8, x8, p8); c1 = pow(g8, k8, p8); c2 = m8 * pow(y8, k8, p8) % p8
    s8 = pow(c1, x8, p8); back = c2 * pow(s8, -1, p8) % p8; assert back == m8
    I.append(V("m_elgamal", f"ElGamal: p = {p8}, g = {g8}, private x = {x8}. Encrypt m = {m8} with k = {k8}.",
        M([(f"public y = g^x = {g8}^{x8} mod {p8} = {y8}", 1, None), (f"c1 = g^k = {g8}^{k8} mod {p8} = {c1}", 2, None), (f"c2 = m·y^k = {m8}·{y8}^{k8} mod {p8} = {c2}", 2, "gold"),
           (f"decrypt: c2 / c1^x = {back}", 3, "green")], "ElGamal encryption"),
        [(0, "Diffie-Hellman as encryption", "ElGamal turns the Diffie Hellman idea into public key encryption."),
         (1, "Public key", f"The receiver's private key is x equals {x8}. Their public key is g to the x, mod p: {y8}."),
         (2, "Random k", f"To encrypt, the sender picks a random k, here {k8}, and sends two numbers."),
         (2, "Two parts", f"c one is g to the k: {c1}. c two is the message times y to the k: {c2}."),
         (3, "Decrypt", f"The receiver computes c one to the power x, which equals y to the k, divides c two by it, and gets back {m8}."),
         (3, "Fresh k every time", "Using a new random k for each message means the same message encrypts differently every time. Reusing k leaks messages.")],
        f"(c1, c2) = ({c1}, {c2})", "What happens if k is reused?", ["elgamal", "public key"], ans_say=f"The ciphertext is {c1} and {c2}. This is ElGamal encryption."))
    I.append(V("m_rsa_correctness", "Why does RSA decryption give back exactly the original message?",
        M([("c = m^e mod n", 1, None), ("c^d = m^(ed) mod n", 2, None), ("ed = 1 + k·φ(n)", 2, "gold"), ("m^(1+kφ) = m·(m^φ)^k ≡ m·1^k = m", 3, "green")], "why RSA works"),
        [(0, "Lock and unlock", "RSA encrypts by raising m to the power e mod n, and decrypts by raising the result to the power d."),
         (1, "Combine", "So decryption computes m to the power e times d."),
         (2, "How d was chosen", "d was chosen so that e times d equals one plus some multiple of phi of n."),
         (2, "Split the power", "So m to the e d equals m, times m to the phi, raised to some power k."),
         (3, "Euler's theorem", "By Euler's theorem, m to the phi of n is one, mod n."),
         (3, "Only m survives", "One to any power is one, so all that's left is m itself. The message comes back exactly."),
         (3, "Exam favourite", "This proof, using Euler's theorem, is a classic GATE and university question.")],
        "Because e·d ≡ 1 (mod φ(n)) and Euler's theorem", "Which theorem makes m^φ(n) ≡ 1?", ["rsa", "euler theorem"],
        ans_say="Because e times d is one more than a multiple of phi of n, and Euler's theorem cancels the rest."))
    return I


ITEMS = items()
