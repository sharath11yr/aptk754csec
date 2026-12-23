"""Linux 35 - Disks, mount and df."""
from lesson import Lesson
L = Lesson(__file__, "lx35", "Disks, mount and df", dict(
  title="Disks, mount and df: Where Does the USB Stick Appear? | Linux for Cyber Security 35",
  playlist="Linux for Cyber Security",
  description="""You plug in a USB stick. On other systems, a new letter appears, D or E. On Linux, there is no letter. The stick becomes a folder, in the middle of the tree. How does that work? And why is a disk full, although you have deleted the big file?

In this lesson:
- From the metal to the folder: disk, partition, file system
- lsblk: see all your disks
- mount: hang a tree into the tree
- df and du: how full, and what fills it
- Why you should never just pull out the stick
- /etc/fstab: what is there after every boot
- Real applications: a full disk without a big file, a /tmp where nothing can start, and a stolen laptop
- Four common doubts, and three practice questions

Commands in this lesson: lsblk, df -h, df -i, du -sh, sudo mount, sudo umount, findmnt, lsof +L1, sync

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["DISK FULL,", "NO BIG FILE?"], items=[dict(k="block", t="df: 100%", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="du: 12 GB", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'mount', 'df du', 'lsblk', 'fstab', 'disk full linux', 'luks encryption', 'linux for beginners', 'learn linux', 'cyber security course']))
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
    B("Windows", -5.0, 3.1, "0", (5.4, 1.1, 0.9), "steel"), *[B(t, -6.6 + i * 1.7, 1.6, "0", (1.4, 1.1, 0.8), c, mono=True, h=0.6, d=8 + i * 6) for i, (t, c) in enumerate([("C:", "steel"), ("D:", "steel"), ("E:", "amber")])], B("Linux", 4.6, 3.1, "0.1", (5.4, 1.1, 0.9), "green"), row("/", 1.6, "0.1", "green", x=4.6, w=2.0, h=0.7), T("no letters. only one tree", 4.6, 0.5, "0.1", 0.5, "soft", d=12), T("so where is my USB stick?", 0, -1.4, "0.2", 0.8, "amber")]),
  "You plug in a U S B stick. On Windows, a new letter appears, for example E. |But Linux doesn't have any letters. It only has one tree, which begins at slash. |So where's the stick?",
  "It becomes a folder, somewhere in the middle of the tree. This sounds strange, but after this lesson, you'll find it much better.")
L.scene("title", "", dict(type="title", text="Disks, mount and df", n=35, at="0.1"),
  "Lesson thirty five. |Disks, mount, and D F.")
L.scene("layers", "From the metal to the folder", dict(type="stage", acc="amber", items=[
    dict(k="disk", pos=[-6.4, 2.3, 0], at="0", s=1.1), T("/dev/sda", -6.4, 0.6, "0", 0.5, "soft", mono=True), go(-4.8, -3.6, 2.3, "0.1"), B("partition", -1.5, 2.3, "0.1", (3.9, 1.6, 0.9), "blue", sub="/dev/sda1"), go(0.6, 1.4, 2.3, "0.2"), B("file system", 3.3, 2.3, "0.2", (3.6, 1.6, 0.9), "violet", sub="ext4: shelves, lists", h=0.46), go(5.2, 5.8, 2.3, "1.0"), B("folder", 7.2, 2.3, "1.0", (2.7, 1.6, 0.9), "green", sub="/data", hot=["1.0"], h=0.46), T("empty hall  ->  rooms  ->  shelves  ->  a door", 0, -0.5, "1.1", 0.6, "amber")]),
  "How does metal become a folder? A disk is only a row of numbers, like an empty hall. |First, you divide it into rooms, the partitions. |Then you put shelves into a room, with lists of what's where. That's the file system. On Linux, it's often E X T four.",
  ("|And at the end, you need a door into this room. The door is an empty folder in your tree. |This last step is called mount. And now, everybody can go in, without knowing that there's another disk behind the door.", "Mount = give the disk a door in the tree"))
L.scene("lsblk", "See your disks", dict(type="stage", acc="green", items=[
    lap([cmd("lsblk", "0", p="$"), line("NAME   SIZE TYPE MOUNTPOINTS", "0", d=12, color="soft"), line("sda    256G disk", "0.1", color="blue"), line(" sda1    1G part /boot", "0.1", d=8), line(" sda2  255G part /", "0.1", d=12, hl="0.2", color="green"), line("sdb     32G disk", "0.3", color="amber", hl="0.3"), line(" sdb1   32G part", "0.3", d=8, color="amber")], x=-2.8, s=1.28, fs=48), T("the main tree", 6.3, 1.8, "0.2", 0.5, "green"), T("the stick:", 6.3, 0.6, "0.3", 0.5, "amber"), T("no door yet", 6.3, -0.1, "0.3", 0.5, "amber", d=8)]),
  "This command shows all your disks, as a list of blocks. |Here's the first one, with two rooms. |The second room is the main tree, slash. |And here's something new, thirty two gigabytes. That's the stick. It's there, but it has no door yet.",
  "Use this command before every work on a disk. A wrong letter here means the wrong disk, and that has cost many people all their photos.")
L.scene("mount", "Hang the stick into the tree", dict(type="stage", acc="violet", items=[
    row("$ sudo mkdir /mnt/stick", 3.3, "0.1", "steel", x=-3.4, w=8.6, h=0.5), row("$ sudo mount /dev/sdb1 /mnt/stick", 2.1, "0.2", "green", x=-1.9, w=11.6, h=0.5, hot=["0.2"]), B("/mnt/stick", -5.6, 0.0, "0.3", (4.6, 1.2, 0.9), "green", mono=True), go(-3.1, -1.6, 0.0, "0.3", "green"), *[B(t, 0.6 + i * 3.0, 0.0, "0.3", (2.6, 1.1, 0.9), "amber", mono=True, h=0.42, d=i * 8) for i, t in enumerate(["photos", "a.pdf", "music"])], T("$ sudo umount /mnt/stick", -2.0, -1.6, "1.0", 0.55, "red", mono=True), T("(without the n)", 4.4, -1.6, "1.0", 0.42, "soft", d=12)]),
  "On a desktop, it happens by itself. But let us do it by hand once. |First, an empty folder. That's the door. |Then mount, which room, and which door. |And now you go into this folder, and you're on the stick.",
  ("|At the end, U mount, without the N, takes the door away. The files aren't gone. They're on the stick, only the door is closed. If it says, busy, then somebody is still in this folder, perhaps your own terminal.", "mount what where"))
L.scene("space", "How full, and what fills it?", dict(type="stage", acc="blue", items=[
    lap([cmd("df -h", "0.1", p="$"), line("Filesystem  Size  Used Avail Use% Mounted", "0.1", d=10, color="soft"), line("/dev/sda2   250G  231G   19G  93% /", "0.1", d=14, color="red", hl="0.1"), cmd("sudo du -sh /var/* | sort -h", "0.2", p="$"), line("1.2G  /var/cache", "0.3"), line("4.1G  /var/lib", "0.3", d=4), line("180G  /var/log", "0.3", d=8, color="red", hl="0.3")], x=-2.8, s=1.28, fs=44), T("df: how full?", 6.3, 2.7, "0.1", 0.5, "blue"), T("du: what fills it?", 6.3, 1.2, "0.2", 0.45, "green"), T("found!", 6.3, -0.3, "0.3", 0.65, "red")]),
  "Two commands belong together. |D F shows how full every disk is. H makes the numbers easy to read. Ninety three percent, that's getting dangerous. |And D U adds up the folders, so you see what fills it. You know the pipe to sort. |There, the logs!",
  ("So first D F, which disk? Then D U, which folder? And then you go one level deeper, and again, until you've found it.", "df = the disk.   du = the folder"))
L.scene("pull", "Don't just pull it out", dict(type="stage", acc="red", items=[
    B("cp film.mkv", -6.0, 2.8, "0", (4.4, 1.3, 0.9), "blue", mono=True, sub="ready!  says cp"), go(-3.6, -1.9, 2.8, "0.1"), dict(k="ram", pos=[0, 2.8, 0], at="0.1", s=0.9), T("memory first: fast", 0, 1.6, "0.1", 0.45, "amber"), go(1.9, 4.0, 2.8, "0.2", "red"), dict(k="disk", pos=[6.0, 2.8, 0], at="0.2", s=0.9), T("then the stick: slow", 6.0, 1.6, "0.2", 0.45, "red"), T("pull it out now = half a film", 0, 0.0, "0.3", 0.65, "red"), T("umount waits until everything is written", 0, -1.4, "1.0", 0.6, "green")]),
  "Copy says, ready. But is it? |To be fast, Linux first writes into the memory, |and only then, slowly, onto the stick. |If you pull it out now, half of the film is missing, or even the list on the stick is broken.",
  ("|U mount writes the rest first, and then it closes the door. So that's why your computer sometimes says, please wait. It's not a formality. It's still writing.", "First umount, then pull"))
L.scene("fstab", "The same after every boot: /etc/fstab", dict(type="stage", acc="amber", items=[
    *[B(t, x, 2.8, a, (w, 1.3, 0.9), c, mono=True, sub=u, hot=[a], h=0.46) for t, u, x, w, a, c in [("UUID=7f3a..", "which one", -6.3, 4.3, "0.1", "blue"), ("/data", "which door", -2.6, 2.6, "0.2", "green"), ("ext4", "which shelves", 0.2, 2.5, "0.3", "violet"), ("defaults,nofail", "how", 4.2, 5.0, "0.4", "amber")]], T("a UUID never changes. sdb can be another disk tomorrow", 0, 1.0, "1.0", 0.48, "soft"), T("one mistake: the machine may not start", 0, -0.2, "1.1", 0.6, "red"), B("$ sudo mount -a", 0, -1.6, "1.2", (7.0, 1.1, 0.9), "green", mono=True)]),
  "And how does Linux know this after a reboot? There's a small table, F S tab. |Which one? |Which door? |Which kind of file system? |And how? No fail means, start anyway, even if this disk isn't there.",
  ("|The U U I D is like a serial number. S D B could be another disk tomorrow, this number not. |But be careful. With one mistake in this file, the machine may stop while it boots. |So test it before, with mount, minus A. If this gives no error, you can sleep well.", "Test fstab before you reboot"))

L.scene("app1", "Real application 1: full, but there is no big file", dict(type="stage", acc="red", items=[
    T("df: 100 %", -5.0, 3.2, "0", 0.85, "red", mono=True), T("du: 12 GB of 250", 4.4, 3.2, "0", 0.75, "green", mono=True, d=12), B("app.log, 238 GB", -4.6, 1.4, "0.1", (6.0, 1.2, 0.9), "steel", sub="deleted yesterday, with rm"), go(-1.4, 1.0, 1.4, "0.2", "red"), B("java", 3.8, 1.4, "0.2", (5.0, 1.2, 0.9), "red", mono=True, sub="still holds it open", hot=["0.2"]), B("$ sudo lsof +L1", 0, -0.4, "1.0", (7.4, 1.1, 0.9), "green", mono=True, hot=["1.0"]), T("restart this program: the space is back", 0, -1.6, "1.1", 0.55, "green")]),
  "Application one, a riddle that nearly every administrator meets once. The disk is full. But if you add up all folders, there are only twelve gigabytes! Where's the rest? |Yesterday, somebody deleted a huge log. |But the program still has it open, and goes on writing.",
  ("You know why. R M only takes the name out of the list. The file lives until the last one lets it go. |This command shows files that are open, but have no name any more. |Restart the program, and the space is back at once. Red Hat has its own article about it, because so many people ask.", "No name, but still there"))
L.scene("app2", "Real application 2: a folder where nothing can start", dict(type="stage", acc="green", items=[
    B("small hole in a website", -5.0, 2.9, "0", (6.6, 1.2, 0.9), "amber", h=0.48), go(-1.5, 0.4, 2.9, "0.1", "red"), row("/tmp/miner", 2.9, "0.1", "red", x=4.0, w=6.0, h=0.6), T("Permission denied", 4.0, 1.7, "0.2", 0.6, "green"), row("/tmp   nosuid,nodev,noexec", 0.4, "0.2", "green", w=10.4, h=0.6, hot=["0.2"]), T("no s.   no devices.   nothing starts here", 0, -0.7, "1.0", 0.55, "soft"), T("a step more, not a wall", 0, -1.8, "1.1", 0.5, "amber")]),
  "Application two. An attacker has found a small hole in a website. Where can they put their program? |In the folder T M P, because everybody may write there. |But on this server, it says permission denied. |Because the door has a rule, no exec. In this room, nothing can be started.",
  ("|The rules of a door also say, no S from lesson twenty nine, and no devices. Security checklists ask for all three on this folder. |A script can still be read by bash, you know that. So it's one step more for the attacker, and not a wall. But many simple attacks end exactly here.", "A door can have its own rules"))
L.scene("app3", "Real application 3: the stolen laptop", dict(type="stage", acc="violet", items=[
    dict(k="laptop", pos=[-5.6, 1.8, 0], s=0.6, at="0", title="Terminal", fs=70, lines=[line("asha's laptop", "0", color="green")]), T("strong password", -5.6, -0.3, "0", 0.45, "soft"), go(-3.0, -1.4, 2.0, "0.1", "red"), dict(k="disk", pos=[0.4, 2.2, 0], at="0.1", s=0.9), T("taken out", 0.4, 0.9, "0.1", 0.45, "red"), row("$ sudo mount /dev/sdb2 /mnt", 2.6, "0.2", "red", x=5.8, w=5.4, h=0.31), T("root on another computer", 5.8, 1.6, "0.2", 0.4, "red", d=12), T("all rights: worthless", 5.8, 0.8, "0.2", 0.5, "red", d=24), T("LUKS: the whole room is encrypted", 0, -1.3, "1.0", 0.65, "green"), T("without the password: only noise", 0, -2.2, "1.1", 0.48, "soft")]),
  "Application three. A laptop is stolen. The password is strong, so everything is safe? |No! The thief takes out the disk, |and mounts it on another computer, where they are root. You know what root means. All rights, all R W X, worthless.",
  ("Only one thing helps. |The disk itself must be encrypted. On Linux, this is called LUKS, and you can switch it on when you install the system. |Then a thief only sees noise. Is it on, on your laptop? L S B L K shows you a line with crypt.", "Rights protect a running system. Encryption protects the disk"))

L.doubts(
  ("The folder wasn't empty. Where are my files?", [T("the door is in front of them", 0, 2.8, "0.1", 0.75, "amber"), T("umount: they are there again", 0, 1.4, "0.2", 0.7, "green")], "amber",
    ("I mounted a disk on a folder that wasn't empty. Where are my files? |They're still there, but the new door is in front of them. |U mount, and you see them again.", "")),
  ("No space left, but df shows 40 %", [T("df -i", 0, 2.8, "0.1", 1.0, "blue", mono=True), T("millions of tiny files: no cards left", 0, 1.4, "0.2", 0.55, "red"), T("lesson 14", 0, 0.4, "0.2", 0.45, "soft", d=12)], "red",
    ("No space left, but D F says forty percent. How? |Add an I. |Perhaps all the cards for files are used up, by millions of tiny ones. You know them from lesson fourteen.", "")),
  ("My stick can't take a big film", [B("FAT32", -5.4, 2.6, "0.1", (4.6, 1.5, 0.9), "red", sub="at most 4 GB for one file"), B("exFAT", 0, 2.6, "0.2", (4.6, 1.5, 0.9), "green", sub="for every computer"), B("ext4", 5.4, 2.6, "0.2", (4.6, 1.5, 0.9), "blue", sub="Linux, with rights", d=10)], "blue",
    ("There's enough space on my stick, but the film doesn't fit. Why? |It has the old file system FAT thirty two, and there, one file can have four gigabytes at most. |Take ex FAT for all computers, or E X T four, if it's only for Linux.", "")),
  ("What are all these loop and tmpfs lines?", [B("loop", -4.6, 2.6, "0.1", (5.6, 1.5, 0.9), "steel", mono=True, sub="a file that plays a disk"), B("tmpfs", 4.6, 2.6, "0.2", (5.6, 1.5, 0.9), "violet", mono=True, sub="a disk in the memory")], "violet",
    ("D F shows many strange lines. What are they? |Loop is a file that's used like a disk, for example by snap. |And T M P F S lives only in the memory. After a reboot, it's empty.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("the disk is 98 % full. two commands", 0, 2.8, "0", 0.7, until="1.0"), T("df -h,  then  du -sh * | sort -h", 0, 0.8, "0.1", 0.75, "green", until="1.0", mono=True),
    T("umount: target is busy", 0, 2.8, "1", 0.85, "red", until="2.0", mono=True), T("somebody is in there: maybe you.  cd ~", 0, 0.8, "1.1", 0.7, "green", until="2.0"),
    T("a stick of a stranger, on the parking place", 0, 2.8, "2", 0.65), T("don't plug it in!", 0, 0.8, "2.1", 1.0, "red"), T("give it to the security team", 0, -0.5, "2.1", 0.5, "soft", d=14)]),
  "Your turn. Question one. The disk is nearly full. Which two commands? |D F for the disk, and D U for the folders.",
  "Question two. U mount says, busy. What do you check first? |If your own terminal is still standing in this folder. Go home first.",
  "Question three. You find a stick on the parking place. What do you do? |Never plug it in. That's an old trick. Give it to the security team.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="mount", color="violet", at="0.1", lines=["a door", "in the tree"]), dict(big="df, du", color="blue", at="0.2", lines=["how full, and", "what fills it"]), dict(big="umount", color="red", at="0.3", lines=["first write,", "then pull"]), dict(big="LUKS", color="green", at="0.4", lines=["rights don't", "stop a thief"])]),
  "Let us put it together. |Mount gives a disk a door in your tree. |D F shows how full it is, and D U shows what fills it. |U mount first, then pull it out. |And against a thief, only encryption helps.",
  "Now look at your own machine with L S B L K. Can you explain every line? And is there one with crypt?")
L.scene("end", "", dict(type="end", next="Logs and journalctl"),
  "In this lesson, the logs filled a whole disk. What's in there? Every login, every error, every service writes its diary. And if somebody was on your server last night, it's in there. That's the next video. See you there.")
L.save()
