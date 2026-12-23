"""Linux 14 - Inodes, hard links and soft links: the number behind every name."""
from lesson import Lesson
L = Lesson(__file__, "lx14", "Inodes and links", dict(
  title="Inodes, Hard Links and Soft Links: One File, Two Names | Linux for Cyber Security 14",
  playlist="Linux for Cyber Security",
  description="""Thirty backups, each one complete, and together they are hardly bigger than one. That is not a trick. It is one of the most beautiful ideas of Linux: the name of a file is not the file.

In this lesson:
- The inode: the card behind every file, and what is written on it
- What is not on the card: the name
- Hard link: a second name for the same number
- Soft link: a small file that holds only a path
- What happens to both when you delete the first name
- Why a hard link can't go to another disk, or to a folder
- Real applications: backups that share their files, a disk that is full although it has space, and a trap in /tmp that the kernel closes
- Four common doubts, and three practice questions

Commands in this lesson: ls -i, stat, ln, ln -s, df -i

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["ONE FILE", "TWO NAMES"], items=[dict(k="block", t="a.txt", pos=[-5.4, -0.9, 0], size=[4.6, 1.8, 0.9], color="blue", at="0", mono=True), dict(k="block", t="1188", pos=[0, -0.9, 0], size=[4.4, 2.2, 1.1], color="green", at="0", mono=True, hot=["0"], hold=400), dict(k="block", t="b.txt", pos=[5.4, -0.9, 0], size=[4.6, 1.8, 0.9], color="violet", at="0", mono=True)]),
  tags=["linux", "inode", "hard link", "soft link", "symbolic link", "ln command", "linux commands", "linux for beginners", "learn linux", "cyber security course"]))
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

name = lambda n, i, x, y, at="0", c="blue", ic="green", w=3.4, **k: [B(n, x - 1.0, y, at, (w, 1.0, 0.7), c, mono=True, **k), B(i, x + 1.85, y, at, (1.9, 1.0, 0.7), ic, mono=True, **k)]
L.scene("hook", "", dict(type="stage", acc="green", items=[
    *[B(f"day {i + 1}", -7.0 + i * 2.35, 2.4, "0", (2.0, 1.6, 0.9), "blue", sub="100 GB", d=i * 5) for i in range(7)], T("7 complete backups", 0, 3.9, "0", 0.55, "soft"), T("700 GB?", 0, 0.6, "0.1", 1.0, "red", until="0.2"), T("102 GB", 0, 0.6, "0.2", 1.2, "green"), T("how?", 0, -1.3, "1.0", 0.8, "amber")]),
  "Seven backups, one for every day. Each one is complete, with a hundred gigabytes. So together they need |seven hundred. But the disk says, |one hundred and two!",
  "|How can that be? The answer is something that you've met many times already. A small number, and a card.")
L.scene("title", "", dict(type="title", text="Inodes and links", n=14, at="0.1"),
  "Lesson fourteen. |Inodes, hard links, and soft links.")
L.scene("inode", "The card has a name: inode", dict(type="stage", acc="violet", items=[
    *name("a.txt", "1188", -5.0, 2.6, "0.1"), W([[-2.1, 2.6, 0], [-1.2, 2.8, 0.1], [-0.4, 2.6, 0]], "0.2", "green"), dict(k="block", t="", pos=[2.4, 1.0, 0], size=[5.2, 5.0, 0.8], color="violet", at="0.2"), T("inode 1188", 2.4, 3.0, "0.2", 0.6, "violet", z=0.8), *[T(t, 2.4, 2.2 - i * 0.62, a, 0.43, z=0.8, d=d) for i, (t, a, d) in enumerate([("kind and rights", "1.0", 0), ("owner, group", "1.0", 14), ("size", "1.0", 28), ("times", "1.0", 38), ("how many names", "1.0", 48)])],
    T("where the bytes are", 2.4, -0.95, "1.1", 0.45, "amber", z=0.8), T("the name is not here", -4.6, 0.2, "1.2", 0.55, "red")]),
  "Let us look at the picture once more. |In the list of the folder, there's a name and a number. The number leads to |a card. Now it gets its real name. Inode. Nobody is completely sure what the I stands for. Probably, index.",
  ("|On this card is everything that Linux knows about the file. What kind it is, who may use it, who it belongs to, how big it is, the times. And |where on the disk the bytes are. But look, what's missing? |The name! It's only in the list of the folder.", "inode = everything about a file, except its name"))
L.scene("see", "See the number yourself", dict(type="stage", acc="blue", items=[
    lap([cmd("ls -i a.txt", "0.1", p="$"), line("1188  a.txt", "0.1", d=18, color="green", hl="0.1"), line("", "1.0"), cmd("stat a.txt", "1.0", p="$"), line("Size: 6   Links: 1", "1.1", color="amber"), line("Inode: 1188", "1.1", d=6, color="green")], x=-3.0, s=1.2, fs=58), T("i = inode", 6.0, 2.4, "0.1", 0.65, "green"), T("shows the whole card", 6.0, 0.4, "1.1", 0.45, "amber")]),
  "Do you want to see it? |L S, minus I. There it is, the number in front of the name.",
  "And |stat, a dot T X T, |reads the whole card for you. Size, links, inode, all the times. You know this command from the file that lied about its age.")
L.scene("hard", "Hard link: a second name", dict(type="stage", acc="green", items=[
    *name("a.txt", "1188", -5.0, 3.0), *name("b.txt", "1188", -5.0, 1.2, "0.2", c="violet"), B("inode 1188", 2.0, 2.1, "0", (4.8, 1.8, 0.9), "green", sub="names: 1", until="0.3"), B("inode 1188", 2.0, 2.1, "0.3", (4.8, 1.8, 0.9), "green", sub="names: 2", hot=["0.3"]), B("hello", 7.0, 2.1, "0", (2.4, 1.6, 0.9), "steel", sub="bytes"),
    W([[-2.1, 3.0, 0], [-1.2, 2.8, 0.1], [-0.5, 2.4, 0]], "0", "blue"), W([[-2.1, 1.2, 0], [-1.2, 1.4, 0.1], [-0.5, 1.8, 0]], "0.2", "violet"), W([[4.4, 2.1, 0], [5.1, 2.2, 0.1], [5.8, 2.1, 0]], "0", "steel"), B("$ ln a.txt b.txt", 0, -0.8, "0.1", (8.6, 1.2, 0.9), "steel", mono=True), T("no original and no copy", 0, -2.2, "1.1", 0.6, "green")]),
  "If the name is only a line in a list, then one file could have two lines, right? Exactly. |L N, link. Old name, new name. |Linux writes a second line, with the same number. And on the card, |the count of names goes up to two.",
  "This is a hard link. Write something through B, and you read it in A. It's the same file. And please notice, |there's no original and no copy. Both names have the same value.")
L.scene("soft", "Soft link: a signpost", dict(type="stage", acc="amber", items=[
    *name("a.txt", "1188", -5.0, 3.0), *name("s.txt", "1202", -5.0, 0.6, "0.2", c="amber", ic="amber"), B("inode 1188", 2.0, 3.0, "0", (4.8, 1.3, 0.9), "green", sub="hello"), B("inode 1202", 2.0, 0.6, "0.2", (4.8, 1.3, 0.9), "amber", sub='only a path:  "a.txt"', hot=["0.3"]), W([[-2.1, 3.0, 0], [-1.2, 3.1, 0.1], [-0.5, 3.0, 0]], "0", "blue"), W([[-2.1, 0.6, 0], [-1.2, 0.7, 0.1], [-0.5, 0.6, 0]], "0.2", "amber"),
    W([[4.5, 0.6, 0.2], [7.6, 1.6, 0.5], [4.0, 1.75, 0.6], [-4.6, 1.75, 0.6], [-6.0, 2.4, 0.4]], "0.4", "amber", len=30), B("$ ln -s a.txt s.txt", 0, -1.2, "0.1", (9.4, 1.2, 0.9), "steel", mono=True), T("s.txt -> a.txt", 0, -2.4, "1.0", 0.65, "amber", mono=True)]),
  "And now the other kind. |L N, minus S. S for symbolic, or soft. Here, Linux makes |a new, tiny file with its own number. And what's in it? |Only a path. The text, a dot T X T. If you open it, the kernel reads this path, |and goes there.",
  ("|You know the arrow from lesson eight. It's like a signpost in the street. The sign isn't the city. It only says where the city is.", "Hard link = second name.   Soft link = signpost"))
L.scene("delete", "Now delete the first name", dict(type="stage", acc="red", items=[
    B("$ rm a.txt", 0, 3.5, "0", (6.0, 1.0, 0.9), "red", mono=True), B("b.txt", -5.2, 1.6, "0.1", (4.6, 1.2, 0.9), "violet", mono=True, sub="hard link", hot=["0.1"]), W([[-2.7, 1.6, 0], [-1.6, 1.8, 0.1], [-0.6, 1.6, 0]], "0.1", "violet"), B("hello", 1.6, 1.6, "0", (4.0, 1.2, 0.9), "green"), T("still there", 6.2, 1.6, "0.1", 0.65, "green"),
    B("s.txt", -5.2, -0.6, "0.2", (4.6, 1.2, 0.9), "amber", mono=True, sub="soft link", hot=["0.2"]), W([[-2.7, -0.6, 0], [-1.6, -0.4, 0.1], [-0.6, -0.6, 0]], "0.2", "amber"), T("a.txt ?", 1.6, -0.6, "0.2", 0.8, "red", mono=True), T("points to nothing", 6.0, -0.6, "0.2", 0.5, "red"), T("new a.txt?  the sign works again", 0, -2.1, "1.1", 0.5, "soft")]),
  "And this is where you see the difference. We remove the first name. |The hard link doesn't even notice. There's still one name, so the text is still there. |The soft link says, no such file or directory. The sign is still standing, but the city is gone.",
  ("We call it a broken link. But if somebody makes |a new file with this name, the sign works again, and shows the new one. It never knew the file. It only knew the path.", "Hard link follows the file, soft link follows the name"))
L.scene("limits", "Why two kinds?", dict(type="stage", acc="blue", items=[
    B("hard link", -4.6, 3.2, "0", (6.0, 1.1, 0.9), "violet"), B("soft link", 4.6, 3.2, "0", (6.0, 1.1, 0.9), "amber"), T("other disk", 0, 1.7, "0.1", 0.55), T("no: other numbers", -5.0, 1.7, "0.1", 0.45, "red"), T("yes", 5.0, 1.7, "0.3", 0.55, "green"), T("a folder", 0, 0.4, "0.2", 0.55), T("no: the tree gets circles", -5.0, 0.4, "0.2", 0.45, "red"), T("yes", 5.0, 0.4, "0.3", 0.55, "green"),
    B("/etc/localtime  ->  /usr/share/zoneinfo/Asia/Kolkata", 0, -1.5, "1.1", (15.6, 1.2, 0.9), "green", mono=True, h=0.46, hot=["1.1"])]),
  "Why do we need both? The hard link has two limits. |It can't go to another disk, because the numbers there mean something else. And |it can't point to a folder. If a folder could be its own grandchild, a program that walks through the tree would never come back. |The soft link can do both. It's only a text.",
  "And so you find soft links everywhere in Linux. How does your computer know its time zone? |This one signpost shows to the file of your city. Do you move to another country? Linux only changes the sign.")

L.scene("app1", "Real application 1: backups that share", dict(type="stage", acc="green", items=[
    B("Monday", -5.6, 3.0, "0", (4.4, 1.1, 0.9), "blue"), B("Tuesday", 5.6, 3.0, "0.1", (4.4, 1.1, 0.9), "violet"), B("photos: 100 GB", 0, 1.4, "0", (6.4, 1.3, 0.9), "green", hot=["0.2"]), W([[-5.6, 2.3, 0], [-5.0, 1.6, 0.1], [-3.4, 1.4, 0]], "0", "blue"), W([[5.6, 2.3, 0], [5.0, 1.6, 0.1], [3.4, 1.4, 0]], "0.2", "violet"), B("1 new letter", 5.6, -0.2, "0.3", (4.4, 1.0, 0.9), "amber"), W([[6.6, 2.3, 0], [7.4, 1.4, 0.1], [6.8, 0.4, 0]], "0.3", "amber"),
    T("delete Monday: Tuesday stays complete", -1.6, -1.7, "1.1", 0.5, "green")]),
  "Application one, our seven backups. On Monday, everything is copied. |On Tuesday, the program looks at every file. Has it changed? No? Then it doesn't copy it. |It only writes a hard link to Monday's file. Only what's new |is really stored.",
  ("So every day looks complete, but the same photo is on the disk only once. And you can |delete Monday without fear. Tuesday still has its names. Programs like R sync and Back In Time work exactly like this.", "Every day complete, every file only once"))
L.scene("app2", "Real application 2: full, although there is space", dict(type="stage", acc="red", items=[
    T("No space left on device", 0, 3.5, "0", 0.7, "red"), B("$ df -h", -4.8, 1.9, "0.1", (5.0, 1.2, 0.9), "steel", mono=True), B("40 % free", -4.8, 0.3, "0.1", (5.0, 1.2, 0.9), "green", d=10), B("$ df -i", 4.8, 1.9, "1.0", (5.0, 1.2, 0.9), "steel", mono=True, hot=["1.0"]), B("0 cards left", 4.8, 0.3, "1.0", (5.0, 1.2, 0.9), "red", d=10), T("6 million tiny session files", 0, -1.5, "1.1", 0.6, "amber")]),
  "Application two. A website stops. The message is, no space left on device. You look, and |forty percent of the disk is free! Is Linux lying?",
  ("No. You've run out of something else. |D F, minus I, shows it. No inodes left. On many disks, the number of cards is fixed when the disk is formatted. And every file needs one, even a tiny one. In one real case, a web server had collected |more than six million small files of old sessions. Clean them up, and it works again.", "Every file costs one inode"))
L.scene("app3", "Real application 3: a trap in /tmp", dict(type="stage", acc="violet", items=[
    B("program of root", -5.4, 2.9, "0", (5.8, 1.3, 0.9), "red", sub="writes /tmp/report"), B("/tmp/report", 0.8, 2.9, "0.1", (5.0, 1.3, 0.9), "amber", mono=True, sub="a soft link!", hot=["0.1"]), B("/etc/passwd", 6.6, 2.9, "0.2", (4.6, 1.3, 0.9), "blue", mono=True), W([[-2.4, 2.9, 0], [-2.0, 3.0, 0.1], [-1.8, 2.9, 0]], "0.1", "red"), W([[3.4, 2.9, 0], [3.8, 3.0, 0.1], [4.2, 2.9, 0]], "0.2", "amber", until="1.1"), T("written over", 6.6, 1.5, "0.2", 0.55, "red", until="1.1"),
    dict(k="block", t="", pos=[3.8, 2.2, 0.3], size=[0.25, 3.0, 1.8], color="green", glass=True, at="1.1"), T("kernel: whose link is this?", 0, 0.6, "1.1", 0.6, "green"), T("not yours: refused", 0, -0.6, "1.2", 0.6, "green"), T("fs.protected_symlinks = 1", 0, -1.9, "1.2", 0.5, "soft", mono=True, d=12)]),
  "Application three, for defenders. A program of root always writes its report to the same file in slash T M P. But there, everybody may write. So a bad user is faster, and puts |a soft link with this name there. It points to an important file of the system. Root's program follows the sign, and |writes over the wrong file.",
  ("How is this stopped? Good programs ask for a random name. And since twenty twelve, the kernel helps. In such shared folders, |it looks who made the signpost. |Not you, and not the owner of the folder? Then it doesn't follow. On Ubuntu this guard is switched on.", "In a shared folder: don't trust a signpost"))

L.doubts(
  ("Is a hard link a copy?", [B("cp", -4.6, 2.6, "0.1", (4.4, 1.5, 0.9), "blue", mono=True, sub="new number, new bytes"), B("ln", 4.6, 2.6, "0.2", (4.4, 1.5, 0.9), "green", mono=True, sub="same number", hot=["0.2"]), T("change one: the other changes too", 0, 0.4, "0.3", 0.65, "amber")], "green",
    ("Is a hard link a copy? No. |A copy has a new number and new bytes. |A link has the same number. |If you change one, the other changes too, because there is no other.", "")),
  ("How do I see that two names are one file?", [lap([cmd("ls -li", "0.1", p="$"), line("1188 -rw-r--r-- 2  a.txt", "0.2", color="green", hl="0.2"), line("1188 -rw-r--r-- 2  b.txt", "0.2", d=6, color="green"), line("1202 lrwxrwxrwx 1  s.txt -> a.txt", "0.3", color="amber")], x=0, s=1.2, fs=52)], "blue",
    ("How do I see that two names are one file? |L S, minus L I. |The same number, and a two behind the rights. |And the soft link has its own number, an L in front, and the arrow.", "")),
  ("Which one should I use?", [B("ln -s", -4.4, 2.6, "0.1", (6.0, 1.7, 0.9), "amber", mono=True, sub="nearly always", hot=["0.1"]), B("ln", 4.4, 2.6, "0.2", (6.0, 1.7, 0.9), "violet", mono=True, sub="backups, same disk"), T("a full path in the sign is safer", 0, 0.4, "0.3", 0.6, "green")], "amber",
    ("Which one should I use? |Nearly always the soft one. Everybody sees at once that it's a link. |Hard links are for backups and programs. |And give the sign a full path. Then it's still right when you move it.", "")),
  ("What happens when I delete a soft link?", [B("$ rm s.txt", -4.6, 2.4, "0", (6.0, 1.4, 0.9), "red", mono=True), T("only the sign is gone", 4.4, 2.8, "0.1", 0.55, "green"), T("the city is still there", 4.4, 1.8, "0.1", 0.5, "soft", d=10), T("careful:  rm -r link/   with a slash", 0, 0.0, "0.2", 0.6, "red")], "red",
    ("If I delete a soft link, is the real file gone? |No. You only take away the sign. |But be careful with a slash at the end. Then you mean the folder behind it.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    *name("a", "77", -4.6, 2.8, until="1.0"), *name("b", "77", 4.6, 2.8, c="violet", until="1.0"), T("rm a", 0, 1.2, "0", 0.8, "red", until="1.0", mono=True), T("b still has everything", 0, -0.4, "0.1", 0.8, "green", until="1.0"),
    B("disk C  ->  USB stick", 0, 2.6, "1", (9.0, 1.4, 0.9), "steel", until="2.0"), T("soft: the numbers are different there", 0, 0.8, "1.1", 0.65, "amber", until="2.0"),
    B("df -h: 50 % free", -4.4, 2.6, "2", (7.0, 1.4, 0.9), "green"), B("no space left", 4.4, 2.6, "2", (7.0, 1.4, 0.9), "red", d=8), B("$ df -i", 0, 0.4, "2.1", (6.0, 1.4, 0.9), "blue", mono=True, hot=["2.1"])]),
  "Your turn. Question one. A and B have the same number. You remove A. What's in B? |Still everything. One name is enough.",
  "Question two. You need a link to a file on a USB stick. Hard or soft? |Soft. The numbers of another disk mean nothing here.",
  "Question three. Half of the disk is free, but Linux says, no space left. What do you type? |D F, minus I. Perhaps there are no cards left.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="inode", color="green", at="0.1", lines=["everything about a", "file, but no name"]), dict(big="ln", color="violet", at="0.2", lines=["second name,", "same number"]), dict(big="ln -s", color="amber", at="0.3", lines=["a signpost", "with a path"]), dict(big="df -i", color="blue", at="0.4", lines=["how many cards", "are left?"])]),
  "Let us put it together. |The inode knows everything about a file, but not its name. |A hard link is a second name for the same number. |A soft link is a signpost with a path. |And cards can run out, too.",
  "Now make one of each on your own machine, delete the first name, and look what happens.")
L.scene("end", "", dict(type="end", next="find and locate: search the whole tree"),
  "Names, numbers, cards. You know what's behind a file now. But where is the file that you saved last week? How do you search a tree with a million branches? That's the next video. See you there.")
L.save()
