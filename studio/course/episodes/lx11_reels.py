"""Reels for Linux 11, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "rm command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx11_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 11, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

bar = lambda y, at, c, n=7, step=3, **k: [B("", -3.3 + i * 1.1, y, at, (0.95, 1.1, 0.7), c, d=i * step, **k) for i in range(n)]
L = reel(1, "Where does a deleted file go?", "rm takes the name out of the folder's list. The bytes stay until something else is written there.", "Deleted files don't go away")
L.scene("a", "Where does it go?", dict(type="stage", acc="red", items=[B("film.mp4", -1.2, 3.6, "0", (5.2, 1.2, 0.8), "blue", mono=True, until="0.1"), B("1188", 2.7, 3.6, "0", (2.2, 1.2, 0.8), "green", mono=True, until="0.1"), T("name: gone", 0, 3.6, "0.1", 0.8, "red", d=10), W(0, 2.8, 1.8, "0", "green", until="0.1"), *bar(1.1, "0", "blue", until="1.1"), T("bytes: still there", 0, -0.3, "0.2", 0.75, "amber", until="1.1"), *bar(1.1, "1.1", "green", step=9), T("now it is really gone", 0, -0.3, "1.1", 0.7, "green", d=30), T("a second later, or a year", 0, -2.0, "1.2", 0.55, "soft")]),
  "You delete a film. Where does it go? Nowhere. Linux |takes the name out of the list of the folder. The bytes of the film |stay exactly where they are.",
  "The place only counts as free. When a new file needs it, |it writes over the old bytes. |That can happen in a second, or in a year.")
END(L, "To delete means to forget the name. It doesn't mean to clean.", "Deleted is not", "cleaned")

L = reel(2, "One space deleted everything", "rm *.txt removes text files. rm * .txt removes all files.", "One space. All files gone")
L.scene("a", "What is the difference?", dict(type="stage", acc="red", items=[B("rm *.txt", 0, 3.6, "0", (7.6, 1.4, 0.8), "green", mono=True, hot=["0.1"]), T("only text files", 0, 2.2, "0.1", 0.7, "green"), B("rm * .txt", 0, 0.4, "0", (7.6, 1.4, 0.8), "red", mono=True, hot=["0.2"]), T("everything here", 0, -1.0, "0.3", 0.8, "red"), B("ls *.txt", 0, -2.9, "1.0", (7.6, 1.4, 0.8), "blue", mono=True, sub="look first", hot=["1.0"])]),
  "Two commands. Do you see the difference? |The first one removes your text files. |In the second one, there's a space after the star. The star alone means, |everything. The whole folder is gone.",
  "So do it like the professionals. |First L S, with the same star. You see what it hits. Then arrow up, and change only the first word.")
END(L, "Look with L S, then delete.", "First ls,", "then rm")

L = reel(3, "How Toy Story 2 was almost lost", "A delete command in the wrong place, a backup that had not worked, and a copy at home.", "One command deleted 90% of Toy Story 2")
L.scene("a", "What saved the film?", dict(type="stage", acc="blue", items=[B("Toy Story 2", 0, 3.8, "0", (7.6, 1.3, 0.8), "blue", sub="Pixar, about 1998"), *bar(2.0, "0", "blue", n=1), *[B("", -2.2 + i * 1.1, 2.0, "0", (0.95, 1.1, 0.7), "blue", until="0.1") for i in range(6)], T("90 % gone", 0.6, 2.0, "0.1", 0.85, "red", d=10), B("backup", 0, 0.1, "0.2", (7.6, 1.3, 0.8), "red", sub="had stopped working", hot=["0.2"]), B("a copy at home", 0, -2.0, "1.0", (7.6, 1.3, 0.8), "green", hot=["1.0"]), T("test your backup", 0, -3.7, "1.1", 0.7, "amber")]),
  "At Pixar, somebody started a delete command in the wrong place. |About ninety percent of Toy Story two was gone. And the backup? |It had stopped working, and nobody had noticed.",
  "|The film was saved by a copy at home. Galyn Susman, one of the leaders, had been working from there. |So don't only make a backup. Try to get a file back from it.")
END(L, "A backup that nobody tested isn't a backup.", "No test,", "no backup")

L = reel(4, "42% of used disks still had data", "Blancco bought 159 used disks in 2018. Deleting is not enough before you sell a disk.", "Never sell your disk before you know this")
L.scene("a", "What is still on it?", dict(type="stage", acc="amber", items=[T("159 used disks", 0, 4.2, "0", 0.75), T("all sellers: it is clean", 0, 3.1, "0.1", 0.55, "green"), *[B("", -3.4 + (i % 5) * 1.7, 1.8 - (i // 5) * 1.3, "0", (1.4, 1.0, 0.7), "red" if i < 4 else "steel", d=i * 4) for i in range(10)], T("42 % private data", 0, -1.2, "0.2", 0.8, "red"), B("encrypt it from day one", 0, -2.9, "1.0", (8.2, 1.2, 0.8), "violet", hot=["1.0"]), T("no key, no data", 0, -4.1, "1.1", 0.65, "green")]),
  "A company bought one hundred fifty nine used disks on the internet. |Every seller said, it's clean. But on |forty two percent, there was still private data. Because deleting only removes the names.",
  "What helps? |Encrypt the disk from the first day. Then, before you sell it, |throw away the key. The bytes are still there, but nobody can read them. An iPhone does the same when you erase it.")
END(L, "Don't only delete. Make it unreadable.", "Throw away", "the key")

L = reel(5, "Deleted 50 GB, and the disk is still full?", "A program that still has the file open keeps its space. lsof +L1 finds such files.", "50 GB deleted. Disk still full?!")
L.scene("a", "Why is it still full?", dict(type="stage", acc="violet", items=[B("disk", 0, 4.0, "0", (7.6, 1.2, 0.8), "red", sub="100 % full"), B("access.log", 0, 2.3, "0", (6.6, 1.2, 0.8), "amber", mono=True, until="0.1"), T("name deleted", 0, 2.3, "0.1", 0.7, "red"), T("still full!", 0, 0.9, "0.2", 0.8, "amber"), B("web server", 0, -0.7, "1.0", (7.0, 1.2, 0.8), "blue", sub="still has it open", hot=["1.0"]), B("lsof +L1", 0, -2.4, "1.1", (7.0, 1.2, 0.8), "green", mono=True, hot=["1.1"]), T("restart it: space is free", 0, -3.8, "1.2", 0.6, "green")]),
  "The disk of a server is full. You find a giant log file, and |delete it. But the disk |is still full. Why?",
  "|Because a program still has the file open, and writes into it. The name is gone, but the place isn't free. |With this command you find such files. |Restart the program, and there's your space.")
END(L, "Free means, no name, and nobody uses it.", "No name AND", "not open")

L = reel(6, "Write protected, but deleted anyway?", "To delete is to write into the folder's list, not into the file.", "Write protected. Deleted anyway?")
L.scene("a", "How is that possible?", dict(type="stage", acc="green", items=[B("-r--r--r-- report", 0, 3.6, "0", (8.4, 1.4, 0.8), "steel", mono=True, h=0.6, sub="nobody may write", hot=["0"]), B("rm report", 0, 1.4, "0.1", (7.6, 1.3, 0.8), "red", mono=True, hot=["0.1"]), T("gone", 0, 0.0, "0.2", 0.95, "red"), B("list of the folder", 0, -1.9, "1.0", (7.6, 1.4, 0.8), "amber", sub="may I write here?  yes", hot=["1.0"]), T("the folder decides", 0, -3.6, "1.1", 0.75, "green")]),
  "This file is write protected. Nobody may change it. You type |R M, it asks once, and |the file is gone. How is that possible?",
  "Because to delete doesn't mean to write into the file. |It means to take a line out of the list of the folder. |So the rights of the folder decide, not the rights of the file.")
END(L, "Do you want to protect a file? Look at the folder, too.", "The folder", "decides")
