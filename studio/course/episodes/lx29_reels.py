"""Reels for Linux 29, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "suid"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx29_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 29, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "The strange s in rwsr-xr-x", "SUID: a program runs with its owner's rights.", "rwsr-xr-x. What is this small s?")
L.scene("a", "What does it do?", dict(type="stage", acc="red", items=[row("-rwsr-xr-x root passwd", 3.9, "0", "amber", w=8.6, h=0.55), T("s", 0, 2.4, "0.1", 1.6, "red", mono=True), T("runs with the rights of its owner", 0, 1.0, "0.1", 0.5, "red", d=10), B("you", -2.7, -0.7, "0.2", (3.2, 1.2, 0.8), "green"), dict(k="wire", pts=[[-1.0, -0.7, 0], [0, -0.55, 0.1], [0.9, -0.7, 0]], at="0.2", color="amber"), B("as root", 2.7, -0.7, "0.2", (3.4, 1.2, 0.8), "red"), T("so you can change your password", 0, -2.4, "1.0", 0.5, "green"), T("in a file that you can't read", 0, -3.3, "1.0", 0.5, "soft", d=12)]),
  "Every right is R, W, or X. But here, there's an S. What does it do? |It's called S U I D. This program doesn't run with your rights. It runs with the rights of its owner. |The owner is root, so for one moment, it works as root for you.",
  "|That's how you can change your own password, although you may not even read the file where it's stored. The program checks who you are, and changes only your line.")
END(L, "S means, with the rights of the owner.", "s = the owner's", "rights")

L = reel(2, "A mistake that waited 12 years", "PwnKit: a bug in the SUID program pkexec, May 2009 to January 2022.", "One mistake. 12 years. Every user could be root")
L.scene("a", "Why was it so strong?", dict(type="stage", acc="red", items=[row("-rwsr-xr-x root pkexec", 3.9, "0", "amber", w=8.6, h=0.55), B("May 2009", 0, 2.1, "0.1", (7.0, 1.1, 0.8), "steel", sub="the mistake comes in"), W(0, 1.4, 0.5, "0.2", "red"), B("January 2022", 0, -0.3, "0.2", (7.0, 1.1, 0.8), "red", sub="somebody finds it", hot=["0.2"]), T("the s: it runs as root", 0, -2.1, "1.0", 0.6, "red"), T("fix: update", 0, -3.2, "1.1", 0.65, "green"), T("until then: take the s away", 0, -4.0, "1.1", 0.5, "green", d=12)]),
  "P K exec is a small program on nearly every big Linux system. |In two thousand nine, a mistake came into it. |And only twelve years later, a security company found it. Every normal user could become root with it! Why was it so strong?",
  "|Because the program has an S. It runs as root, whoever starts it. So a mistake in it is a mistake with full power. |The answer was an update. And until it came, they said, take the S away.")
END(L, "Every S must be a perfect program.", "Few s, fast", "updates")

L = reel(3, "You can write in /tmp, but not delete", "The sticky bit: only the owner deletes a file.", "Everybody may write here. Why can't you delete?")
L.scene("a", "What stops you?", dict(type="stage", acc="violet", items=[T("drwxrwxrwt", 0, 4.0, "0", 0.95, "amber", mono=True), T("/tmp", 0, 3.0, "0", 0.65, "soft", mono=True), row("asha.tmp", 1.5, "0.1", "green", w=6.0, h=0.65), row("ravi$ rm asha.tmp", 0.2, "0.1", "blue", h=0.6, d=10), T("Operation not permitted", 0, -1.1, "0.2", 0.6, "red"), T("t", 0, -2.5, "1.0", 1.3, "violet", mono=True), T("delete only what is yours", 0, -3.8, "1.1", 0.58, "green")]),
  "In the folder T M P, everybody has all rights. Normally, this means, everybody can delete everything. |But Ravi can't delete the file of Asha. |What stops them?",
  "|Look at the last letter. It's not an X, it's a T. The sticky bit. |In this folder, you may only delete what's yours. So hundreds of programs can share one place, and nobody throws away the files of the others.")
END(L, "T at the end, only delete your own.", "t = delete only", "your own")

L = reel(4, "One letter makes a team folder work", "chmod g+s on a folder: new files take over the folder's group.", "Why can't your team open your file?")
L.scene("a", "How do you repair it?", dict(type="stage", acc="blue", items=[B("team folder", 0, 3.8, "0", (7.4, 1.2, 0.8), "amber", sub="group: team"), B("your new file", 0, 2.1, "0.1", (7.4, 1.2, 0.8), "red", sub="group: you alone", hot=["0.1"]), row("$ chmod g+s project", 0.2, "1.0", "green", h=0.58, hot=["1.0"]), T("drwxrwsr-x", 0, -1.1, "1.0", 0.8, "blue", mono=True, d=10), B("the next new file", 0, -2.7, "1.1", (7.4, 1.2, 0.8), "green", sub="group: team, by itself")]),
  "You put a file into the folder of the team, and nobody can work with it. |Because a new file gets your own group, not the group of the team. How do you repair it, once and for all?",
  "|G, plus S, on the folder. Look, there's an S at the group now. |From now on, every new file in it gets the group of the folder, by itself. Then the group also needs the right to write.")
END(L, "G plus S, and the folder gives its group.", "g+s for the", "team folder")

L = reel(5, "Find every program that runs as root", "find / -perm -4000 lists all SUID programs.", "Which programs on your Linux run as root for everybody?")
L.scene("a", "How do you find them?", dict(type="stage", acc="green", items=[row("find / -xdev -perm -4000", 3.9, "0.1", "green", w=8.6, h=0.52, hot=["0.1"]), row("/usr/bin/passwd", 2.4, "0.2", "steel", w=7.4, h=0.58), row("/usr/bin/sudo", 1.3, "0.2", "steel", w=7.4, h=0.58, d=6), row("/usr/bin/mount", 0.2, "0.2", "steel", w=7.4, h=0.58, d=12), T("known, and needed", 0, -0.9, "0.2", 0.55, "green", d=18), row("/tmp/.x", -2.3, "1.0", "red", w=7.4, h=0.65, hot=["1.0"]), T("alarm!", 0, -3.6, "1.0", 0.85, "red", d=10)]),
  "Some programs run as root, whoever starts them. How do you find them all? |With this line. Four thousand stands for the S. |Passwd, sudo, mount, they're known, and the system needs them. On my small test machine, there are eleven.",
  "|But if there's one in T M P, or in somebody's home, that's an alarm. An attacker may have left a back door. Don't start it, don't delete it, tell the security team. And save your list today, so that you see a change tomorrow.")
END(L, "Know your list, and you see what's new.", "Know your list", "of s programs")

L = reel(6, "How ping lost its power", "ping went from SUID root to one capability to none on many systems.", "ping had all the power of root. For one packet!")
L.scene("a", "How do you give it less?", dict(type="stage", acc="amber", items=[B("SUID root", 0, 3.6, "0.1", (8.0, 1.5, 0.8), "red", sub="all the power, for many years", h=0.7), W(0, 2.8, 2.0, "1.0", "amber"), B("one single right", 0, 1.1, "1.0", (6.6, 1.5, 0.8), "amber", sub="cap_net_raw", hot=["1.0"], h=0.65), W(0, 0.3, -0.5, "1.1", "green"), B("nothing", 0, -1.4, "1.1", (4.8, 1.5, 0.8), "green", sub="a safe door in the kernel", hot=["1.1"], h=0.65), T("the same work, less power", 0, -3.5, "1.2", 0.58, "green")]),
  "Ping asks another computer, are you there? It needs one special packet for that. |So for many years, it had all the power of root. For one packet! How do you give it less?",
  "|First, the power of root was cut into small pieces, and ping got only one of them. |Today, on many systems, the kernel has a safe door for exactly this job, and ping needs nothing at all. |The same work, with less and less power. That's how good security grows.")
END(L, "Give one right, not all of them.", "Same work,", "less power")
