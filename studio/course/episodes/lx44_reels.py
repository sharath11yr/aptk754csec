"""Reels for Linux 44, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "log analysis"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx44_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 44, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "415 wrong passwords. Did they get in?", "Search for Accepted after many Failed.", "415 wrong passwords in one night. Did they get in?")
L.scene("a", "How do you find out?", dict(type="stage", acc="red", items=[row("grep -c Failed auth.log", 3.9, "0.1", "steel", w=8.6, h=0.55), T("415", 0, 2.7, "0.1", 1.0, "amber", d=12), row("grep Accepted auth.log", 1.0, "0.2", "green", w=8.6, h=0.55, hot=["0.2"]), row("02:10:35  Failed", -0.8, "1.0", "steel", w=8.6, h=0.55), row("02:10:44  Accepted", -2.0, "1.0", "red", w=8.6, h=0.55, d=14, hot=["1.0"]), T("same user, same address", 0, -3.1, "1.0", 0.52, "red", d=24), T("they are in", 0, -4.2, "1.1", 0.8, "red")]),
  "Four hundred and fifteen wrong passwords, in one night. Did they get in? |Don't be afraid of the big number. Every server has that. |Search for the other word. Accepted.",
  "|Look. A wrong one, and nine seconds later, a right one, for the same user, from the same address. |They're in! Many failed alone is only noise. Many failed, and then accepted, that's an alarm.")
END(L, "Don't count the failed, find the accepted.", "Search for", "Accepted")

L = reel(2, "Find the attacker's address with one line", "grep -oE, sort, uniq -c, sort -rn.", "400 lines of attack. One command shows who")
L.scene("a", "Who is it?", dict(type="stage", acc="blue", items=[row("grep Failed auth.log |", 3.9, "0.1", "steel", w=8.6, h=0.55), row("grep -oE 'from [0-9.]+' |", 2.7, "0.2", "amber", w=8.6, h=0.5, hot=["0.2"]), row("sort | uniq -c | sort -rn", 1.5, "0.3", "green", w=8.6, h=0.5, hot=["0.3"]), T("411  203.0.113.9", 0, -0.2, "1.0", 0.75, "red", mono=True), T("3  198.51.100.7", 0, -1.3, "1.0", 0.5, "soft", mono=True, d=12), T("1  192.168.1.5", 0, -2.1, "1.0", 0.5, "soft", mono=True, d=20), T("one robot", 0, -3.6, "1.1", 0.8, "red")]),
  "Hundreds of wrong logins. Who is it? You don't have to read all these lines. |Take the failed ones. |Cut out only the address. |Then sort them, count the same ones, and put the biggest number on top.",
  "|There it is. Four hundred and eleven of them come from one address. |One robot, and not hundreds of attackers. Now you know whom to block, and which address you must search for in all other logs.")
END(L, "Sort, count, sort.", "sort | uniq -c", "| sort -rn")

L = reel(3, "You changed the password. Too late", "Look for the second way in after a break-in.", "After a break-in, a new password isn't enough")
L.scene("a", "What did they leave behind?", dict(type="stage", acc="red", items=[row("02:10:44  asha: login", 3.9, "0.1", "steel", w=8.6, h=0.54), row("02:11:31  new user: support", 2.6, "0.2", "red", w=8.8, h=0.48, hot=["0.2"]), T("harmless name, isn't it?", 0, 1.6, "0.2", 0.5, "amber", d=12), *[row(t, 0.2 - i * 1.1, "1.0", "blue", w=8.4, h=0.52, d=i * 14) for i, t in enumerate(["new users?     /etc/passwd", "new keys?      authorized_keys", "new jobs?      crontab"])], T("one door is never alone", 0, -4.0, "1.1", 0.62, "red")]),
  "Somebody was in the account of Asha. The account gets a new password, and everybody feels safe. What did they leave behind? |Look at the minutes after the login. |Under a minute later, there's a new user, support. Tomorrow, they come back with this one.",
  "|So after a break-in, look for new users, new keys, and new jobs in cron. |Whoever comes in builds a second door at once. And if they were root, build the machine new, from a clean copy.")
END(L, "Always look for the second door.", "Look for the", "second door")

L = reel(4, "The attack that no alarm sees", "Password spraying: many users, one password each.", "400 users, 1 password each. No alarm")
L.scene("a", "Why does nobody notice?", dict(type="stage", acc="violet", items=[B("loud", 0, 3.6, "0.1", (8.0, 1.3, 0.8), "red", sub="1 user, 400 passwords", h=0.7), T("account locked, alarm", 0, 2.4, "0.1", 0.5, "red", d=12), B("quiet", 0, 0.8, "0.2", (8.0, 1.3, 0.8), "violet", sub="400 users, 1 password each", h=0.7, hot=["0.2"]), T("one mistake per user: normal", 0, -0.4, "0.2", 0.5, "violet", d=12), T("count the users that fail per hour", 0, -2.2, "1.0", 0.5, "green"), T("+ a second factor", 0, -3.6, "1.1", 0.75, "green")]),
  "An attacker can also be quiet, and then, no alarm goes off. Why does nobody notice? Four hundred passwords for one user, that's loud. |The account gets locked. |But four hundred users, and only one password for each? Everybody makes one mistake. It looks completely normal.",
  "|So a good team also counts how many different users fail in the same hour. |And with a second factor, the right password alone isn't enough. In twenty twenty four, Microsoft told us that attackers had come in this way, through an old test account without one.")
END(L, "Quiet attacks need another question.", "Many users,", "one password")

L = reel(5, "Hacked server? Don't switch it off", "Isolate, save evidence, then close.", "Your server is hacked. Don't pull the plug")
L.scene("a", "What do you do instead?", dict(type="stage", acc="blue", items=[T("switch off = memory gone", 0, 3.9, "0", 0.58, "red"), *[B(t, 0, 2.5 - i * 1.6, a, (8.2, 1.25, 0.8), c, sub=u, h=0.55, hot=[a]) for i, (t, u, a, c) in enumerate([("1  call for help", "never alone", "0.1", "amber"), ("2  off the network", "but leave it running", "0.2", "red"), ("3  save the evidence", "logs, ps, ss", "0.3", "blue"), ("4  close the doors", "users, keys, cron", "1.0", "violet")])], T("5  build it new", 0, -3.9, "1.1", 0.75, "green")]),
  "Your server was hacked. Your first idea is to switch it off. Don't! What's only in the memory would be gone. What do you do instead? |Call for help, never alone. |Take it off the network, but leave it running. |Save the logs, the processes, and the connections.",
  "|Only then, close the doors. Users, keys, and jobs. |And if they were root, you can't trust this machine any more. Build it new, from a clean copy. And ask, why was it possible?")
END(L, "First save, then close, then build new.", "Isolate, save,", "build new")

L = reel(6, "How your bank knows it isn't you", "New device, other country, impossible travel.", "New sign-in. Was it you? How do they know?")
L.scene("a", "How do they know?", dict(type="stage", acc="green", items=[row("Mumbai   09:00", 3.7, "0.1", "green", w=7.8, h=0.65), row("Paris    09:20", 2.3, "0.2", "red", w=7.8, h=0.65, hot=["0.2"]), T("7,000 km in 20 minutes?", 0, 1.1, "0.2", 0.58, "red", d=12), T("impossible", 0, 0.1, "0.2", 0.8, "red", d=24), T("new device?", 0, -1.4, "1.0", 0.55, "soft"), T("strange time?", 0, -2.2, "1.0", 0.55, "soft", d=12), T("know the normal, see the strange", 0, -3.8, "1.1", 0.52, "green")]),
  "You get a mail. New sign in, was it you? How do they know? A computer reads the login log, just like a detective. |At nine, you were in Mumbai. |And at twenty past nine, in Paris? Nobody flies seven thousand kilometers in twenty minutes. Somebody has your password.",
  "|It also looks for a new device, or a strange time. |That's the whole trick of good security. If you know what's normal, then the strange thing jumps into your eye. On your own server, you can do the same.")
END(L, "Know the normal, see the strange.", "Know what's", "normal")
