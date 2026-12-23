"""Linux 13 - nano and vim: change a file on a machine without a window and without a mouse."""
from lesson import Lesson
L = Lesson(__file__, "lx13", "nano and vim", dict(
  title="nano and vim: Write in the Terminal, and Get Out Again | Linux for Cyber Security 13",
  playlist="Linux for Cyber Security",
  description="""More than a million people have asked the internet how to leave this program. You will know it in a few minutes, and you will also know why it works like that.

In this lesson:
- Why you need an editor without a window and without a mouse
- What an editor really does: a copy in the memory, and one moment of saving
- nano: everything is written on the screen
- vim: one keyboard, two jobs, and that is the whole secret
- The way out: Esc, :wq and :q!
- Real applications: a forgotten file that showed passwords of websites, an editor that checks before it saves, and text that survives a crash
- Four common doubts, and three practice questions

Commands in this lesson: nano, vim, :w, :q, :wq, :q!, visudo

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["HOW DO I", "GET OUT?"], items=[dict(k="block", t="vim", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t=":q!", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=["linux", "vim", "nano", "how to exit vim", "vim for beginners", "linux commands", "linux for beginners", "text editor linux", "learn linux", "cyber security course"]))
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

key = lambda t, x, y, at, c="blue", s=1.5, **k: B(t, x, y, at, (max(s, 0.62 * len(t) + 0.8), 1.3, 0.9), c, mono=True, **k)
L.scene("hook", "", dict(type="stage", acc="red", items=[
    lap([line("~", "0"), line("~", "0"), line("~", "0"), line('"config" 12 lines', "0", color="soft"), line("help  exit  quit", "0.1", color="amber"), line("E37: No write since last change", "0.2", color="red")], x=-3.0, s=1.2, fs=56, title="vim"), T("1,000,000 people", 6.0, 2.4, "0.3", 0.65, "amber"), T("the same question", 6.0, 1.2, "0.3", 0.5, "soft", d=10), T("how do I get out?", 5.9, -0.4, "1.0", 0.6, "red")]),
  "You open a file on a server, and suddenly nothing works. |You type exit. You type quit. You press control C. |The program only gives you strange answers. Don't worry. In twenty seventeen, the website Stack Overflow counted. |More than one million people had come with this one question.",
  "|How do I get out of vim? Today you'll get out. And you'll also understand why it's built like that, and why so many experts love it.")
L.scene("title", "", dict(type="title", text="nano and vim", n=13, at="0.1"),
  "Lesson thirteen. |Writing in the terminal.")
L.scene("why", "Why an editor without a window?", dict(type="stage", acc="blue", items=[
    dict(k="laptop", pos=[-5.4, 0.2, 0], s=0.8, at="0", title="Terminal", fs=70, lines=[cmd("ssh server", "0", p="$")]), W([[-3.0, 1.4, 0], [0, 2.4, 0.3], [2.6, 1.6, 0]], "0.1", "green"), B("server", 5.0, 1.6, "0.1", (5.0, 2.6, 1.4), "steel", sub="no screen, no mouse"), T("only text goes over the line", 1.2, 3.75, "0.2", 0.5, "green"), T("settings = text files in /etc", 0, -1.9, "1.1", 0.65, "amber")]),
  "Why don't we just use a normal program with a window? Because a server |stands in a data centre, far away. It has no screen and no mouse. You're connected only with |a line of text. So the editor must also work with nothing but text.",
  "And you'll need it all the time. In Linux, |almost every setting is a text file. If you can change a text file, you can change everything.")
L.scene("copy", "What an editor really does", dict(type="stage", acc="amber", items=[
    B("disk", -5.4, 2.6, "0", (5.4, 1.4, 0.9), "steel", sub="config: old text", hot=["1.1"]), B("memory", 4.6, 2.6, "0.1", (5.8, 1.4, 0.9), "amber", sub="your copy", hot=["0.2"]), W([[-2.6, 2.8, 0], [-0.6, 3.3, 0.1], [1.6, 2.8, 0]], "0.1", "blue"), T("open", -0.5, 3.8, "0.1", 0.5, "blue"), T("you change only this", 4.6, 1.0, "0.2", 0.55, "amber"), T("the file: still old", -5.4, 1.0, "0.3", 0.55, "soft", until="1.1"),
    W([[1.6, 2.3, 0], [-0.6, 1.7, 0.1], [-2.6, 2.3, 0]], "1.1", "green"), T("save", -0.5, 1.1, "1.1", 0.5, "green"), T("the file: new", -5.4, 1.0, "1.1", 0.55, "green", d=16), T("this is why it asks when you leave", 0, -1.6, "1.2", 0.6)]),
  "First, one idea for all editors. When you open a file, the text is |copied from the disk into the memory. What you type, |changes only this copy. The file on the disk |doesn't know anything about it yet.",
  "Only when you save, |the copy is written back. So there are always two versions, and that's |why every editor asks you when you leave. What should I do with your changes? Keep them, or throw them away?")
L.scene("nano", "nano: it tells you everything", dict(type="stage", acc="green", items=[
    lap([line("GNU nano    config", "0", color="soft"), line("port = 8080", "0.1", color="green"), line("", "0"), line("^O Write Out   ^X Exit", "0.2", color="amber", hl="0.2")], x=-3.4, s=1.15, fs=58, title="nano config"), T("^  means  Ctrl", 5.6, 3.0, "0.3", 0.65, "amber"), key("^O", 4.0, 1.2, "1.1", "green", 2.4, sub="save", hot=["1.1"]), key("^X", 7.2, 1.2, "1.2", "red", 2.4, sub="leave", hot=["1.2"]), T("Y = yes, keep it", 5.6, -0.5, "1.3", 0.5, "green"), T("N = no, throw it away", 5.6, -1.4, "1.3", 0.5, "red", d=8)]),
  "Now the friendly one. Nano, and the name of the file. |You see the text, and you just type, like everywhere. And |at the bottom are the keys that you need. |This small roof means, the control key.",
  ("|Control O, write it out, that means save. |Control X, leave. If you've changed something, |nano asks. Y for yes, N for no. That's all. For the first months, nano is enough.", "nano: Ctrl O = save,   Ctrl X = leave"))
L.scene("modes", "vim: one keyboard, two jobs", dict(type="stage", acc="violet", items=[
    B("normal mode", -4.8, 2.6, "0.1", (6.6, 1.7, 1.0), "violet", sub="keys are commands", hot=["0.1", "1.2"]), B("insert mode", 4.8, 2.6, "0.3", (6.6, 1.7, 1.0), "green", sub="keys are letters", hot=["1.1"]), key("d d", -6.4, 0.6, "0.2", "violet", 2.0, sub="cut a line"), key("u", -3.2, 0.6, "0.2", "violet", 2.0, sub="undo", d=10),
    W([[-1.4, 3.0, 0], [0, 3.6, 0.1], [1.4, 3.0, 0]], "1.1", "green"), key("i", 0, 4.05, "1.1", "green", 1.2, z=0.5), W([[1.4, 2.2, 0], [0, 1.6, 0.1], [-1.4, 2.2, 0]], "1.2", "red"), key("Esc", 0, 0.9, "1.2", "red", 2.0, z=0.5), T("i = insert", 4.8, 0.6, "1.1", 0.6, "green")]),
  "And now vim. Its secret is one single idea. The keyboard has two jobs. When you open vim, you're in |the normal mode. Here, the keys are not letters. They're commands. |D D cuts a whole line. U takes back the last step. That's why it goes crazy when you type exit. And there's |a second mode, where the keys write letters.",
  ("How do you change between them? |I, for insert. Now you can write. And |escape brings you back. If you ever don't know where you are, press escape. Then you're always in the normal mode.", "i = write      Esc = back to commands"))
L.scene("why2", "Why did they build it like this?", dict(type="stage", acc="blue", items=[
    dict(k="oldpc", pos=[-5.0, 0.8, 0], s=1.0, at="0"), T("1976: vi", -5.0, 3.6, "0", 0.7, "amber"), *[key(t, 1.6 + i * 1.9, 2.4, "0.2", "blue", d=i * 5) for i, t in enumerate(["h", "j", "k", "l"])], *[T(t, 1.6 + i * 1.9, 1.2, "0.3", 0.45, "green", d=i * 5) for i, t in enumerate(["left", "down", "up", "right"])], T("no arrow keys, no mouse", 4.4, -0.2, "0.1", 0.55, "red"), T("vim = vi improved", 4.4, -1.5, "1.0", 0.6, "violet")]),
  "Why so complicated? Because its father, vi, is from nineteen seventy six. Bill Joy wrote it, on a terminal |without a mouse, and without separate arrow keys. So the normal letters had to do this job. |H, J, K, L. On that keyboard, |the arrows were printed on exactly these four keys.",
  "|Vim means, vi improved. And today people love it for the same reason. The hands never leave the keyboard. If you change texts eight hours a day, that's fast.")
L.scene("exit", "The way out", dict(type="stage", acc="red", items=[
    key("Esc", -6.6, 2.6, "0.1", "red", 2.6, sub="1  always first", hot=["0.1"]), key(":wq", -2.4, 2.6, "0.2", "green", 3.6, sub="write and quit", hot=["0.2"]), key(":q!", 2.1, 2.6, "0.3", "amber", 3.6, sub="quit, forget it", hot=["0.3"]), key("Enter", 6.6, 2.6, "0.4", "blue", 2.6, sub="2  last"), T(":", -5.6, 0.2, "1.1", 1.0, "violet", mono=True), T("a command comes", -5.6, -0.9, "1.1", 0.42), T("w", -2.0, 0.2, "1.2", 1.0, "green", mono=True), T("write", -2.0, -0.9, "1.2", 0.42), T("q", 1.6, 0.2, "1.3", 1.0, "blue", mono=True), T("quit", 1.6, -0.9, "1.3", 0.42), T("!", 5.2, 0.2, "1.4", 1.0, "red", mono=True), T("I mean it", 5.2, -0.9, "1.4", 0.42)]),
  "So, how do you get out? |First, always, escape. Then you have two ways. |Colon, W Q. Save, and leave. Or, |colon, Q, exclamation mark. Leave, and throw my changes away. And then |enter.",
  ("You don't have to memorize it, just read it. |The colon says, now comes a command. |W is write. |Q is quit. And |the exclamation mark means, I really mean it. That's all. You're free.", "Esc   :wq   Enter     or     Esc   :q!   Enter"))

L.scene("app1", "Real application 1: the forgotten file", dict(type="stage", acc="red", items=[
    B("config.php", -5.2, 3.0, "0", (6.0, 1.2, 0.9), "blue", mono=True, sub="the password of the database"), B(".config.php.swp", -5.2, 1.0, "0.1", (6.6, 1.2, 0.9), "amber", mono=True, sub="vim's safety copy", hot=["0.1", "1.1"]), T("connection lost: it stays", -5.2, -0.3, "0.2", 0.5, "red"), B("web server", 4.8, 3.0, "0.3", (6.0, 1.2, 0.9), "steel", sub="runs .php,  but only sends .swp"), W([[-1.8, 1.0, 0.1], [0.4, 1.2, 0.3], [2.4, 2.3, 0.1]], "0.3", "red"), T("750 websites", 4.8, 1.2, "1.0", 0.75, "red"), T("refuse names with a dot", 4.8, -0.4, "1.1", 0.5, "green")]),
  "Application one. Somebody changes a file on a web server with vim. In this file is the password of the database. While you work, |vim writes a second file next to it, with a dot in front and S W P at the end. A safety copy. Normally it disappears when you leave. But if |the connection breaks, it stays. And the web server doesn't know this ending. |It sends the text to everybody who asks.",
  ("In twenty seventeen, the security researcher Hanno Böck looked at the most popular websites, and found this |on about seven hundred fifty of them. The answer? |Refuse all names with a dot, and don't edit on the live server at all.", "Edit somewhere else, then deliver"))
L.scene("app2", "Real application 2: an editor that checks first", dict(type="stage", acc="green", items=[
    B("/etc/sudoers", -5.0, 3.0, "0", (6.4, 1.2, 0.9), "red", mono=True, sub="who may become root"), T("one wrong sign: nobody can use sudo", -4.0, 1.6, "0.1", 0.45, "red"), B("$ visudo", 4.8, 3.0, "0.2", (5.6, 1.2, 0.9), "green", mono=True, hot=["0.2"]),
    *[B(t, -5.6 + i * 5.6, 0.0, a, (4.9, 1.3, 0.9), c, sub=u, hot=[a]) for i, (t, u, a, c) in enumerate([("1  copy", "you change the copy", "1.1", "blue"), ("2  check", "is every line right?", "1.2", "amber"), ("3  replace", "only when it is right", "1.3", "green")])], T("syntax error?  the old file stays", 0, -1.7, "1.3", 0.5, "green", d=20)]),
  "Application two. There's a file that says who may work as root. One wrong sign in it, |and nobody can use sudo any more. You'd be locked out of your own server. So for this file, there's |a special command. V I sudo.",
  ("It gives you |a copy, in your normal editor. When you save, |it checks every line. And only if everything is right, |it replaces the real file. If not, it asks, what now? This idea is everywhere in good systems. First check, then activate.", "Copy, check, replace"))
L.scene("app3", "Real application 3: text that survives a crash", dict(type="stage", acc="amber", items=[
    B("your work, 2 hours", -5.0, 2.8, "0", (6.6, 1.3, 0.9), "blue", until="0.1"), T("no power", -5.0, 2.8, "0.1", 0.9, "red"), B(".report.txt.swp", 4.6, 2.8, "0.2", (6.8, 1.3, 0.9), "amber", mono=True, sub="written again and again", hot=["0.2"]), W([[1.2, 2.6, 0.1], [-0.4, 1.6, 0.3], [-1.6, 0.6, 0.1]], "1.1", "green"), B("$ vim -r report.txt", -2.6, 0.0, "1.1", (9.0, 1.3, 0.9), "green", mono=True, hot=["1.1"]), T("r = recover", 5.4, 0.0, "1.1", 0.7, "green"), T("then delete the .swp file", 0, -1.8, "1.2", 0.5, "soft")]),
  "Application three, the good side of the same file. You've been writing for two hours, and |the power goes off. Is everything lost? Not with vim. |Every few seconds, or after two hundred letters, it has written your work into this second file.",
  ("So you start it again with |minus R, recover, and most of your text is back. |Then you save, and delete the second file. The same file can save you, or betray you. It depends on where it lies.", "Know your safety copies"))

L.doubts(
  ("Which one should I learn?", [B("nano", -4.6, 2.4, "0.1", (5.4, 1.7, 0.9), "green", mono=True, sub="today", hot=["0.1"]), B("vim", 4.6, 2.4, "0.2", (5.4, 1.7, 0.9), "violet", mono=True, sub="the basics, for every server", hot=["0.2"]), T("i   Esc   :wq   :q!", 0, 0.0, "0.3", 0.85, "amber", mono=True)], "green",
    ("Which one should I learn? |Work with nano today. But |learn the basics of vim. On many small systems, vi is the only editor there. |These four are enough to survive.", "")),
  ("It says: readonly", [B("$ nano /etc/hosts", -4.4, 2.4, "0", (8.0, 1.4, 0.9), "red", mono=True), T("not writable", -4.4, 1.0, "0.1", 0.65, "red"), B("$ sudo nano /etc/hosts", 4.6, 2.4, "0.2", (8.6, 1.4, 0.9), "green", mono=True, h=0.52, hot=["0.2"])], "red",
    ("I can read the file, but I can't save it. Why? |It belongs to root, and you may only read it. |Open it with sudo, if the machine is yours. More about this in lesson twenty four.", "")),
  ("Vim says: swap file already exists", [B("window 1", -5.0, 2.6, "0.1", (5.0, 1.4, 0.9), "blue", sub="still open?"), B("a crash", 0.6, 2.6, "0.2", (4.4, 1.4, 0.9), "red", sub="last time?"), T("Q = quit, and look first", 0, 0.6, "0.3", 0.7, "green"), T("R = recover the text", 0, -0.7, "0.3", 0.55, "amber", d=10)], "amber",
    ("Vim warns me, a swap file already exists. What does it want? There are two reasons. |The file is open in another window. |Or vim crashed the last time. |Press Q, and look first. If it was a crash, press R, and get your text back.", "")),
  ("I pressed Ctrl + S, and all is frozen", [B("Ctrl + S", -4.6, 2.4, "0.1", (5.6, 1.5, 0.9), "red", mono=True, sub="stop the output"), B("Ctrl + Q", 4.6, 2.4, "0.2", (5.6, 1.5, 0.9), "green", mono=True, sub="go on", hot=["0.2"]), T("an old rule of terminals", 0, 0.2, "0.1", 0.55, "soft")], "blue",
    ("I pressed control S to save, and everything is frozen! |In many terminals, control S means, stop the output. It's older than your computer. |Press control Q, and it goes on. Nothing is lost.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("vim: you broke something. Leave, save nothing", 0, 2.8, "0", 0.6, until="1.0"), key("Esc", -3.0, 0.8, "0.1", "red", 2.6, until="1.0"), key(":q!", 1.0, 0.8, "0.1", "amber", 3.4, until="1.0", d=10), key("Enter", 5.0, 0.8, "0.1", "blue", 2.6, until="1.0", d=20),
    T("nano: save and leave", 0, 2.8, "1", 0.8, until="2.0"), key("Ctrl O", -2.8, 0.8, "1.1", "green", 4.4, until="2.0"), key("Ctrl X", 2.8, 0.8, "1.1", "red", 4.4, until="2.0", d=12),
    T("you type  dd  in vim, and a line is gone", 0, 2.8, "2", 0.6), T("normal mode:  d d  = cut the line", 0, 1.2, "2.1", 0.65, "violet"), key("u", 0, -0.6, "2.2", "green", 2.0, sub="undo", hot=["2.2"])]),
  "Your turn. Question one. You've broken something in vim, and want to leave without saving. |Escape, colon, Q, exclamation mark, enter.",
  "Question two. How do you save and leave in nano? |Control O, and control X.",
  "Question three. You wanted to write a word with two D's in vim, and a whole line disappears. What happened? |You were in the normal mode, and there, D D is a command. |Press U, and it's back.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="copy", color="amber", at="0.1", lines=["you change the", "memory, then save"]), dict(big="nano", color="green", at="0.2", lines=["the keys are", "on the screen"]), dict(big="i / Esc", color="violet", at="0.3", lines=["write, or", "give commands"]), dict(big=":wq", color="blue", at="0.4", lines=["write", "and quit"])]),
  "Let us put it together. |An editor changes a copy, until you save. |Nano shows you its keys. |Vim has two modes. I to write, escape for commands. |And colon W Q brings you out.",
  "Now open a small file in vim, write one line, and get out again. Do it three times, and you'll never be afraid of it.")
L.scene("end", "", dict(type="end", next="Inodes, hard links and soft links"),
  "In the last lessons, we've often talked about a number, and a card behind every file. It's time to meet them properly. One file with two names? That's the next video. See you there.")
L.save()
