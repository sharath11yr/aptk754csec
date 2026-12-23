"""Reels for Linux 45, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux security"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx45_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 45, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "62 passwords took over 600,000 devices", "Mirai 2016 used factory passwords.", "62 passwords. 600,000 cameras and routers")
L.scene("a", "How was that possible?", dict(type="stage", acc="red", items=[T("Mirai, 2016", 0, 3.9, "0", 0.65, "soft"), row("admin / admin", 2.6, "0.1", "red", w=7.6, h=0.68), row("root / 12345", 1.4, "0.1", "red", w=7.6, h=0.68, d=10), T("from the factory", 0, 0.4, "0.1", 0.5, "amber", d=18), T("600,000 devices", 0, -1.1, "0.2", 0.85, "red"), T("Twitter and Netflix: hard to reach", 0, -2.1, "0.2", 0.5, "soft", d=14), T("first step: a new password", 0, -3.8, "1.0", 0.62, "green")]),
  "A program with only about sixty passwords took over six hundred thousand devices. How was that possible? |They were the passwords from the factory. Admin, admin. Root, one two three four five. Nobody had changed them. |Cameras, routers, video recorders. Together, they attacked a big company, and Twitter and Netflix were hard to reach for hours.",
  "|So whatever you buy, a camera, a router, or a server, your first step is a new password. And then, switch off what you don't need.")
END(L, "Change what comes from the factory.", "Change the", "factory password")

L = reel(2, "The power cut that saved a company", "Maersk 2017: one offline server in Ghana.", "All servers deleted. One in Ghana survived")
L.scene("a", "Why this one?", dict(type="stage", acc="amber", items=[T("Maersk, June 2017", 0, 3.9, "0", 0.6, "soft"), *[dict(k="block", t="", pos=[-3.4 + (i % 7) * 1.13, 2.7 - (i // 7) * 0.8, 0], size=[0.9, 0.55, 0.6], color="green" if i == 17 else "red", at="0.1", d=i) for i in range(28)], T("about 150 servers deleted", 0, -0.8, "0.1", 0.55, "red", d=30), T("Ghana: the power was out", 0, -2.0, "0.2", 0.62, "green"), T("one copy must be offline", 0, -3.8, "1.0", 0.65, "amber")]),
  "A virus deletes the most important servers of a world company, all at the same time. One in Ghana survives. Why this one? |They copied from each other, so the damage was everywhere at once. |But in Ghana, the power was out. This one was offline, and with it, they could begin again.",
  "|That was pure luck. A copy that's always connected is deleted together with the rest. So keep three copies, and one of them offline. And try to bring it back, once a month.")
END(L, "One copy must be offline.", "One copy", "offline")

L = reel(3, "9 steps to a safe Linux server", "Updates, user, keys, services, firewall, rights, backup, logs, audit.", "New server? Do these 9 steps")
L.scene("a", "Which ones?", dict(type="stage", acc="green", items=[*[T(t, 0, 4.1 - i * 0.92, a, 0.56, c) for i, (t, a, c) in enumerate([("1  updates, every day", "0.1", "blue"), ("2  your own user, not root", "0.2", "blue"), ("3  keys, no passwords", "0.2", "red"), ("4  switch off what you don't need", "0.3", "amber"), ("5  the firewall", "0.3", "amber"), ("6  small rights for every service", "1.0", "violet"), ("7  copies, one offline", "1.1", "green"), ("8  logs, on another machine", "1.2", "green"), ("9  measure: lynis audit system", "1.3", "blue")])]]),
  "You have a new server in the internet. The robots will be there in minutes. Which steps make it safe? |Updates, and let them run every day. |Your own user, and only keys. No root, and no passwords. |Switch off what you don't need, and then the firewall.",
  "|Give every service only small rights. |Make copies, and keep one offline. |Send the logs to another machine. |And at the end, measure it with Lynis. One change, one test, one note. Save this list for your next server.")
END(L, "Less software, less doors, less rights.", "Less is", "safer")

L = reel(4, "A printer service on a web server?", "Disable services you do not need.", "Your server has a door for a printer. Why?")
L.scene("a", "Do you need it?", dict(type="stage", acc="amber", items=[row("sudo ss -tulpn", 3.9, "0.1", "green", w=8.0, h=0.65, hot=["0.1"]), row(":22   sshd", 2.4, "0.2", "green", w=8.0, h=0.62), row(":443  nginx", 1.2, "0.2", "green", w=8.0, h=0.62, d=8), row(":631  cupsd", 0.0, "0.3", "red", w=8.0, h=0.62, hot=["0.3"]), T("a printer? here?", 0, -1.0, "0.3", 0.58, "red", d=12), row("systemctl disable --now cups", -2.6, "1.0", "amber", w=8.9, h=0.45, hot=["1.0"]), T("what isn't running", 0, -3.8, "1.1", 0.55, "green"), T("has no holes to use", 0, -4.5, "1.1", 0.55, "green", d=8)]),
  "Every open door on your server is a program. Do you need all of them? |Look at the list. |The login, yes. The website, yes. |And this one? It's a printer service, on a server without a printer!",
  "|Switch it off, and tell it not to come back after a reboot. |A program that isn't running can't be attacked. So don't put a guard in front of a door that nobody needs. Take the door away.")
END(L, "First remove the door, then place the guard.", "No service,", "no hole")

L = reel(5, "Test your SSH settings before you load them", "sshd -t checks the config; keep the window open.", "One typing mistake, and you're locked out")
L.scene("a", "How do you do it safely?", dict(type="stage", acc="violet", items=[row("PasswordAuthentication no", 3.8, "0", "red", w=8.8, h=0.52), row("sudo sshd -t", 2.2, "0.1", "green", w=8.0, h=0.7, hot=["0.1"]), T("line 57: Bad configuration option", 0, 1.1, "0.1", 0.45, "red", mono=True, d=16), T("silent = everything is right", 0, 0.1, "0.2", 0.55, "green"), row("sudo systemctl reload ssh", -1.6, "1.0", "amber", w=8.8, h=0.52, hot=["1.0"]), T("keep this window open", 0, -2.9, "1.1", 0.6, "amber"), T("log in with a second one", 0, -3.8, "1.1", 0.55, "green", d=12)]),
  "You change the settings of your login, on a server that's far away. One typing mistake, and you'll never get in again. How do you do it safely? |First, let it check the file. It tells you the line with the mistake. |If it's silent, everything is right.",
  "|Then load the new settings. Your open connection stays. |Keep this window open, and log in with a second one. Only if this works, close the first. These thirty seconds have saved many people a long night.")
END(L, "Test it, and keep the window open.", "sshd -t", "then reload")

L = reel(6, "How to protect 1,000 servers at once", "Golden images and public checklists (CIS).", "1,000 servers. Nobody can harden them by hand")
L.scene("a", "How do companies do it?", dict(type="stage", acc="blue", items=[B("a public checklist", 0, 3.7, "0.1", (8.0, 1.2, 0.8), "blue", sub="CIS: a reason for every point", h=0.6), W(0, 3.0, 2.3, "0.2", "blue"), B("one machine, done right", 0, 1.5, "0.2", (8.0, 1.2, 0.8), "green", sub="this is the image", h=0.55, hot=["0.2"]), W(0, 0.8, 0.1, "0.3", "green"), *[dict(k="block", t="", pos=[-3.4 + (i % 7) * 1.13, -0.6 - (i // 7) * 0.8, 0], size=[0.9, 0.55, 0.6], color="green", at="0.3", d=i * 2) for i in range(21)], T("changed by hand? start a new one", 0, -3.8, "1.0", 0.55, "amber")]),
  "A company has a thousand servers. Nobody can protect them by hand. How do they do it? |They take a public checklist, with hundreds of points, and a reason for each. |They do it once, very carefully, on one machine. |And all the others are copies of it. So nobody can forget a step.",
  "|If somebody changes something by hand, they don't repair it. They throw the machine away, and start a new one. You can do the same in small. Write your steps into a script, and your next server is ready in minutes.")
END(L, "Do it right once, then copy it.", "Right once,", "then copy")
