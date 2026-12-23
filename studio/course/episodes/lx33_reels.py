"""Reels for Linux 33, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "apt"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx33_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 33, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "apt update does not update anything", "update loads the catalogue, upgrade renews the programs.", "apt update. And nothing was updated!")
L.scene("a", "What does it do then?", dict(type="stage", acc="blue", items=[B("apt update", 0, 3.6, "0", (7.8, 1.5, 0.8), "blue", mono=True, sub="loads the new catalogue", h=0.75, hot=["0.1"]), T("no program changes", 0, 2.2, "0.1", 0.55, "soft"), B("apt upgrade", 0, 0.6, "0.2", (7.8, 1.5, 0.8), "green", mono=True, sub="renews your programs", h=0.75, hot=["0.2"]), T("only upgrade?", 0, -1.3, "1.0", 0.6, "red"), T("you order from an old catalogue", 0, -2.2, "1.0", 0.5, "red", d=10), T("always both", 0, -3.7, "1.1", 0.85, "green")]),
  "You type A P T update, and not one program is newer. What does it do then? |It loads the new catalogue. What's there, and in which version? |Only upgrade really renews your programs.",
  "|If you only type upgrade, you order from last month's catalogue, and you think that everything is new. |So always both. First the catalogue, then the programs.")
END(L, "Update reads, upgrade changes.", "First update,", "then upgrade")

L = reel(2, "Half a second that uncovered a backdoor", "xz 2024: a slow login led Andres Freund to the backdoor.", "A login was half a second slow. That was the backdoor")
L.scene("a", "How was it found?", dict(type="stage", acc="red", items=[B("xz", 0, 3.7, "0", (6.4, 1.3, 0.8), "blue", mono=True, sub="on nearly every Linux", h=0.8), T("0.3 s  ->  0.8 s", 0, 2.1, "0.1", 0.95, "amber", mono=True), T("one person asked: why?", 0, 0.8, "0.1", 0.6, "green", d=14), B("a hidden door", 0, -0.8, "1.0", (7.4, 1.3, 0.8), "red", sub="put in by a helper of the project", hot=["1.0"]), B("stable Linux: not reached", 0, -2.8, "1.1", (8.2, 1.2, 0.8), "green", h=0.5)]),
  "Twenty twenty four. A developer, Andres Freund, notices that a login is a bit slower. |Half a second. Most people would ignore that. But this one asked, why?",
  "|And found a hidden door in a small library, that's on nearly every Linux. Somebody had helped the project for years, only to put it in. |It was already in some testing versions. But the big stable ones take new versions slowly, and it hadn't reached them.")
END(L, "Being curious is a security tool.", "Always ask:", "why?")

L = reel(3, "No https, and still safe?", "apt checks a signature and hashes, so the line does not matter.", "Linux loads programs without https. Is that mad?")
L.scene("a", "Why is that safe?", dict(type="stage", acc="green", items=[row("http://archive.ubuntu.com", 3.9, "0", "amber", w=8.6, h=0.5), B("a key, on your disk", 0, 2.2, "0.1", (7.6, 1.1, 0.8), "red", h=0.5), W(0, 1.6, 1.1, "0.2", "green"), B("one signed list of hashes", 0, 0.4, "0.2", (8.0, 1.1, 0.8), "amber", h=0.5), W(0, -0.2, -0.7, "0.3", "green"), B("every package", 0, -1.4, "0.3", (7.6, 1.1, 0.8), "green", h=0.5, hot=["0.3"]), T("one byte changed? refused", 0, -3.2, "1.0", 0.65, "red")]),
  "Look, H T T P, without the S. Anybody on the way could change the program. Why is that safe? |There's a key on your disk since the installation. |With it, A P T checks the signature of a small file. |And from there, a chain of hashes goes down to every single package.",
  "|If only one byte is changed on the way, the hash is different, and A P T refuses it. So it doesn't matter over which line it comes. Only one signature protects tens of thousands of packages.")
END(L, "Trust the signature, not the line.", "The signature", "protects it")

L = reel(4, "The repair was ready. Nobody installed it", "Equifax 2017: patch in March, break-in in May.", "147 million people. The repair was 2 months old")
L.scene("a", "How could that happen?", dict(type="stage", acc="amber", items=[B("7 March 2017", 0, 3.6, "0.1", (7.6, 1.3, 0.8), "green", sub="the repair is ready"), W(0, 2.9, 2.2, "0.2", "amber"), B("May", 0, 1.4, "0.2", (7.6, 1.3, 0.8), "red", sub="attackers use the hole", hot=["0.2"]), W(0, 0.7, 0.0, "0.3", "red"), B("July", 0, -0.8, "0.3", (7.6, 1.3, 0.8), "red", sub="somebody notices"), T("nobody had installed it", 0, -2.5, "1.0", 0.62, "red"), T("Ubuntu: security updates every day", 0, -3.8, "1.1", 0.5, "green")]),
  "The company Equifax lost the data of about one hundred and forty seven million people. How could that happen? |In March, there was a repair for a hole in their software. |In May, attackers came through this hole. |In July, somebody noticed it.",
  "|The repair was there for two months, and nobody had installed it. |A fresh Ubuntu installs security updates every day, by itself. Check today if it's switched on, on your server.")
END(L, "Most break-ins use old, known holes.", "Install it", "today")

L = reel(5, "One wrong letter installs a virus", "Typosquatting: look-alike package names in npm and pip.", "npm install pupeter. You just lost")
L.scene("a", "What is wrong here?", dict(type="stage", acc="violet", items=[row("puppeteer", 3.6, "0.1", "green", w=7.6, h=0.8), T("the real one", 0, 2.6, "0.1", 0.5, "green", d=8), row("pupeter", 1.2, "0.2", "red", w=7.6, h=0.8, hot=["0.2"]), T("from criminals", 0, 0.2, "0.2", 0.5, "red", d=8), T("everybody may upload there", 0, -1.4, "1.0", 0.55, "amber"), T("copy the name", 0, -2.8, "1.1", 0.75, "green"), T("from the official page", 0, -3.7, "1.1", 0.5, "soft", d=10)]),
  "This line looks normal. What's wrong here? |The real tool is written like this. |Here, two letters are missing. In twenty twenty four, criminals uploaded hundreds of such names, and waited for typing mistakes.",
  "|In N P M and pip, everybody may upload something. And your computer runs it, with your rights. |So don't type the name, copy it from the official page of the project. And look how old the package is, and how many people use it.")
END(L, "Read the name twice, before you press enter.", "Read the name", "twice")

L = reel(6, "Which package does this file belong to?", "dpkg -S tells the package of a file, or nothing.", "A strange file in /usr/bin. Is it from Ubuntu?")
L.scene("a", "How do you find out?", dict(type="stage", acc="green", items=[row("dpkg -S /usr/bin/ls", 3.8, "0.1", "blue", h=0.6, hot=["0.1"]), T("coreutils", 0, 2.5, "0.2", 0.8, "green", mono=True), row("dpkg -S /usr/bin/zxhelper", 0.6, "1.0", "blue", w=8.7, h=0.5, hot=["1.0"]), T("no path found", 0, -0.6, "1.0", 0.75, "red", mono=True, d=14), T("not from any package", 0, -1.9, "1.1", 0.6, "red"), T("who put it there, and when?", 0, -3.4, "1.1", 0.55, "amber", d=12)]),
  "In U S R bin, there are hundreds of programs. How do you find out if one of them really belongs to your system? |Ask with D P K G, minus S. |L S is from the package core utils. Good.",
  "|And this one? No path found. |It doesn't come from any package. Perhaps an administrator put it there by hand. Perhaps somebody else. So look who made it, and when.")
END(L, "Every file of the system has a home.", "No package?", "Look closer")
