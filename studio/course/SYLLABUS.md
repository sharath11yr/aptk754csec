# Cyber security: the playlists that are really required, in order
1. **Linux for Cyber Security** (written, being rendered and published): the system almost every server runs on
2. **Networking for Cyber Security** (written, being rendered): IP, ports, TCP, DNS, HTTP, packets, Wireshark
3. **Security Basics** (started): threats, risk, passwords, access, common attacks and how to stop them
4. Cryptography: hashing, encryption, certificates, HTTPS
5. Web Security: how websites work, then the OWASP Top 10 and the fix for each one
6. Windows and Active Directory Security
7. Python for Security
8. Ethical Hacking in a legal lab: scan, find, test, report
9. Defence and SOC work: logs, alerts, SIEM, incident response
10. Malware and Digital Forensics
11. Cloud Security
12. Jobs, certificates and interview questions

# Playlist 1: Linux for Cyber Security (one topic, one video; 5 or more reels each)
**How Linux works**
1. What is Linux? (made: lx01) 2. What really happens when you type a command (made: lx02) 3. Terminal, shell and prompt: what each part means (made: lx03) 4. Install Linux safely in a virtual machine (made: lx04) 5. How Linux starts: from power button to login (made: lx05)
**Files and folders**
6. The Linux folder tree: why everything starts from / (made: lx06) 7. pwd and cd: how the shell knows where you are (made: lx07) 8. ls: how Linux lists a folder (made: lx08) 9. mkdir, touch, rmdir (made: lx09) 10. cp and mv: what really moves on the disk (made: lx10) 11. rm: where does a deleted file go? (made: lx11) 12. cat, less, head, tail (made: lx12) 13. nano and vim (made: lx13) 14. Inodes, hard links and soft links (made: lx14) 15. find and locate (made: lx15) 16. man and --help (made: lx16)
**Text, the power of the shell**
17. Input, output and error: > >> 2> (made: lx17) 18. Pipes: how two programs talk (made: lx18) 19. grep (made: lx19) 20. sort, uniq, wc, cut (made: lx20) 21. sed and awk (made: lx21) 22. Variables, PATH and environment (made: lx22)
**Users and permissions**
23. Users, groups and /etc/passwd (made: lx23) 24. Passwords and /etc/shadow (made: lx24) 25. Reading rwx (made: lx25) 26. chmod (made: lx26) 27. chown and umask (made: lx27) 28. root, su and sudo (made: lx28) 29. SUID, SGID and the sticky bit (made: lx29)
**Programs and the system**
30. What is a process? ps and top (made: lx30) 31. Signals: kill, Ctrl C, Ctrl Z (made: lx31) 32. Services and systemd (made: lx32) 33. Installing software: apt and packages (made: lx33) 34. cron: jobs at a fixed time (made: lx34) 35. Disks, mount and df (made: lx35) 36. Logs and journalctl (made: lx36)
**Network**
37. ip, ping and what they send (made: lx37) 38. Ports and ss (made: lx38) 39. SSH and keys (made: lx39) 40. curl and wget (made: lx40) 41. The firewall: ufw and nftables (made: lx41)
**Scripts and security**
42. Your first bash script (made: lx42) 43. If, loops and functions (made: lx43) 44. Reading a login attack from logs (made: lx44) 45. Hardening a Linux server step by step (made: lx45) 46. tar, gzip and rsync (made: lx46) 47. Special permissions: ACLs and capabilities (made: lx47) 48. AppArmor and SELinux (made: lx48) 49. auditd: who touched this file? (made: lx49) 50. Containers: how Docker works inside Linux (made: lx50) 51. Kernel modules and rootkits (made: lx51) 52. Linux project: build, protect and monitor one server (made: lx52)

# Playlist 2: Networking for Cyber Security (files nw01 ..., one topic, one video; 6 reels each)
**The big picture**
1. What is a network? (made: nw01) 2. What happens when you open a website (made: nw02) 3. Packets: why everything is cut into pieces (made: nw03) 4. Layers: OSI and TCP/IP without fear (made: nw04) 5. Cable, light and radio: how a bit travels (made: nw05)
**Inside your building**
6. MAC addresses and Ethernet (made: nw06) 7. How a switch works (made: nw07) 8. ARP: who has this address? (made: nw08) 9. ARP spoofing, and how to stop it (made: nw09) 10. How wifi works (made: nw10) 11. Wifi security: WPA2, WPA3 and open wifi (made: nw11) 12. VLANs: one switch, many networks (made: nw12)
**Addresses and ways**
13. IPv4 addresses (made: nw13) 14. Subnet masks and CIDR (made: nw14) 15. Private addresses and NAT (made: nw15) 16. DHCP: how you get an address (made: nw16) 17. The gateway and routing (made: nw17) 18. BGP: how the internet finds its way (made: nw18) 19. ICMP: ping and traceroute (made: nw19) 20. IPv6 (made: nw20)
**Doors and conversations**
21. Ports and sockets (made: nw21) 22. TCP: the three-way handshake (made: nw22) 23. TCP: nothing gets lost (made: nw23) 24. UDP and QUIC (made: nw24)
**Names, web and mail**
25. DNS step by step (made: nw25) 26. DNS attacks and DNS security (made: nw26) 27. HTTP: what the browser really says (made: nw27) 28. HTTPS and TLS (made: nw28) 29. E-mail: SMTP, SPF, DKIM, DMARC (made: nw29) 30. Proxies, load balancers and CDNs (made: nw30)
**Look inside**
31. Wireshark: your first capture (made: nw31) 32. tcpdump on a server (made: nw32) 33. nmap, with permission (made: nw33)
**Defence**
34. Firewalls and the DMZ (made: nw34) 35. VPN and WireGuard (made: nw35) 36. Finding attacks in the network: IDS and IPS (made: nw36) 37. DDoS: how it is stopped (made: nw37) 38. Segmentation and zero trust (made: nw38) 39. Network trouble: find the fault step by step (made: nw39) 40. Project: build a small safe network, and find the attack in the recording (made: nw40)

# Playlist 3: Security Basics (files sb01 ..., one topic, one video; 6 reels each)
**The big picture**
1. What is cyber security? Secret, correct, there when you need it (made: sb01) 2. Threat, weakness, risk: what do I repair first? (made: sb02) 3. Who attacks, and why (made: sb03) 4. How an attack goes, step by step (made: sb04) 5. The attack surface: everything that has a door (made: sb05)
**Passwords and logins**
6. How passwords get lost (made: sb06) 7. A good password: length beats tricks (made: sb07) 8. Password managers (made: sb08) 9. The second factor: SMS, app, key (made: sb09) 10. Passkeys (made: sb10) 11. One leak, many accounts: credential stuffing (made: sb11)
**Who may do what**
12. Who are you, and what may you do? (made: sb12) 13. Least privilege and roles (made: sb13) 14. "Log in with ...": single sign-on (made: sb14) 15. New people, leaving people, insiders (made: sb15)
**People**
16. Social engineering: why clever people fall for it (made: sb16) 17. Phishing: read a mail like a detective (made: sb17) 18. Calls, messages, OTP and payment tricks (made: sb18) 19. False voices and false videos (made: sb19)
**Attacks and how to stop them**
20. Malware: virus, worm, trojan, spyware (made: sb20) 21. Ransomware (made: sb21) 22. Updates, CVE and CVSS (made: sb22) 23. Zero-day (made: sb23) 24. Supply chain: the attack comes through a friend (made: sb24) 25. Doors, USB sticks and screens: physical security (made: sb25)
**Your devices**
26. Phone security (made: sb26) 27. Laptop and browser 28. Cloud accounts and shared links
**Defence**
29. Backups: 3-2-1 30. Defence in depth 31. The first hour after an attack 32. Law and permission: what you may do, and what not 33. Privacy: whose data is it? 34. Rules and frameworks: NIST CSF, ISO 27001 35. Project: a security check for a small shop

# Upload plan (checked December 2026)
- YouTube allows about 100 uploads a day through the API, in their own allowance. The other 10,000 credits a day pay for everything else: delete 50, change to public or schedule 50, add to a playlist 50. The day starts again at 13:30 IST (12:30 in US summer time).
- Pace the owner asked for (23 December 2026): 2 long lessons and 3 reels a day, reels on YouTube and Instagram. The first sample (lesson 1) is approved. Quality comes before speed: a lesson that is not ready waits.
- Production line: course_queue.py starts the next lesson of queue.json by itself; only checked lessons are put in queue.json.
- New videos are always uploaded first; deleting old ones only uses credits that are left over.
- Everything is uploaded private. Nothing goes public until the owner says yes.
