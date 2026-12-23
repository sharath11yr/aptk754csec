"""Reels for Linux 15, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "find command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx15_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 15, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Find the giants on your disk", "find with -size shows every file over 1 GB.", "Disk full? Find the giants in one line")
L.scene("a", "Who eats the disk?", dict(type="stage", acc="amber", items=[*[B("", -3.4 + (i % 5) * 1.7, 3.8 - (i // 5) * 1.2, "0", (1.4, 0.95, 0.6), "red" if i in (7, 11) else "steel", d=i * 2, hot=["1.2"] if i in (7, 11) else []) for i in range(15)], T("which ones are too big?", 0, 0.2, "0.1", 0.65, "red", until="1.0"), B("find / -type f -size +1G", 0, 0.0, "1.0", (8.6, 1.3, 0.8), "green", mono=True, h=0.52, hot=["1.0"]), T("only files", -2.2, -1.5, "1.1", 0.55, "blue"), T("over 1 GB", 2.3, -1.5, "1.1", 0.55, "amber", d=14), T("sudo, to see all folders", 0, -3.0, "1.3", 0.5, "soft")]),
  "Your disk is full. Somewhere in thousands of folders are a few giant files. |How do you find them?",
  "|One line. Find, from the root. |Type F, only files. Size, plus one G, so everything over one gigabyte. |A moment later, you see them all. |With sudo, it can look into every folder.")
END(L, "One question, and the giants show up.", "find  -size", "+1G")

L = reel(2, "What changed last night?", "find -mtime -1 shows files changed in the last 24 hours. A defender starts here.", "What changed on your server last night?")
L.scene("a", "Where do you start?", dict(type="stage", acc="red", items=[B("website", 0, 3.8, "0", (7.4, 1.2, 0.8), "blue", sub="8,000 files"), B("find /var/www -mtime -1", 0, 2.0, "0.1", (8.6, 1.3, 0.8), "green", mono=True, h=0.55, hot=["0.1"]), T("the last 24 hours", 0, 0.7, "0.1", 0.55, "soft", d=12), B("img/logo.php", 0, -1.0, "1.0", (7.4, 1.3, 0.8), "red", mono=True, sub="3 in the night", hot=["1.0"]), T("a program between pictures?", 0, -2.4, "1.1", 0.56, "red"), T("then compare with a clean copy", 0, -3.7, "1.2", 0.5, "green")]),
  "Something strange happened on a website last night. It has eight thousand files. Where do you start? |Ask only for the files that were changed in the last twenty four hours.",
  "And |there's one. |A program in the folder for pictures? It doesn't belong there. Times can be faked, so |after that, compare everything with a clean copy.")
END(L, "Minus M time, minus one. Start with what is new.", "What is new?", "-mtime -1")

L = reel(3, "find gives a strange error?", "The shell replaces the star before find sees it. Put it in quotation marks.", "Why does find give this strange error?")
L.scene("a", "What went wrong?", dict(type="stage", acc="amber", items=[B("find . -name *.txt", 0, 3.6, "0", (8.4, 1.3, 0.8), "red", mono=True, h=0.62), T("paths must precede expression", 0, 2.3, "0.1", 0.45, "red", mono=True), B("the shell changes the star", 0, 0.6, "1.0", (8.2, 1.2, 0.8), "blue", hot=["1.0"]), T("-name a.txt b.txt", 0, -0.7, "1.1", 0.65, "red", mono=True), B('find . -name "*.txt"', 0, -2.8, "1.2", (8.6, 1.3, 0.8), "green", mono=True, h=0.6, hot=["1.2"])]),
  "You look for all text files, and find gives you |this strange error. What went wrong? You've written everything right. Or not?",
  "|The shell reads the star first. It puts in the names of your files. |So find gets two names, and doesn't understand. |Put the star in quotation marks, and it arrives.")
END(L, "A star for find always goes into quotation marks.", "The star needs", '"quotes"')

L = reel(4, "find or locate?", "find walks through the real tree, locate asks a list that is made once a day.", "Two ways to search Linux. Which is right?")
L.scene("a", "What is the difference?", dict(type="stage", acc="green", items=[B("find", 0, 3.6, "0.1", (7.4, 1.4, 0.8), "blue", mono=True, sub="walks through every folder, now", hot=["0.1"]), B("locate", 0, 1.6, "0.2", (7.4, 1.4, 0.8), "green", mono=True, sub="asks a list, made once a day", hot=["0.2"]), T("saved 2 minutes ago?", 0, -0.4, "1.0", 0.65, "amber"), T("find: yes", 0, -1.7, "1.1", 0.8, "green"), T("locate: not yet", 0, -2.9, "1.2", 0.8, "red")]),
  "Linux has two ways to search. |Find walks through every folder, right now. |Locate only asks a list. A program makes this list once a day, so locate is very fast.",
  "But |you saved a file two minutes ago. |Find sees it. |Locate doesn't. The list is from last night.")
END(L, "New, or exact? Take find. Only a name, and fast? Take locate.", "find = now", "locate = list")

L = reel(5, "The programs every defender knows", "find -perm -4000 lists programs that run with the rights of their owner, often root.", "Defenders check this list on every server")
L.scene("a", "What does not belong here?", dict(type="stage", acc="violet", items=[B("find / -perm -4000", 0, 4.0, "0", (8.4, 1.2, 0.8), "steel", mono=True, h=0.6), *[B(t, 0, 2.5 - i * 1.15, "0.1", (6.4, 0.95, 0.7), "green", mono=True, d=i * 6) for i, t in enumerate(["/usr/bin/sudo", "/usr/bin/passwd", "/usr/bin/mount"])], B("/tmp/.x", 0, -1.2, "1.0", (6.4, 1.1, 0.8), "red", mono=True, hot=["1.0"]), T("why is it here?", 0, -2.5, "1.0", 0.75, "red", d=12), T("know your normal list", 0, -3.9, "1.1", 0.6, "green")]),
  "Some programs work with the rights of root, no matter who starts them. This search shows them all. |Sudo, passwd, mount. These are normal.",
  "But |a hidden one in slash T M P? That's not normal at all. |If you know the list of a healthy server, the wrong one stands out at once. Check only machines that are yours, or where you have permission.")
END(L, "You can only see the strange one if you know the normal ones.", "Know what is", "normal")

L = reel(6, "8,000 folders in a third of a second", "How find walks through the tree, list by list.", "8,000 folders in 0.3 seconds. How?")
N = {"shop": (0, 3.6), "img": (-2.4, 1.8), "log": (2.4, 1.8), "cat.jpg": (-2.4, 0.0), "a.txt": (2.4, 0.0)}
L.scene("a", "How does it work?", dict(type="stage", acc="blue", items=[*[P([[N[a][0], N[a][1] - 0.4, 0], [(N[a][0] + N[b][0]) / 2, (N[a][1] + N[b][1]) / 2, 0.1], [N[b][0], N[b][1] + 0.4, 0]], "0", "steel", r=0.05) for a, b in [("shop", "img"), ("shop", "log"), ("img", "cat.jpg"), ("log", "a.txt")]], *[B(n, x, y, "0", (3.2, 1.0, 0.7), "green" if n == "a.txt" else "blue", mono=True, hot=["0.2"] if n == "a.txt" else []) for n, (x, y) in N.items()],
    dict(k="person", pos=[1.0, 2.8, 1.2], at="0", color="amber", s=0.55, to=[dict(at="0.1", pos=[-1.0, 0.95, 1.2], len=18), dict(at="0.1", d=26, pos=[1.0, 2.8, 1.2], len=14), dict(at="0.2", pos=[1.0, 0.95, 1.2], len=18)]), T("only the lists, never the files", 0, -1.8, "1.0", 0.55, "amber"), T("8,000 folders: 0.3 s", 0, -3.2, "1.1", 0.75, "green")]),
  "How does find search your whole computer? It starts at one folder, and reads its list. |It goes into every folder that's in there, reads this list too, and comes back. |At every name it asks, does it fit?",
  "It's so fast because |it only reads the lists and cards, and never opens the files. |On my test machine, more than eight thousand folders took a third of a second.")
END(L, "Folders are lists. And lists are fast to read.", "It reads lists,", "not files")
