# Real applications of the course
Every lesson brings 2 to 3 new ones, and none is used twice (a short mention is fine). Every claim is checked on a reliable source before it is recorded.

| Lesson | Applications | Checked on |
|---|---|---|
| 1 What is Linux? | web server and its log, Android app users (a game can't read the bank app), password attack in the log | see the lesson |
| 2 Type a command | shop scanner that is a keyboard; Amazon S3, 28 February 2017: one wrong input; a web server that runs whoami raises an alarm | Zebra scanner manuals; aws.amazon.com/message/41926; Elastic rule "Suspicious Child Execution via Web Server" |
| 3 Terminal, shell, prompt | text screen of a travel agent (AN20DECDELBOM); GitLab, 31 January 2017: the wrong database machine; the web server's account has no shell (nologin) | Amadeus command guides; GitLab postmortem; CIS benchmark (Tenable) |
| 4 Virtual machine | Linux Mint website, February 2016: download link to a changed ISO; renting a cloud server; opening a strange file in a VM without network | news reports quoting the Linux Mint blog; AWS EC2 documentation; Zeltser / SANS lab guides |
| 5 How Linux starts | rear camera of a car (US rule: picture within 2.0 seconds); phone checks every step of its start (verified boot); 19 July 2024: 8.5 million Windows computers crashed at the start | FMVSS 111 S5.5.3; Android Verified Boot documentation; CrowdStrike and Microsoft reports |
| 6 Folder tree | factory reset of a phone (/system stays, /data is emptied); a log that fills the disk stops the website; defenders watch programs in /tmp | Android partitions documentation; CIS benchmark (separate /var/log, noexec); Elastic rules for world-writable folders |
| 7 pwd and cd | backup script that works by day and fails at night (relative path, started by a timer); Steam for Linux, January 2015 (empty variable, delete from the root); Apache, October 2021: path traversal with ../ | cron starts in the home folder (tested); Steam for Linux issue on GitHub and news reports; CVE-2021-41773 and Apache 2.4.51 notes |
| 8 ls | .nomedia: pictures the Android gallery does not show; .git folder open on about 4,500 of 1 million popular websites; a defender reads ls -lat /tmp (hidden name, can be started, owner is the web server) | Android MediaStore documentation; Truffle Security; MITRE T1564.001 and Elastic rules |
| 9 mkdir, touch, rmdir | WordPress makes a folder for every year and month, programs may not start in it; /run/reboot-required on Ubuntu; changed file times (timestomping) and the change time of the kernel | WordPress media settings and hardening guides; Ubuntu Livepatch documentation; MITRE T1070.006, tested with stat |
| 10 cp, mv | Chrome writes .crdownload and renames it when the last byte is there; a website is switched with one rename; 100 new file endings in one second by one program is the alarm for ransomware | Chromium code review; Deployer (mv -T); Elastic detection rule |
| 11 rm | Toy Story 2 at Pixar about 1998: about 90 % of the files gone, the backup had stopped working, a copy at home saved it; 159 used disks, 42 % with private data; a deleted log that is still open keeps the disk full (lsof +L1) | Pixar's own retelling (Oren Jacob, Galyn Susman); Blancco and Ontrack study 2018-19, Apple Platform Security; Red Hat knowledge base |
| 12 cat, less, head, tail | docker logs --follow in the first minutes of a sale; an uploaded picture that is really a program (first bytes, file); escape sequences that hide log lines | Docker docs; Black Hat 2023 (STÖK); own tests with cat -v and less |
| 13 nano and vim | vim .swp files with passwords on about 750 of the top million websites; visudo copies, checks, replaces; text saved by vim -r after a crash | Hanno Böck 2017; visudo(8); own test |
| 14 inodes, hard links, soft links | backups that share files with hard links; no space left although the disk has space (inodes used up); the symlink trap in /tmp and fs.protected_symlinks | rsync docs, Ubuntu security docs, own tests |
| 15 find by name, size and time; locate | Debian and Ubuntu clean PHP sessions every 30 minutes; list of all SUID programs with find; changed files after a break-in, web shells | Debian php-defaults source; CIS items at Tenable, Elastic rule; NSA/ASD web shell guide 2020 |
| 16 man pages, --help, sections, man -k | killall means something else on Solaris; fake robot checks that ask you to paste a command (ClickFix); cp -n warning in new coreutils | killall(1); Microsoft security blog Aug 2025; own test |
| 17 three channels, > >> 2> and 2>&1, /dev/null | nginx container logs linked to stdout and stderr; GitLab 2017, backup errors nobody saw; append-only log with chattr +a | Docker docs; GitLab postmortem; MITRE T1070.002, own test |
| 18 pipes, both run at once, 64 KB buffer, pipefail, xargs | list of attackers and fail2ban; backup through a pipe that says 0 with a 45-byte file; a server that detects curl into bash | own tests; published detection research; McIlroy memo 1964, Thompson 1973 |
| 19 grep and patterns | search for Log4Shell (jndi) in logs, and its hidden forms; 23.8 million new secrets in public code in 2024; tail -f with grep as a live alarm | Neo23x0, Qualys; GitGuardian 2025; own test |
| 20 sort, uniq, wc, cut, comm | 15,841 lost test results in England 2020; password spraying seen by another column; comm shows a new account | PHE reports (The Register, ICAEW); MITRE T1110.003; own test |
| 21 sed and awk | hide the last part of IP addresses in a log, as Google Analytics did; bytes for every computer show who carries data out (example); the same change on 100 servers with -i.bak and diff | Google Analytics help; own tests; gawk manual (history) |
| 22 variables, export, PATH, .bashrc | one program with different environment variables (docker -e); Codecov 2021, stolen environment, found by a checksum; sudo with secure_path and env_reset | Docker and postgres docs; Codecov security update; sudoers(5), own test, MITRE T1574.007 |
| 23 users, UID, groups, usermod -aG | Android gives every app its own UID; the docker group has root rights; a second account with UID 0 | source.android.com; Docker docs; own tests |
| 24 hash, salt, slow hash, shadow fields | LinkedIn 2012, fast hash without salt; Pwned Passwords asks with only 5 signs of the hash; locked accounts, SSH keys and the empty field | press reports (the 90 % in 72 hours is the claim of LeakedSource); HIBP API docs; own measurements |
| 25 ten signs, file and folder, first fit decides | SSH refuses a key that others can read; Ubuntu home folders closed since 21.04; a shared web folder with x but without r | OpenSSH message (Red Hat, Baeldung); Ubuntu blog February 2021; own tests |
| 26 chmod with letters and numbers, big X | website uploads with 777; a download has no x; a research link that opened 38 TB for nearly 3 years | Sucuri, Wordfence, Kinsta guides; own test; Wiz 2023, Engadget, TechCrunch |
| 27 owner, chown, umask | a container with UID 999 and a folder of UID 1000; a backup file open for everybody, umask 077 first; files without an owner, find -nouser | Docker forum, Dash0; own umask tests; CIS checklists |
| 28 root, su, sudo, sudoers, visudo | Ubuntu has no usable root password; the sudo log says who did what; a rule for vim gives a root shell, sudoedit instead | Ubuntu RootSudo page and server docs; sudo(8), sudoers(5); own test |
| 29 SUID, SGID on folders, sticky bit | PwnKit CVE-2021-4034, May 2009 to January 2022; first help without an update: chmod 0755 pkexec; ping from SUID to one single right | Qualys, Kudelski, CERT-EU; Fedora change page, Arch bug; own tests |
| 30 process, PID, time slices, ps, top, load | the miner kdevtmpfsi with a nearly right name; a password in a command line is visible in ps; a deleted program copied back from /proc | Trend Micro; MySQL manual; own tests |
| 31 signals, TERM and KILL, fg and bg, nohup, tmux | docker stop waits 10 seconds (Kubernetes 30), then KILL; nginx reads new settings on HUP; the kernel kills when memory is full, exit code 137 | Docker, Kubernetes and nginx docs; Percona, PostgreSQL lists; own tests |
| 32 services, systemctl, unit file, journalctl -u | automatic restart and its limit of 5 starts in 10 seconds; a service in a cage, systemd-analyze security from 9.0 to 7.7; a malicious service that starts with every boot | systemd man pages; own test; MITRE T1543.002 (Rocke, TeamTNT) |
| 33 packages, update and upgrade, chain of trust | the xz backdoor of 2024 (CVE-2024-3094); Equifax 2017, a repair that was not installed; a false package name, pupeter | Debian SecureApt and apt-secure(8); Openwall post; FTC, House report; The Register November 2024; Ubuntu server docs |
| 34 five fields, crontab, why it fails at night, flock | certbot looks twice a day at the certificate; the miner Kinsing comes back every minute through crontab; a silent backup, an ok ping to another machine | Debian certbot.cron.d, letsencrypt.org; MITRE S0599, Akamai; crontab(5) |
| 35 partition, file system, mount, df and du, fstab | a deleted log that is still open fills the disk (lsof +L1); /tmp where nothing can start; a stolen laptop and LUKS | Red Hat KB 2316; CIS items at Tenable; own data |
| 36 journalctl, /var/log, reading one line, logrotate, last | logs sent to another machine before the attacker deletes them; 14 days unnoticed (M-Trends 2026, for 2025), so keep logs longer; Twitter May 2018, passwords in an internal log | MITRE T1070; Mandiant M-Trends; Twitter statement |
| 37 ip addr, gateway, private addresses, ping, TTL | find the broken place in 4 steps; Facebook outage of 4 October 2021; firewalls that do not answer ping | Cloudflare blog, ThousandEyes; RFC 1918; cloud docs |
| 38 ports, listening, ss -tulpn, 127.0.0.1 and 0.0.0.0, nc | MongoDB January 2017, more than 20,000 emptied databases; address already in use; bash that talks to a stranger | Trend Micro, Sophos, Rapid7, Duo; own tests |
| 39 the tunnel, known_hosts, key pair, signature, scp | GitHub changed its RSA host key on 24 March 2023; a stranger's line in authorized_keys; password login off | github.blog; MITRE T1098.004; Wikipedia and O'Reilly on Tatu Ylonen 1995 |
| 40 HTTP question and answer, 200 301 404 500, -L -f -O, wget -c, sha256sum | HandBrake for Mac, one download mirror changed 2 to 6 May 2017; a robot that watches a website with cron and curl -f; cloud address 169.254.169.254, Capital One 2019 | ESET, MacRumors, TidBITS, Malwarebytes, The Register; Fastly, Snyk, Wiz; own tests |
| 41 default deny, ufw in the right order, established, nftables | WannaCry 12 May 2017 through port 445; three rooms web, app, db; Docker ports go around ufw | US-CERT TA17-132A, Trend Micro; docs.docker.com packet filtering; nftables wiki |
| 42 shebang, chmod +x, variables, $1, quotes, set -euo pipefail | the iTunes 2.0 installer of November 2001, two missing quotation marks; Kyoto University, 14 to 16 December 2021: script replaced while running, undefined variables, 34 million files, 77 TB; the morning report | Slashdot, TidBITS, Mac Observer; Tom's Hardware, TechSpot, The Stack, SDxCentral; own tests |
| 43 if, exit code 0, tests, for, while read, functions | a disk guard for all servers; a small guard like fail2ban; 19 July 2024, one update for more than 8 million computers at once | CrowdStrike report; Microsoft blog; own tests |
| 44 count, from where, against whom, Accepted, what then, the story | password spraying, found by Microsoft in January 2024; a honeypot with about 20 million tries in about 100 days; new sign-in mails and impossible travel | Microsoft blog 25 January 2024; SANS Internet Storm Center; own example log |
| 45 nine steps: updates, user, keys, services, firewall, rights, copies, logs, measure | Mirai 2016, factory passwords on about 600,000 devices; Maersk June 2017, the one server in Ghana; CIS checklist and hardened images | USENIX Mirai paper, Cloudflare; Wired; cisecurity.org, Ubuntu |
| 46 tar, gzip, rsync, slash, dry run, mirror and backup | Debian mirrors are filled with rsync in two rounds; Docker image layers are tar files; open rsync server of a state office in Oklahoma, 3 TB, December 2018 | debian.org mirror guide, OCI image spec, UpGuard |
| 47 ACL, mask, capabilities, setcap, getcap | group adm may read the journal; Docker leaves 14 capabilities; python with cap_setuid as a hidden way back | systemd-journald man page, Docker docs, Elastic detection rule |
| 48 two guards, AppArmor paths, SELinux labels, DENIED | Android 4.3, 4.4, 5.0; runc CVE-2019-5736 stopped by SELinux; moved web page with the wrong label | source.android.com, Red Hat, Red Hat SELinux guide |
| 49 kernel as witness, watch rule, ausearch, auid | PCI DSS 12 months of logs; www-data starts a shell; five admins share root | PCI DSS 10.5.1, Sigma and Datadog rules, auditctl man page |
| 50 process with a wall: namespaces, cgroups, image | Google 2 billion containers a week, 2014; Tesla Kubernetes console, February 2018; same image for a team | Joe Beda GlueCon 2014, RedLock, own tests |
| 51 modules, how a rootkit filters answers, signatures, two views | kernel.org August 2011, 17 days; refused graphics driver with Secure Boot; Drovorub report August 2020 | kernel.org and LWN, Ubuntu, NSA and FBI |
| 52 plan, build, protect, watch, save and restore, break it | Netflix Chaos Monkey in working hours; a runbook; a project page for interviews | Netflix tech blog, ACM Queue, ITPro; own test |

Facts of lesson 2: fork, execve, getdents64, write, exit and wait seen with strace on a real machine; search order and 127 from the Bash manual (Command Search and Execution); key L = 38 from the Linux input key codes.
Facts of lesson 5: bootup(7) of systemd (firmware, boot loader, kernel, initrd, system manager, targets).
Facts of lesson 6: Filesystem Hierarchy Standard 3.0, hier(7); /bin -> usr/bin, /tmp drwxrwxrwt, /proc files of size 0 seen on a real machine.
Facts of lesson 7: cd and pwd are shell builtins, /proc/<pid>/cwd, cd in a child shell does not move the parent, cd .. at / stays at /, all tested on a real machine.
Facts of lesson 8: getdents64 once, one question for each name with -l (strace); hidden files began as a shortcut in ls (Rob Pike).
Facts of lesson 9: mkdir, touch (open with create, then utimensat), rmdir and a file with 0 blocks seen with strace and stat on a real machine.
Facts of lesson 10: cp writes new bytes and a new inode, mv in the same file system only calls rename, to another disk it copies and deletes; seen with strace and ls -i on a real machine.
Facts of lesson 11: rm calls unlink, the link count goes down, the blocks are free when no name and no open program is left; tested with small files in a scratch folder.
Facts of lesson 12: less shows -v style codes; tail reads only the end (size from the inode); own tests
Facts of lesson 13: vi 1976 by Bill Joy, ADM-3A keys; Ctrl+S / Ctrl+Q flow control; own tests of .swp and -r
Facts of lesson 14: inode numbers and link counts, ln, ln -s, df -i tested on this machine; rsync --link-dest from its documentation
Facts of lesson 15: find tests, -exec, -delete order, timing over 8,000 folders on this machine; locate from its manual
Facts of lesson 16: usage line signs, sections 1, 5 and 8, man -k and the cp -n warning tested on this machine
Facts of lesson 17: all redirections and noclobber tested on this machine; GitLab facts from its postmortem
Facts of lesson 18: sleep, buffer, pipefail and xargs tested on this machine
Facts of lesson 19: one million lines, options, patterns and exit codes tested on this machine
Facts of lesson 20: all outputs tested on this machine
Facts of lesson 21: all commands and the quote trap tested on this machine
Facts of lesson 22: fake ls, export and quotes tested on this machine
Facts of lesson 23: seven columns, UID ranges and usermod without -a tested on this machine
Facts of lesson 24: guesses per second (575,000, about 200, about 7) measured on this machine
Facts of lesson 25: owner with no rights, namei and folder rights tested on this machine
Facts of lesson 26: letters, sums, X and stat tested on this machine
Facts of lesson 27: umask 022, 027 and 077, chown refusal and cp -a tested on this machine
Facts of lesson 28: sudo rules, vim and sudoedit tested on this machine
Facts of lesson 29: 4755, 2775, 1777, big S and find -perm tested on this machine
Facts of lesson 30: 158 processes, load, ps with a password and /proc/PID/exe (deleted) tested on this machine
Facts of lesson 31: TERM, KILL, trap, 137 and HUP tested on this machine
Facts of lesson 32: unit file and security values tested on this machine
Facts of lesson 33: dpkg -L, dpkg -S and the signed lists tested on this machine
Facts of lesson 34: fields, PATH of cron and the percent sign from crontab(5), env -i tested on this machine
Facts of lesson 35: lsblk, df, du and a deleted open file tested on this machine
Facts of lesson 36: log lines and the clock example (UTC and India) checked
Facts of lesson 37: ping, TTL and light speed numbers checked
Facts of lesson 38: ss, nc and the address error tested on this machine
Facts of lesson 39: ssh-keygen and file rights checked
Facts of lesson 40: exit code 22, 301 page and sha256sum tested on this machine
Facts of lesson 41: ufw order and nft syntax checked in the docs
Facts of lesson 42: all scripts tested on this machine
Facts of lesson 43: 0 means yes, the file named 3 and the loops tested on this machine
Facts of lesson 44: own log of 419 lines, all commands tested on it
Facts of lesson 45: sshd -t and the order of steps checked
Facts of lesson 46: 300 files 6 MB, one change 24 KB, gzip sizes, slash and -n tested on this machine
Facts of lesson 47: ACL, mask, default entry, cp and cp -p, port 80 with setcap tested on this machine
Facts of lesson 48: not testable here (no AppArmor or SELinux in this kernel); commands and labels from the Ubuntu and Red Hat docs
Facts of lesson 49: audit is off in this kernel, so the entry on the screen is marked as an example; options from the man pages
Facts of lesson 50: unshare container, 4 ms start, own PID 1, 50 MB limit and exit 137 tested on this machine
Facts of lesson 51: no modules on this machine, so the lsmod screen is marked as an example; modules_disabled from the kernel docs
Facts of lesson 52: watch script tested; port 80 for the practice machine, 443 only with a certificate


# Networking for Cyber Security
| Lesson | Real applications | Sources |
|---|---|---|
| nw01 what a network is, LAN, internet, speed and delay | Target 2013: cooling company and cash desks in one network; Tonga January 2022, one cable, 38 days; printer at home works without internet | Senate Commerce Committee report 2014, Krebs; Cloudflare, Euronews; own test |
| nw02 the seven steps behind a click | Facebook 4 October 2021, almost six hours; login page of a cafe wifi (generate_204); a slow shop in the Network tab | engineering.fb.com, ThousandEyes; Mozilla docs, RFC 8910; browser tools |
| nw03 packet, header, MTU, loss | VPN where only big pages hang; video call against download; what a defender sees without opening the envelope | RFC 2923; own test; own capture |
Facts of nw01: first message LO, 29 October 1969 (UCLA, Kleinrock); light in glass about 200,000 km per second
Facts of nw02: order of DNS, TCP, HTTP seen in an own capture; the times on the screen are marked as an example
Facts of nw03: 1,000,000 byte photo = about 700 packets of at most 1514 bytes; ping 1472 passes, 1473 is refused at MTU 1500; tested on this machine

| Lesson | Real applications | Sources |
|---|---|---|
| nw04 one packet of 137 bytes, four and seven layers | fault from the bottom to the top (ip link, ping, nc); firewall on layer 4 lets a layer 7 attack through; cable, wifi, 5G under the same browser | own capture (14+20+32+71); IEEE Spectrum on OSI |
| nw05 copper, glass, air, signal and noise | sea cables: 150 to 200 faults a year; slow wifi in a big house; open socket in a waiting room (802.1X) | ITU, ICPC, UN News; Cat5e/Cat6 limits from cable makers |
| nw06 MAC, Ethernet frame, broadcast | shops that followed phones (Nomi); MAC filter is no lock; unknown device in the wifi list | FTC 2015, Apple private address, own lab |
| nw07 switch table, loop, spanning tree, port security | hospital in Boston, 4 days with paper; a cable under the desk; mirror port | CIO magazine 2002, own lab (204,330 frames in 1 s, spanning tree, ageing 300 s) |
| nw08 ARP question and answer, table, INCOMPLETE | printer and laptop with one address; list of own devices; server that takes over (gratuitous ARP) | RFC 826, own lab (42 bytes, 0.525 / 0.053 ms) |
| nw09 false ARP answers, seen by the victim; ARP inspection | one infected server changed hundreds of sites; school network; work in a cafe | SANS ISC diary 6001 (2009), own closed lab (3 of 3 packets, guard dropped 1 frame) |
| nw10 beacons, channels, one at a time | iPhone show 2010 with 570 wifi boxes; a full lecture hall; position inside a building | Engadget and Wired 2010; own knowledge of 802.11 |
| nw11 WPA2, WPA3, evil twin | TJX 2005 to 2007, 45.7 million cards; airport wifi in Australia (7 years 4 months, 28 Nov 2025); OPCW car, April 2018 | FTC, AFP, Dutch ministry of defence |
| nw12 VLAN, tag, rules between them | fish tank of a casino (Darktrace 2018); Target partner; plan for an office with 30 people | Darktrace report, Senate report, own lab (42 to 46 bytes) |
| nw13 IPv4, parts, special addresses | the farm in Kansas (MaxMind, 600 million addresses); whois and abuse address; price of a public address in the cloud | Fusion 2016, AWS price list ($0.005 an hour) |
| nw14 subnets in four steps | /28 or /2 in a firewall rule; two companies with the same addresses; a cloud subnet that is too small | AWS docs (5 reserved), own lab |
| nw15 private addresses, NAT table, port forwarding | family with 20 devices and a full table; thousands behind one address (carrier NAT); camera with an open door | RFC 1918, RFC 6598, Europol, own lab (port 50000 became 7865) |
| nw16 DHCP, lease, false server, snooping | cafe wifi full at 11 o'clock; reserved printer address; old router from home in the office | RFC 2131, own closed lab (3 of 5 wrong, with guard 0 of 5, 15 dropped); Leviathan (TunnelVision, May 2024) |
| nw17 gateway, table, exact match, loop | laptop with cable and wifi; shop with fibre and mobile; split tunnel of a VPN | own lab with four routers (1 ping seen 47 times; /22, /24, /25 test) |
| nw18 BGP, hijack, RPKI | Facebook 4 Oct 2021; Rogers 8 July 2022 (12 million, 14 hours to the cause); wallet attack April 2018 | RIPE NCC case study (YouTube 24 Feb 2008), engineering.fb.com, CRTC/Xona report, Internet Society, own closed lab (94 ms; ROA check rejects it) |
| nw19 ping, traceroute, TTL | a loose cable found by ear (ping -a); whose fault is the lag (mtr); data hidden in ping | page of Mike Muuss (1983), own lab with four routers |
| nw20 IPv6 | phones in India (about 7 of 10); firewall only for IPv4; Windows hole August 2024 (CVE-2024-38063) | Google 50 % on 28 March 2026, Internet Society Pulse, Microsoft |
| nw21 ports and sockets | open databases January 2017; one server with three websites; beacon on port 443 | own lab (open, refused, 3 s silence; ports 56166, 56182, 56196) |
| nw22 TCP handshake, SYN flood | Panix, 6 September 1996; four pictures of a fault; Mumbai to Virginia | Alexis Rosen (DIMACS, NANOG 1996), own closed lab (9 half greetings: 0 of 5; with SYN cookies 5 of 5) |
| nw23 TCP reliability | Berkeley October 1986 (32 kbit/s to 40 bit/s); window over a long way (2.6 Mbit/s); bad cable with nstat | Jacobson 1988, own lab (5 million bytes with 5 % loss) |
| nw24 UDP, QUIC, amplification | GitHub 28 February 2018 (1.35 Tbit/s); is your server a helper; YouTube on the train | US-CERT TA14-017A (54, 557, 51,000), SIGCOMM 2017 paper (15.3 and 18.0 %), own lab (951 of 1000) |
| nw25 DNS | Amazon 20 October 2025 (empty record); moving a website with TTL; Dyn 21 October 2016 | AWS report via InfoQ and The Register, own lab with root, .example and shop (1.4 ms) |
| nw26 attacks on DNS, DNSSEC | Sea Turtle 2017 to 2019; names of the CDC 2025 (forgotten CNAME); SolarWinds 2020 | Cisco Talos, CISA ED 19-01, Infoblox, own closed lab (SERVFAIL, "signature crypto failed") |
| nw27 HTTP | Firesheep October 2010 and Facebook HTTPS; First American May 2019 (885 million documents); reading 403, 404, 502, 503 | web search, own closed lab |
| nw28 HTTPS, TLS | Starlink April 2023 (expired certificate); DigiNotar 2011; check a server with curl -v | web search, Let's Encrypt, own closed lab (own CA, three errors) |
| nw29 e-mail | Google and Facebook false bills 2013 to 2015; Gmail sender rules February 2024; the way to p=reject | US justice department, FBI IC3 2025, Google, own lab (DKIM pass and fail) |
| nw30 proxy, load balancer, CDN | Fastly 8 June 2021; Netflix boxes at the providers; Steam 25 December 2015 (wrong cache rule) | Fastly statement in The Register, Netflix Open Connect, Valve statement, own lab |
| nw31 Wireshark | slow network or slow program; beacon every second; Google Street View wifi 2008 to 2010 | Attorney General press releases 2013, wireshark.org, own recording of 1,075 packets |
| nw32 tcpdump | Heartbleed April 2014 and stored packets; before and behind a firewall; error at 02:14 | study of 2014 (Computerworld), tcpdump README, own lab |
| nw33 Nmap | two testers arrested in Iowa September 2019; Aliquippa waterworks November 2023; new door on Tuesday | Krebs, SC World, CISA AA23-335A, own lab |
| nw34 firewall, DMZ | Bangladesh Bank February 2016; CVE-2024-3400 in firewalls, April 2024; the rule "temporary" | news of the investigation, Palo Alto advisory, own lab with three zones |
| nw35 VPN, WireGuard | Colonial Pipeline May 2021 (old account); two offices, router to router; the hotel, honestly | hearing reports 2021, wireguard.com, own tunnel recorded on both sides |
| nw36 IDS, IPS | Cliff Stoll, 75 cents, 1986; Equifax 2017, the certificate of the inspection box; McAfee DAT 5958, April 2010 | House report 2018, CISA alert 2010, own recording in Suricata |
| nw37 DDoS | Estonia 2007; 7.3 Tbit/s in May 2025; HTTP/2 Rapid Reset 2023; PowerOFF 2024 | Cloudflare, Google, NCA, CFR, own lab with a limit |
| nw38 segmentation, zero trust | Google BeyondCorp; Norsk Hydro March 2019; Uber September 2022 | Google Security Blog, Microsoft report on Hydro, InfoQ and Dark Reading, own lab (20 ways to 0) |
| nw39 finding a fault | the 500-mile e-mail (Trey Harris); no printing on Tuesdays (Ubuntu 2008); an office without a name server | ibiblio.org/harris, Launchpad 255161, own lab with all four messages and the MTU of the tunnel |
| nw40 project | British Airways 2018 (two months unnoticed); 14 days on average, Mandiant M-Trends 2026; your own project page | ICO, M-Trends 2026, CERT-In directions 2022, own recording of 6,675 packets |

# Security Basics
| Lesson | Real applications | Checked with |
|---|---|---|
| sb01 secret, correct, there | Strava heatmap January 2018; false AP tweet 23 April 2013 (Dow 143 points); fire at OVHcloud 10 March 2021 (3.6 million websites, backup in the same building) | NPR, CBS, Netcraft, Datacenter Dynamics; own test with sha256sum |
| sb02 threat, weakness, risk | about 6 % of all published weaknesses ever seen attacked; Merck and its insurers 2017 to 2024; Baltimore May 2019 (76,000 asked, 18 million damage) | Cyentia/FIRST, CSO Online, SecurityWeek, The Record, Engadget; the shop table is our own estimate |
| sb03 who attacks | Conti chats February 2022; GTA 6 clips from a hotel room 2022; Bybit February 2025 (1.5 billion dollars) | Check Point Research, Krebs, PC Gamer, FBI PSA250226, SecurityWeek |
| sb04 steps of an attack | Irish health service 2021 (8 weeks); Change Healthcare February 2024 (9 days, no second factor); MITRE ATT&CK v19 with 15 tactics | PwC report, Irish Times, Witty testimony 1 May 2024, attack.mitre.org April 2026, Sophos |
| sb05 attack surface | Optus September 2022 (a door that was not used); Okta October 2023 (password in a private browser profile, 134 customers); the public list of certificates (crt.sh) | ACMA court papers (itnews, Cyber Daily), sec.okta.com root cause report, BleepingComputer; the company with 11 doors is an example |
| sb06 how passwords get lost | RockYou December 2009 (32 million as plain text, 290,731 times 123456); customers of Snowflake 2024 (about 165, oldest stolen login November 2020, no second factor); TV5Monde April 2015 (papers with passwords behind the reporter, after the attack) | The Register, Imperva; Mandiant UNC5537 report; CSO, phys.org (AFP) |
| sb07 a good password | Bill Burr, rules of 2003, regret in 2017; the Louvre, password LOUVRE in an audit of 2014 (no link to the theft shown); word list of the EFF with dice, six words | CTV, Engadget (WSJ); Liberation as quoted by RNZ, Tom's Hardware; eff.org/dice; NIST SP 800-63B-4; times are our own calculation with 10^10 guesses a second |
| sb08 password managers | LastPass 2022 (locked boxes stolen; 150 million dollars, link named by US investigators, the company sees no definitive proof); Troy Hunt March 2025 (no offer, about 16,000 addresses); false KeePass copies through adverts 2025 | Krebs; troyhunt.com, The Register; WithSecure, BleepingComputer |
| sb09 second factor | the account of the SEC on X, January 2024 (SIM swap in a shop, 14 months in prison); Cloudflare July 2022 (3 people typed it in, the key stopped it); Google study 2019 with numbers per kind | justice.gov; blog.cloudflare.com; security.googleblog.com; the expert of sb08 is only mentioned |
| sb10 passkeys | Mercari and Mercoin, Japan (4.4 s instead of 17 s, 82.5 % instead of 67.7 %); Microsoft ends its own SMS and voice codes for company accounts on 1 February 2027; FIDO Alliance 2026 (5 billion, 27 seconds) | engineering.mercari.com, fidoalliance.org; learn.microsoft.com; Passkey Index October 2026 |
| sb11 credential stuffing | 23andMe 2023 (about 14,000 accounts, data of millions of relatives, 2.31 million pounds); DraftKings November 2022 (almost 68,000 accounts, 300,000 dollars, 18 months in prison); Roku 2024 (576,000 accounts, second factor for all) | ico.org.uk; BleepingComputer, The Register; roku.com blog; calculation and log are examples |
| sb12 authentication and authorization | McHire 2025 (test account 123456, one number smaller, estimate up to 64 million, company: 5 records seen); Kia dealer page 2024 (dealer role without a check); OWASP Top 10 2025 number one | Malwarebytes, SecurityWeek, BleepingComputer; owasp.org |
| sb13 least privilege | Twitter July 2020 (more than 1,000 people with the tool, 130 accounts, 45 tweeted); Microsoft research storage link 2023 (38 TB, almost three years); Replit July 2025 (AI agent deleted a real database) | blog.x.com, Reuters; wiz.io; The Register, Fortune |
| sb14 single sign-on | Sign in with Apple 2020 (one missing check, 100,000 dollars reward); domains of closed startups 2025 (more than 100,000 for sale); Facebook 2018 (30 million tokens, 90 million logged out) | The Hacker News, Dark Reading; Truffle Security via SecurityWeek, TechCrunch; about.fb.com |
| sb15 joiners, leavers, insiders | IT company in Singapore 2022/23 (180 test servers, S$918,000); KnowBe4 July 2024 (false remote worker); Coinbase May 2025 (bribed support workers, 69,461 customers, 20 million dollars refused) | BleepingComputer, CNA; blog.knowbe4.com, Axios; Coinbase, The Register |
| sb16 social engineering | 297 USB sticks at the University of Illinois 2016 (98 and 45 percent); Clorox against Cognizant, lawsuit 2025 (disputed); Marks and Spencer April 2025 (nearly 7 weeks, about 300 million pounds) | research.google pub45597, elie.net; The Register, CSO; UK parliament, BleepingComputer |
| sb17 phishing | false bills to Facebook and Google 2013 to 2015 (about 120 million dollars); npm maintainer September 2025 (npmjs.help, 18 packages); Gmail rules since February 2024 (265 billion fewer unauthenticated mails) | The Register, NPR; The Hacker News; Dark Reading, blog.google |
| sb18 calls, codes, payments | QR stickers on parking machines (Orlando 2025, Mississauga 2026); UPI requests between people ended 1 October 2025; refund rule in Great Britain (88 percent, 173 million pounds) | clickorlando.com, mississauga.ca; Business Today, Angel One; psr.org.uk |
| sb19 false voices and videos | Arup, Hong Kong, January 2024 (15 transfers, about 25 million dollars); Ferrari July 2024 (the question about a book); EU AI Act article 50 since 2 August 2026; study with 529 people (73 percent) | Fortune, CFO Dive; Bloomberg, MIT Sloan; Goodwin, Ropes and Gray; PLOS ONE 0285333 |
| sb20 malware | BadBox 2.0 (more than 10 million TV boxes and similar devices, 2025); Emotet, January 2021 (about 1.6 million computers); Lumma, May 2025 (394,000 computers, about 2,300 addresses); ILOVEYOU May 2000 | blog.google, ic3.gov; eurojust.europa.eu, Dark Reading; blogs.microsoft.com; Purdue, Kaspersky |
| sb21 ransomware | KNP / Knights of Old 2023 (about 730 jobs, the firm already had money problems); Jaguar Land Rover September 2025 (about 5 weeks, more than 5,000 organisations, 1.9 billion pounds estimated); No More Ransom and the falling payment rate (28 percent in 2025) | The Record, Infosecurity Magazine; Cyber Monitoring Centre, The Record; Europol, The Register (Chainalysis) |
| sb22 updates, CVE, CVSS | Citrix Bleed CVE-2023-4966 (October 2023, Boeing Distribution); the CVE contract of 16 April 2025; NIST April 2026 (263 percent more entries from 2020 to 2025); KEV list (1,705 entries in September 2026) | cisa.gov, Tenable; The Register, SecurityWeek; nist.gov; SC World |
| sb23 zero-day | ToolShell July 2025 (about 400 servers); BLASTPASS September 2023 (Lockdown Mode); Project Zero (90 days, 60 from 2 February 2027); 90 zero-days used in 2025 | SecurityWeek, The Register; citizenlab.ca; projectzero.google, Help Net Security; Google Threat Intelligence |
| sb24 supply chain | 3CX March 2023 (caused by X_TRADER); Collins Aerospace MUSE September 2025 (Brussels: 140 of 276 flights); polyfill.io June 2024 (more than 100,000 websites) | Mandiant; Computer Weekly, TechRepublic; Sansec via BleepingComputer, Cloudflare |
| sb25 physical security | Unsaflok March 2024 (about 3 million hotel doors, 131 countries, 36 percent repaired then); Heathrow USB stick October 2017 (120,000 pounds); Lifespan laptop 2017 (20,431 patients, 1,040,000 dollars) | BleepingComputer; The Register; hhs.gov |
| sb26 phone | Gravy Analytics January 2025 (3,455 app names); Google 2025 (1.75 million apps stopped, 27 million bad apps outside the store); Stolen Device Protection and Identity Check | Malwarebytes, TechCrunch; blog.google; apple.com |
