"""Linux 36 - Logs and journalctl."""
from lesson import Lesson
L = Lesson(__file__, "lx36", "Logs and journalctl", dict(
  title="Linux Logs and journalctl: The Diary of Your Computer | Linux for Cyber Security 36",
  playlist="Linux for Cyber Security",
  description="""Something happened on your server last night, at ten past two. You were asleep. But your computer writes a diary, line by line, every second. In this lesson you learn to read it, and to find the one line that counts.

In this lesson:
- Who writes, and where: /var/log and the journal
- A log line, piece by piece
- journalctl: by service, by time, by level
- dmesg: what the kernel says
- Who was here? last, and lastb
- Why logs don't fill the disk: rotation
- Real applications: an attacker who deletes the diary, a break-in that is older than your logs, and passwords that landed in a log
- Four common doubts, and three practice questions

Commands in this lesson: journalctl -u, -f, -p err, --since, -b, dmesg, last, sudo lastb, less /var/log/auth.log, logger

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHAT HAPPENED", "AT 2:10 AM?"], items=[dict(k="block", t="02:10:44", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", mono=True), dict(k="block", t="root login", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'linux logs', 'journalctl', 'var log', 'log analysis', 'incident response', 'logrotate', 'linux for beginners', 'learn linux', 'cyber security course']))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.0)], at=at, color=color, **k)
P = "asha@lab:~$"
line = lambda t, at, **k: dict(t=t, at=at, **k)
cmd = lambda t, at, **k: dict(t=t, p=k.pop("p", P), at=at, type=True, **k)
lap = lambda lines, at="0", x=0, y=-1.7, s=1.12, **k: dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 56), lines=lines, **k)



clean = lambda f: (lambda *a, **k: f(*a, **{x: y for x, y in k.items() if y is not None}))
T, B, G = clean(T), clean(B), clean(G)
row = lambda t, y, at="0", c="steel", x=0, w=11, h=0.42, **k: B(t, x, y, at, (w, 0.8, 0.6), c, mono=True, h=h, **k)
def go(x0, x1, y, at="0", c="amber", **k): return W([[x0, y, 0], [(x0 + x1) / 2, y + 0.12, 0.1], [x1, y, 0]], at, c, **k)




L.scene("hook", "", dict(type="stage", acc="amber", items=[
    T("02:10:44", -5.4, 2.8, "0", 1.2, "amber", mono=True), T("you: asleep", -5.4, 1.5, "0", 0.55, "soft"), row("sshd: Accepted password for asha", 2.8, "0.1", "red", x=3.6, w=9.4, h=0.46, hot=["0.1"]), T("from 203.0.113.9", 3.6, 1.8, "0.1", 0.5, "red", mono=True, d=12), T("asha was asleep, too", 0, -0.2, "0.2", 0.75, "red")]),
  "Last night, ten minutes past two. You were asleep. |But your server has written a line. Somebody has logged in, as Asha, with the right password. |And Asha says, I was asleep, too.",
  "Without this line, you'd never know. A computer writes a diary, all day and all night. Today, you learn to read it.")
L.scene("title", "", dict(type="title", text="Logs and journalctl", n=36, at="0.1"),
  "Lesson thirty six. |Logs, and journal C T L.")
L.scene("where", "Who writes, and where?", dict(type="stage", acc="blue", items=[
    *[B(t, -6.2, 3.3 - i * 1.35, "0.1", (4.2, 1.0, 0.9), c, h=0.46, d=i * 8) for i, (t, c) in enumerate([("kernel", "red"), ("services", "green"), ("logins, sudo", "amber")])], *[W([[-4.0, 3.3 - i * 1.35, 0], [-2.8, (3.3 - i * 1.35 + 1.95) / 2, 0.1], [-1.7, 1.95, 0]], "0.2", "blue", d=i * 6) for i in range(3)], B("journald", 0.4, 1.95, "0.2", (3.8, 1.5, 0.9), "blue", sub="collects all", hot=["0.2"]), go(2.5, 3.8, 1.95, "1.0", "violet"), B("/var/log/", 6.2, 3.0, "1.0", (4.4, 1.1, 0.9), "violet", mono=True, sub="text files, for years"), B("journal", 6.2, 0.9, "1.0", (4.4, 1.1, 0.9), "green", mono=True, sub="searchable, with journalctl", d=10), T("auth.log   syslog   nginx/access.log", 0, -1.2, "1.1", 0.55, "soft", mono=True)]),
  "Who writes this diary? |The kernel, all services, and everything about logins and sudo. |On a modern Linux, one collector takes it all, journal D. It belongs to system D.",
  ("|You'll find it in two places. In the journal, which you search with one command. And in the old folder, var log, as simple text files. |On Ubuntu, auth log is about logins, and syslog about everything else. And big programs, like a web server, often have a folder of their own.", "journalctl, and /var/log"))
L.scene("line", "One line, piece by piece", dict(type="stage", acc="green", items=[
    *[B(t, x, 2.8, a, (w, 1.2, 0.9), c, mono=True, sub=u, hot=[a], h=0.42 if len(t) < 20 else 0.35) for t, u, x, w, a, c in [("Dec 24 02:10:44", "when", -6.2, 4.6, "0.1", "amber"), ("web1", "which machine", -2.5, 2.4, "0.2", "steel"), ("sshd[9214]", "who, with its PID", 0.6, 3.4, "0.3", "blue"), ("Accepted password for asha", "what", 5.5, 6.0, "0.4", "red")]], T("1. when?   2. who?   3. what?", 0, 0.8, "1.0", 0.7, "green"), T("which clock? UTC, or your time?", 0, -0.6, "1.1", 0.55, "amber")]),
  "Every line has the same order. |When. |On which machine. |Who's speaking, with the number of the process. |And what happened.",
  ("|So don't read it like a book. Look at when, who, what. |And one more question that many forget. Which clock? Many servers use U T C, the time of the world. In India, for example, you have to add five and a half hours. Otherwise, you search in the wrong night.", "Always ask: which clock?"))
L.scene("jctl", "Find the needle", dict(type="stage", acc="violet", items=[
    *[B(t, -3.9, 3.35 - i * 1.15, a, (9.4, 0.95, 0.9), c, mono=True, hot=[a], h=0.44 if len(t) < 35 else 0.36) for i, (t, a, c) in enumerate([("journalctl -u ssh", "0.1", "green"), ("journalctl --since \"02:00\" --until \"02:30\"", "0.2", "amber"), ("journalctl -p err -b", "0.3", "red"), ("journalctl -f", "0.4", "blue")])], *[T(t, 5.0, 3.35 - i * 1.15, a, 0.46, c, d=8) for i, (t, a, c) in enumerate([("one service", "0.1", "green"), ("only this half hour", "0.2", "amber"), ("only errors, since the boot", "0.3", "red"), ("live", "0.4", "blue")])], T("from a million lines to twenty", 0, -1.6, "1.0", 0.65, "green")]),
  "In one day, there can be a million lines. So you need a sieve. |U, only this service. |Since, and until, only this half hour. |P, only errors, and B, since the last boot. |And F, live, as you know it from tail.",
  ("|And you can combine them all. This service, in this half hour, only errors. And a million lines become twenty. Those, you read with your own eyes.", "service + time + level"))
L.scene("kernel", "The kernel, and the visitors", dict(type="stage", acc="red", items=[
    row("$ sudo dmesg -T | tail", 3.2, "0.1", "blue", x=-3.6, w=8.4, h=0.52), T("disks, USB, memory", 4.8, 3.2, "0.1", 0.45, "blue"), row("usb 1-2: new high-speed USB device", 2.0, "0.2", "steel", w=13, h=0.46), row("$ last", 0.3, "1.0", "green", x=-5.4, w=4.6, h=0.6), T("who was logged in, and from where", 2.6, 0.3, "1.0", 0.46, "green"), row("$ sudo lastb", -1.1, "1.1", "red", x=-5.4, w=4.6, h=0.6), T("who tried, and failed", 2.6, -1.1, "1.1", 0.46, "red")]),
  "Two more sources are useful. |D message shows what the kernel says. A dying disk, a full memory, |or a stick that somebody plugged in.",
  ("|Last shows who was logged in, when, and from where. |And last B shows who tried, and failed. On a server in the open internet, this list is long. That's normal, and lesson forty four is only about it.", "last = who came in.   lastb = who failed"))
L.scene("rotate", "Why the diary doesn't fill the house", dict(type="stage", acc="amber", items=[
    *[B(t, -6.2 + i * 4.1, 2.6, "0.1", (3.7, 1.3, 0.9), c, mono=True, sub=u, h=0.42, d=i * 12) for i, (t, u, c) in enumerate([("syslog", "today", "green"), ("syslog.1", "last week", "blue"), ("syslog.2.gz", "pressed", "steel"), ("syslog.5.gz", "deleted", "red")])], T("logrotate: a new book every week", 0, 1.0, "0.2", 0.6, "amber"), T("the journal has its own limit", 0, -0.2, "1.0", 0.5, "soft"), T("old and pressed?   zgrep, zless", 0, -1.5, "1.1", 0.55, "green", mono=True)]),
  "If a computer writes day and night, is the disk full one day? |No. Once a week, or once a day, the diary gets a new book. The old one gets a number, then it's pressed, and the oldest one is deleted. |A small program does this, log rotate.",
  ("|The journal has a limit, too. |And if you have to search in the old books, put a Z in front of grep. It reads pressed files, without unpacking them. But remember, what's rotated away is gone. That'll be important in a moment.", "Logs are kept only for some time"))

L.scene("app1", "Real application 1: somebody deletes the diary", dict(type="stage", acc="red", items=[
    B("server", -5.8, 2.7, "0", (4.4, 1.5, 0.9), "red", sub="the attacker is root"), T("auth.log: gone", -5.8, 1.3, "0.1", 0.55, "red", mono=True), go(-3.4, 1.2, 2.7, "0.2", "green"), T("every line, at once", -1.2, 3.4, "0.2", 0.42, "green"), B("log server", 4.2, 2.7, "0.2", (5.6, 1.5, 0.9), "green", sub="add only, never delete", hot=["0.2"]), T("the line about the break-in is there already", 0, 0.0, "1.0", 0.55, "green"), T("silence from a server: also an alarm", 0, -1.4, "1.1", 0.55, "amber")]),
  "Application one. An attacker who's root can also delete the diary. |It's so common that it has its own number in the list of attack techniques. What helps? |Every line is sent to another machine, in the same second.",
  ("|The line about the break-in is there before the attacker can do anything. To delete it, they'd have to break into a second machine. |And if a server suddenly becomes silent, or has a hole in its diary, that's an alarm by itself. In small, you did the same in lesson seventeen, with a file that only grows.", "A log belongs on another machine, too"))
L.scene("app2", "Real application 2: the break-in is older than your logs", dict(type="stage", acc="violet", items=[
    go(-7.4, 7.4, 2.4, "0", "steel"), B("break-in", -5.6, 2.4, "0.1", (3.4, 1.1, 0.9), "red", h=0.46), B("found", 5.6, 2.4, "0.2", (3.4, 1.1, 0.9), "green", h=0.46), T("14 days: the middle value, worldwide, 2025", 0, 1.2, "0.2", 0.52, "amber"), dict(k="block", t="", pos=[4.4, 0.0, 0], size=[5.8, 0.7, 0.7], color="blue", at="0.3"), T("your logs: 7 days", 4.4, 0.0, "0.3", 0.45, z=0.6, d=6), T("the beginning is missing", -3.6, 0.0, "0.3", 0.55, "red", d=14), T("keep them for months. somewhere else", 0, -1.6, "1.0", 0.6, "green")]),
  "Application two. How long is an attacker inside, |before somebody notices it? |The security company Mandiant writes a report about it every year. In twenty twenty five, the middle value was fourteen days. Half of the cases took longer. |And your logs are kept for seven days? Then the most important page is gone, the one that shows how they came in.",
  ("|So look at how long your logs live, and keep a copy for some months. Text can be pressed very well, and it costs nearly nothing. And after a break-in, copy the logs first, before you repair anything.", "Logs must live longer than a break-in"))
L.scene("app3", "Real application 3: passwords in the log", dict(type="stage", acc="amber", items=[
    B("password", -6.0, 2.8, "0", (4.0, 1.3, 0.9), "blue"), go(-3.8, 0.0, 2.8, "0.1", "amber"), B("hash", 1.8, 2.8, "0.1", (3.2, 1.3, 0.9), "amber"), go(3.6, 4.6, 2.8, "0.1", "green"), B("stored", 6.4, 2.8, "0.1", (3.2, 1.3, 0.9), "green"), W([[-1.9, 2.8, 0], [-1.9, 2.0, 0.1], [-1.9, 1.5, 0]], "0.2", "red"), B("log: before the hash!", -1.9, 0.8, "0.2", (6.4, 1.2, 0.9), "red", h=0.46, hot=["0.2"]), T("Twitter, May 2018: about 330 million users", 0, -0.8, "0.3", 0.58, "amber"), T("never log a secret", 0, -2.0, "1.0", 0.65, "green")]),
  "Application three. Even a diary can be dangerous. |Twitter stored passwords in the right way, as a hash. |But one program wrote them into an internal log, one step before. Readable! |Twitter found it itself, in twenty eighteen, and asked all users, about three hundred and thirty million, to change their password.",
  ("They saw no sign that anybody had misused it. But the lesson is for everybody who writes programs. |Never write a secret into a log, no password, no key, no card number. Because logs are copied, sent, and read by many people.", "A log is read by many eyes"))

L.doubts(
  ("I see nothing, or only my own lines", [row("$ sudo journalctl", 2.8, "0.1", "green", w=8.0, h=0.65), T("or: be in the group adm", 0, 1.4, "0.2", 0.6, "blue"), T("logs show a lot: so not everybody may read them", 0, 0.2, "0.3", 0.48, "soft")], "green",
    ("Journal C T L only shows me my own lines. Why? |Use sudo, |or be a member of the group A D M. |Logs show a lot about a system, so not everybody may read them.", "")),
  ("After a reboot, the old lines are gone", [T("/var/log/journal", 0, 2.8, "0.1", 0.75, "blue", mono=True), T("folder there: kept.   not there: only in memory", 0, 1.5, "0.1", 0.5, "soft", d=12), T("journalctl --list-boots", 0, 0.2, "0.2", 0.65, "green", mono=True)], "blue",
    ("After a reboot, my old lines are gone. Why? |If this folder doesn't exist, the journal lives only in the memory. Make it, and it stays. |And with list boots, you see how many boots it remembers.", "")),
  ("Is every red line an attack?", [T("failed password", 0, 2.8, "0.1", 0.7, "amber"), T("asha, once, at 9:00: a typing mistake", 0, 1.6, "0.1", 0.52, "green", d=12), T("root, 4000 times, at 3:00: robots", 0, 0.5, "0.2", 0.52, "red")], "amber",
    ("Is every red line an attack? No. |Failed password, once, at nine in the morning, is Asha with a typing mistake. |Four thousand times at night, that's a robot. Always ask how often, when, and from where.", "")),
  ("Can I write into the log myself?", [row('$ logger "backup done"', 2.8, "0.1", "green", w=10.0, h=0.62, hot=["0.1"]), T("good for your own scripts", 0, 1.3, "0.2", 0.6, "soft"), T("so others can write lies, too!", 0, 0.1, "0.3", 0.55, "red")], "violet",
    ("Can I write into the log myself? |Yes, with logger. |That's good for your scripts. |But it also means, everybody on this machine can write a line that looks real. So look for a second proof.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("all errors since yesterday", 0, 2.8, "0", 0.8, until="1.0"), B("$ journalctl -p err --since yesterday", 0, 0.8, "0.1", (13.6, 1.4, 0.9), "green", mono=True, hot=["0.1"], until="1.0"),
    T("the server says 20:40 UTC. in India?", 0, 2.8, "1", 0.75, until="2.0"), T("02:10, the next day", 0, 0.8, "1.1", 1.0, "green", until="2.0"),
    T("you found a break-in. what first?", 0, 2.8, "2", 0.75), T("copy the logs away. then repair", 0, 0.8, "2.1", 0.8, "amber")]),
  "Your turn. Question one. All errors since yesterday, please. |P err, and since yesterday.",
  "Question two. The server says twenty forty, in U T C. What time was it in India? |Ten past two, already the next day.",
  "Question three. You've found a break-in. What do you do first? |Copy the logs to another place. Only then, repair.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="when", color="amber", at="0.1", lines=["who, what,", "which clock?"]), dict(big="-u -p", color="violet", at="0.2", lines=["service, level,", "and --since"]), dict(big="last", color="blue", at="0.3", lines=["who came in,", "who failed"]), dict(big="copy", color="red", at="0.4", lines=["on another", "machine, for long"])]),
  "Let us put it together. |Read a line as when, who, and what, and ask which clock. |Make it small, with the service, the time, and the level. |Last shows who came in. |And keep a copy on another machine, longer than a break-in lasts.",
  "Now look into your own journal, only the errors since the last boot, and explain one of them.")
L.scene("end", "", dict(type="end", next="ip, ping and what they send"),
  "In our line, there was an address, from where the visitor came. What is such an address? Which one do you have yourself? And what really goes over the wire if you ask another computer, are you there? That's the next video. See you there.")
L.save()
