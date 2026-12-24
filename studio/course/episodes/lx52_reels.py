"""Reels for Linux 52, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux project"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx52_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 52, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "The Linux project that gets you an interview", "Build, protect, monitor, break and document one server.", "Everybody writes: I know Linux. Do this instead")
L.scene("a", "What should you show?", dict(type="stage", acc="violet", items=[T("I know Linux", 0, 3.9, "0", 0.7, "soft"), *[B(t, 0, 2.5 - i * 1.5, a, (8.2, 1.2, 0.8), c, sub=u, h=0.55, hot=[a]) for i, (t, u, a, c) in enumerate([("1  I built this server", "a drawing, one web page", "0.1", "blue"), ("2  I protected it", "keys, two doors, small rights", "0.2", "red"), ("3  I watch it", "a script and cron", "0.3", "violet"), ("4  I broke it", "and how I found out", "1.0", "amber")])], T("one page on GitHub", 0, -3.9, "1.1", 0.68, "green")]),
  "I know Linux. Everybody writes that. What should you show instead? |One small server that you've built. Draw it. |Protect it, and write down why you did every step. |Watch it with your own script.",
  "|And then break it, on purpose, and write how you noticed it. That's the part nobody else has. |Put it on one page on Git Hub, without passwords, keys, and real addresses. In the interview, you can talk about it for half an hour, because you've really done it.")
END(L, "Show what you built, and why.", "Don't say it.", "Show it")

L = reel(2, "Netflix switches off its own servers", "Chaos Monkey terminates instances in working hours.", "Netflix breaks its own servers. On purpose")
L.scene("a", "Why would they do that?", dict(type="stage", acc="red", items=[B("Chaos Monkey", 0, 3.7, "0", (7.6, 1.2, 0.8), "red", h=0.65), *[dict(k="block", t="", pos=[-3.4 + (i % 7) * 1.13, 2.0 - (i // 7) * 0.8, 0], size=[0.9, 0.55, 0.6], color="green", at="0", d=i * 2, **({"until": "0.1"} if i in (4, 9) else {})) for i in range(14)], T("a server is gone. at any minute", 0, 0.0, "0.1", 0.56, "red"), T("the film goes on", 0, -1.2, "0.2", 0.75, "green"), T("11:00: everybody is awake", 0, -2.8, "1.0", 0.55, "green"), T("03:00: nobody is", 0, -3.7, "1.0", 0.55, "red", d=12)]),
  "Netflix has a program that switches off its own servers, by chance, on a normal working day. Why would they do that? |Because everything breaks one day. |If it happens all the time, then everybody builds programs that survive it, and your film goes on.",
  "|And if something goes wrong at eleven in the morning, all experts are awake. At three in the night, they aren't. You can do this, too. Stop your own web server, and look how long it takes until you notice.")
END(L, "Break it while you're awake.", "Break it", "while you're awake")

L = reel(3, "Is your website down? 3 commands", "curl -I, systemctl status, journalctl -u.", "Your website is down. What do you type first?")
L.scene("a", "In which order?", dict(type="stage", acc="amber", items=[row("1  curl -I http://localhost", 3.7, "0.1", "blue", w=8.8, h=0.5, hot=["0.1"]), T("does it answer?", 0, 2.6, "0.1", 0.52, "soft", d=10), row("2  systemctl status nginx", 0.9, "0.2", "green", w=8.8, h=0.5, hot=["0.2"]), T("is it running?", 0, -0.2, "0.2", 0.52, "soft", d=10), row("3  journalctl -u nginx -n 50", -1.9, "1.0", "amber", w=8.8, h=0.48, hot=["1.0"]), T("what did it say at the end?", 0, -3.0, "1.0", 0.52, "soft", d=10), T("then: df -h", 0, -4.2, "1.1", 0.55, "red", mono=True)]),
  "Your website is down, and everybody is calling you. What do you type, and in which order? |First, ask it, on the server itself. If it answers here, the problem is on the way, or in the firewall. |Second, is the service running?",
  "|Third, read its last fifty lines. The reason is nearly always there, in plain words. |And if you find nothing, look at the disk. A full disk stops nearly everything. Four commands, one minute, and no panic.")
END(L, "Ask it, look at it, read it.", "Ask, look,", "read")

L = reel(4, "Write this page before 3 a.m.", "A runbook for your server.", "3 a.m. The server is down. You can't think")
L.scene("a", "What helps you now?", dict(type="stage", acc="amber", items=[B("runbook", 0, 3.6, "0.1", (7.4, 1.3, 0.8), "amber", sub="one page, step by step", h=0.75, hot=["0.1"]), *[T(t, 0, 2.0 - i * 0.95, "0.2", 0.5, "white", d=i * 14) for i, t in enumerate(["1  what do I look at?", "2  what do I type?", "3  whom do I call?", "4  how do I bring back the copy?"])], T("written calm, used tired", 0, -2.8, "1.0", 0.62, "green"), T("after every problem: +1 line", 0, -4.0, "1.1", 0.55, "soft")]),
  "It's three in the night, the server is down, and you can't think. What helps you now? |A page that you wrote on a quiet day. It's called a run book. |What do I look at first? What do I type? Whom do I call? And how do I bring back the copy?",
  "|You write it when you're calm, for somebody who's tired. And often, that's yourself. |After every problem, add one line. In a year, this page is worth more than any tool.")
END(L, "Written calm, used tired.", "Write it", "on a quiet day")

L = reel(5, "Your backup is only a hope", "Test the restore and measure the time.", "You have a backup. Are you sure?")
L.scene("a", "How do you know it works?", dict(type="stage", acc="blue", items=[row("tar -czf site.tgz /var/www", 3.8, "0", "steel", w=8.8, h=0.48), T("a backup? only a hope", 0, 2.6, "0", 0.6, "amber", d=12), B("a fresh machine", 0, 1.1, "0.1", (7.4, 1.1, 0.8), "blue", h=0.55), W(0, 0.5, -0.1, "0.2", "blue"), B("unpack", 0, -0.7, "0.2", (7.4, 1.1, 0.8), "violet", h=0.55), W(0, -1.3, -1.9, "0.3", "green"), B("curl: 200 OK?", 0, -2.5, "0.3", (7.4, 1.1, 0.8), "green", h=0.55, hot=["0.3"]), T("12 minutes. now you know it", 0, -4.1, "1.0", 0.56, "green")]),
  "You make a backup every night. How do you know that it works? You don't, until you've brought it back. |Take a fresh machine. |Unpack your copy there. |And ask your website. Does it answer?",
  "|And look at the clock. If somebody asks you one day, how long until we're back, you don't say, I hope soon. You say, twelve minutes. That's the difference between somebody who has a backup, and somebody who can use it.")
END(L, "Only a restore proves a backup.", "Bring it back,", "once a month")

L = reel(6, "Why nginx must not own your website", "Files owned by root, readable by the web server.", "Who owns the files of your website?")
L.scene("a", "Who should own them?", dict(type="stage", acc="red", items=[row("-rw-r--r-- www-data index.html", 3.7, "0.1", "red", w=8.9, h=0.42, hot=["0.1"]), T("the web server may change it", 0, 2.6, "0.1", 0.52, "red", d=10), T("somebody breaks in: your page is theirs", 0, 1.7, "0.1", 0.42, "red", d=24), row("-rw-r--r-- root     index.html", -0.2, "1.0", "green", w=8.9, h=0.42, hot=["1.0"]), T("the web server may only read it", 0, -1.3, "1.0", 0.52, "green", d=10), T("still works. for every visitor", 0, -2.2, "1.0", 0.5, "soft", d=20), T("read, not own", 0, -3.9, "1.1", 0.8, "amber")]),
  "Look at the files of your website. Who should own them? In many guides, it's the web server itself. |Then it can change every page. And if somebody breaks into the web server, they can do that, too.",
  "|Give them to root. Everybody else may read, and that's enough. Your website works exactly as before, because showing a page only means reading it. |Only one folder is different, the one for uploads. So a break-in stays small.")
END(L, "Whoever only shows it mustn't own it.", "Read it,", "don't own it")
