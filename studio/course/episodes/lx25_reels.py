"""Reels for Linux 25, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux permissions"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx25_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 25, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Read rwx in 1 second", "Ten signs: kind, owner, group, others.", "-rwxr-x--- What does that say?")
L.scene("a", "How do you read it?", dict(type="stage", acc="green", items=[T("-rwxr-x---", 0, 4.0, "0", 0.95, "amber", mono=True), row("-     a file", 2.2, "0.1", "steel", w=7.4, h=0.6), row("rwx   owner: all", 0.8, "0.2", "green", w=7.4, h=0.6, hot=["0.2"]), row("r-x   group: read, start", -0.6, "0.3", "blue", w=8.4, h=0.52, hot=["0.3"]), row("---   others: nothing", -2.0, "0.4", "red", w=8.0, h=0.55, hot=["0.4"]), T("a line = no", 0, -3.7, "1.0", 0.75, "red")]),
  "This looks like a secret code. How do you read it? Cut it into pieces! |First, one sign for the kind. Here, a file. |Then three for the owner, |three for the group, |and three for all others.",
  "Read, write, execute, always in this order. |And a line means, no. So the owner may do everything, the group may read and start it, and a stranger gets nothing.")
END(L, "One, three, three, three. Now you can read it.", "1 + 3 + 3 + 3", "that's all")

L = reel(2, "The owner may not, everybody else may", "Only the first piece that fits decides.", "Everybody may read it. Only the owner may not!")
L.scene("a", "How can that be?", dict(type="stage", acc="red", items=[T("----rwxrwx  asha", 0, 4.0, "0", 0.75, "amber", mono=True), B("asha, the owner", 0, 2.4, "0.1", (7.4, 1.2, 0.8), "red", sub="Permission denied", hot=["0.1"]), B("ravi, a stranger", 0, 0.8, "0.2", (7.4, 1.2, 0.8), "green", sub="may read it"), T("are you the owner?", 0, -1.1, "1.0", 0.6), T("yes: only these 3 signs count", 0, -2.1, "1.1", 0.5, "red"), T("and then it stops", 0, -3.0, "1.1", 0.55, "red", d=12)]),
  "This file belongs to Asha. |But when Asha wants to read it, permission denied. |And Ravi, a stranger, may read it! How can that be?",
  "The kernel asks one question after the other. |Are you the owner? Yes. |Then only the first three signs count, and here they're empty. It doesn't look any further. I tried it, and it really works like this. The owner can repair it, of course, with C H mod.")
END(L, "The first piece that fits decides.", "The first fit", "decides")

L = reel(3, "x on a folder is a door", "On folders, r lists names, w changes the list, x lets you in.", "What does x mean on a folder? You can't start a folder!")
L.scene("a", "So what is it?", dict(type="stage", acc="violet", items=[row("drwxr-xr-x  photos", 4.0, "0", "steel", h=0.6), B("x", 0, 2.1, "0.1", (6.4, 1.7, 0.8), "red", mono=True, sub="the door: you may go in", h=0.9, hot=["0.1"]), B("r", 0, 0.1, "1.0", (6.4, 1.5, 0.8), "green", mono=True, sub="read the list of names", h=0.8), B("w", 0, -1.7, "1.1", (6.4, 1.5, 0.8), "amber", mono=True, sub="new, rename, delete", h=0.8), T("no x? then nothing works", 0, -3.6, "1.2", 0.6, "red")]),
  "X means execute, start it. But here's an X on a folder. You can't start a folder! So what is it? |It's the door. With X, you may go in, and reach what's inside.",
  "|R means, you may read the list of the names. |W means, you may change the list. New files, new names, and delete. |And without the X, you can't reach a single file in there, even if the file itself is open for everybody.")
END(L, "On a folder, X is the door.", "x on a folder", "= the door")

L = reel(4, "SSH ignores your key", "A private key that others may read is refused.", "Your key is right. SSH ignores it anyway")
L.scene("a", "What is wrong?", dict(type="stage", acc="red", items=[T("UNPROTECTED", 0, 4.1, "0", 0.75, "red", mono=True), T("PRIVATE KEY FILE!", 0, 3.2, "0", 0.75, "red", mono=True), row("-rw-r--r-- key.pem", 1.6, "0.1", "amber", h=0.6), T("everybody here may read it", 0, 0.4, "0.2", 0.55, "red"), row("chmod 600 key.pem", -1.3, "1.0", "steel", h=0.6, hot=["1.0"]), row("-rw------- key.pem", -2.5, "1.0", "green", h=0.6, d=12), T("only you", 0, -3.9, "1.1", 0.75, "green")]),
  "You have a new server, and the right key. But S S H shows this warning, and ignores the key. What's wrong? |Look at the rights. The last signs say, |everybody on this computer may read your secret key.",
  "So the program protects you from yourself. |This line repairs it. |Now only you can read and write it, and the login works.")
END(L, "A secret key is only for you.", "Secret file?", "chmod 600")

L = reel(5, "Was your home open for everybody?", "Before Ubuntu 21.04, new home folders were readable for all users.", "Can other users look into your home?")
L.scene("a", "How do you check it?", dict(type="stage", acc="amber", items=[row("$ ls -ld ~", 4.0, "0.1", "steel", h=0.65), T("drwxr-xr-x", 0, 2.4, "0.2", 0.95, "red", mono=True), T("the last three: come in!", 0, 1.3, "0.2", 0.55, "red", d=10), T("drwxr-x---", 0, -0.6, "1.0", 0.95, "green", mono=True), T("since Ubuntu 21.04, new users", 0, -1.7, "1.0", 0.5, "green", d=10), T("old machines keep the old rights", 0, -3.4, "1.1", 0.5, "amber")]),
  "There are several users on one computer. Can they look into your home folder? How do you check it? |With this line. |Look at the last three signs. R, line, X means, everybody may come in and look around.",
  "For many years, Ubuntu made it like this. |In twenty twenty one, they changed it for new users. Now, the others get nothing. |But an old machine that was only updated kept the old rights. So look at yours today.")
END(L, "Old settings stay, until somebody looks.", "Check yours:", "ls -ld ~")

L = reel(6, "Everybody may read it. Permission denied?", "A closed folder on the way blocks you, namei -l shows it.", "The file is open. Still: Permission denied")
L.scene("a", "Where is the problem?", dict(type="stage", acc="blue", items=[row("-rw-r--r-- a.txt", 4.0, "0", "green", h=0.6), T("Permission denied", 0, 2.8, "0", 0.65, "red", d=12), row("$ namei -l /home/ravi/a.txt", 1.3, "0.1", "steel", w=8.8, h=0.47), row("drwxr-xr-x  /", 0.0, "1.0", "green", w=7.6, h=0.55), row("drwxr-xr-x  home", -1.1, "1.0", "green", w=7.6, h=0.55, d=8), row("drwxr-x---  ravi", -2.2, "1.1", "red", w=7.6, h=0.55, hot=["1.1"]), T("closed for you", 0, -3.6, "1.1", 0.65, "red", d=12)]),
  "This file says, everybody may read it. But you get permission denied. Where's the problem? |Don't look at the file. Look at the way! This command shows every folder up to it.",
  "|The first door is open, the second one, too. |But the folder of Ravi has no X for the others. This door is closed, so you never reach the file.")
END(L, "To reach a file, every door must be open.", "Check every", "door")
