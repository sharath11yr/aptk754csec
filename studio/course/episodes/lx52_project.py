"""Linux 52 - Linux project: build, protect and monitor one server."""
from lesson import Lesson
L = Lesson(__file__, "lx52", "Linux project: one server", dict(
  title="Linux Project: Build, Protect and Monitor Your Own Server | Linux for Cyber Security 52",
  playlist="Linux for Cyber Security",
  description="""The last lesson of the course. No new command. You take everything that you have learned in 51 lessons, and build one real server: a small website that is protected, watched, and saved. Then we break it on purpose, and see if you notice.

In this lesson:
- The plan, before the first command
- Build: a virtual machine, a user, a web server
- Protect: keys, doors, rights
- Watch: a script that is quiet until it counts
- Save, and bring it back
- Break it on purpose: four tests
- Real applications: a film service that switches off its own servers, a runbook at three in the night, and the project that gets you an interview
- Four common doubts, and your last three questions

Do it on a virtual machine or on a server that is yours.

Commands in this lesson: ssh, apt, systemctl, nginx, ufw, ss, curl, tar, cron, journalctl, bash

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["BUILD YOUR", "OWN SERVER"], items=[dict(k="block", t="build", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="blue", at="0", mono=True), dict(k="block", t="protect", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'linux project', 'nginx setup', 'server monitoring', 'home lab', 'cyber security projects', 'resume project', 'linux for beginners', 'learn linux', 'cyber security course']))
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




L.scene("hook", "", dict(type="stage", acc="green", items=[
    *[B(str(i + 1), -7.6 + (i % 17) * 0.95, 3.6 - (i // 17) * 1.0, "0", (0.82, 0.8, 0.7), ["blue", "violet", "amber", "green"][i // 13], h=0.4, d=i) for i in range(51)], T("51 lessons", 0, 0.3, "0", 0.6, "soft", d=40), go(-2.6, 0.4, -1.4, "0.1", "green"), T("one server", 3.2, -1.4, "0.1", 0.9, "green")]),
  "Fifty one lessons. You know files, rights, processes, networks, logs, and scripts. |But knowing the parts isn't the same as building something. Today, all of them become one server. Your server.",
  "There's no new command in this lesson. You'll see that you can already do it. And at the end, we'll try to break it.")
L.scene("title", "", dict(type="title", text="Project: one server", n=52, at="0.1"),
  "Lesson fifty two. |The project. Build, protect, and monitor one server.")
L.scene("plan", "Before the first command: the plan", dict(type="stage", acc="blue", items=[
    B("visitor", -6.6, 2.7, "0.1", (3.2, 1.3, 0.9), "steel"), go(-4.8, -3.4, 2.7, "0.1", "green"), dict(k="block", t="", pos=[-2.9, 2.5, 0], size=[0.5, 2.8, 1.3], color="red", at="0.2"), T("22, 80", -2.9, 0.7, "0.2", 0.45, "red"), go(-2.4, -1.2, 2.7, "0.2", "green"), B("nginx", 0.8, 2.7, "0.1", (3.6, 1.3, 0.9), "green", mono=True, sub="the website"), go(2.8, 4.2, 3.2, "0.3", "violet"), B("watcher", 6.2, 3.5, "0.3", (3.8, 1.1, 0.9), "violet", h=0.5), go(2.8, 4.2, 2.0, "0.4", "blue"), B("copy", 6.2, 1.7, "0.4", (3.8, 1.1, 0.9), "blue", sub="on another machine", h=0.5), T("what does it do?  who may in?  what if it breaks?", 0, -0.8, "1.0", 0.6, "amber")]),
  "Don't type yet. First, draw it. |A visitor, and a web server with one small page. |In front of it, the guard, with two open doors. |A script that watches. |And a copy, on another machine.",
  ("|And answer three questions, on paper. What does it do? Who may come in? And what happens if it breaks? If you can't draw it, you can't protect it. That's true for one server, and for a thousand.", "First draw it, then build it"))
L.scene("build", "Build", dict(type="stage", acc="green", items=[
    lap([cmd("ssh asha@192.168.56.10", "0.1", p="$"), cmd("sudo apt update && sudo apt upgrade", "0.2", p="$"), line("$ sudo apt install nginx", "0.2", d=60), line("$ systemctl status nginx", "0.3"), line("  active (running)", "0.3", d=14, color="green", hl="0.3"), line("$ curl -I http://localhost", "1.0"), line("  HTTP/1.1 200 OK", "1.0", d=14, color="green")], x=-2.9, s=1.26, fs=46), T("lesson 4: the VM", 6.3, 3.0, "0.1", 0.42, "soft"), T("lesson 33", 6.3, 2.0, "0.2", 0.42, "soft"), T("lesson 32", 6.3, 1.0, "0.3", 0.42, "soft"), T("lesson 40", 6.3, 0.0, "1.0", 0.42, "soft")]),
  "Take a virtual machine. You know how. |Go in with S S H. |First the updates, and then the web server. |System C T L says, it's running.",
  ("|But never believe that alone. Ask it like a visitor. Two hundred, okay. Now put your own page into it, with your name. And look at every step, which lesson was it? You're not copying commands any more. You know why each of them is there.", "Running isn't enough. Ask it"))
L.scene("protect", "Protect", dict(type="stage", acc="red", items=[
    *[B(t, -4.3 + (i % 2) * 8.6, 3.2 - (i // 2) * 1.6, a, (7.9, 1.25, 0.9), c, sub=u, hot=[a], h=0.48) for i, (t, u, a, c) in enumerate([("only keys, no root", "sshd_config, sshd -t", "0.1", "red"), ("two doors", "ufw deny, allow 22 and 80, enable", "0.2", "amber"), ("nothing else runs", "ss -tulpn, line by line", "0.3", "blue"), ("the page belongs to root", "nginx may read it, not change it", "1.0", "violet")])], T("$ ls -l /var/www/html      -rw-r--r-- root root", 0, -0.4, "1.0", 0.5, "soft", mono=True, d=14), T("later, on a real address: + 443 and a certificate", 0, -1.35, "0.3", 0.42, "soft", d=100), T("now test it, from another machine", 0, -2.2, "1.1", 0.58, "green")]),
  "Now protect it, with the list from lesson forty five. |Only keys. |The guard, with two doors. |And look at every open door. Can you explain each of them? On a real address in the internet, a third door comes later, four four three, with a certificate.",
  ("|And here's a fine one. The page belongs to root, and the web server may only read it. So if somebody breaks into the web server, they still can't change your page. |Then go to another machine, and knock. Only what you see from outside is true.", "The web server reads. It doesn't own"))
L.scene("watch", "Watch", dict(type="stage", acc="violet", items=[
    lap([line("#!/bin/bash", "0.1", color="soft"), line("set -uo pipefail", "0.1", d=4, color="soft"), line("alarm() { logger -t watch \"$1\"; }", "0.1", d=8, color="red"), line("curl -fsS -m 10 -o /dev/null \\", "0.2", color="green"), line("  http://192.168.56.10 || alarm \"down\"", "0.2", d=6, color="green"), line("used=$(df / | awk 'NR==2{print $5+0}')", "0.3", color="amber"), line("(( used > 90 )) && alarm \"disk $used\"", "0.3", d=6, color="amber")], x=-2.9, s=1.28, fs=40), T("does it answer?", 6.3, 2.0, "0.2", 0.46, "green"), T("disk full soon?", 6.3, 1.0, "0.3", 0.46, "amber"), T("*/5 * * * *", 6.3, -0.2, "1.0", 0.5, "violet", mono=True), T("better: from another machine", 5.6, -1.4, "1.1", 0.36, "soft")]),
  "Now a guard that never sleeps. |A small script, with a function, alarm. |Does the website answer? If not, alarm. |Is the disk nearly full? Alarm.",
  ("|Cron starts it every five minutes. As long as everything is fine, it says nothing. |But think. If the whole server is dead, who'll tell you? So the first question should come from another machine. You could also use a free service in the internet for that.", "Quiet, until it counts"))
L.scene("save", "Save, and bring it back", dict(type="stage", acc="blue", items=[
    row("$ tar -czf site-$(date +%F).tgz /var/www /etc/nginx", 3.2, "0.1", "green", w=14, h=0.48), row("$ scp site-2026-12-24.tgz asha@home:backup/", 1.9, "0.2", "blue", w=14, h=0.48), T("and now the important part", 0, 0.6, "1.0", 0.55, "amber"), row("fresh machine  ->  unpack  ->  curl: 200?", -0.7, "1.0", "green", w=12, h=0.52, d=14, hot=["1.0"]), T("write down how many minutes it took", 0, -1.9, "1.1", 0.5, "soft")]),
  "Then save it. |The pages, and the settings, in one packet, with the date. |And away with it, to another machine.",
  ("|And now, do what nearly nobody does. Take a fresh machine, unpack it, and see if your website is there again. |Write down how long it took. This number is worth more than the backup itself. Because now you know it, you don't only hope it.", "A backup is only real after a restore"))
L.scene("break", "Now break it, on purpose", dict(type="stage", acc="red", items=[
    *[B(t, -4.7, 3.35 - i * 1.25, a, (7.8, 1.0, 0.9), "red", h=0.44, mono=True) for i, (t, a) in enumerate([("sudo systemctl stop nginx", "0.1"), ("fallocate -l 20G /big", "0.2"), ("ssh ghost@server", "0.3"), ("the machine is gone", "1.0")])], *[T(t, 4.6, 3.35 - i * 1.25, a, 0.48, "green", d=20) for i, (t, a) in enumerate([("alarm after 5 minutes?", "0.1"), ("alarm at 90 %?", "0.2"), ("in the log? blocked?", "0.3"), ("back in how many minutes?", "1.0")])], T("no alarm? then you found it before the attacker", 0, -1.9, "1.1", 0.55, "amber")]),
  "And now the best part. Break it! Of course, only your own machine. |Stop the web server. Does the alarm come after five minutes? |Make a very big file, so that the disk is nearly full. Does it notice? |Knock with a name that doesn't exist. Do you find yourself in the log?",
  ("|And at last, imagine that the whole machine is gone. How fast are you back? |Perhaps one of these tests fails. Very good! You've found the hole before somebody else did.", "Test it, before somebody else does"))

L.scene("app1", "Real application 1: a film service that breaks itself", dict(type="stage", acc="red", items=[
    B("Chaos Monkey", -4.8, 2.9, "0.1", (6.2, 1.4, 0.9), "red", sub="Netflix", h=0.65, hot=["0.1"]), *[dict(k="block", t="", pos=[1.2 + (i % 5) * 1.5, 3.4 - (i // 5) * 1.1, 0], size=[1.2, 0.8, 0.7], color="green", at="0", d=i * 2, **({"until": "0.2"} if i == 7 else {})) for i in range(10)], T("switches off real servers. during the day", 0, 0.8, "0.2", 0.55, "red"), T("so every program must survive it", 0, -0.4, "0.3", 0.6, "green"), T("better at 11 in the morning than at 3 in the night", 0, -1.7, "1.0", 0.5, "soft")]),
  "Application one. What you did just now, big companies do, too. |Netflix wrote a program called Chaos Monkey. |It switches off real servers, by chance, during working hours. |So everybody who builds something there knows, a server can be gone at any minute, and my program has to survive that.",
  ("|If something breaks at eleven in the morning, all experts are awake. At three in the night, nobody is. So they choose the time themselves. You can publicly read the code of this program.", "Break it when you are awake"))
L.scene("app2", "Real application 2: three in the night, and a sheet of paper", dict(type="stage", acc="amber", items=[
    B("runbook", -5.4, 2.7, "0.1", (4.8, 1.5, 0.9), "amber", sub="what to do, step by step", h=0.8, hot=["0.1"]), *[T(t, 3.4, 3.5 - i * 0.85, "0.2", 0.48, "white", d=i * 14) for i, t in enumerate(["1  site down?  systemctl status nginx", "2  journalctl -u nginx -n 50", "3  disk?  df -h,  du -sh", "4  nothing helps: restore, 12 minutes"])], T("written on a quiet day, for a tired person", 0, -0.7, "1.0", 0.58, "green"), T("after every problem: one new line", 0, -1.9, "1.1", 0.5, "soft")]),
  "Application two. It's three in the night, and the phone rings. Nobody can think well now. |So every good team has a run book. |A sheet, step by step. Is the website down? Look here. Then here. And if nothing helps, bring back the copy. It takes twelve minutes.",
  ("|You write it on a quiet day, for a tired person. And this tired person is often you. |After every problem, you add one line. In one year, this sheet is the most valuable thing you have. Write one for your own server now. One page is enough.", "Written calm, used tired"))
L.scene("app3", "Real application 3: the project that opens a door", dict(type="stage", acc="violet", items=[
    B("\"I know Linux\"", -4.6, 3.0, "0.1", (7.0, 1.3, 0.9), "steel", h=0.55), T("everybody writes that", -4.6, 1.8, "0.1", 0.45, "soft", d=12), B("\"I built this server\"", 4.6, 3.0, "0.2", (7.0, 1.3, 0.9), "green", h=0.55, hot=["0.2"]), T("the plan.  why each step.  what broke", 4.6, 1.8, "0.2", 0.42, "green", d=12), T("one page, on GitHub, with pictures", 0, 0.3, "1.0", 0.6, "amber"), T("no passwords, no keys, no real addresses in it!", 0, -0.9, "1.1", 0.55, "red")]),
  "Application three is about you. In every application for a job, it says, I know Linux. |Everybody writes that. |But you can write, I've built this server. Here's my plan. Here's why I did every step. And here's what broke, and how I found it.",
  ("|Put it on one page, on Git Hub, with your drawing. Somebody in an interview will ask you about it, and you can talk for half an hour, because you've really done it. |But look through it before. No passwords, no keys, and no real addresses. You know why.", "Show what you built, and why"))

L.doubts(
  ("I have no money for a server", [T("a virtual machine: free", 0, 2.8, "0.1", 0.8, "green"), T("an old laptop: free", 0, 1.6, "0.2", 0.65, "green"), T("everything here works on both", 0, 0.5, "0.2", 0.5, "soft", d=12)], "green",
    ("I have no money for a server. |A virtual machine is enough, and it costs nothing. |Or an old laptop. Everything in this lesson works on both.", "")),
  ("I had to look up commands again. Is that bad?", [T("no. professionals do it every day", 0, 2.8, "0.1", 0.7, "green"), T("know what you need, and find the how", 0, 1.5, "0.2", 0.58, "amber")], "amber",
    ("I had to look up many commands again. Is that bad? |No, everybody does it, every day. |You must know what you need. The exact letters are in the manual.", "")),
  ("May I test my friend's server, too?", [T("only with a written yes", 0, 2.8, "0.1", 0.9, "red"), T("what, when, how far", 0, 1.5, "0.2", 0.6, "amber")], "red",
    ("May I also test the server of a friend? |Only with permission, and best in writing. |What may you test, when, and how far? Without that, it can be a crime, even if you mean well.", "")),
  ("What should I learn now?", [T("networks", -5.6, 2.8, "0.1", 0.8, "blue"), T("web security", 0, 2.8, "0.1", 0.8, "violet", d=10), T("Python", 5.6, 2.8, "0.1", 0.8, "amber", d=20), T("and keep this server alive", 0, 1.0, "0.2", 0.65, "green")], "blue",
    ("What should I learn now? |Networks, then web security, and Python. |And keep this server alive. Every new thing that you learn, you can try there.", "")))
L.scene("practice", "Your last three questions", dict(type="stage", acc="violet", items=[
    T("the site is down. your first three commands", 0, 2.8, "0", 0.7, until="1.0"), T("curl -I,  systemctl status,  journalctl -u", 0, 0.8, "0.1", 0.65, "green", until="1.0", mono=True),
    T("a new line in ss that you can't explain", 0, 2.8, "1", 0.75, until="2.0"), T("ss -p: which program?  ps: who started it?", 0, 0.8, "1.1", 0.65, "amber", until="2.0", mono=True),
    T("one thing you will do this week", 0, 2.8, "2", 0.85), T("build it", 0, 0.8, "2.1", 1.3, "green")]),
  "Your last three questions. One. The website is down. What are your first three commands? |Ask it, look at the service, and read its log.",
  "Two. There's a new open door, and you can't explain it. |Which program is it? And who started it?",
  "And three. What will you do this week? |Build it. Not watch it, build it.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="plan", color="blue", at="0.1", lines=["draw it", "first"]), dict(big="protect", color="red", at="0.2", lines=["less doors,", "less rights"]), dict(big="watch", color="violet", at="0.3", lines=["quiet, until", "it counts"]), dict(big="break", color="amber", at="0.4", lines=["test it", "yourself"])]),
  "Let us put it together, for the last time. |Draw it first. |Protect it, with less doors and less rights. |Watch it, with a guard that's quiet until it counts. |And break it yourself, before somebody else does.",
  "In lesson one, you asked what Linux is. Now you can build a server with it, protect it, and explain every step. You did that. Be proud of it.")
L.scene("end", "", dict(type="end", next="Networks: how computers talk to each other"),
  "This was the last lesson of Linux for cyber security. The next course follows a packet through the whole world, and shows how computers really talk to each other. Everything you've learned here, you'll need there. See you there.")
L.save()
