"""Reels for Linux 30, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux process"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx30_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 30, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "158 programs on 4 cores", "The kernel switches between processes in milliseconds, and most of them sleep.", "4 cores run 158 programs. How?")
L.scene("a", "How can that be?", dict(type="stage", acc="blue", items=[B("1 core", 0, 3.8, "0.1", (6.0, 1.1, 0.8), "blue"), *[B(t, -3.3 + (i % 4) * 2.2, 2.2 - (i // 4) * 1.1, "0.1", (2.0, 0.85, 0.7), c, h=0.42, d=8 + i * 6) for i, (t, c) in enumerate([("nano", "green"), ("web", "violet"), ("music", "amber"), ("clock", "blue"), ("nano", "green"), ("web", "violet"), ("music", "amber"), ("clock", "blue")])], T("a few milliseconds each", 0, 0.0, "0.2", 0.55, "soft"), T("and the secret:", 0, -1.7, "1.0", 0.55, "soft"), T("nearly all of them sleep", 0, -2.7, "1.0", 0.7, "green", d=10), T("waiting for a key, a visitor", 0, -3.7, "1.1", 0.5, "soft")]),
  "My small machine has four cores, but one hundred and fifty eight processes live on it. How can that be? |A core works for one program, then for the next one, and the next one. |Every one gets only a few milliseconds. It's so fast that you think, everything runs at the same time.",
  "|And there's a secret. Nearly all of them sleep! |They're waiting for a key, for a visitor, for the disk. In this time, they need no core at all.")
END(L, "Fast switching, and a lot of sleep.", "Most programs", "just sleep")

L = reel(2, "One letter too many: a crypto miner", "kdevtmpfs is the kernel, kdevtmpfsi is the Kinsing miner.", "One of these two names steals your computer")
L.scene("a", "Which one is it?", dict(type="stage", acc="red", items=[row("kdevtmpfs", 3.6, "0", "green", w=7.4, h=0.8), row("kdevtmpfsi", 2.1, "0", "red", w=7.4, h=0.8, d=8), T("one i more: a miner", 0, 0.8, "0.1", 0.7, "red"), row("ls -l /proc/3317/exe", -0.9, "1.0", "steel", h=0.58), row("-> /tmp/kdevtmpfsi", -2.1, "1.0", "red", h=0.62, d=14, hot=["1.0"]), T("the kernel has no file in /tmp", 0, -3.6, "1.1", 0.52, "green")]),
  "Your server is slow, and you see these names. One is a part of the kernel. The other one is making money for a thief. Which one is it? |The one with the I at the end. It belongs to the malware Kinsing.",
  "|Don't trust the name. Ask the kernel where the process comes from. This one comes from the folder T M P. |A real part of the kernel has no file there at all.")
END(L, "Names can lie. Look at slash proc.", "Check", "/proc/PID/exe")

L = reel(3, "ps shows your password to everybody", "Command lines are visible to all users, so never put a password in them.", "Everybody on this server can see your password")
L.scene("a", "How is that possible?", dict(type="stage", acc="amber", items=[row("backup --password=Sun99", 3.8, "0", "steel", w=8.6, h=0.52), row("ravi$ ps aux", 2.1, "0.1", "blue", w=6.4, h=0.62), row("root backup --password=Sun99", 0.8, "0.2", "red", w=8.9, h=0.46, hot=["0.2"]), T("the line is public", 0, -0.6, "0.2", 0.65, "red", d=14), T("let the program ask you", 0, -2.3, "1.0", 0.6, "green"), T("or a file with chmod 600", 0, -3.4, "1.1", 0.6, "green")]),
  "You start a backup, and write the password into the line. Everybody on this server can see it! How is that possible? |Ravi, a normal user, types P S. |It shows all processes, with their whole command line.",
  "|So let the program ask you for the password. |Or put it into a file that only you can read. The documentation of MySQL gives the same warning.")
END(L, "Never a password in a command line.", "Never a password", "in the line")

L = reel(4, "The file is deleted, the program still runs", "Copy /proc/PID/exe to recover a deleted program before stopping it.", "The attacker deleted the file. You can still get it back")
L.scene("a", "Where is it now?", dict(type="stage", acc="violet", items=[B("process 3317", 0, 3.7, "0", (7.0, 1.2, 0.8), "red", sub="still running"), T("its file: deleted", 0, 2.4, "0", 0.6, "soft", d=12), row("/proc/3317/exe", 1.0, "0.1", "amber", w=7.4, h=0.65, hot=["0.1"]), T("(deleted), but still there", 0, -0.1, "0.1", 0.55, "amber", d=12), row("cp /proc/3317/exe evidence", -1.7, "1.0", "green", w=8.7, h=0.5, hot=["1.0"]), T("first copy, then stop", 0, -3.4, "1.1", 0.7, "red")]),
  "A strange program is running on your server, but its file is gone. The attacker has deleted it. Where is it now? |As long as the process runs, the kernel keeps it. And here's the way to it.",
  "|A simple copy brings it back. I tried it, and the copy was the same, byte by byte. |But be careful. If you stop the process first, the evidence is gone for ever.")
END(L, "First copy, then stop.", "First copy,", "then stop")

L = reel(5, "What does load average 14 mean?", "The load compared with the number of cores tells whether processes wait.", "load average: 14.14, 14.25, 14.39. Is that bad?")
L.scene("a", "Is that bad?", dict(type="stage", acc="amber", items=[T("14.14  14.25  14.39", 0, 3.9, "0", 0.75, "amber", mono=True), T("last 1,   5,   15 minutes", 0, 2.9, "0.1", 0.52, "soft"), *[B("", -3.0 + i * 2.0, 1.2, "0.2", (1.6, 1.2, 0.8), "green", d=i * 5) for i in range(4)], T("4 cores work", 0, 0.1, "0.2", 0.5, "green", d=18), *[B("", -3.6 + i * 0.8, -1.4, "0.3", (0.6, 0.9, 0.7), "red", d=i * 3) for i in range(10)], T("10 wait in a line", 0, -2.5, "0.3", 0.55, "red", d=20), T("compare it with your cores", 0, -3.9, "1.0", 0.55, "amber")]),
  "Three numbers, and nobody explains them. Is fourteen bad? |They're for the last one, five, and fifteen minutes. |This is from my own machine. It has four cores, so four can work. |And about ten are waiting in a line.",
  "So the number alone tells you nothing. |Compare it with your cores. Fourteen on a machine with thirty two cores is a quiet day. In my case, it's drawing the pictures for this video.")
END(L, "Load bigger than the cores, somebody waits.", "Load > cores", "= waiting")

L = reel(6, "What is a zombie process?", "A zombie is finished, only its card is left for the parent.", "There is a zombie on your Linux!")
L.scene("a", "Is it dangerous?", dict(type="stage", acc="violet", items=[T("Z", 0, 3.6, "0", 1.7, "violet", mono=True), B("child: finished", 0, 1.6, "0.1", (7.4, 1.2, 0.8), "steel", sub="memory given back, no core"), B("its card is left", 0, -0.1, "0.2", (7.4, 1.2, 0.8), "violet", sub="how did it end?", hot=["0.2"]), B("parent", 0, -1.8, "1.0", (7.4, 1.2, 0.8), "amber", sub="forgot to read it"), T("1 is harmless, 1000 is a bug", 0, -3.6, "1.1", 0.55, "green")]),
  "Top tells you, one zombie. Is it dangerous? |A zombie is a process that's already finished. It needs no memory, and no core. |Only its card is left, with the answer to the question, how did it end?",
  "|The parent has to read this card. As long as it doesn't, the zombie stays. You can't kill it, it's dead already. |One of them does no harm. If there are a thousand, the parent has a mistake.")
END(L, "A zombie is only a card that nobody read.", "Already dead,", "only a card")
