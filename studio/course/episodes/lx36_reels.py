"""Reels for Linux 36, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux logs"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx36_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 36, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Read any log line in 3 seconds", "When, which machine, who, what.", "Dec 24 02:10:44 web1 sshd[9214]: Accepted ...")
L.scene("a", "What does it tell you?", dict(type="stage", acc="green", items=[*[B(t, 0, 3.7 - i * 1.65, a, (8.4, 1.3, 0.8), c, mono=True, sub=u, hot=[a], h=0.5) for i, (t, u, a, c) in enumerate([("Dec 24 02:10:44", "when", "0.1", "amber"), ("web1", "which machine", "0.2", "steel"), ("sshd[9214]", "who is speaking", "0.3", "blue"), ("Accepted password for asha", "what happened", "1.0", "red")])], T("asha was asleep at 2:10!", 0, -3.6, "1.1", 0.62, "red")]),
  "This looks like noise. What does it tell you? Cut it into four pieces. |When. |On which machine. |Who's speaking. Here, the program for remote logins, and its number.",
  "|And what happened. Somebody has logged in as Asha, with the right password. |But at ten past two at night, Asha was asleep. Now, this small line is very important.")
END(L, "When, where, who, what.", "When, where,", "who, what")

L = reel(2, "Your server is in another night", "Servers often use UTC; India is 5:30 ahead.", "You search the log at 2:10. Nothing there. Why?")
L.scene("a", "Where is the line?", dict(type="stage", acc="amber", items=[B("your clock", 0, 3.6, "0", (7.6, 1.4, 0.8), "green", sub="24 Dec, 02:10, India", h=0.6), B("the server's clock", 0, 1.6, "0.1", (7.6, 1.4, 0.8), "red", sub="23 Dec, 20:40, UTC", h=0.6, hot=["0.1"]), T("5 h 30 min", 0, 0.1, "0.1", 0.8, "amber", d=12), T("the day before!", 0, -1.3, "1.0", 0.7, "red"), row("$ timedatectl", -3.0, "1.1", "green", w=7.6, h=0.7, hot=["1.1"])]),
  "Something happened at ten past two. You search the log of the server, and there's nothing. Where is the line? |Many servers use U T C, the time of the world. India is five and a half hours ahead.",
  "|So on the server, it was twenty to nine in the evening, and even the day before. You were looking in the wrong night. |This command shows which clock your machine uses. Ask this first, before you search.")
END(L, "Before you search, ask which clock.", "First ask:", "which clock?")

L = reel(3, "From a million lines to 20", "journalctl with -u, --since, --until and -p err.", "1,000,000 log lines. You need one")
L.scene("a", "How do you find it?", dict(type="stage", acc="violet", items=[row("journalctl", 4.0, "0", "steel", w=6.6, h=0.7), row("-u ssh", 2.5, "0.1", "green", w=6.6, h=0.7, hot=["0.1"]), T("only this service", 0, 1.6, "0.1", 0.45, "soft", d=8), row('--since "02:00"', 0.5, "0.2", "amber", w=6.6, h=0.62, hot=["0.2"]), T("only this time", 0, -0.4, "0.2", 0.45, "soft", d=8), row("-p err", -1.5, "1.0", "red", w=6.6, h=0.7, hot=["1.0"]), T("only errors", 0, -2.4, "1.0", 0.45, "soft", d=8), T("20 lines left. read them!", 0, -3.9, "1.1", 0.62, "green")]),
  "One day, a million lines, and you need only one. How do you find it? Put sieves behind each other. |U, only this service. |Since, only from this time on.",
  "|P err, only errors. |You can write them all in one line. Now there are perhaps twenty lines left, and those, you read with your own eyes.")
END(L, "Service, time, level.", "-u  --since", "-p err")

L = reel(4, "The attacker deleted the logs. Still caught", "Send every log line to another machine at once.", "The attacker deletes all logs. And is caught anyway")
L.scene("a", "How is that possible?", dict(type="stage", acc="red", items=[B("server", 0, 3.6, "0", (7.2, 1.3, 0.8), "red", sub="logs deleted by the attacker"), W(0, 2.9, 2.0, "0.1", "green"), T("every line, at once", 2.2, 2.4, "0.1", 0.36, "green"), B("log server", 0, 1.2, "0.1", (7.2, 1.3, 0.8), "green", sub="another machine", hot=["0.1"]), T("the first line is there already", 0, -0.5, "1.0", 0.55, "green"), T("suddenly silent?", 0, -2.1, "1.1", 0.7, "amber"), T("that is an alarm, too", 0, -3.2, "1.1", 0.58, "amber", d=12)]),
  "An attacker is root on a server, and deletes all logs. And is caught anyway. How is that possible? |Every line was sent to another machine, in the same second.",
  "|The line about the break-in was there, before the attacker could do anything. |And if a server suddenly becomes silent, that's an alarm by itself. So never keep the only copy on the machine that it's about.")
END(L, "The diary belongs in another house, too.", "Logs: a copy", "elsewhere")

L = reel(5, "Twitter wrote passwords into a log", "2018: a bug logged passwords before hashing; 330 million users told to change.", "330 million people had to change their password")
L.scene("a", "What went wrong?", dict(type="stage", acc="amber", items=[B("your password", 0, 3.8, "0.1", (7.2, 1.1, 0.8), "blue"), W(0, 3.2, 2.4, "0.2", "red"), B("log: readable!", 0, 1.6, "0.2", (7.2, 1.3, 0.8), "red", sub="one step too early", hot=["0.2"]), W(0, 0.9, 0.2, "0.1", "amber"), B("hash", 0, -0.6, "0.1", (7.2, 1.1, 0.8), "amber", d=10), W(0, -1.2, -1.8, "0.1", "green"), B("stored safely", 0, -2.5, "0.1", (7.2, 1.1, 0.8), "green", d=16), T("never log a secret", 0, -4.0, "1.0", 0.65, "green")]),
  "Twenty eighteen. Twitter asks all its users to change their password. What went wrong? |The passwords were stored in the right way, as a hash. |But one step before, a program wrote them into an internal log. Readable!",
  "Twitter found it itself, and saw no sign of misuse. But if you write programs, remember it. |Never write a secret into a log. Logs are copied, sent, and read by many people.")
END(L, "A log is read by many eyes.", "No secrets", "in logs")

L = reel(6, "14 days inside. Your logs last 7", "Mandiant: median 14 days until detection in 2025; keep logs longer.", "The break-in is older than your logs")
L.scene("a", "What is missing?", dict(type="stage", acc="violet", items=[B("day 1: they come in", 0, 3.6, "0", (8.0, 1.2, 0.8), "red", h=0.5), W(0, 2.9, 1.9, "0.1", "red"), B("day 14: you notice it", 0, 1.2, "0.1", (8.0, 1.2, 0.8), "amber", h=0.5, sub="the middle value of 2025"), B("your logs: 7 days", 0, -0.7, "0.2", (8.0, 1.2, 0.8), "blue", h=0.5, hot=["0.2"]), T("the first page is gone", 0, -2.1, "0.2", 0.6, "red", d=14), T("keep them for months", 0, -3.7, "1.0", 0.65, "green")]),
  "How long is an attacker inside, before somebody notices it? |The company Mandiant counted. In twenty twenty five, the middle value was fourteen days. |But many servers keep their logs for only seven days. What's missing? The first page, the one that shows how they came in.",
  "|So keep a copy for some months, on another machine. Text can be pressed very well, it costs nearly nothing. And after a break-in, save the logs first, and only then, repair.")
END(L, "Logs must live longer than a break-in.", "Keep logs", "for months")
