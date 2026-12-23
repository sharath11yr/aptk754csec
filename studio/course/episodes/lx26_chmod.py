"""Linux 26 - chmod: change the rights, with letters and with numbers, and why 777 is no repair."""
from lesson import Lesson
L = Lesson(__file__, "lx26", "chmod", dict(
  title="chmod: What 755, 644 and 777 Really Mean | Linux for Cyber Security 26",
  playlist="Linux for Cyber Security",
  description="""Something doesn't work, you search the internet, and the first answer is: chmod 777. It works! And in the same moment, you have opened the door for everybody. In this lesson you learn what these numbers mean, so that you never need this answer again.

In this lesson:
- chmod with letters: u, g, o, a and + - =
- The numbers: 4, 2, 1, and why exactly these
- 755, 644, 600, 700: four numbers for nearly everything
- What 777 really says
- Whole folders with -R, and the capital X
- How to find the right repair, instead of opening everything
- Real applications: a website with 777, why a download can't start by itself, and 38 terabytes behind one link
- Four common doubts, and three practice questions

Commands in this lesson: chmod u+x, chmod 644, chmod -R u=rwX, stat -c %a, find -perm

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["NEVER TYPE", "chmod 777"], items=[dict(k="block", t="777", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400, h=1.2), dict(k="block", t="755  644", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, h=1.0)]),
  tags=["linux", "chmod", "chmod 777", "chmod 755", "file permissions", "linux security", "linux for beginners", "linux commands", "learn linux", "cyber security course"]))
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
def trio(x, y, s, at, c, u="", **k): return [*[B(ch, x - 1.05 + i * 1.05, y, at, (0.95, 1.2, 0.8), c if ch != "-" else "steel", mono=True, h=0.8, d=i * 4, **k) for i, ch in enumerate(s)], *([T(u, x, y - 1.05, at, 0.42, c)] if u else [])]

L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("Permission denied", -5.0, 3.0, "0", (6.4, 1.3, 0.9), "amber"), B("chmod 777", 4.0, 3.0, "0.1", (6.4, 1.3, 0.9), "red", mono=True, sub="the first answer on the internet", hot=["0.1"]), T("it works!", 4.0, 1.5, "0.2", 0.7, "green"), dict(k="block", t="", pos=[-5.0, 0.0, 0], size=[2.4, 2.6, 0.4], color="steel", at="1.0"), T("door open", -5.0, 0.0, "1.0", 0.4, "red", z=0.5), *[dict(k="person", pos=[-2.4 + i * 1.7, -0.6, 0], at="1.0", d=8 + i * 6, color=c, s=0.75) for i, c in enumerate(["blue", "red", "violet", "amber", "green"])], T("for everybody", 1.0, -2.2, "1.0", 0.6, "red", d=30)]),
  "Something doesn't work. Permission denied. You search the internet, and the first answer is, |C H mod, seven seven seven. You type it, and |it works! What a relief.",
  "But in the same moment, |you've opened the door for everybody. To read, to change, and to start. Let us see what these numbers mean, and how the right repair looks.")
L.scene("title", "", dict(type="title", text="chmod", n=26, at="0.1"),
  "Lesson twenty six. |C H mod. Change the mode.")
L.scene("letters", "With letters: who, what, which", dict(type="stage", acc="green", items=[
    B("chmod", -6.6, 2.9, "0", (3.4, 1.4, 0.9), "steel", mono=True), B("u", -3.4, 2.9, "0.1", (2.2, 1.4, 0.9), "green", mono=True, sub="who", hot=["0.1"], h=0.8), B("+", -0.9, 2.9, "0.2", (2.2, 1.4, 0.9), "amber", mono=True, sub="give", hot=["0.2"], h=0.8), B("x", 1.6, 2.9, "0.3", (2.2, 1.4, 0.9), "red", mono=True, sub="which", hot=["0.3"], h=0.8), B("run.sh", 5.6, 2.9, "0", (4.4, 1.4, 0.9), "blue", mono=True), T("u user    g group    o others    a all", 0, 0.9, "1.0", 0.55, "green"), T("+ give    - take away    = exactly this", 0, -0.2, "1.1", 0.55, "amber"), T("chmod g-w,o= plan.txt", 0, -1.7, "1.2", 0.6, mono=True)]),
  "First, the way with letters. It's like a small sentence. |Who? U, the user, that's the owner. |What? Plus, give. |Which right? X, start it. So, the owner gets the right to start this script.",
  ("|For who, there's user, group, others, and all. |Plus gives, minus takes away, and equals means, exactly this, and nothing else. |You can put two in one line. Here, the group loses the W, and the others get nothing at all.", "who  +-=  which"))
L.scene("numbers", "Why 4, 2 and 1?", dict(type="stage", acc="amber", items=[
    *[B(t, -5.4 + i * 3.4, 3.0, "0.1", (2.8, 1.5, 0.9), c, mono=True, sub=u, d=i * 8, h=0.9) for i, (t, u, c) in enumerate([("r", "4", "green"), ("w", "2", "amber"), ("x", "1", "red")])], T("add them up", 5.6, 3.0, "0.2", 0.6), *[T(t, -5.6 + i * 3.75, 1.2, "0.3", 0.55, c, mono=True, d=i * 10) for i, (t, c) in enumerate([("rwx=7", "green"), ("rw-=6", "blue"), ("r-x=5", "violet"), ("r--=4", "amber")])], T("every sum exists only once", 0, -0.2, "1.0", 0.6, "soft"), T("three lamps: on or off", 0, -1.4, "1.1", 0.55, "amber")]),
  "And now the numbers. |Read is four, write is two, and execute is one. |You just add them up. |So seven is everything. Six is read and write. Five, read and execute. Four, only read.",
  ("Why exactly four, two, and one? |Because every sum exists only once. Five can only be four plus one. |Think of three lamps, each one on or off. That's how the kernel stores it, three bits. So you don't need a table, you can always add it up.", "r=4  w=2  x=1, add them"))
L.scene("four", "Four numbers for nearly everything", dict(type="stage", acc="blue", items=[
    *[B(t, -4.6 + (i % 2) * 9.2, 2.9 - (i // 2) * 2.1, a, (7.4, 1.7, 0.9), c, mono=True, sub=u, hot=[a], h=0.95) for i, (t, u, a, c) in enumerate([("644", "rw-r--r--   normal files", "0.1", "blue"), ("755", "rwxr-xr-x   programs, folders", "0.2", "green"), ("600", "rw-------   secrets, keys", "1.0", "red"), ("700", "rwx------   private folders", "1.1", "violet")])], T("$ stat -c %a file    shows the number", 0, -1.6, "1.2", 0.55, "amber", mono=True)]),
  "There are three numbers, one for the owner, one for the group, one for the others. With four of them, you can do nearly everything. |Six four four, a normal file. I may change it, all others may read it. |Seven five five, a program or a folder. All may use it, only I may change it.",
  ("|Six hundred, a secret, a key. Only I. |And seven hundred, a private folder. Only I may go in. |With stat, you see the number of any file.", "owner  group  others"))
L.scene("r", "Whole folders, and the big X", dict(type="stage", acc="violet", items=[
    B("chmod -R 755 website", -4.4, 3.2, "0.1", (8.0, 1.2, 0.9), "red", mono=True, h=0.5), T("every photo is a program now", -4.4, 1.9, "0.1", 0.45, "red", d=12), B("chmod -R 644 website", 4.4, 3.2, "0.2", (8.0, 1.2, 0.9), "red", mono=True, h=0.5), T("no folder has a door any more", 4.4, 1.9, "0.2", 0.45, "red", d=12), B("chmod -R u=rwX,go=rX website", 0, 0.3, "1.0", (12.0, 1.3, 0.9), "green", mono=True, hot=["1.0"]), T("X = x for folders, and for what is a program already", 0, -1.1, "1.1", 0.48, "green")]),
  "What if a whole website has the wrong rights? With a big R, C H mod walks through all folders. But look. |With seven five five, every photo and every text gets an X. |And with six four four, the folders lose it. And without X, you can't go in!",
  ("The answer is |a capital X. |It gives the X only to folders, and to files which already have one. One line, and everything is right.", "Folders need x, photos don't"))
L.scene("repair", "The right repair", dict(type="stage", acc="green", items=[
    *[B(t, -6.3 + i * 4.2, 2.6, a, (3.8, 1.7, 0.9), c, sub=u, hot=[a], h=0.48) for i, (t, u, a, c) in enumerate([("who am I?", "id", "0.1", "blue"), ("whose is it?", "ls -l", "0.2", "amber"), ("what is missing?", "namei -l", "0.3", "red"), ("give only that", "owner, group, right", "0.4", "green")])], T("mostly the owner is wrong, not the right", 0, 0.6, "1.0", 0.6, "amber"), T("next lesson: chown", 0, -0.6, "1.0", 0.45, "soft", d=14)]),
  "So what do you do with permission denied? Four questions. |Who am I? Often, it's the web server, and not you. |Whom does the file belong to? |Which right is missing, on the file or on a folder before it? |And then give only this one right.",
  "|Very often, the right isn't wrong at all, but the owner. The file belongs to root, because you made it with sudo. That's a job for the next lesson. And seven seven seven is never the answer.")

L.scene("app1", "Real application 1: a website with 777", dict(type="stage", acc="red", items=[
    row("drwxrwxrwx  uploads", 3.2, "0", "red", w=8.4, h=0.55), B("small hole", -5.6, 1.3, "0.1", (4.4, 1.3, 0.9), "amber", sub="in another program"), W([[-3.3, 1.3, 0], [-2.4, 1.5, 0.1], [-1.5, 1.3, 0]], "0.1", "red"), B("writes a file", 0.8, 1.3, "0.2", (4.4, 1.3, 0.9), "red", sub="into uploads"), W([[3.1, 1.3, 0], [3.7, 1.5, 0.1], [4.3, 1.3, 0]], "0.2", "red"), B("the site is theirs", 6.4, 1.3, "0.2", (4.0, 1.3, 0.9), "red", d=12), T("folders 755     files 644     passwords 600 or 640", 0, -0.8, "1.0", 0.55, "green"), T("find . -perm -o+w", 0, -1.9, "1.1", 0.6, "amber", mono=True)]),
  "Application one. A shop has problems with uploading pictures. Somebody types seven seven seven, and it works. Months later, |there's a small hole in another program on the same server. Its user normally couldn't write here. |But now everybody may. So the attacker puts in a file, and the website is theirs.",
  ("What do the guides for website security say? |Folders seven five five, files six four four, and the file with the password even less. |And this line finds everything in a folder where everybody may write. Run it on your own website today.", "777 = everybody may change it"))
L.scene("app2", "Real application 2: a download can't start by itself", dict(type="stage", acc="blue", items=[
    B("download", -5.6, 2.8, "0", (4.6, 1.4, 0.9), "blue", mono=True, sub="tool.sh"), W([[-3.2, 2.8, 0], [-2.2, 3.0, 0.1], [-1.2, 2.8, 0]], "0.1", "blue"), T("-rw-r--r--", 2.0, 2.8, "0.1", 0.85, "amber", mono=True), T("no x: ./tool.sh is refused", 2.0, 1.6, "0.2", 0.5, "red"), B("chmod u+x tool.sh", 0, 0.0, "1.0", (8.0, 1.3, 0.9), "green", mono=True, hot=["1.0"]), T("one moment to think: where does it come from?", 0, -1.5, "1.1", 0.5, "amber")]),
  "Application two. You download a script or a program. |Look at its rights. There's no X. |If you try to start it, permission denied. On another famous system, the ending of the name decides if something is a program. On Linux, it's this right, and a download doesn't get it.",
  ("|You have to give it yourself. |And that's a good moment to think. Where does this file come from? Have I looked into it? You know that bash could still read it, so it isn't a wall. But it's a stop sign that has saved many people.", "No x = a stop sign, not a wall"))
L.scene("app3", "Real application 3: 38 terabytes behind one link", dict(type="stage", acc="amber", items=[
    B("Microsoft, 2023", -5.2, 3.2, "0", (6.2, 1.2, 0.9), "blue", sub="AI research team"), B("one link", -5.2, 1.3, "0.1", (4.6, 1.2, 0.9), "amber", sub="for some training data"), W([[-2.8, 1.3, 0], [-1.6, 1.5, 0.1], [-0.4, 1.3, 0]], "0.2", "red"), B("38 TB", 3.6, 1.3, "0.2", (7.4, 1.8, 0.9), "red", sub="the whole storage: passwords, messages", hot=["0.2"], h=0.9), T("nearly 3 years", 3.6, -0.3, "0.3", 0.55, "red"), T("cloud or file: give only what is needed", 0, -1.8, "1.0", 0.6, "green")]),
  "Application three shows that it's not only about files. A research team of Microsoft wanted to share some training data. |They put a link on the internet. But the rights of this link were far too wide. |It opened the whole storage, thirty eight terabytes, with passwords and internal messages. |And it was there for nearly three years, until security researchers found it.",
  ("No customer data was in it, says Microsoft, and the link was closed in two days. But the mistake is the same as seven seven seven. |In the cloud, in a database, on a disk. Always give only what's really needed. This has a name, least privilege, and it's perhaps the most important rule of this whole course.", "Least privilege: only what is needed"))

L.doubts(
  ("Letters or numbers?", [B("u+x", -4.6, 2.6, "0.1", (5.4, 1.5, 0.9), "green", mono=True, sub="change one thing"), B("640", 4.6, 2.6, "0.2", (5.4, 1.5, 0.9), "blue", mono=True, sub="set everything new", hot=["0.2"]), T("both are right", 0, 0.6, "0.2", 0.6, "amber", d=14)], "green",
    ("Should I use letters or numbers? |Letters, if you want to change one thing, and leave the rest. |Numbers, if you want to say exactly how it should be.", "")),
  ("chmod: Operation not permitted", [row("-rw-r--r--  root  plan.txt", 3.0, "0", "steel", w=10, h=0.5), T("only the owner may change the rights", 0, 1.6, "0.1", 0.6, "red"), T("or root", 0, 0.6, "0.1", 0.55, "soft", d=12), T("having w is not enough", 0, -0.6, "0.2", 0.5, "amber")], "red",
    ("Why is C H mod itself refused? |Only the owner may change the rights, or root. |Even if you may write into the file, that isn't enough.", "")),
  ("What is the 4th number in 1777 or 4755?", [T("4755", -4.4, 2.6, "0.1", 1.0, "red", mono=True), T("SUID", -4.4, 1.4, "0.1", 0.5, "soft"), T("1777", 4.4, 2.6, "0.2", 1.0, "blue", mono=True), T("sticky, like /tmp", 4.4, 1.4, "0.2", 0.5, "soft"), T("lesson 29", 0, -0.2, "0.3", 0.5, "amber")], "violet",
    ("Sometimes there are four numbers. What's the first one? |Special rights, for example S U I D. |Or the sticky bit, as on slash T M P. |Lesson twenty nine is only about them.", "")),
  ("Does chmod work on a USB stick?", [B("USB stick: FAT, exFAT", 0, 2.8, "0", (9.0, 1.3, 0.9), "steel"), T("no place for owner and rights", 0, 1.4, "0.1", 0.6, "red"), T("so all files look the same there", 0, 0.3, "0.2", 0.5, "soft")], "blue",
    ("Why does C H mod change nothing on my USB stick? |Many sticks have a file system from another world, without a place for owners and rights. |So Linux shows the same rights for all files there.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("chmod 640", 0, 2.8, "0", 0.95, mono=True, until="1.0"), T("who may do what?", 0, 1.6, "0", 0.55, "soft", until="1.0", d=10), T("rw- r-- ---", 0, 0.0, "0.1", 1.0, "green", until="1.0", mono=True),
    T("rwx r-x ---", 0, 2.8, "1", 0.95, mono=True, until="2.0"), T("which number?", 0, 1.6, "1", 0.55, "soft", until="2.0", d=10), T("750", 0, 0.0, "1.1", 1.2, "green", until="2.0", mono=True),
    T("your diary, only for you", 0, 2.8, "2", 0.75), B("$ chmod 600 diary.txt", 0, 0.8, "2.1", (10.0, 1.5, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. Six four zero. Who may do what? |The owner reads and writes, the group reads, and the others get nothing.",
  "Question two. All for the owner, read and execute for the group, nothing for the others. Which number? |Seven five zero.",
  "Question three. Your diary should be only for you. |Six hundred. Read and write for you, and nothing for anybody else.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="u+x", color="green", at="0.1", lines=["who, give,", "which"]), dict(big="4 2 1", color="amber", at="0.2", lines=["read, write,", "execute"]), dict(big="644 755", color="blue", at="0.3", lines=["files, and", "folders"]), dict(big="777", color="red", at="0.4", lines=["never the", "answer"])]),
  "Let us put it together. |With letters, you change one thing. |With numbers, four, two, one, you set everything. |Six four four for files, seven five five for folders and programs. |And seven seven seven is never the answer.",
  "Now make a file, and set five different numbers. Say before every L S what you're going to see.")
L.scene("end", "", dict(type="end", next="chown and umask: whose file is it?"),
  "Often, the right isn't the problem, but the owner. How do you give a file to somebody else? And why does every new file have six four four, although nobody said it? That's the next video. See you there.")
L.save()
