"""Linux 33 - Installing software: apt and packages."""
from lesson import Lesson
L = Lesson(__file__, "lx33", "apt and packages", dict(
  title="apt and Packages: Where Linux Programs Come From | Linux for Cyber Security 33",
  playlist="Linux for Cyber Security",
  description="""On Linux, you don't search for a download on the internet. You type one line, and the program is there. But the file comes from a server that you don't know, often over a line that isn't even encrypted. Why can you trust it? In this lesson you follow a package the whole way.

In this lesson:
- What a package is, and what is in it
- apt update and apt upgrade: the difference that everybody mixes up
- Why installing one program brings ten others
- The chain of trust: from one signature to every file
- Where apt puts the files, and how to remove everything
- Real applications: a backdoor that was stopped by half a second, an update that nobody installed, and a name with one wrong letter
- Four common doubts, and three practice questions

Commands in this lesson: sudo apt update, apt upgrade, apt install, apt search, apt show, apt remove, apt purge, apt autoremove, dpkg -L, dpkg -S

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHO CHECKS", "YOUR DOWNLOAD?"], items=[dict(k="block", t="setup.exe", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="apt install", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'apt', 'apt update vs upgrade', 'linux packages', 'dpkg', 'xz backdoor', 'supply chain security', 'linux for beginners', 'learn linux', 'cyber security course']))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.0)], at=at, color=color, **k)
P = "asha@lab:~$"
line = lambda t, at, **k: dict(t=t, at=at, **k)
cmd = lambda t, at, **k: dict(t=t, p=k.pop("p", P), at=at, type=True, **k)
lap = lambda lines, at="0", x=0, y=-1.7, s=1.12, **k: dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 56), lines=lines, **k)



clean = lambda f: (lambda *a, **k: f(*a, **{x: y for x, y in k.items() if y is not None}))
T, B, G = clean(T), clean(B), clean(G)
row = lambda t, y, at="0", c="steel", x=0, w=11, h=0.42, **k: B(t, x, y, at, (w, 0.8, 0.6), c, mono=True, h=h, **k)
def go(x0, x1, y, at="0", c="amber", **k): return W([[x0, y, 0], [(x0 + x1) / 2, y + 0.12, 0.1], [x1, y, 0]], at, c, **k)



L.scene("hook", "", dict(type="stage", acc="green", items=[
    B("search, click, setup.exe", -4.8, 3.0, "0", (7.4, 1.3, 0.9), "red", h=0.5), T("the first result: is it the real one?", -4.8, 1.8, "0", 0.42, "red", d=16), B("$ sudo apt install tree", 4.6, 3.0, "0.1", (7.8, 1.3, 0.9), "green", mono=True, h=0.48), T("done in 3 seconds", 4.6, 1.8, "0.1", 0.42, "green", d=16), row("http://archive.ubuntu.com", 0.0, "0.2", "amber", w=9.4, h=0.55, hot=["0.2"]), T("http, without the s!  is that safe?", 0, -1.2, "0.2", 0.55, "amber", d=14)]),
  "How do you install a program? On many computers, you search for it, click on the first result, and hope. |On Linux, you type one line, and it's there. |But look closely. On many machines, it comes over a line without encryption, from a server that you've never heard of.",
  "So anybody on the way could change it. And still, you can trust it more than your download. Why? That's a really beautiful story.")
L.scene("title", "", dict(type="title", text="apt and packages", n=33, at="0.1"),
  "Lesson thirty three. |Installing software, with A P T.")
L.scene("pkg", "What is in a package?", dict(type="stage", acc="amber", items=[
    B("nginx.deb", -6.0, 2.2, "0", (4.4, 2.0, 1.4), "amber", mono=True), *[B(t, 2.6, 3.4 - i * 1.35, a, (9.6, 1.05, 0.9), c, h=0.46, sub=u) for i, (t, u, a, c) in enumerate([("the files", "program, settings, manual, and where each one goes", "0.1", "green"), ("a list", "what else must be there, and in which version", "0.2", "blue"), ("small scripts", "before and after: make a user, start the service", "0.3", "red")])], T("the scripts run as root: so trust is everything", 0, -1.4, "1.0", 0.55, "red")]),
  "A package is one file, like a parcel. What's in it? |First, all files of the program, and for each one, the place where it goes. |Then a list. What does this program need, and in which version? |And small scripts that prepare everything, for example, they make a user for the web server.",
  ("|And these scripts run as root! So whoever can change a package can do everything on your computer. That's why trust is everything here.", "Package = files + needs + scripts"))
L.scene("update", "update is not upgrade", dict(type="stage", acc="blue", items=[
    B("apt update", -4.8, 2.9, "0.1", (6.6, 1.5, 0.9), "blue", mono=True, sub="load the new catalogue", hot=["0.1"]), B("apt upgrade", 4.8, 2.9, "0.2", (6.6, 1.5, 0.9), "green", mono=True, sub="install what is newer", hot=["0.2"]), T("changes no program", -4.8, 1.5, "0.1", 0.45, "soft", d=12), T("changes the programs", 4.8, 1.5, "0.2", 0.45, "soft", d=12), T("only upgrade?  it reads an old catalogue", 0, 0.0, "1.0", 0.55, "red"), B("sudo apt update && sudo apt upgrade", 0, -1.5, "1.1", (13.0, 1.2, 0.9), "amber", mono=True, hot=["1.1"])]),
  "And here are two words that nearly everybody mixes up. |Update doesn't renew any program. It only loads the new catalogue. What is there, in which version? |Upgrade looks into this catalogue, and then renews your programs.",
  ("|So if you only type upgrade, you're ordering from last month's catalogue, and you think that everything is new. |So always both, first the catalogue, then the programs.", "update = the catalogue.   upgrade = the programs"))
L.scene("deps", "One program brings its friends", dict(type="stage", acc="violet", items=[
    B("nginx", 0, 3.2, "0", (4.0, 1.2, 0.9), "green", mono=True), *[B(t, -6.6 + i * 4.4, 1.0, "0.1", (3.9, 1.0, 0.9), c, mono=True, h=0.4, d=i * 8) for i, (t, c) in enumerate([("libssl", "blue"), ("libpcre2", "blue"), ("zlib1g", "blue"), ("nginx-common", "amber")])], *[W([[0, 2.55, 0], [(-6.6 + i * 4.4) / 2, 2.1, 0.1], [-6.6 + i * 4.4, 1.55, 0]], "0.1", "blue", d=i * 8) for i in range(4)], T("one library, used by many programs", 0, -0.4, "1.0", 0.55, "green"), T("one hole in it? one update repairs them all", 0, -1.5, "1.1", 0.55, "amber")]),
  "You want one web server, and A P T says, I'll install some more. Why? |Nginx doesn't bring everything itself. For encryption, it uses the library lib S S L, like many other programs. So this must be there, too.",
  ("|That saves space, but above all, it's good for security. |If there's a hole in this library, one update repairs all programs that use it. If every program had its own copy, you'd have to wait for every single one.", "Dependencies: shared parts"))
L.scene("trust", "The chain of trust", dict(type="stage", acc="green", items=[
    *[B(t, -6.5 + i * 4.35, 2.8, a, (3.9, 1.7, 0.9), c, sub=u, hot=[a], h=0.44) for i, (t, u, a, c) in enumerate([("the key", "already on your disk", "0.1", "red"), ("InRelease", "signed, with hashes", "0.2", "amber"), ("Packages", "a hash for each one", "0.3", "blue"), ("tree.deb", "hash must fit", "0.4", "green")])], *[go(-4.5 + i * 4.35, -4.2 + i * 4.35, 2.8, a, "green") for i, a in enumerate(["0.2", "0.3", "0.4"])], T("one byte changed on the way?", 0, 0.8, "1.0", 0.6, "red"), T("the hash is different: refused", 0, -0.2, "1.0", 0.6, "red", d=16), T("so it doesn't matter over which line it comes", 0, -1.6, "1.1", 0.5, "green")]),
  "Now the beautiful part. |When you installed Ubuntu, a key was already in it. |With this key, A P T checks the signature under one small file. |In this file, there are the hashes of the big catalogues. |And in the catalogue, there's the hash of every single package.",
  ("|If anybody on the way changes only one byte, the hash is different, and A P T refuses it. You know hashes from the lesson about passwords. |So it doesn't matter how the package comes to you, over which line, or from which copy of the server. One signature protects tens of thousands of packages.", "key -> signature -> hashes -> package"))
L.scene("where", "Look around, and clean up", dict(type="stage", acc="blue", items=[
    *[B(t, -4.4, 3.3 - i * 1.25, a, (7.8, 1.0, 0.9), c, mono=True, hot=[a], h=0.48) for i, (t, a, c) in enumerate([("dpkg -L tree", "0.1", "blue"), ("dpkg -S /usr/bin/ls", "0.2", "violet"), ("apt remove tree", "1.0", "amber"), ("apt purge tree", "1.1", "red")])], *[T(t, 4.4, 3.3 - i * 1.25, a, 0.46, c, d=8) for i, (t, a, c) in enumerate([("which files are from it?", "0.1", "blue"), ("whose file is this?", "0.2", "violet"), ("away, but settings stay", "1.0", "amber"), ("away, with its settings", "1.1", "red")])], T("apt autoremove: friends that nobody needs any more", 0, -1.9, "1.2", 0.48, "soft")]),
  "Because everything is written down, you can ask. |Which files came with this package? |And the other way round, to whom does this file belong? For a defender, that's great. A program that belongs to no package needs a closer look.",
  "|With remove, the program goes, but its settings stay. |With purge, they go, too. |And auto remove takes away the friends that nobody needs any more. But read the list before you say yes.")

L.scene("app1", "Real application 1: a backdoor, and half a second", dict(type="stage", acc="red", items=[
    B("xz: a small library", -4.8, 3.1, "0", (6.4, 1.2, 0.9), "blue", sub="packs files, on nearly every Linux"), B("backdoor", 4.6, 3.1, "0.1", (5.4, 1.2, 0.9), "red", sub="versions 5.6.0 and 5.6.1, 2024", hot=["0.1"]), T("login:  0.3 s   ->   0.8 s", 0, 1.5, "0.2", 0.8, "amber", mono=True), T("one person asked: why?", 0, 0.4, "0.2", 0.55, "green", d=16), B("testing versions", -4.4, -1.3, "1.0", (6.0, 1.1, 0.9), "red", h=0.48), B("stable versions: not reached", 4.0, -1.3, "1.1", (8.4, 1.1, 0.9), "green", h=0.48, hot=["1.1"])]),
  "Application one, March twenty twenty four. X Z is a small library that's on nearly every Linux. |Somebody had worked on it for years, won trust, and then hid a back door in it. With it, they could have come into servers all over the world. |Andres Freund, a developer, noticed that a login needed half a second more than before. And didn't stop asking why.",
  ("You see, the signature was right, because the bad code came in at the source. |It was already in some testing versions of Linux. |But it hadn't reached the big stable ones, because they take new versions slowly, on purpose. So slow and boring can be very good.", "A signature says who, not that it is good"))
L.scene("app2", "Real application 2: the update that nobody installed", dict(type="stage", acc="amber", items=[
    row("7 March 2017   the repair is ready", 3.2, "0.1", "green", w=13, h=0.55), row("mid-May         attackers are in", 1.9, "0.2", "red", w=13, h=0.55), row("July            somebody notices", 0.6, "0.3", "red", w=13, h=0.55), T("Equifax: data of about 147 million people", 0, -0.7, "0.3", 0.58, "red", d=14), T("Ubuntu: security updates every day, by itself", 0, -1.9, "1.0", 0.52, "green")]),
  "Application two. |On the seventh of March, twenty seventeen, there was a repair for a hole in a program for websites. |In May, attackers came through exactly this hole, into the company Equifax. |In July, it was noticed. By then, the data of about one hundred and forty seven million people was gone.",
  ("The repair had been there for two months. Nobody had installed it. |That's why a fresh Ubuntu installs security updates every day, by itself. Is it so on your server, too? It's one of the first questions in every security check.", "Most break-ins use old holes"))
L.scene("app3", "Real application 3: one wrong letter", dict(type="stage", acc="violet", items=[
    B("apt", -5.4, 3.0, "0", (5.6, 1.4, 0.9), "green", mono=True, sub="chosen and built by people of Ubuntu"), B("pip, npm", 4.6, 3.0, "0.1", (6.4, 1.4, 0.9), "amber", mono=True, sub="everybody can upload"), row("puppeteer", 1.0, "0.2", "green", x=-4.4, w=6.4, h=0.65), row("pupeter", 1.0, "0.2", "red", x=4.4, w=6.4, h=0.65, hot=["0.2"]), T("two letters less: malware", 4.4, 0.0, "0.2", 0.45, "red", d=10), T("copy the name from the official page", 0, -1.5, "1.0", 0.55, "green")]),
  "Application three. The packages of Ubuntu are chosen and built by its own people. |But programmers also use other shops, pip and N P M, and there, everybody can upload something. |In twenty twenty four, criminals uploaded hundreds of packages with nearly right names. If you forget one letter, you get their program.",
  ("The same is true for strange sources that you add to A P T. From this day on, they can bring you any package, with scripts that run as root. |So copy names from the official page, and add only sources that you really trust.", "Every source gets root on your machine"))

L.doubts(
  ("remove or purge, apt or apt-get?", [B("apt", -4.6, 2.6, "0.1", (5.4, 1.5, 0.9), "green", mono=True, sub="for you: colours, progress"), B("apt-get", 4.6, 2.6, "0.2", (5.4, 1.5, 0.9), "blue", mono=True, sub="for scripts: always the same"), T("the same packages behind both", 0, 0.6, "0.3", 0.5, "soft")], "green",
    ("Is there a difference between A P T and A P T get? |A P T is made for people. |A P T get is for scripts, because its output stays the same. |Behind both are the same packages.", "")),
  ("\"Could not get lock\"", [T("another apt is working", 0, 2.8, "0.1", 0.75, "amber"), T("often: the automatic updates", 0, 1.6, "0.1", 0.5, "soft", d=12), T("wait. don't delete the lock!", 0, 0.2, "0.2", 0.65, "red")], "amber",
    ("It says, could not get lock. |Another A P T is working right now, often the automatic update. |Wait some minutes. Don't delete the lock, two at the same time can break your system.", "")),
  ("My Linux has no apt!", [*[B(t, -5.6 + i * 5.6, 2.6, "0.1", (5.0, 1.5, 0.9), c, mono=True, sub=u, d=i * 8) for i, (t, u, c) in enumerate([("dnf", "Fedora, Red Hat", "blue"), ("pacman", "Arch", "violet"), ("apk", "Alpine", "green")])], T("other words, the same idea", 0, 0.6, "0.2", 0.6, "amber")], "blue",
    ("My Linux doesn't know A P T. |Every family has its own tool. D N F, pacman, A P K. |Other words, but the same idea. A catalogue, packages, and signatures.", "")),
  ("Why is the version so old?", [T("1.18.0-6ubuntu14.7", 0, 2.8, "0", 0.8, mono=True), T("the old number, with new repairs", 0, 1.5, "0.1", 0.6, "green"), T("stable = nothing surprises you", 0, 0.3, "0.2", 0.5, "soft")], "green",
    ("Why does Ubuntu give me such an old version? Isn't that dangerous? |No. They take the security repairs, and build them into the old version. |So your system stays the same, and nothing surprises you.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("apt upgrade: nothing to do. really?", 0, 2.8, "0", 0.7, until="1.0"), T("first: apt update", 0, 0.8, "0.1", 1.0, "green", until="1.0", mono=True),
    T("a strange file: /usr/bin/zxhelper", 0, 2.8, "1", 0.65, until="2.0"), B("$ dpkg -S /usr/bin/zxhelper", 0, 0.8, "1.1", (11.4, 1.5, 0.9), "green", mono=True, hot=["1.1"], until="2.0"),
    T("curl https://... | sudo bash", 0, 2.8, "2", 0.75, mono=True), T("no package, no signature, no list", 0, 1.0, "2.1", 0.7, "red"), T("first look: is it in apt?", 0, -0.4, "2.1", 0.55, "green", d=16)]),
  "Your turn. Question one. Upgrade says, nothing to do. Is that true? |Only if the catalogue is new. First, update.",
  "Question two. You find a strange program. How do you ask to which package it belongs? |D P K G, minus S. If the answer is none, look closer.",
  "Question three. A website wants you to send its script directly to bash, as root. What's missing? |Everything that you learned today. No package, no signature, and no list for removing it. Look first if A P T has it.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="package", color="amber", at="0.1", lines=["files, needs,", "scripts"]), dict(big="update", color="blue", at="0.2", lines=["the catalogue,", "then upgrade"]), dict(big="key", color="green", at="0.3", lines=["one signature", "for all"]), dict(big="source", color="red", at="0.4", lines=["whom do you", "trust?"])]),
  "Let us put it together. |A package has the files, what it needs, and small scripts. |Update loads the catalogue, and upgrade renews the programs. |One key protects them all, through hashes. |And every source that you add gets the power of root.",
  "Now type update and upgrade on your own machine. How many security updates were waiting?")
L.scene("end", "", dict(type="end", next="cron: jobs at a fixed time"),
  "Every day, updates. Every night, a backup. Every Monday, a report. Who remembers all that? Not you. You write one line with five stars, and a small old program does it for you. That's the next video. See you there.")
L.save()
