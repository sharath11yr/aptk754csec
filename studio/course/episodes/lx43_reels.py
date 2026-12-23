"""Reels for Linux 43, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "bash loops"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx43_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 43, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Do it for 50 servers with one line", "A for loop with ssh.", "50 servers. 50 times the same command?")
L.scene("a", "How do you do it once?", dict(type="stage", acc="violet", items=[row("for s in web1 web2 db1", 3.9, "0.1", "violet", w=8.6, h=0.54, hot=["0.1"]), row("do", 2.8, "0.2", "violet", w=8.6, h=0.6), row('  ssh "$s" "df -h /"', 1.7, "0.2", "green", w=8.6, h=0.54), row("done", 0.6, "0.2", "violet", w=8.6, h=0.6), T("web1   40%", 0, -1.0, "1.0", 0.62, "green", mono=True), T("web2   38%", 0, -1.9, "1.0", 0.62, "green", mono=True, d=14), T("db1    95% !", 0, -2.8, "1.0", 0.7, "red", mono=True, d=28), T("3 or 300: the same script", 0, -4.1, "1.1", 0.55, "amber")]),
  "You've got fifty servers, and you want to know how full their disks are. How do you do it only once? With a loop. |For S, in, and then the list of names. |Everything between do and done runs for each of them. The first time, S is web one, then web two.",
  "|And here are the answers. One of them is in danger! |If it's three hundred servers tomorrow, you only change the list. But try it with one first. A loop repeats your mistakes, too.")
END(L, "Write it once, run it for all.", "Once for one,", "then for all")

L = reel(2, "Why is 0 a yes in Linux?", "Exit codes: 0 means success; if runs a command.", "In Linux, 0 means yes. Why?")
L.scene("a", "Why not 1?", dict(type="stage", acc="green", items=[B("0", 0, 3.4, "0.1", (4.4, 2.0, 0.9), "green", mono=True, h=1.3, sub="no mistake", hot=["0.1"]), T("1  not found", 0, 1.5, "0.2", 0.55, "red"), T("22  page missing", 0, 0.7, "0.2", 0.55, "red", d=10), T("127  no such command", 0, -0.1, "0.2", 0.55, "red", d=20), T("one way to win, many to fail", 0, -1.4, "1.0", 0.56, "amber"), row("if curl -f https://...", -2.9, "1.1", "blue", w=8.6, h=0.56, hot=["1.1"]), T("if = did it work?", 0, -4.1, "1.1", 0.58, "blue", d=12)]),
  "Nearly everywhere, one means yes, and zero means no. In Linux, it's the other way round. Why? |Every program gives back a number at its end. Zero means, there was no mistake. |And every other number tells you which mistake it was.",
  "|There's only one way to win, but there are many ways to fail. So zero is the good one. |And now you understand if. It only runs a command, and asks, did it work?")
END(L, "Zero mistakes means yes.", "0 mistakes", "= yes")

L = reel(3, "[ 5 > 3 ] and a strange file appears", "> redirects inside [ ]; use -gt or (( )).", "You compare two numbers. A file named 3 appears")
L.scene("a", "Where does it come from?", dict(type="stage", acc="red", items=[row("if [ 5 > 3 ]", 3.8, "0", "red", w=8.0, h=0.75), T("> = write into a file!", 0, 2.4, "0.1", 0.65, "red"), B("3", 0, 0.7, "0.1", (3.4, 1.7, 0.9), "amber", mono=True, h=1.0, sub="an empty file", d=14), row("if [ 5 -gt 3 ]", -1.4, "1.0", "green", w=8.0, h=0.68, hot=["1.0"]), T("greater than", 0, -2.3, "1.0", 0.45, "soft", d=8), row("if (( 5 > 3 ))", -3.6, "1.1", "green", w=8.0, h=0.68, hot=["1.1"])]),
  "You only wanted to compare two numbers. And suddenly, there's a file with the name three. Where does it come from? |Between these square brackets, the arrow isn't greater than. It's the arrow that you know. Write into a file!",
  "|So take G T, greater than. |Or take two round brackets. There, bash calculates, and the arrow means what you know from school.")
END(L, "Numbers go into round brackets.", "Numbers:", "(( 5 > 3 ))")

L = reel(4, "The update that stopped airports", "CrowdStrike 2024 and staged rollouts.", "One update. Airports stood still")
L.scene("a", "What was the mistake?", dict(type="stage", acc="red", items=[T("19 July 2024", 0, 3.9, "0", 0.6, "soft"), T("8 million computers", 0, 2.8, "0.1", 0.8, "red"), T("at the same time", 0, 1.8, "0.1", 0.6, "red", d=12), row("1  ->  look", 0.2, "1.0", "green", w=7.4, h=0.68, hot=["1.0"]), row("10  ->  look", -1.1, "1.1", "amber", w=7.4, h=0.68, hot=["1.1"]), row("all", -2.4, "1.2", "blue", w=7.4, h=0.68, hot=["1.2"]), T("something wrong? break", 0, -3.9, "1.2", 0.58, "red", d=14)]),
  "In July, twenty twenty four, airports and hospitals stood still, because of one bad update. What was the mistake? |Every program has bugs. But this update went to more than eight million computers at nearly the same time.",
  "So good people do it in steps. |First one machine, and look. |Then ten, and look again. |And only then, all of them. If something's wrong, stop. This is also true for your own small loop.")
END(L, "First one, then ten, then all.", "First one,", "then all")

L = reel(5, "A script that stays quiet", "if (( used > 90 )): only alarm when it counts.", "Your script reports every day. Nobody reads it")
L.scene("a", "How does it get useful?", dict(type="stage", acc="amber", items=[T("40%  41%  41%  42% ...", 0, 3.9, "0", 0.58, "soft", mono=True), T("nobody reads it", 0, 2.9, "0", 0.55, "red", d=14), row("if (( used > 90 ))", 1.2, "0.1", "amber", w=8.4, h=0.62, hot=["0.1"]), row("then  alarm", 0.0, "0.2", "red", w=8.4, h=0.62), row("fi", -1.2, "0.2", "amber", w=8.4, h=0.62, d=8), T("no news = good news", 0, -2.7, "1.0", 0.62, "green"), T("too many alarms = no alarm", 0, -3.9, "1.1", 0.55, "red")]),
  "Your script tells you every morning how full the disk is. After a week, nobody reads it. How does it get useful? |Let it ask itself. Is it more than ninety? |Then, and only then, it raises the alarm.",
  "|Now, no news is good news. |And this is very important in security. If a guard shouts a hundred times a day, nobody listens when it's real.")
END(L, "Shout only when it counts.", "Only shout", "when it counts")

L = reel(6, "Build a guard against password robots", "Count failed logins per IP, compare, block; fail2ban.", "412 wrong passwords from one address. Do something")
L.scene("a", "How does a guard think?", dict(type="stage", acc="blue", items=[B("1  count", 0, 3.6, "0.1", (8.0, 1.3, 0.8), "blue", sub="wrong passwords per address", h=0.65, hot=["0.1"]), B("2  compare", 0, 1.8, "0.2", (8.0, 1.3, 0.8), "amber", sub="more than 20?", h=0.65, hot=["0.2"]), B("3  close", 0, 0.0, "0.3", (8.0, 1.3, 0.8), "red", sub="ufw deny from ...", h=0.65, hot=["0.3"]), T("was it only Asha, with a typo?", 0, -1.7, "1.0", 0.55, "soft"), T("so: open again after a while", 0, -2.6, "1.0", 0.55, "green", d=14), T("fail2ban", 0, -4.0, "1.1", 0.95, "green", mono=True)]),
  "One address has tried four hundred and twelve passwords on your server. A guard could stop that. How does it think? In three steps. |Count the wrong passwords for every address. |Compare. Is it more than twenty? |Then close the door for this address.",
  "|But perhaps it was only Asha, with a forgotten password. So a good guard opens the door again after some time. |This program exists already. It's called fail to ban. On a real server, take this one. But now you know how it thinks.")
END(L, "Count, compare, close.", "Count, compare,", "close")
