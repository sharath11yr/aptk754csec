"""Linux 02 - What really happens when you type a command: from the key to the disk and back to the screen."""
from lesson import Lesson
L = Lesson(__file__, "lx02", "What happens when you type a command?", dict(
  title="What Really Happens When You Type a Linux Command? | Linux for Cyber Security 02",
  playlist="Linux for Cyber Security",
  description="""You type ls, press Enter, and the answer is there. But what happened in between? We follow one command inside the machine, step by step, in 3D: from the key under your finger, to the disk, and back to the screen.

In this lesson:
- The journey of one key press
- How the shell cuts your line into command, option and argument
- PATH: how the shell finds the program on the disk
- fork and exec: how a new program is born, works and ends
- Real applications: a shop scanner, one wrong command that stopped a big part of the internet, and how defenders catch an attacker by one command
- Four common doubts, and three practice questions

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(scene="t", at=0.9, lines=["PRESS ENTER", "THEN WHAT?"], items=[dict(k="keys", names=["L", "S", "Enter"], pos=[-3.4, -0.9, 0], rot=[0.85, 0.18, 0], s=1.35, at="0", press=[None, None, "0"], keep=400), *[dict(k="block", t=t, pos=[6.0, 1.7 - i * 1.5, 0], size=[4.6, 1.2, 0.7], color=c, at="0") for i, (t, c) in enumerate([("kernel", "amber"), ("shell", "green"), ("new program", "blue")])], *[dict(k="wire", pts=[[6.0, 1.05 - i * 1.5, 0.2], [6.0, 0.95 - i * 1.5, 0.2], [6.0, 0.8 - i * 1.5, 0.2]], at="0", color="amber", r=0.1) for i in range(2)]]),
  tags=["linux", "linux command", "linux shell", "what happens when you type a command", "fork exec", "linux path", "linux for beginners", "bash", "cyber security course", "linux process"]))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.0)], at=at, color=color, **k)
P = "asha@lab:~$"
line = lambda t, at, **k: dict(t=t, at=at, **k)
cmd = lambda t, at, **k: dict(t=t, p=P, at=at, type=True, **k)
lap = lambda lines, at="0", x=0, y=-1.7, s=1.12, **k: dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 56), lines=lines, **k)

L.scene("hook", "", dict(type="stage", acc="green", items=[
    lap([cmd("ls", "0.1"), line("notes  photo.jpg  report.txt", "0.2", color="green"), line("", "0.3", p=P)], s=1.08, y=-2.0, until="1.0"),
    T("the time of one blink", 0, 4.0, "0.3", 0.8, "amber", until="1.0"),
    *[B(t, x, y, "1", (4.4, 1.3, 0.7), c, d=i * 9, hot=["1.3"]) for i, (t, x, y, c) in enumerate([("keyboard", -5.6, 2.4, "steel"), ("kernel", 0, 2.4, "amber"), ("shell", 5.6, 2.4, "green"), ("a new program", 5.6, -0.6, "blue"), ("disk", 0, -0.6, "steel"), ("screen", -5.6, -0.6, "violet")])],
    *[W(p, "1.1", "green", d=i * 7) for i, p in enumerate([[[-3.3, 2.4, 0], [-2.8, 2.4, 0.1], [-2.3, 2.4, 0]], [[2.3, 2.4, 0], [2.8, 2.4, 0.1], [3.3, 2.4, 0]], [[5.6, 1.7, 0], [5.6, 0.9, 0.1], [5.6, 0.1, 0]], [[3.3, -0.6, 0], [2.8, -0.6, 0.1], [2.3, -0.6, 0]], [[-2.3, -0.6, 0], [-2.8, -0.6, 0.1], [-3.3, -0.6, 0]]])]]),
  "Look at this. |Two letters. L, S. Enter. And |the names of the files are there. It took |less time than the blink of an eye.",
  "But in that blink, your command |travelled through the whole computer. A new program was born. It did its work. And it |ended. Today we slow down that blink, and |walk with the command, from the key under your finger, to the disk, and back to the screen.")
L.scene("title", "", dict(type="title", text="You type a command. Then?", n=2, at="0.1", size=0.78),
  "Hello, and welcome back. Lesson two. What really happens |when you type a command.")

L.scene("key", "Step 1: the key", dict(type="stage", acc="violet", items=[
    dict(k="keys", names=["L", "S", "Enter"], pos=[-4.6, -0.9, 0], s=0.92, at="0", press=["0.1"], keep=20),
    G("number 38", -5.8, 1.0, "1.1", "amber", s=0.9, to=[dict(at="1.2", pos=[1.1, 3.1, 1.0], len=36)], until="1.3"),
    B("Kernel", 4.2, 2.7, "1.2", (4.6, 1.5, 0.7), "amber", sub="number 38 = the letter l", hot=["1.2", "1.3"]),
    G("l", 1.0, 2.7, "1.3", "green", s=1.0, to=[dict(at="1.4", pos=[1.0, 0.6, 1.0], len=26), dict(at="2.1", pos=[1.0, -1.6, 1.0], len=26)]),
    W([[4.2, 1.9, 0], [4.2, 1.7, 0.1], [4.2, 1.4, 0]], "1.4"), B("Shell", 4.2, 0.6, "1.4", (4.6, 1.5, 0.7), "green", sub="reads your line", hot=["1.4", "2.1"]),
    W([[4.2, -0.2, 0], [4.2, -0.4, 0.1], [4.2, -0.7, 0]], "2.1"), B("Screen", 4.2, -1.5, "2.1", (4.6, 1.5, 0.7), "violet", sub="only now you see the l", hot=["2.1"])]),
  "Step one. You press |the key L. What leaves the keyboard? You may think, a letter. But a keyboard doesn't know letters.",
  ("It only sends |a number. The key at this place was pressed. On a Linux machine, the key L is number thirty eight. The number reaches |the kernel. The kernel looks in a table, and says, on this keyboard, thirty eight is |a small l. Then it gives the letter to |the shell, the program that waits for your line.", "The keyboard sends a number. The computer makes it a letter."),
  "And now something surprising. The letter goes |back to the screen. Only now you see it. So the l on your screen did not come from your finger directly. It went into the computer, and came back.")
L.scene("proof", "Can we prove it?", dict(type="stage", acc="violet", items=[
    lap([cmd("sudo ls", "0", d=8), line("[sudo] password for asha:", "0.1", color="soft")], x=-3.2, s=1.05), dict(k="keys", names=["•", "•", "•"], pos=[5.4, -0.8, 0], s=0.8, at="0.1", press=["0.2", "0.3", "1.1"], keep=14),
    T("keys go in", 5.4, 1.5, "0.2", 0.62, "green"), T("nothing comes back", 5.4, 2.5, "1.1", 0.62, "red")]),
  "Can we prove it? Yes. Think of the moment when |Linux asks for your password. You press |the keys, |and nothing appears. No letters, no stars.",
  ("Beginners think that the keyboard is broken. It isn't. The letters go in, but |nobody sends them back to the screen. It is done on purpose, so a person behind you can't even count the letters.", "Password: the letters go in, but nothing is sent back"))

L.scene("enter", "Step 2: Enter, and the line is cut", dict(type="stage", acc="green", items=[
    lap([cmd("ls -l /home", "0.1")], s=1.02, y=-1.9, until="1.0"), T("now a longer one", 0, 3.7, "0", 0.7, "green", until="0.2"), T("the shell waits for Enter", 0, 3.7, "0.2", 0.7, "amber", until="1.0"),
    B("ls -l /home", 0, 3.0, "1", (7.0, 1.3, 0.7), "green", mono=True, until="1.1"),
    B("ls", -5.6, 1.5, "1.1", (3.6, 1.8, 0.8), "green", mono=True, hot=["1.2"]), B("-l", 0, 1.5, "1.1", (3.6, 1.8, 0.8), "amber", d=6, mono=True, hot=["1.3"]), B("/home", 5.6, 1.5, "1.1", (3.6, 1.8, 0.8), "blue", d=12, mono=True, hot=["1.4"]),
    T("command", -5.6, -0.1, "1.2", 0.72, "green"), T("what to do", -5.6, -1.0, "1.2", 0.52, "soft"), T("option", 0, -0.1, "1.3", 0.72, "amber"), T("how to do it", 0, -1.0, "1.3", 0.52, "soft"), T("argument", 5.6, -0.1, "1.4", 0.72, "blue"), T("on which thing", 5.6, -1.0, "1.4", 0.52, "soft"),
    B("ls-l", -3.2, -2.3, "2.1", (3.2, 1.0, 0.6), "red", mono=True), T("one unknown word", 1.6, -2.3, "2.1", 0.6, "red")]),
  "Step two. Now I type |a longer one. While you type, the shell does almost nothing. It is |waiting for one key. Enter.",
  ("When Enter comes, the shell takes the line and |cuts it at the spaces. Three pieces. The first piece is always |the command. What to do. Then |the option. How to do it. Here, l means long, show the details. And |the argument. On which thing. Here, the folder home.", "Command: what. Option: how. Argument: on which thing."),
  "That's why the space matters so much. If you forget it, |the shell sees one single word, ls dash l, and no such command exists.")

L.scene("path", "Step 3: where is the program?", dict(type="stage", acc="amber", items=[
    G("ls", 0, 1.4, "0", "green", s=1.4, until="1.0"), T("a word? a button?", 0, -0.1, "0", 0.62, "soft", until="0.1"), T("a file on the disk", 0, -0.1, "0.1", 0.72, "amber", until="1.0"),
    T("PATH", -6.6, 3.5, "1.1", 0.95, "amber"), T("the list of folders to search", -1.4, 3.45, "1.1", 0.55, "soft"),
    *[B(t, 0.6, y, "1.1", (7.4, 1.25, 0.7), c, d=i * 9, mono=True, hot=[h]) for i, (t, y, c, h) in enumerate([("/usr/local/bin", 1.9, "steel", "1.2"), ("/usr/bin", 0.3, "green", "1.3"), ("/bin", -1.3, "steel", "2.2")])],
    G("ls ?", -5.6, 1.9, "1.2", "blue", to=[dict(at="1.3", pos=[-5.6, 0.3, 1.0], len=20)], until="2.0"),
    G("sl ?", -5.6, 1.9, "2.1", "red", to=[dict(at="2.2", pos=[-5.6, -1.3, 1.0], len=24)]),
    T("no", 5.5, 1.9, "1.2", 0.75, "red"), T("found", 6.0, 0.3, "1.3", 0.75, "green", until="2.1"), T("no", 5.5, 0.3, "2.2", 0.75, "red"), T("no", 5.5, -1.3, "2.2", 0.75, "red", d=14), T("command not found", 0.6, -2.7, "2.3", 0.75, "red")]),
  "Step three. The shell knows the word, ls. But what is ls? It's not magic inside the shell. It is a normal |file on the disk. A small program. So the shell must find it.",
  ("But your disk has thousands of folders. Searching all of them would be slow. So the shell keeps |a short list of folders, called PATH. It goes in order. First folder. |Is ls here? No. Next folder. |Yes. Found. It stops, and it remembers the place for next time.", "PATH = the folders where the shell looks for programs"),
  "Now you can understand the most famous error in Linux. You type a |wrong name, sl. The shell looks in the first folder, |the second, the last. Nowhere. So it says, |command not found. It simply means, I looked in all the folders of my list, and there is no file with this name.")

L.scene("born", "Step 4: a new program is born", dict(type="stage", acc="blue", items=[
    B("Shell", -4.6, 1.6, "0", (4.4, 2.0, 1.0), "green", sub="process 2001", hot=["0", "3.1"]), T("?", 2.0, 1.6, "0", 1.6, "soft", until="1.1"),
    B("Kernel", 0, -2.0, "0.1", (13.6, 1.2, 1.0), "amber", hot=["1.1", "2.1"]),
    G("copy me", -4.6, 0.1, "1.1", "amber", s=0.9, to=[dict(at="1.1", d=8, pos=[-4.6, -1.7, 1.0], len=26)], until="1.2"),
    W([[-2.3, 1.6, 0], [0.9, 2.2, 0.2], [2.3, 1.6, 0]], "1.2", "green"), T("fork", 0, 2.7, "1.3", 0.7, "green"),
    B("Shell copy", 4.6, 1.6, "1.2", (4.4, 2.0, 1.0), "green", sub="process 2002", until="2.2"),
    G("make me ls", 4.6, 0.1, "2.1", "amber", s=0.9, to=[dict(at="2.1", d=8, pos=[4.6, -1.7, 1.0], len=26)], until="2.2"),
    B("ls", 4.6, 1.6, "2.2", (4.4, 2.0, 1.0), "blue", sub="process 2002", hot=["2.2"]), T("exec", 4.6, 3.3, "2.3", 0.7, "blue"), T("waiting...", -4.6, 3.3, "3.1", 0.65, "soft")]),
  "Step four. This is the most beautiful part. The shell found the file. But the shell can't start a program alone. Who can? |Only the kernel. And Linux does it in a strange way. In two steps.",
  ("First, the shell asks the kernel, |please make a copy of me. And the kernel does. Now there are |two shells, one next to the other. Each one has its own number, a process number. This step is called |fork, like a road that becomes two.", "fork: one process becomes two"),
  ("Then the copy asks the kernel, |please throw away what is inside me, and put ls in its place. In one moment, |the copy becomes ls. The number stays the same, but now a different program lives there. This step is called |exec.", "exec: the copy becomes the new program"),
  "And why not simply turn the shell itself into ls? Because then, when ls ends, your shell is gone, and your terminal closes. So the copy does the work, and the real shell |waits. Quietly.")

L.scene("work", "Step 5: the program works, and ends", dict(type="stage", acc="blue", items=[
    lap([cmd("ls", "0", d=2), line("notes  photo.jpg  report.txt", "1.2", color="green"), line("", "2.3", p=P)], x=-4.4, y=-1.8, s=0.92, fs=46),
    B("ls", 4.6, 3.3, "0", (5.4, 1.2, 0.7), "blue", until="2.1", hot=["0.1", "1.1"]), B("Kernel", 4.6, 1.2, "0", (5.4, 1.2, 0.7), "amber", d=8, hot=["0.2", "1.2"]), dict(k="disk", pos=[4.6, -1.5, 0], s=1.25, at="0.2", hot=["0.2", "0.3"]),
    G("names?", 2.7, 3.3, "0.1", "amber", s=0.8, to=[dict(at="0.2", pos=[2.7, 1.2, 1.0]), dict(at="0.3", pos=[2.7, -1.2, 1.0])], until="0.4"),
    G("3 names", 6.4, -1.2, "0.4", "green", s=0.8, to=[dict(at="0.4", d=8, pos=[6.4, 3.3, 1.0], len=30), dict(at="1.2", pos=[1.0, 0.8, 1.0], len=26)], until="2.0"),
    T("a b c", 7.9, 3.9, "1.1", 0.5, "soft", until="2.0"), G("0", 4.6, 3.3, "2.1", "green", s=1.2, to=[dict(at="2.2", pos=[-6.6, 3.3, 1.0], len=30)]), T("0 = all went well", -4.0, 3.3, "2.2", 0.6, "green")]),
  "Step five. Now ls is alive. It must know |the names in this folder. But remember lesson one. No program touches the disk alone. So it asks |the kernel. The kernel |reads the folder from the disk, and |gives the names back.",
  "Ls puts the names |in order, A, B, C. And to show them, it asks the kernel again. |Please write this to the screen. And there it is. The answer that you see.",
  ("The work is done. So the program |ends. But it leaves one small number for the shell. |Zero. Zero means, all went well. Any other number means, there was a problem. The shell wakes up, |shows the prompt again, and waits for your next command.", "Every program ends with a number. 0 = all went well."))

ST = [("keyboard", -6.6, 2.6, "steel"), ("kernel", -2.2, 2.6, "amber"), ("shell", 2.2, 2.6, "green"), ("PATH", 6.6, 2.6, "amber"), ("fork + exec", 6.6, -0.4, "green"), ("ls", 2.2, -0.4, "blue"), ("kernel + disk", -2.2, -0.4, "amber"), ("screen", -6.6, -0.4, "violet")]
STOP = ["0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7", "0.8"]
L.scene("whole", "The whole journey", dict(type="stage", acc="green", items=[
    *[B(t, x, y, "0", (3.7, 1.4, 0.8), c, d=i * 4, hot=[STOP[i]]) for i, (t, x, y, c) in enumerate(ST)],
    *[W([[ST[i][1] + (1.9 if i < 3 else 0 if i == 3 else -1.9), ST[i][2] - (0.8 if i == 3 else 0), 0], [(ST[i][1] + ST[i + 1][1]) / 2, (ST[i][2] + ST[i + 1][2]) / 2, 0.05], [ST[i + 1][1] - (1.9 if i < 3 else 0 if i == 3 else -1.9), ST[i + 1][2] + (0.8 if i == 3 else 0), 0]], STOP[i + 1], "green") for i in range(7)],
    G("ls", ST[0][1], ST[0][2] + 1.15, "0.1", "green", s=0.9, z=0.8, to=[dict(at=STOP[i], pos=[ST[i][1], ST[i][2] + (1.15 if i < 4 else -1.15), 0.8], len=16) for i in range(1, 8)]), T("start", -6.6, 1.45, "0.1", 0.5, "soft"), T("end", -6.6, 0.7, "0.8", 0.5, "soft")]),
  "Now watch the whole journey, without a stop. |The key sends a number. |The kernel makes it a letter. |The shell waits for Enter, and cuts the line. |PATH tells where the program is. |Fork and exec give it life. |Ls runs. |The kernel reads the disk. And |the screen shows the answer.",
  "This is the same for almost every command that you'll learn in this course. Learn this road once, and Linux stops being magic.")

L.scene("see", "See it with your own eyes", dict(type="stage", acc="amber", items=[
    lap([cmd("strace -f bash -c 'ls; true'", "0.1"), line("clone(...) = 8959", "1.1", color="soft", hl="1.1"), line('execve("/usr/bin/ls", ["ls"]...', "1.2", color="soft", hl="1.2"), line("getdents64(3, 5 entries...", "1.3", color="soft", hl="1.3"), line('write(1, "notes\\nphoto.jpg\\n...', "1.4", color="soft", hl="1.4"), line("exit_group(0)", "1.5", color="soft", hl="1.5")], x=-3.0, s=1.22, fs=44, y=-2.2),
    *[T(t, 6.0, 3.6 - i * 1.0, a, 0.58, c) for i, (t, a, c) in enumerate([("make a copy", "1.1", "green"), ("become ls", "1.2", "blue"), ("read the names", "1.3", "amber"), ("write to the screen", "1.4", "violet"), ("end, with 0", "1.5", "green")])]]),
  "Don't just believe me. Linux can show it to you. There is a tool called |s trace. It prints every question that a program asks the kernel. This is the real output. I only made it shorter.",
  ("Look. |Clone. That's our fork, the copy is made. |Exec v e, with the file ls. The copy becomes ls. |Get dents. Read the names of the folder. |Write. Show them on the screen. And |exit, with zero. Exactly the story we just told.", "strace shows every question a program asks the kernel"))

L.scene("ex", "Three small examples", dict(type="stage", acc="green", items=[
    lap([cmd("whoami", "0.1"), line("asha", "0.2", color="green")], x=-3.4, s=1.08, until="1.0"), T("find, copy, become, answer", 5.2, 2.4, "0.2", 0.5, "soft", until="1.0"), G("0", 5.2, 1.0, "0.3", "green", s=1.6, until="1.0"),
    lap([cmd("sl", "1.1"), line("sl: command not found", "1.2", color="soft"), cmd("echo $?", "1.3"), line("127", "1.4", color="amber")], at="1", x=-3.4, s=1.08, until="2.0"), T("no file, no copy of it", 5.2, 2.4, "1.2", 0.55, "soft", until="2.0"), G("127", 5.2, 1.0, "1.4", "red", s=1.6, until="2.0"),
    lap([cmd("sleep 5", "2.1"), line("", "2.4", p=P)], at="2", x=-3.4, s=1.08), B("sleep", 5.4, 2.7, "2.1", (3.6, 1.3, 0.7), "blue", sub="counts 5 seconds", hot=["2.2"], until="2.4"), B("Shell", 5.4, 0.4, "2.1", (3.6, 1.3, 0.7), "green", sub="waits", hot=["2.3"], until="2.4"), B("Shell", 5.4, 0.4, "2.4", (3.6, 1.3, 0.7), "green", sub="ready", hot=["2.4"])]),
  "Now three small examples. First, |who am I. The shell finds the file, makes a copy, the copy becomes who am I, and it prints |your user name. It ends with |zero.",
  "Second, a wrong name. |S, L. The shell finds no file. |Command not found. And we can ask for the number of the last command. |Echo, dollar, question mark. |One hundred twenty seven. That is the number for, not found.",
  "Third, |sleep five. This program does only one thing. |It waits five seconds. And look at your prompt. It's not there. Why? Because |the shell is waiting for its child. After five seconds, sleep ends, and |the prompt comes back. Now you've seen the waiting with your own eyes.")

L.scene("app1", "Real application 1: the scanner in a shop", dict(type="stage", acc="violet", items=[
    dict(k="scanner", pos=[-6.4, 0.3, 0], s=1.0, at="0", on="0.2", off="1.1"), dict(k="packet", pos=[-1.2, 0.6, 0], s=0.95, at="0.1"),
    *[G(c, -6.4, 2.6, "1.1", "amber", d=i * 7, s=0.75, to=[dict(at="1.1", d=i * 7 + 6, pos=[3.4 + i * 0.75, 3.4, 0.6], len=24)], until="1.3") for i, c in enumerate("8901234")],
    lap([line("scan the next item:", "1", color="soft"), line("8901234", "1.2", color="green"), line("Biscuits      Rs 20", "1.3", color="amber")], at="1", x=5.0, y=-1.9, s=0.9, title="shop billing", fs=62), T("Enter", 5.0, 3.4, "1.3", 0.8, "green")]),
  "Where is this used in real life? Application one. Next time you're in a shop, look at |the scanner. The person points it at the bar code. |Beep. The price is on the screen. How?",
  ("Many of these scanners tell the computer, I am a keyboard. They read the bar code, and |type the digits, one after the other. Much faster than any finger. Then they press |Enter by themselves. And the billing program |takes the line, exactly like our shell. A key, a line, and Enter. Nothing more.", "To the computer, the scanner is a very fast keyboard"))
L.scene("app2", "Real application 2: one wrong input", dict(type="stage", acc="red", items=[
    lap([line("remove servers: a few", "0", color="soft"), line("really removed: too many", "1.2", color="amber", hl="1.2")], x=-5.0, y=-1.9, s=0.86, title="example, not the real command", fs=56),
    *[dict(k="rack", pos=[1.3 + (i % 4) * 2.1, 2.5 - (i // 4) * 3.3, -0.5], s=0.52, at="0" if i < 4 else "0.1", d=(12 + i * 7) if i < 4 else (i - 4) * 4, **({"until": "1.2"} if i not in (3, 7) else {})) for i in range(8)],
    T("28 February 2017", -5.0, 3.6, "0.2", 0.62, "soft"), T("websites stop for hours", 4.4, -2.6, "2.1", 0.62, "red"), T("too much? stop.", 3.2, 0.7, "2.3", 0.8, "green")]),
  "Application two. A true story. Big companies keep |thousands of servers, and engineers manage them with commands. On |the twenty eighth of February, twenty seventeen, an engineer at Amazon wanted to remove a few servers.",
  "The command was right. But |one input was wrong. The argument, the third piece. And |a much larger set of servers was removed.",
  ("Many websites and apps |had problems for about four hours. And what did Amazon do after that? They changed the tool. Now it removes servers slowly, and |it |refuses to go below a safe number. So remember. The computer does what you type, not what you mean. Read the line once more, before you press Enter.", "The computer does what you type, not what you mean"))
L.scene("app3", "Real application 3: how defenders catch an attacker", dict(type="stage", acc="blue", items=[
    B("web server", -5.4, 2.6, "0", (4.4, 1.5, 0.8), "green", sub="nginx", hot=["0.1", "2.2"]), T("normal day", -5.4, 3.95, "0.1", 0.55, "soft", until="1.1"), B("web page", 0.2, 2.6, "0.1", (4.0, 1.5, 0.8), "steel"), W([[-3.1, 2.6, 0], [-2.5, 2.6, 0.1], [-1.9, 2.6, 0]], "0.1", "green"),
    B("shell", -5.4, -0.2, "1.2", (4.4, 1.5, 0.8), "red", hot=["1.2"]), W([[-5.4, 1.8, 0], [-5.4, 1.2, 0.1], [-5.4, 0.6, 0]], "1.2", "red"), B("whoami", 0.2, -0.2, "1.3", (4.0, 1.5, 0.8), "red", mono=True, hot=["1.3"]), W([[-3.1, -0.2, 0], [-2.5, -0.2, 0.1], [-1.9, -0.2, 0]], "1.3", "red"),
    B("kernel", 6.2, 2.6, "2.1", (3.8, 1.5, 0.8), "amber", sub="sees every exec", hot=["2.1"]), W([[2.3, -0.1, 0], [4.0, 0.6, 0.3], [5.6, 1.8, 0]], "2.1", "amber"), B("ALARM", 6.2, -0.4, "2.3", (3.8, 1.7, 0.8), "red", hot=["2.3"], on="2.3"), W([[6.2, 1.8, 0], [6.2, 1.2, 0.1], [6.2, 0.6, 0]], "2.3", "red")]),
  "Application three. Now you think like a defender. On a normal day, |a web server reads files, and sends pages. That's all. It has no reason to open a shell and type commands.",
  "But one day, there is a hole in the website, and an attacker gets in. What does he do first? He doesn't know where he is. So the web server suddenly |starts |a shell, and the shell runs |who am I.",
  ("And now remember step four. No program can start without the kernel. So a security tool watches |every exec at the kernel. It sees the parent and the child. |The web server is the parent of who am I? That never happens. |Alarm. One small command, and the attacker is seen.", "Every start of a program can be watched, and recorded"))

L.doubts(
  ("How can all this be so fast?", [T("one second", -6.2, 3.0, "0", 0.7, "soft"), B("", 0, 1.9, "0", (15.4, 0.5, 0.6), "steel"), dict(k="block", t="", pos=[-7.6, 1.9, 0.35], size=[0.2, 1.0, 0.6], color="amber", fill="#f2b24a", at="0.2", hot=["0.2"]), T("your ls: a few thousandths", -4.4, 0.8, "0.2", 0.62, "amber"), dict(k="ram", pos=[3.6, -1.2, 0], s=1.2, at="0.3", label="kept in memory", lp=[0, -0.95, 1.4], lh=0.55)], "amber",
    ("So many steps. How can it be so fast? This bar is |one second. A small command like ls needs only |a few thousandths of it. A processor does billions of small steps in a second. And what was read once from the disk, the kernel |keeps in memory. So the second time is even faster.", "")),
  ("Is every command a file?", [B("Shell", -4.6, 1.2, "0", (4.4, 2.6, 1.0), "green", sub="folder: /home/asha"), G("cd /tmp", -4.6, 3.5, "0.1", "amber", to=[dict(at="0.1", d=16, pos=[-4.6, 2.55, 1.0], len=20)]), B("copy", 4.6, 1.2, "0.2", (4.4, 2.6, 1.0), "blue", sub="folder: /tmp", until="0.3"), T("the copy moves, and ends", 4.6, -0.8, "0.2", 0.52, "soft", until="0.3"), T("cd lives inside the shell", 3.4, 1.4, "0.3", 0.72, "green"), T("type cd  tells you", 3.4, 0.3, "0.4", 0.58, "soft")], "green",
    ("Is every command a file on the disk? No. Think of |c d, change folder. If a copy did it, |the copy would move to the new folder, and then end. Your own shell would still stand in the old place. So c d |lives inside the shell. If you want to know, ask. |Type, space, c d. Linux answers, it's a shell builtin.", "")),
  ("Are ls and LS the same?", [lap([cmd("ls", "0", d=4), line("notes  photo.jpg", "0", d=22, color="green"), cmd("LS", "0.1"), line("LS: command not found", "0.2", color="amber")], x=-3.2, s=1.1), B("ls", 5.6, 2.6, "0.3", (3.0, 1.3, 0.7), "green", mono=True), B("LS", 5.6, 0.7, "0.3", (3.0, 1.3, 0.7), "red", d=10, mono=True), T("two different names", 5.6, -0.7, "0.3", 0.55, "soft")], "violet",
    ("Is l s in small letters the same as |L S in capitals? No. |Command not found. For Linux, a small letter and a capital letter are |two different characters. So these are two different names. Almost all Linux commands use small letters.", "")),
  ("What if a command never ends?", [lap([cmd("sleep 1000", "0", d=2), line("^C", "0.2", color="amber"), line("", "0.3", p=P)], x=-3.4, s=1.08), dict(k="keys", names=["Ctrl", "C"], pos=[5.4, -0.7, 0], s=0.85, at="0.1", press=["0.2", "0.2"], keep=24), B("sleep", 5.4, 2.6, "0", (3.6, 1.3, 0.7), "blue", until="0.3"), T("ended", 5.4, 2.6, "0.3", 0.8, "green")], "red",
    ("What if a command never ends, and my prompt doesn't come back? Don't close the window. Hold |control, and press C. |The kernel tells the program, please stop. The program ends, the shell wakes up, and |your prompt is back. Nothing is broken.", "")))

L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    B("cat", -5.4, 1.6, "0", (3.4, 1.6, 0.8), "green", mono=True, until="2.0"), B("-n", 0, 1.6, "0", (3.4, 1.6, 0.8), "amber", d=6, mono=True, until="2.0"), B("notes.txt", 5.4, 1.6, "0", (4.0, 1.6, 0.8), "blue", d=12, mono=True, until="2.0"), T("command", -5.4, 0.1, "0.1", 0.6, "green", until="1.0"), T("option", 0, 0.1, "0.2", 0.6, "amber", until="1.0"), T("argument", 5.4, 0.1, "0.3", 0.6, "blue", until="1.0"),
    T("who does the work?", 0, -0.6, "1", 0.8, "soft", until="1.1"), B("the copy", 0, -0.7, "1.1", (4.4, 1.3, 0.8), "blue", until="2.0"), T("the shell only waits", 0, -2.0, "1.2", 0.6, "soft", until="2.0"),
    G("127", 0, -0.8, "2", "red", s=1.7), T("not found: check the spelling", 0, -2.2, "2.1", 0.66, "amber")]),
  "Your turn. Question one. Cat, dash n, notes dot text. Name the three pieces. Think. |The command, |the option, and |the argument.",
  "Question two. When this command runs, who does the work, the shell, or somebody else? It is |the copy, which became cat. The shell |only waits.",
  "Question three. A command ends with the number one hundred twenty seven. What went wrong? |The shell didn't find a program with that name. So check the spelling first.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="Line", color="green", at="0.1", lines=["Enter sends it,", "spaces cut it"]), dict(big="PATH", color="amber", at="0.2", lines=["folders where", "programs are", "searched"]), dict(big="fork", color="blue", at="0.3", lines=["a copy", "is made"]), dict(big="exec", color="violet", at="0.4", lines=["the copy", "becomes the", "program"]), dict(big="0", color="green", at="0.5", lines=["the end:", "all went well"])]),
  "Let us put it together. |Enter sends the line, and the spaces cut it. |PATH tells where to look. |Fork makes a copy. |Exec turns the copy into the program. And at the end, |zero means, all went well.",
  "Now open a terminal, or any free Linux terminal in your browser. Type sleep five. And while the prompt is missing, tell yourself the story of what is happening inside.")
L.scene("end", "", dict(type="end", next="Terminal, shell and prompt"),
  "Today I said terminal, shell and prompt, as if they were one thing. They're not. In the next video, we take them apart, and look at each one. See you there.")
L.early("path.1", "born.1", "work.1")
L.save()
