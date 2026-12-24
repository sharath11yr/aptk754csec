"""Linux 06 - The Linux folder tree: one root, every folder has one job, and why a defender needs to know them."""
from lesson import Lesson
L = Lesson(__file__, "lx06", "The Linux folder tree", dict(
  title="The Linux Folder Tree: Why Everything Starts from / | Linux for Cyber Security 06",
  playlist="Linux for Cyber Security",
  description="""Where is the C drive in Linux? There is none. There is only one slash, and everything grows from it. In this lesson you don't memorize folders. You learn one question for each of them, and then you can guess where a file must be.

In this lesson:
- One tree instead of C, D and E
- How to read a path like an address
- /home, /root, /usr, /etc, /var, /tmp, /boot, /dev and /proc, each with one simple question
- What really happens when you plug in a USB stick
- Real applications: what a factory reset deletes on your phone, how a log file stops a website, and where defenders look first
- Four common doubts, and three practice questions

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHERE IS", "THE C DRIVE?"], items=[dict(k="block", t="/", pos=[0, 0.3, 0], size=[2.6, 1.9, 0.9], color="amber", at="0", h=1.5)] + [dict(k="wire", pts=[[0, -0.6, 0], [x * 0.6, -1.0, 0.1], [x, -1.6, 0]], at="0", color="amber", r=0.07) for x in (-5.7, -1.9, 1.9, 5.7)] + [dict(k="block", t=t, pos=[x, -2.3, 0], size=[3.3, 1.35, 0.7], color=c, at="0", mono=True) for t, x, c in [("/home", -5.7, "blue"), ("/etc", -1.9, "green"), ("/var", 1.9, "violet"), ("/tmp", 5.7, "red")]]),
  tags=["linux", "linux file system", "linux directory structure", "root directory", "linux folders", "etc var usr tmp", "linux for beginners", "learn linux", "filesystem hierarchy standard", "cyber security course"]))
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

F = [("/home", "blue"), ("/root", "red"), ("/usr", "green"), ("/etc", "amber"), ("/var", "violet"), ("/tmp", "red"), ("/boot", "steel"), ("/dev", "blue"), ("/proc", "green")]
X = [-7.76 + i * 1.94 for i in range(9)]
def tree(on, y=2.7):  # the whole tree stays above every scene, the folder we talk about is lit
    return [B("/", 0, y + 1.25, "0", (1.5, 0.75, 0.5), "amber", hold=9999), *[W([[0, y + 0.85, 0], [x * 0.6, y + 0.65, 0.05], [x, y + 0.42, 0]], "0", "steel", r=0.028) for x in X],
            *[B(t, x, y, "0", (1.8, 0.8, 0.45), c if t in on else "steel", mono=True, hold=9999, hot=[on[t]] if t in on else []) for (t, c), x in zip(F, X)]]
L.scene("hook", "", dict(type="stage", acc="amber", items=[
    *[B(t, x, 1.3, "0", (3.4, 2.4, 1.4), "blue", sub=u, until="1.0") for t, x, u in [("C:", -5, "Windows"), ("D:", 0, "data"), ("E:", 5, "USB stick")]], B("/", 0, 1.3, "1.0", (3.4, 2.4, 1.4), "amber", h=1.7, hot=["1.0"]), T("only one", 0, -0.7, "1.1", 0.9, "amber")]),
  "In Windows you have a C drive, perhaps a D drive, and when you plug in a stick, an E drive appears. Now you open Linux, and you look for the C drive.",
  "It's not there. There's only one single slash. |Where are all the drives? Where's my stick? And why does nobody get lost here? After this video, you'll look at a file, and know where it must live.")
L.scene("title", "", dict(type="title", text="The Linux Folder Tree", n=6, at="0.1", size=0.94),
  "Lesson six. |The folder tree of Linux.")
L.scene("tree", "One tree, one root", dict(type="stage", acc="amber", items=[
    B("/", 0, 3.3, "0", (2.4, 1.4, 0.9), "amber", h=1.1, hot=["0.1"]), T("the root", 2.7, 3.3, "0.1", 0.65, "amber"), T("a tree that stands on its head", 0, 0.9, "0", 0.85, "white", until="0.2"), *[W([[0, 2.6, 0], [x * 0.6, 2.1, 0.1], [x, 1.55, 0]], "0.2", "amber", d=i * 5) for i, x in enumerate([-5.6, 0, 5.6])], *[B(t, x, 0.95, "0.2", (3.6, 1.1, 0.7), c, mono=True, d=i * 5) for i, (t, x, c) in enumerate([("/home", -5.6, "blue"), ("/etc", 0, "green"), ("/var", 5.6, "violet")])],
    W([[-5.6, 0.4, 0], [-5.6, 0, 0.1], [-5.6, -0.4, 0]], "1.1", "blue"), B("asha", -5.6, -0.9, "1.1", (3.6, 1.0, 0.7), "blue", mono=True, hot=["1.1"]), W([[-3.8, -0.9, 0], [-2.8, -0.9, 0.1], [-1.9, -0.9, 0]], "1.2", "blue"), B("todo.txt", 0, -0.9, "1.2", (3.6, 1.0, 0.7), "steel", mono=True, hot=["1.2"]), T("/home/asha/todo.txt", 0, -2.35, "1.3", 0.72, "white", mono=True)]),
  "Think of a tree. But it stands on its head. At the top is |the root. We write it as one slash. |All branches grow from it, and every file in the whole system hangs somewhere on this one tree.",
  ("So every file has a full address. Start at the root. Go into home. Then into |the folder of Asha. There is |the file. Written in one line, |slash home, slash asha, slash, to do dot text. You read it like a street and a house number, from the big to the small.", "A path = the address of a file"))
L.scene("usb", "Then where is my USB stick?", dict(type="stage", acc="blue", items=[
    B("/", -4.4, 3.2, "0", (2.0, 1.1, 0.8), "amber", h=0.9), W([[-4.4, 2.6, 0], [-4.4, 2.3, 0.1], [-4.4, 2.0, 0]], "0", "amber"), B("/media/asha", -4.4, 1.4, "0", (5.2, 1.1, 0.7), "steel", mono=True, hot=["0.3"]), T("empty branch", -4.4, 0.3, "0.1", 0.55, "soft", until="0.3"),
    B("USB stick", 5.6, -1.4, "0.2", (4.4, 1.3, 0.8), "green", sub="photos", to=None, until="0.3"), W([[-4.4, 0.8, 0], [-4.4, 0.0, 0.1], [-4.4, -0.7, 0]], "0.3", "green"), B("USB stick", -4.4, -1.4, "0.3", (4.4, 1.3, 0.8), "green", sub="photos", hot=["0.3"]), T("mount = hang it on the tree", 3.6, 1.4, "1.1", 0.62, "amber"), T("umount = take it off", 3.6, 0.2, "1.2", 0.62, "soft")]),
  "And if there's only one tree, where is my stick? Look. The tree has |an empty branch, for guests. You plug in |the stick. And Linux |hangs it on this branch. Now your photos are simply one more folder.",
  ("This is called |to mount. And before you pull it out, you take it off the tree, |unmount. In Windows, every disk is its own house. In Linux, there's one house, and a disk becomes a new room in it.", "A disk is not a letter. It becomes a folder."))

L.scene("home", "Question 1: whose is it?", dict(type="stage", acc="blue", items=[*tree({"/home": "0.1", "/root": "1.1"}),
    B("asha", -5.6, 0.2, "0.2", (3.4, 1.2, 0.8), "blue", mono=True, sub="photos, notes"), B("ravi", -1.6, 0.2, "0.2", (3.4, 1.2, 0.8), "blue", d=8, mono=True, sub="music"), T("~ = your own home", -3.6, -1.4, "0.3", 0.62, "amber"), dict(k="person", pos=[4.0, -0.2, 0], color="red", at="1.1", s=1.05), dict(k="lock", pos=[6.8, 0.0, 0], at="1.2", s=1.1, color="amber"), T("the home of root", 5.4, -2.0, "1.1", 0.6, "red")]),
  "Now the folders. You don't have to learn them by heart. For each one, there's a simple question. Whose is it? Everything that belongs to people is in |home. |Each user has one room. And the wave from the prompt, |is a short name for your own room.",
  "Only one person lives somewhere else. |Root, the boss, has his own room, directly under the slash. |And nobody else may look in.")
L.scene("usr", "Question 2: where are the programs?", dict(type="stage", acc="green", items=[*tree({"/usr": "0.1", "/etc": "1.1"}),
    B("/usr/bin", -5.0, 0.3, "0.2", (4.4, 1.3, 0.8), "green", mono=True, sub="programs", hot=["0.2"]), *[G(t, -7.0 + i * 1.75, -1.3, "0.3", "green", s=0.75, d=i * 5, mono=True) for i, t in enumerate(["ls", "cat", "bash"])], B("/etc/ssh/sshd_config", 4.2, 0.3, "1.2", (7.6, 1.3, 0.8), "amber", mono=True, sub="settings of the login service", hot=["1.2"]), T("only text: you can read it", 4.2, -1.3, "1.3", 0.6, "amber")]),
  "Where are the programs? In |U S R. The most important room in it is |U S R, bin. L S, cat, and the shell itself, |they are all files in this folder. In lesson two, Linux searched exactly here.",
  ("And how do the programs know what they should do? For that, there is |E T C. Here are the settings of the whole system. |This file, for example, says who may log in from far away. |And they're all simple text. No secret format. You can open them, and read them.", "/usr/bin = programs.  /etc = their settings"))
L.scene("var", "Question 3: what grows, and what is thrown away?", dict(type="stage", acc="violet", items=[*tree({"/var": "0.1", "/tmp": "1.1"}),
    *[dict(k="block", t="", pos=[-6.4 + i * 1.15, -1.7 + (0.35 + i * 0.28), 0], size=[0.95, 0.7 + i * 0.56, 0.8], color="violet", at="0.2", d=i * 9, fill="#6a55b8") for i in range(5)], T("/var/log", -4.2, 1.6, "0.2", 0.62, "violet", mono=True), T("every login, every error", -4.1, -2.35, "0.3", 0.52, "soft"),
    B("temporary file", 4.8, 0.4, "1.2", (4.8, 1.2, 0.8), "red", hot=["1.2"], until="1.3"), T("after a restart: usually empty", 4.8, 0.4, "1.3", 0.55, "red"), T("everybody may write here", 4.8, -1.3, "1.2", 0.55, "soft")]),
  "What grows while the system is running? That goes into |var. It means, variable. The most famous room is |var log, the diary of the system. |Every login, every error is written there. For us in security, this is the most interesting folder of all.",
  "And what's only needed for a short time? |T M P. |Every program and every user may write something here. |But don't leave your homework in it. After a restart, it's usually gone.")
L.scene("dev", "Question 4: what is not a normal file at all?", dict(type="stage", acc="green", items=[*tree({"/boot": "0.1", "/dev": "0.2", "/proc": "1.1"}),
    B("vmlinuz", -5.8, 0.3, "0.1", (3.8, 1.2, 0.8), "steel", mono=True, sub="the kernel, lesson 5"), B("/dev/sda", -1.2, 0.3, "0.2", (3.8, 1.2, 0.8), "blue", mono=True, sub="your disk", hot=["0.2"]), lap([cmd("cat /proc/uptime", "1.2"), line("4312.55  16802.10", "1.3", color="green", hl="1.3")], at="1", x=4.3, y=-2.35, s=0.84, title="example", fs=62), T("asked now, answered now", -3.4, -1.7, "1.3", 0.58, "green")]),
  "Now the strange ones. In |boot is the kernel, you know it from the last lesson. In |dev are the devices. Your disk, your keyboard, each one looks like a file.",
  ("And the strangest is |proc. These files are on no disk at all. |You read one, and in this moment the kernel writes the answer. |How long is this machine running? Four thousand seconds. It's like a window into the kernel.", "In Linux, almost everything looks like a file"))

L.scene("app1", "Real application 1: what does a factory reset delete?", dict(type="stage", acc="blue", items=[
    dict(k="phone", pos=[-6.2, 0.6, 0], rot=[0, 0.25, 0], s=1.15, at="0"), B("/system", 0.8, 2.4, "0.1", (5.6, 1.5, 0.9), "steel", mono=True, sub="Android itself, read only", hot=["0.1"]), B("/data", 0.8, 0.2, "0.2", (5.6, 1.5, 0.9), "blue", mono=True, sub="your apps, chats, photos", hot=["0.2"], until="1.1"), B("/data", 0.8, 0.2, "1.1", (5.6, 1.5, 0.9), "red", mono=True, sub="empty", hot=["1.1"]), T("stays", 5.6, 2.4, "1.2", 0.75, "green"), T("deleted", 5.8, 0.2, "1.1", 0.75, "red")]),
  "Is this order good for anything in real life? Application one is in your pocket. Android has a tree too, with its own names. In |system is Android itself. Nobody writes there in daily life. In |data are your apps, your chats, your photos.",
  ("Now you sell the phone, and choose factory reset. What happens? |Data is made empty. |System stays. That's why the phone is like new after a few minutes, and nobody has to install Android again. It works only because the two things never live in the same room.", "Separate the system from your data"))
L.scene("app2", "Real application 2: the diary that stopped a website", dict(type="stage", acc="violet", items=[
    dict(k="rack", pos=[-6.4, 0.5, 0], rot=[0, 0.2, 0], s=1.0, at="0"), B("", 1.6, 1.9, "0", (9.0, 1.7, 0.8), "steel", until="1.1"), *[dict(k="block", t="", pos=[-2.3 + i * 0.87, 1.9, 0.35], size=[0.8, 1.3, 0.5], color="violet", at="0.1", d=i * 7, until="1.1", fill="#6a55b8" if i < 7 else "#c2424d") for i in range(10)], T("/var/log", 1.6, 3.5, "0.1", 0.65, "violet", mono=True, until="1.1"), T("disk full: website stops", 1.6, 0.2, "0.2", 0.72, "red", until="1.1"),
    B("the website", -0.9, 1.9, "1.1", (4.9, 1.7, 0.8), "green"), dict(k="block", t="", pos=[1.95, 1.9, 0], size=[0.2, 2.6, 1.6], color="amber", glass=True, at="1.1", hot=["1.1"]), B("/var/log", 4.8, 1.9, "1.1", (4.9, 1.7, 0.8), "violet", mono=True, sub="own room, own limit"), T("full diary, but the website lives", 1.6, 0.0, "1.2", 0.62, "green")]),
  "Application two, a typical fault on servers. A program has an error, and writes one line about it. Again, and again, thousands of times. |The diary grows and grows, until |the disk is full. And now the website can't save anything, and stops. Not because of the error. Because of the diary.",
  ("Experienced people know this. So they give the diary |its own part of the disk, with a wall. If it's full, only the diary is full, |and the website goes on. The well known security rules for servers recommend exactly that.", "What can grow gets its own room"))
L.scene("app3", "Real application 3: where a defender looks first", dict(type="stage", acc="red", items=[*tree({"/tmp": "0.1", "/usr": "0.2"}),
    B("/usr/bin/...", -4.8, 0.2, "0.2", (5.0, 1.3, 0.8), "green", mono=True, sub="only root may write", hot=["0.2"]), B("/tmp/update", 4.0, 0.2, "0.3", (5.0, 1.3, 0.8), "red", mono=True, sub="a program? here?", hot=["0.3", "1.1"]), G("ALARM", 4.0, -1.4, "1.1", "red", s=1.1), T("noexec: starting is forbidden", -3.6, -1.9, "1.2", 0.58, "green")]),
  "Application three. A stranger got into a server, but only as a small user. Where can he put his file? Not where the programs are. |He isn't allowed to write there. But in |T M P, everybody may write. So that's |where such files very often lie.",
  ("Now you think like a defender. Normal programs live in U S R, bin. A program that starts from T M P is strange. |So security tools raise an alarm. And you can even tell Linux, |in this folder, nothing may be started. You see, only because everything has its place, we notice what's in the wrong place.", "Know the normal place, and you see the strange one"))

L.doubts(
  ("Is / the same as /root?", [B("/", -4.6, 1.6, "0.1", (3.6, 2.2, 1.0), "amber", h=1.5, hot=["0.1"]), T("the beginning of everything", -4.6, -0.2, "0.1", 0.52, "amber"), B("/root", 4.6, 1.6, "0.2", (3.6, 2.2, 1.0), "red", mono=True, hot=["0.2"]), T("the home of the user root", 4.6, -0.2, "0.2", 0.52, "red"), T("one word, two meanings", 0, 3.7, "0", 0.62, "soft")], "amber",
    ("Is the root the same as the folder root? It's confusing, yes. |The slash alone is the beginning of the whole tree. |Slash root is only one folder in it, the home of the user root. One word, two meanings.", "")),
  ("There is also /bin. Why?", [B("/bin", -5.0, 1.6, "0", (3.8, 1.5, 0.8), "steel", mono=True), W([[-3.0, 1.6, 0], [0, 2.4, 0.3], [2.6, 1.6, 0]], "0.2", "amber"), B("/usr/bin", 5.0, 1.6, "0", (4.6, 1.5, 0.8), "green", mono=True, hot=["0.2"]), T("long ago: two folders", 0, 3.6, "0.1", 0.55, "soft"), T("today: only a sign that points there", 0, -0.4, "0.2", 0.6, "amber")], "green",
    ("On my system there's also slash bin. Which one is right? |Long ago, these were two different folders. |Today, on most systems, slash bin is only a signpost that points to U S R, bin. You get to the same place. Such signposts are called links, and we build our own in lesson fourteen.", "")),
  ("May I delete something in /etc or /usr?", [B("/etc", -4.6, 1.8, "0", (4.0, 1.5, 0.8), "amber", mono=True), B("/usr", 0, 1.8, "0", (4.0, 1.5, 0.8), "green", mono=True), B("/home/you", 4.8, 1.8, "0.2", (4.4, 1.5, 0.8), "blue", mono=True, hot=["0.2"]), dict(k="lock", pos=[-2.3, -0.4, 0], s=1.1, at="0.1", color="red"), T("only with a plan", -2.3, -2.0, "0.1", 0.55, "red"), T("here you are free", 4.8, 0.3, "0.2", 0.6, "green")], "red",
    ("May I delete something in E T C, or in U S R, to make space? |Please not. These folders belong to the system, and one missing file can stop the start. |In your home, you're free. There you can't break the system. And if you want to try more, you have your snapshot.", "")),
  ("Is a hard disk in /dev really a file?", [B("/dev/sda", -4.8, 1.8, "0", (4.4, 1.5, 0.8), "blue", mono=True, hot=["0.1"]), W([[-2.5, 1.8, 0], [-0.8, 1.8, 0.2], [0.8, 1.8, 0]], "0.1", "amber"), B("driver", 2.2, 1.8, "0.1", (2.6, 1.5, 0.8), "amber"), dict(k="disk", pos=[6.4, 1.6, 0], s=1.3, at="0.2", hot=["0.2"]), T("a door with a file name", 0, -0.4, "0.2", 0.7, "green")], "blue",
    ("Is the disk in dev really a file? No. It only looks like one. |If a program opens it, the kernel sends the request to the driver, and |the driver talks to the real device. It's a door that looks like a file. So programs need only one skill, open, read, write.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    B("who logged in last night?", 0, 2.8, "0", (9.4, 1.3, 0.8), "steel", until="1.0"), B("/var/log", 0, 0.6, "0.1", (5.4, 1.5, 0.8), "violet", mono=True, sub="the diary", until="1.0", hot=["0.1"]),
    B("settings of the web server?", 0, 2.8, "1", (9.4, 1.3, 0.8), "steel", until="2.0"), B("/etc", 0, 0.6, "1.1", (5.4, 1.5, 0.8), "amber", mono=True, sub="settings, as text", until="2.0", hot=["1.1"]),
    B("/home/asha/projects/web/index.html", 0, 2.6, "2", (15.0, 1.4, 0.8), "blue", mono=True), *[G(t, x, 0.8, "2.1", c, s=1.0, d=i * 9) for i, (t, x, c) in enumerate([("whose? asha", -5.0, "blue"), ("folder: web", 0.2, "green"), ("file: index.html", 5.6, "amber")])]]),
  "Your turn. Question one. You want to know who logged in last night. In which folder do you look? |Something that's written again and again. So, var, and in it, log.",
  "Question two. Somebody asks you to change a setting of the web server. Where is it? |In E T C. Settings always live there.",
  "Question three. Read this address. Who owns it, in which folder is it, and what's the file? |It belongs to Asha, the folder is web, and the file is index dot H T M L.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="/", color="amber", at="0.1", lines=["one tree,", "no drive letters"]), dict(big="/home", size=0.62, color="blue", at="0.2", lines=["people"]), dict(big="/usr /etc", size=0.42, color="green", at="0.3", lines=["programs and", "their settings"]), dict(big="/var /tmp", size=0.42, color="violet", at="0.4", lines=["what grows, and", "what is thrown away"])]),
  "Let us put it together. |One tree, no drive letters. |In home live the people. |In U S R the programs, and in E T C their settings. |In var is what grows, and in T M P what's thrown away.",
  "Now open your virtual machine. Type, L S, space, slash. And ask every folder its question.")
L.scene("end", "", dict(type="end", next="pwd and cd: how the shell knows where you are"),
  "You know the map now. But on this map, where are you standing? The shell always remembers one place, and every command uses it, without telling you. That's the next video. See you there.")
L.save()
