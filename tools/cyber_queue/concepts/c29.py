import math
from ..dsl import C, V


def M(lines, title):
    return {"kind": "math", "title": title, "lines": [{"t": t, "at": a, **({"c": c} if c else {})} for t, a, c in lines]}


def items():
    I = []
    a, b, w = 5, 8, "HELLO"; enc = "".join(chr((a * (ord(c) - 65) + b) % 26 + 65) for c in w); ai = pow(a, -1, 26)
    assert "".join(chr(ai * ((ord(c) - 65) - b) % 26 + 65) for c in enc) == w
    I.append(V("cl_affine", f"Affine cipher E(x) = ({a}x + {b}) mod 26. Encrypt {w}.",
        M([("A=0, B=1, …, Z=25", 1, None), (f"H=7 → ({a}×7+{b}) mod 26 = {(a * 7 + b) % 26} → {enc[0]}", 2, "gold"), (f"{w} → {enc}", 3, "green"), (f"decrypt: x = {ai}(y - {b}) mod 26", 3, "blue")], "affine cipher"),
        [(0, "Letters as numbers", "Number the letters: A is 0, B is 1, up to Z, 25."),
         (1, "Multiply and shift", f"An affine cipher multiplies each number by a, adds b, and takes the remainder mod 26. Here a is {a} and b is {b}."),
         (2, "First letter", f"H is 7. {a} times 7 plus {b} is {a * 7 + b}. Mod 26 that's {(a * 7 + b) % 26}, the letter {enc[0]}."),
         (3, "Whole word", f"Doing every letter, {w} becomes {enc}."),
         (3, "Decryption", f"To decrypt, subtract {b}, then multiply by the inverse of {a} mod 26, which is {ai}."),
         (3, "Key rule", "a must share no factor with 26, otherwise two letters map to the same output and decryption fails."),
         (3, "Weak", "There are only 312 keys, so it's easily brute forced, or broken by letter frequencies.")],
        f"{w} → {enc}", "Why can't a be 13?", ["affine cipher", "classical cipher"], ans_say=f"{w} encrypts to " + " ".join(enc) + "."))
    K = [[3, 3], [2, 5]]; p = "HI"; v = [ord(c) - 65 for c in p]; c2 = [(K[0][0] * v[0] + K[0][1] * v[1]) % 26, (K[1][0] * v[0] + K[1][1] * v[1]) % 26]
    det = (K[0][0] * K[1][1] - K[0][1] * K[1][0]) % 26; assert math.gcd(det, 26) == 1
    I.append(V("cl_hill", f"Hill cipher with key [[3,3],[2,5]]: encrypt {p}.",
        M([(f"{p} → ({v[0]}, {v[1]})", 1, None), (f"(3·{v[0]} + 3·{v[1]}) mod 26 = {c2[0]}", 2, None), (f"(2·{v[0]} + 5·{v[1]}) mod 26 = {c2[1]}", 2, None), (f"→ {chr(c2[0] + 65)}{chr(c2[1] + 65)}", 3, "green"), (f"det = {det}, gcd(det, 26) = 1 ✔", 3, "blue")], "Hill cipher"),
        [(0, "Blocks of letters", "The Hill cipher encrypts letters in blocks, using matrix multiplication."),
         (1, "Letters to a vector", f"{p} becomes the numbers {v[0]} and {v[1]}."),
         (2, "Multiply by the key", f"Multiply the key matrix by this vector, mod 26. First row: 3 times {v[0]} plus 3 times {v[1]}, mod 26, gives {c2[0]}."),
         (2, "Second row", f"Second row: 2 times {v[0]} plus 5 times {v[1]}, mod 26, gives {c2[1]}."),
         (3, "Result", f"So {p} encrypts to {chr(c2[0] + 65)}{chr(c2[1] + 65)}."),
         (3, "Invertible key", f"The key's determinant, {det}, must be coprime with 26 so the matrix can be inverted for decryption."),
         (3, "Weakness", "It mixes letters well, but it's linear, so a few known plaintext pairs reveal the key.")],
        f"{p} → {chr(c2[0] + 65)}{chr(c2[1] + 65)}", "Why must the determinant be coprime with 26?", ["hill cipher", "gate cse"], ans_say=f"{p} encrypts to {chr(c2[0] + 65)} {chr(c2[1] + 65)}."))
    msg, rails = "WEAREDISCOVERED", 3
    rows = [[] for _ in range(rails)]; r, d = 0, 1
    for ch in msg:
        rows[r].append(ch)
        if r == 0: d = 1
        elif r == rails - 1: d = -1
        r += d
    rf = "".join("".join(x) for x in rows)
    I.append(V("cl_rail_fence", f"Rail fence cipher, 3 rails: encrypt {msg}.",
        M([("write in a zigzag over 3 rails", 1, None)] + [("".join(x), 2, None) for x in rows] + [(f"read row by row: {rf}", 3, "green")], "rail fence cipher"),
        [(0, "Zigzag", "The rail fence cipher writes the message diagonally, down and up across a number of rails, like a zigzag fence."),
         (1, "Three rails", "With three rails, letters go to row one, two, three, two, one, two, three, and so on."),
         (2, "The rows", "Each row collects every few letters of the message."),
         (3, "Read across", f"Reading the rows one after another gives the ciphertext: {rf}."),
         (3, "Transposition", "No letter is changed, only moved, so it's a transposition cipher."),
         (3, "Weak", "The number of rails is the whole key, so it's quickly broken by trying a few values.")],
        rf, "Is rail fence substitution or transposition?", ["rail fence", "classical cipher"], ans_say=f"The ciphertext is {rf}."))
    keys = math.factorial(26)
    I.append(C("cl_substitution_keyspace", "A substitution cipher has 26! ≈ 4×10²⁶ keys. Why is it still easy to break?", "C:Ciphertext:d:gold:L|F:Frequency count:s:violet:C|P:Plaintext:d:green:R",
        ['mark C "huge keyspace: 26!" c=gold', 'send C F "count letters: most common = E?"', 'send F P "patterns: THE, AND → solved" c=green'],
        [(0, "Huge number of keys", f"A substitution cipher replaces each letter with another, using any arrangement of the alphabet. That's 26 factorial keys, about {keys:.0e}."),
         (0, "Too many to try", "Trying them all is impossible."),
         (1, "But language leaks", "Each plaintext letter always becomes the same ciphertext letter, so letter frequencies survive."),
         (1, "Count", "In English, E is most common, then T, A and O. The most common ciphertext letter is probably E."),
         (2, "Patterns", "Common short words like THE and AND, and double letters, reveal more."),
         (2, "Minutes, not centuries", "With a paragraph of text, it can be solved by hand in minutes."),
         (2, "The lesson", "A big keyspace isn't enough. A cipher must also hide statistical patterns, which is why modern ciphers use diffusion.")],
        "Frequency analysis beats the big keyspace", "Which English letter is most common?", ["frequency analysis", "substitution cipher"]))
    I.append(C("cl_enigma", "Enigma had billions of settings. How was it broken in World War II?", "E:Enigma:s:violet:L|B:Codebreakers:p:green:C|M:Messages:d:gold:R",
        ['mark E "rotors step every key" c=violet', 'send M B "flaws: no letter → itself, guessable phrases"', 'mark B "Bombe machines test settings" c=green'],
        [(0, "A rotor machine", "Enigma scrambled letters through rotating wheels. After every key press, the rotors moved, changing the substitution."),
         (0, "Enormous settings", "With rotor choices, positions and a plugboard, settings ran into the quintillions."),
         (1, "A design flaw", "But Enigma could never encrypt a letter to itself, which helped rule out guesses."),
         (1, "Human habits", "Operators used predictable phrases, like weather reports and greetings, called cribs."),
         (2, "Machines against machines", "Polish mathematicians made early breaks. Then at Bletchley Park, Alan Turing and others built electromechanical Bombes to test settings fast."),
         (2, "Impact", "Reading Enigma traffic is believed to have shortened the war."),
         (2, "Lessons", "Small design flaws and predictable human behaviour can break even huge keyspaces.")],
        "Design flaws + cribs + Bombe machines", "What's a 'crib' in cryptanalysis?", ["enigma", "crypto history"]))
    return I


ITEMS = items() + [
C("cr_pepper", "Salt is stored next to the hash. What is a 'pepper', and where is it kept?", "D:Database:d:blue:L|A:App server:s:violet:C|X:Attacker:h:red:R",
  ['mark D "hash + salt" c=blue', 'mark A "secret pepper (not in DB)" c=gold', 'send D X "stolen DB: can\'t crack without pepper" c=green'],
  [(0, "Salts aren't secret", "A salt is random per user and stored with the hash. It stops precomputed tables, but attackers who steal the database have it."),
   (1, "A pepper is secret", "A pepper is an extra secret value mixed into every password hash, stored outside the database, in the app's configuration or a hardware module."),
   (2, "Database theft alone", "If only the database is stolen, attackers can't even start guessing without the pepper."),
   (2, "Downsides", "If the pepper leaks, it must be rotated, which is tricky because hashes depend on it."),
   (2, "Combine", "Use a slow hash like Argon2, a unique salt per user, and optionally a pepper."),
   (2, "The name", "This is a pepper.")],
  "A pepper (secret kept outside the DB)", "Salt vs pepper: which is secret?", ["pepper", "password hashing"]),
C("cr_nonce_reuse_gcm", "AES-GCM is very secure. What single mistake breaks it completely?", "A:Sender:p:blue:L|E:Eve:h:violet:T|B:Receiver:p:green:R",
  ['send A B "msg 1 (nonce 7)" lock copy=E', 'send A B "msg 2 (nonce 7 again!)" lock copy=E c=red', 'mark E "XOR reveals both + forgeries" c=red'],
  [(0, "A nonce per message", "AES GCM needs a nonce, a number used once, for every message encrypted with the same key."),
   (1, "Reused nonce", "If the same nonce is used twice, both messages are encrypted with the same keystream."),
   (1, "XOR leaks", "Combining the two ciphertexts cancels the keystream, revealing the two messages combined, often enough to recover both."),
   (2, "Forgeries", "Worse, the authentication key can be recovered, letting attackers forge valid messages."),
   (2, "Real bugs", "This has happened in real products, from TLS implementations to devices."),
   (2, "Defences", "Use random 96 bit nonces with care, counters that never repeat, or nonce misuse resistant modes like AES GCM SIV."),
   (2, "The rule", "Never reuse a nonce with the same key.")],
  "Nonce reuse breaks AES-GCM", "What does 'nonce' stand for?", ["aes gcm", "nonce reuse"]),
C("cr_padding_oracle", "An error message that says 'bad padding' let attackers decrypt data. How?", "X:Attacker:h:red:L|S:Server:s:blue:R",
  ['send X S "tweaked ciphertext"', 'send S X "padding error / OK" back c=gold', 'mark X "byte by byte → plaintext" c=red'],
  [(0, "CBC needs padding", "CBC mode encrypts full blocks, so messages are padded to fill the last block, in a checkable format."),
   (1, "Different errors", "Some servers reply differently when padding is wrong, versus when padding is right but the data is invalid."),
   (1, "An oracle", "That difference is a yes or no oracle: was the padding valid?"),
   (2, "Byte by byte", "By changing ciphertext bytes and watching the replies, an attacker can work out the plaintext, one byte at a time, without the key."),
   (2, "Real attacks", "This broke real systems, including web frameworks and older TLS."),
   (2, "Defences", "Use authenticated encryption like AES GCM, check a MAC before decrypting, and return the same error for all failures."),
   (2, "The name", "This is a padding oracle attack.")],
  "A padding oracle attack", "Why check the MAC before decrypting?", ["padding oracle", "cbc"]),
C("cr_length_extension", "Why is hash(secret + message) a bad way to authenticate a message?", "A:App:s:blue:L|X:Attacker:h:red:R",
  ['send A X "msg + SHA256(secret‖msg)"', 'mark X "append data, extend hash" c=red', 'mark A "use HMAC" c=green'],
  [(0, "A homemade MAC", "Some developers authenticate messages by hashing a secret key followed by the message."),
   (1, "How SHA-256 works inside", "Hashes like SHA 256 and SHA 1 process data in blocks, and the output is the internal state after the last block."),
   (1, "Continue from there", "An attacker who sees the hash can continue hashing from that state, appending their own data, without knowing the secret."),
   (2, "A valid forgery", "They produce a valid looking tag for the original message plus extra data, like admin equals true."),
   (2, "Real bugs", "This affected real APIs that used this pattern."),
   (2, "The fix", "Use HMAC, which is designed to prevent this, or SHA 3, which isn't vulnerable."),
   (2, "The name", "This is a length extension attack.")],
  "A length-extension attack (use HMAC)", "Is SHA-3 vulnerable to length extension?", ["length extension", "hmac"]),
C("cr_x509_fields", "What's actually inside a website's certificate?", "C:Certificate:d:violet:C|B:Browser:l:blue:L|S:Website:s:green:R",
  ['mark C "subject, SAN: names" c=violet', 'mark C "public key, issuer, validity" c=gold', 'send B C "check signature + name + dates" c=green'],
  [(0, "A signed document", "A certificate is a small signed data structure, in the X dot 509 format."),
   (1, "Who it's for", "The subject and subject alternative names list the domains it covers, like example dot com and www dot example dot com."),
   (1, "The key", "It contains the site's public key."),
   (2, "Who vouches", "The issuer field names the certificate authority that signed it, and the signature proves it."),
   (2, "When", "Not before and not after dates set its validity."),
   (2, "Usage limits", "Extensions say what it may be used for, like server authentication."),
   (2, "Browser checks", "Browsers check the signature chain, the name, the dates and revocation before trusting it.")],
  "X.509: names, key, issuer, validity, signature", "Which field lists all covered domains?", ["x509", "certificate"]),
C("cr_code_signing", "Windows says 'Verified publisher: Microsoft' before installing. What's being verified?", "D:Developer:p:blue:L|F:Installer:d:gold:C|U:Your PC:l:green:R",
  ['key D c=red label="code-signing key" ; send D F "sign"', 'send F U "verify signature + certificate" c=green', 'mark U "unsigned → warning" c=gold'],
  [(0, "Signed software", "Software publishers sign their programs with a private key, backed by a code signing certificate from a trusted authority."),
   (1, "Two checks", "Before running, your system verifies the signature: the file hasn't changed since signing, and the certificate is valid and belongs to the named publisher."),
   (2, "Unsigned files", "Unsigned or invalid files trigger warnings, like unknown publisher."),
   (2, "Stolen keys", "Attackers who steal a company's signing key can sign malware, so keys are kept in hardware modules."),
   (2, "Timestamps", "Signatures are timestamped, so software stays valid after the certificate expires."),
   (2, "The name", "This is code signing.")],
  "Code signing", "What happens if a signing key is stolen?", ["code signing"]),
C("cr_key_rotation", "Why do security teams change encryption keys regularly, even if nothing leaked?", "K:Old key:d:gold:L|N:New key:d:green:R|D:Data:d:blue:C",
  ['mark K "used for 1 year" c=gold', 'send N D "new data uses new key" c=green', 'mark K "retired, then destroyed" c=grey'],
  [(0, "Keys age", "The more data a key protects, and the longer it's used, the more damage if it leaks."),
   (1, "Rotation", "Rotation means regularly creating a new key, and using it for new data."),
   (1, "Limits exposure", "If an old key leaks, only data from its period is at risk."),
   (2, "Undetected leaks", "It also cuts off attackers who stole a key without anyone noticing."),
   (2, "Re-encrypting", "Old data can be re encrypted with the new key, or old keys kept only for decryption."),
   (2, "Automated", "Key management services rotate keys automatically on a schedule."),
   (2, "The name", "This is key rotation.")],
  "Key rotation", "What's the risk of a key used for 10 years?", ["key rotation", "key management"]),
C("cr_kdf", "One shared secret, but you need separate keys for encryption and authentication. How?", "S:Shared secret:d:gold:C|E:Encryption key:d:blue:L|M:MAC key:d:green:R",
  ['send S E "HKDF(secret, \'enc\')"', 'send S M "HKDF(secret, \'mac\')"', 'mark S "independent keys" c=violet'],
  [(0, "One secret, many uses", "After a key exchange, both sides share one secret. But using the same key for everything is risky."),
   (1, "Derive keys", "A key derivation function turns one secret into several independent keys, using labels like encryption and authentication."),
   (1, "HKDF", "HKDF, based on HMAC, is widely used in TLS 1.3, Signal and WireGuard."),
   (2, "Passwords are different", "For passwords, slow derivation functions like PBKDF2, scrypt and Argon2 are used, to resist guessing."),
   (2, "Independence", "Knowing one derived key reveals nothing about the others."),
   (2, "The name", "This is a key derivation function, KDF.")],
  "Key derivation functions (HKDF)", "Which KDFs are designed for passwords?", ["kdf", "hkdf"]),
C("cr_trusted_timestamp", "How can you prove a document existed on a certain date, and wasn't changed since?", "D:Document:d:blue:L|T:Timestamp authority:s:violet:C|C:Court:s:green:R",
  ['send D T "hash of document"', 'send T D "signed: hash + time" back c=violet', 'send D C "proof of existence" c=green'],
  [(0, "Proving when", "Sometimes you need to prove a contract, invention or code existed at a particular time."),
   (1, "Send a hash", "You send the document's hash to a trusted timestamping authority. The document itself stays private."),
   (1, "Signed time", "The authority signs the hash together with the current time."),
   (2, "Verify later", "Later, anyone can hash the document, and check the signed timestamp matches."),
   (2, "Code signing", "Software signatures use timestamps so they stay valid after certificates expire."),
   (2, "Blockchains", "Publishing a hash in a blockchain is another way to prove existence."),
   (2, "The name", "This is trusted timestamping.")],
  "Trusted timestamping", "Why send only the hash?", ["timestamping", "digital signature"]),
]
