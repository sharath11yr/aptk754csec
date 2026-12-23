"""Linux 23 - Users, groups and /etc/passwd: for Linux you are a number."""
from lesson import Lesson
L = Lesson(__file__, "lx23", "Users and groups", dict(
  title="Users, Groups and /etc/passwd: For Linux You Are a Number | Linux for Cyber Security 23",
  playlist="Linux for Cyber Security",
  description="""You are the only person who uses your computer. But the list of users has more than thirty names in it. Who are they? And why does your phone create a new Linux user for every app that you install?

In this lesson:
- For the kernel, you are a number: the UID
- /etc/passwd, column by column
- Three kinds of users: root, services, people
- Why a web server has its own user, and no login
- Groups: rights for a team
- useradd, usermod and the famous missing letter a
- Real applications: Android's sandbox, a group that is as strong as root, and a second user with the number zero
- Four common doubts, and three practice questions

Commands in this lesson: id, whoami, cat /etc/passwd, groups, sudo adduser, sudo usermod -aG

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["YOU ARE", "NUMBER 1000"], items=[dict(k="block", t="root = 0", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="you = 1000", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=["linux", "linux users", "etc passwd", "uid gid", "linux groups", "usermod", "android sandbox", "linux for beginners", "learn linux", "cyber security course"]))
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

L.scene("hook", "", dict(type="stage", acc="amber", items=[
    B("your computer", -5.4, 2.6, "0", (5.4, 1.5, 0.9), "blue", sub="only you use it"), *[B(t, -0.6 + (i % 4) * 2.55, 3.3 - (i // 4) * 1.05, "0.1", (2.35, 0.8, 0.6), "steel", mono=True, h=0.36, d=i * 3) for i, t in enumerate(["root", "daemon", "bin", "sys", "sync", "mail", "www-data", "backup", "list", "irc", "nobody", "sshd", "asha", "syslog", "tcpdump", "..."])], T("who are all these?", 0, -1.6, "0.2", 0.8, "amber")]),
  "This computer belongs to you. Nobody else uses it. But if you look into the list of its users, |there are thirty names, or more. |Who are all these people?",
  "They aren't people. And that's one of the best ideas in the security of Linux. Your phone uses it, too, for every single app.")
L.scene("title", "", dict(type="title", text="Users and groups", n=23, at="0.1"),
  "Lesson twenty three. |Users, groups, and the file E T C, passwd.")
L.scene("uid", "For the kernel, you are a number", dict(type="stage", acc="green", items=[
    lap([cmd("whoami", "0.1", p="$"), line("asha", "0.1", d=12, color="green"), cmd("id", "0.2", p="$"), line("uid=1000(asha) gid=1000(asha)", "0.2", d=12, color="amber", hl="0.2"), line("groups=1000(asha),27(sudo)", "0.2", d=18, color="blue")], x=-2.9, s=1.2, fs=52), T("asha", 6.0, 2.9, "1.0", 0.8, "green"), T("for people", 6.0, 2.1, "1.0", 0.42, "soft"), T("1000", 6.0, 0.9, "1.1", 1.1, "amber"), T("for the kernel", 6.0, 0.0, "1.1", 0.42, "soft")]),
  "Who am I? |Linux gives you your name. And with I D, |you get the truth behind it. U I D, one thousand. That's your user number.",
  ("|The name is only for people. |The kernel only knows the number. On the card of every file, there's no name of the owner, there's this number. Like the number on your student card. Two people can be called Asha, but the number is unique.", "UID = your number"))
F = [("asha", "name", "green"), ("x", "password: elsewhere", "red"), ("1000", "UID", "amber"), ("1000", "GID", "amber"), ("Asha", "comment", "steel"), ("/home/asha", "home", "blue"), ("/bin/bash", "shell", "violet")]
XP = [-7.3, -5.0, -3.1, -0.9, 1.2, 4.0, 7.2]
L.scene("file", "/etc/passwd: seven columns", dict(type="stage", acc="blue", items=[
    T("asha:x:1000:1000:Asha:/home/asha:/bin/bash", 0, 3.5, "0", 0.6, mono=True), *[B(t, XP[i], 1.8, a, (w, 1.0, 0.8), c, mono=True, h=0.4, hot=[a]) for i, ((t, u, c), a, w) in enumerate(zip(F, ["0.1", "0.2", "0.3", "0.3", "1.0", "1.1", "1.2"], [2.0, 1.5, 1.7, 1.7, 1.8, 3.0, 2.7]))], *[T(u, XP[i], 0.85 if i % 2 == 0 else 0.3, a, 0.36, c, d=8) for i, ((t, u, c), a) in enumerate(zip(F, ["0.1", "0.2", "0.3", "0.3", "1.0", "1.1", "1.2"]))], T("everybody may read it. it only maps names to numbers", 0, -1.4, "1.3", 0.48, "soft")]),
  "All users are in one file, E T C, passwd. One line, one user, seven columns. |First the name. |Then an X. A long time ago, the password was here. Today, it's in another place, the next lesson shows it. |Then the user number, and the number of the main group.",
  "|Then a comment, often the full name. |Then the home folder. |And at the end, the shell that starts when you log in. |Everybody may read this file. It has to be like this, because L S needs it to turn a number into a name.")
L.scene("three", "Three kinds of users", dict(type="stage", acc="violet", items=[
    B("0", -5.7, 2.5, "0.1", (4.8, 2.0, 1.0), "red", mono=True, sub="root: may do everything", hot=["0.1"], h=1.0), B("1 - 999", 0, 2.5, "0.2", (4.8, 2.0, 1.0), "amber", mono=True, sub="services", hot=["0.2"], h=0.85), B("1000 +", 5.7, 2.5, "0.3", (4.8, 2.0, 1.0), "green", mono=True, sub="people", hot=["0.3"], h=0.85), T("www-data : /usr/sbin/nologin", 0, 0.6, "1.0", 0.55, "amber", mono=True), T("a user that can never log in", 0, -0.3, "1.0", 0.48, "soft", d=12), T("a break-in ends in this room", 0, -1.8, "1.1", 0.65, "green")]),
  "Now we can answer the question from the beginning. There are three kinds. |Number zero is root. It may do everything. |The small numbers are for services, a web server, a printer, the mail. |And from one thousand on, on most systems, come the people.",
  ("Why does a web server need its own user? |It's called W W W data, and it has no shell. Nobody can log in with it. But the program runs under this number. |So if somebody breaks into the web server, they're only W W W data. They can't read your photos. Every service has its own room, with its own key.", "One service, one user, one small room"))
L.scene("groups", "Groups: rights for a team", dict(type="stage", acc="blue", items=[
    *[dict(k="person", pos=[-7.0 + i * 1.7, 1.2, 0], at="0", d=i * 6, color=c, s=0.85) for i, c in enumerate(["green", "blue", "violet"])], T("asha   ravi   meena", -5.3, 0.5, "0", 0.42, "soft"), B("group: team", -0.2, 2.4, "0.1", (5.0, 1.4, 0.9), "blue", sub="number 1200", hot=["0.1"]), W([[2.4, 2.4, 0], [3.2, 2.5, 0.1], [4.0, 2.4, 0]], "0.2", "amber"), B("project folder", 6.2, 2.4, "0.2", (4.2, 1.4, 0.9), "amber"), B("$ sudo usermod -aG team asha", 0, -0.8, "1.0", (12.6, 1.2, 0.9), "green", mono=True, hot=["1.0"]), T("a = add. without it: out of all other groups!", 0, -2.0, "1.1", 0.5, "red")]),
  "Three people work on the same project. Do you give the rights to each of them? No. |You make a group, and |the folder belongs to the group. A new person comes? Put them into the group, done.",
  ("|This is how. And please look at the small A. It means add. |If you forget it, Asha is only in this group, and thrown out of all the others, also out of sudo! Many administrators have locked themselves out with this one missing letter.", "usermod -aG : never without the a"))
L.scene("make", "Make a new user", dict(type="stage", acc="green", items=[
    B("$ sudo adduser ravi", -3.8, 3.0, "0", (8.6, 1.2, 0.9), "green", mono=True), *[B(t, 5.4, 3.3 - i * 1.15, a, (6.0, 0.95, 0.8), c, mono=m, h=0.42) for i, (t, a, c, m) in enumerate([("a line in /etc/passwd", "0.1", "blue", False), ("/home/ravi", "0.2", "amber", True), ("a password", "0.3", "red", False)])], T("new group? log out, and in again", -3.6, 1.2, "1.0", 0.45, "amber"), B("$ sudo passwd -l ravi", -3.8, -0.8, "1.1", (8.6, 1.2, 0.9), "red", mono=True, hot=["1.1"]), T("somebody leaves: lock first, then think", 4.8, -0.8, "1.1", 0.4, "red", d=12)]),
  "Do you want to make a new user? On Debian and Ubuntu, this friendly command does it. |It writes the line into the file, |makes the home folder, |and asks for a password.",
  "One hint. |If you put yourself into a new group, log out, and in again. The groups are only read at the login. |And if somebody leaves the team, lock the account first. Don't delete it at once. Perhaps you still need the files.")

L.scene("app1", "Real application 1: every app on your phone is a user", dict(type="stage", acc="green", items=[
    B("Android", -6.2, 3.1, "0", (4.0, 1.2, 0.9), "green", sub="Linux inside"), *[B(t, -1.6 + i * 3.9, 2.4, "0.1", (3.4, 1.8, 0.9), c, sub=u, d=i * 8, hot=["0.1"]) for i, (t, u, c) in enumerate([("chat", "UID 10112", "blue"), ("bank", "UID 10113", "amber"), ("game", "UID 10114", "violet")])], W([[6.2, 1.3, 0], [4.3, 0.6, 0.2], [2.5, 1.3, 0]], "0.2", "red"), T("game reads bank?   kernel: no", 2.4, 0.0, "0.2", 0.55, "red"), T("one phone, a hundred users", 0, -1.7, "1.0", 0.65, "green")]),
  "Application one is in your pocket. Under Android, there's a Linux kernel. And what happens when you install an app? |Android gives it a user number of its own. A chat, a bank, a game, for the kernel, they're three different users. |So the game can't read the files of the bank. The kernel says no, in the same way as with two people on one computer.",
  ("This is called the application sandbox, and it's in the official documents of Android. |An old idea for many people at one machine now protects one person from many programs.", "Every app = its own user"))
L.scene("app2", "Real application 2: a group as strong as root", dict(type="stage", acc="red", items=[
    B("$ sudo usermod -aG docker ravi", -2.4, 3.2, "0", (12.0, 1.2, 0.9), "steel", mono=True), T('"only so that it works without sudo"', -2.4, 2.1, "0", 0.45, "soft", d=14), B("ravi", -5.8, 0.6, "0.1", (3.4, 1.3, 0.9), "blue"), W([[-4.0, 0.6, 0], [-3.0, 0.8, 0.1], [-2.0, 0.6, 0]], "0.1", "amber"), B("docker", 0.2, 0.6, "0.1", (4.0, 1.3, 0.9), "amber", mono=True, sub="group"), W([[2.3, 0.6, 0], [3.2, 0.8, 0.1], [4.1, 0.6, 0]], "0.2", "red"), B("root", 6.2, 0.6, "0.2", (3.8, 1.3, 0.9), "red", mono=True, hot=["0.2"]), T('"grants root-level privileges"  -  Docker documentation', 0, -1.4, "1.0", 0.5, "red")]),
  "Application two. A tutorial says, put yourself into the group docker, then you don't need sudo any more. Many people do it. |What does it mean? Whoever is in this group can start containers, and a container can be started so that it |sees the whole disk, as root.",
  ("|The documentation of Docker says it openly. This group gives rights like root. So a defender doesn't only ask, who's in the group sudo? They look at docker, and other strong groups, too. On your own laptop, it's all right. On a server, think twice.", "Check the groups, not only the names"))
L.scene("app3", "Real application 3: a second zero", dict(type="stage", acc="violet", items=[
    row("root:x:0:0:root:/root:/bin/bash", 3.2, "0", "green", w=13, h=0.5), row("asha:x:1000:1000:...:/bin/bash", 2.1, "0", "steel", w=13, h=0.5, d=6), row("backup2:x:0:0::/:/bin/bash", 1.0, "0.1", "red", w=13, h=0.5, hot=["0.1"]), T("another name, the same number: root!", 0, 0.0, "0.2", 0.55, "red"), B("$ awk -F: '$3 == 0' /etc/passwd", 0, -1.3, "1.0", (12.6, 1.2, 0.9), "blue", mono=True, hot=["1.0"]), T("only one line may come out", 0, -2.4, "1.0", 0.42, "green", d=12)]),
  "Application three, for defenders. After a break-in, an attacker wants to come back. One old trick is a new line in this file. |A harmless name, backup two. But look at the third column. |Zero! For the kernel, this is root. The name doesn't matter.",
  ("You know the tool for that already. |Awk shows all lines where column three is zero. On a healthy system, only root comes out. Security checklists ask exactly this question. Run it on your own machine now.", "UID 0 = root, whatever the name says"))

L.doubts(
  ("Why is the file called passwd without passwords?", [T("1970s: the password was in here", 0, 2.8, "0.1", 0.6, "soft"), T("everybody could read it", 0, 1.6, "0.1", 0.6, "red", d=12), T("today: /etc/shadow", 0, 0.2, "0.2", 0.8, "green", mono=True)], "amber",
    ("Why is the file called passwd, if there are no passwords in it? |A long time ago, they were here, scrambled. But everybody can read this file. |So they moved to a hidden file. The name stayed.", "")),
  ("su or sudo?", [B("su", -4.6, 2.6, "0.1", (5.4, 1.6, 0.9), "blue", mono=True, sub="become another user"), B("sudo", 4.6, 2.6, "0.2", (5.4, 1.6, 0.9), "green", mono=True, sub="one command, with a record", hot=["0.2"]), T("lesson 28", 0, 0.6, "0.2", 0.5, "soft", d=14)], "blue",
    ("What's the difference between S U and sudo? |S U makes you another user, until you leave. |Sudo is for one command, and it's written into a log. We'll have a whole lesson about it.", "")),
  ("A file belongs to a number. Why?", [row("-rw-r--r-- 1 1003 1003  old.txt", 2.8, "0", "amber", w=12, h=0.5), T("the user was deleted", 0, 1.4, "0.1", 0.6, "red"), T("the number is still on the card", 0, 0.4, "0.1", 0.5, "soft", d=12), T("the next new user could get this number!", 0, -1.0, "0.2", 0.5, "amber")], "amber",
    ("L S shows a number instead of a name. Why? |The user was deleted, but the file is still there, with the number on its card. |Be careful. A new user could get the same number, and then these files belong to them.", "")),
  ("Can I rename root?", [B("root", -4.4, 2.4, "0", (4.0, 1.4, 0.9), "red", mono=True, sub="0"), B("boss", 0.6, 2.4, "0.1", (4.0, 1.4, 0.9), "red", mono=True, sub="0"), T("the same power", 0, 0.9, "0.1", 0.6, "red", d=10), T("better: no login as root at all", 0, -0.5, "0.2", 0.6, "green")], "red",
    ("Can I give root another name? You could, |but the power is in the number zero, not in the name. And some scripts would break. |It's better to forbid the login as root, and to work with sudo.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    row("git:x:998:998::/home/git:/usr/sbin/nologin", 2.8, "0", "steel", w=15, h=0.5, until="1.0"), T("a person, or a service?", 0, 1.5, "0", 0.6, "soft", until="1.0", d=10), T("a service", 0, 0.0, "0.1", 0.95, "amber", until="1.0"),
    B("$ sudo usermod -G docker asha", 0, 2.8, "1", (12.0, 1.3, 0.9), "red", mono=True, until="2.0"), T("the a is missing", 0, 0.8, "1.1", 0.9, "red", until="2.0"),
    T("which users can log in with bash?", 0, 2.8, "2", 0.7), B('$ grep "bash$" /etc/passwd', 0, 0.8, "2.1", (11.4, 1.5, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. Is this a person, or a service? |A service. A small number, and no login.",
  "Question two. What's wrong here? |The A is missing. Asha would be thrown out of all other groups, out of sudo, too.",
  "Question three. Which users have bash as their shell? |Grep, bash, and the dollar for the end of the line.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="UID", color="amber", at="0.1", lines=["the kernel knows", "only numbers"]), dict(big="0", color="red", at="0.2", lines=["is root,", "under any name"]), dict(big="services", color="violet", at="0.3", lines=["own user,", "no login"]), dict(big="-aG", color="green", at="0.4", lines=["add to a group,", "keep the others"])]),
  "Let us put it together. |For the kernel, you are a number. |Zero is root, whatever the name says. |Every service has its own user, so that a break-in stays small. |And you add somebody to a group with A G, never without the A.",
  "Now read your own file, line by line. Do you know what every user is for? Ask the internet about the ones that you don't know.")
L.scene("end", "", dict(type="end", next="Passwords and /etc/shadow"),
  "In the second column, there was only an X. So where's the password? Linux never stores it. But how can it know that yours is right? That's the next video. See you there.")
L.save()
