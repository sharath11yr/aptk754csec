"""Reels for Linux 14, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "inode"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx14_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 14, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

name = lambda n, i, y, at="0", c="blue", ic="green", **k: [B(n, -1.3, y, at, (4.8, 1.2, 0.8), c, mono=True, **k), B(i, 2.6, y, at, (2.6, 1.2, 0.8), ic, mono=True, **k)]
L = reel(1, "7 backups of 100 GB = 102 GB?", "Unchanged files are stored once and get a hard link in every backup.", "7 backups x 100 GB = 102 GB. How?")
L.scene("a", "How does this fit?", dict(type="stage", acc="green", items=[*[B(f"day {i + 1}", -3.15 + (i % 4) * 2.1, 3.8 - (i // 4) * 1.4, "0", (1.9, 1.15, 0.7), "blue", d=i * 5, h=0.45) for i in range(7)], T("100 GB each", 0, 1.1, "0", 0.6, "soft"), T("together: 102 GB", 0, 0.0, "0.1", 0.85, "green"), B("the photo", 0, -2.0, "1.0", (6.4, 1.3, 0.8), "green", sub="on the disk only once", hot=["1.0"]), P([[-2.1, 1.7, 0.6], [-3.9, 0.2, 0.8], [-2.6, -1.4, 0.6]], "1.1", "blue"), P([[2.1, 1.7, 0.6], [3.9, 0.2, 0.8], [2.6, -1.4, 0.6]], "1.1", "blue"), T("every day has a name for it", 0, -3.6, "1.1", 0.52, "amber")]),
  "Seven backups. Each one is complete, with a hundred gigabytes. But together they need |only a hundred and two. How does this fit?",
  "|A photo that hasn't changed is stored only once. |Every day just gets one more name for it, with the same number. That's called a hard link. And if you delete one day, the others are still complete.")
END(L, "One file can have many names.", "Many names,", "one file")

L = reel(2, "Hard link or soft link?", "A hard link is a second name for the same inode, a soft link holds only a path.", "Hard link vs soft link, in 30 seconds")
L.scene("a", "What is the difference?", dict(type="stage", acc="violet", items=[*name("a.txt", "1188", 3.8, until="1.0"), T("a.txt deleted", 0, 3.8, "1.0", 0.75, "red"), *name("b.txt", "1188", 1.9, "0.1", c="violet"), T("hard: second name, same number", 0, 0.8, "0.1", 0.46, "violet", d=8), *name("s.txt", "1202", -0.9, "0.2", c="amber", ic="amber"), T('soft: a sign, "go to a.txt"', 0, -2.0, "0.2", 0.46, "amber", d=8), T("b: still works", 0, -3.2, "1.1", 0.65, "green"), T("s: points to nothing", 0, -4.2, "1.2", 0.65, "red")]),
  "One file, and two kinds of links. What's the difference? |The hard link is a second name with the same number. |The soft link is a small file of its own, and in it is only a path. Like a signpost.",
  "Now |delete the first name. |The hard link still shows the text. |The soft link points to nothing. The sign is still there, but the city is gone.")
END(L, "Hard link, second name. Soft link, signpost.", "Second name,", "or signpost")

L = reel(3, "50% free, but the disk is full?", "Every file needs an inode. df -i shows how many are left.", "50% free, but Linux says: disk full")
L.scene("a", "What is missing?", dict(type="stage", acc="red", items=[T("No space left on device", 0, 4.2, "0", 0.62, "red"), B("df -h", 0, 2.6, "0.1", (7.4, 1.3, 0.8), "green", mono=True, sub="half of the disk is free"), B("df -i", 0, 0.4, "1.0", (7.4, 1.3, 0.8), "red", mono=True, sub="0 inodes left", hot=["1.0"]), T("every file needs one card", 0, -1.2, "1.1", 0.58, "amber"), T("6 million tiny files", 0, -2.8, "1.2", 0.8, "red")]),
  "A website stops. No space left on device. But you look, and |half of the disk is free. What's missing?",
  "|Inodes. Type D F, minus I. |Every file needs a card, even a tiny one, and on many disks their number is fixed. In one real case, |more than six million small session files had used them all.")
END(L, "A disk can run out of space, or out of cards.", "Also check:", "df -i")

L = reel(4, "The name is not in the file", "The inode holds everything about a file except its name.", "Linux files don't know their own name")
L.scene("a", "Where is the name?", dict(type="stage", acc="amber", items=[dict(k="block", t="", pos=[0, 1.6, 0], size=[7.4, 5.0, 0.7], color="violet", at="0"), T("inode 1188", 0, 3.6, "0", 0.7, "violet", z=0.8), *[T(t, 0, 2.7 - i * 0.7, "0.1", 0.5, z=0.8, d=i * 10) for i, t in enumerate(["owner and rights", "size", "times", "where the bytes are"])], T("name: not here", 0, -0.25, "0.2", 0.6, "red", z=0.8), *name("film.mp4", "1188", -2.6, "1.0"), T("only in the folder's list", 0, -3.9, "1.1", 0.58, "green")]),
  "Every file has a card, called inode. |On it are the owner, the rights, the size, the times, and where the bytes are. But |one thing is missing. The name! Where is it?",
  "|It's in the list of the folder, next to the number. |Only there. That's why you can rename a giant file in no time, and why one file can have two names.")
END(L, "The name belongs to the folder, not to the file.", "The name is", "in the folder")

L = reel(5, "A trap in /tmp", "A soft link in a shared folder can lead a program of root to the wrong file. The kernel can refuse to follow it.", "A signpost that tricks the most powerful user")
L.scene("a", "How does the kernel stop it?", dict(type="stage", acc="violet", items=[B("program of root", 0, 3.8, "0", (7.4, 1.2, 0.8), "red", sub="writes /tmp/report"), W(0, 3.1, 2.4, "0", "red"), B("/tmp/report", 0, 1.7, "0.1", (7.4, 1.2, 0.8), "amber", mono=True, sub="a soft link!", hot=["0.1"]), W(0, 1.0, 0.3, "0.2", "amber", until="1.0"), B("/etc/passwd", 0, -0.4, "0.2", (7.4, 1.2, 0.8), "blue", mono=True), T("STOP", 0, 0.65, "1.0", 0.6, "green", z=0.8), T("who made this sign?", 0, -2.0, "1.0", 0.65, "amber"), T("not you: refused", 0, -3.3, "1.1", 0.7, "green")]),
  "A program of root always writes to the same name in slash T M P. But everybody may write there. So a bad user puts |a signpost with this name there first. It points to |an important file. And root's program would write over it.",
  "The kernel can stop this. |It looks who made the signpost. |Not you, and not the owner of the folder? Then it doesn't follow. On Ubuntu this guard is on.")
END(L, "In a folder for everybody, don't trust a signpost.", "Shared folder:", "trust nothing")

L = reel(6, "How Linux knows your time zone", "/etc/localtime is a soft link to the file of your city.", "One signpost decides what time it is")
L.scene("a", "How does it know?", dict(type="stage", acc="blue", items=[B("/etc/localtime", 0, 3.6, "0.1", (7.6, 1.3, 0.8), "amber", mono=True, sub="a soft link", hot=["0.1"]), P([[0, 2.8, 0.2], [-1.6, 2.0, 0.4], [-2.1, 1.2, 0.2]], "0.2", "green", until="1.0"), B("Kolkata", -2.2, 0.4, "0", (4.0, 1.4, 0.8), "green", hot=["0.2"]), B("Berlin", 2.2, 0.4, "0", (4.0, 1.4, 0.8), "blue", hot=["1.0"]), P([[0, 2.8, 0.2], [1.6, 2.0, 0.4], [2.1, 1.2, 0.2]], "1.0", "blue"), T("/usr/share/zoneinfo", 0, -1.2, "0.2", 0.55, "soft", mono=True), T("only the sign changes", 0, -2.8, "1.1", 0.7, "amber")]),
  "How does your Linux computer know which time it is in your city? |There's one small signpost, a soft link. |It points to a file with the rules of your time zone, for example Kolkata.",
  "You move to |Berlin? Linux doesn't copy anything. |It only turns the signpost to another file. And every program shows the new time.")
END(L, "Change the sign, not the city.", "Turn the sign,", "not the city")
