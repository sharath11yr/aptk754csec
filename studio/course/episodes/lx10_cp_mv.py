"""Linux 10 - cp and mv: copying moves bytes, moving only changes a name."""
from lesson import Lesson
L = Lesson(__file__, "lx10", "cp and mv", dict(
  title="cp and mv: What Really Moves on the Disk | Linux for Cyber Security 10",
  playlist="Linux for Cyber Security",
  description="""Copying a big film takes a minute. Moving it takes no time at all. The film is the same size, so why? Because one of the two commands never touches the film.

In this lesson:
- cp: a second file, with its own number and its own bytes
- mv: the same file, with another name in another list
- Why there is no command called rename
- When mv is suddenly slow: two different disks
- How you lose a file without any warning, and how -i saves you
- cp -r for folders, and cp -p for time and rights
- Real applications: the half file in your browser, a website that changes while people use it, and how a defender hears ransomware
- Four common doubts, and three practice questions

Commands in this lesson: cp, cp -r, cp -i, cp -p, mv, mv -i

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHAT REALLY", "MOVES?"], items=[dict(k="block", t="cp  60 s", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="mv  0 s", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=["linux", "cp command", "mv command", "copy file linux", "move file linux", "linux commands", "linux for beginners", "learn linux", "cyber security course"]))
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

lst = lambda t, x, y, at="0", w=5.6, **k: B(t, x, y, at, (w, 0.95, 0.8), "amber", **k)
row = lambda n, i, x, y, at="0", c="blue", w=3.4, **k: [B(n, x - 1.0, y, at, (w, 0.95, 0.7), c, mono=True, **k), B(i, x + 1.85, y, at, (1.9, 0.95, 0.7), "green", mono=True, **k)]
film = lambda x, at, c="blue", n=5, y=-1.2, d=0, step=7, **k: [B("", x - 2.2 + i * 1.1, y, at, (0.95, 1.1, 0.8), c, d=d + i * step, **k) for i in range(n)]
L.scene("hook", "", dict(type="stage", acc="amber", items=[
    B("film.mp4", 0, 3.2, "0", (6.4, 1.2, 0.9), "blue", mono=True, sub="8 GB"), B("copy", -4.6, 1.0, "0.1", (5.0, 1.3, 0.9), "red"), *[B("", -6.8 + i * 0.75, -0.5, "0.1", (0.6, 0.6, 0.5), "red", d=i * 6) for i in range(7)], T("a minute", -4.6, -1.7, "0.1", 0.7, "red", d=20), B("move", 4.6, 1.0, "0.2", (5.0, 1.3, 0.9), "green"), T("done", 4.6, -0.6, "0.3", 1.0, "green")]),
  "A film with eight gigabytes. You |copy it into another folder, and you wait. A minute, perhaps more. Then you |move it instead. And it's |done, before you can blink.",
  "|The film has the same size. So how can the same film be so slow once, and so fast the next time? Because moving doesn't move the film at all.")
L.scene("title", "", dict(type="title", text="cp and mv", n=10, at="0.1"),
  "Lesson ten. |C P, copy. And M V, move.")
L.scene("remember", "Three parts of every file", dict(type="stage", acc="violet", items=[
    lst("folder: films", -5.0, 3.0, "0.1"), *row("film.mp4", "1188", -5.0, 1.7, "0.1", hot=["0.1"]), B("card 1188", 0.9, 1.7, "0.2", (4.0, 1.7, 0.9), "violet", sub="owner, size, times", hot=["0.2"]), *film(6.3, "0.3", y=1.7, n=4, step=4), T("the bytes on the disk", 5.8, 0.4, "0.3", 0.48, "soft"),
    W([[-2.1, 1.7, 0], [-1.6, 1.9, 0.1], [-1.2, 1.7, 0]], "0.2", "green"), W([[2.9, 1.7, 0], [3.2, 1.8, 0.1], [3.6, 1.7, 0]], "0.3", "green"), T("name    number    bytes", 0, -1.4, "1.0", 0.8, "amber")]),
  "Do you remember the last two lessons? A file has three parts. |The name, in the list of a folder, with a number next to it. |The card with this number. It holds the owner, the size and the times. |And the bytes themselves, somewhere on the disk.",
  "|Keep these three in your head. Name, number, bytes. Everything today is only about, which of them is new?")
L.scene("cp", "cp: everything is new", dict(type="stage", acc="blue", items=[
    lst("films", -5.0, 3.2), *row("film.mp4", "1188", -5.0, 2.0), *film(-5.0, "0", y=0.4), lst("backup", 5.0, 3.2), *row("film.mp4", "2041", 5.0, 2.0, "0.2", hot=["0.2"]), *film(5.0, "0.3", "green", y=0.4, step=14),
    W([[-2.1, 0.4, 0.2], [0, 1.2, 0.5], [2.2, 0.4, 0.2]], "0.3", "green", len=30), B("$ cp films/film.mp4 backup/", 0, -1.8, "0.1", (12.0, 1.1, 0.9), "steel", mono=True)]),
  "First, copy. |C P, then what, then where. This order is always the same. From, to. Now Linux does real work. It makes |a new name with a new number. And then it |reads every byte of the film, and writes it again at another place. Eight gigabytes read, eight gigabytes written. That's your minute.",
  ("At the end there are two films. They look the same, but |they're two different files. Change one, and the other doesn't notice.", "cp from to   =   new name, new number, new bytes"))
L.scene("mv", "mv: only the name", dict(type="stage", acc="green", items=[
    lst("films", -5.0, 3.2), *row("film.mp4", "1188", -5.0, 2.0, until="0.3"), lst("backup", 5.0, 3.2), *row("film.mp4", "1188", 5.0, 2.0, "0.2", hot=["0.2"]), *film(0, "0", y=0.0, step=2), T("nobody touched the film", 0, -1.0, "1.1", 0.55, "green"),
    W([[5.2, 1.4, 0.2], [4.4, 0.4, 0.3], [2.9, 0.0, 0.2]], "0.4", "green"), W([[-5.2, 1.4, 0.2], [-4.4, 0.4, 0.3], [-2.9, 0.0, 0.2]], "0", "blue", until="0.3"), B("$ mv films/film.mp4 backup/", 0, -2.2, "0.1", (12.0, 1.0, 0.9), "steel", mono=True)]),
  "Now, move. |M V, from, to. What happens? In the new list, Linux writes |the name, with the same old number. And in the first list, |the line is taken away. The number |still leads to the same bytes.",
  ("That's all. |The film stays where it is. One line here, one line there. It doesn't matter if the film has eight gigabytes or eight bytes.", "mv = same number, same bytes, another line"))
L.scene("rename", "There is no rename command", dict(type="stage", acc="amber", items=[
    lst("films", 0, 3.0), *row("film.mp4", "1188", 0, 1.7, until="0.2"), *row("holiday.mp4", "1188", 0, 1.7, "0.2", c="green", hot=["0.2"]), B("$ mv film.mp4 holiday.mp4", 0, -0.4, "0.1", (11.4, 1.2, 0.9), "steel", mono=True, hot=["0.1"]), T("the kernel calls it:  rename", 0, -1.9, "1.1", 0.65, "violet")]),
  "And how do you give a file another name? Many beginners look for a command called rename. You already have it. |M V, old name, new name. |The number stays, the bytes stay. Only the name in the list is new.",
  "Do you see why that's the same command? Moving and renaming are |the same thing for the kernel. It even has only one word for both. Rename.")
L.scene("disks", "When mv is suddenly slow", dict(type="stage", acc="red", items=[
    B("disk", -5.0, 2.6, "0", (6.0, 1.4, 1.0), "steel", sub="own numbers"), B("USB stick", 5.0, 2.6, "0.1", (6.0, 1.4, 1.0), "amber", sub="own numbers", hot=["0.1"]), *film(-5.0, "0", y=0.8, step=2, until="1.3"), G("1188 ?", 0, 2.6, "0.2", "red", s=1.2, mono=True, until="1.0"), T("the number is worth nothing there", 0, -0.8, "0.3", 0.5, "red", until="1.0"),
    *film(5.0, "1.1", "green", y=0.8, step=12), T("1  copy", -4.0, -1.0, "1.1", 0.7, "green"), T("2  delete the first one", 3.2, -1.0, "1.2", 0.7, "red")]),
  "But then you move the film to |a USB stick, and it takes a minute again! Why now? Because a stick has its own numbers. |The number eleven eighty eight |means something completely different there. A line in a list isn't enough.",
  ("So M V has to do it the hard way. |First it copies all the bytes. |Then it deletes the first file. That's |why you should never pull out the stick too early.", "Other disk: mv = cp, and then delete"))
L.scene("over", "The silent danger", dict(type="stage", acc="red", items=[
    B("$ cp new.txt report.txt", -3.8, 3.0, "0.1", (10.0, 1.2, 0.9), "steel", mono=True, h=0.58), B("report.txt", -3.8, 0.9, "0", (6.4, 1.5, 0.9), "blue", mono=True, sub="your work of three weeks", until="0.2"), B("report.txt", -3.8, 0.9, "0.2", (6.4, 1.5, 0.9), "red", mono=True, sub="only new.txt is in it", hot=["0.2"]), T("no question, no warning", -3.8, -0.8, "0.3", 0.6, "red"),
    B("-i", 5.4, 2.6, "1.1", (3.6, 1.6, 0.9), "green", mono=True, h=0.95, sub="ask me first", hot=["1.1"]), T("overwrite 'report.txt'?", 5.2, 0.6, "1.2", 0.42, "green", mono=True)]),
  "Now the most important minute of this lesson. |You copy a file, and in the new place there's already one with this name. What does Linux do? |It writes over it. Your work of three weeks is gone. |No question. No warning. No recycle bin.",
  ("There's a small letter against it. |Minus i. I for interactive, it means, talk to me. Now Linux asks, |overwrite? And you can say no. It works for C P and for M V.", "cp -i   and   mv -i   ask first"))
L.scene("opts", "Folders, times and rights", dict(type="stage", acc="violet", items=[
    B("cp -r", -5.6, 2.4, "0.1", (4.8, 1.9, 0.9), "blue", mono=True, h=0.85, sub="the folder and all in it", hot=["0.1"]), B("cp -p", 0, 2.4, "0.2", (4.8, 1.9, 0.9), "amber", mono=True, h=0.85, sub="keep time and rights", hot=["0.2"]), B("cp -a", 5.6, 2.4, "0.3", (4.8, 1.9, 0.9), "green", mono=True, h=0.85, sub="everything, as it was", hot=["0.3"]), T("a copy is a new file: new time", 0, 0.2, "1.1", 0.6, "amber"), T("mv needs none of them", 0, -1.3, "1.2", 0.6, "green")]),
  "Three small letters for copying. |R means recursive, the folder and everything below it. Without it, C P refuses a folder. |P means preserve, keep the old time and the rights. And |A means archive. All of it together, that's what you want for a backup.",
  "Why do you need them? Because |a copy is a new file, born today. |M V doesn't need them. It never made anything new.")

L.scene("app1", "Real application 1: the half file in your browser", dict(type="stage", acc="blue", items=[
    B("film.mp4.crdownload", -3.6, 2.8, "0.1", (9.2, 1.3, 0.9), "amber", mono=True, h=0.6, until="1.1", hot=["0.1"]), B("film.mp4", -3.6, 2.8, "1.1", (9.2, 1.3, 0.9), "green", mono=True, h=0.7, hot=["1.1"]), *[B("", -7.4 + i * 1.1, 1.0, "0.2", (0.95, 1.1, 0.8), "blue", d=i * 14) for i in range(8)], T("not finished: other name", 5.0, 2.8, "0.2", 0.42, "amber", until="1.1"), T("complete", 5.0, 2.8, "1.1", 0.7, "green"), T("then one rename, in no time", 0, -1.2, "1.2", 0.65, "green")]),
  "Where does this happen every day? Application one, your browser. You download a film with Chrome. Look into the folder while it's running. You'll see |a strange name at the end. C R download. |The bytes are coming in, piece by piece. A half film is no film, so it must not have the real name yet.",
  "And when the last byte is there? |Chrome gives it the right name. One rename. |Now you understand why this last step takes no time, even for a huge file.")
L.scene("app2", "Real application 2: change a website while people use it", dict(type="stage", acc="green", items=[
    *[dict(k="person", pos=[-7.2 + i * 1.3, 1.6, 0], at="0", color=c, s=0.62) for i, c in enumerate(["blue", "green", "violet"])], G("current", -1.0, 2.0, "0", "amber", s=1.3, mono=True), B("version 41", 5.0, 3.0, "0", (5.6, 1.3, 0.9), "blue"), B("version 42", 5.0, 0.6, "0.2", (5.6, 1.3, 0.9), "green", hot=["1.2"]),
    W([[0.4, 2.1, 0.2], [1.2, 2.7, 0.3], [2.1, 3.0, 0.2]], "0", "blue", until="1.1"), W([[0.4, 1.9, 0.2], [1.2, 1.2, 0.3], [2.1, 0.6, 0.2]], "1.1", "green", len=10), T("copying: half old, half new", -3.6, -0.6, "0.1", 0.5, "red", until="1.0"), T("one rename: no moment between", 0, -1.6, "1.2", 0.6, "green")]),
  "Application two. A shop on the internet gets a new version, and thousands of people are on the page. If you |copy file after file over the old ones, then for some seconds the page is half old and half new. Errors everywhere. So the new version |is put into its own folder, and nobody sees it yet.",
  ("Then one single name, current, |is replaced by a rename. For the kernel, that's one step. |Every visitor sees the old one, or the new one, but never something in between. Tools like Deployer do exactly this, with M V.", "Prepare slowly, switch with one rename"))
L.scene("app3", "Real application 3: how a defender hears ransomware", dict(type="stage", acc="red", items=[
    *[B(n + ".docx", -5.6, 3.2 - i * 1.15, "0", (5.4, 0.95, 0.7), "blue", mono=True, d=i * 3, until="0.1") for i, n in enumerate(["bill", "plan", "team", "list"])], *[B(n + ".locked", -5.6, 3.2 - i * 1.15, "0.1", (5.4, 0.95, 0.7), "red", mono=True, d=i * 5) for i, n in enumerate(["bill", "plan", "team", "list"])],
    B("100 new endings", 4.0, 2.8, "1.1", (7.0, 1.3, 0.9), "amber", sub="in 1 second, by 1 program", hot=["1.1"]), W([[4.0, 2.1, 0.1], [4.0, 1.7, 0.1], [4.0, 1.3, 0.1]], "1.2", "red"), B("ALARM", 4.0, 0.5, "1.2", (4.6, 1.3, 0.9), "red", hot=["1.2"]), T("then stop the program", 4.0, -1.0, "1.3", 0.55, "green")]),
  "Application three. Ransomware is a program that locks all your files, and then asks for money. Very often, |the files get a new ending. File after file, as fast as the machine can.",
  ("And now think like a defender. No human changes |a hundred endings in one second. One rule in the security program Elastic waits for exactly this. One program, a hundred renames, one second. |Alarm. And then |somebody can stop the program, before the next ten thousand files.", "Normal command, not a normal speed"))

L.doubts(
  ("cp says: omitting directory", [lap([cmd("cp photos backup", "0", p="$"), line("-r not specified", "0", d=16, color="red"), line("omitting directory", "0", d=16, color="red"), cmd("cp -r photos backup", "0.2", p="$")], x=-3.0, s=1.2, fs=58), T("a folder is a list", 6.0, 2.0, "0.1", 0.5, "amber"), T("-r = go inside", 6.0, 0.6, "0.2", 0.55, "green")], "red",
    ("C P says, omitting directory. What does it want? |You know that a folder is only a list. Copying the list alone makes no sense. |Minus r says, go inside, and take everything.", "")),
  ("Into the folder, or a new name?", [B("$ mv a.txt old", -4.4, 2.6, "0", (7.0, 1.3, 0.9), "steel", mono=True), T("folder there: into it", 4.0, 3.0, "0.1", 0.55, "blue"), T("not there: new name", 4.0, 1.8, "0.2", 0.55, "amber"), B("$ mv a.txt old/", -4.4, 0.2, "0.3", (7.0, 1.3, 0.9), "green", mono=True, hot=["0.3"]), T("not there: an error", 4.0, 0.2, "0.3", 0.55, "green")], "amber",
    ("M V, a dot T X T, old. Does it go into the folder, or is it renamed? |If the folder old exists, it goes in. |If not, your file is now called old. |Write a slash at the end. Then it's clear, and Linux tells you if the folder is missing.", "")),
  ("Can I get the old file back?", [B("report.txt", -4.4, 2.2, "0", (6.0, 1.5, 0.9), "red", mono=True, sub="written over"), T("no undo", -4.4, 0.7, "0.1", 0.9, "red"), B("backup", 4.6, 2.2, "0.2", (5.4, 1.5, 0.9), "green", sub="on another disk", hot=["0.2"])], "violet",
    ("I've written over a file. Can I get it back? |Not with an undo. There's none in the terminal. |Only from a backup. That's why people who work with servers copy first, and change later.", "")),
  ("Can I copy many files at once?", [B("$ cp a.txt b.txt c.txt backup/", 0, 2.6, "0.1", (13.0, 1.4, 0.9), "blue", mono=True, h=0.62), T("the last one is always the goal", 0, 1.0, "0.2", 0.65, "amber"), B("$ cp *.txt backup/", 0, -0.8, "0.3", (9.0, 1.4, 0.9), "green", mono=True, hot=["0.3"])], "blue",
    ("Can I copy many files at once? Yes. |Write them one after the other. |The last word is always the goal. Or |write a star. Star dot T X T means, everything that ends like this.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("10 GB, same disk, mv", 0, 2.6, "0", 0.9, until="1.0"), B("one line in a list", 0, 0.6, "0.1", (9.0, 1.5, 0.9), "green", until="1.0", hot=["0.1"]), T("less than a second", 0, -1.0, "0.1", 0.7, "green", until="1.0", d=12),
    T("before a dangerous change", 0, 2.8, "1", 0.75, until="2.0"), B("$ cp -p config config.old", 0, 0.8, "1.1", (11.6, 1.4, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    lap([cmd("mv notes.txt plan.txt", "2", p="$"), cmd("ls", "2.1", p="$"), line("plan.txt", "2.1", d=12, color="green", hl="2.1")], at="2", x=0, s=1.2, fs=62)]),
  "Your turn. Question one. You move ten gigabytes on the same disk. How long does it take? |Less than a second. It's only a line in a list.",
  "Question two. You want to change an important file. What do you do first? |Make a copy, with another name at the end. Every good engineer does it.",
  "Question three. Both files exist, notes and plan. You type this. What do you have now? |One file, plan. With the text of notes. The old plan is gone. Did you remember minus i?")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="cp", color="blue", at="0.1", lines=["new name, number", "and bytes"]), dict(big="mv", color="green", at="0.2", lines=["only the name", "is new"]), dict(big="-i", color="red", at="0.3", lines=["ask before you", "write over"]), dict(big="-a", color="amber", at="0.4", lines=["the whole folder,", "as it was"])]),
  "Let us put it together. |C P makes everything new. |M V only writes the name in another place. |Minus i asks, before something is lost. |And minus a copies a whole folder, just as it was.",
  "Now try it with a big file, and feel the difference yourself.")
L.scene("end", "", dict(type="end", next="rm: where does a deleted file go?"),
  "Now you know, moving a file only changes a line. So what happens when we delete a file? Do the bytes really go away? The answer is a bit scary, and it's the next video. See you there.")
L.save()
