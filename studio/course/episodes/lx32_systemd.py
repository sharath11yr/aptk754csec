"""Linux 32 - Services and systemd: programs that run without anybody."""
from lesson import Lesson
L = Lesson(__file__, "lx32", "Services and systemd", dict(
  title="Services and systemd: What Runs When Nobody Is Logged In | Linux for Cyber Security 32",
  playlist="Linux for Cyber Security",
  description="""It is three in the morning, and the shop crashes. One second later, it runs again, and nobody was there. Who did that? In this lesson you meet process number one again, and you write your own first service.

In this lesson:
- What a service is, and who takes care of it
- status, start, stop, restart, and the difference to enable
- A unit file, line by line
- Write your own service in six lines
- What happens when it crashes
- Read its log with journalctl
- Real applications: a crash at night, a service in a cage, and an unwanted guest that starts with every boot
- Four common doubts, and three practice questions

Commands in this lesson: systemctl status, start, stop, restart, reload, enable --now, systemctl list-units, daemon-reload, systemctl edit, journalctl -u

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHO STARTS", "IT AT 3 AM?"], items=[dict(k="block", t="crashed", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="running", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'systemd', 'systemctl', 'linux services', 'unit file', 'systemd service', 'linux persistence', 'linux for beginners', 'learn linux', 'cyber security course']))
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
    T("03:00", -6.0, 2.8, "0", 1.1, "soft", mono=True), B("shop", -1.0, 2.8, "0", (4.4, 1.6, 0.9), "green", sub="running", until="0.1"), B("shop", -1.0, 2.8, "0.1", (4.4, 1.6, 0.9), "red", sub="crashed", until="0.2"), B("shop", -1.0, 2.8, "0.2", (4.4, 1.6, 0.9), "green", sub="running again", hot=["0.2"]), T("one second later", 5.2, 2.8, "0.2", 0.55, "amber"), T("nobody was there", 0, 0.4, "0.3", 0.8), T("who did it?", 0, -1.0, "1.0", 0.8, "amber")]),
  "It's three o'clock in the morning. A shop on the internet is running, |and suddenly, it crashes. |One second later, it's running again. |But all people are asleep. Nobody was there.",
  "|So who did it? You already know the name. You met it in the lesson about booting. It's process number one, and today, you'll give it your own job.")
L.scene("title", "", dict(type="title", text="Services and systemd", n=32, at="0.1"),
  "Lesson thirty two. |Services, and system D.")
L.scene("what", "What is a service?", dict(type="stage", acc="blue", items=[
    B("nano, a browser", -4.8, 3.0, "0", (6.6, 1.4, 0.9), "steel", sub="you start it, you see it"), B("web server, ssh, clock", 4.8, 3.0, "0.1", (6.8, 1.4, 0.9), "green", sub="runs in the background, all the time", hot=["0.1"]), B("systemd = PID 1", 0, 0.7, "0.2", (6.6, 1.4, 0.9), "amber", sub="starts, watches, starts again"), W([[1.8, 1.45, 0], [2.8, 1.9, 0.1], [3.8, 2.25, 0]], "0.2", "amber"), T("a d at the end = daemon:  sshd, crond, systemd", 0, -1.2, "1.0", 0.5, "soft")]),
  "A normal program is started by you, and you see it. |A service is a program that runs in the background, all the time, even if nobody is logged in. A web server, the remote login, the clock. |And number one takes care of them. It starts them, and watches them.",
  ("|You can recognize many of them by a D at the end. It stands for daemon, an old word for a helpful spirit that works in the background. So S S H D is the spirit that waits for a login.", "Service = a program that runs without you"))
L.scene("ctl", "Talk to it: systemctl", dict(type="stage", acc="green", items=[
    lap([cmd("systemctl status ssh", "0.1", p="$"), line("* ssh.service - OpenBSD Secure Shell", "0.1", d=12, color="soft"), line("  Loaded: ... enabled", "0.2", color="amber", hl="0.3"), line("  Active: active (running)", "0.2", color="green", hl="0.2"), line("  Main PID: 812 (sshd)", "0.2", d=8), line("", "0.2"), line("  sshd: Accepted publickey for asha", "0.4", color="blue")], x=-2.8, s=1.28, fs=44), T("runs now", 6.3, 2.4, "0.2", 0.5, "green"), T("starts at boot", 6.3, 1.2, "0.3", 0.45, "amber"), T("its last lines", 6.3, -0.3, "0.4", 0.45, "blue")]),
  "You talk to it with system C T L. |The most important word is status. |It's running now, and here's its number. |It's enabled, that means, it starts by itself at the next boot. |And here are the last lines that it has said. When something doesn't work, look here first.",
  ("Then there are start, stop, and restart. And reload, that's the friendly signal from the last lesson, only read the settings again.", "systemctl status = always the first step"))
L.scene("enable", "start is not enable", dict(type="stage", acc="amber", items=[
    B("start", -4.6, 2.9, "0.1", (6.0, 1.5, 0.9), "green", mono=True, sub="now, until the next boot"), B("enable", 4.6, 2.9, "0.2", (6.0, 1.5, 0.9), "blue", mono=True, sub="at every boot, but not now", hot=["0.2"]), row("wants/shop.service -> /etc/systemd/system/shop.service", 0.9, "1.0", "steel", w=15.6, h=0.42), T("enable makes a soft link. that's all!", 0, -0.1, "1.0", 0.5, "amber", d=14), B("$ sudo systemctl enable --now shop", 0, -1.5, "1.1", (12.6, 1.2, 0.9), "green", mono=True, hot=["1.1"])]),
  "Two words are often mixed up. |Start means, now. After the next boot, it's gone. |Enable means, at every boot. But at this moment, nothing happens.",
  ("How does enable work? |You'll be surprised. It only makes a soft link into a folder, and at boot, system D starts everything that has a link there. You know links already. |And if you want both, now and always, write now behind it.", "start = now.   enable = at boot"))
L.scene("unit", "Your own service, line by line", dict(type="stage", acc="violet", items=[
    lap([line("[Unit]", "0", color="soft"), line("After=network.target", "0.1", color="blue", hl="0.1"), line("[Service]", "0", color="soft"), line("User=www-data", "0.2", color="amber", hl="0.2"), line("ExecStart=/srv/shop/run", "0.3", color="green", hl="0.3"), line("Restart=on-failure", "1.0", color="red", hl="1.0"), line("[Install]", "0", color="soft"), line("WantedBy=multi-user.target", "1.1", color="violet", hl="1.1")], x=-2.8, s=1.28, fs=44), T("after the network", 6.3, 3.1, "0.1", 0.42, "blue"), T("never as root!", 6.3, 2.1, "0.2", 0.48, "amber"), T("the program", 6.3, 1.1, "0.3", 0.45, "green"), T("crashed? again!", 6.3, 0.1, "1.0", 0.48, "red"), T("at a normal boot", 6.3, -0.9, "1.1", 0.42, "violet")]),
  "And now you write one yourself. It's a small text file in the folder E T C, system D, system. |First, when should it start? After the network. |Then, as which user? Not as root, you know why. |And which program? With its full path.",
  ("|And this line is the answer to our night. If it crashes, start it again. |And the last one says, it belongs to a normal boot. Then tell system D to read the file, with daemon reload, and switch it on. That's all.", "A service is a small text file"))
L.scene("log", "What did it say?", dict(type="stage", acc="blue", items=[
    lap([cmd("journalctl -u shop", "0.1", p="$"), line("03:00:07 out of memory", "0.2", color="red", hl="0.2"), line("03:00:07 Main process exited", "0.2", d=10, color="red"), line("03:00:07 Scheduled restart job", "0.3", color="amber", hl="0.3"), line("03:00:08 Started shop.service", "0.3", d=12, color="green")], x=-2.8, s=1.28, fs=48), T("-u  one service", 6.3, 2.6, "0.1", 0.45, "blue"), T("-f  live", 6.3, 1.6, "1.0", 0.45, "green"), T("--since today", 6.3, 0.6, "1.0", 0.45, "amber", d=12)]),
  "In the morning, you want to know what happened. |Journal C T L, U, and the name of the service. |There it is. Seven seconds after three, the memory was full, and it crashed. |And one second later, number one started it again.",
  "|With F, you look live, you know that from tail. And with since, you choose the time. This log gets a whole lesson later. For now, remember these two. Status, and then the journal.")

L.scene("app1", "Real application 1: again, but not for ever", dict(type="stage", acc="green", items=[
    *[B("crash", -6.6 + i * 2.7, 2.8, "0.1", (2.2, 1.1, 0.9), "red", h=0.42, d=i * 10) for i in range(5)], B("stop", 6.9, 2.8, "0.2", (2.4, 1.1, 0.9), "steel", h=0.45, hot=["0.2"]), T("5 starts in 10 seconds: it gives up", 0, 1.2, "0.2", 0.6, "amber"), row("start request repeated too quickly", 0, "0.3", "red", w=11, h=0.5), T("a restart is no repair. find the reason!", 0, -1.4, "1.0", 0.6, "green")]),
  "Application one. Very many servers use this restart. But what if the program is really broken? |It starts, and crashes, and starts, and crashes. |Normally, after five starts in ten seconds, system D gives up. |And in the status, you see this line.",
  ("Many people then only make the limit bigger. But that's like a fire alarm which you switch off. |A restart gives you time, it's no repair. The reason is in the journal, some lines above. Always scroll up to the first mistake.", "Restart saves the night, the journal saves the week"))
L.scene("app2", "Real application 2: a service in a cage", dict(type="stage", acc="blue", items=[
    row("$ systemd-analyze security shop.service", 3.3, "0.1", "steel", w=14, h=0.5), T("9.0  UNSAFE", 0, 2.1, "0.1", 0.95, "red"), *[row(t, 0.8 - i * 0.95, a, c, x=-3.6, w=8.0, h=0.46) for i, (t, a, c) in enumerate([("ProtectSystem=strict", "1.0", "green"), ("ProtectHome=yes", "1.1", "green"), ("PrivateTmp=yes", "1.2", "green")])], T("the system: read only", 4.6, 0.8, "1.0", 0.45, "soft"), T("no homes", 4.6, -0.15, "1.1", 0.45, "soft"), T("its own /tmp", 4.6, -1.1, "1.2", 0.45, "soft")]),
  "Application two. If somebody breaks into your shop, how far do they get? System D can tell you. |It looks at the file, and gives a mark, from zero to ten. My little shop from before got nine. Unsafe!",
  ("But you can build a cage, with a few lines. |The whole system can only be read. |The homes are not there at all. |And it gets a T M P folder of its own. I tried it with these and two more lines. It went from nine to seven point seven. A good start, and every line more makes the room smaller.", "Small room, small damage"))
L.scene("app3", "Real application 3: the guest that starts with every boot", dict(type="stage", acc="red", items=[
    B("attacker", -6.0, 2.9, "0", (4.0, 1.4, 0.9), "red"), go(-3.8, -2.2, 2.9, "0.1", "red"), row("/etc/systemd/system/network-helper.service", 2.9, "0.1", "amber", x=3.0, w=10.2, h=0.4), T("a harmless name", 3.0, 1.9, "0.1", 0.45, "soft", d=10), T("restart the server? it starts again!", 0, 0.8, "0.2", 0.58, "red"), row("$ systemctl list-unit-files --state=enabled", -0.6, "1.0", "green", w=14.4, h=0.46), row("$ ls -lt /etc/systemd/system | head", -1.7, "1.1", "green", w=14.4, h=0.46)]),
  "Application three. You find a strange program on a server, stop it, and after the next boot, it's there again. Why? |Because attackers use services, too. Rocke and Team T N T, two groups that make digital money on other people's servers, did exactly this. |A small file with a harmless name, and number one starts it for them, every time.",
  ("So defenders ask two questions. |What's switched on here? |And which files in this folder are new? Good companies have an alarm for every new file in it. You can do it by hand, on your own machine, today.", "New service that nobody knows? Ask"))

L.doubts(
  ("I changed the file, and nothing happened", [B("$ sudo systemctl daemon-reload", 0, 2.8, "0.1", (12.0, 1.3, 0.9), "amber", mono=True, hot=["0.1"]), B("$ sudo systemctl restart shop", 0, 1.0, "0.2", (12.0, 1.3, 0.9), "green", mono=True)], "amber",
    ("I changed my unit file, but nothing is different. |System D has read it once. Tell it to read it again. |Then restart your service.", "")),
  ("Can I change the file of a package?", [B("/lib/systemd/system", -4.4, 2.6, "0.1", (7.2, 1.4, 0.9), "steel", mono=True, sub="from the package: hands off"), B("systemctl edit", 4.6, 2.6, "0.2", (6.4, 1.4, 0.9), "green", mono=True, sub="your lines, in /etc", hot=["0.2"]), T("an update can't overwrite it", 0, 0.6, "0.2", 0.5, "soft", d=12)], "blue",
    ("Can I change the file that came with a package? |Better not. The next update writes over it. |With edit, you write only your own lines into an extra file, and they stay.", "")),
  ("stop, disable, mask?", [B("stop", -5.8, 2.6, "0.1", (4.8, 1.5, 0.9), "amber", mono=True, sub="now"), B("disable", 0, 2.6, "0.2", (4.8, 1.5, 0.9), "blue", mono=True, sub="not at boot"), B("mask", 5.8, 2.6, "0.3", (4.8, 1.5, 0.9), "red", mono=True, sub="nobody can start it", hot=["0.3"])], "red",
    ("What's the difference between stop, disable, and mask? |Stop is for now. |Disable means, not at the next boot. |And mask locks it, so that no other program can start it by accident, either.", "")),
  ("Which services do I need?", [row("$ systemctl list-units --type=service", 3.0, "0.1", "green", w=13, h=0.5), T("each one is a door, or a helper", 0, 1.6, "0.2", 0.6, "amber"), T("don't know it? read about it first", 0, 0.4, "0.3", 0.5, "soft")], "green",
    ("How do I know which services I need? |List them. |Every one that you don't need is a possible door less. |But don't switch off what you don't know. Read about it first.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("after every reboot, the shop is off", 0, 2.8, "0", 0.7, until="1.0"), B("$ sudo systemctl enable shop", 0, 0.8, "0.1", (11.4, 1.5, 0.9), "green", mono=True, hot=["0.1"], until="1.0"),
    T("Active: failed", 0, 2.8, "1", 0.9, "red", until="2.0", mono=True), T("what do you type next?", 0, 1.7, "1", 0.5, "soft", until="2.0", d=10), T("journalctl -u shop", 0, 0.2, "1.1", 0.9, "green", until="2.0", mono=True),
    T("no line with User=", 0, 2.8, "2", 0.85, mono=True), T("then it runs as root", 0, 0.8, "2.1", 0.95, "red")]),
  "Your turn. Question one. After every reboot, the shop is off. What's missing? |Enable. Somebody has only started it.",
  "Question two. The status says, failed. What do you type next? |The journal of this service, and read from the first mistake.",
  "Question three. In a unit file, there's no line for the user. As whom does it run? |As root! So always write this line.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="service", color="green", at="0.1", lines=["runs without", "anybody"]), dict(big="enable", color="blue", at="0.2", lines=["a link: starts", "at every boot"]), dict(big="Restart=", color="amber", at="0.3", lines=["crashed?", "start again"]), dict(big="User=", color="red", at="0.4", lines=["never as root,", "in a cage"])]),
  "Let us put it together. |A service is a program that runs without anybody. |Start is now, enable is at every boot. |With one line, it's started again after a crash. |And it should never run as root.",
  "Now look at the status of one service on your own machine, and find its number, its user, and its last line.")
L.scene("end", "", dict(type="end", next="Installing software: apt and packages"),
  "Where do all these programs come from? On Linux, you don't search for a download in the internet. One line, and it's there, checked, and later updated with everything else. How does that work, and why can you trust it? That's the next video. See you there.")
L.save()
