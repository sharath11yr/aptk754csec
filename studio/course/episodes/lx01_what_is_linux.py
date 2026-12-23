"""Linux 01 - What is Linux, where it came from, and what it does inside the machine."""
from lesson import Lesson
L = Lesson(__file__, "lx01", "What is Linux?", dict(
  title="What Is Linux? How It Started and How It Works Inside | Linux for Cyber Security 01",
  playlist="Linux for Cyber Security",
  description="""What is Linux, why was it made, and what does it do inside a computer? Everything is shown step by step in 3D.

In this lesson:
- What an operating system does, and what goes wrong without one
- From Unix (1969) to GNU (1983) to Linux (1991)
- Kernel, shell and apps: who does what
- The four jobs of the kernel
- Ubuntu, Red Hat, Kali and Android: what is a distribution?
- Real applications: how a web server works, how Android protects your bank app, how an attack on a server is stopped
- Five common doubts, and three practice questions

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(scene="hook", beat=0, at=0.97, lines=["ONE SYSTEM", "RUNS THEM ALL"]),
  tags=["linux", "what is linux", "linux for beginners", "linux kernel", "linux history", "linux shell", "operating system", "cyber security course", "kali linux", "linus torvalds"]))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="steel", **k: dict(k="wire", pts=pts, at=at, color=color, **k)

L.scene("hook", "", dict(type="stage", acc="green", items=[
    dict(k="phone", pos=[-6.4, 0.6, 0], rot=[0, 0.3, 0], s=1.05, at="0.1", to=[dict(at="1.0", pos=[-6.4, 0.6, -1])]),
    dict(k="rack", pos=[-2.4, 0.5, 0], rot=[0, 0.22, 0], s=1.05, at="0.2"),
    dict(k="rack", pos=[1.55, 0.3, -1.0], rot=[0, -0.1, 0], s=0.85, at="0.3"), dict(k="rack", pos=[3.6, 0.3, -1.6], rot=[0, -0.15, 0], s=0.85, at="0.3", d=5), dict(k="rack", pos=[2.6, 0.3, -4.0], rot=[0, -0.12, 0], s=0.85, at="0.3", d=10),
    dict(k="heli", pos=[6.7, 0.2, 0.4], rot=[0.12, -0.4, 0], s=1.15, at="0.4", to=[dict(at="1.0", pos=[6.7, 1.0, 0.4], len=60)]),
    T("phone", -6.4, -2.35, "0.1", 0.5, "soft"), T("web server", -2.4, -2.35, "0.2", 0.5, "soft"), T("supercomputer", 2.5, -2.35, "0.3", 0.5, "soft"), T("Mars helicopter", 6.7, -2.35, "0.4", 0.5, "soft"),
    T("Linux", 0, 3.75, "1.1", 1.25, "green", flat=False)]),
  "Look at these four machines. |A phone in your pocket. |A server that opens your favourite website. |The fastest supercomputers in the world. And |a small helicopter that flew on Mars.",
  "They look completely different. But open them, and at the centre you will find the same thing. |Linux.",
  "And the strange part? It started as the hobby of one student. By the end of this video, you will know what Linux is, why it was made, and what it is doing inside a computer, right now.")

L.scene("title", "", dict(type="title", text="What is Linux?", n=1),
  "Hello, and welcome to Get Your Roots. If you know nothing about Linux, you are in the right place. We start from zero, and we go slowly. And we begin with the first question. |What is Linux?")

hw = [("cpu", -6.0), ("ram", -2.0), ("disk", 2.0), ("mon", 6.0)]; apps = [("Music", -5), ("Browser", 0), ("Game", 5)]
messy = [W([[ax, 2.2, 0], [(ax + hx) / 2 + 0.3, 0.7, 0.5 * (i - 1)], [hx, -1.1, 0]], "1.2", ["green", "blue", "violet"][i], until="3.1", d=0) for i, (_, ax) in enumerate(apps) for _, hx in hw]
L.scene("problem", "Why do we need an operating system?", dict(type="stage", acc="amber", items=[
    dict(k="laptop", pos=[0, -1.7, 0], s=1.0, at="0", until="0.1", title="your computer", fs=70, lines=[dict(t="operating system:", at="0", color="soft"), dict(t="running", at="0", d=20, color="green")]),
    dict(k="cpu", pos=[-6.0, -1.9, 0], s=0.95, at="0.2", label="processor", lp=[0, -0.75, 1.4], lh=0.55), dict(k="ram", pos=[-2.0, -1.9, 0], s=0.95, at="0.3", label="memory", lp=[0, -0.75, 1.4], lh=0.55),
    dict(k="disk", pos=[2.0, -1.9, 0], s=1.0, at="0.4", label="disk", lp=[0, -0.72, 1.4], lh=0.55, hot=["2.1", "3.3"]), dict(k="mon", pos=[6.0, -1.95, 0], s=0.95, at="0.5", label="screen", lp=[0, -0.75, 1.4], lh=0.55),
    *[B(n, x, 2.8, "1.1", (3.2, 1.2, 0.5), c, d=i * 8, hot=["3.2"] if i == 0 else []) for i, ((n, x), c) in enumerate(zip(apps, ["green", "blue", "violet"]))], *messy,
    T("app breaks", -5, 4.0, "2.1", 0.6, "red", until="3.0"), T("same memory: crash", 2.6, 4.0, "2.2", 0.6, "red", until="3.0"),
    B("", 0, 0.5, "3.1", (14.6, 1.15, 1.4), "amber", hot=["3.2", "4.1"]), T("one program in the middle", 0, 0.5, "3.1", 0.62, z=0.85, until="4.1"), T("KERNEL", 0, 0.5, "4.1", 0.85, "amber", z=0.85),
    *[W([[x, 2.2, 0], [x, 1.6, 0], [x, 1.1, 0]], "3.2", "amber", r=0.07) for _, x in apps], *[W([[x, -0.1, 0], [x, -0.6, 0], [x, -1.0, 0]], "3.3", "amber", r=0.07) for _, x in hw],
    dict(k="tag", t="open file", pos=[-5, 2.0, 1.2], at="3.2", color="green", s=0.8, to=[dict(at="3.2", d=20, pos=[-5, 0.5, 1.5]), dict(at="3.3", pos=[2.0, -1.4, 1.5]), dict(at="3.4", pos=[-5, 2.8, 1.2], len=36)], until="4.0")]),
  "Before Linux, we need one small idea. What is an operating system, and why do we need it? Let us find out by removing it. Imagine a computer with |only hardware. |A processor, |memory, |a disk, and |a screen. Nothing else.",
  "Now you want to run |three apps. A music player, a browser, and a game. With no operating system, |every app must talk to every piece of hardware by itself. Look at this mess.",
  "The music player must know exactly how your disk works. Change the disk, and |the app breaks. And if two apps write in |the same place in memory, both of them crash.",
  ("So people put |one program in the middle. Only this program can touch the hardware. An app simply |asks it, please open this file. It checks the request, |does the work on the disk, and |brings the answer back.", "Apps ask. The program in the middle does the work."),
  ("This program in the middle is called |the kernel. Kernel means the inside part of a seed. And in its exact meaning, Linux is a kernel. That is the first thing to remember.", "Linux, in its exact meaning, is a kernel"))

L.scene("waiter", "Think of a restaurant", dict(type="stage", acc="green", items=[
    dict(k="person", pos=[-6.0, 0.2, 0], color="blue", at="0.1", s=1.25), T("you", -6.0, 2.6, "0.1", 0.62), T("= the app", -6.0, -1.7, "1.1", 0.62, "blue"),
    dict(k="person", pos=[0, 0.2, 0], color="amber", at="0.3", s=1.25, to=[dict(at="0.4", pos=[3.0, 0.2, 0], len=30), dict(at="0.5", pos=[0, 0.2, 0], len=30)]), T("waiter", 0, 2.6, "0.3", 0.62), T("= the kernel", 0, -1.7, "1.2", 0.62, "amber"),
    B("Kitchen", 6.4, 0.7, "0.2", (3.6, 3.4, 1.2), "steel", hot=["0.4"]), T("= the hardware", 6.4, -1.7, "1.3", 0.62, "soft"), B("", 4.2, 0.6, "0.2", (0.14, 4.0, 2.2), "red"),
    dict(k="tag", t="order", pos=[-5.0, 0.6, 1.2], at="0.3", d=10, color="blue", to=[dict(at="0.3", d=24, pos=[0, 0.4, 1.2]), dict(at="0.4", pos=[3.0, 0.4, 1.2], len=30)], until="0.5"),
    dict(k="tag", t="food", pos=[3.0, 0.4, 1.2], at="0.5", color="green", to=[dict(at="0.5", pos=[0, 0.4, 1.2], len=30), dict(at="0.5", d=30, pos=[-5.0, 0.6, 1.2])], until="1.0")]),
  "If this feels new, think of a restaurant. |You are hungry. The food is in |the kitchen, but you are not allowed to walk in. So you tell |the waiter what you want. The waiter |goes to the kitchen, and |brings your food.",
  ("Now change the names. |You are the app. |The waiter is the kernel. And |the kitchen is the hardware. That is all. The app asks, the kernel brings. If you remember only this picture, you already understand Linux better than many people.", "App asks. Kernel brings. Hardware stays protected."))

# history: the camera walks along a long floor, 18 units for every stop
X = [0, 18, 36, 54]
year = lambda y, x, at: dict(k="text", flat=False, t=y, pos=[x - 5.6, 3.6, -1.2], h=1.25, color="amber", at=at)
L.scene("history", "Where did Linux come from?", dict(type="stage", acc="amber",
  cam=[["0.0", 1.5, 1.6, 17, 0, 0.6, 0], ["0.2", 0.6, 1.0, 13.6, -0.4, 0.5, 0], ["0.4", 0, 1.2, 15.6, 0, 0.6, 0], ["1.0", 18, 1.2, 15.6, 18, 0.6, 0], ["2.0", 36, 1.2, 15.6, 36, 0.6, 0], ["3.0", 54, 1.2, 15.6, 54, 0.6, 0], ["3.3", 54.4, 1.0, 14.4, 54.0, 0.6, 0]],
  items=[
    B("KERNEL", 0, 1.2, "0", (5.2, 1.8, 1.0), "amber", until="0.1"), T("who made it?", 0, -0.6, "0", 0.7, "soft", d=20, until="0.1"),W([[-9, -3.1, 2.6], [27, -3.1, 2.6], [63, -3.1, 2.6]], "0", "amber", len=30, r=0.045),
    year("1969", X[0], "0.1"), dict(k="pdp", pos=[-1.4, -0.7, 0], s=1.0, at="0.2"), dict(k="tty", pos=[3.6, -1.1, 0.8], rot=[0, -0.35, 0], s=0.95, at="0.2", d=8),
    T("PDP-7", -1.4, 2.0, "0.3", 0.6, "soft"), T("Unix", 5.4, 1.9, "0.4", 1.2, "green", flat=False), T("Ken Thompson, Bell Labs", 1.6, 3.65, "0.2", 0.6),
    year("1973", X[1], "1.1"), T("Dennis Ritchie, Bell Labs", 19.8, 3.65, "1.2", 0.6), B("Unix in C", 18, 1.6, "1.2", (4.4, 1.5, 0.6), "green", hot=["1.3"]),
    *[B(f"machine {i+1}", 18 + (i - 1) * 4.6, -1.7, "1.3", (3.4, 1.4, 1.2), "steel", d=i * 8) for i in range(3)], *[W([[18, 0.8, 0], [18 + (i - 1) * 2.4, 0.0, 0.2], [18 + (i - 1) * 4.6, -0.9, 0]], "1.3", "green", d=i * 8) for i in range(3)],
    year("1983", X[2], "2.1"), T("Richard Stallman: the GNU project", 38.0, 3.65, "2.2", 0.6), *[B(t, 36 + x, y, "2.3", (4.3, 1.5, 0.7), "blue", d=i * 10) for i, (t, x, y) in enumerate([("compiler", -4.9, 1.2), ("shell", 4.9, 1.2), ("small tools", -4.9, -1.2), ("editor", 4.9, -1.2)])],
    B("kernel ?", 36, 0, "2.4", (4.3, 2.6, 0.5), "red", glass=True, tc="red"),
    year("1991", X[3], "3.1"), T("Linus Torvalds, age 21, Helsinki", 56.6, 3.65, "3.1", 0.6), dict(k="oldpc", pos=[51.6, 0.55, 0.2], rot=[0, 0.14, 0], s=1.05, at="3.2", fs=54, lines=[dict(t="/* my own kernel */", at="3.3", type=True), dict(t="start_the_cpu();", at="3.3", type=True, d=48), dict(t="switch_tasks();", at="3.3", type=True, d=90), dict(t="read_the_disk();", at="3.3", type=True, d=130)]),
    T("he wants to know", 57.6, 1.3, "3.2", 0.55, "soft"), T("how it really works", 57.6, 0.5, "3.2", 0.55, "soft")]),
  "Okay. So now you know what a kernel does. But who made this one, and why? It is a nice story. We go back to |nineteen sixty nine. Computers were as big as cupboards. At Bell Labs in America, an engineer called |Ken Thompson found |an old machine that nobody was using much. And on it, he wrote a small operating system. It became |Unix.",
  ("By |nineteen seventy three, Unix was written again in |a new language called C, made by Dennis Ritchie. Why is that so important? Before this, an operating system was tied to one machine. Now, the same code could |move to other machines.", "Written in C → can move to other machines"),
  "But Unix was not free. You needed a licence. So in |nineteen eighty three, |Richard Stallman announced the GNU project. A complete system, that anybody can use, read, and change. His team made |the compiler, the shell, the editor, and the small tools. But one big piece was |missing. The kernel.",
  "Now |nineteen ninety one. Helsinki, in Finland. Linus Torvalds is a student. He is twenty one. He has |a new computer at home, and he wants to know how it really works inside. So he starts to write |his own kernel.")

L.scene("mail", "One message on the internet", dict(type="stage", acc="green", cam=[["0.0", 0, 1.6, 14.5, 0, 0.9, 0], ["2.0", 0.6, 1.3, 15.6, 0.4, 0.6, 0]], items=[
    dict(k="laptop", pos=[0, -1.9, 0], s=1.12, at="0", title="comp.os.minix  -  25 August 1991", fs=60, until="2.0", lines=[dict(t="From: Linus Torvalds", at="0.1", color="soft"), dict(t=" ", at="0.1"), dict(t="I'm doing a (free) operating", at="0.1", type=True, d=14), dict(t="system", at="0.1", type=True, d=84), dict(t="(just a hobby,", at="0.1", type=True, d=102, hl="1.1"), dict(t="won't be big and professional", at="0.1", type=True, d=140, hl="1.2"), dict(t="like gnu)", at="0.1", type=True, d=212, hl="1.2")]),
    T("1991", -5.0, 3.0, "2.1", 0.9, "soft"), B("", -5.0, -2.4, "2.1", (2.4, 0.16, 1.4), "green"), T("about 10,000 lines", -5.0, -1.5, "2.1", 0.6),
    T("today", 3.4, 4.0, "2.2", 0.9, "green"), *[B("", 3.4, -2.4 + i * 0.36, "2.2", (6.2, 0.3, 1.8), "green", d=i * 3) for i in range(14)], T("more than 40 million lines", 3.4, 3.1, "2.2", 0.6)]),
  "On the twenty fifth of August, he writes |a message to a group on the internet. I'm doing a free operating system. Read the next part carefully.",
  "|Just a hobby. |Won't be big, and professional. This is one of the most wrong predictions in the history of computers.",
  "His first version had |about ten thousand lines of code. Today, the kernel has |more than forty million lines, and thousands of people have added to it.")

L.scene("name", "Why the name Linux?", dict(type="stage", acc="green", items=[
    B("ftp server", 0, 0.4, "0", (8.6, 5.4, 0.5), "steel", ty=2.0), T("Freax", 0, 0.9, "0.1", 1.4, "red", flat=False, until="1.1"), T("free  +  freak  +  x", 0, -0.7, "0.1", 0.6, "soft", until="1.1"),
    T("linux", 0, 0.9, "1.1", 1.6, "green", flat=False, z=0.5), T("Linus  +  Unix", 0, -0.7, "1.1", 0.65, "soft")]),
  "And the name? Linus did not want to put his own name on it. He wanted to call it |Freax. Free, plus freak, plus the letter x.",
  ("But the friend who kept the files on his server did not like that name. So he simply named the folder |linux. And the name stayed for ever.", "The folder name became the name of the system"))

L.scene("join", "The missing piece", dict(type="stage", acc="amber", items=[
    *[B(t, x, y, "0.1", (4.3, 1.7, 0.8), "blue", d=i * 6) for i, (t, x, y) in enumerate([("compiler", -4.5, 1.9), ("shell", 4.5, 1.9), ("small tools", -4.5, -0.6), ("editor", 4.5, -0.6)])],
    B("empty", 0, 0.65, "0.2", (4.3, 4.2, 0.5), "red", glass=True, tc="red", until="1.2"), T("GNU tools", -4.5, 3.35, "0.1", 0.55, "blue"),
    B("Linux", 0, 6.6, "1.1", (4.3, 4.2, 0.9), "amber", sub="kernel", h=0.95, to=[dict(at="1.2", pos=[0, 0.65, 0.1], len=28)], hot=["1.3"], z=1.2),
    T("a complete, free operating system", 0, -2.25, "1.3", 0.72, "green"), T("GNU/Linux", 4.5, 3.35, "2.1", 0.7, "amber")]),
  "Do you see what is going to happen? Two stories, and each one is missing what the other one has. The GNU project had |all the tools. But the centre was |empty.",
  ("Linus had |a kernel, and in nineteen ninety two he gave it the same free licence that GNU used. The piece |fits. And now the world has |a complete, free operating system.", "GNU tools + Linux kernel = a full free system"),
  "This is why some people say |GNU slash Linux. Most people just say Linux. They mean the same system.")

lay = [("Hardware", "processor, memory, disk", -2.0, "steel"), ("Kernel", "controls the hardware", -0.35, "amber"), ("Shell", "reads your commands", 1.3, "green"), ("Apps", "browser, photos, music", 2.95, "blue")]
L.scene("layers", "Inside a Linux machine", dict(type="stage", acc="blue", cam=[["0.0", 2.4, 2.2, 15.4, 0, 0.6, 0], ["2.0", 1.0, 1.6, 15.4, 0, 0.6, 0]], items=[
    *[B(n, 0 if n != "Apps" else 0, y, f"0.{i+1}", (9.4 - i * 0.7, 1.35, 3.4 - i * 0.3), c, sub=s, hot=h) for i, ((n, s, y, c), h) in enumerate(zip(lay, [["2.4"], ["2.2", "2.3", "3.1"], ["1.2"], ["2.1", "2.5"]]))],
    T("the seed", 6.6, -0.35, "1.1", 0.62, "amber"), T("the cover", 6.6, 1.3, "1.2", 0.62, "green"),
    dict(k="tag", t="open photo", pos=[-3.3, 2.95, 2.1], at="2.1", color="blue", to=[dict(at="2.2", pos=[-3.3, -0.35, 2.3]), dict(at="2.4", pos=[-3.3, -2.0, 2.3])], until="2.5"),
    T("allowed?  yes", -6.9, -0.35, "2.3", 0.6, "green", until="3.0"), dict(k="tag", t="photo data", pos=[3.0, -2.0, 2.3], at="2.4", d=20, color="amber", to=[dict(at="2.5", pos=[3.0, 2.95, 2.1], len=36)], until="3.0"),
    dict(k="block", t="", pos=[0, 0.48, 0.3], size=[13.0, 0.1, 4.2], color="red", at="3.1", hot=["3.1"]), T("the wall", -6.9, 1.0, "3.1", 0.7, "red")]),
  "So the system is complete. Now let us open it, and see how the parts connect. At the bottom, |the hardware. On top of it, |the kernel. Then |the shell, a program that reads the commands you type. And at the top, |the apps that you use.",
  ("Why these names? The kernel is |the seed. And the shell is |the cover around it. It is the part that you touch from outside.", "Kernel = the seed. Shell = the cover around it."),
  "Now watch one request. |You open a photo. The app cannot read the disk. So |it asks the kernel. The kernel first checks, |are you allowed to see this file? Yes. Then it |reads the disk, and |sends the photo back up to the app.",
  ("So between the programs and the hardware, there is |a wall. No normal program can cross it by itself. It can only ask. This is the first security rule of Linux. And this is why a cyber security course starts here.", "A program can only ask. The kernel decides."))

L.scene("cpu", "Kernel job 1: share the processor", dict(type="stage", acc="green", items=[dict(k="share", names=["Browser", "Music", "Chat", "Editor"], pos=[0, 1.0, 0], at="0.1", step=26), T("a few milliseconds each", 0, 4.6, "1.1", 0.62, "amber")]),
  "So the kernel sits in the middle. But what does it really do all day? Four jobs. Let us see them one by one. Job one. |It shares the processor. One core can run only one program at a time.",
  ("So the kernel gives |a few thousandths of a second to the first program. Then it stops it, and gives a turn to the next one. The turns are so fast, that to you, everything runs together.", "One core, one program at a time, very fast turns"))
L.scene("mem", "Kernel job 2: share the memory", dict(type="stage", acc="violet", items=[dict(k="rooms", names=["Browser", "Music", "Bank app"], pos=[0, 0.3, 0], at="0.1", bad="1.1"), T("blocked", -1.6, -2.1, "1.2", 0.8, "red", z=1.6)]),
  "Job two. |It shares the memory. Think of memory as a building with many rooms. Every program gets its own rooms, and its own key.",
  ("What if the browser tries |to look into the rooms of the music player? |The kernel stops it, and closes the program. You may have seen its message. Segmentation fault. Now you know what it means.", "Segmentation fault = a program touched memory that is not its own"))
L.scene("dev", "Kernel job 3: talk to the devices", dict(type="stage", acc="blue", items=[
    B("Any app", 0, 3.2, "0", (4.2, 1.2, 0.6), "blue"), B("Kernel", 0, 1.1, "0", (13.4, 1.3, 1.0), "amber", hot=["1.1"]), W([[0, 2.6, 0], [0, 2.2, 0], [0, 1.8, 0]], "0", "blue", r=0.07),
    *[B(t, x, -0.75, "1.1", (3.0, 0.9, 0.6), "green", d=i * 7) for i, (t, x) in enumerate([("driver", -5), ("driver", 0), ("driver", 5)])], *[W([[x, 0.45, 0], [x, 0.1, 0], [x, -0.3, 0]], "1.1", "amber", r=0.07) for x in (-5, 0, 5)],
    B("camera", -5, -2.3, "0.1", (3.0, 1.1, 0.9), "steel"), B("keyboard", 0, -2.3, "0.2", (3.0, 1.1, 0.9), "steel"), B("Wi-Fi card", 5, -2.3, "0.3", (3.0, 1.1, 0.9), "steel")]),
  "Job three. It talks to the devices. |The camera, |the keyboard, |the Wi-Fi card. Every device speaks a different language.",
  ("So inside the kernel there are small translators, called |drivers. The app says, give me a picture. The driver changes it into signals that this exact camera understands.", "Driver = the translator between the kernel and one device"))
L.scene("files", "Kernel job 4: guard the files", dict(type="stage", acc="amber", items=[
    dict(k="person", pos=[-6.4, 2.0, 0], color="green", at="0.2", label="Asha", lp=[-1.35, 0.3, 0.3]), dict(k="person", pos=[-6.4, -1.4, 0], color="red", at="1.1", label="Ravi", lp=[-1.35, 0.3, 0.3]),
    B("marks.txt", 5.2, 0.6, "0.1", (4.6, 2.6, 0.5), "blue", sub="owner: Asha"), dict(k="lock", pos=[0.6, 0.6, 0.4], at="0.1", color="amber", s=1.5),
    W([[-5.6, 2.2, 0], [-3, 1.9, 0], [-0.6, 0.9, 0]], "0.2", "green", r=0.06), T("allowed", -2.6, 2.7, "0.3", 0.7, "green"), W([[1.8, 0.6, 0.3], [2.3, 0.6, 0.3], [2.8, 0.6, 0.3]], "0.3", "green", r=0.09, until="1.0"),
    W([[-5.6, -1.2, 0], [-3, -0.9, 0], [-0.6, 0.2, 0]], "1.1", "red", r=0.06), T("permission denied", -1.6, -1.9, "1.2", 0.7, "red")]),
  "Job four. It guards the files. |Every file has an owner, and a list of who can read it. |Asha asks for her own file. The kernel checks. |Allowed.",
  ("Now |another user, Ravi, asks for the same file. The kernel checks again. |Permission denied. We will do a full lesson on these permissions, because most attacks on Linux try to break exactly this check.", "The kernel checks every single request"))

names = [("You press play", "blue", ["0.1", "2.4"]), ("Music app", "blue", ["0.2", "2.3"]), ("Kernel", "amber", ["0.3", "1.1", "1.2", "1.3", "2.2"]), ("Hardware", "steel", ["2.1"])]
L.scene("connect", "How does it all connect?", dict(type="stage", acc="green", items=[
    *[B(n, -4.6, 3.6 - i * 1.95, ["0.1", "0.2", "0.3", "2.1"][i], (5.2, 1.3, 0.8), c, hot=h) for i, (n, c, h) in enumerate(names)],
    *[W([[-4.6, 2.95 - i * 1.95, 0], [-4.6, 2.65 - i * 1.95, 0], [-4.6, 2.3 - i * 1.95, 0]], ["0.2", "0.3", "2.1"][i], "amber", r=0.08) for i in range(3)],
    *[B(t, 4.2, 3.2 - i * 1.5, a, (7.0, 1.15, 0.6), "amber", sub=u, hot=[a]) for i, (t, u, a) in enumerate([("files", "is this song yours? open it", "1.1"), ("memory", "a room for the song", "1.2"), ("processor", "a turn to play it", "1.3"), ("device", "the driver moves the speaker", "2.1")])],
    T("sound!", 4.2, -2.75, "2.4", 0.8, "green", flat=False)]),
  "Four jobs. But they do not work alone. Watch how they connect, when you do one small thing. |You press play. |The music app cannot touch the speaker, so |it asks the kernel.",
  "The kernel uses |the files job. Is this song yours? Yes, open it. Then |the memory job. Here is a room, keep the song there. Then |the processor job. Now it is your turn to run.",
  ("And last, |the device job. The driver sends the signal to the real speaker. |The kernel tells |the app, it is done. And |you hear the song. One touch, and all four jobs worked together for you.", "One touch, and all four jobs work together"))

L.scene("distro", "Ubuntu, Kali, Red Hat: what is a distribution?", dict(type="stage", acc="amber", items=[
    B("Linux kernel", 0, 0.6, "0.1", (4.6, 2.2, 1.6), "amber", until="1.0", hot=["0.1"]), T("+ tools   + desktop   + installer", 0, -1.6, "0.2", 0.72, until="1.0"), T("= a distribution", 0, 3.0, "0.3", 0.9, "green", until="1.0"),
    *[dict(k="distro", t=t, color=c, items=i, pos=[(j - 1.5) * 4.2, 0.4, 0], at=f"1.{j+1}") for j, (t, c, i) in enumerate([("Ubuntu", "red", ["easy desktop", "for daily use"]), ("Red Hat", "violet", ["long support", "for companies"]), ("Kali", "blue", ["security tools", "for testers"]), ("Android", "green", ["touch system", "for phones"])])],
    T("same kernel inside", 0, -2.55, "2.1", 0.75, "amber")]),
  "Now a common confusion. Ubuntu, Red Hat, Kali. Are these different Linuxes? No. People take |the same kernel, add |tools, a desktop and an installer, and pack it. This package is called |a distribution. Or in short, a distro.",
  "|Ubuntu is packed for daily use. |Red Hat is made for companies. |Kali is packed with tools for security testers. And |Android puts its own system for phones on top.",
  ("But look inside every box. |The same kernel. It is like the same engine in different cars. Learn it once, and you can drive all of them.", "Same engine, different cars"))

ST = lambda t, sub, i, at, c, hot, x=4.6: B(t, x, 3.7 - i * 1.62, at, (6.2, 1.25, 0.7), c, sub=sub, hot=hot)
DOWN = lambda i, at, c="amber", x=6.6: W([[x, 3.05 - i * 1.62, 0.2], [x, 2.9 - i * 1.62, 0.2], [x, 2.7 - i * 1.62, 0.2]], at, c, r=0.08)
L.scene("ex1", "Real application 1: how a web server works", dict(type="stage", acc="blue", items=[
    dict(k="phone", pos=[0, 0.7, 0], rot=[0, 0.25, 0], s=1.25, at="0", until="0.2"), T("you open a website", 0, -2.5, "0.1", 0.6, "soft", until="0.2"),
    dict(k="laptop", pos=[-4.3, -1.6, 0], rot=[0, 0.16, 0], s=0.98, at="0.2", title="web server: access.log", fs=60, lines=[dict(t="tail -f access.log", p="$", at="0.3", type=True), dict(t="198.51.100.7", at="2.1", color="soft"), dict(t="GET /index.html  200", at="2.1", d=8, hl="2.2")]),
    ST("Network card", "bytes arrive from you", 0, "1.1", "steel", ["1.1", "1.6"]), ST("Kernel", "port 443: this is for nginx", 1, "1.2", "amber", ["1.2", "1.4", "1.6"]), ST("nginx", "the web server program", 2, "1.3", "green", ["1.3", "1.5"]), ST("Disk", "/var/www/html/index.html", 3, "1.4", "blue", ["1.4"]),
    DOWN(0, "1.2"), DOWN(1, "1.3"), DOWN(2, "1.4"),
    dict(k="tag", t="request", pos=[0.45, 3.7, 1.0], at="1.1", color="blue", s=0.85, to=[dict(at="1.2", pos=[0.45, 2.08, 1.0]), dict(at="1.3", pos=[0.45, 0.46, 1.0])], until="1.4"),
    dict(k="tag", t="page", pos=[0.45, -1.16, 1.0], at="1.4", d=22, color="green", s=0.85, to=[dict(at="1.5", pos=[0.45, 0.46, 1.0]), dict(at="1.6", pos=[0.45, 3.7, 1.0], len=36)], until="2.1")]),
  "Now, enough theory. Let us see how real systems use this, step by step. |Application one. You open a website. Somewhere, there is |a Linux server, with a program called nginx running on it. The engineer is |watching its log.",
  "Your request reaches |the network card. The kernel looks at it. Port four four three? |That belongs to nginx. So the kernel wakes up |nginx, and gives it your request. Nginx needs the page. But it cannot touch the disk. So it asks the kernel, |please open this file. The kernel reads it, and |nginx gets the page. Then the kernel |sends it out, back to you.",
  ("And nginx writes |one line in the log. Your address, the page you asked for, and |two hundred, which means, everything went well. Every website you open leaves a line like this.", "Request → kernel → nginx → kernel → disk, and back"))
L.scene("ex2", "Real application 2: how Android protects your bank app", dict(type="stage", acc="green", items=[
    dict(k="phone", pos=[-7.0, 0.7, 0], rot=[0, 0.28, 0], s=1.1, at="0"),
    B("Bank app", -2.6, 3.3, "0.1", (4.6, 1.5, 0.7), "green", sub="Linux user 10145", hot=["1.2"]), B("Game", -2.6, -1.3, "0.2", (4.6, 1.5, 0.7), "red", sub="Linux user 10162", hot=["2.1"]),
    B("Kernel", 2.2, 1.0, "1.1", (3.0, 5.6, 0.9), "amber", sub="checks the user", hot=["1.2", "2.2"]), B("bank folder", 6.6, 3.0, "1.1", (4.2, 1.6, 0.7), "green", sub="owner: 10145", hot=["1.3"]), B("game folder", 6.6, -1.1, "1.1", (4.2, 1.6, 0.7), "red", sub="owner: 10162"),
    dict(k="tag", t="open", pos=[-1.0, 3.0, 1.2], at="1.2", color="green", s=0.85, to=[dict(at="1.3", pos=[5.4, 3.0, 1.2], len=34)], until="2.0"),
    dict(k="tag", t="open bank file", pos=[-2.6, -0.2, 1.2], at="2.1", color="red", s=0.8, to=[dict(at="2.1", d=16, pos=[0.4, 1.6, 1.2], len=26), dict(at="2.2", pos=[-2.6, 0.5, 1.2], len=26)]), T("permission denied", 2.2, -2.45, "2.2", 0.62, "red")]),
  "Application two. Look at your own phone. You have |a bank app, and |a game, on the same phone. Why can the game not read your bank details? Here is the real reason. When you install an app, Android creates a separate Linux user, just for that app.",
  "Each app has |its own folder, and that folder belongs only to its own user. The bank app says, |open my file. The kernel compares the numbers. One zero one four five, and one zero one four five. Same user. |Allowed.",
  ("Now a bad game tries |to open the bank's file. The kernel compares again. The numbers are different. |Permission denied. The game never even sees the file. This is Linux, protecting you every day.", "Every app is a separate Linux user"))
L.scene("ex3", "Real application 3: stopping an attack on a server", dict(type="stage", acc="red", items=[
    dict(k="laptop", pos=[-4.0, -1.6, 0], rot=[0, 0.14, 0], s=1.06, at="0", title="security engineer", fs=50, lines=[
        dict(t="ssh server", p="$", at="0.1", type=True), dict(t="sudo tail -f auth.log", p="$", at="0.2", type=True), *[dict(t=f"Failed password from 203.0.113.9", at="1.1", d=i * 16, color="red") for i in range(4)],
        dict(t="sudo ufw insert 1 deny", p="$", at="2.1", type=True), dict(t="     from 203.0.113.9", at="2.1", type=True, d=56), dict(t="Rule inserted", at="2.1", d=112, color="green")]),
    dict(k="person", pos=[7.6, 2.8, 0], color="red", at="1.2", s=0.95), T("attacker", 7.6, 1.15, "1.2", 0.48, "red"), B("Kernel firewall", 4.6, -0.6, "2.2", (6.4, 1.3, 1.0), "amber", hot=["2.2"]), B("login program", 4.6, -2.3, "1.2", (6.4, 1.2, 0.8), "green"),
    *[dict(k="tag", t="password?", pos=[5.9, 2.9, 0.8], at="1.2", d=i * 22, color="red", s=0.62, to=[dict(at="1.2", d=i * 22 + 8, pos=[2.6 + i * 2.05, -1.65, 0.8], len=26)], until="2.1") for i in range(3)],
    *[dict(k="tag", t="password?", pos=[5.9, 2.9, 0.8], at="2.2", d=16 + i * 22, color="red", s=0.62, to=[dict(at="2.2", d=i * 22 + 24, pos=[2.6 + i * 2.05, 0.4, 0.8], len=22)], until="2.3") for i in range(3)], T("dropped", 3.6, 1.45, "2.3", 0.8, "green")]),
  "Application three. This is a real job, in cyber security. A security engineer |connects to a company server, and |opens the login log.",
  "And look. |Failed password. Failed password. Again and again, from the same address. Somebody is |guessing the password, thousands of times.",
  ("So the engineer types |one command. Block this address. And who does the real work? |The kernel. Every packet from that address is now |dropped, before it even reaches the login program. So you see? You cannot do this job, without knowing Linux. That is why we start here.", "One command, and the kernel blocks the attacker"))

L.doubts(
  ("Is Linux a kernel, or an operating system?", [B("Linux kernel", 0, 0.8, "0", (4.6, 1.8, 1.0), "amber", hot=["0.1"]), T("exactly speaking: Linux", 0, -0.75, "0.1", 0.55, "amber"),
      *[B(t, x, y, "0.2", (3.6, 1.2, 0.7), "blue", d=i * 8) for i, (t, x, y) in enumerate([("shell", -5.4, 2.6), ("tools", 5.4, 2.6), ("desktop", -5.4, -0.8), ("installer", 5.4, -0.8)])], T("all together: the full system", 0, -2.2, "0.3", 0.62, "green")], "amber",
    ("Now, a few doubts that every beginner has. Is Linux a kernel, or an operating system? Exactly speaking, |only this piece in the middle, the kernel, is Linux. But alone, you can't use it. Put |the shell, the tools and a desktop around it, and you have a full system. People call |all of it Linux. So both answers are fine.", "")),
  ("Is Kali Linux illegal?", [dict(k="distro", t="Kali", color="blue", items=["security tools", "for testers"], pos=[-5.6, 0.6, 0], at="0", s=1.05), T("No", -0.6, 3.5, "0.1", 1.1, "green", flat=False),
      dict(k="person", pos=[0.4, 0.6, 0], color="green", at="0.2", s=1.05), dict(k="lock", pos=[2.9, 1.0, 0], at="0.2", s=1.1, open="0.2"), T("your own lock", 1.7, -1.5, "0.2", 0.5, "green"), dict(k="person", pos=[5.2, 0.6, 0], color="red", at="0.3", s=1.05), dict(k="lock", pos=[7.6, 1.0, 0], at="0.3", s=1.1), T("without permission", 6.4, -1.5, "0.3", 0.5, "red")], "blue",
    ("Is Kali Linux illegal? |No. It is only a box of tools, like the tools of a locksmith. Opening |your own lock is fine. Opening |somebody else's lock without permission is a crime. The tool is the same. The permission makes the difference.", "")),
  ("Must I delete Windows to learn Linux?", [dict(k="laptop", pos=[0, -1.7, 0], s=1.12, at="0", title="Windows", fs=54, lines=[dict(t="your files, your games", at="0", color="soft")]), B("Linux", 0, 0.9, "0.2", (5.2, 2.3, 0.35), "green", z=0.9, sub="a computer inside a window", hot=["0.2"]), T("No", 6.2, 2.6, "0.1", 1.1, "green", flat=False)], "green",
    ("Must I delete Windows to learn Linux? |No. You can run |Linux inside a window, on top of Windows. It is called a virtual machine. A computer inside your computer. If you break it, you close it, and your real files are safe. We will set it up together.", "")),
  ("If Linux is free, who pays the programmers?", [B("Linux kernel", 0, -1.2, "0", (5.4, 1.5, 1.0), "amber", hot=["0.3"]), *[dict(k="rack", pos=[x, 1.9, -1.0], s=0.5, at="0.1", d=i * 8) for i, x in enumerate([-5.2, 0, 5.2])], *[T(t, x, 3.9, "0.1", 0.55, "soft", d=i * 8) for i, (t, x) in enumerate([("web companies", -5.2), ("phone makers", 0), ("chip makers", 5.2)])],
      *[W([[x, 0.5, 0], [x * 0.7, 0.0, 0.2], [x * 0.35, -0.45, 0.3]], "0.2", "green", r=0.07) for x in (-5.2, 0, 5.2)]], "blue",
    ("If Linux is free, who pays the programmers? Mostly, |companies. Their servers, their phones and their chips depend on it. So they pay |engineers to improve it, and |everybody gets the better kernel. Also you.", "")),
  ("Is Linux safe from every virus?", [dict(k="rack", pos=[5.6, 0.3, 0], rot=[0, -0.2, 0], s=0.95, at="0"), T("a Linux server", 5.6, -2.7, "0", 0.52, "soft"), T("No", -7.2, 3.4, "0.1", 1.1, "red", flat=False), *[dict(k="tag", t=t, pos=[-6.4, 1.6 - i * 1.4, 0.6], at="0.2", d=i * 16, color="red", s=0.85, to=[dict(at="0.2", d=i * 16 + 10, pos=[2.6, 1.6 - i * 1.4, 0.9], len=34)]) for i, t in enumerate(["old bug", "password?", "bad file"])], B("updates + strong passwords", -0.6, 3.45, "0.3", (8.4, 1.2, 0.6), "green", hot=["0.3"])], "red",
    ("Is Linux safe from every virus? |No. No system is. Linux servers |are attacked every day. What protects them is |quick updates, strong passwords, and people who watch. That is why the world needs you.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    B("App", -5.6, 0.8, "0", (3.4, 1.5, 0.7), "blue", until="1.0"), B("?", 0, 0.8, "0", (3.4, 1.5, 0.7), "amber", d=8, until="0.1"), B("Kernel", 0, 0.8, "0.1", (3.4, 1.5, 0.7), "amber", hot=["0.1"], until="1.0"), B("file on the disk", 5.6, 0.8, "0", (4.2, 1.5, 0.7), "steel", d=16, until="1.0"),
    dict(k="distro", t="Ubuntu", color="red", items=["daily use"], pos=[-4.2, 0.4, 0], at="1", s=1.0, until="2.0"), dict(k="distro", t="Kali", color="blue", items=["security tools"], pos=[4.2, 0.4, 0], at="1", s=1.0, until="2.0"), T("same kernel", 0, 0.9, "1.1", 0.75, "amber", until="2.0"),
    B("Game", -5.0, 0.8, "2", (4.0, 1.6, 0.7), "red", sub="user 10162"), B("bank file", 5.0, 0.8, "2", (4.0, 1.6, 0.7), "green", sub="owner: 10145"), dict(k="tag", t="open", pos=[-2.2, 0.9, 1.0], at="2", d=20, color="red", to=[dict(at="2", d=34, pos=[1.8, 0.9, 1.0], len=30), dict(at="2.1", pos=[-2.2, 0.9, 1.0], len=20)]), T("permission denied", 0, -1.4, "2.1", 0.75, "red")]),
  "Now it is your turn. Say the answer before I do. Question one. An app wants to read a file from the disk. Who must it ask? Think for a moment. It asks |the kernel. No app touches the disk by itself.",
  "Question two. Ubuntu and Kali look different. What is the same inside both? It is |the kernel. Only the package around it changes.",
  "Question three. A game tries to open the file of your bank app. What does the kernel say? |Permission denied. The game is a different Linux user, and the file is not its own.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="1991", color="amber", at="0.1", lines=["Linus Torvalds", "a hobby kernel", "+ GNU tools"]), dict(big="Kernel", color="amber", at="0.2", lines=["the only one who", "touches", "the hardware"]), dict(big="Shell", color="green", at="0.3", lines=["reads the", "commands", "you type"]), dict(big="Distro", color="blue", at="0.4", lines=["same kernel,", "different", "package"])]),
  "Let us put it together. Linux began in |nineteen ninety one, as a hobby kernel, and joined with the GNU tools. |The kernel is the only one that touches the hardware. |The shell reads the commands you type. And |a distribution is the same kernel in a different package.",
  "Now you try. Take your phone, open settings, and look for the kernel version. If it is an Android phone, you will find a Linux number there. That is the kernel running in your hand, right now.")
L.scene("end", "", dict(type="end", next="What really happens when you type a command"),
  "In the next video, we type one single command, and follow it inside the machine, step by step. From the key under your finger, to the disk, and back to the screen. See you there.")
L.early("history.1", "history.2", "history.3", "mail.2")
L.save()
