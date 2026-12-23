"""Reels for Linux 26, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "chmod"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx26_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 26, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Why 777 is never the answer", "777 lets every user and service change your files.", "chmod 777: it works! And now?")
L.scene("a", "What did you just say?", dict(type="stage", acc="red", items=[B("chmod 777", 0, 3.7, "0", (7.6, 1.5, 0.8), "red", mono=True, h=0.85), T("owner: everything", 0, 2.0, "0.1", 0.6, "green"), T("group: everything", 0, 1.1, "0.1", 0.6, "amber", d=8), T("everybody: everything!", 0, 0.2, "0.1", 0.65, "red", d=16), T("one hole in any other program", 0, -1.5, "1.0", 0.5, "red"), T("and your website is theirs", 0, -2.4, "1.0", 0.5, "red", d=12), T("ask: who needs which right?", 0, -3.9, "1.1", 0.55, "green")]),
  "Permission denied. The internet says, C H mod, seven seven seven. And it works! But what did you just say to your computer? |The owner may do everything, the group may do everything, and everybody else, too. Read, change, and start.",
  "|If there's a small hole in any other program on this server, an attacker can write into your website now. |The right question is, who needs which right? And then give only this one. Often, just the owner is wrong.")
END(L, "Seven seven seven isn't a repair. It's an open door.", "777 = an open", "door")

L = reel(2, "Why 4, 2 and 1?", "r=4, w=2, x=1: every sum exists only once.", "755, 644: where do these numbers come from?")
L.scene("a", "Where do they come from?", dict(type="stage", acc="amber", items=[*[B(t, -2.9 + i * 2.9, 3.4, "0.1", (2.5, 1.7, 0.8), c, mono=True, sub=u, d=i * 8, h=0.9) for i, (t, u, c) in enumerate([("r", "4", "green"), ("w", "2", "amber"), ("x", "1", "red")])], T("rwx = 4+2+1 = 7", 0, 1.3, "0.2", 0.7, "green", mono=True), T("r-x = 4+1 = 5", 0, 0.3, "0.2", 0.7, "blue", mono=True, d=12), T("rw- = 4+2 = 6", 0, -0.7, "0.2", 0.7, "amber", mono=True, d=24), T("every sum exists only once", 0, -2.3, "1.0", 0.55), T("three lamps, on or off", 0, -3.7, "1.1", 0.6, "amber")]),
  "Seven five five. Six four four. Where do these numbers come from? |Read is four, write is two, execute is one. |You just add them. Everything is seven. Read and execute, five. Read and write, six.",
  "Why not one, two, three? |Because now, every sum exists only once. Five can only be four plus one. |For the computer, it's three lamps, on or off.")
END(L, "Four, two, one. Add them up.", "r4  w2  x1", "add them up")

L = reel(3, "The capital X that saves your website", "chmod -R with rwX gives x only to folders.", "One command, and every photo is a program")
L.scene("a", "How do you do it right?", dict(type="stage", acc="violet", items=[row("chmod -R 755 website", 3.8, "0", "red", h=0.55), T("photos get an x", 0, 2.7, "0", 0.55, "red", d=12), row("chmod -R 644 website", 1.4, "0.1", "red", h=0.55), T("folders lose the door", 0, 0.3, "0.1", 0.55, "red", d=12), row("chmod -R u=rwX,go=rX website", -1.4, "1.0", "green", w=8.9, h=0.43, hot=["1.0"]), T("X: only folders", 0, -2.7, "1.1", 0.7, "green"), T("and what is a program already", 0, -3.6, "1.1", 0.45, "soft", d=10)]),
  "You want to repair the rights of a whole website. With seven five five, every photo becomes a program. |With six four four, no folder can be opened any more. How do you do it right?",
  "|With a capital X. |It gives the X only to folders, and to files which already have one. So folders get their door, and photos stay photos. One line for everything.")
END(L, "Small X for all, big X for folders.", "Big X:", "only folders")

L = reel(4, "Why your download won't start", "Downloads get no x right on Linux, you give it yourself.", "You downloaded it. Linux won't start it")
L.scene("a", "Is it broken?", dict(type="stage", acc="blue", items=[row("$ ./tool.sh", 3.9, "0", "steel", h=0.65), T("Permission denied", 0, 2.8, "0", 0.65, "red", d=12), T("-rw-r--r--", 0, 1.4, "0.1", 0.95, "amber", mono=True), T("no x", 0, 0.3, "0.1", 0.65, "red", d=10), row("$ chmod u+x tool.sh", -1.4, "1.0", "green", h=0.6, hot=["1.0"]), T("first: where is it from?", 0, -2.8, "1.1", 0.58, "amber"), T("then: look into it", 0, -3.7, "1.1", 0.58, "amber", d=12)]),
  "You've downloaded a tool, you want to start it, and Linux says permission denied. Is it broken? |No. Look, there's no X. A download never gets the right to start by itself.",
  "|You give it this right with one line. |But stop for one moment. Where does this file come from? Have you looked into it? This little stop has saved many people.")
END(L, "No X is a stop sign. Use the moment.", "No x:", "stop, and think")

L = reel(5, "38 terabytes behind one link", "A Microsoft research team shared a link with far too many rights.", "One link opened 38 terabytes")
L.scene("a", "How did that happen?", dict(type="stage", acc="red", items=[B("some training data", 0, 3.8, "0", (7.6, 1.2, 0.8), "blue", sub="this is what they wanted to share"), W(0, 3.1, 2.4, "0.1", "amber"), B("one link", 0, 1.7, "0.1", (5.4, 1.2, 0.8), "amber"), W(0, 1.0, 0.3, "0.2", "red"), B("38 TB", 0, -0.7, "0.2", (8.2, 1.7, 0.8), "red", sub="passwords, internal messages", h=0.95, hot=["0.2"]), T("nearly 3 years", 0, -2.3, "1.0", 0.65, "red"), T("give only what is needed", 0, -3.8, "1.1", 0.62, "green")]),
  "A research team of Microsoft wanted to share some data for training. |They put one link on the internet. |But this link opened the whole storage. Thirty eight terabytes, with passwords and internal messages. How did that happen?",
  "The rights of the link were far too wide, and it was there |for nearly three years, until security researchers found it. Microsoft says, no customer data was in it. |It's the same mistake as seven seven seven. Always give only what's needed. This is called least privilege.")
END(L, "Least privilege. Only what's really needed.", "Only what is", "needed")

L = reel(6, "4 numbers are enough", "644, 755, 600, 700 for nearly everything.", "You only need 4 of these numbers")
L.scene("a", "Which four?", dict(type="stage", acc="green", items=[*[B(t, 0, 3.6 - i * 1.95, a, (7.6, 1.6, 0.8), c, mono=True, sub=u, hot=[a], h=0.9) for i, (t, u, a, c) in enumerate([("644", "normal files", "0.1", "blue"), ("755", "folders and programs", "0.2", "green"), ("600", "secrets and keys", "1.0", "red"), ("700", "private folders", "1.1", "violet")])], T("owner, group, others", 0, -3.9, "1.2", 0.6, "amber")]),
  "There are hundreds of numbers for C H mod. But for nearly everything, four are enough. Which four? |Six four four for normal files. I write, all others read. |Seven five five for folders and programs.",
  "|Six hundred for secrets, like a key. Only I. |Seven hundred for a private folder. |And if you forget what they mean, add it up. Four, two, one, for the owner, the group, and the others.")
END(L, "Four numbers, and you're ready.", "644  755", "600  700")
