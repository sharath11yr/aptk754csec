"""Linux 45 - Hardening a Linux server step by step."""
from lesson import Lesson
L = Lesson(__file__, "lx45", "Hardening a Linux server", dict(
  title="Hardening a Linux Server Step by Step: From Open to Safe | Linux for Cyber Security 45",
  playlist="Linux for Cyber Security",
  description="""A fresh server, connected to the internet. After some minutes, the first robots are at the door. In this lesson we close it step by step, and for every step you know why. Nothing here is new. You have learned every single piece. Today, they become one wall.

In this lesson:
- The one idea behind everything: less
- Updates, and who does them at night
- Users: nobody works as root
- SSH: keys only
- Doors: which ones are open, and why?
- Services with small rights
- Backups, and the one that saved a world company
- Check it: measure before and after
- Real applications: 62 passwords that took over 600,000 devices, one server in Ghana, and a hardened image for a thousand servers
- Four common doubts, and three practice questions

Commands in this lesson: apt upgrade, adduser, usermod -aG sudo, sshd_config, sshd -t, ss -tulpn, ufw, systemctl disable, systemd-analyze security, lynis

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["SAFE, STEP", "BY STEP"], items=[dict(k="block", t="open server", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="hardened", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'server hardening', 'linux security', 'ssh hardening', 'cis benchmark', 'lynis', 'mirai botnet', 'notpetya maersk', 'learn linux', 'cyber security course']))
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




L.scene("hook", "", dict(type="stage", acc="red", items=[
    dict(k="rack", pos=[5.8, 1.6, 0], at="0", s=0.8), T("a new server", 5.8, -0.9, "0", 0.5, "soft"), *[go(-6.6, 3.4, 3.4 - i * 0.85, "0.1", "red", d=i * 9) for i in range(5)], T("the first robots, after minutes", -1.6, -1.2, "0.1", 0.55, "red"), T("which door is still open?", -1.6, -2.1, "0.2", 0.6, "amber")]),
  "You rent a new server. It gets an address in the internet. |And after some minutes, long before your first visitor, the robots are there. They try every door. |Which one's still open?",
  "In the last lesson, one night was enough. Today, we take the same server, and close it, step by step. You know every single piece already. Now they become a wall.")
L.scene("title", "", dict(type="title", text="Hardening a server", n=45, at="0.1"),
  "Lesson forty five. |Hardening a Linux server, step by step.")
L.scene("less", "One idea behind everything: less", dict(type="stage", acc="green", items=[
    *[B(t, -5.7 + i * 5.7, 2.9, a, (5.2, 1.5, 0.9), c, sub=u, h=0.55, hot=[a]) for i, (t, u, a, c) in enumerate([("less software", "what isn't there has no holes", "0.1", "blue"), ("less open doors", "what is closed, nobody knocks on", "0.2", "amber"), ("less rights", "what may do little, breaks little", "0.3", "violet")])], T("and more than one wall", 0, 0.9, "1.0", 0.65, "green"), T("if one falls, the next one still stands", 0, -0.2, "1.0", 0.5, "soft", d=14), T("change one thing. test it. write it down", 0, -1.6, "1.1", 0.55, "amber")]),
  "Hardening sounds like a lot to learn. But there's only one idea behind it. Less. |Less software, because a program that isn't there has no holes. |Less open doors. |And less rights, because what may do little can break little.",
  ("|And never trust only one wall. If one falls, the next one must still stand. |Work slowly. Change one thing, test it, and write it down. Then you always know what broke something.", "Less software, less doors, less rights"))
L.scene("s1", "Step 1: updates", dict(type="stage", acc="blue", items=[
    row("$ sudo apt update && sudo apt upgrade", 3.2, "0", "green", w=12, h=0.55, hot=["0"]), T("today", -5.6, 1.7, "0.1", 0.65, "green"), T("and tomorrow?", -1.0, 1.7, "0.1", 0.65, "amber", d=12), row("unattended-upgrades", 1.7, "0.2", "blue", x=5.0, w=6.4, h=0.52, hot=["0.2"]), T("the holes that are used most are old ones", 0, 0.0, "1.0", 0.58, "red"), T("a new kernel only works after a reboot", 0, -1.3, "1.1", 0.5, "soft")]),
  "Step one. Updates. You know both lines. |That's for today. But who does it tomorrow, and on Sunday night? |On Ubuntu, this small service installs security updates every day. Look if it's running.",
  ("|Do you remember Equifax? The repair was there, for two months. Most attacks don't use secrets. They use old holes with a known repair. |And if there's a new kernel, it only works after a reboot. So plan one, for a quiet hour.", "Updates every day, by themselves"))
L.scene("s2", "Step 2 and 3: your own user, and only keys", dict(type="stage", acc="violet", items=[
    *[B(t, -4.6, 3.35 - i * 1.05, a, (7.6, 0.9, 0.9), c, mono=True, h=0.44) for i, (t, a, c) in enumerate([("sudo adduser asha", "0.1", "blue"), ("sudo usermod -aG sudo asha", "0.1", "blue"), ("ssh-copy-id asha@server", "0.2", "green")])], *[B(t, 4.6, 3.35 - i * 1.05, a, (7.8, 0.9, 0.9), c, mono=True, h=0.44, hot=[a]) for i, (t, a, c) in enumerate([("PermitRootLogin no", "0.3", "red"), ("PasswordAuthentication no", "0.4", "red")])], T("/etc/ssh/sshd_config", 4.6, 1.2, "0.3", 0.42, "soft", mono=True), T("test the file first:  sudo sshd -t", 0, -0.4, "1.0", 0.6, "amber"), T("keep this window open. log in with a second one", 0, -1.6, "1.1", 0.52, "green")]),
  "Step two. Nobody works as root. |Make your own user, and give it sudo. |Step three. Bring your key there. And now, in the settings of S S H, two small lines. |No login for root. |And no passwords. Now the whole night from the last lesson is impossible.",
  ("|Before you load it, test the file. S S H D, minus T, tells you about a typing mistake. |And you know the golden rule. Keep this window open, until a second login works.", "First the key, then forbid the password"))
L.scene("s3", "Step 4 and 5: doors and services", dict(type="stage", acc="amber", items=[
    row("$ sudo ss -tulpn", 3.4, "0.1", "green", x=-4.8, w=6.8, h=0.56), *[row(t, 2.2 - i * 1.0, "0.1", c, x=-4.8, w=6.8, h=0.46, d=8 + i * 8) for i, (t, c) in enumerate([("0.0.0.0:22    sshd", "green"), ("0.0.0.0:443   nginx", "green"), ("0.0.0.0:631   cupsd", "red")])], T("a printer service? on a server?", 4.2, 0.3, "0.2", 0.5, "red"), row("$ sudo systemctl disable --now cups", 3.4, "0.3", "red", x=3.9, w=8.6, h=0.42, hot=["0.3"]), T("then the guard:  deny, allow 22, 443, enable", 0, -1.4, "1.0", 0.55, "amber")]),
  "Step four. Look at every open door. |The login, yes. The website, yes. |And this one? A printer service, on a server without a printer! |Switch it off. What doesn't run can't be attacked.",
  ("|And only then comes step five, the firewall, with the four lines from lesson forty one. Many people do it the other way round. They put a guard in front of a door that nobody needs. Better, there's no door.", "First remove the door, then place the guard"))
L.scene("s4", "Step 6 and 7: small rights, and copies", dict(type="stage", acc="green", items=[
    B("the shop", -5.4, 2.9, "0.1", (5.0, 1.4, 0.9), "violet", sub="own user, no shell, no root", h=0.65), row("$ systemd-analyze security shop", 2.9, "0.2", "blue", x=3.4, w=9.6, h=0.46), B("3", -5.6, 0.7, "1.0", (4.0, 1.5, 0.9), "blue", sub="copies", h=0.95), B("2", 0, 0.7, "1.0", (4.0, 1.5, 0.9), "amber", sub="different places to store", h=0.95, d=12), B("1", 5.6, 0.7, "1.0", (4.0, 1.5, 0.9), "green", sub="outside, not reachable", h=0.95, d=24), T("and once a month: bring one back", 0, -1.4, "1.1", 0.6, "red")]),
  "Step six. |Every service has its own user, with small rights. |And with this command from lesson thirty two, you see how much it may do.",
  ("Step seven. One day, all walls fall. Then you need copies. |Three of them, on two kinds of storage, and one outside, where no attacker can reach it. |And a backup that you've never brought back isn't a backup. It's a hope. So test it, once a month.", "3 copies, 2 kinds, 1 outside"))
L.scene("s5", "Step 8 and 9: watch, and measure", dict(type="stage", acc="violet", items=[
    T("logs to another machine", -4.6, 3.2, "0.1", 0.55, "blue"), T("fail2ban, a small alarm script", -4.6, 2.3, "0.1", 0.55, "blue", d=12), row("$ sudo lynis audit system", 3.0, "0.2", "green", x=4.0, w=7.8, h=0.54, hot=["0.2"]), dict(k="block", t="", pos=[-3.2, 0.4, 0], size=[6.0, 0.8, 0.7], color="red", at="1.0"), T("before", -7.4, 0.4, "1.0", 0.45, "soft"), dict(k="block", t="", pos=[-1.7, -0.9, 0], size=[9.0, 0.8, 0.7], color="green", at="1.0", d=14), T("after", -7.4, -0.9, "1.0", 0.45, "soft", d=14), T("the number is not the goal", 5.4, -0.2, "1.1", 0.45, "amber")]),
  "Step eight. Watch it. |Send the logs away, use fail to ban, and your own small script. |Step nine. Measure. Lynis is a free program that looks at your system, and gives you a list of what could be better.",
  ("|Do it before you start, and again at the end. Then you see what you've reached. |But don't run after the number. For every point on the list, ask why. If you can't explain it, don't do it, but learn it first.", "Measure before, measure after"))

L.scene("app1", "Real application 1: 62 passwords, 600,000 devices", dict(type="stage", acc="red", items=[
    T("2016: Mirai", -5.6, 3.3, "0", 0.65, "soft"), T("admin / admin    root / 12345    root / root", 2.4, 3.3, "0.1", 0.5, "red", mono=True), B("cameras, video recorders, routers", -3.6, 1.6, "0.2", (8.4, 1.3, 0.9), "amber", sub="about 600,000", h=0.5), go(0.8, 2.4, 1.6, "0.3", "red"), B("Dyn", 5.0, 1.6, "0.3", (4.4, 1.3, 0.9), "red", sub="translates names for others", h=0.75), T("Twitter, Netflix and others: hard to reach", 0, 0.0, "0.3", 0.55, "red", d=16), T("first step on every device: change the password", 0, -1.4, "1.0", 0.58, "green")]),
  "Application one. In twenty sixteen, a program called Mirai goes through the internet. |In its pocket, it has a list of only about sixty names and passwords. The ones from the factory. |With that, it takes over about six hundred thousand devices. Cameras, video recorders, routers. |Then they attacked a company that translates names for others. And for many people, Twitter and Netflix were gone for hours.",
  ("|No secret hole was needed. Only a door that nobody had closed after unpacking. So whatever you buy, a camera, a router, a server, the first step is always the same. A new password, and switch off what you don't need.", "Change what comes from the factory"))
L.scene("app2", "Real application 2: the one server in Ghana", dict(type="stage", acc="amber", items=[
    T("June 2017, Maersk: ships, harbours", -3.4, 3.3, "0", 0.55, "soft"), *[dict(k="block", t="", pos=[-7.0 + (i % 10) * 1.15, 1.9 - (i // 10) * 0.8, 0], size=[0.9, 0.55, 0.6], color="green" if i == 27 else "red", at="0.1", d=i) for i in range(30)], T("about 150 central servers: all deleted", 0, -0.8, "0.1", 0.5, "red", d=30), T("one was off. no electricity in Ghana", 0, -1.7, "0.2", 0.55, "green"), T("offline", 6.4, 1.2, "0.3", 0.8, "green")]),
  "Application two. June, twenty seventeen. The virus Not Petya hits Maersk, one of the biggest shipping companies in the world. |Their central servers, with all users in them, are deleted, around one hundred and fifty of them. They copied from each other, so all of them were gone at the same time. |Only one survived, in Ghana. Because there, the power was out when it happened. |With this one, they could begin again. In about ten days, they built four thousand servers and forty five thousand computers new.",
  "It was only luck. That's why you need the one copy outside, that's not connected. A copy that's always online is deleted together with the rest. Don't wait for a power cut in Ghana. Plan it.")
L.scene("app3", "Real application 3: once right, a thousand times the same", dict(type="stage", acc="blue", items=[
    B("checklist", -6.0, 2.8, "0.1", (4.2, 1.4, 0.9), "blue", sub="CIS: hundreds of points", h=0.6), go(-3.7, -2.3, 2.8, "0.2"), B("image", 0, 2.8, "0.2", (4.0, 1.4, 0.9), "green", sub="hardened once", h=0.6, hot=["0.2"]), *[W([[2.1, 2.8, 0], [3.4, 2.8 + (1 - i) * 0.6, 0.1], [4.6, 2.8 + (1 - i) * 1.2, 0]], "0.3", "green", d=i * 6) for i in range(3)], *[B(t, 6.6, 4.0 - i * 1.2, "0.3", (3.4, 0.95, 0.9), "steel", mono=True, h=0.46, d=i * 6) for i, t in enumerate(["web1", "web2", "web 1000"])], T("nobody forgets step 6 on server 734", 0, 0.2, "1.0", 0.58, "amber"), T("changed by hand? throw it away, start a new one", 0, -1.2, "1.1", 0.5, "soft")]),
  "Application three. How does a company do that for a thousand servers? |There are public checklists, for example from C I S, with hundreds of points, and a reason for every one. |They do it once, very carefully, and make an image of this machine. |Every new server is a copy of it.",
  ("|So nobody can forget step six on server seven hundred and thirty four. |And if somebody has changed something by hand, they don't repair it. They throw it away, and start a new one. You can do the same in small, with a script. You know how.", "Do it once, as a script or an image"))

L.doubts(
  ("Is my server safe now?", [T("safer. never finished", 0, 2.8, "0.1", 0.85, "amber"), T("the robots go to the next one", 0, 1.5, "0.2", 0.6, "green"), T("once a month: go through the list again", 0, 0.3, "0.3", 0.5, "soft")], "amber",
    ("Is my server safe now? |Safer, but it's never finished. |Most attacks are robots that look for the easy ones. They'll go on to the next. |Go through your list again, once a month.", "")),
  ("I made it so safe that it doesn't work", [T("one step back: which change was it?", 0, 2.8, "0.1", 0.62, "red"), T("so: one change, one test, one note", 0, 1.4, "0.2", 0.65, "green")], "red",
    ("Now the website doesn't work any more! |Go one step back. Which change was the last one? |That's why you change only one thing, test it, and write it down.", "")),
  ("Do I need a virus scanner on Linux?", [T("for your own server: the 9 steps first", 0, 2.8, "0.1", 0.62, "green"), T("for files that others upload: yes, good idea", 0, 1.5, "0.2", 0.58, "amber")], "green",
    ("Do I need a virus scanner on Linux? |These nine steps bring much more, so do them first. |But if strangers can upload files, for example in a mail server, then a scanner is a good idea.", "")),
  ("SELinux, AppArmor: what is that?", [T("a second list of rights, for programs", 0, 2.8, "0.1", 0.65, "violet"), T("even root's web server may only do web things", 0, 1.5, "0.2", 0.52, "blue"), T("on Ubuntu: AppArmor is on already. leave it on", 0, 0.3, "0.3", 0.5, "green")], "violet",
    ("What are S E Linux and App Armor? |A second list of rights, not for users, but for programs. |Even if somebody takes over your web server, it may only do what a web server needs. |On Ubuntu, App Armor is already on. Leave it on, even if a forum says something else.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("a new server: what is first?", 0, 2.8, "0", 0.85, until="1.0"), T("updates. then user, key, no password", 0, 0.8, "0.1", 0.75, "green", until="1.0"),
    T("port 3306 is open to everybody", 0, 2.8, "1", 0.8, "red", until="2.0"), T("bind it to 127.0.0.1. then the firewall", 0, 0.8, "1.1", 0.72, "green", until="2.0"),
    T("the backup is on the same server", 0, 2.8, "2", 0.8, "red"), T("then it is gone with the server", 0, 0.8, "2.1", 0.85, "amber")]),
  "Your turn. Question one. A new server. What do you do first? |The updates. Then your user, your key, and no passwords.",
  "Question two. The database is open to everybody. What do you do? |Bind it to one two seven. Then, as a second wall, the firewall.",
  "Question three. The backup lies on the same server. Good? |No. If the server's gone, the backup is, too.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="less", color="green", at="0.1", lines=["software, doors,", "rights"]), dict(big="keys", color="red", at="0.2", lines=["no root,", "no passwords"]), dict(big="3-2-1", color="blue", at="0.3", lines=["copies, and", "one offline"]), dict(big="watch", color="violet", at="0.4", lines=["logs, alarms,", "every month"])]),
  "Let us put it together. |Less software, less doors, less rights. |Only keys, and no login for root. |Three copies, and one of them offline. |And watch it, again and again.",
  "Take a virtual machine, and do all nine steps. Write down every command. You'll need this list for the project at the end.")
L.scene("end", "", dict(type="end", next="tar, gzip and rsync: archives and backups"),
  "Now you've got a safe server. In the next lessons, we go deeper, into the tools that professionals use on it. And we begin with the one that saves you when everything else has failed. How do you pack a thousand files into one, and how do you copy only what's new? That's the next video. See you there.")
L.save()
