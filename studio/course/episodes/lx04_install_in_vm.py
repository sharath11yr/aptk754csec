"""Linux 04 - Install Linux safely in a virtual machine: what it is, why it is safe, and every step."""
from lesson import Lesson
L = Lesson(__file__, "lx04", "Install Linux in a virtual machine", dict(
  title="Install Linux Safely in a Virtual Machine (Step by Step) | Linux for Cyber Security 04",
  playlist="Linux for Cyber Security",
  description="""Your own Linux, inside your own computer, without touching Windows. First we see what a virtual machine really is, in 3D. Then we install Ubuntu step by step, check the download, and take a snapshot, so you can break everything and get it back in seconds.

In this lesson:
- What a virtual machine is, and what the hypervisor does
- How much memory and disk to give
- Download, and check the file before you trust it
- Create, install, start
- Snapshots: the way back
- Real applications: the day a Linux website gave out a bad file, how cloud servers are rented, and how experts open dangerous files
- Four common doubts, and three practice questions

Programs in this lesson: VirtualBox (virtualbox.org) and Ubuntu (ubuntu.com). Always download from the official pages.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["A COMPUTER IN", "A COMPUTER"], size=160, items=[dict(k="laptop", pos=[0, -3.4, 0], s=1.5, at="0", title="Windows", fs=60, lines=[]), dict(k="block", t="Linux", sub="safe inside", pos=[0, 0.1, 1.2], size=[5.4, 2.5, 0.5], color="green", at="0", hot=["0"], hold=400)]),
  tags=["linux", "install linux", "virtual machine", "virtualbox ubuntu", "ubuntu install", "linux for beginners", "hypervisor", "vm snapshot", "cyber security lab", "cyber security course"]))
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(3, 1.2, 0.5), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.07), **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.0)], at=at, color=color, **k)
P = "asha@lab:~$"
line = lambda t, at, **k: dict(t=t, at=at, **k)
cmd = lambda t, at, **k: dict(t=t, p=k.pop("p", P), at=at, type=True, **k)
lap = lambda lines, at="0", x=0, y=-1.7, s=1.12, **k: dict(k="laptop", pos=[x, y, 0], s=s, at=at, title=k.pop("title", "Terminal"), fs=k.pop("fs", 56), lines=lines, **k)


FLAT = lambda t, x, y, at, c, **k: B(t, x, y, at, k.pop("size", (3.8, 1.9, 1.4)), c, **k)
L.scene("hook", "", dict(type="stage", acc="green", items=[
    lap([line("your photos, your games", "0", color="soft")], title="Windows", s=1.22, y=-2.1, fs=50), B("a whole computer", 0, 0.75, "0.1", (5.6, 2.1, 0.5), "green", z=1.0, sub="inside a window", hot=["0.1", "1.1"]),
    T("broken?", -7.0, 2.6, "1.0", 0.8, "red"), T("back in seconds", 6.5, 2.6, "1.1", 0.56, "green")]),
  "What if you had a second computer, that you can break, infect, or delete, and |ten seconds later, it's like new? And it costs nothing, and it lives inside the laptop you already have?",
  "It exists. It's called a virtual machine. |Every student of cyber security works in one. Today you'll understand what it really is, and then we install Linux in it. Your Windows stays exactly as it is.")
L.scene("title", "", dict(type="title", text="Linux in a Virtual Machine", n=4, at="0.1", size=0.84),
  "Lesson four. |Install Linux, safely.")

L.scene("idea", "What is a virtual machine?", dict(type="stage", acc="amber", items=[
    B("one building", 0, -2.35, "0", (14.6, 0.9, 1.6), "steel", hot=["0.1"], until="1.0"), B("your real computer", 0, -2.35, "1.0", (14.6, 0.9, 1.6), "steel", hot=["1.3"]), B("building manager", 0, -1.05, "0.3", (14.6, 1.1, 1.5), "amber", hot=["0.3", "1.2"], until="1.0"), B("hypervisor, for example VirtualBox", 0, -1.05, "1.0", (14.6, 1.1, 1.5), "amber", hot=["1.2"]),
    *[FLAT(t, x, 1.0, "0.2", c, d=i * 9, until="1.0") for i, (t, x, c) in enumerate([("flat 1", -5.2, "blue"), ("flat 2", 0, "green"), ("flat 3", 5.2, "violet")])],
    *[FLAT(t, x, 1.0, "1.0", c, sub=u, hot=h) for t, u, x, c, h in [("Windows", "your own system", -5.2, "blue", []), ("Linux", "virtual machine 1", 0, "green", ["1.1"]), ("Kali", "virtual machine 2", 5.2, "violet", ["1.1"])]],
    T("own door, own lock", 0, 2.85, "0.4", 0.66, "green", until="1.0")]),
  "Think of |one big building. In it, there are |many flats. Each flat has its own door, its own kitchen, its own people. They share the walls and the water, but they don't walk into each other's rooms. And |a manager takes care that everybody gets a share. |Own door, own lock.",
  ("A computer can do the same. The building is your real hardware. |A virtual machine is one flat. It thinks that it is a full computer, with its own processor, memory, disk and screen. And the manager is a program called |the hypervisor. It gives each flat a piece of |your real computer.", "Virtual machine = a computer made by software"))
L.scene("how", "How does it work inside?", dict(type="stage", acc="blue", items=[
    B("Linux in the VM", 0, 3.1, "0", (6.4, 1.3, 0.8), "green", hot=["0.1", "0.4"]), B("hypervisor", 0, 0.9, "0", (6.4, 1.3, 0.8), "amber", d=8, hot=["0.2"]), B("Windows", 0, -1.3, "0", (6.4, 1.3, 0.8), "blue", d=16), dict(k="disk", pos=[6.4, -1.3, 0], s=1.15, at="0.3", hot=["0.3"]),
    G("write to the disk", -2.0, 4.1, "0.1", "green", s=0.8, to=[dict(at="0.2", pos=[-5.6, 0.9, 1.0]), dict(at="0.3", pos=[-5.6, -1.3, 1.0]), dict(at="0.3", d=36, pos=[6.4, 0.2, 1.0], len=30)], until="1.1"), dict(k="block", t="ubuntu.vdi", pos=[6.4, 0.6, 0], size=[3.6, 1.1, 0.6], color="steel", at="1.1", mono=True, hot=["1.1"]), T("Linux disk = one file", 6.4, 1.75, "1.1", 0.46, "soft"), T("delete the file, and it is gone", 0, -2.6, "1.2", 0.56, "soft")]),
  "What happens inside? Linux in the machine says, |write this to my disk. It thinks the disk is real. But the hypervisor |catches the request, and writes it into |a normal file on your Windows disk. Linux gets the answer, done, and |never notices.",
  "So the whole disk of your Linux is only |one big file on Windows. That's why it is so safe. Copy the file, and you've copied a computer. |Delete it, and the computer is gone. Windows doesn't care.")

L.scene("need", "Step 1: does my laptop have enough?", dict(type="stage", acc="amber", items=[
    dict(k="ram", pos=[-5.6, 1.9, 0], s=1.3, at="0.1"), T("memory", -5.6, 0.7, "0.1", 0.6), dict(k="disk", pos=[-5.6, -1.2, 0], s=1.2, at="0.3"), T("25 GB free", -5.6, -2.5, "0.3", 0.6),
    *[dict(k="block", t="", pos=[-0.9 + i * 1.12, 2.2, 0], size=[1.0, 1.4, 0.7], color="blue" if i < 4 else "green", at="0.1" if i < 4 else "0.2", d=(i % 4) * 5, fill="#2b5f9e" if i < 4 else "#2f8f6e") for i in range(8)], T("Windows 4 GB", 0.8, 0.95, "0.1", 0.52, "blue"), T("Linux 4 GB", 5.3, 0.95, "0.2", 0.52, "green"),
    T("8 GB laptop: possible, a bit slow", 2.9, 3.7, "0.2", 0.55, "soft"), B("Virtualization: Enabled", 2.9, -1.2, "1.1", (8.6, 1.5, 0.8), "green", hot=["1.1"]), T("Task Manager, Performance, CPU", 2.9, -2.6, "1", 0.5, "soft")]),
  "Step one. Is your laptop strong enough? The memory is shared. Ubuntu wants about six gigabytes to be comfortable. If you have |eight, you can give |four to Linux, and keep four for Windows. It works, but a bit slowly. With sixteen, it's easy. And you need about |twenty five gigabytes free on the disk.",
  "One more thing. Open the task manager in Windows, performance, C P U. Look for the word virtualization. |It must say, enabled. It means, your processor helps the hypervisor. If it says disabled, wait for the common doubts at the end.")

L.scene("get", "Step 2: download, and check the file", dict(type="stage", acc="violet", items=[
    B("virtualbox.org", -4.6, 3.2, "0.1", (6.0, 1.2, 0.7), "blue", mono=True, sub="the hypervisor"), B("ubuntu.com", 4.6, 3.2, "0.2", (6.0, 1.2, 0.7), "green", mono=True, sub="Ubuntu Desktop LTS"), G("ubuntu.iso", 4.6, 1.6, "0.3", "green", s=1.05),
    B("fingerprint of your file", -4.6, 0.1, "1.1", (7.4, 1.7, 0.8), "amber", sub="9f3a 77c1 ... 08be", hot=["1.1", "1.3"]), B("fingerprint on ubuntu.com", 4.6, 0.1, "1.2", (7.4, 1.7, 0.8), "amber", sub="9f3a 77c1 ... 08be", hot=["1.2", "1.3"]), T("the same: safe to use", 0, -1.6, "1.3", 0.8, "green", until="1.4"), T("different: delete it", 0, -1.6, "1.4", 0.8, "red"),
    T("certutil -hashfile ubuntu.iso SHA256", 0, -2.7, "1.1", 0.5, "soft", mono=True)]),
  "Step two. You need two things, only from the official pages. |VirtualBox, that's the hypervisor. And |Ubuntu Desktop, the version with the letters L T S. It means, long support. You get |one big file. An I S O. It's like a D V D in one file.",
  ("Now a habit that makes you different from other beginners. Check the file. Every file has a fingerprint, a long number called S H A two fifty six. This command shows |the fingerprint of your file. The page of Ubuntu shows |the right one. Compare them. |The same? Good. |Only one letter different? Delete it.", "Same fingerprint = the same file, bit for bit"))
L.scene("make", "Step 3: build the machine", dict(type="stage", acc="green", items=[
    B("new machine", 0, 3.4, "0", (5.2, 1.2, 0.8), "green"), *[dict(k=k, pos=[x, 0.9, 0], s=1.15, at=a) for k, x, a in [("cpu", -6.2, "0.1"), ("ram", -2.0, "0.2"), ("disk", 2.2, "0.3")]], G("ubuntu.iso", 6.4, 1.1, "0.4", "green", s=1.0),
    *[T(t, x, -0.5, a, 0.66) for t, x, a in [("2 cores", -6.2, "0.1"), ("4 GB or more", -2.0, "0.2"), ("25 GB or more", 2.2, "0.3"), ("in the drive", 6.4, "0.4")]], T("like buying parts, but free", 0, -2.2, "1.1", 0.7, "amber")]),
  "Step three. Press new, and build your machine. It's like buying parts in a shop. |Two processor cores. |Four gigabytes of memory, or more. |A disk of twenty five gigabytes. And then you put |the I S O file into the drive.",
  "And if you choose a wrong number? No problem. Switch the machine off, change the number, switch it on. |With a real computer, you need a screwdriver.")
L.scene("install", "Step 4: start, and install", dict(type="stage", acc="green", items=[
    lap([line("Try or Install Ubuntu", "0.1", color="green"), line("Language, keyboard", "0.2"), line("Erase disk and install Ubuntu", "1.0", color="amber", hl="1.1"), line("Name:      asha", "2.1"), line("Computer:  lab", "2.2"), line("Password:  ********", "2.3")], title="Ubuntu in the VM", x=-3.4, s=1.14, fs=50), dict(k="disk", pos=[5.6, 2.0, 0], s=0.9, at="1.2"), T("virtual disk: erased", 5.6, 0.95, "1.2", 0.5, "green"), dict(k="disk", pos=[5.6, -0.7, 0], s=1.25, at="1.3"), T("your real disk: not touched", 5.4, -2.0, "1.3", 0.5, "soft"), T("asha@lab:~$", 5.6, 3.6, "2.4", 0.75, "green", mono=True)]),
  "Step four. Press start. The machine wakes up, and |finds the I S O, like an old computer finds a D V D. Choose install, |your language, and your keyboard.",
  ("And now comes the sentence that scares everybody. |Erase disk, and install Ubuntu. Don't be afraid. Which disk does it mean? Only |the virtual one, the empty file that we made. It can't even see |your real disk.", "It erases only the virtual disk"),
  "Then give |your name, |a name for the computer, and |a good password. Do you see what these two names will become? |The prompt. Asha, at lab. Wait a few minutes, start it again, and Linux is yours.")
L.scene("snap", "Step 5: the snapshot, your way back", dict(type="stage", acc="amber", items=[
    B("clean Linux", -6.0, 2.4, "0", (4.2, 1.9, 1.0), "green", hot=["0.1", "1.3"]), G("snapshot", -6.0, 0.6, "0.1", "amber", s=1.0), W([[-3.8, 2.4, 0], [-2.8, 2.4, 0.1], [-1.9, 2.4, 0]], "0.2", "green"), B("you try things", 0.2, 2.4, "0.2", (4.2, 1.9, 1.0), "blue"), W([[2.4, 2.4, 0], [3.2, 2.4, 0.1], [4.0, 2.4, 0]], "1.1", "red"), B("broken", 6.2, 2.4, "1.1", (4.2, 1.9, 1.0), "red", hot=["1.1"]),
    W([[6.2, 1.2, 0], [0.2, -2.0, 1.0], [-4.6, 0.2, 0.4]], "1.2", "amber", r=0.1, len=40), T("restore", 0.2, -0.5, "1.2", 0.8, "amber")]),
  "Step five, and most people forget it. As soon as Linux is clean and ready, take |a snapshot. It's a photo of the whole machine. The disk, and if you like, even the memory. |Then try whatever you want.",
  ("One day, you delete the wrong folder, and |nothing starts any more. On a real laptop, that's a bad evening. Here, you press |restore. And in a few seconds, |you're back at the photo. That's why we learn here without fear.", "Snapshot first, then experiment"))

L.scene("app1", "Real application 1: the day of the bad file", dict(type="stage", acc="red", items=[
    B("linuxmint.com", -5.4, 2.6, "0.1", (5.4, 1.5, 0.8), "green", mono=True), W([[-2.6, 2.6, 0], [0, 2.6, 0.1], [2.6, 2.6, 0]], "0.2", "green", until="0.3"), B("real ISO", 5.4, 2.6, "0.2", (5.0, 1.5, 0.8), "green", sub="fingerprint 1"), B("changed ISO", 5.4, -0.2, "0.3", (5.0, 1.5, 0.8), "red", sub="fingerprint 2", hot=["0.3", "1.1"]), W([[-4.6, 1.7, 0], [-1.6, 0.2, 0.2], [2.7, -0.2, 0]], "0.3", "red"),
    T("February 2016", -5.4, 4.0, "0.1", 0.55, "soft"), T("not equal: caught", 0, -2.2, "1.1", 0.85, "amber")]),
  "Is the fingerprint really important? Application one. |February twenty sixteen. The website of Linux Mint, a famous distribution. The download link led to |the real file. Then attackers broke into the website, and changed the link. For some hours, people got |another file, a Linux with a back door inside.",
  ("The page looked the same. The file name looked good. But |the fingerprint was different. Whoever checked it against the right number, saw it at once. It takes one minute. Now you know why we did it.", "Change the file, and the fingerprint changes"))
L.scene("app2", "Real application 2: renting a flat in the cloud", dict(type="stage", acc="blue", items=[
    dict(k="rack", pos=[-6.0, 0.4, 0], rot=[0, 0.2, 0], s=1.15, at="0"), T("one real server", -6.0, -2.65, "0", 0.55, "soft"), B("hypervisor", 2.6, -1.8, "0.1", (9.6, 1.1, 1.0), "amber", hot=["0.1"]), *[FLAT(t, -0.8 + (i % 3) * 3.4, 0.1 + (i // 3) * 1.9, "0.2", c, d=i * 8, size=(3.0, 1.5, 0.9)) for i, (t, c) in enumerate([("shop", "green"), ("school", "blue"), ("game", "violet"), ("bank", "green"), ("news", "blue"), ("yours", "amber")])],
    T("ready in about a minute", 2.6, 3.7, "1.1", 0.66, "green")]),
  "Application two. When a company says, our server is in the cloud, what is it? Somewhere there is a real server, very strong. On it runs |a hypervisor, and above it live |many virtual machines, of different customers.",
  "You press a button on a website, and |about a minute later, your own Linux server is running. Nobody carried a computer. Somebody only gave you a flat in the building. The same idea that is now on your laptop.")
L.scene("app3", "Real application 3: opening a dangerous file", dict(type="stage", acc="violet", items=[
    dict(k="block", t="", pos=[0, 0.7, -0.6], size=[8.6, 5.0, 2.4], color="violet", glass=True, at="0.1"), T("virtual machine, no network", 0, 3.75, "0.1", 0.58, "violet"), G("strange file", -6.7, 1.9, "0", "red", s=0.9, to=[dict(at="0.2", pos=[0, 1.9, 1.2], len=30)]), B("what does it do?", 0, -0.3, "0.3", (5.6, 1.5, 0.7), "amber", z=0.9, hot=["0.3"]),
    dict(k="person", pos=[7.0, 0.4, 0], color="blue", at="0", s=1.1), T("analyst", 7.0, -1.35, "0", 0.55, "soft"), T("restore, and all is clean", 0, -2.6, "1.1", 0.66, "green")]),
  "Application three. An expert gets a strange file from a mail. Is it dangerous? He never opens it on his own laptop. He puts it into |a virtual machine without network, |opens it there, and |watches what it does. Which files does it touch? Whom does it want to call?",
  ("And when he's finished, he presses |restore. The machine forgets everything. This is real work, done every day by people who defend companies. One warning. The wall is strong, but it's not magic. So they keep the hypervisor updated, and share no folders with that machine.", "Open the danger behind glass, then restore"))

L.doubts(
  ("Can the VM damage my Windows?", [B("Windows", -5.4, 1.4, "0", (4.6, 2.4, 1.0), "blue"), dict(k="block", t="", pos=[0, 1.2, 0], size=[0.3, 4.4, 2.6], color="amber", glass=True, at="0.1", hot=["0.1"]), B("Linux", 5.4, 1.4, "0", (4.6, 2.4, 1.0), "green"), G("shared folder", 5.0, -1.4, "0.2", "red", s=0.9, to=[dict(at="0.2", d=14, pos=[-4.6, -1.4, 1.0], len=36)])], "amber",
    ("Can the virtual machine damage my Windows? In normal use, no. |There's a wall between them. But a shared folder is |a door in that wall. If Linux deletes a file in the shared folder, it's gone in Windows too. So share only one folder, and only if you need it.", "")),
  ("What if virtualization is disabled?", [lap([line("VT-x is disabled", "0", color="amber", hl="0")], x=-4.6, y=-1.8, s=0.92, title="error", fs=66), B("restart, open BIOS / UEFI", 4.4, 2.9, "0.1", (7.6, 1.3, 0.8), "steel"), B("Virtualization: Enabled", 4.4, 1.1, "0.2", (7.6, 1.3, 0.8), "green", hot=["0.2"]), T("Intel VT-x, or AMD SVM", 4.4, -0.2, "0.2", 0.52, "soft")], "red",
    ("What if virtualization is disabled, and VirtualBox shows an error? The helper in your processor is only switched off. |Restart, open the settings of the board, called BIOS or U E F I, and look for virtualization, V T x, or S V M. |Switch it on, save, done. Nothing is broken.", "")),
  ("Is WSL not the same?", [B("WSL", -4.8, 2.0, "0", (5.4, 1.9, 0.9), "blue", sub="Linux commands in Windows"), B("virtual machine", 4.8, 2.0, "0", (5.4, 1.9, 0.9), "green", sub="a full computer", hot=["0.2"]), T("fast, small", -4.8, 0.2, "0.1", 0.62, "soft"), T("own screen, own network", 4.8, 0.2, "0.2", 0.58, "soft"), T("snapshots", 4.8, -0.8, "0.3", 0.72, "green")], "blue",
    ("Windows has W S L, Linux inside Windows. Isn't that enough? For learning commands, |it's good and fast. But we want to see how Linux starts, change its network, break it and repair it. For that, |you want a full machine, with |snapshots.", "")),
  ("My laptop is a Mac. What now?", [B("Mac with Intel", -4.8, 1.8, "0.1", (5.6, 1.7, 0.9), "steel", sub="the normal ISO"), B("Mac with Apple chip", 4.8, 1.8, "0.2", (5.6, 1.7, 0.9), "violet", sub="the ARM64 ISO", hot=["0.2"]), T("same Linux, other processor language", 0, -0.6, "0.3", 0.66, "amber"), T("which chip?", 0, 3.6, "0", 0.8)], "violet",
    ("I have a Mac. What now? Look which chip it has. |With an Intel chip, take the normal file. |With an Apple chip, M one or newer, take the file for A R M. It's the same Linux, only |written for another processor. All the commands of this course stay the same.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    dict(k="disk", pos=[-4.6, 1.2, 0], s=1.3, at="0", until="1.0"), T("Linux writes. where does it go?", 0, 3.4, "0", 0.75, until="1.0"), B("one file on Windows", 3.6, 1.2, "0.1", (6.4, 1.6, 0.8), "green", until="1.0", hot=["0.1"]),
    B("9f3a ... 08be", -4.2, 1.6, "1", (6.2, 1.5, 0.8), "green", mono=True, until="2.0"), B("9f3a ... 08bf", 4.2, 1.6, "1", (6.2, 1.5, 0.8), "red", mono=True, until="2.0"), T("delete, download again", 0, -0.4, "1.1", 0.8, "red", until="2.0"),
    B("before the experiment", -4.0, 1.6, "2", (6.6, 1.5, 0.8), "steel"), G("snapshot", 3.4, 1.6, "2.1", "amber", s=1.5)]),
  "Your turn. Question one. Linux in the machine saves a photo to its disk. Where is this photo really? |Inside one big file, on your Windows disk.",
  "Question two. The two fingerprints are the same, only the last letter is different. Can you use the file? |No. One letter is enough. Delete it, and download it again from the official page.",
  "Question three. You want to try something risky. What do you do first? |Take a snapshot. Always the photo first, then the experiment.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="VM", color="green", at="0.1", lines=["a computer made", "by software"]), dict(big="Hypervisor", size=0.4, color="amber", at="0.2", lines=["the manager,", "shares the real", "hardware"]), dict(big="Check", color="violet", at="0.3", lines=["same fingerprint,", "or delete it"]), dict(big="Snapshot", size=0.46, color="blue", at="0.4", lines=["a photo,", "your way back"])]),
  "Let us put it together. |A virtual machine is a computer made by software. |The hypervisor gives it a part of the real hardware. |Check the fingerprint before you use a file. And |the snapshot is your way back.",
  "Now it's your turn to do it. Install it today, take the snapshot, and call it, clean. In all the next lessons, we work together in this machine.")
L.scene("end", "", dict(type="end", next="How Linux starts: from power button to login"),
  "Did you see all those lines that run over the screen when Linux starts? In the next video, we stop the film, and look at every step, from the power button to the login. See you there.")
L.save()
