"""Reels for Linux 23, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux users"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx23_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 23, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Every app on your phone is a Linux user", "Android gives every app its own user number, so apps can't read each other's files.", "Your phone has 100 users. You are not one of them")
L.scene("a", "Who are they?", dict(type="stage", acc="green", items=[*[B(t, 0, 3.7 - i * 1.6, "0.1", (6.8, 1.3, 0.8), c, sub=u, d=i * 8) for i, (t, u, c) in enumerate([("chat", "UID 10112", "blue"), ("bank", "UID 10113", "amber"), ("game", "UID 10114", "violet")])], T("game reads the bank's files?", 0, -1.4, "1.0", 0.56, "red"), T("kernel: no", 0, -2.5, "1.1", 0.95, "green"), T("two users, two rooms", 0, -3.8, "1.2", 0.55, "soft")]),
  "Inside Android, there's a Linux kernel. And it has many users. Who are they? |Your apps! When you install one, it gets a user number of its own.",
  "|So can the game read the files of your bank? |The kernel says no. |For the kernel, they're two different people with two different rooms. An old idea for many people at one computer now protects you from your own apps.")
END(L, "Every app is a user, and every user has their own room.", "One app,", "one user")

L = reel(2, "backup2 is really root", "Any account with UID 0 has all rights of root.", "This harmless account is really root")
L.scene("a", "How do you see it?", dict(type="stage", acc="red", items=[row("root:x:0:0:...", 3.9, "0", "green", h=0.6), row("asha:x:1000:1000:...", 2.8, "0", "steel", h=0.6, d=6), row("backup2:x:0:0:...", 1.7, "0.1", "red", h=0.6, hot=["0.1"]), T("the third column: 0", 0, 0.3, "1.0", 0.7, "red"), T("0 = root, under any name", 0, -0.8, "1.0", 0.56, "amber", d=12), row("awk -F: '$3 == 0' /etc/passwd", -2.6, "1.1", "green", w=8.8, h=0.46, hot=["1.1"]), T("only root may come out", 0, -3.8, "1.1", 0.52, "green", d=12)]),
  "Three accounts on a server. Root, Asha, and |backup two. It looks harmless. But one of them is a hidden door. How do you see it?",
  "|Look at the third column. Zero! For the kernel, the number decides, not the name. And zero is root. |This line shows all accounts with a zero. On a healthy system, only root comes out. Try it on your own machine.")
END(L, "The name can lie. The number can't.", "The name lies,", "the number not")

L = reel(3, "One missing letter locks you out", "usermod -G without -a removes a user from all other groups.", "One missing letter, and sudo is gone")
L.scene("a", "What is missing?", dict(type="stage", acc="amber", items=[row("usermod -G docker asha", 3.8, "0", "red", h=0.55), T("sudo: gone", 0, 2.3, "0.1", 0.75, "red"), T("team: gone", 0, 1.3, "0.1", 0.75, "red", d=10), row("usermod -aG docker asha", -0.7, "1.0", "green", h=0.55, hot=["1.0"]), T("a = add", 0, -2.1, "1.0", 0.95, "green", d=10), T("then log out, and in again", 0, -3.6, "1.1", 0.55, "amber")]),
  "Asha needs one more group. You type this line, and suddenly |Asha can't use sudo any more, and is out of the team. What's missing?",
  "|A small A. It means add. Without it, the list is replaced, and all other groups are gone. |And if a new group doesn't work at once, log out, and in again.")
END(L, "User mod, always A G, never only G.", "usermod", "-aG")

L = reel(4, "This group is as strong as root", "Members of the docker group have root-level privileges, says Docker's documentation.", "'Just add yourself to this group.' Wait!")
L.scene("a", "What does this group give you?", dict(type="stage", acc="red", items=[row("usermod -aG docker ravi", 3.8, "0", "steel", h=0.55), T('"then you need no sudo"', 0, 2.6, "0", 0.55, "soft", d=12), B("ravi", 0, 1.1, "0.1", (6.0, 1.0, 0.8), "blue"), W(0, 0.5, -0.1, "0.1", "amber"), B("docker", 0, -0.8, "0.1", (6.0, 1.0, 0.8), "amber", mono=True, d=8), W(0, -1.4, -2.0, "1.0", "red"), B("root", 0, -2.7, "1.0", (6.0, 1.0, 0.8), "red", mono=True, hot=["1.0"]), T("laptop: fine.  server: think", 0, -4.1, "1.1", 0.52, "green")]),
  "Many tutorials say, put yourself into this group, then you don't need sudo. |But what does the group docker really give you?",
  "|The rights of root! Whoever may start containers can look at the whole disk with them. The documentation of Docker says it openly. |On your own laptop, that's all right. On a server, think twice who's in it.")
END(L, "Not only sudo is powerful. Check all the groups.", "docker group", "= root")

L = reel(5, "Why a web server has its own user", "Services run as their own user without login, so a break-in stays small.", "A user that can never log in. Why?")
L.scene("a", "What is it good for?", dict(type="stage", acc="blue", items=[row("www-data ... nologin", 3.8, "0", "amber", h=0.6), B("web server", 0, 2.0, "0.1", (7.4, 1.3, 0.8), "amber", sub="runs as www-data"), T("somebody breaks in ...", 0, 0.4, "1.0", 0.6, "red"), B("one small room", 0, -1.1, "1.1", (7.4, 1.3, 0.8), "green", sub="only the web files", hot=["1.1"]), T("your photos: no", 0, -2.7, "1.2", 0.65, "green"), T("passwords: no", 0, -3.7, "1.2", 0.65, "green", d=10)]),
  "There's a user on many servers called W W W data. It can never log in. What's it good for? |It's the user under which the web server runs.",
  "|If somebody breaks into the web server, |they're only W W W data. A small room with the web files. |Your photos? No. The passwords? No. A break-in stays small, because every service has its own user.")
END(L, "One service, one user, one small room.", "One service,", "one small room")

L = reel(6, "For Linux you are only a number", "The kernel works with user IDs, names are only for people.", "Linux doesn't know your name")
L.scene("a", "What does it know?", dict(type="stage", acc="amber", items=[B("asha", 0, 3.7, "0", (6.4, 1.3, 0.8), "green", mono=True, sub="for people"), W(0, 3.0, 2.4, "0.1", "amber"), B("1000", 0, 1.6, "0.1", (6.4, 1.4, 0.8), "amber", mono=True, sub="for the kernel", hot=["0.1"]), T("0  root", 0, -0.2, "1.0", 0.75, "red", mono=True), T("1-999  services", 0, -1.3, "1.1", 0.75, "violet", mono=True), T("1000+  people", 0, -2.4, "1.2", 0.75, "green", mono=True), T("type:  id", 0, -3.9, "1.3", 0.65, mono=True)]),
  "Linux calls you by your name when you log in. But the kernel doesn't know this name at all. What does it know? |Only a number. On the card of every file, there's the number of the owner.",
  "|Zero is root. |The small ones are services. |From one thousand on, on most systems, come the people. |Type I D, and you see who you really are.")
END(L, "Names are for people, numbers for the kernel.", "Type  id", "and see")
