"""Animated story Shorts: characters and messages moving between them. Narration explains; screen text is short."""
from .common import actors, ep

S = "story"


def st(act_ids, acts, **over):
    return {"kind": S, "actors": actors(*act_ids, **over), "acts": acts}


def build():
    out = []
    add = out.append
    # 1 active attack: modification
    add(ep("s_active_modification", "Alice sends “Pay Bob ₹100”. Bob gets ₹9000. What happened?",
        st("ABM", [[{"a": "send", "from": "A", "to": "B", "msg": "₹100"}],
                   [{"a": "send", "from": "A", "to": "B", "via": "M", "msg": "₹100", "edit": "₹9000"}],
                   [{"a": "mark", "who": "B", "text": "tampered!", "c": "red"}]]),
        [("Alice sends a message", "Alice sends Bob a payment message. Watch the packet travel.", 0),
         ("Mallory catches it", "But Mallory sits in the middle. She catches the packet, rewrites the amount, and forwards it on.", 1),
         ("Bob can't tell", "Bob receives a perfectly normal looking message. Integrity is broken.", 2)],
        "Active attack: modification", "Which security goal is broken here?", tags=["active attack", "modification"],
        ans_say="An active attack. Message modification."))
    # 2 passive attack
    add(ep("s_passive_eavesdrop", "Bob got the exact message Alice sent. Was it still attacked?",
        st("ABE", [[{"a": "send", "from": "A", "to": "B", "msg": "PIN 4821"}],
                   [{"a": "send", "from": "A", "to": "B", "msg": "PIN 4821", "copy": "E"}],
                   [{"a": "mark", "who": "E", "text": "has a copy", "c": "violet"}, {"a": "mark", "who": "B", "text": "unchanged", "c": "green"}]]),
        [("Alice sends her PIN", "Alice sends a message to Bob over the network.", 0),
         ("Eve silently copies it", "Eve copies the packet as it passes. The original keeps going, untouched.", 1),
         ("Nothing looks wrong", "Bob gets the exact message. Nobody notices. That is why passive attacks are so hard to detect.", 2)],
        "Yes: passive attack (eavesdropping)", "How do we stop Eve from reading it?", tags=["passive attack", "eavesdropping"],
        ans_say="Yes. A passive attack: eavesdropping. Confidentiality is lost."))
    # 3 replay
    add(ep("s_replay", "The bank got the SAME valid transfer twice. Who sent the second one?",
        st("ABM", [[{"a": "send", "from": "A", "to": "B", "msg": "send ₹500", "copy": "M"}],
                   [{"a": "send", "from": "M", "to": "B", "msg": "send ₹500", "c": "red"}],
                   [{"a": "mark", "who": "B", "text": "paid twice", "c": "red"}]], B={"label": "Bank", "icon": "server"}),
        [("Mallory records it", "Alice sends a signed transfer to the bank. Mallory records a copy.", 0),
         ("…and sends it again later", "Later, Mallory sends the exact same packet again. She never needed to read or change it.", 1),
         ("Fix: nonce or timestamp", "The bank accepts it twice. A fresh nonce or timestamp in each message stops replays.", 2)],
        "A replay attack by Mallory", "Nonce or timestamp: which would you use?", tags=["replay attack"]))
    # 4 masquerade
    add(ep("s_masquerade", "Bob trusted a message from “Alice”. Alice never sent it. How?",
        st("ABM", [[{"a": "say", "who": "M", "text": "I am Alice"}],
                   [{"a": "swap", "who": "M", "label": "“Alice”", "icon": "person", "color": "blue"}, {"a": "send", "from": "M", "to": "B", "msg": "open door"}],
                   [{"a": "mark", "who": "B", "text": "fooled", "c": "red"}]]),
        [("Mallory pretends", "Mallory claims to be Alice.", 0),
         ("She looks like Alice", "With a stolen password, she looks exactly like Alice to Bob, and sends a command.", 1),
         ("Fix: strong authentication", "Bob is fooled. Strong authentication, like a second factor, stops this.", 2)],
        "Masquerade (impersonation)", "Which factor would have stopped Mallory?", tags=["masquerade", "authentication"]))
    # 5 DoS
    add(ep("s_dos_flood", "Why can't you open a website that is perfectly fine?",
        st("UXS", [[{"a": "send", "from": "U", "to": "S", "msg": "GET /"}],
                   [{"a": "flood", "from": "X", "to": "S", "n": 26, "msg": "SYN"}],
                   [{"a": "flood", "from": "X", "to": "S", "n": 26, "msg": "SYN", "down": True}, {"a": "block", "from": "U", "at": "S", "msg": "GET /"}]]),
        [("Normal request", "Normally your request reaches the server and it replies.", 0),
         ("A flood of packets", "Now an attacker floods the server with thousands of fake connection requests.", 1),
         ("No room for you", "The server is overloaded, so your real request is dropped. Availability is gone.", 2)],
        "Denial of Service (DoS) attack", "SYN flood: which TCP step is never finished?", tags=["dos", "ddos", "syn flood"]))
    # 6 DDoS
    add(ep("s_ddos_botnet", "One attacker, a thousand computers. What is a DDoS?",
        st(["X", "B1", "B2", "B3", "S"], [[{"a": "spread", "from": "X", "to": ["B1", "B2", "B3"]}],
                   [{"a": "flood", "from": ["B1", "B2", "B3"], "to": "S", "n": 30, "msg": "req"}],
                   [{"a": "flood", "from": ["B1", "B2", "B3"], "to": "S", "n": 30, "msg": "req", "down": True}]],
           X={"x": 150, "y": 150}, B1={"label": "bot", "icon": "laptop", "x": 160, "y": 450, "color": "grey"}, B2={"label": "bot", "icon": "laptop", "x": 380, "y": 700, "color": "grey"},
           B3={"label": "bot", "icon": "laptop", "x": 150, "y": 760, "color": "grey"}, S={"x": 820, "y": 480}) if False else
        {"kind": S, "actors": {"X": {"label": "Attacker", "icon": "hacker", "x": 150, "y": 150, "color": "red"},
                               "B1": {"label": "bot", "icon": "laptop", "x": 420, "y": 300, "color": "grey"},
                               "B2": {"label": "bot", "icon": "laptop", "x": 160, "y": 520, "color": "grey"},
                               "B3": {"label": "bot", "icon": "laptop", "x": 420, "y": 700, "color": "grey"},
                               "S": {"label": "Server", "icon": "server", "x": 830, "y": 500, "color": "blue"}},
         "acts": [[{"a": "spread", "from": "X", "to": ["B1", "B2", "B3"]}],
                  [{"a": "flood", "from": ["B1", "B2", "B3"], "to": "S", "n": 30, "msg": "req"}],
                  [{"a": "flood", "from": ["B1", "B2", "B3"], "to": "S", "n": 30, "msg": "req", "down": True}]]},
        [("Malware builds a botnet", "First, malware quietly infects many ordinary computers. They become bots.", 0),
         ("All attack at once", "On command, every bot floods the same server at the same time.", 1),
         ("Hard to block", "Traffic comes from everywhere, so blocking one address does nothing.", 2)],
        "Distributed DoS from a botnet", "Why is a DDoS harder to block than a DoS?", tags=["ddos", "botnet"]))
    # 7 MITM
    add(ep("s_mitm_wifi", "On free café Wi-Fi, who really receives your login?",
        st("UMS", [[{"a": "link", "from": "U", "to": "S", "dash": True, "label": "you think"}, {"a": "send", "from": "U", "to": "S", "msg": "login"}],
                   [{"a": "send", "from": "U", "to": "M", "msg": "login"}, {"a": "send", "from": "M", "to": "S", "msg": "login", "t0": 0.45}],
                   [{"a": "send", "from": "U", "to": "S", "msg": "login", "lock": True}]], M={"label": "Fake hotspot", "x": 500, "y": 280}),
        [("You think it goes direct", "You think your login goes straight to the website.", 0),
         ("A fake hotspot relays it", "But a fake hotspot sits in the middle. It reads everything, then passes it on.", 1),
         ("HTTPS locks it", "With HTTPS, the message is encrypted, so the middleman sees only gibberish.", 2)],
        "Man-in-the-middle (MITM)", "How do you spot a fake Wi-Fi hotspot?", tags=["mitm", "wifi security"]))
    # 8 phishing
    add(ep("s_phishing", "You clicked “Verify your account”. What did you just give away?",
        st("XUS", [[{"a": "send", "from": "X", "to": "U", "msg": "Verify now!"}],
                   [{"a": "send", "from": "U", "to": "X", "msg": "password"}],
                   [{"a": "send", "from": "X", "to": "S", "msg": "password"}, {"a": "mark", "who": "S", "text": "account taken", "c": "red"}]]),
        [("A fake email", "An attacker sends an email that looks like your bank.", 0),
         ("Fake login page", "The link opens a copy of the login page. You type your password, and it goes to the attacker.", 1),
         ("Attacker logs in", "Now the attacker logs into the real site as you.", 2)],
        "Your password: phishing", "Name one sign of a phishing email.", tags=["phishing", "social engineering"]))
    # 9 SQL injection
    add(ep("s_sqli_login", "Typing ' OR '1'='1 logged someone in with no password. How?",
        {"kind": "inject", "field": "username", "typed": "' OR '1'='1", "pre": "WHERE name='", "post": "'",
         "rows": ["alice | ****", "bob | ****", "admin | ****", "ravi | ****"]},
        [("Input goes into the query", "The app pastes your input straight into an SQL query.", 1),
         ("Always TRUE", "The quote closes the string, and OR one equals one is always true.", 1),
         ("Every row returned", "So the database returns every user, and the login succeeds.", 2)],
        "SQL injection", "What stops this: escaping or prepared statements?", tags=["sql injection", "web security"]))
    # 10 XSS
    add(ep("s_xss_comment", "A comment on a blog stole your login session. How?",
        {"kind": "inject", "mode": "xss", "field": "comment", "typed": "<script>steal()</script>", "pre": "<p>", "post": "</p>"},
        [("Attacker posts a script", "The attacker posts a comment that is actually JavaScript.", 0),
         ("The page shows it raw", "The site shows the comment without escaping it.", 1),
         ("It runs in YOUR browser", "When you view the page, the script runs and sends your cookie to the attacker.", 2)],
        "Stored cross-site scripting (XSS)", "Which fix: output encoding or HTTPS?", tags=["xss", "web security"]))
    # 11 buffer overflow
    add(ep("s_buffer_overflow", "An 8-byte buffer got 16 bytes. What breaks?",
        {"kind": "stack", "size": 8, "input": "AAAAAAAAAAAABBBB", "slots": ["return addr", "saved frame"]},
        [("A buffer on the stack", "A function keeps an 8 byte buffer on the stack, just below the return address.", 0),
         ("No length check", "The program copies 16 bytes with no length check. Watch the bytes keep going.", 1),
         ("Return address overwritten", "The extra bytes overwrite the return address, so the attacker chooses where the program jumps.", 2)],
        "Buffer overflow overwrites return address", "Name one defence against stack overflows.", tags=["buffer overflow", "software security"]))
    # 12 hashing passwords
    add(ep("s_hash_passwords", "Websites don't store your password. So how do they check it?",
        {"kind": "hash", "algo": "SHA-256", "inputs": [{"txt": "sunrise7", "out": "b9d3…c04f"}, {"txt": "sunrise8", "out": "5c1e…f27e"}]},
        [("Store only the hash", "At sign up, the password goes through a one-way hash. Only the hash is stored.", 0),
         ("One letter changes everything", "Change one character, and the hash is completely different.", 1)],
        "Hash the login attempt and compare hashes", "Why can't the site just decrypt the hash?", tags=["hashing", "password security"]))
    # 13 salting
    add(ep("s_salt", "Two users chose “password123”. Why are their stored hashes different?",
        {"kind": "hash", "algo": "SHA-256", "inputs": [{"txt": "password123", "salt": "x9Q", "out": "d3a9…64f4"}, {"txt": "password123", "salt": "T4m", "out": "bf05…28ae"}]},
        [("A random salt", "Each user gets a random salt, mixed into the password before hashing.", 0),
         ("Same password, new hash", "Same password, different salt, completely different hash.", 1)],
        "A unique salt per user", "What does a salt defeat: rainbow tables or keyloggers?", tags=["salting", "rainbow table"]))
    # 14 symmetric
    add(ep("s_symmetric", "Alice and Bob lock a box with the SAME key. What's the problem?",
        st("ABE", [[{"a": "key", "who": "A", "c": "gold"}, {"a": "key", "who": "B", "c": "gold"}, {"a": "send", "from": "A", "to": "B", "msg": "secret", "lock": True}],
                   [{"a": "send", "from": "A", "to": "B", "via": "E", "msg": "key", "c": "gold"}],
                   [{"a": "key", "who": "E", "c": "gold", "label": "copied"}]]),
        [("One shared key", "With symmetric encryption, one key locks and the same key unlocks. It is fast.", 0),
         ("Sharing the key is risky", "But first Alice must get the key to Bob. If Eve catches it on the way...", 1),
         ("Eve can unlock everything", "Eve can now unlock every message. This is the key distribution problem.", 2)],
        "Key distribution", "Which algorithm solves this: Diffie-Hellman or AES?", tags=["symmetric encryption", "aes"]))
    # 15 asymmetric
    add(ep("s_asymmetric", "Anyone can lock this box, but only Bob can open it. How?",
        st("ABE", [[{"a": "key", "who": "B", "c": "green", "label": "public", "dx": -100}, {"a": "key", "who": "B", "c": "red", "label": "private", "dx": 100}],
                   [{"a": "send", "from": "B", "to": "A", "msg": "public key", "c": "green", "copy": "E"}],
                   [{"a": "send", "from": "A", "to": "B", "msg": "secret", "lock": True}, {"a": "mark", "who": "E", "text": "can't open", "c": "violet"}]]),
        [("A key pair", "Bob makes a key pair: a public key he can share, and a private key he never shares.", 0),
         ("Public key to everyone", "Bob sends his public key openly. Even Eve can have it.", 1),
         ("Only the private key opens", "Alice locks with the public key. Only Bob's private key can open it.", 2)],
        "Public-key (asymmetric) encryption", "To send Bob a secret, which key do you use?", tags=["asymmetric encryption", "rsa", "public key"]))
    # 16 digital signature
    add(ep("s_signature", "How does Bob know a message really came from Alice and wasn't changed?",
        st("ABM", [[{"a": "key", "who": "A", "c": "red", "label": "private"}, {"a": "send", "from": "A", "to": "B", "msg": "msg + sig"}],
                   [{"a": "send", "from": "A", "to": "B", "via": "M", "msg": "msg + sig", "edit": "msg' + sig"}],
                   [{"a": "mark", "who": "B", "text": "sig invalid", "c": "red"}]]),
        [("Alice signs", "Alice hashes the message and signs the hash with her private key.", 0),
         ("Mallory edits it", "Mallory changes the message on the way.", 1),
         ("Verify fails", "Bob checks with Alice's public key. The hash no longer matches, so he rejects it.", 2)],
        "A digital signature", "Signing uses which key: public or private?", tags=["digital signature", "integrity", "non-repudiation"]))
    # 17 firewall
    add(ep("s_firewall", "What does a firewall actually do with each packet?",
        st("XFS", [[{"a": "send", "from": "X", "to": "S", "msg": "port 443", "c": "green"}],
                   [{"a": "block", "from": "X", "at": "F", "msg": "port 23"}],
                   [{"a": "mark", "who": "F", "text": "rule: deny 23", "c": "red"}]], X={"label": "Internet", "icon": "cloud", "x": 150, "y": 560, "color": "grey"}),
        [("Allowed traffic passes", "A firewall checks every packet against rules. Web traffic on port 443 is allowed.", 0),
         ("Blocked traffic is dropped", "A Telnet packet on port 23 matches a deny rule, and is dropped.", 1),
         ("Rules decide", "Source, destination, port and protocol decide what passes.", 2)],
        "Allows or blocks by rules", "Packet filter or stateful firewall: which remembers connections?", tags=["firewall", "network security"]))
    # 18 IDS vs IPS
    add(ep("s_ids_ips", "IDS or IPS: which one actually stops the attack?",
        st("XFS", [[{"a": "send", "from": "X", "to": "S", "msg": "exploit", "c": "red"}, {"a": "mark", "who": "F", "text": "IDS: alert!", "c": "gold"}],
                   [{"a": "block", "from": "X", "at": "F", "msg": "exploit"}, {"a": "mark", "who": "F", "text": "IPS: blocked", "c": "red"}]],
           F={"label": "Sensor", "icon": "router"}),
        [("IDS only watches", "An intrusion detection system sees the attack and raises an alert, but the packet still gets through.", 0),
         ("IPS sits inline", "An intrusion prevention system sits inline, so it can drop the packet.", 1)],
        "IPS (prevention)", "Signature or anomaly detection: which catches zero-days?", tags=["ids", "ips"]))
    # 19 VPN
    add(ep("s_vpn", "On a VPN, what can your Wi-Fi owner still see?",
        st("UES", [[{"a": "send", "from": "U", "to": "S", "msg": "site.com", "copy": "E"}],
                   [{"a": "tunnel", "from": "U", "to": "S"}, {"a": "send", "from": "U", "to": "S", "msg": "????", "lock": True, "copy": "E"}]],
           S={"label": "VPN server"}, E={"label": "Wi-Fi owner"}),
        [("Without VPN", "Without a VPN, the network owner can see which sites you visit.", 0),
         ("Inside a tunnel", "A VPN wraps everything in an encrypted tunnel to the VPN server. They only see scrambled data going to one place.", 1)],
        "Only that you're connected to a VPN", "Does a VPN make you anonymous? Yes or no?", tags=["vpn", "tunneling", "ipsec"]))
    # 20 TLS handshake
    add(ep("s_tls_handshake", "What happens in the first milliseconds when you open an https site?",
        st("US", [[{"a": "send", "from": "U", "to": "S", "msg": "hello"}],
                  [{"a": "send", "from": "U", "to": "S", "msg": "certificate", "back": True, "c": "green"}],
                  [{"a": "send", "from": "U", "to": "S", "msg": "key share", "c": "gold"}, {"a": "send", "from": "U", "to": "S", "msg": "key share", "back": True, "c": "gold", "t0": 0.3}],
                  [{"a": "tunnel", "from": "U", "to": "S", "label": "session key"}, {"a": "send", "from": "U", "to": "S", "msg": "data", "lock": True}]]),
        [("Client hello", "Your browser says hello and lists the ciphers it supports.", 0),
         ("Server proves who it is", "The server sends its certificate, signed by a trusted authority.", 1),
         ("Agree on a key", "Both sides exchange key shares and compute the same session key.", 2),
         ("Encrypted from now on", "Everything after that is encrypted with the session key.", 3)],
        "The TLS handshake", "Is the session key symmetric or asymmetric?", tags=["tls", "https", "ssl"]))
    # 21 DNS spoofing
    add(ep("s_dns_spoof", "You typed the right bank address but landed on a fake site. How?",
        {"kind": S, "actors": {"U": {"label": "You", "icon": "laptop", "x": 150, "y": 600, "color": "blue"},
                               "N": {"label": "DNS", "icon": "server", "x": 500, "y": 250, "color": "blue"},
                               "M": {"label": "Attacker", "icon": "hacker", "x": 850, "y": 250, "color": "red"},
                               "B": {"label": "Fake site", "icon": "server", "x": 850, "y": 620, "color": "red"}},
         "acts": [[{"a": "send", "from": "U", "to": "N", "msg": "bank.com?"}],
                  [{"a": "send", "from": "M", "to": "U", "msg": "6.6.6.6", "c": "red"}],
                  [{"a": "send", "from": "U", "to": "B", "msg": "login"}]]},
        [("Ask DNS for the address", "Your computer asks DNS for the bank's IP address.", 0),
         ("A forged answer arrives first", "An attacker races in a forged answer pointing to his own server.", 1),
         ("You go to the fake site", "Your browser trusts it and connects to the fake site.", 2)],
        "DNS spoofing (cache poisoning)", "Which protects DNS answers: DNSSEC or DHCP?", tags=["dns spoofing", "dns"]))
    # 22 ARP spoofing
    add(ep("s_arp_spoof", "On a LAN, how does an attacker get your traffic without touching the router?",
        st("UMR", [[{"a": "say", "who": "M", "text": "I am the router!"}],
                   [{"a": "send", "from": "U", "to": "M", "msg": "to router"}],
                   [{"a": "send", "from": "M", "to": "R", "msg": "to router"}]],
           U={"x": 150, "y": 600}, R={"x": 850, "y": 600}),
        [("Fake ARP replies", "The attacker keeps sending ARP replies saying: my MAC address is the router's.", 0),
         ("Your PC believes it", "Your computer updates its ARP table and sends router traffic to the attacker.", 1),
         ("Forwarded, unnoticed", "The attacker forwards it on, so nothing looks broken.", 2)],
        "ARP spoofing (ARP poisoning)", "ARP works at which OSI layer?", tags=["arp spoofing", "lan security"]))
    # 23 virus
    add(ep("s_virus", "Virus or worm: which one needs YOU to spread it?",
        {"kind": S, "actors": {"F": {"label": "game.exe", "icon": "bug", "x": 200, "y": 500, "color": "red"},
                               "U": {"label": "your PC", "icon": "laptop", "x": 500, "y": 600, "color": "blue"},
                               "P": {"label": "friend", "icon": "laptop", "x": 820, "y": 600, "color": "blue"}},
         "acts": [[{"a": "send", "from": "F", "to": "U", "msg": "run me"}],
                  [{"a": "infect", "who": "U"}, {"a": "send", "from": "U", "to": "P", "msg": "game.exe", "c": "red"}]]},
        [("It hides in a program", "A virus attaches itself to a program or file. Nothing happens until you run it.", 0),
         ("You share it", "When you share the file, your friend runs it, and the virus spreads.", 1)],
        "The virus (worms spread alone)", "Name a way a worm spreads without a click.", tags=["virus", "malware"]))
    # 24 worm
    add(ep("s_worm", "Nobody clicked anything, yet every computer got infected. How?",
        {"kind": S, "actors": {"W": {"label": "PC 1", "icon": "laptop", "x": 150, "y": 450, "color": "red"},
                               "P1": {"label": "PC 2", "icon": "laptop", "x": 500, "y": 250, "color": "blue"},
                               "P2": {"label": "PC 3", "icon": "laptop", "x": 500, "y": 650, "color": "blue"},
                               "P3": {"label": "PC 4", "icon": "laptop", "x": 850, "y": 450, "color": "blue"}},
         "acts": [[{"a": "spread", "from": "W", "to": ["P1", "P2"]}], [{"a": "spread", "from": "P1", "to": ["P3"]}]]},
        [("A worm scans the network", "A worm finds machines with the same unpatched hole, and copies itself over the network.", 0),
         ("Each copy repeats", "Each infected machine does the same, so it grows exponentially.", 1)],
        "A self-spreading worm", "What is the best defence against worms?", tags=["worm", "malware"]))
    # 25 trojan
    add(ep("s_trojan", "A free “video converter” let a stranger control your PC. What was it?",
        st("UX", [[{"a": "send", "from": "X", "to": "U", "msg": "free app"}],
                  [{"a": "link", "from": "U", "to": "X", "c": "red", "dash": True, "label": "backdoor"}, {"a": "send", "from": "X", "to": "U", "msg": "cmd", "c": "red"}]],
           U={"x": 750, "y": 600}, X={"x": 220, "y": 320}),
        [("It looks useful", "A trojan pretends to be a useful program, so you install it yourself.", 0),
         ("A hidden backdoor", "Secretly it opens a backdoor, and the attacker sends commands.", 1)],
        "A trojan (remote access trojan)", "Does a trojan copy itself like a worm?", tags=["trojan", "malware", "rat"]))
    # 26 ransomware
    add(ep("s_ransomware", "Every file on the office server suddenly ends in .locked. What now?",
        st("XS", [[{"a": "send", "from": "X", "to": "S", "msg": "payload", "c": "red"}],
                  [{"a": "mark", "who": "S", "text": "files encrypted", "c": "red"}, {"a": "say", "who": "X", "text": "Pay 2 BTC"}]], S={"label": "Office server"}),
        [("Ransomware gets in", "Ransomware gets in, often through phishing, and encrypts every file it can reach.", 0),
         ("Pay for the key", "The attacker then demands payment for the decryption key.", 1)],
        "Ransomware: restore from offline backups", "Why must backups be offline?", tags=["ransomware", "malware"]))
    # 27 session hijacking
    add(ep("s_session_hijack", "The attacker never knew your password but still got into your account. How?",
        st("UES", [[{"a": "send", "from": "U", "to": "S", "msg": "cookie=8f3a", "copy": "E"}],
                   [{"a": "send", "from": "E", "to": "S", "msg": "cookie=8f3a", "c": "red"}, {"a": "mark", "who": "S", "text": "welcome back", "c": "red"}]],
           E={"label": "Attacker"}),
        [("The session cookie", "After login, the site gives your browser a session cookie. Eve steals a copy.", 0),
         ("She replays the cookie", "She sends the same cookie, and the server thinks she is you.", 1)],
        "Session hijacking", "Which cookie flag blocks JavaScript from reading it?", tags=["session hijacking", "cookies"]))
    # 28 CSRF
    add(ep("s_csrf", "You opened a cat picture and your bank sent money. How?",
        st("XUS", [[{"a": "send", "from": "X", "to": "U", "msg": "cat.html"}],
                   [{"a": "send", "from": "U", "to": "S", "msg": "transfer + cookie", "c": "red"}]], S={"label": "Bank"}),
        [("A hidden form", "The page has a hidden form that posts a transfer to your bank.", 0),
         ("Your browser adds the cookie", "Your browser adds your bank cookie automatically, so the bank accepts it.", 1)],
        "Cross-site request forgery (CSRF)", "What token stops CSRF?", tags=["csrf", "web security"]))
    # 29 brute force
    add(ep("s_brute_force", "Why does a 4-digit PIN lock you out after 3 wrong tries?",
        st("XS", [[{"a": "flood", "from": "X", "to": "S", "n": 18, "msg": "0000"}],
                  [{"a": "mark", "who": "S", "text": "locked after 3", "c": "green"}]], S={"label": "Login"}),
        [("Try every PIN", "An attacker can simply try every PIN: 0000, 0001, 0002, and so on. Only 10,000 options.", 0),
         ("Lockout stops it", "Locking after three tries makes guessing all 10,000 impossible.", 1)],
        "To stop brute-force guessing", "How many 6-digit PINs are there?", tags=["brute force", "authentication"]))
    # 30 MFA
    add(ep("s_mfa", "The hacker has your password. Why still can't they log in?",
        st("XSU", [[{"a": "send", "from": "X", "to": "S", "msg": "password", "c": "red"}],
                   [{"a": "send", "from": "S", "to": "U", "msg": "code 731904", "c": "green", "arc": 0.6}],
                   [{"a": "mark", "who": "X", "text": "no code", "c": "red"}]], U={"label": "Your phone", "x": 820, "y": 250}, S={"x": 820, "y": 640}),
        [("Password is not enough", "The attacker types your stolen password.", 0),
         ("Code goes to your phone", "The server sends a one-time code to your phone, something you have.", 1),
         ("No phone, no entry", "Without your phone, the login fails.", 2)],
        "Multi-factor authentication", "Name the three authentication factors.", tags=["mfa", "2fa", "authentication"]))
    # 31 port scanning
    add(ep("s_port_scan", "Before attacking, how does a hacker find open doors on a server?",
        st("XS", [[{"a": "send", "from": "X", "to": "S", "msg": "22?"}, {"a": "send", "from": "X", "to": "S", "msg": "80?", "t0": 0.3}],
                  [{"a": "send", "from": "X", "to": "S", "msg": "80 open", "back": True, "c": "green"}, {"a": "mark", "who": "S", "text": "80, 443 open", "c": "gold"}]], X={"y": 560}),
        [("Knock on every port", "A port scanner knocks on each port, one by one.", 0),
         ("Open ports reply", "Open ports answer back, so the attacker knows which services are running.", 1)],
        "Port scanning", "Which port does SSH use?", tags=["port scanning", "nmap", "reconnaissance"]))
    # 32 rainbow table
    add(ep("s_rainbow", "Hackers cracked a million unsalted hashes in minutes. How?",
        {"kind": "table", "head": ["MD5 hash", "password"], "rows": [["5f4d…99", "password"], ["e10a…3e", "123456"], ["d857…a4", "qwerty"]], "hl": 1},
        [("A precomputed table", "Attackers precompute hashes of millions of common passwords.", 0),
         ("Just look it up", "Each stolen hash is simply looked up in the table.", 1)],
        "Rainbow tables (precomputed hashes)", "What one addition makes rainbow tables useless?", tags=["rainbow table", "password cracking"]))
    return out
