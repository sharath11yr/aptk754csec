"""Linux 05 - How Linux starts: from the power button to the login, as a relay race."""
from lesson import Lesson
L = Lesson(__file__, "lx05", "How Linux starts", dict(
  title="How Linux Starts: From Power Button to Login | Linux for Cyber Security 05",
  playlist="Linux for Cyber Security",
  description="""You press the power button, and a few seconds later there is a login. What happened in between? In this lesson we stop the film at every step: firmware, GRUB, kernel, initramfs, systemd and login. One relay race, six runners, and you will understand every line that runs over the screen.

In this lesson:
- Why the processor knows nothing when the power comes on
- What GRUB really does
- The puzzle of the kernel: the driver for the disk is on the disk
- systemd, the first program, number 1
- How to see what makes your start slow
- Real applications: the rear camera of a car, how a phone checks itself while it starts, and the day 8.5 million computers could not start
- Four common doubts, and three practice questions

Commands in this lesson: systemd-analyze, systemd-analyze blame.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["6 RUNNERS", "1 START"], items=[dict(k="block", t=t, pos=[-6.4 + i * 2.56, -0.6 + (i % 2) * 0.0, 0], size=[2.35, 2.2, 0.8], color=c, at="0", d=0) for i, (t, c) in enumerate([("chip", "steel"), ("GRUB", "amber"), ("kernel", "green"), ("initrd", "blue"), ("systemd", "violet"), ("login", "green")])] + [dict(k="tag", t="power on", pos=[-6.4, 1.2, 1], at="0", color="amber", s=1.0)]),
  tags=["linux", "linux boot process", "grub", "systemd", "initramfs", "linux kernel", "how linux starts", "linux for beginners", "boot process", "cyber security course"]))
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
RUN = [("firmware", "steel"), ("GRUB", "amber"), ("kernel", "green"), ("initramfs", "blue"), ("systemd", "violet"), ("login", "green")]
X = [-7.25 + i * 2.9 for i in range(6)]
def track(n, at="0", y=3.3):  # the race, small, above the picture: runner n has the baton
    return [*[B(t, x, y, at, (2.6, 0.8, 0.4), c if i == n else "steel", hold=9999, hot=[at] if i == n else []) for i, ((t, c), x) in enumerate(zip(RUN, X))]]
L.scene("hook", "", dict(type="stage", acc="green", items=[
    lap([line("[  OK  ] Mounted  /boot", "0.1"), line("[  OK  ] Started  Network", "0.1", d=6), line("[  OK  ] Started  Login service", "0.1", d=12), line("[  OK  ] Reached  Graphical", "0.1", d=18), line("lab login: _", "1.1", color="green")], x=-2.9, s=1.2, title="", fs=54),
    T("power on", 6.0, 2.6, "0", 0.8, "amber"), T("... ? ...", 6.0, 0.9, "0.1", 0.9, "soft"), T("login", 6.0, -0.8, "1.1", 0.8, "green")]),
  "You press the power button. Lines run over the screen, so fast that nobody can read them. |Mounted, started, okay, okay. And then, a login.",
  "Most people never ask what happened there. But if one day your computer stops in the middle, |only somebody who knows the steps can repair it. Let us stop the film, and look at every step.")
L.scene("title", "", dict(type="title", text="How Linux Starts", n=5, at="0.1"),
  "Lesson five. |How Linux starts, from the power button to the login.")
L.scene("race", "One picture: a relay race", dict(type="stage", acc="amber", items=[
    *[B(t, x, 1.4, f"0.{1 + i // 2}", (2.6, 1.7, 0.8), c, d=(i % 2) * 14, hot=[f"1.{i // 2 + 1}"]) for i, ((t, c), x) in enumerate(zip(RUN, X))],
    dict(k="wire", pts=[[-8.4, -0.4, 0], [0, -0.4, 0], [8.4, -0.4, 0]], at="0", color="steel", r=0.05),
    G("baton", X[0], -1.1, "0.4", "amber", s=0.9, to=[dict(at="1.1", d=22, pos=[X[1], -1.1, 1]), dict(at="1.2", pos=[X[2], -1.1, 1]), dict(at="1.2", d=26, pos=[X[3], -1.1, 1]), dict(at="1.3", pos=[X[4], -1.1, 1]), dict(at="1.3", d=22, pos=[X[5], -1.1, 1])])]),
  "Think of a relay race. There are |six runners. Nobody runs the whole way. |Each one does one part, and then |gives the baton to the next. If one falls, |the race stops exactly there.",
  ("These are our runners. |The firmware wakes the machine, and calls GRUB. |GRUB brings the kernel, and the kernel gets help from the init ram F S. |System D starts all the services, and at the end stands the login.", "Every step starts only the next one"))

L.scene("fw", "Runner 1: the firmware", dict(type="stage", acc="amber", items=[*track(0),
    dict(k="ram", pos=[-6.0, 0.3, 0], s=1.3, at="0"), T("memory: empty", -6.0, -1.0, "0.1", 0.6, "red"), dict(k="cpu", pos=[0, 0.1, 0], s=1.35, at="0"), T("knows one address", 0, -1.4, "0.2", 0.6), B("UEFI chip", 6.0, 0.4, "0.3", (3.8, 1.6, 0.9), "steel", hot=["0.3"], sub="on the board"), W([[1.8, 0.3, 0], [2.9, 0.7, 0.2], [4.0, 0.4, 0]], "0.3"),
    T("memory ok?  keyboard ok?  disk ok?", 0, 1.9, "1.1", 0.55, "green"), G("start file on the disk", 0, -2.5, "1.2", "amber", s=0.95)]),
  "The power comes on. And now the processor has a problem. |The memory is empty. There is no Linux, no program, nothing. So where does it begin? |It knows only one fixed address. And there sits |a small chip on the board, with a small program. That's the firmware. On new computers it is called U E F I, on old ones, BIOS.",
  "The firmware wakes up the parts. |Is the memory there? The keyboard? The disk? Then it looks on the disk for |one small start file, loads it, and gives the baton away.")
L.scene("grub", "Runner 2: GRUB, the boot loader", dict(type="stage", acc="amber", items=[*track(1),
    lap([line("GNU GRUB", "0", color="soft"), line("*Ubuntu", "0.1", color="green", hl="0.1"), line(" Advanced options for Ubuntu", "0.2"), line(" UEFI Firmware Settings", "0.2", d=8)], x=-4.1, y=-1.8, s=0.93, title="GRUB", fs=56),
    dict(k="disk", pos=[2.6, 0.8, 0], s=1.0, at="1"), dict(k="ram", pos=[7.0, 0.6, 0], s=1.0, at="1"), G("vmlinuz", 2.6, -0.8, "1.1", "green", s=0.85, to=[dict(at="1.1", d=26, pos=[7.0, -0.8, 1])]), G("initrd.img", 2.6, -1.9, "1.2", "blue", s=0.85, to=[dict(at="1.2", d=22, pos=[7.0, -1.9, 1])])]),
  "Runner two is GRUB, the boot loader. Sometimes you see it as a menu. |Which system do you want to start? This line. |And here you find older kernels. Remember this place, it can save you one day.",
  "Then GRUB does its real job. It takes two files from the disk, and puts them into the memory. |The kernel. Its file is called V M linuz. And |a second file, the init R D. Why a second one? You'll see in a moment. GRUB starts the kernel, and its work is finished.")
L.scene("kern", "Runner 3: the kernel wakes up", dict(type="stage", acc="green", items=[*track(2),
    B("kernel", 0, 0.9, "0", (5.4, 1.7, 1.0), "green", hot=["0.1", "0.3"]), *[dict(k=k, pos=[x, -1.2, 0], s=0.95, at=a) for k, x, a in [("cpu", -5.4, "0.1"), ("ram", 0, "0.2"), ("disk", 5.4, "0.3")]], *[W([[x * 0.35, 0, 0.3], [x * 0.8, -0.3, 0.4], [x, -0.8, 0]], a, "green") for x, a in [(-5.4, "0.1"), (0.01, "0.2"), (5.4, "0.3")]],
    T("driver?", 5.4, 0.6, "1.0", 0.75, "red"), T("the driver is on this disk", 5.2, -2.45, "1.1", 0.5, "red")]),
  "Now the kernel runs, the boss from lesson one. It looks around. |How many cores has the processor? |How much memory is there? Which devices? |And every device needs a driver. That's a small piece of code that knows how to talk to it.",
  "And here comes a funny puzzle. To read the disk, the kernel needs the driver for the disk. But |the driver is a file, on the disk. It's like a key that's locked inside the car. How would you solve it?")
L.scene("init", "Runner 4: the initramfs, a small suitcase", dict(type="stage", acc="blue", items=[*track(3),
    dict(k="block", t="", pos=[-4.6, 0.0, 0], size=[6.6, 3.4, 1.4], color="blue", glass=True, at="0.1"), T("initramfs, in the memory", -4.6, 2.05, "0.1", 0.5, "blue"), *[G(t, x, y, "0.2", c, s=0.72, d=i * 8, to=[dict(at="1.1", pos=[4.6, 0.55, 1.0], len=26)] if i == 0 else None) for i, (t, x, y, c) in enumerate([("disk driver", -4.6, 0.9, "amber"), ("small tools", -4.6, -0.1, "green"), ("password question", -4.6, -1.1, "violet")])],
    dict(k="disk", pos=[4.8, -0.6, 0], s=1.7, at="0", hot=["1.1"]), T("the real system", 4.8, -2.3, "1.2", 0.62, "green")]),
  "The answer is a small suitcase. |GRUB has already put it into the memory, together with the kernel. That was the second file, the init ram F S. In it is |what you need for the trip. The driver for the disk, some small tools. And if your disk is encrypted, also the program that asks for the password.",
  "The kernel opens the suitcase, |takes the driver, and now it can read the big disk. |The real system is found. The suitcase isn't needed any more, and the baton goes on.")
L.scene("sysd", "Runner 5: systemd, program number 1", dict(type="stage", acc="violet", items=[*track(4),
    B("systemd", -6.0, 0.4, "0", (3.8, 1.7, 1.0), "violet", sub="PID 1", hot=["0.1"]), *[B(t, 0.9, 1.7 - i * 1.25, "0.2", (4.6, 0.95, 0.6), c, d=i * 5, hot=["1.1"]) for i, (t, c) in enumerate([("network", "blue"), ("time", "steel"), ("log", "amber"), ("ssh", "green")])], *[W([[-4.0, 0.4, 0.2], [-2.7, 0.4 + (1.3 - i * 1.25) / 2, 0.3], [-1.5, 1.7 - i * 1.25, 0.2]], "0.2", "violet", r=0.045, d=i * 5) for i in range(4)],
    B("graphical", 6.4, 1.1, "1.2", (4.6, 1.1, 0.6), "green", mono=True, sub="with a desktop", hot=["1.2"]), B("multi-user", 6.4, -0.8, "1.3", (4.6, 1.1, 0.6), "steel", mono=True, sub="a server", hot=["1.3"])]),
  "Now the kernel starts one single program. On most systems it's called |system D. It gets the number one, and it's the mother of all others. It |starts the services, the helpers in the background. Network, time, log, S S H.",
  ("It doesn't wait for one after the other. |What doesn't depend on something else, starts at the same time. That's why the lines run so fast. And how does it know when it's finished? It has a target. |With a desktop, it's the graphical one. |On a server without screen, it's this one.", "[ OK ] = one more service is ready"))
L.scene("login", "Runner 6: the login", dict(type="stage", acc="green", items=[*track(5),
    lap([line("lab login: asha", "0.1", color="white"), line("Password:", "0.2"), line("asha@lab:~$", "0.3", color="green", hl="0.3")], x=-3.6, y=-2.1, s=0.96, title="tty1", fs=60), dict(k="person", pos=[4.6, 0.6, 0], color="blue", at="0", s=1.1), T("asha", 4.6, -1.1, "0.1", 0.6), dict(k="lock", pos=[7.4, 0.8, 0], at="0.2", s=1.1, color="amber"), T("finish", 6.0, -2.1, "0.3", 0.9, "green")]),
  "The last runner is the login. |Who are you? |What's your password? If both are right, Linux starts one program for you. |Your shell. And what do you see? The prompt, from lesson three. The race is over.")
L.scene("measure", "What makes my start slow?", dict(type="stage", acc="blue", items=[
    lap([cmd("systemd-analyze", "0.1", until="1.0"), line("2.1s (kernel)", "0.2", color="green", until="1.0"), line("+ 9.4s (userspace)", "0.2", d=8, color="amber", until="1.0"), line("= 11.5s", "0.2", d=16, color="white", until="1.0"), cmd("systemd-analyze blame", "1.0"), line("4.2s NetworkManager-wait...", "1.1", color="red", hl="1.1"), line("1.6s snapd.service", "1.1", d=10), line("0.7s ssh.service", "1.1", d=18)], x=-3.0, s=1.24, title="example", fs=50),
    B("kernel", 6.4, 2.6, "0.2", (3.6, 1.0, 0.6), "green"), B("systemd", 6.4, 0.6, "0.2", (3.6, 2.6, 0.6), "amber", d=8, hot=["1.1"]), T("who took so long?", 6.3, -1.6, "1", 0.55, "soft")]),
  "And you can look at the times of your own race. Type |system D, analyze. |So much for the kernel, so much for the services, together so much.",
  "Now add the word blame. It means, who is guilty? |The slowest one stands on top. In this example, something waits for the network. Now you don't guess any more, why a computer starts slowly. You look.")

L.scene("app1", "Real application 1: the rear camera of a car", dict(type="stage", acc="green", items=[
    dict(k="car", pos=[-3.6, -1.2, 0], rot=[0, 0.28, 0], s=1.35, at="0", on="0.1"), T("reverse gear", -5.6, 3.0, "0.1", 0.62, "amber"), B("2 seconds", 5.8, 2.6, "0.2", (4.6, 1.5, 0.8), "red", sub="US safety rule", hot=["0.2"]), B("camera first", 5.8, 0.5, "1.1", (4.6, 1.2, 0.7), "green", hot=["1.1"]), B("music, maps later", 5.8, -1.1, "1.2", (4.6, 1.2, 0.7), "steel")]),
  "Where is the order of the start important? Application one. Many cars have a computer with Linux or Android. You start the car, and |go into reverse. The camera has to show who is behind you. In the United States, a safety rule says, |the picture must be there within two seconds.",
  ("The start of a whole system can take longer. So the engineers change the order of the race. |The camera starts very early, |music and maps come later. What's important for safety, runs first.", "Same runners, better order"))
L.scene("app2", "Real application 2: a phone that checks itself", dict(type="stage", acc="violet", items=[
    dict(k="phone", pos=[-6.4, 0.5, 0], rot=[0, 0.25, 0], s=1.15, at="0"), *[B(t, 1.6, 3.0 - i * 1.6, "0.1" if i == 0 else "0.2", (5.6, 1.4 if i == 0 else 1.15, 0.7), "steel" if i == 0 else "green", d=(i > 0) * i * 10, sub=u) for i, (t, u) in enumerate([("key in the chip", "nobody can change it"), ("boot loader", None), ("kernel", None), ("Android system", None)])] ,
    *[T("checked", 6.3, 1.4 - i * 1.6, "0.3", 0.55, "green", d=i * 9, until="1.1" if i else None) for i in range(3)], T("changed!", 6.4, -0.2, "1.1", 0.75, "red"), T("stop", 6.4, -1.8, "1.2", 0.9, "red")]),
  "Application two. In a relay race, could somebody give you a false baton? Your phone thinks about that. It begins with |a key inside the chip, that nobody can change. Then |each step checks the next one, |before it gives the baton. Is this really the original?",
  ("Imagine that somebody has changed |the kernel, to hide in the phone. The boot loader sees, this isn't the original. |It warns you, or it doesn't start at all. This is called verified boot. On a P C, the same idea is called secure boot.", "Each step checks the next one"))
L.scene("app3", "Real application 3: the day they couldn't start", dict(type="stage", acc="red", items=[
    *[dict(k="mon", pos=[-7.0 + (i % 4) * 2.7, 1.5 - (i // 4) * 2.3, 0], s=1.0, at="0.1", d=i * 4, off="0.2") for i in range(8)], T("19 July 2024", -3.0, 3.8, "0", 0.7, "soft"), B("start", 6.0, 2.6, "0.2", (3.4, 1.0, 0.6), "steel"), B("load bad file", 6.0, 0.6, "0.2", (3.4, 1.0, 0.6), "red", d=10, hot=["0.2", "0.3"]), B("crash", 6.0, -1.4, "0.2", (3.4, 1.0, 0.6), "red", d=20),
    W([[6.0, 2.0, 0.2], [6.0, 1.6, 0.3], [6.0, 1.2, 0.2]], "0.2", "red"), W([[6.0, 0.0, 0.2], [6.0, -0.4, 0.3], [6.0, -0.8, 0.2]], "0.2", "red", d=12), W([[4.2, -1.4, 0.2], [3.5, 0.6, 0.5], [4.2, 2.6, 0.2]], "0.3", "red"), T("start with less, remove the file", 0, -2.5, "1.1", 0.66, "green")]),
  "Application three. July twenty twenty four. In one morning, |about eight and a half million Windows computers crashed. Airports, hospitals, shops. A security program had received a bad file. And it's loaded |very early in the start. So the computer started, loaded the file, crashed, |started again, and crashed again. A circle without an end.",
  ("How did they get out? They |started in safe mode, with as few parts as possible, removed the one bad file, and started again. Linux has the same way out. In the GRUB menu, you find a recovery mode, and the older kernels.", "Can't start? Start with less."))

L.doubts(
  ("Are all these lines errors?", [lap([line("[  OK  ] Started  Network", "0", color="green"), line("[  OK  ] Started  Log", "0", color="green"), line("[FAILED] Failed to start Printer", "0.2", color="red", hl="0.2"), line("[  OK  ] Reached  Graphical", "0", color="green")], x=-2.6, s=1.2, title="", fs=52), T("OK = good", 6.2, 2.0, "0.1", 0.65, "green"), T("FAILED = read this", 6.0, 0.4, "0.2", 0.55, "red")], "green",
    ("Are all these lines errors? No. |Okay means, this service is ready. |Only this one is interesting. Failed. The computer often starts anyway, only this one helper is missing. Write down its name. How to repair a service, we learn in lesson thirty two.", "")),
  ("An update broke the start. Is all lost?", [lap([line("*Ubuntu", "0", color="red"), line(" Advanced options for Ubuntu", "0", hl="0.1"), line("   Linux 7.0.0-14", "0.2", color="red"), line("   Linux 7.0.0-12", "0.2", d=8, color="green", hl="0.3")], x=-3.0, s=1.2, title="GRUB", fs=54), T("new: broken", 6.2, 1.6, "0.2", 0.62, "red"), T("old: still there", 6.2, 0.2, "0.3", 0.62, "green")], "amber",
    ("An update broke the start. Is everything lost? No. When GRUB appears, choose |advanced options. |Ubuntu keeps the older kernel for you. |Start the old one, and repair the new one in peace. If you don't see the menu, press escape at the start.", "")),
  ("Can a thief simply start his own Linux?", [dict(k="person", pos=[-7.0, 0.8, 0], color="red", at="0", s=1.15), G("USB Linux", -4.0, 0.8, "0", "red", s=0.95, to=[dict(at="0.1", pos=[-1.0, 0.8, 1], len=24)]), dict(k="disk", pos=[2.8, 0.3, 0], s=1.6, at="0", hot=["0.1"]), T("reads your files", 2.8, -1.4, "0.1", 0.65, "red", until="0.2"), dict(k="lock", pos=[6.8, 0.8, 0], s=1.5, at="0.2", color="green"), T("encrypted: only noise", 2.8, -1.4, "0.2", 0.65, "green")], "red",
    ("My laptop has a password. Can a thief simply start his own Linux from a stick? Yes, he can. Then |he reads your disk, without your password. The login was only the last runner, and he never meets him. The answer is |disk encryption. Then he sees only noise. Switch it on when you install.", "")),
  ("Why not just pull the plug?", [dict(k="ram", pos=[-5.2, 1.4, 0], s=1.4, at="0"), G("homework.txt", -5.2, -0.2, "0", "amber", s=0.9, to=[dict(at="0.2", pos=[4.6, -0.6, 1.0], len=30)]), dict(k="disk", pos=[4.8, 1.0, 0], s=1.5, at="0", hot=["0.2"]), T("still only in the memory", -5.0, -1.5, "0.1", 0.55, "red", until="0.2"), T("poweroff: written, then off", 0, -2.5, "0.2", 0.7, "green")], "blue",
    ("Why can't I simply pull the plug? Because Linux writes to the disk a little later. |Your last change may still be only in the memory, and without power, it's gone. |Power off means, all runners stop in order, and everything is written first.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    *[B(t, x, 2.0, "0", (3.6, 1.2, 0.7), c, until="1.0") for t, x, c in [("systemd", -6, "violet"), ("GRUB", -2, "amber"), ("firmware", 2, "steel"), ("kernel", 6, "green")]], *[T(n, x, 0.6, "0.1", 1.0, "green", d=d, until="1.0") for n, x, d in [("1", 2, 0), ("2", -2, 10), ("3", 6, 20), ("4", -6, 30)]],
    lap([line("GNU GRUB", "1"), line("(nothing after this)", "1.0", d=10, color="red", until="2.0")], at="1", until="2.0", x=-3.6, y=-1.9, s=1.0, fs=60, title="screen"), T("firmware: ok", 5.0, 2.0, "1.1", 0.75, "green", until="2.0"), T("GRUB: ok", 5.0, 0.7, "1.1", 0.75, "green", d=8, until="2.0"), T("look at the kernel", 5.0, -0.8, "1.2", 0.75, "amber", until="2.0"),
    B("driver for the disk", -4.4, 1.6, "2", (6.6, 1.5, 0.8), "amber"), B("in the initramfs", 4.4, 1.6, "2.1", (6.6, 1.5, 0.8), "blue", sub="the suitcase in the memory", hot=["2.1"])]),
  "Your turn. Question one. Bring them into the right order. |Firmware, GRUB, kernel, system D.",
  "Question two. You see the GRUB menu, you choose Ubuntu, and then the screen stays black. Which runners were fine? |Firmware and GRUB. So we look |at the kernel, and try an older one. You see, knowing the order is already half of the repair.",
  "Question three. The kernel can't read the disk yet. Where does it find the driver? |In the init ram F S, the small suitcase in the memory.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="Firmware", size=0.46, color="blue", at="0.1", lines=["the chip wakes", "the machine"]), dict(big="GRUB", color="amber", at="0.2", lines=["puts the kernel", "into the memory"]), dict(big="Kernel", size=0.6, color="green", at="0.3", lines=["finds the hardware,", "with a suitcase"]), dict(big="systemd", size=0.5, color="violet", at="0.4", lines=["program 1, starts", "all services,", "then login"])]),
  "Let us put it together. |The firmware wakes the machine. |GRUB puts the kernel into the memory. |The kernel finds the hardware, with the help of its suitcase. |And system D starts everything else, up to the login.",
  "Start your virtual machine now, press escape, and watch. This time, you know every runner by name.")
L.scene("end", "", dict(type="end", next="The Linux folder tree: why everything starts from /"),
  "Linux is running, and you are logged in. But where are you now? In Windows there's a C drive. In Linux there's only one slash. Where did all the drives go? That's the next video. See you there.")
L.save()
