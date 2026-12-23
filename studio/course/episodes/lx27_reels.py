"""Reels for Linux 27, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "chown"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx27_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 27, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Your own file belongs to root?", "A file belongs to whoever made it; sudo nano makes root's files.", "Your own file, and you may not change it?")
L.scene("a", "Why not?", dict(type="stage", acc="red", items=[row("$ sudo nano plan.txt", 3.9, "0.1", "amber", h=0.6), W(0, 3.3, 2.6, "0.2", "red"), row("root root plan.txt", 1.9, "0.2", "red", h=0.6, hot=["0.2"]), T("not where it is, but who made it", 0, 0.5, "0.3", 0.5, "amber"), row("$ sudo chown asha plan.txt", -1.3, "1.0", "green", w=8.8, h=0.48, hot=["1.0"]), row("asha root plan.txt", -2.6, "1.0", "green", h=0.6, d=14), T("in your home: no sudo", 0, -4.0, "1.1", 0.6, "green")]),
  "The file is in your home. You made it yourself, and now it's refused. Why? |Yesterday, you wrote sudo in front of the editor. |So root made the file, and it belongs to root. |It doesn't matter where a file is. It matters who made it.",
  "|This line gives it back to you. |And next time, no sudo in your own home. You never need it there.")
END(L, "The owner is who made it.", "No sudo", "in your home")

L = reel(2, "Why you can't give your file away", "Only root may change the owner, so owners can be trusted.", "It is your file. You may not give it away!")
L.scene("a", "Why is that forbidden?", dict(type="stage", acc="amber", items=[row("$ chown ravi virus.sh", 3.9, "0", "steel", h=0.58), T("Operation not permitted", 0, 2.7, "0", 0.6, "red", d=12), B("I write something bad", 0, 1.1, "0.1", (7.8, 1.1, 0.8), "red", h=0.5), W(0, 0.5, -0.2, "0.2", "red"), B("and put ravi's name on it", 0, -0.9, "0.2", (7.8, 1.1, 0.8), "blue", h=0.5, hot=["0.2"]), T("no name could be trusted", 0, -2.6, "1.0", 0.6, "amber"), T("only root may do it", 0, -3.8, "1.1", 0.65, "green")]),
  "You want to give your own file to Ravi, and Linux says no. Why is that forbidden? |Imagine, somebody writes a bad program, |and then puts the name of Ravi on it.",
  "|Then you couldn't trust the owner of any file any more. |So only root may change the owner. With sudo, it works, and then there's also a record of who did it.")
END(L, "An owner must be a name you can trust.", "Only root", "gives files away")

L = reel(3, "umask: why every new file is 644", "Programs ask for 666, the umask 022 takes w from group and others.", "Who decided that your new file is 644?")
L.scene("a", "Who decided that?", dict(type="stage", acc="violet", items=[B("666", 0, 3.7, "0.1", (6.6, 1.4, 0.8), "steel", mono=True, sub="the program asks for this", h=0.85), W(0, 3.0, 2.3, "0.2", "violet"), B("umask 022", 0, 1.5, "0.2", (6.6, 1.4, 0.8), "violet", mono=True, sub="takes rights away", hot=["0.2"], h=0.75), W(0, 0.8, 0.1, "0.3", "green"), B("644", 0, -0.7, "0.3", (6.6, 1.4, 0.8), "green", mono=True, sub="rw-r--r--", h=0.85), T("umask 077  ->  600", 0, -2.6, "1.0", 0.68, "red", mono=True), T("only for you, from the start", 0, -3.6, "1.0", 0.52, "soft", d=12)]),
  "You make a new file, and it has six four four. Who decided that? |The program asks for a lot, six six six. Reading and writing for everybody. |But then comes a mask, and takes the writing away from the group and the others. |What's left is six four four.",
  "|Set the mask to zero seven seven, and a new file is only for you, from its first moment. The mask never gives something. It only takes away.")
END(L, "U mask, the mask at the birth of a file.", "umask takes", "rights away")

L = reel(4, "The backup that shows all customers", "New backup files are readable for everybody unless the umask is set first.", "The database is locked. Its backup is open")
L.scene("a", "How can that happen?", dict(type="stage", acc="red", items=[B("database", 0, 3.8, "0", (7.0, 1.2, 0.8), "green", sub="with a password"), W(0, 3.1, 2.4, "0.1", "amber"), row("-rw-r--r-- shop.sql", 1.7, "0.1", "red", h=0.6, hot=["0.1"]), T("everybody here may read it", 0, 0.5, "0.2", 0.55, "red"), row("umask 077", -1.2, "1.0", "green", w=6.0, h=0.7, hot=["1.0"]), row("-rw------- shop.sql", -2.6, "1.1", "green", h=0.6), T("closed from the first moment", 0, -4.0, "1.1", 0.5, "soft", d=12)]),
  "A shop has a database with a strong password. Every night, a script makes a copy of it. |And the copy is a normal new file, six four four. |So every user on this server can read all the customers. How do you repair it?",
  "|One line at the top of the script, U mask, zero seven seven. |Now the copy is closed from its first moment. Look into your own backup folder. Which rights do you see?")
END(L, "A copy needs the same lock as the original.", "Lock the copy,", "too")

L = reel(5, "The container may not write", "Containers compare user numbers; give the folder to the right number instead of 777.", "Docker: Permission denied. Don't type 777!")
L.scene("a", "What is the real reason?", dict(type="stage", acc="blue", items=[B("database in a container", 0, 3.8, "0", (8.2, 1.3, 0.8), "blue", sub="runs as number 999", h=0.5), W(0, 3.1, 2.3, "0.1", "red"), B("your folder", 0, 1.5, "0.1", (8.2, 1.3, 0.8), "amber", sub="belongs to number 1000", h=0.5), T("999 is not 1000", 0, 0.0, "0.2", 0.85, "red"), row("sudo chown -R 999:999 data", -1.7, "1.0", "green", w=8.9, h=0.47, hot=["1.0"]), T("only the database may write", 0, -3.2, "1.1", 0.52, "green")]),
  "A database in a container, |a folder from your computer, and at once, permission denied. What's the real reason? |In the container, the database has the number nine nine nine. Your folder belongs to number one thousand. And the kernel only compares numbers.",
  "|So give the folder to this number. You can write a number instead of a name. |Now the database may write, and nobody else. With seven seven seven, everybody could.")
END(L, "First the owner, then the rights.", "Check the", "numbers")

L = reel(6, "The file of a user who is gone", "A new user can inherit the number and files of a deleted user.", "The trainee can read the salaries. Why?")
L.scene("a", "How is that possible?", dict(type="stage", acc="violet", items=[row("1007  salaries.ods", 3.9, "0", "amber", h=0.6), T("user 1007 was deleted", 0, 2.6, "0.1", 0.58, "soft"), T("the file stayed", 0, 1.8, "0.1", 0.58, "soft", d=12), B("new trainee", 0, 0.2, "0.2", (7.4, 1.4, 0.8), "red", sub="gets the free number 1007", hot=["0.2"]), row("find / -xdev -nouser", -2.0, "1.0", "green", h=0.58, hot=["1.0"]), T("all files without an owner", 0, -3.3, "1.0", 0.55, "green", d=12)]),
  "A new trainee starts today, and can read the file with all salaries. How is that possible? |The file belonged to somebody who left. The user was deleted, but the file stayed, with the number one thousand and seven. |And the new trainee got exactly this number.",
  "|This line finds all files whose owner doesn't exist any more. Security checklists ask for it. Then somebody has to decide. Give it to a real person, or delete it.")
END(L, "No file without an owner.", "Find them:", "-nouser")
