"""Computer networking and phone-location stories, plus subnetting numericals (checked with ipaddress)."""
import ipaddress, random
from .common import ep

P = {"label": "Your phone", "icon": "phone", "x": 500, "y": 620, "color": "blue"}


def S(actors, acts):
    return {"kind": "story", "actors": actors, "acts": acts}


def stories():
    o = []; a = o.append
    U = {"label": "You", "icon": "laptop", "x": 150, "y": 600, "color": "blue"}
    a(ep("w_ip", "What is an IP address, really?", S({"U": U, "R": {"label": "Router", "icon": "router", "x": 500, "y": 600, "color": "blue"}, "S": {"label": "Website", "icon": "server", "x": 850, "y": 600, "color": "green"}},
        [[{"a": "mark", "who": "U", "text": "192.168.1.23", "c": "blue"}, {"a": "mark", "who": "S", "text": "93.184.215.14", "c": "green"}], [{"a": "send", "from": "U", "to": "S", "msg": "to 93.184.215.14"}]]),
        [("An address for every device", "Every device on a network gets an IP address, like a house number.", 0), ("Packets carry it", "Every packet carries the destination address, so routers know where to send it.", 1)],
        "A device's address on a network", "IPv4 has how many bits?", tags=["ip address", "networking"]))
    a(ep("w_private", "Why do millions of homes all use 192.168.1.1?", S({"U": U, "R": {"label": "Router (NAT)", "icon": "router", "x": 500, "y": 600, "color": "blue"}, "S": {"label": "Internet", "icon": "cloud", "x": 850, "y": 600, "color": "grey"}},
        [[{"a": "mark", "who": "U", "text": "192.168.1.23", "c": "blue"}], [{"a": "send", "from": "U", "to": "R", "msg": "192.168.1.23"}, {"a": "send", "from": "R", "to": "S", "msg": "49.36.x.x", "t0": 0.5, "c": "green"}]]),
        [("Private addresses", "Addresses like 192.168.x.x are private: they only work inside your home.", 0), ("NAT swaps them", "Your router swaps your private address for its one public address. That is NAT.", 1)],
        "Private IPs, translated by NAT", "Name the other private IPv4 ranges.", tags=["nat", "private ip"]))
    a(ep("w_dns", "You type google.com. How does your PC find the server?", S({"U": U, "N": {"label": "DNS", "icon": "server", "x": 500, "y": 250, "color": "violet"}, "S": {"label": "google.com", "icon": "server", "x": 850, "y": 600, "color": "green"}},
        [[{"a": "send", "from": "U", "to": "N", "msg": "google.com?"}], [{"a": "send", "from": "N", "to": "U", "msg": "142.250.x.x", "c": "violet"}], [{"a": "send", "from": "U", "to": "S", "msg": "GET /"}]]),
        [("Ask DNS", "Your computer asks a DNS server: what is google dot com's address?", 0), ("Get the IP", "DNS answers with the IP address.", 1), ("Connect", "Only then does your browser connect to that IP.", 2)],
        "DNS turns the name into an IP", "DNS uses which port?", tags=["dns", "networking"]))
    a(ep("w_dhcp", "Your phone joins Wi-Fi and instantly has an IP. Who gave it?", S({"U": {**U, "label": "Phone", "icon": "phone"}, "R": {"label": "DHCP server", "icon": "router", "x": 850, "y": 600, "color": "blue"}},
        [[{"a": "send", "from": "U", "to": "R", "msg": "Discover"}], [{"a": "send", "from": "U", "to": "R", "msg": "Offer", "back": True, "c": "green"}], [{"a": "send", "from": "U", "to": "R", "msg": "Request"}], [{"a": "send", "from": "U", "to": "R", "msg": "Ack", "back": True, "c": "green"}, {"a": "mark", "who": "U", "text": "192.168.1.57", "c": "green"}]]),
        [("Discover", "Discover: is there a DHCP server here?", 0), ("Offer", "Offer: you can have 192.168.1.57.", 1), ("Request", "Request: I'll take it.", 2), ("Ack", "Acknowledge: it's yours. D O R A.", 3)],
        "DHCP, with DORA", "What happens if two devices get the same IP?", tags=["dhcp"]))
    a(ep("w_tcp3", "Before any website loads, which 3 messages are always sent?", S({"U": U, "S": {"label": "Server", "icon": "server", "x": 850, "y": 600, "color": "green"}},
        [[{"a": "send", "from": "U", "to": "S", "msg": "SYN"}], [{"a": "send", "from": "U", "to": "S", "msg": "SYN-ACK", "back": True, "c": "green"}], [{"a": "send", "from": "U", "to": "S", "msg": "ACK"}, {"a": "tunnel", "from": "U", "to": "S", "label": "connected"}]]),
        [("SYN", "Your computer sends SYN: let's talk.", 0), ("SYN-ACK", "The server replies SYN ACK: OK, let's talk.", 1), ("ACK", "You send ACK, and the connection is open.", 2)],
        "The TCP three-way handshake", "Which attack abuses the half-open step?", tags=["tcp handshake"]))
    a(ep("w_tcpudp", "Video calls use UDP, downloads use TCP. Why?", S({"U": U, "S": {"label": "Server", "icon": "server", "x": 850, "y": 600, "color": "green"}},
        [[{"a": "send", "from": "S", "to": "U", "msg": "file part 3", "c": "green"}, {"a": "send", "from": "U", "to": "S", "msg": "ACK 3", "t0": 0.5}], [{"a": "send", "from": "S", "to": "U", "msg": "frame 91", "c": "gold"}, {"a": "send", "from": "S", "to": "U", "msg": "frame 92", "c": "gold", "t0": 0.3}]]),
        [("TCP: reliable", "TCP confirms every part and resends lost ones. Perfect for files.", 0), ("UDP: fast", "UDP just sends. A lost video frame is skipped, not waited for.", 1)],
        "TCP is reliable, UDP is fast", "DNS uses TCP or UDP?", tags=["tcp vs udp"]))
    a(ep("w_typeurl", "What happens when you press Enter on https://bank.com?", S({"U": U, "N": {"label": "DNS", "icon": "server", "x": 500, "y": 250, "color": "violet"}, "S": {"label": "bank.com", "icon": "server", "x": 850, "y": 600, "color": "green"}},
        [[{"a": "send", "from": "U", "to": "N", "msg": "bank.com?"}], [{"a": "send", "from": "U", "to": "S", "msg": "SYN"}], [{"a": "send", "from": "U", "to": "S", "msg": "TLS hello"}], [{"a": "tunnel", "from": "U", "to": "S"}, {"a": "send", "from": "U", "to": "S", "msg": "GET /", "lock": True}]]),
        [("1. DNS lookup", "First DNS turns the name into an IP.", 0), ("2. TCP handshake", "Then a TCP connection opens.", 1), ("3. TLS handshake", "Then TLS checks the certificate and agrees a key.", 2), ("4. Encrypted request", "Finally the page is requested, encrypted.", 3)],
        "DNS, TCP, TLS, then HTTP", "Which step proves it's the real bank?", tags=["how the internet works"]))
    T1 = {"label": "Tower 1", "icon": "tower", "x": 160, "y": 250, "color": "blue"}; T2 = {"label": "Tower 2", "icon": "tower", "x": 840, "y": 250, "color": "blue"}; T3 = {"label": "Tower 3", "icon": "tower", "x": 500, "y": 790, "color": "blue", "s": 0.8}
    a(ep("w_gps", "Your phone has no internet, yet the map knows where you are. How?", S({"G1": {"label": "", "icon": "sat", "x": 160, "y": 150, "color": "violet"}, "G2": {"label": "", "icon": "sat", "x": 500, "y": 100, "color": "violet"}, "G3": {"label": "", "icon": "sat", "x": 840, "y": 150, "color": "violet"}, "P": P},
        [[{"a": "send", "from": "G1", "to": "P", "msg": "time", "c": "violet"}, {"a": "send", "from": "G2", "to": "P", "msg": "time", "c": "violet", "t0": 0.15}, {"a": "send", "from": "G3", "to": "P", "msg": "time", "c": "violet", "t0": 0.3}],
         [{"a": "link", "from": "G1", "to": "P", "c": "violet"}, {"a": "link", "from": "G2", "to": "P", "c": "violet"}, {"a": "link", "from": "G3", "to": "P", "c": "violet"}, {"a": "mark", "who": "P", "text": "you are here", "c": "green"}]]),
        [("Satellites broadcast time", "GPS satellites only broadcast their exact time and position. Your phone just listens.", 0), ("Distance from delay", "From each signal's delay the phone works out its distance. Four satellites pin your position.", 1)],
        "GPS: the phone only listens to satellites", "Does GPS send your location to anyone?", tags=["gps", "location"]))
    a(ep("w_cell", "Even with GPS off, can the network roughly locate your phone?", S({"A": T1, "B": T2, "C": T3, "P": {**P, "y": 500}},
        [[{"a": "send", "from": "P", "to": "A", "msg": "signal"}, {"a": "send", "from": "P", "to": "B", "msg": "signal", "t0": 0.2}, {"a": "send", "from": "P", "to": "C", "msg": "signal", "t0": 0.4}],
         [{"a": "link", "from": "A", "to": "P"}, {"a": "link", "from": "B", "to": "P"}, {"a": "link", "from": "C", "to": "P"}, {"a": "mark", "who": "P", "text": "within ~1 km", "c": "gold"}]]),
        [("Phones talk to towers", "Your phone keeps talking to nearby cell towers.", 0), ("Signal strength and timing", "Comparing several towers narrows your position, from hundreds of metres to a few kilometres.", 1)],
        "Yes, roughly, by cell towers", "Which is more precise: GPS or towers?", tags=["cell tower", "location"]))
    a(ep("w_ipgeo", "Can someone find your house from your IP address?", S({"U": U, "X": {"label": "Website", "icon": "server", "x": 850, "y": 600, "color": "grey"}},
        [[{"a": "send", "from": "U", "to": "X", "msg": "49.36.x.x"}], [{"a": "mark", "who": "X", "text": "city: Bengaluru", "c": "gold"}]]),
        [("Sites see your public IP", "Every site you visit sees your public IP address.", 0), ("Only city level", "IP lookups usually give your internet provider and city, not your house. Only the provider, with a legal order, can map it to you.", 1)],
        "No: usually only city and provider", "Does a VPN change what they see?", tags=["ip geolocation", "privacy"]))
    a(ep("w_lostphone", "Phone lost! What do you do in the first 10 minutes?", S({"U": U, "P": {**P, "x": 850, "y": 600}, "S": {"label": "Find My Device", "icon": "cloud", "x": 500, "y": 250, "color": "green"}},
        [[{"a": "send", "from": "U", "to": "S", "msg": "locate"}, {"a": "send", "from": "S", "to": "P", "msg": "where?", "t0": 0.4}], [{"a": "send", "from": "P", "to": "S", "msg": "GPS fix", "c": "green"}, {"a": "mark", "who": "P", "text": "located", "c": "green"}], [{"a": "send", "from": "S", "to": "P", "msg": "lock + erase", "c": "red"}]]),
        [("Open Find My Device", "From another device, open Google Find My Device, or Find My on iPhone.", 0), ("See it on a map", "The phone reports its location if it is on and online.", 1), ("Lock, then block", "Lock it, change passwords, and block the phone using its IMEI through your operator or the government's CEIR portal.", 2)],
        "Locate, lock, then block by IMEI", "Do you know your phone's IMEI? Dial *#06#", tags=["lost phone", "find my device", "imei"]))
    a(ep("w_simswap", "Your phone suddenly shows 'No SIM'. Then your bank OTPs stop. What happened?", S({"X": {"label": "Attacker", "icon": "hacker", "x": 150, "y": 300, "color": "red"}, "O": {"label": "Operator", "icon": "server", "x": 500, "y": 600, "color": "blue"}, "P": {**P, "x": 850, "y": 300}},
        [[{"a": "send", "from": "X", "to": "O", "msg": "new SIM please", "c": "red"}], [{"a": "mark", "who": "P", "text": "No SIM", "c": "red"}, {"a": "send", "from": "O", "to": "X", "msg": "OTP 4471", "c": "red"}]]),
        [("Fake request", "An attacker convinces the operator to move your number to a new SIM.", 0), ("OTPs go to them", "Your SIM dies, and your OTPs now reach the attacker.", 1)],
        "A SIM swap attack", "What should you do the moment 'No SIM' appears?", tags=["sim swap"]))
    a(ep("w_https", "HTTP vs HTTPS: what exactly does the S protect?", S({"U": U, "E": {"label": "Eve", "icon": "hacker", "x": 500, "y": 280, "color": "violet"}, "S": {"label": "Website", "icon": "server", "x": 850, "y": 600, "color": "green"}},
        [[{"a": "send", "from": "U", "to": "S", "msg": "card 4111…", "copy": "E"}], [{"a": "tunnel", "from": "U", "to": "S"}, {"a": "send", "from": "U", "to": "S", "msg": "x8#q…", "lock": True, "copy": "E"}]]),
        [("HTTP is plain text", "Over HTTP, anyone on the path can read and change your data.", 0), ("HTTPS encrypts", "HTTPS wraps it in TLS. The eavesdropper only sees scrambled bytes.", 1)],
        "Confidentiality and integrity in transit", "Does HTTPS mean the site is honest?", tags=["https", "tls"]))
    return o


def subnets():
    out = []; rnd = random.Random(5); seen = set()
    for pfx in range(20, 31):
        for _ in range(4):
            ip = f"{rnd.choice([10, 172, 192])}.{rnd.randint(0, 255)}.{rnd.randint(0, 255)}.{rnd.randint(1, 254)}"
            net = ipaddress.ip_network(f"{ip}/{pfx}", strict=False)
            if (pfx, str(net)) in seen:
                continue
            seen.add((pfx, str(net))); hosts = net.num_addresses - 2; mask = str(net.netmask)
            assert hosts == 2 ** (32 - pfx) - 2
            out.append(ep(f"g_sub_{ip.replace('.', '_')}_{pfx}", f"IP {ip}/{pfx}: network address, broadcast, and usable hosts?",
                {"kind": "math", "title": "subnetting", "lines": [{"t": f"mask = {mask}", "at": 1}, {"t": f"host bits = 32 - {pfx} = {32 - pfx}", "at": 1},
                 {"t": f"network = {net.network_address}", "at": 2, "c": "gold"}, {"t": f"broadcast = {net.broadcast_address}", "at": 2, "c": "gold"}, {"t": f"hosts = 2^{32 - pfx} - 2 = {hosts}", "at": 3, "c": "green"}]},
                [(f"/{pfx} = {mask}", f"Slash {pfx} means {pfx} network bits, so {32 - pfx} bits are left for hosts.", 1),
                 ("Zero the host bits, then fill them", "Set all host bits to zero for the network address, and to one for the broadcast.", 2),
                 ("Minus network and broadcast", f"Two to the {32 - pfx}, minus two.", 3)],
                f"{net.network_address} / {net.broadcast_address} / {hosts} hosts", "Why subtract 2?", tags=["subnetting", "gate cse", "cidr"], think=("?", 1),
                ans_say=f"Network {net.network_address}, broadcast {net.broadcast_address}, and {hosts} usable hosts."))
    return out


def build():
    return stories() + subnets()
