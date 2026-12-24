"""Linux 30 - What is a process? ps and top."""
from lesson import Lesson
L = Lesson(__file__, "lx30", "What is a process?", dict(
  title="What Is a Process? ps and top Explained | Linux for Cyber Security 30",
  playlist="Linux for Cyber Security",
  description="""Your computer has four cores. But right now, more than a hundred programs are running on it. How can that be? In this lesson you see what it means that a program runs, and how to find the one that makes your computer slow, or that should not be there at all.

In this lesson:
- A program is a recipe, a process is somebody cooking
- What the kernel keeps for every process: number, parent, user, memory
- How four cores do the work of a hundred programs
- Sleeping, running, zombie: the state letters
- ps, top, and the load numbers
- /proc: the kernel shows you everything as files
- Real applications: a crypto miner with a nearly right name, a password that everybody could see, and a program whose file is gone
- Four common doubts, and three practice questions

Commands in this lesson: ps aux, ps -ef --forest, pgrep, top, htop, uptime, ls -l /proc/PID/exe

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["100 PROGRAMS", "4 CORES ?"], items=[dict(k="block", t="ps aux", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="blue", at="0", mono=True), dict(k="block", t="top", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'linux process', 'ps aux', 'top command', 'load average', 'zombie process', 'crypto miner linux', 'linux for beginners', 'learn linux', 'cyber security course']))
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


L.scene("hook", "", dict(type="stage", acc="blue", items=[
    dict(k="cpu", pos=[-6.2, 1.8, 0], at="0", s=1.2), T("4 cores", -6.2, -0.2, "0", 0.6, "blue"), *[B("", -2.0 + (i % 12) * 0.78, 3.4 - (i // 12) * 0.62, "0.1", (0.62, 0.42, 0.5), ["blue", "green", "violet", "amber"][i % 4], d=i // 3) for i in range(96)], T("158 processes", 2.3, -2.0, "0.1", 0.8, "green")]),
  "This is the test machine on which I try everything for you. It has four cores, so it can do four things at the same time. |But at this moment, one hundred and fifty eight processes live on it. How can that be?",
  "And if your own computer is suddenly slow and hot, which one of them is it? And is it one that you know?")
L.scene("title", "", dict(type="title", text="What is a process?", n=30, at="0.1"),
  "Lesson thirty. |What is a process? P S, and top.")
L.scene("recipe", "A recipe, and somebody who cooks", dict(type="stage", acc="amber", items=[
    B("/usr/bin/nano", -5.4, 2.8, "0.1", (6.0, 1.5, 0.9), "steel", mono=True, sub="a file on the disk: the recipe"), W([[-2.2, 2.9, 0], [0.4, 3.4, 0.1], [2.4, 3.2, 0]], "0.2", "green"), W([[-2.2, 2.6, 0], [0.4, 1.4, 0.1], [2.4, 1.2, 0]], "1.0", "green"), B("process 4120", 5.2, 3.2, "0.2", (5.2, 1.4, 0.9), "green", sub="asha writes a letter"), B("process 4388", 5.2, 1.2, "1.0", (5.2, 1.4, 0.9), "violet", sub="ravi changes a list"), T("one program, many processes", 0, -0.8, "1.1", 0.65, "amber")]),
  "Let us begin with two words. |A program is a file on the disk. It's like a recipe in a book. It does nothing. |When you start it, the kernel loads it into the memory, and somebody begins to cook. That's a process.",
  ("|And two people can cook the same recipe at the same time, in two kitchens. Asha and Ravi both use nano. |One program, but two processes, and each one has its own memory. The one can't look into the other one.", "Program = recipe.   Process = cooking"))
L.scene("card", "What the kernel knows about it", dict(type="stage", acc="green", items=[
    *[B(t, -4.4 + (i % 2) * 8.8, 3.1 - (i // 2) * 1.75, a, (7.6, 1.4, 0.9), c, sub=u, hot=[a], h=0.55, mono=m) for i, (t, u, a, c, m) in enumerate([("PID 4120", "its number", "0.1", "green", True), ("PPID 2210", "the parent that started it", "0.2", "blue", True), ("user 1000", "with whose rights it runs", "0.3", "amber", True), ("memory, open files", "what it holds in its hands", "1.0", "violet", False)])], T("PID 1  ->  sshd  ->  bash  ->  nano", 0, -0.9, "1.1", 0.65, "blue", mono=True), T("a family tree. everything comes from number 1", 0, -1.8, "1.1", 0.45, "soft", d=14)]),
  "For every process, the kernel keeps a card. |A number, the P I D. It's given out new at every start. |The number of the parent, that's the process that started it. |And the user. From there come all the rights that you know.",
  ("|And also, how much memory it uses, and which files it has open. |So there's a big family tree. Your shell started nano. The login started your shell. And at the very top, there's number one, which you met in the lesson about booting.", "Every process has a parent"))
L.scene("share", "How 4 cores do the work of 158", dict(type="stage", acc="blue", items=[
    B("core 1", -6.8, 2.6, "0", (3.0, 1.3, 0.9), "blue"), *[B(t, -3.6 + i * 1.95, 2.6, "0.1", (1.8, 1.0, 0.8), c, h=0.38, d=i * 7) for i, (t, c) in enumerate([("nano", "green"), ("web", "violet"), ("music", "amber"), ("nano", "green"), ("web", "violet"), ("music", "amber")])], T("some milliseconds each", 1.2, 1.4, "0.1", 0.5, "soft", d=30), B("S  sleeping: waits for a key, for the disk, for the net", 0, 0.0, "1.0", (14.0, 1.1, 0.9), "steel", h=0.46), B("R  running, or ready to run", 0, -1.4, "1.1", (14.0, 1.1, 0.9), "green", h=0.46, hot=["1.1"])]),
  "So how do four cores do all this? The kernel gives every process a core for a very short time. |Nano, a few milliseconds. The web server. The music. Then nano again. It's so fast that for you, everything runs at the same time.",
  ("And there's a second secret. |Nearly all of them sleep! Nano waits for your next key. A server waits for a visitor. In this time, they need no core at all. |Only a few really run. On my machine, it's often less than fifteen of one hundred and fifty eight.", "Most processes sleep"))
L.scene("ps", "ps: a photo", dict(type="stage", acc="violet", items=[
    lap([cmd("ps aux", "0", p="$"), line("USER   PID %CPU %MEM STAT COMMAND", "0", d=10, color="soft"), line("root     1  0.0  0.3 Ss   systemd", "0", d=14), line("asha  4120  0.0  0.1 S+   nano plan", "0.1", color="green", hl="0.1"), line("www    912 98.7  2.0 R    convert", "0.2", color="red", hl="0.2"), cmd("ps -ef --forest", "1.0", p="$")], x=-2.8, s=1.28, fs=46), T("who, number, how much", 6.3, 2.8, "0.1", 0.4, "green"), T("98 %: this one!", 6.3, 1.6, "0.2", 0.5, "red"), T("the family tree", 6.3, 0.0, "1.0", 0.45, "blue")]),
  "How do you see them? P S makes a photo of this moment. A, U, X means, of all users, with details. |Here's Asha with nano. Zero percent, sleeping. |And here's one that needs nearly a whole core. That's why the machine is hot.",
  ("|With forest, you see the family tree. For a defender, that's gold. If a web server suddenly has a shell as its child, somebody is probably sitting in your web server.", "ps = a photo"))
L.scene("top", "top: a film", dict(type="stage", acc="green", items=[
    lap([line("load average: 14.14, 14.25, 14.39", "0", color="red", hl="0.2"), line("", "0"), line(" PID USER  %CPU %MEM COMMAND", "0", color="soft"), line("2101 root  97.4  4.1 chrome", "0.1", color="amber"), line("2102 root  96.9  4.0 chrome", "0.1", color="amber"), line("  12 root   0.3  0.0 kworker", "0.1")], x=-2.8, s=1.28, fs=46), T("q = quit", 6.3, 3.0, "0.1", 0.5, "amber"), T("4 cores,", 6.3, 1.8, "0.2", 0.5, "red"), T("14 want one", 6.3, 1.1, "0.2", 0.5, "red"), T("1, 5, 15 minutes", 6.3, -0.2, "1.0", 0.42, "soft")]),
  "Top is the same, but as a film. |It's new every few seconds, and the hungry ones are at the top. With Q, you leave. |And at the very top, there's the load. This one is really from my machine. About fourteen processes want to work, but there are only four cores. So most of them stand in a line.",
  ("|The three numbers are the last one, five, and fifteen minutes. Fourteen, fourteen, fourteen. So it's been busy for a long time. In my case, that's right. It's drawing the pictures for this course. But on a server that should be bored at night, you'd ask, who's working here?", "Load bigger than the cores = a waiting line"))

L.scene("app1", "Real application 1: a miner with a nearly right name", dict(type="stage", acc="red", items=[
    row("kdevtmpfs", 3.2, "0.1", "green", x=-4.4, w=6.6, h=0.7), T("a part of the kernel", -4.4, 2.2, "0.1", 0.45, "green", d=10), row("kdevtmpfsi", 3.2, "0.2", "red", x=4.4, w=6.6, h=0.7, hot=["0.2"]), T("one letter more: a miner", 4.4, 2.2, "0.2", 0.45, "red", d=10), row("$ ls -l /proc/3317/exe", 0.6, "1.0", "steel", w=10.4, h=0.55), row("-> /tmp/kdevtmpfsi", -0.5, "1.1", "red", w=10.4, h=0.55, hot=["1.1"]), T("a kernel thread has no file on the disk", 0, -1.8, "1.2", 0.5, "amber")]),
  "Application one. A server is at one hundred percent. In top, you see a name that sounds important. |On every Linux, there's a K dev T M P F S, a part of the kernel. |But look closely. There's an I at the end! This name comes from the malware Kinsing. It uses other people's servers to make digital money.",
  ("How do you prove it? |Ask the kernel where the process comes from. |It comes from the folder T M P. |A real part of the kernel has no file on the disk at all. A name can lie. This link can't, as long as the kernel itself is healthy.", "Don't trust the name. Look at /proc/PID/exe"))
L.scene("app2", "Real application 2: a password that everybody could see", dict(type="stage", acc="amber", items=[
    B("backup --password=Sun99", -4.0, 3.0, "0", (8.6, 1.3, 0.9), "red", mono=True, h=0.48), B("ravi: ps aux", 5.0, 3.0, "0.1", (5.6, 1.3, 0.9), "blue", mono=True, h=0.5), row("root  5120  backup --password=Sun99", 1.2, "0.1", "red", w=13.6, h=0.55, hot=["0.1"]), T("command lines are public", 0, 0.0, "0.2", 0.65, "amber"), T("better: ask for it, or a file with 600", 0, -1.5, "1.0", 0.6, "green")]),
  "Application two. The administrator starts a backup, and writes the password into the line. The file with the script is locked, everything seems good. |But Ravi types P S, and there it is. |The command line of a process can normally be read by every user.",
  ("The documentation of MySQL warns about exactly this. Some programs try to hide it quickly, but there's always a moment. |So let the program ask you, or put the password into a file that only you can read. Never into the line.", "Never a password in a command line"))
L.scene("app3", "Real application 3: the program whose file is gone", dict(type="stage", acc="violet", items=[
    B("process 3317", -5.0, 2.9, "0", (6.0, 1.4, 0.9), "red", sub="still running"), B("its file", 4.6, 2.9, "0.1", (5.4, 1.4, 0.9), "steel", sub="deleted by the attacker"), row("/proc/3317/exe -> /tmp/x (deleted)", 1.0, "0.2", "amber", w=13.4, h=0.55, hot=["0.2"]), row("$ sudo cp /proc/3317/exe evidence", -0.4, "1.0", "green", w=13.4, h=0.55, hot=["1.0"]), T("don't stop it before you have copied it", 0, -1.7, "1.1", 0.5, "red")]),
  "Application three. Attackers often start a program, and |delete its file at once. Then there's nothing to find on the disk. But you know why it still runs! The name is gone, but the file lives as long as somebody holds it open. |And the kernel tells you so.",
  ("|So a defender can get it back, with a simple copy, out of the running process. I tried it with a small program, and the copy was the same, byte by byte. |But only as long as it runs. If you stop it first, the evidence is gone for ever.", "First copy, then stop"))

L.doubts(
  ("What is a zombie?", [B("Z", 0, 3.1, "0", (6.4, 1.7, 0.9), "violet", mono=True, sub="top: 1 zombie", h=0.9), T("it is already finished", 0, 1.6, "0.1", 0.6, "soft"), T("only its card is left, until the parent reads it", 0, 0.5, "0.1", 0.5, "soft", d=12), T("no core, no memory. many of them: a bug in the parent", 0, -0.8, "0.2", 0.48, "amber")], "violet",
    ("Top says, one zombie. Is that a virus? |No. This process is already finished, and only its card is left. The parent has to read how it ended. |One zombie does no harm. If there are thousands, the parent has a mistake.", "")),
  ("400 % CPU: how can that be?", [T("100 % = one core", 0, 2.8, "0.1", 0.75, "green"), T("4 cores = 400 %", 0, 1.5, "0.2", 0.75, "amber")], "green",
    ("A process uses four hundred percent. How can that be? |In top, one hundred percent is one core. |So with four cores, one process can reach four hundred.", "")),
  ("My memory is full! Is that bad?", [B("used", -4.8, 2.6, "0.1", (4.4, 1.5, 0.9), "blue"), B("cache", 0, 2.6, "0.1", (4.4, 1.5, 0.9), "green", sub="given back at once", hot=["0.1"]), B("free", 4.8, 2.6, "0.1", (4.4, 1.5, 0.9), "steel"), T("look at: available", 0, 0.6, "0.2", 0.7, "amber")], "blue",
    ("It says, only a little memory is free. Is that bad? |No. Linux uses the empty memory to remember files, and gives it back at once. |So don't look at free, look at available.", "")),
  ("Can I see the processes of other users?", [T("normally: yes", 0, 2.8, "0.1", 0.8, "amber"), T("their memory and files: no", 0, 1.5, "0.2", 0.6, "green"), T("servers can hide it: hidepid", 0, 0.2, "0.3", 0.5, "soft")], "amber",
    ("Can everybody see my processes? |Normally, yes, the names and the lines. |Not what's in the memory. |On a server for many people, the administrator can hide that, too.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("which process eats the most?", 0, 2.8, "0", 0.75, until="1.0"), T("top   or   ps aux --sort=-%cpu", 0, 0.8, "0.1", 0.75, "green", until="1.0", mono=True),
    T("2 cores,   load 2.0", 0, 2.8, "1", 0.8, until="2.0"), T("busy, but no waiting line", 0, 0.8, "1.1", 0.8, "green", until="2.0"),
    row("nginx -> sh -> curl", 2.8, "2", "red", w=9.0, h=0.65), T("what do you think?", 0, 1.6, "2", 0.55, "soft", d=10), T("a web server doesn't need a shell: look closer!", 0, 0.0, "2.1", 0.65, "red")]),
  "Your turn. Question one. Which process eats the most? |Top shows it at once, or P S, sorted.",
  "Question two. A machine with two cores has a load of two. Is it too much? |No. Every core has work, and nobody waits.",
  "Question three. In the family tree, a web server has started a shell, and the shell is loading something from the internet. |Normally, a web server doesn't do that. Look closer, now.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="process", color="green", at="0.1", lines=["a program", "that runs"]), dict(big="PID", color="blue", at="0.2", lines=["number, parent,", "user"]), dict(big="top", color="amber", at="0.3", lines=["who eats the", "cores now?"]), dict(big="/proc", color="red", at="0.4", lines=["names lie,", "exe doesn't"])]),
  "Let us put it together. |A process is a program that runs. |It has a number, a parent, and a user. |P S is a photo, top is a film. |And if a name looks strange, slash proc tells you where it really comes from.",
  "Now open top on your own machine, take three names that you don't know, and find out what they do.")
L.scene("end", "", dict(type="end", next="Signals: kill, Ctrl C, Ctrl Z"),
  "Now you can find the process that hangs, or that shouldn't be there. But how do you stop it? The command is called kill, but most of the time, it doesn't kill at all. It only sends a short message. That's the next video. See you there.")
L.save()
