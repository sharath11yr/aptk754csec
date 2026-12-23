"""Linux 11 - rm: deleting takes a name out of a list. The bytes wait."""
from lesson import Lesson
L = Lesson(__file__, "lx11", "rm", dict(
  title="rm: Where Does a Deleted File Go? | Linux for Cyber Security 11",
  playlist="Linux for Cyber Security",
  description="""A film studio lost most of a famous film with one short command. And old disks sold on the internet still held private files, although everybody said they were empty. Both stories come from the same command: rm.

In this lesson:
- What rm really removes: a line in a list
- Why the kernel calls it unlink
- When the bytes are free, and why they are still readable
- There is no recycle bin in the terminal
- rm -r, rm -f and the star: three things that make it dangerous
- A safe habit in three steps
- Real applications: Toy Story 2, used hard disks, and a full disk that stays full
- Four common doubts, and three practice questions

Commands in this lesson: rm, rm -i, rm -r, shred, lsof +L1

Please practise only with files that you made yourself, in your own practice machine.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["DELETED", "= GONE?"], items=[dict(k="block", t="$ rm", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="still there", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", hot=["0"], hold=400)]),
  tags=["linux", "rm command", "delete file linux", "recover deleted files", "linux commands", "linux for beginners", "data recovery", "learn linux", "cyber security course"]))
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

L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("old disk", -4.8, 2.4, "0", (5.4, 1.8, 1.1), "steel", sub="sold on the internet"), T("everything deleted!", -4.8, 0.8, "0.1", 0.6, "green"), B("photos", 2.4, 2.8, "0.3", (4.2, 1.2, 0.8), "amber"), B("bills", 6.8, 2.8, "0.3", (3.4, 1.2, 0.8), "amber", d=8), B("e-mails", 4.4, 1.2, "0.3", (4.2, 1.2, 0.8), "amber", d=16), T("where does a deleted file go?", 0, -1.6, "1.1", 0.75, "red")]),
  "Somebody sells an old disk on the internet. |I've deleted everything, they say. The buyer connects it, starts a small program, and |there they are again. Photos. |Bills. E-mails.",
  "How is this possible? If you delete something, |where does it go? The answer is simple, and after this video you'll be much more careful with your old laptop.")
L.scene("title", "", dict(type="title", text="rm", n=11, at="0.1"),
  "Lesson eleven. |R M. It means, remove.")
L.scene("rm", "What rm really removes", dict(type="stage", acc="red", items=[
    lst("folder: films", -5.0, 3.0), *row("film.mp4", "1188", -5.0, 1.7, until="0.2"), *row("notes", "1155", -5.0, 0.5), W([[-2.1, 1.7, 0.2], [0, 2.0, 0.4], [2.4, 1.7, 0.2]], "0", "green", until="0.2"), *film(5.0, "0", y=1.7, step=2), B("$ rm film.mp4", 0, -1.9, "0.1", (7.6, 1.1, 0.9), "steel", mono=True), T("line gone", -5.0, 1.7, "0.2", 0.55, "red", d=10), T("the bytes: untouched", 5.0, 0.4, "1.1", 0.55, "amber")]),
  "You know the picture. A name in a list, a number, and the bytes on the disk. Now you type |R M, film. What does Linux do? |It takes the line out of the list. And that's it.",
  ("R M does not go to the bytes. |It doesn't clean them, it doesn't write over them. In lesson ten, a move changed one line. A delete takes away one line. That's why it's so fast.", "rm = take the name out of the list"))
L.scene("unlink", "The kernel calls it unlink", dict(type="stage", acc="violet", items=[
    *row("film.mp4", "1188", -5.0, 2.8, until="1.1"), *row("holiday.mp4", "1188", -5.0, 0.8, w=4.0), B("card 1188", 1.6, 1.8, "0.1", (4.6, 2.0, 0.9), "violet", until="1.1", sub="names: 2", hot=["0.2"]), B("card 1188", 1.6, 1.8, "1.1", (4.6, 2.0, 0.9), "violet", sub="names: 1", until="1.2"), B("card 1188", 1.6, 1.8, "1.2", (4.6, 2.0, 0.9), "red", sub="names: 0"),
    W([[-2.1, 2.8, 0], [-1.4, 2.6, 0.1], [-0.8, 2.2, 0]], "0.1", "green", until="1.1"), W([[-2.1, 0.8, 0], [-1.4, 1.0, 0.1], [-0.8, 1.4, 0]], "0.1", "green", until="1.2"), T("0 names = the place is free", 1.6, -0.6, "1.2", 0.6, "red")]),
  "The kernel doesn't even call it delete. It calls it, unlink. Why? Because |a file can have more than one name. In lesson eight you saw this small number in the long list. |It counts the names.",
  "When you type R M, |the count goes down by one. Only when |the last name is gone, Linux says, now this place on the disk is free. Somebody else may use it.")
L.scene("free", "Free does not mean clean", dict(type="stage", acc="amber", items=[
    *film(0, "0", "steel", n=5, y=2.2, step=2, until="1.2"), T("free", 0, 3.7, "0.1", 0.7, "green"), T("old bytes still inside", 0, 0.9, "0.2", 0.6, "amber", until="1.2"), B("a parking place", -4.6, -0.9, "0.3", (6.4, 1.2, 0.9), "steel"), T("the car is still there,  only not on the list", 3.0, -2.1, "0.3", 0.45, "soft"),
    *film(0, "1.1", "green", n=3, y=2.2, step=16, until="1.2"), *film(0, "1.2", "green", n=5, y=2.2, step=0), T("new file: now they are really gone", 0, 0.9, "1.2", 0.55, "green")]),
  "But |free doesn't mean clean. The old bytes are |still inside. Think of a parking place. |The guard has crossed out your number, so the place counts as free. But your car is still standing there.",
  "Until another file needs the place. |Piece by piece, the new bytes come, and |only now the old film is really gone. It can happen in a second, or in a year. Nobody knows. That's why, after a mistake, you should stop using the disk at once.")
L.scene("bin", "There is no recycle bin", dict(type="stage", acc="blue", items=[
    B("the desktop", -4.8, 2.8, "0.1", (6.0, 1.2, 0.9), "blue"), W([[-4.8, 2.1, 0.1], [-4.8, 1.7, 0.1], [-4.8, 1.3, 0.1]], "0.1", "blue"), B("trash folder", -4.8, 0.6, "0.1", (6.0, 1.2, 0.9), "green", sub="only a move", hot=["0.1"]), B("the terminal", 4.8, 2.8, "0.2", (6.0, 1.2, 0.9), "red"), W([[4.8, 2.1, 0.1], [4.8, 1.7, 0.1], [4.8, 1.3, 0.1]], "0.2", "red"), T("no question, no way back", 4.8, 0.6, "0.3", 0.5, "red"), B("rm -i", 0, -1.6, "1.1", (4.6, 1.2, 0.9), "amber", mono=True, hot=["1.1"])]),
  "But I can get files back from the recycle bin! Yes, on the desktop. |There, delete is only a move. The file goes to another folder, called trash. |In the terminal, there's no such folder. R M does |what you say, at once.",
  "If you want a question before, you know the letter already. |Minus i. Ask me first.")
L.scene("danger", "Three things that make rm dangerous", dict(type="stage", acc="red", items=[
    B("-r", -5.6, 2.4, "0.1", (4.6, 2.0, 0.9), "red", mono=True, h=0.95, sub="the folder and all below", hot=["0.1"]), B("-f", 0, 2.4, "0.2", (4.6, 2.0, 0.9), "red", mono=True, h=0.95, sub="don't ask, don't complain", hot=["0.2"]), B("*", 5.6, 2.4, "0.3", (4.6, 2.0, 0.9), "red", mono=True, h=0.95, sub="everything here", hot=["0.3"]),
    B("rm *.txt", -4.4, -0.4, "1.0", (6.4, 1.2, 0.9), "green", mono=True), T("text files", -4.4, -1.6, "1.0", 0.55, "green"), B("rm * .txt", 4.4, -0.4, "1.1", (6.4, 1.2, 0.9), "red", mono=True, hot=["1.1"]), T("ALL files, and .txt", 4.4, -1.6, "1.1", 0.55, "red")]),
  "Three things make this command dangerous. |Minus r. It goes into the folder, and removes everything below. |Minus f, force. It doesn't ask, and it doesn't complain. And |the star. It means, everything here.",
  ("Look at these two lines. Star dot T X T removes your text files. And now |one space, in the wrong place. Star, space, dot T X T. That's everything in this folder. One space.", "Read the line again before you press Enter"))
L.scene("safe", "A safe habit in three steps", dict(type="stage", acc="green", items=[
    *[B(t, -5.6 + i * 5.6, 2.2, a, (4.9, 2.0, 0.9), c, mono=True, sub=u, hot=[a], h=0.72) for i, (t, u, a, c) in enumerate([("1  pwd", "where am I?", "0.1", "blue"), ("2  ls *.txt", "what does it hit?", "0.2", "amber"), ("3  rm *.txt", "same words, now delete", "0.3", "red")])], T("arrow up, and change ls to rm", 0, 0.0, "1.0", 0.6, "green"), T("Linux protects only  /  itself", 0, -1.4, "1.1", 0.55, "soft")]),
  "So how do people work with it every day, without fear? With a habit. |First, P W D. Where am I? |Second, L S, with exactly the same star. Now you see what it will hit. |And third, R M, with the same words.",
  ("|Press the arrow up, and only change the first word. And don't trust that Linux will stop you. |Today it refuses to remove the root of the tree. But your own folders? For them, there's no guard.", "Look first with ls, then rm"))

L.scene("app1", "Real application 1: the film that disappeared", dict(type="stage", acc="blue", items=[
    B("Toy Story 2", -4.8, 3.0, "0", (6.4, 1.3, 0.9), "blue", sub="Pixar, about 1998"), *[B("", -7.4 + i * 1.05, 1.3, "0", (0.9, 1.0, 0.7), "blue", d=i * 2, until="0.1" if i > 0 else None) if i else B("", -7.4, 1.3, "0", (0.9, 1.0, 0.7), "blue") for i in range(6)], T("about 90 % gone", -4.0, 1.3, "0.1", 0.6, "red", d=10), B("backup", 4.6, 3.0, "0.2", (6.0, 1.3, 0.9), "red", sub="had not worked for weeks", hot=["0.2"]), B("a copy at home", 4.6, 0.8, "1.1", (6.0, 1.3, 0.9), "green", hot=["1.1"]), T("a backup counts only when you have tested it", 0, -1.7, "1.2", 0.5, "green")]),
  "Application one. The film Toy Story two was still in the making, when somebody at Pixar started a delete command in the wrong place. |People watched how the figures disappeared. About ninety percent was gone. No problem, there's a backup! But |the backup had not been working for some time, and nobody had noticed.",
  ("What saved the film? |One of the leaders, Galyn Susman, had worked from home, and had a copy on the computer there. |So the lesson is not only, be careful with R M. It's, try your backup before you need it.", "No tested backup = no backup"))
L.scene("app2", "Real application 2: disks that were sold empty", dict(type="stage", acc="amber", items=[
    T("159 used disks, bought in 2018", 0, 3.6, "0", 0.55, "soft"), *[B("", -7.0 + i * 1.55, 2.0, "0.1", (1.3, 1.2, 0.7), "red" if i < 4 else "steel", d=i * 4) for i in range(10)], T("42 % still had private data", 0, 0.6, "0.2", 0.75, "red"), B("shred", -4.8, -1.2, "1.1", (5.4, 1.3, 0.9), "green", mono=True, sub="write over the bytes"), B("throw away the key", 4.4, -1.2, "1.2", (7.0, 1.3, 0.9), "violet", sub="everything was encrypted")]),
  "Application two. The company Blancco sells tools for deleting, so they wanted to know. They bought |one hundred fifty nine used disks on the internet. All the sellers said, it's clean. |On forty two percent, there was still private data.",
  ("How do you do it right? On an old magnetic disk, you can |write over the bytes. That's what the command shred does. On modern S S D's this isn't sure, because they move the bytes around inside. So phones do it in another way. Everything is encrypted from the first day. And when you erase an iPhone, |it throws away the key. The bytes are still there, but nobody can read them any more.", "Before you sell: encrypt, or write over"))
L.scene("app3", "Real application 3: deleted, but the disk is still full", dict(type="stage", acc="violet", items=[
    B("disk", -4.6, 3.0, "0", (7.4, 1.2, 0.9), "red", sub="100 % full"), B("access.log", -4.6, 1.2, "0", (6.2, 1.2, 0.8), "amber", mono=True, until="0.1"), T("rm: name gone", -4.6, 1.2, "0.1", 0.6, "red"), T("still 100 % full?!", -4.6, 0.0, "0.2", 0.6, "amber", until="1.3"), B("web server", 4.8, 3.0, "1.1", (6.0, 1.2, 0.9), "blue", sub="still has it open", hot=["1.1"]), W([[1.8, 2.8, 0.2], [0.6, 2.0, 0.4], [-1.4, 1.4, 0.2]], "1.1", "blue", until="1.3"),
    B("$ lsof +L1", 4.8, 0.6, "1.2", (6.4, 1.2, 0.9), "green", mono=True, sub="open, but without a name", hot=["1.2"]), T("restart the program: space is free", 0, -1.8, "1.3", 0.6, "green")]),
  "Application three, a riddle that every engineer meets one day. The disk of a server is full. They find a giant log file, and |delete it. And the disk is |still full! How can that be?",
  ("You know the answer already. The name is gone. But |the web server still has the file open, and writes into it. For the kernel, that counts like a name. So the place isn't free. |With this command you find such files. Open, but without a name. |Then you restart the program, and suddenly there's space.", "No name AND not open: only then it is free"))

L.doubts(
  ("rm says: Is a directory", [B("$ rm old", -4.6, 2.4, "0", (5.6, 1.4, 0.9), "steel", mono=True), T("Is a directory", -4.6, 1.0, "0", 0.65, "red", d=10), B("rmdir", 2.6, 2.4, "0.1", (4.0, 1.4, 0.9), "green", mono=True, sub="empty", hot=["0.1"]), B("rm -r", 7.0, 2.4, "0.2", (3.6, 1.4, 0.9), "red", mono=True, sub="with all in it", hot=["0.2"])], "red",
    ("R M says, is a directory. Alone, it doesn't touch folders. |If the folder is empty, take RM DIR. |If it's not, you need minus r. But first look what's inside.", "")),
  ("Can I get a deleted file back?", [B("stop writing", -5.4, 2.4, "0.1", (5.0, 1.5, 0.9), "red", hot=["0.1"]), B("special program", 0.4, 2.4, "0.2", (5.4, 1.5, 0.9), "amber", sub="reads the free places"), B("backup", 6.0, 2.4, "0.3", (4.4, 1.5, 0.9), "green", hot=["0.3"]), T("maybe, maybe, sure", 0, 0.4, "0.3", 0.7, d=14)], "amber",
    ("Can I get it back? Perhaps. |Stop using the disk immediately. |There are programs that search the free places for old bytes. On S S D's, there's often nothing left after a short time. |The only sure way is a backup.", "")),
  ("The file is write protected. Can it be deleted?", [B("-r--r--r--  report", -4.0, 2.4, "0", (8.0, 1.4, 0.9), "steel", mono=True), B("list of the folder", 4.8, 2.4, "0.1", (6.2, 1.4, 0.9), "amber", sub="may I write here?", hot=["0.1"]), T("yes: rm asks once, and then deletes", 0, 0.2, "0.2", 0.6, "red")], "violet",
    ("The file is write protected. Can somebody still delete it? Yes! Because to delete means to write into the list of the folder, not into the file. |If you may change the folder, |you may remove the name. R M only asks once more.", "")),
  ("Why does rm say nothing?", [B("$ rm old.txt", -4.4, 2.2, "0", (6.4, 1.5, 0.9), "steel", mono=True), B("$", 4.4, 2.2, "0.1", (6.4, 1.5, 0.9), "green", mono=True, sub="no news is good news", hot=["0.1"]), T("rm -v   tells you every name", 0, 0.0, "0.2", 0.65, "blue", mono=True)], "blue",
    ("Why does R M say nothing? |Because it worked. Linux only speaks when something goes wrong. |If you want to see it, add minus v, for verbose. Then it tells you every name.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("8 GB or 1 KB: which is faster?", 0, 2.8, "0", 0.75, until="1.0"), T("nearly the same", 0, 1.0, "0.1", 1.0, "green", until="1.0"), T("one line in a list", 0, -0.5, "0.1", 0.6, "amber", until="1.0", d=10),
    B("film: 2 names", 0, 2.8, "1", (8.0, 1.3, 0.9), "violet", until="2.0"), T("rm one of them", 0, 1.2, "1", 0.65, "red", until="2.0", d=10), T("the film is still there", 0, -0.3, "1.1", 0.85, "green", until="2.0"),
    B("$ rm *.jpg", 0, 2.8, "2", (8.0, 1.3, 0.9), "red", mono=True), B("$ ls *.jpg", 0, 0.8, "2.1", (8.0, 1.3, 0.9), "green", mono=True, hot=["2.1"]), T("first", 6.0, 0.8, "2.1", 0.7, "green")]),
  "Your turn. Question one. What's faster to delete, a film with eight gigabytes, or a small note? |Nearly the same. It's one line in a list.",
  "Question two. A file has two names. You remove one. Is the film gone? |No. One name is still there, so everything is still there.",
  "Question three. You want to delete all pictures in a folder. What do you type first? |L S, with the same star.")
L.scene("recap", "Recap", dict(type="cards", acc="red", items=[
    dict(big="rm", color="red", at="0.1", lines=["takes a name", "out of the list"]), dict(big="0", color="violet", at="0.2", lines=["no name, not open:", "place is free"]), dict(big="free", color="amber", at="0.3", lines=["is not clean"]), dict(big="ls", color="green", at="0.4", lines=["look first,", "then delete"])]),
  "Let us put it together. |R M takes a name out of the list. |With no name left, and nobody using it, the place is free. |But free isn't clean. The old bytes wait there. |So look first with L S, and only then delete.",
  "Now make three files that you don't need, and practise it on them. Only on them.")
L.scene("end", "", dict(type="end", next="cat, less, head, tail: look into a file"),
  "Until now, we've only worked with names. We've never looked into a file. How do you read a text in the terminal, and what do you do when it has a million lines? That's the next video. See you there.")
L.save()
