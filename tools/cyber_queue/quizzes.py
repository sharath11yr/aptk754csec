"""Quick GATE / placement / certification quizzes: ports, OSI layer of an attack, CIA triad, crypto facts."""
import random
from .common import ep

PORTS = [("SSH", 22), ("Telnet", 23), ("SMTP", 25), ("DNS", 53), ("HTTP", 80), ("HTTPS", 443), ("FTP control", 21), ("FTP data", 20),
         ("POP3", 110), ("IMAP", 143), ("SNMP", 161), ("LDAP", 389), ("SMB", 445), ("RDP", 3389), ("MySQL", 3306), ("DHCP server", 67),
         ("TFTP", 69), ("NTP", 123), ("Kerberos", 88), ("BGP", 179), ("IMAPS", 993), ("POP3S", 995), ("LDAPS", 636), ("Syslog", 514),
         ("PostgreSQL", 5432)]
OSI = ["7 Application", "6 Presentation", "5 Session", "4 Transport", "3 Network", "2 Data link", "1 Physical"]
ATTACKS = [("ARP spoofing", 5, "fakes MAC-to-IP mapping"), ("MAC flooding", 5, "fills the switch's MAC table"), ("SYN flood", 3, "half-open TCP connections"),
           ("IP spoofing", 4, "forged source IP address"), ("SQL injection", 0, "malicious input to an app"), ("Cross-site scripting", 0, "script in a web page"),
           ("Session hijacking", 2, "stolen session"), ("Wire tapping", 6, "physical cable access"), ("Jamming Wi-Fi", 6, "radio noise"),
           ("ICMP (ping) flood", 4, "ICMP is a network-layer protocol"), ("DNS spoofing", 0, "forged DNS answers"), ("Phishing", 0, "fake emails and pages"),
           ("UDP flood", 3, "UDP packets to random ports"), ("SSL stripping", 1, "downgrades HTTPS to HTTP"), ("VLAN hopping", 5, "abuses switch trunking"),
           ("Smurf attack", 4, "broadcast ICMP with spoofed source"), ("TCP reset attack", 3, "forged RST segments"), ("Route (BGP) hijacking", 4, "false routes"),
           ("Port scanning", 3, "probes TCP/UDP ports"), ("HTTP flood", 0, "many GET requests")]
CIA = [("Ransomware encrypts every file", 2), ("A hacker reads your private chat", 0), ("Bank balance changed by an attacker", 1), ("A website is down after a DDoS", 2),
       ("Someone shoulder-surfs your PIN", 0), ("A virus edits a document silently", 1), ("Power cut takes the server offline", 2), ("Laptop with patient records stolen", 0),
       ("Packet altered in transit", 1), ("Leaked password database", 0), ("Cable cut between data centres", 2), ("Fake log entries inserted", 1),
       ("Encryption with AES", 0), ("SHA-256 checksum on a download", 1), ("Backup server in another city", 2), ("Digital signature on a contract", 1),
       ("Load balancer and spare servers", 2), ("Access control list on a folder", 0), ("Eavesdropping on Wi-Fi", 0), ("SQL injection changes prices", 1)]
FACTS = [("Block size of AES?", "128 bits", ["64 bits", "128 bits", "192 bits", "256 bits"]), ("Key length of DES (effective)?", "56 bits", ["40 bits", "56 bits", "64 bits", "128 bits"]),
         ("Output size of SHA-256?", "256 bits", ["128 bits", "160 bits", "256 bits", "512 bits"]), ("Output size of MD5?", "128 bits", ["64 bits", "128 bits", "160 bits", "256 bits"]),
         ("Output size of SHA-1?", "160 bits", ["128 bits", "160 bits", "224 bits", "256 bits"]), ("Rounds in AES-128?", "10", ["8", "10", "12", "16"]),
         ("Rounds in DES?", "16", ["10", "12", "14", "16"]), ("Rounds in AES-256?", "14", ["10", "12", "14", "16"]),
         ("Hash property: can't find x from h(x)?", "Pre-image resistance", ["Pre-image resistance", "Collision resistance", "Avalanche", "Determinism"]),
         ("Hash property: hard to find x ≠ y with h(x)=h(y)?", "Collision resistance", ["Pre-image resistance", "Collision resistance", "Avalanche", "Compression"]),
         ("Which is asymmetric?", "RSA", ["AES", "DES", "RSA", "Blowfish"]), ("Which is a hash, not a cipher?", "SHA-256", ["AES", "RC4", "SHA-256", "3DES"]),
         ("Which provides non-repudiation?", "Digital signature", ["Hash", "Symmetric key", "Digital signature", "Firewall"]),
         ("Certificate standard used in TLS?", "X.509", ["X.25", "X.509", "IEEE 802.11", "RFC 1918"]),
         ("Which mode turns a block cipher into a stream?", "CTR", ["ECB", "CBC", "CTR", "None"]), ("Which mode leaks patterns in images?", "ECB", ["ECB", "CBC", "GCM", "CTR"]),
         ("Kerberos uses which kind of key?", "Symmetric", ["Symmetric", "Asymmetric", "None", "Quantum"]), ("IPsec mode that encrypts the whole IP packet?", "Tunnel mode", ["Transport mode", "Tunnel mode", "Bridge mode", "ECB mode"]),
         ("Which IPsec protocol gives encryption?", "ESP", ["AH", "ESP", "IKE only", "ARP"]), ("Diffie-Hellman security is based on?", "Discrete logarithm", ["Factoring", "Discrete logarithm", "Hash collisions", "Sorting"]),
         ("RSA security is based on?", "Factoring large numbers", ["Discrete logarithm", "Factoring large numbers", "Hash speed", "Prime gaps"]),
         ("Access control where the owner decides?", "DAC", ["DAC", "MAC", "RBAC", "ABAC"]), ("Access control by security labels (Top Secret…)?", "MAC", ["DAC", "MAC", "RBAC", "ACL"]),
         ("Access control by job role?", "RBAC", ["DAC", "MAC", "RBAC", "None"]), ("Bell-LaPadula protects?", "Confidentiality", ["Confidentiality", "Integrity", "Availability", "Speed"]),
         ("Biba model protects?", "Integrity", ["Confidentiality", "Integrity", "Availability", "Privacy"]), ("“No read up, no write down” is?", "Bell-LaPadula", ["Biba", "Bell-LaPadula", "Clark-Wilson", "Chinese Wall"]),
         ("Fingerprint is which factor?", "Something you are", ["Something you know", "Something you have", "Something you are", "Somewhere you are"]),
         ("OTP on your phone is which factor?", "Something you have", ["Something you know", "Something you have", "Something you are", "None"]),
         ("Cloud model where you manage only your app and data?", "PaaS", ["IaaS", "PaaS", "SaaS", "On-premises"]),
         ("In IaaS, who patches the guest OS?", "The customer", ["The provider", "The customer", "Nobody", "The ISP"]),
         ("Malware that hides deep in the OS kernel?", "Rootkit", ["Adware", "Rootkit", "Worm", "Spyware"]), ("Malware that records keystrokes?", "Keylogger", ["Keylogger", "Worm", "Rootkit", "Adware"]),
         ("Attack using a flaw nobody has patched yet?", "Zero-day", ["Zero-day", "Replay", "Phishing", "Brute force"]),
         ("Private IPv4 range?", "192.168.0.0/16", ["8.8.8.0/24", "192.168.0.0/16", "1.1.1.0/24", "200.0.0.0/8"]),
         ("Protocol that gives HTTPS its security?", "TLS", ["TLS", "FTP", "SNMP", "ARP"])]


def tbl(rows, hl, head=None):
    return {"kind": "table", "rows": rows, "hl": hl, **({"head": head} if head else {})}


def ports():
    out = []; rnd = random.Random(3); nums = [p for _, p in PORTS]
    for name, p in PORTS:
        opts = sorted(rnd.sample([x for x in nums if x != p], 3) + [p]); k = opts.index(p)
        out.append(ep(f"q_port_{p}", f"Which port does {name} use by default?", tbl([[str(o)] for o in opts], k),
            [("Well-known ports: 0 to 1023", "Servers listen on fixed port numbers so clients know where to knock.", 0)],
            f"{name}: port {p}", "Which port is the secure version of this?" if name in ("HTTP", "POP3", "IMAP", "LDAP") else "Is it TCP, UDP or both?",
            tags=["port numbers", "networking"], think=("?", 0)))
    for name, p in PORTS:
        names = [n for n, _ in PORTS if n != name]; opts = rnd.sample(names, 3) + [name]; rnd.shuffle(opts); k = opts.index(name)
        out.append(ep(f"q_portrev_{p}", f"A scan finds port {p} open. Which service is it?", tbl([[o] for o in opts], k),
            [("Port number tells the service", f"Port {p} is the default port for one well-known service.", 0)],
            f"Port {p}: {name}", "Should this port be open to the whole internet?", tags=["port numbers", "port scanning"], think=("?", 0)))
    return out


def osi():
    out = []
    for name, i, why in ATTACKS:
        out.append(ep(f"q_osi_{name.lower().replace(' ', '_').replace('(', '').replace(')', '').replace('-', '_')}", f"{name}: which OSI layer does it attack?",
            {"kind": "layers", "layers": OSI, "hl": [i], "note": why},
            [("Seven layers", "Data passes through seven layers, from the application down to the wire.", 0),
             (why, f"{name} works by this: {why}.", 1)],
            f"Layer {OSI[i]}", "Which layer does a firewall packet filter work at?", tags=["osi model", "network attacks"], think=("?", 0)))
    return out


def cia():
    out = []
    for i, (s, k) in enumerate(CIA):
        out.append(ep(f"q_cia_{i}", f"“{s}”: which part of the CIA triad?", {"kind": "triad", "hl": k},
            [("Confidentiality, Integrity, Availability", "Confidentiality: only the right people can read. Integrity: nobody can change it unnoticed. Availability: it works when needed.", 0),
             (s, f"Here: {s}.", 1)],
            ["Confidentiality", "Integrity", "Availability"][k], "Give your own example for the other two.", tags=["cia triad", "security basics"], think=("C, I or A?", 0)))
    return out


def facts():
    out = []
    for i, (q, a, opts) in enumerate(FACTS):
        out.append(ep(f"q_fact_{i}", q, tbl([[o] for o in opts], opts.index(a)),
            [("Four options. One is right.", "Four options. Only one is right. Think before the answer appears.", 0)],
            a, "Which option was the trap?", tags=["security quiz", "cissp", "comptia security+"], think=("?", 0)))
    return out


def groups():
    return [ports(), osi(), cia(), facts()]
