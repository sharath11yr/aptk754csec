"""Reels for Linux 41, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux firewall"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx41_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 41, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "How to lock yourself out of your own server", "ufw: allow 22 before enable.", "One command, and you never get in again")
L.scene("a", "What went wrong?", dict(type="stage", acc="red", items=[row("sudo ufw enable", 3.8, "0.1", "red", w=8.0, h=0.68, hot=["0.1"]), T("your login is not on the list", 0, 2.6, "0.1", 0.55, "red", d=12), T("the right order", 0, 1.0, "1.0", 0.62, "soft"), row("1  sudo ufw allow 22/tcp", -0.3, "1.0", "green", w=8.6, h=0.54, hot=["1.0"]), row("2  sudo ufw enable", -1.6, "1.1", "amber", w=8.6, h=0.54, hot=["1.1"]), T("locked out? use the provider's console", 0, -3.6, "1.2", 0.45, "blue")]),
  "Somebody wants to make their server safer, and types one command. And then, they never get in again. What went wrong? |They switched on the firewall, and their own login wasn't on the list.",
  "|So always first allow twenty two, the door of S S H. |Then switch it on. And keep this window open, until a second login works. |If it has happened already, your provider has a console on the website. It's like a screen on the machine.")
END(L, "First your own door, then the guard.", "allow 22,", "then enable")

L = reel(2, "Close everything first. Why?", "Default deny: allow only what you need.", "Forbid the bad, or allow the good?")
L.scene("a", "Which one is safer?", dict(type="stage", acc="green", items=[B("allow all, forbid the bad", 0, 3.6, "0.1", (8.4, 1.3, 0.8), "red", h=0.5), T("you must know every danger", 0, 2.4, "0.1", 0.52, "red", d=12), T("also the ones of tomorrow", 0, 1.6, "0.1", 0.45, "soft", d=20), B("forbid all, allow the good", 0, -0.1, "0.2", (8.4, 1.3, 0.8), "green", h=0.5, hot=["0.2"]), T("you must know 3 lines", 0, -1.3, "0.2", 0.55, "green", d=12), T("default deny", 0, -3.4, "1.0", 0.95, "amber")]),
  "There are two ways to write the list for a firewall. Which one is safer? |Allow everything, and forbid what's bad. But then you'd have to know every danger, also the ones of tomorrow. |Or forbid everything, and allow only what you need. Your login, your website. That's all.",
  "|This is called default deny. And if you forget something, a program doesn't work, and you notice it at once. In the other way, only the attacker notices.")
END(L, "Closed first, then open what you need.", "Default:", "closed")

L = reel(3, "The firewall says closed. It is open", "Docker's published ports bypass ufw rules.", "ufw says closed. The whole world can enter")
L.scene("a", "Who opened the door?", dict(type="stage", acc="violet", items=[row("ufw deny 8080", 3.8, "0", "green", w=8.0, h=0.65), row("docker run -p 8080:80", 2.3, "0.1", "red", w=8.4, h=0.55, hot=["0.1"]), T("Docker's rules act first", 0, 0.9, "0.1", 0.6, "red", d=14), T("ufw never sees the packet", 0, 0.0, "0.1", 0.5, "soft", d=24), row("-p 127.0.0.1:8080:80", -1.8, "1.0", "green", w=8.4, h=0.58, hot=["1.0"]), T("only inside this machine", 0, -2.9, "1.0", 0.55, "green", d=10), T("test from outside!", 0, -4.1, "1.1", 0.62, "amber")]),
  "Your firewall says that this door is closed. And the whole world can come in. Who opened it? |Docker. If you start a container with a port, Docker writes its own rules. And they act before U F W even sees the packet.",
  "|So put one two seven in front. Now the door is only inside the machine. |And never believe only the list. Knock from another computer, and see what really happens.")
END(L, "Don't believe the list, test it.", "Test it", "from outside")

L = reel(4, "All closed. How can Google answer?", "Stateful firewall: replies to your own connections pass.", "Everything is forbidden, and the web still works?")
L.scene("a", "How can the answer come in?", dict(type="stage", acc="violet", items=[T("incoming: deny", 0, 3.9, "0", 0.75, "red", mono=True), B("you ask", 0, 2.4, "0.1", (7.0, 1.1, 0.8), "blue", h=0.6), W(0, 1.8, 1.1, "0.2", "violet"), B("the guard makes a note", 0, 0.4, "0.2", (8.0, 1.1, 0.8), "violet", h=0.52, hot=["0.2"]), W(0, -0.2, -0.9, "1.0", "green"), B("the answer: known, come in", 0, -1.6, "1.0", (8.4, 1.1, 0.8), "green", h=0.48, hot=["1.0"]), T("established", 0, -3.3, "1.1", 0.8, "amber", mono=True)]),
  "Your firewall forbids everything that comes from outside. And you still see every website. How can the answer come in? |First, you ask. |And the guard makes a note. My owner has called this server.",
  "|The answer belongs to a call that it knows, so it may come in. A stranger, who calls first, may not. |In the rules, this is called established. That's why you never have to open a door only for surfing.")
END(L, "Answers yes, strangers no.", "Answers: yes", "strangers: no")

L = reel(5, "One open door infected 150 countries", "WannaCry and port 445, May 2017.", "No click, no mail. Only one open door")
L.scene("a", "How did it get in?", dict(type="stage", acc="red", items=[T("WannaCry, May 2017", 0, 3.9, "0", 0.65, "soft"), row(": 445", 2.4, "0.1", "red", w=6.0, h=0.95, hot=["0.1"]), T("shared folders of Windows", 0, 1.2, "0.1", 0.55, "soft", d=10), T("from machine to machine", 0, 0.0, "0.2", 0.62, "red"), T("150 countries", 0, -1.1, "0.2", 0.85, "red", d=12), T("1  close the door to the street", 0, -2.8, "1.0", 0.52, "green"), T("2  install the repair", 0, -3.7, "1.1", 0.52, "green")]),
  "Nobody clicked on anything, and their computers were encrypted. How did it get in? |Through one open door, four hundred and forty five. There, Windows offers its shared folders. |The worm jumped from machine to machine, in more than a hundred and fifty countries.",
  "|Nobody on the street needs your shared folders. So this door must be closed at the edge of your network. |And there was a repair, already two months old. You need both.")
END(L, "Who needs this door? If nobody, close it.", "Who needs", "this door?")

L = reel(6, "Only one machine may reach the database", "ufw allow from ADDRESS to any port 5432.", "A database is open for the world. Fix it in one line")
L.scene("a", "Which line is it?", dict(type="stage", acc="green", items=[row("5432   ALLOW   Anywhere", 3.7, "0", "red", w=8.8, h=0.52), T("the whole world", 0, 2.6, "0", 0.55, "red", d=10), row("sudo ufw allow", 0.9, "0.1", "green", w=8.0, h=0.62), row("from 10.0.0.5", -0.3, "0.2", "amber", w=8.0, h=0.62, hot=["0.2"]), row("to any port 5432", -1.5, "0.3", "green", w=8.0, h=0.62), T("only the web server", 0, -2.8, "0.2", 0.55, "amber", d=10), T("then delete the old line", 0, -4.1, "1.0", 0.55, "red")]),
  "Anywhere. The whole world may knock on your database. You can fix it with one line. Which one? |Allow, |from this one address, that's your web server, |to this door.",
  "|Then delete the old line. Look at the numbers with, status numbered, and delete it by its number. Now somebody on the street doesn't even see that there's a database.")
END(L, "Not only which door, also for whom.", "Which door?", "And for whom?")
