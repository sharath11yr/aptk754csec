"""Linux 03 - Terminal, shell and prompt: three things, not one."""
from lesson import Lesson
L = Lesson(__file__, "lx03", "Terminal, shell and prompt", dict(
  title="Terminal, Shell and Prompt: What Is the Difference? | Linux for Cyber Security 03",
  playlist="Linux for Cyber Security",
  description="""The black window is not Linux. It is not even the shell. In this lesson we take it apart in 3D: the terminal, the shell, and the prompt. After this, every word on that screen has a meaning.

In this lesson:
- One picture that you never forget: the counter of a bank
- Where the word terminal comes from
- bash, sh and zsh: one job, different programs
- How to read asha@lab:~/notes$, piece by piece, and why # means be careful
- Three small examples to try yourself
- Real applications: the text screen of a travel agent, how a prompt can save a company's data, and accounts that have no shell on purpose
- Four common doubts, and three practice questions

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["NOT ONE", "BUT THREE"], items=[dict(k="laptop", pos=[-3.6, -2.7, 0], rot=[0, 0.16, 0], s=1.12, at="0", title="Terminal", fs=74, lines=[dict(t="ls", p="asha@lab:~$", at="0")]), *[dict(k="block", t=t, pos=[5.6, 1.6 - i * 1.55, 0], size=[5.2, 1.25, 0.7], color=c, at="0") for i, (t, c) in enumerate([("terminal", "violet"), ("shell", "green"), ("prompt", "amber")])]]),
  tags=["linux", "linux terminal", "linux shell", "terminal vs shell", "bash", "bash prompt", "linux for beginners", "zsh vs bash", "cyber security course", "command line"]))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.0)], at=at, color=color, **k)
P = "asha@lab:~$"
line = lambda t, at, **k: dict(t=t, at=at, **k)
cmd = lambda t, at, **k: dict(t=t, p=k.pop("p", P), at=at, type=True, **k)
lap = lambda lines, at="0", x=0, y=-1.7, s=1.12, **k: dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 56), lines=lines, **k)

L.scene("hook", "", dict(type="stage", acc="violet", items=[
    lap([line("", "0", p=P)], s=1.06, y=-2.0, until="1.0"), T("what is this?", 0, 3.95, "0.1", 0.8, "amber", until="1.0"),
    B("terminal", -5.6, 1.4, "1.1", (4.6, 2.2, 1.0), "violet", hot=["1.1"]), B("shell", 0, 1.4, "1.2", (4.6, 2.2, 1.0), "green", hot=["1.2"]), B("prompt", 5.6, 1.4, "1.3", (4.6, 2.2, 1.0), "amber", hot=["1.3"]),
    T("three different things", 0, -1.0, "1.4", 0.8, "soft")]),
  "In films, this black window means, a hacker is at work. But |what is it really? Ask ten students. One says Linux, one says the command line, one says bash.",
  "The truth is, you're looking at three different things at the same time. |A terminal. |A shell. And |a prompt. If you mix them, Linux feels confusing for years. If you |take them apart once, everything gets clear. Let us do it now.")
L.scene("title", "", dict(type="title", text="Terminal, Shell, Prompt", n=3, at="0.1", size=0.95),
  "Lesson three. |Terminal, shell and prompt.")

L.scene("bank", "One picture: the counter of a bank", dict(type="stage", acc="amber", items=[
    dict(k="person", pos=[-6.2, -0.4, 0], color="blue", at="0", s=1.35), T("you", -6.2, -2.55, "0", 0.6),
    dict(k="block", t="", pos=[-2.2, 0.0, 0], size=[0.22, 3.7, 3.0], color="violet", glass=True, at="0.1", hot=["0.1", "1.1"]), T("glass window", -2.2, 3.5, "0.1", 0.62, "violet"),
    dict(k="person", pos=[1.8, -0.4, 0], color="green", at="0.2", s=1.35, hot=["1.2"]), T("clerk", 1.8, -2.55, "0.2", 0.6), B("NEXT", 1.8, 2.7, "0.3", (3.2, 1.1, 0.5), "amber", hot=["0.3", "1.3"]), B("vault", 6.4, 0.3, "0.4", (3.2, 3.4, 1.8), "steel"),
    T("= terminal", -2.2, 2.7, "1.1", 0.66, "violet"), T("= shell", 3.9, -2.55, "1.2", 0.66, "green"), T("= prompt", 4.7, 2.7, "1.3", 0.66, "amber"), T("= kernel and disk", 6.3, -1.95, "1.4", 0.5, "soft")]),
  "Think of a bank. You stand in front of |a glass window. Behind it sits |a clerk, who understands what you want. Above him, a small sign lights up. |Next, please. And far behind is |the vault. You never go there yourself.",
  ("Now look. The glass window is |the terminal. It only shows, and it lets your words through. The clerk is |the shell. He reads your words, and gets the work done. And the sign is |the prompt. It only says, I'm ready, you can speak. And the vault? That's |the kernel and the disk.", "Window = terminal. Clerk = shell. Sign = prompt."))

L.scene("term", "The terminal: only a window", dict(type="stage", acc="violet", items=[
    dict(k="tty", pos=[-5.6, -0.3, 0], rot=[0, 0.3, 0], s=1.05, at="0.1"), T("Teletype, paper", -5.0, -2.75, "0.1", 0.5, "white", z=2.2), B("big computer", 5.2, 0.8, "0.2", (4.6, 3.4, 1.4), "steel", hot=["0.2"], until="1.0"), W([[-3.6, 0.0, 0], [0, -0.9, 0.4], [2.9, 0.5, 0]], "0.2", "amber", until="1.0"), T("terminal = the end of the line", 0, 3.4, "0.3", 0.72, "violet", until="1.0"),
    dict(k="oldpc", pos=[0.2, 0.1, 0], s=0.8, at="1.1", fs=62, lines=[line("LOGIN:", "1.1")]), T("1978: a screen", 0.2, -2.75, "1.1", 0.5, "white", z=2.8),
    lap([line("", "1.2", p=P)], at="1.2", x=5.7, y=-1.6, s=0.66, fs=72), T("today: a program", 5.4, -2.75, "1.2", 0.5, "white", z=2.2),
    T("shows letters, sends keys. nothing more.", 0, 3.6, "2.1", 0.66, "violet")]),
  "Start with the terminal. Why this strange name? Long ago, one big computer was shared by many people. Each one sat at |a machine with a keyboard and paper. A cable went |to the computer. And this machine was at the end of the cable. The end. |The terminal.",
  "Then the paper became |a glass screen, like the famous V T one hundred from nineteen seventy eight. And today, it's not a machine at all. It's |a program, a window on your screen, that behaves like the old machine. That's why its full name is, terminal emulator.",
  "What does it do? |It draws letters, and it sends your keys. Nothing more. It doesn't know what l s means. It's only the glass. The colours, the size of the letters, copy and paste, that's the terminal.")

L.scene("shell", "The shell: the one who understands", dict(type="stage", acc="green", items=[
    B("terminal", -6.2, 1.4, "0", (3.8, 1.8, 0.9), "violet"), B("shell", 0, 1.4, "0.1", (4.4, 2.4, 1.1), "green", sub="reads, finds, starts", hot=["0.1", "0.3"]), B("kernel", 6.2, 1.4, "0", (3.8, 1.8, 0.9), "amber"),
    G("ls", -6.2, 2.9, "0.2", "green", to=[dict(at="0.2", d=6, pos=[-0.1, 3.2, 1.0], len=28), dict(at="0.4", pos=[6.2, 2.9, 1.0], len=28)], until="1.0"), W([[-4.2, 1.4, 0], [-3.3, 1.4, 0.1], [-2.3, 1.4, 0]], "0.2", "green"), W([[2.3, 1.4, 0], [3.3, 1.4, 0.1], [4.2, 1.4, 0]], "0.4", "green"),
    T("a hard shell around the kernel", 0, -0.6, "1.1", 0.62, "soft", until="2.0"),
    *[B(t, x, -1.7, "2.1", (3.6, 1.3, 0.7), c, sub=u, d=i * 10, hot=[h]) for i, (t, u, x, c, h) in enumerate([("sh", "small, old, everywhere", -4.4, "steel", "2.1"), ("bash", "most Linux systems", 0, "green", "2.2"), ("zsh", "Mac, Kali", 4.4, "blue", "2.3")])]]),
  "Now the shell. This is |the program that really understands. You know its work from the last lesson. The terminal |gives it your line. The shell cuts it, |finds the program, and |asks the kernel to start it.",
  "And why is it called a shell? Because it lies |around the kernel, like the shell around a nut. You touch the outside, the kernel is inside.",
  ("And there isn't only one shell. The oldest style is |S H. Small and simple, it's found almost everywhere. |Bash is the one you meet on most Linux systems. We use it in this course. And |Z shell is the standard on a Mac, and on Kali Linux. They're like three clerks. Each one has his own habits, but all of them understand, l s.", "Different clerks, same job"))

PC = [("asha", -6.4, "green", "0.1", "who"), ("@", -4.2, "steel", "0.2", "at"), ("lab", -2.2, "blue", "0.3", "machine"), (":", -0.4, "steel", "1.0", ""), ("~/notes", 2.3, "amber", "1.1", "folder"), ("$", 5.6, "violet", "2.1", "normal user")]
L.scene("prompt", "The prompt: read it like a sentence", dict(type="stage", acc="amber", items=[
    B("asha@lab:~/notes$", 0, 3.1, "0", (9.4, 1.4, 0.7), "steel", mono=True),
    *[B(t, x, 0.8, a, ({1: 1.4, 3: 2.6, 4: 2.9, 7: 4.2}[len(t)], 1.7, 0.8), c, mono=True, hot=[a]) for t, x, c, a, m in PC], *[T(m, x, -0.65, a, 0.62, "soft") for t, x, c, a, m in PC if m],
    T("~ = your home folder", 1.6, -1.6, "1.2", 0.58, "amber"), B("#", 6.7, -2.2, "2.2", (1.6, 1.5, 0.8), "red", mono=True, hot=["2.2", "2.3"]), T("root: be careful", 3.3, -2.6, "2.2", 0.58, "red")]),
  "Now the prompt. Most students never read it. But it answers three questions, all the time. First, who am I? |Asha. Then |the sign at. And then, on which machine? |Lab. Asha, at lab.",
  ("After the two dots, where am I? |In the folder notes. And this little wave is a short sign. It means, |your own home folder.", "Who, on which machine, in which folder"),
  ("And the last sign is the most important one. |A dollar means, a normal user. But if you see |a hash, you are root. Root is the boss of the system. He may do everything. Also |destroy everything. So when you see the hash, slow down.", "$ = normal user.  # = root, be careful"))
L.scene("who", "Who writes the prompt?", dict(type="stage", acc="amber", items=[
    lap([line("", "0", p=P, until="1.1"), cmd('PS1="hello> "', "1.1"), cmd("whoami", "1.2", p="hello>"), line("asha", "1.2", d=30, color="green")], x=-3.2, s=1.14), B("shell", 5.4, 2.7, "0.1", (4.4, 1.5, 0.8), "green", hot=["0.1"]), B("PS1", 5.4, 0.6, "1.1", (4.4, 1.5, 0.8), "amber", sub="the text of the sign", mono=True, hot=["1.1"]), W([[5.4, 1.9, 0], [5.4, 1.65, 0.1], [5.4, 1.4, 0]], "1.1"), T("new window = old prompt", 5.4, -0.9, "1.3", 0.5, "soft")]),
  "Who writes this prompt? Not the terminal. |The shell does. It writes it each time a command has ended. That means, I'm free again.",
  "And because it is only text, you can change it. The text is kept in |a variable, called P S one. I write, hello. And look. |The sign says hello now, and everything still works. |Open a new window, and the old prompt is back.")

L.scene("whole", "One line, from start to end", dict(type="stage", acc="green", items=[
    *[B(t, x, 1.6, "0", (3.5, 1.7, 0.9), c, d=i * 5, hot=[h]) for i, (t, x, c, h) in enumerate([("you", -7.0, "blue", "0.1"), ("terminal", -2.4, "violet", "0.2"), ("shell", 2.4, "green", "0.3"), ("kernel", 7.0, "amber", "0.4")])],
    *[W([[a, 1.9, 0], [(a + b) / 2, 1.9, 0.1], [b, 1.9, 0]], h, "green") for a, b, h in [(-5.2, -4.2, "0.2"), (-0.6, 0.6, "0.3"), (4.2, 5.2, "0.4")]], *[W([[a, 1.2, 0], [(a + b) / 2, 1.2, 0.1], [b, 1.2, 0]], h, "blue", d=d) for a, b, h, d in [(5.2, 4.2, "0.5", 0), (0.6, -0.6, "0.5", 12), (-4.2, -5.2, "0.5", 24)]],
    G("date", -7.0, 3.1, "0.1", "green", to=[dict(at="0.2", pos=[-2.4, 3.1, 1.0]), dict(at="0.3", pos=[2.4, 3.1, 1.0]), dict(at="0.4", pos=[7.0, 3.1, 1.0])], until="0.5"), G("answer", 7.0, -0.1, "0.5", "blue", to=[dict(at="0.5", d=6, pos=[-2.4, -0.1, 1.0], len=36)], until="0.6"),
    G("$", 2.4, -0.1, "0.6", "amber", s=1.2, to=[dict(at="0.6", d=8, pos=[-2.4, -0.1, 1.0], len=26)]), T("next, please", -2.4, -1.4, "0.6", 0.62, "amber")]),
  "So, one line, from start to end. |You type date. |The terminal passes your keys. |The shell understands them, and |asks the kernel to start the program. |The answer comes back to the glass. And then the shell puts out |its sign again. Next, please.")

L.scene("ex", "Three small examples", dict(type="stage", acc="green", items=[
    lap([cmd("echo $0", "0.1"), line("bash", "0.2", color="green")], x=-3.2, s=1.1, until="1.0"), T("who is my clerk?", 5.4, 2.4, "0", 0.62, "amber", until="1.0"), B("bash", 5.4, 0.7, "0.2", (4.0, 1.5, 0.8), "green", until="1.0"),
    lap([cmd("sh", "1.1"), cmd("echo $0", "1.2", p="$"), line("sh", "1.2", d=30, color="green"), cmd("exit", "1.3", p="$"), line("", "1.4", p=P)], at="1", x=-3.2, s=1.1, until="2.0"), B("bash", 5.4, 2.6, "1", (4.0, 1.5, 0.8), "green", until="2.0", sub="waits"), B("sh", 5.4, 0.5, "1.1", (4.0, 1.5, 0.8), "blue", until="1.4", sub="a shell in a shell"), W([[5.4, 1.8, 0], [5.4, 1.5, 0.1], [5.4, 1.3, 0]], "1.1", until="1.4"),
    lap([cmd("tty", "2.1"), line("/dev/pts/0", "2.2", color="green")], at="2", x=-4.6, s=0.88, fs=66), lap([cmd("tty", "2.3"), line("/dev/pts/1", "2.3", d=22, color="green")], at="2.3", x=4.6, s=0.88, fs=66), T("window 0", -4.6, 3.6, "2", 0.62, "violet"), T("window 1", 4.6, 3.6, "2.3", 0.62, "violet")]),
  "Three small examples. First, ask, |who is my shell? Type, echo, dollar, zero. The answer is |bash.",
  "Second, start |another shell inside the first one. Type, s h. Look, the prompt has changed. Ask again, |who are you? S H. The first shell is waiting now, like it waits for every program. Type |exit, and |you're back in bash. So a shell is really only a program.",
  "Third, ask the window for its name. |Type, t t y. It says, |p t s, zero. Open |a second window, and ask again. P t s, one. Two windows, and behind each window, its own shell. And t t y? That's the short form of teletype. The old machine is still in the name.")

L.scene("app1", "Real application 1: the screen of a travel agent", dict(type="stage", acc="blue", items=[
    dict(k="person", pos=[-7.0, -0.7, 0], color="blue", at="0", s=1.1), lap([line("AN20DECDELBOM", "0.2", type=True, color="green"), line("1  flight  seats  time", "1.3", color="soft"), line("2  flight  seats  time", "1.3", d=10, color="soft")], x=-1.4, y=-1.9, s=1.0, title="booking terminal", fs=64), T("example picture", -1.4, -3.05, "0.2", 0.4, "soft"),
    *[T(t, x, 3.55, "1.1", 0.7, c, d=i * 14) for i, (t, x, c) in enumerate([("AN", -5.0, "green"), ("20DEC", -2.6, "amber"), ("DEL", -0.2, "blue"), ("BOM", 1.7, "blue")])], B("booking centre", 6.2, 1.2, "1.2", (4.2, 1.9, 1.0), "steel", sub="far away", hot=["1.2"]), W([[2.2, 0.6, 0], [3.2, 0.9, 0.3], [4.0, 1.2, 0]], "1.2", "blue")]),
  "Where do we meet this in real life? Application one. |A travel agent wants to see the flights from Delhi to Mumbai. Many agents still type |a short line, like this one.",
  ("It looks like magic, but you can read it now. |A N, show what is available. The twentieth of December. From Delhi. To Bombay, the old name of Mumbai. The window is only a terminal. The program that understands the line is in |a computer centre far away. It sends back |the list. A window here, the understanding there. The same idea as fifty years ago.", "The window is here. The program that understands is far away."))
L.scene("app2", "Real application 2: the prompt that shows the machine", dict(type="stage", acc="red", items=[
    lap([line("delete this folder", "1.1", p="you@db1:~$", type=True, color="soft")], x=-4.4, y=-1.9, s=0.92, title="window 1 (example)", fs=60), lap([line("", "0", p="you@db2:~$")], x=4.4, y=-1.9, s=0.92, title="window 2 (example)", fs=60),
    B("db1", -4.4, 3.4, "0.1", (3.6, 1.2, 0.7), "green", sub="the real data", hot=["0.1"], until="1.2"), B("db1", -4.4, 3.4, "1.2", (3.6, 1.2, 0.7), "red", sub="300 GB, almost all gone", hot=["1.2"]), B("db2", 4.4, 3.4, "0.2", (3.6, 1.2, 0.7), "steel", sub="the copy", hot=["0.2"]), T("?", 0, 3.4, "0.3", 1.1, "amber")]),
  "Application two. A true story, from January twenty seventeen, at a company called GitLab. They had two database machines. |D B one, with the real data. And |D B two, the copy. Late in the evening, an engineer wanted to clean the copy. But |two windows look the same.",
  "The delete command ran |in the wrong window. On D B one. After a second or two he saw it, and stopped. But of about three hundred gigabytes, |only four and a half were left. The website was down for hours.",
  ("One of the ideas on their list after that night? Make the prompt show clearly, with colours, which machine this is. So a prompt isn't decoration. Before a dangerous command, read it. Who am I? On which machine? In which folder?", "Before a dangerous command: read the prompt"))
L.scene("app3", "Real application 3: an account without a shell", dict(type="stage", acc="green", items=[
    lap([cmd("grep www-data /etc/passwd", "0.1"), line("www-data:x:33:33:...", "0.2", color="soft"), line("     /usr/sbin/nologin", "0.3", color="amber", hl="0.3")], x=-3.8, s=1.04, fs=52),
    B("web server", 5.2, 1.6, "0", (5.0, 1.7, 0.9), "green", sub="has an account, too", until="1.0"), dict(k="person", pos=[3.6, 1.0, 0], color="red", at="1.1", s=0.95), T("log in as www-data", 5.6, 3.7, "1.1", 0.5, "red"), dict(k="lock", pos=[7.0, 1.4, 0], at="1.2", s=1.25), T("no clerk here", 5.6, -1.0, "1.2", 0.66, "green"), T("account not available", 5.6, -2.0, "1.3", 0.5, "soft")]),
  "Application three, for defenders. A web server also has its own user account. On Ubuntu, |its name is w w w data. And look at the end of |its line. In the place of the shell, it says, |no login.",
  ("Why? A web server never sits down and types commands. So if somebody steals its password, and |tries to log in, there is |no clerk behind the glass. He only reads, |this account is currently not available, and he's out. It doesn't close every door, but it closes this one. Security guides ask for exactly this.", "An account that never types needs no shell"))

L.doubts(
  ("Is the terminal the same as Linux?", [lap([line("", "0", p=P)], x=-4.6, y=-1.8, s=0.9, fs=66), *[B(t, 5.0, y, a, (5.6, 1.3, 0.7), c) for t, y, c, a in [("Linux terminal", 3.0, "violet", "0.1"), ("Mac terminal", 1.3, "steel", "0.2"), ("Windows Terminal", -0.4, "blue", "0.3")]]], "violet",
    ("Is the terminal the same as Linux? No. |Linux has terminals. |A Mac has one too, and |Windows also. Only the glass is similar. The clerk behind it can be bash, or Z shell, or PowerShell. He decides which words are understood.", "")),
  ("What if I close the window?", [lap([cmd("sleep 1000", "0", d=2)], x=-4.4, y=-1.8, s=0.94, fs=60, until="0.1"), B("shell", 4.6, 2.6, "0", (4.4, 1.5, 0.8), "green", until="0.2"), B("sleep", 4.6, 0.5, "0", (4.4, 1.5, 0.8), "blue", until="0.2"), T("window closed", -4.4, 1.5, "0.1", 0.8, "red"), T("usually ended too", 4.6, 1.5, "0.2", 0.72, "red")], "red",
    ("What happens if I close the window while a command is running? |The glass is gone. Linux tells the shell, nobody is there any more. So the shell ends, and |usually the running program ends with it. Later in this course, we'll learn how to keep a long job alive.", "")),
  ("Which shell should I learn?", [B("bash", 0, 2.4, "0.1", (5.2, 1.9, 1.0), "green", sub="start here", hot=["0.1"]), B("sh", -5.4, -0.4, "0.2", (4.0, 1.6, 0.8), "steel", sub="small systems"), B("zsh", 5.4, -0.4, "0.2", (4.0, 1.6, 0.8), "blue", d=10, sub="Mac, Kali"), W([[-1.6, 1.3, 0], [-3.4, 0.9, 0.2], [-5.0, 0.5, 0]], "0.2", "green"), W([[1.6, 1.3, 0], [3.4, 0.9, 0.2], [5.0, 0.5, 0]], "0.2", "green"), T("which one?", 0, 0, "0", 0.8, "soft", until="0.1")], "green",
    ("Which shell should I learn? Learn |bash. It's on most servers, and almost everything you learn there also works in |the other two. It's like learning to drive in one car.", "")),
  ("Why do people use it, when we have a mouse?", [B("click", -6.0, 3.0, "0", (3.2, 1.2, 0.7), "steel"), *[B("photo", -6.0 + (i % 3) * 1.5, 1.2 - (i // 3) * 1.0, "0.1", (1.3, 0.8, 0.5), "steel", d=i * 16) for i in range(6)], B("one line", 4.6, 3.0, "0.2", (4.0, 1.2, 0.7), "green", hot=["0.2"]), *[dict(k="block", t="", pos=[2.0 + (i % 10) * 0.58, 1.5 - (i // 10) * 0.5, 0], size=[0.48, 0.38, 0.4], color="green", at="0.2", d=6 + i // 3) for i in range(60)]], "blue",
    ("Why type, when we have a mouse? If you have one photo to rename, take the mouse. |Click, type, click, type. But for a thousand photos, |one line does it in a moment. You can save the line, send it to a friend, and run it on a server that has no screen at all.", "")))

L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("bigger letters: who does it?", 0, 2.9, "0", 0.8, until="1.0"), B("terminal", 0, 0.9, "0.1", (5.0, 1.8, 0.9), "violet", hot=["0.1"], until="1.0"),
    B("root@web01:/etc#", 0, 2.6, "1", (9.0, 1.5, 0.8), "red", mono=True, until="2.0"), *[T(t, x, 0.7, a, 0.7, c, until="2.0") for t, x, a, c in [("root, the boss", -5.4, "1.1", "red"), ("machine web01", 0, "1.2", "blue"), ("folder /etc", 5.4, "1.3", "amber")]], T("slow down", 0, -0.9, "1.4", 0.85, "red", until="2.0"),
    lap([line("$", "2", color="soft")], at="2", x=-3.4, s=1.0), T("nothing appears...", 5.2, 2.2, "2", 0.62, "soft"), T("a program is still running", 5.2, 0.9, "2.1", 0.6, "green")]),
  "Your turn. Question one. You make the letters in the window bigger. Who does this, the terminal or the shell? |The terminal. The glass shows the letters.",
  "Question two. Read this prompt. Who, where, and what should you do? It's |root, on the machine |web zero one, in the folder |e t c. So, |slow down, and think before every Enter.",
  "Question three. You pressed Enter, and no new prompt comes. What does it tell you? The shell isn't free yet. |A program is still running, and the shell waits for it.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="Terminal", color="violet", at="0.1", size=0.56, lines=["the glass window", "shows letters,", "sends keys"]), dict(big="Shell", color="green", at="0.2", lines=["the clerk", "understands,", "starts programs"]), dict(big="Prompt", color="amber", at="0.3", size=0.6, lines=["the sign", "who, machine,", "folder, ready"])]),
  "Let us put it together. |The terminal is the glass. It shows letters, and sends keys. |The shell is the clerk. It understands, and starts the programs. |The prompt is the sign. Who you are, on which machine, in which folder, and that it's your turn.",
  "Now open a terminal, on any computer, and read your own prompt aloud, like a sentence. If it ends with a hash, be careful.")
L.scene("end", "", dict(type="end", next="Install Linux safely in a virtual machine"),
  "To practise all this, you need your own Linux. In the next video, we'll install it safely, inside your own computer, without touching Windows. See you there.")
L.early("hook.1", "term.1", "d3.0")
L.save()
