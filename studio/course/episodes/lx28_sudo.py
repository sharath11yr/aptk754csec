"""Linux 28 - root, su and sudo: power for one command, and a record of it."""
from lesson import Lesson
L = Lesson(__file__, "lx28", "root, su and sudo", dict(
  title="root, su and sudo: The Most Powerful Word in Linux | Linux for Cyber Security 28",
  playlist="Linux for Cyber Security",
  description="""You type sudo, Linux asks for your own password, and suddenly you may do everything. Why your password, and not the password of root? And why is it better to be root for one second than for one hour? In this lesson you see what really happens.

In this lesson:
- What root is: the user that the kernel doesn't ask
- su: change into another user
- sudo: one command, your own password, and a record
- How sudo decides, step by step
- /etc/sudoers and why you only open it with visudo
- Real applications: a root without a password, a log book that shows who did it, and a small rule that was too big
- Four common doubts, and three practice questions

Commands in this lesson: su -, sudo, sudo -l, sudo -u, sudo -i, sudo visudo, sudo tee, sudo -k

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["1 SECOND", "OF POWER"], items=[dict(k="block", t="su", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="sudo", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'sudo', 'su vs sudo', 'linux root', 'visudo', 'sudoers', 'linux security', 'linux for beginners', 'learn linux', 'cyber security course']))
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
    lap([cmd("sudo apt update", "0", p="$"), line("[sudo] password for asha:", "0.1", color="amber", hl="0.1")], x=-3.0, s=1.2, fs=52), T("root's password?", 6.1, 2.8, "0.2", 0.5, "red"), T("no: your own!", 6.1, 1.6, "0.2", 0.6, "green", d=16), T("why?", 6.1, 0.1, "1.0", 1.0, "amber")]),
  "You want to do something that only the boss of the system may do. You write sudo in front of it, |and Linux asks for a password. |For the password of the boss? No. For your own!",
  "|Isn't that strange? You ask for the key to the safe, and the guard only wants to see your own identity card. But it's a very good idea. Let me show you why.")
L.scene("title", "", dict(type="title", text="root, su and sudo", n=28, at="0.1"),
  "Lesson twenty eight. |Root, S U, and sudo.")
L.scene("root", "root: the user that isn't asked", dict(type="stage", acc="red", items=[
    B("asha", -6.2, 3.0, "0", (3.4, 1.2, 0.9), "green", mono=True), go(-4.3, -2.2, 3.0, "0", "green"), B("may I?", 0, 3.0, "0", (3.8, 1.2, 0.9), "amber", sub="the kernel checks"), go(2.1, 4.2, 3.0, "0", "green", d=10), B("file", 6.2, 3.0, "0", (3.4, 1.2, 0.9), "blue"), B("root = 0", -6.2, 0.8, "0.1", (3.4, 1.2, 0.9), "red", mono=True, h=0.5), go(-4.3, 4.2, 0.8, "0.1", "red"), B("file", 6.2, 0.8, "0.1", (3.4, 1.2, 0.9), "blue", d=10), T("no question", 0, 1.4, "0.1", 0.5, "red", d=14), T("no question for a mistake, either", 0, -1.0, "1.0", 0.6, "red"), T("no question for a program with a virus", 0, -2.0, "1.1", 0.5, "red")]),
  "Who's root? For a normal user, the kernel checks the rights at every file. |For the user with the number zero, it doesn't ask, whether it's reading, writing, or deleting. Root may do nearly everything.",
  ("That sounds great. But it's also dangerous. |If you make a typing mistake as root, nobody stops you. |And every program that you start is root, too. A bad program can then take the whole computer. So the rule is, be root as short as possible.", "root: as rarely and as short as possible"))
L.scene("su", "su: change into another user", dict(type="stage", acc="blue", items=[
    lap([cmd("su - ravi", "0.1", p="$"), line("Password:", "0.1", d=12, color="amber"), cmd("whoami", "0.2", p="$"), line("ravi", "0.2", d=12, color="green", hl="0.2"), cmd("exit", "0.3", p="$")], x=-2.9, s=1.2, fs=54), T("ravi's password!", 6.1, 2.8, "0.1", 0.55, "red"), T("a new shell as ravi", 6.1, 1.6, "0.2", 0.45, "soft"), T("exit: back again", 6.1, 0.4, "0.3", 0.45, "green"), T("su alone = root", 6.1, -0.9, "1.0", 0.5, "red")]),
  "There are two ways. The older one is S U, substitute user. |You say who you want to be, and you need the password of this user. |Then you get a new shell, and you are Ravi, |until you type exit. The line in the middle means, a fresh login, with Ravi's own settings.",
  ("|Without a name, you become root. Then five administrators all need the same password of root. And if one of them leaves, everybody has to learn a new one. And in the record, there's only root. Nobody knows who it really was.", "su: the other one's password"))
L.scene("sudo", "sudo: one command, then it's over", dict(type="stage", acc="green", items=[
    *[B(t, -6.45 + i * 4.3, 2.8, a, (3.9, 1.7, 0.9), c, sub=u, hot=[a], h=0.46) for i, (t, u, a, c) in enumerate([("who are you?", "your own password", "0.1", "blue"), ("may you do this?", "/etc/sudoers", "0.2", "amber"), ("write it down", "who, when, what", "0.3", "violet"), ("one command", "as root", "0.4", "red")])], *[go(-4.45 + i * 4.3, -3.95 + i * 4.3, 2.8, a, "amber") for i, a in enumerate(["0.2", "0.3", "0.4"])], T("then you are asha again", 0, 0.9, "1.0", 0.65, "green"), T("next 15 minutes: no password in this terminal", 0, -0.3, "1.1", 0.5, "soft"), T("sudo -k   forget it now", 0, -1.4, "1.1", 0.55, "amber", mono=True, d=20)]),
  "And this is what sudo does. |First it asks, who are you? That's why it wants your own password. It wants to be sure that you're sitting there, and not somebody who walked past. |Then it looks into a list. May this person do this? |It writes it down. |And then it runs this one command as root.",
  ("|After that, you're a normal user again. |Normally, it remembers you for some minutes, on Ubuntu, for fifteen, so that you don't have to type all the time. If you leave your desk, sudo minus K makes it forget at once.", "Your password, one command, one record"))
L.scene("sudoers", "The list: /etc/sudoers", dict(type="stage", acc="amber", items=[
    *[B(t, x, 3.0, a, (w, 1.3, 0.9), c, mono=True, sub=u, hot=[a], h=0.55) for t, u, x, w, a, c in [("%sudo", "the group sudo", -6.4, 3.8, "0.1", "green"), ("ALL=", "on every computer", -2.6, 3.4, "0.2", "steel"), ("(ALL:ALL)", "as every user", 1.6, 4.4, "0.3", "amber"), ("ALL", "every command", 5.9, 3.6, "0.4", "red")]], row("deploy ALL=(root) /usr/bin/systemctl restart shop", 0.9, "1.0", "blue", w=15.4, h=0.46, hot=["1.0"]), T("exactly one command, nothing else", 0, -0.1, "1.0", 0.48, "green", d=14), B("$ sudo visudo", -4.4, -1.6, "1.1", (6.0, 1.1, 0.9), "green", mono=True), T("checks before it saves", 2.8, -1.6, "1.1", 0.5, "amber")]),
  "How does this list look? On Ubuntu, there's this line. |The percent means a group. Everybody in the group sudo, |on every computer, |may, as every user, |run every command.",
  ("But you can also be much stricter. |Here, the user deploy may restart the shop, and nothing else. |And you never open this file with a normal editor. V I sudo checks it for mistakes first. One wrong sign, and nobody could use sudo any more.", "who  where=(as whom)  what"))
L.scene("ways", "Three more forms", dict(type="stage", acc="violet", items=[
    *[B(t, -4.2, 3.2 - i * 1.45, a, (7.4, 1.15, 0.9), c, mono=True, hot=[a], h=0.5) for i, (t, a, c) in enumerate([("sudo -l", "0.1", "green"), ("sudo -u postgres psql", "0.2", "blue"), ("sudo -i", "0.3", "red")])], *[T(t, 4.4, 3.2 - i * 1.45, a, 0.5, c, d=8) for i, (t, a, c) in enumerate([("what may I do?", "0.1", "green"), ("as another user", "0.2", "blue"), ("a whole shell as root", "0.3", "red")])], B("echo hi | sudo tee /etc/motd", 0, -1.6, "1.0", (12.0, 1.2, 0.9), "amber", mono=True, hot=["1.0"])]),
  "Three forms are useful. |With L, sudo tells you what you may do on this machine. |With U, you're not root, but another user, for example the user of a database. |And with I, you get a whole shell as root. Leave it as soon as possible.",
  ("And one famous trap. Sudo echo, arrow, some file of the system, is refused. Do you know why? You learned it in the lesson about the arrow. The shell opens the file, and the shell is only you. |So send the text through a pipe, to T, and let T run with sudo.", "The arrow belongs to your shell, not to sudo"))

L.scene("app1", "Real application 1: a root without a password", dict(type="stage", acc="green", items=[
    B("the internet", -6.0, 2.8, "0", (4.2, 1.5, 0.9), "red", sub="tries: root, root, root"), go(-3.7, -1.2, 2.8, "0.1", "red"), row("root:!:...", 2.8, "0.1", "green", x=2.6, w=5.4, h=0.7, hot=["0.1"]), T("nothing to guess", 2.6, 1.6, "0.2", 0.55, "green"), T("Ubuntu: root has no usable password", 0, 0.1, "0.2", 0.5, "soft", d=14), T("now they also need your name", 0, -1.3, "1.0", 0.6, "amber")]),
  "Application one. Every Linux has a user called root. So attackers all over the world try exactly this name, day and night. |On Ubuntu, the password of root is locked. You know the exclamation mark from the file shadow. |So they can try as long as they want. There's nothing to guess.",
  ("The documentation of Ubuntu gives this as a reason itself. |An attacker first has to know what you're called, and then your password. And you lose nothing, because you have sudo.", "No password = nothing to guess"))
L.scene("app2", "Real application 2: who did it?", dict(type="stage", acc="violet", items=[
    row("14:02 asha : COMMAND=/usr/bin/apt upgrade", 3.1, "0.1", "steel", w=14, h=0.46), row("14:07 ravi : COMMAND=/usr/bin/systemctl stop shop", 2.0, "0.2", "red", w=14, h=0.46, hot=["0.2"]), row("14:09 guest : user NOT in sudoers", 0.9, "0.3", "amber", w=14, h=0.46), T("su to root:  only  \"root did it\"", 0, -0.6, "1.0", 0.55, "soft"), T("sudo:  who, when, what", 0, -1.7, "1.0", 0.65, "green", d=16)]),
  "Application two. At seven minutes past two, the shop stops. What happened? Sudo has written everything down. |Asha has installed updates. |And here, Ravi has stopped the shop. Perhaps by mistake. |And somebody who isn't on the list has tried something. That's interesting for a defender.",
  ("|With one shared password of root, you'd only see that root did it. With sudo, every line has a name. In companies, these lines are sent to another machine at once, because whoever is root here could also delete the log here.", "Every command has a name"))
L.scene("app3", "Real application 3: a small rule that was too big", dict(type="stage", acc="red", items=[
    row("anna ALL=(root) /usr/bin/vim /etc/shop.conf", 3.2, "0", "amber", w=14, h=0.5), T("only this one file?", 0, 2.1, "0", 0.55, "soft", d=12), B("vim", -4.6, 0.6, "0.1", (4.0, 1.4, 0.9), "blue", mono=True, sub="runs as root"), go(-2.4, 0.6, 0.6, "0.2", "red"), B("open any file, start a shell", 4.8, 0.6, "0.2", (7.6, 1.4, 0.9), "red", h=0.5, hot=["0.2"]), row("anna ALL=(root) sudoedit /etc/shop.conf", -1.4, "1.0", "green", w=13, h=0.5, hot=["1.0"])]),
  "Application three. Anna should change one file, so somebody writes this rule. It looks strict. But think. |The editor runs as root. |And in an editor, you can open other files, or start a shell. So this small rule gives Anna the whole machine.",
  ("There's a right tool for that. |With sudo edit, Anna gets a copy, and edits it as a normal user. Only at the end, sudo puts it back. When you check a server, with permission, read every line of this list, and ask, what else can this program do?", "Ask: what else can this program do?"))

L.doubts(
  ("\"asha is not in the sudoers file\"", [T("This incident will be reported.", 0, 2.8, "0", 0.6, "red", mono=True), T("reported = written into the log", 0, 1.6, "0.1", 0.55, "soft"), B("$ sudo usermod -aG sudo asha", 0, 0.0, "0.2", (11.4, 1.3, 0.9), "green", mono=True), T("by somebody who may. then log in again", 0, -1.2, "0.2", 0.45, "soft", d=14)], "red",
    ("It says, this incident will be reported. Are the police coming? |No. It's only written into the log. |Somebody with rights has to put you into the group, and then you log in again.", "")),
  ("Should I work as root all day?", [B("mistake as asha", -4.6, 2.6, "0.1", (6.4, 1.5, 0.9), "green", sub="your files"), B("mistake as root", 4.6, 2.6, "0.2", (6.4, 1.5, 0.9), "red", sub="the whole machine", hot=["0.2"])], "amber",
    ("It's boring to type sudo all the time. Can't I just stay root? |If you make a mistake as Asha, you lose your own files at most. |As root, the whole machine. These four letters are a small moment to think.", "")),
  ("Does sudo make a command safe?", [T("sudo curl ... | sudo bash", 0, 2.8, "0", 0.65, "red", mono=True), T("sudo does not check what it does", 0, 1.3, "0.1", 0.6, "amber"), T("it only makes it stronger", 0, 0.2, "0.1", 0.6, "red", d=14)], "red",
    ("The website says, put sudo in front. Is it safe then? |No! Sudo doesn't check what a command does. It only makes it stronger. So read it first.", "")),
  ("I forgot sudo. Do I type it all again?", [lap([cmd("apt update", "0", p="$"), line("Permission denied", "0", d=12, color="red"), cmd("sudo !!", "0.1", p="$"), line("sudo apt update", "0.1", d=12, color="green", hl="0.1")], x=-3.0, s=1.2, fs=54), T("!! = the last line", 6.1, 2.2, "0.1", 0.45, "amber")], "green",
    ("I forgot sudo, and the line was long. |Sudo, and two exclamation marks. They mean, the last line again.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("sudo asks for a password. whose?", 0, 2.8, "0", 0.75, until="1.0"), T("your own", 0, 0.8, "0.1", 1.1, "green", until="1.0"),
    T("what may I do on this server?", 0, 2.8, "1", 0.75, until="2.0"), B("$ sudo -l", 0, 0.8, "1.1", (6.0, 1.5, 0.9), "green", mono=True, hot=["1.1"], until="2.0"),
    row("bob ALL=(root) /usr/bin/less /var/log/shop.log", 2.8, "2", "steel", w=14.4, h=0.5), T("is this rule strict?", 0, 1.6, "2", 0.55, "soft", d=10), T("no: less can start a shell", 0, 0.0, "2.1", 0.8, "red"), T("better: put bob into a group that may read it", 0, -1.3, "2.1", 0.5, "green", d=20)]),
  "Your turn. Question one. Whose password does sudo want? |Your own.",
  "Question two. You're on a new server. How do you see what you may do? |Sudo, minus L.",
  "Question three. Bob should only read a log. Is this rule strict? |No. Less can open other files, and start a shell, as root. For reading, a group is enough.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="root", color="red", at="0.1", lines=["number 0,", "never asked"]), dict(big="su", color="blue", at="0.2", lines=["become another,", "their password"]), dict(big="sudo", color="green", at="0.3", lines=["one command,", "your password"]), dict(big="log", color="violet", at="0.4", lines=["who, when,", "what"])]),
  "Let us put it together. |Root is the user that the kernel doesn't ask. |With S U, you become somebody else, with their password. |With sudo, you do one thing as root, with your own password. |And everything is written down, with your name.",
  "Now type sudo, minus L, on your own machine, and read every word of the answer. You know all of them now.")
L.scene("end", "", dict(type="end", next="SUID, SGID and the sticky bit"),
  "But wait. You're a normal user, and you can change your own password. For that, somebody has to write into the file shadow, and only root may do that. No sudo, no question. How can that be? That's the next video. See you there.")
L.save()
