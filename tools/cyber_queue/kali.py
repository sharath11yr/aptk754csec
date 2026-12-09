"""Linux, Kali Linux and its tools as terminal scenes, explained for defenders and learners.
Every tool Short says: use only on systems you own or have permission to test."""
from .common import ep

ETH = "\n\nOnly scan or test systems you own or have written permission for."


def term(id, hook, cmd, out, hl, ex, ans, cta, tags=()):
    v = {"kind": "term", "cmd": cmd, "out": out, "hl": hl}
    e = ep(id, hook, v, [(ex[0], ex[1], 0), (ex[2], ex[3], 1), (ex[4], ex[5], 2)], ans, cta, tags=list(tags) + ["kali linux", "linux"])
    e["yt"]["description"] += ETH
    return e


T = [
 ("k_linux", "Android, servers, supercomputers: what do they all run?", "uname -a", ["Linux kali 6.6.9-amd64 x86_64 GNU/Linux"], [0],
  ("A kernel", "Linux is a kernel: the core of the system that talks to the hardware.", "One command shows it", "uname prints the kernel name and version.", "Kernel + tools = distro", "Add tools and a desktop on top and you get a distribution, like Ubuntu or Kali."),
  "Linux", "Which Linux distribution have you used?", ["what is linux"]),
 ("k_kali", "Why do security teams use Kali Linux?", "ls /usr/share/wordlists", ["dirb  fasttrack.txt  metasploit  wfuzz"], [0],
  ("Built for security testing", "Kali is a Debian based Linux made for security testing and learning.", "Tools ready to use", "Hundreds of security tools come preinstalled.", "Use it in a lab", "Run it in a virtual machine for practice, not as your daily system."),
  "It ships with security tools preinstalled", "Which Kali tool would you learn first?", ["what is kali linux"]),
 ("k_install", "Install Kali Linux without touching Windows. How?", "VBoxManage import kali-linux-vbox.ova", ["0%...50%...100%", "Successfully imported the appliance.", "login: kali  password: kali"], [2],
  ("Download the VM image", "From the official kali dot org site, download the prebuilt VirtualBox image.", "Import it", "Import it into VirtualBox: the whole machine is created for you.", "Log in, change password", "Start it, log in with kali and kali, and change the password at once."),
  "Download the VM image, import, log in", "Virtual machine or live USB: which would you pick?", ["install kali linux", "virtualbox"]),
 ("k_update", "First command after installing Kali?", "sudo apt update && sudo apt full-upgrade -y", ["Reading package lists... Done", "142 upgraded, 3 newly installed"], [1],
  ("Refresh package lists", "apt update downloads the latest list of packages.", "Upgrade everything", "full upgrade installs the newest version of every tool.", "Kali is rolling", "Kali is a rolling release, so update often."),
  "sudo apt update && sudo apt full-upgrade", "What does sudo do?", ["apt"]),
 ("k_nav", "Lost in the Linux terminal? Three commands get you anywhere.", "pwd; ls; cd Documents; pwd", ["/home/kali", "Desktop  Documents  Downloads", "/home/kali/Documents"], [0, 2],
  ("pwd: where am I", "pwd prints the folder you are in.", "ls: what's here", "ls lists files and folders.", "cd: go there", "cd moves into another folder."),
  "pwd, ls and cd", "What does cd .. do?", ["linux commands"]),
 ("k_chmod", "chmod 755 script.sh: who can do what?", "chmod 755 script.sh; ls -l script.sh", ["-rwxr-xr-x 1 kali kali 120 script.sh"], [0],
  ("7 = rwx (owner)", "Read is 4, write 2, execute 1. Seven means read, write and execute for the owner.", "5 = r-x (group, others)", "Five means read and execute, for the group and for everyone else.", "rwx r-x r-x", "Only the owner can change it. Everyone can run it."),
  "Owner rwx, group r-x, others r-x", "What does chmod 640 give?", ["linux permissions", "chmod"]),
 ("k_sudo", "Why does Linux make you type sudo?", "apt install nmap", ["E: Could not open lock file (13: Permission denied)", "Are you root?"], [0],
  ("Normal user by default", "You work as a normal user, so mistakes and malware can't change the system.", "Admin needs proof", "Installing software needs administrator rights.", "sudo = root, once", "sudo runs just that one command as root, after your password."),
  "Least privilege", "Why not browse the web as root?", ["sudo", "least privilege"]),
 ("k_ipa", "What is your computer's IP address? One command.", "ip a", ["1: lo: inet 127.0.0.1/8", "2: eth0: link/ether 08:00:27:3c:1a:9e", "   inet 192.168.1.23/24"], [2],
  ("Every interface", "ip a lists every network interface.", "MAC address", "link ether is the hardware MAC address.", "Your IP", "inet shows your IP and subnet: 192.168.1.23 slash 24."),
  "ip a (the inet line)", "Is 192.168.1.23 public or private?", ["ip address"]),
 ("k_pskill", "A program froze. How do you stop it from the terminal?", "ps aux | grep firefox; kill 4321", ["kali 4321 98.0 firefox", "Terminated  firefox"], [0, 1],
  ("ps lists processes", "ps aux lists every running process with its ID.", "Find the PID", "grep filters to firefox: process 4321.", "kill sends a signal", "kill 4321 asks it to stop."),
  "ps to find the PID, kill to stop it", "kill vs kill -9: what's the difference?", ["linux processes"]),
 ("k_grep", "50,000 log lines. Count failed logins in one second.", "grep 'Failed password' /var/log/auth.log | wc -l", ["317"], [0],
  ("grep finds lines", "grep prints only lines that match a pattern.", "wc counts them", "The pipe sends them to wc, which counts.", "Someone is guessing", "317 failed logins: time to block that address and use keys."),
  "grep + wc on auth.log", "Which tool can auto-block repeated failures?", ["grep", "log analysis"]),
 ("k_ssh", "How do admins control a server on another continent?", "ssh kali@192.168.1.50", ["ED25519 key fingerprint is SHA256:9xK...", "Are you sure you want to continue? yes", "kali@server:~$"], [0],
  ("Encrypted remote shell", "SSH gives an encrypted terminal on another machine.", "Check the fingerprint", "The first time, check the host key fingerprint: it stops man-in-the-middle.", "Port 22", "SSH uses port 22. Prefer keys over passwords."),
  "SSH (Secure Shell)", "Why are SSH keys safer than passwords?", ["ssh"]),
 ("t_sweep", "Which devices are on your Wi-Fi right now?", "nmap -sn 192.168.1.0/24", ["Nmap scan report for 192.168.1.1", "Nmap scan report for 192.168.1.23", "Nmap scan report for 192.168.1.40", "256 IP addresses (3 hosts up)"], [3],
  ("Host discovery", "nmap minus s n only checks which hosts are up, no port scan.", "All 256 addresses", "It checks every address on your home network.", "3 devices", "Three answered: router, you, and one more. Recognise it?"),
  "nmap -sn lists live hosts", "Found a device you don't know. What next?", ["nmap"]),
 ("t_sv", "nmap -sV on your own server: why should it worry you?", "nmap -sV 192.168.1.40", ["22/tcp open ssh  OpenSSH 7.2", "80/tcp open http Apache 2.4.18"], [1],
  ("Open ports", "nmap finds which ports are open.", "Versions", "Minus s V shows which software version runs on each.", "Old = patch it", "Old versions have known bugs. Update them first."),
  "It shows outdated versions to patch", "Why close ports you don't use?", ["nmap", "patching"]),
 ("t_allports", "nmap's default scan missed a service. Why?", "nmap -p- 192.168.1.40", ["22/tcp    open ssh", "8443/tcp  open https-alt"], [1],
  ("Top 1000 by default", "By default nmap scans only the 1000 most common ports.", "-p- = all 65,535", "Minus p dash scans every port.", "Found it", "A service on 8443 was hiding outside the default list."),
  "It was outside the top 1000 ports", "How many TCP ports exist?", ["nmap"]),
 ("t_os", "Can nmap guess an operating system?", "sudo nmap -O 192.168.1.40", ["Running: Linux 5.X", "OS details: Linux 5.4 - 5.15"], [1],
  ("Fingerprinting", "Each OS answers unusual packets a little differently.", "Compare", "nmap compares the answers with a database of fingerprints.", "Best match", "It reports the closest match."),
  "Yes: OS fingerprinting with -O", "TTL 64 or 128: which hints Windows?", ["nmap"]),
 ("t_nslookup", "What IP address is behind a website name?", "nslookup example.com", ["Server: 192.168.1.1", "Non-authoritative answer:", "Name: example.com", "Address: 93.184.215.14"], [3],
  ("Ask DNS", "nslookup asks your DNS server to translate a name.", "From a cache", "Non authoritative means the answer came from a cache.", "The IP", "The Address line is where your browser connects."),
  "nslookup returns the IP (A record)", "Which record type lists mail servers?", ["nslookup", "dns"]),
 ("t_dig", "Which servers receive a domain's email?", "dig MX gmail.com +short", ["5 gmail-smtp-in.l.google.com.", "10 alt1.gmail-smtp-in.l.google.com."], [0],
  ("MX records", "MX records list a domain's mail servers.", "Lower = first", "The number is priority: lower is tried first.", "Check email security", "Defenders also check SPF and DMARC records to stop spoofed email."),
  "The MX records", "What do SPF records prevent?", ["dig", "dns"]),
 ("t_whois", "A link from 'paypa1-login.com'. Who registered it, and when?", "whois paypa1-login.com", ["Creation Date: 2026-12-01", "Registrar: Some-Registrar Inc.", "Registrant: REDACTED"], [0],
  ("Registration record", "whois shows when and through whom a domain was registered.", "Days old", "Created days ago, with a one instead of an l.", "Phishing sign", "A brand new look-alike domain is a classic phishing sign."),
  "A days-old look-alike domain: phishing", "Spot the trick in paypa1?", ["whois", "phishing"]),
 ("t_trace", "How many routers does your packet cross to reach a website?", "traceroute example.com", [" 1  192.168.1.1  1.2 ms", " 2  10.20.0.1   6.8 ms", " 3  * * *", " 4  93.184.215.14  41 ms"], [0, 3],
  ("TTL 1, 2, 3", "traceroute sends packets with TTL 1, then 2, then 3.", "Routers reply", "Each router that drops one replies, revealing itself.", "The path", "You see every hop and its delay. Stars: no reply."),
  "Each line is one router hop", "Which IP header field makes this work?", ["traceroute", "ttl"]),
 ("t_ping", "'ping google.com': what actually travels?", "ping -c 3 google.com", ["64 bytes: icmp_seq=1 ttl=117 time=18 ms", "3 packets transmitted, 3 received, 0% packet loss"], [0, 1],
  ("Echo request", "ping sends an ICMP echo request.", "Echo reply", "The server replies, and ping measures the round trip.", "Reachable", "Zero percent loss: reachable."),
  "ICMP echo request and reply", "Can a site block ping yet still load?", ["ping", "icmp"]),
 ("t_wireshark", "Why does a packet sniffer make HTTP dangerous on open Wi-Fi?", "tshark -Y http.request", ["GET /login HTTP/1.1  Host: shop.example", "POST /login  (form data visible)"], [1],
  ("Capture packets", "Wireshark captures every packet your network card sees.", "Filter", "A filter keeps only web requests.", "HTTP is plain text", "Over plain HTTP, the form data is readable. HTTPS encrypts it."),
  "HTTP is unencrypted; HTTPS fixes it", "How do you check a site uses HTTPS?", ["wireshark", "sniffer"]),
 ("t_tcpdump", "How do admins watch traffic on a server with no screen?", "sudo tcpdump -i eth0 port 53 -c 2", ["192.168.1.23 > 192.168.1.1.53: A? example.com", "192.168.1.1.53 > 192.168.1.23: A 93.184.215.14"], [0, 1],
  ("Command-line sniffer", "tcpdump captures packets in the terminal.", "Port 53 = DNS", "Here only DNS traffic on port 53.", "Question, answer", "You see the DNS question and its answer."),
  "tcpdump", "Which tool opens a tcpdump capture file?", ["tcpdump"]),
 ("t_arpscan", "List every device on your LAN with its maker. One command.", "sudo arp-scan -l", ["192.168.1.1   TP-LINK", "192.168.1.40  Raspberry Pi", "192.168.1.77  Apple"], [1],
  ("ARP to every IP", "arp scan asks every local address for its MAC.", "MAC shows the maker", "The first half of a MAC address identifies the manufacturer.", "Spot strangers", "A device you never bought? Investigate."),
  "arp-scan -l", "Why can't ARP cross a router?", ["arp"]),
 ("t_exif", "Your posted photo revealed your home address. How?", "exiftool IMG_2041.jpg | grep GPS", ["GPS Latitude  : 12 deg 58' 18.00\" N", "GPS Longitude : 77 deg 35' 40.00\" E"], [0, 1],
  ("Hidden metadata", "Phone photos store hidden EXIF data.", "Including GPS", "Including the exact GPS coordinates where it was taken.", "Strip it", "Turn off location for the camera, or strip metadata before sharing."),
  "EXIF GPS metadata in the photo", "Do social apps strip EXIF? Always?", ["exif", "privacy", "osint"]),
 ("t_hashid", "How do you check a downloaded file wasn't tampered with?", "sha256sum kali.iso", ["3f6c1b…e29a  kali.iso", "matches the official SHA256SUMS"], [1],
  ("Hash the file", "sha256sum computes the file's fingerprint.", "Compare", "Compare it with the hash published on the official site.", "Same = untouched", "If they match, the file wasn't changed."),
  "Compare its SHA-256 with the official one", "What if one byte changes?", ["hashing", "integrity"]),
]


def build():
    return [term(*x) for x in T]
