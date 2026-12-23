"""Linux 27 - chown and umask: whose file is it, and which rights does it get at birth?"""
from lesson import Lesson
L = Lesson(__file__, "lx27", "chown and umask", dict(
  title="chown and umask: Whose File Is It? | Linux for Cyber Security 27",
  playlist="Linux for Cyber Security",
  description="""You made the file yourself, in your own home. And now you may not change it. Why? Because it isn't yours. In this lesson you learn who gets a new file, how to give it to somebody else, and who decides which rights it has from the first moment.

In this lesson:
- Every new file gets two things: an owner, and rights
- The classic mistake: one sudo too much
- chown: change the owner, and chgrp: change the group
- Why you can't give a file away
- umask: the mask that takes rights away
- Real applications: a container that may not write, a backup that shows the password, and files without an owner
- Four common doubts, and three practice questions

Commands in this lesson: sudo chown asha:asha, chgrp, chown -R, umask, stat, find -nouser

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["NOT YOUR", "OWN FILE"], items=[dict(k="block", t="root", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True), dict(k="block", t="asha", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'chown', 'umask', 'chgrp', 'file owner', 'docker permission denied', 'linux permissions', 'linux for beginners', 'learn linux', 'cyber security course']))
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

L.scene("hook", "", dict(type="stage", acc="amber", items=[
    lap([cmd("nano plan.txt", "0", p="$"), line("[ Error writing plan.txt:", "0", d=16, color="red"), line("  Permission denied ]", "0", d=16, color="red"), cmd("ls -l plan.txt", "0.1", p="$"), line("-rw-r--r-- root root plan.txt", "0.1", d=14, color="amber", hl="0.1")], x=-2.9, s=1.2, fs=50), T("my home", 6.1, 2.8, "0", 0.6, "green"), T("my file?", 6.1, 1.8, "0", 0.6, "green", d=12), T("no: root's", 6.1, 0.2, "0.1", 0.7, "red")]),
  "This file is in your own home. You made it yourself, one minute ago. And now, you may not change it! Why? |Look at the line. It isn't yours. It belongs to root.",
  "How did that happen? And how do you get it back? After this lesson, you'll see this mistake at once, and you won't make it again.")
L.scene("title", "", dict(type="title", text="chown and umask", n=27, at="0.1"),
  "Lesson twenty seven. |Change owner, and U mask.")
L.scene("birth", "A file is born", dict(type="stage", acc="green", items=[
    B("touch", -6.2, 2.7, "0", (3.6, 1.3, 0.9), "steel", mono=True, sub="runs as you"), go(-4.3, -2.8, 2.7, "0.1", "green"), B("new file", 0, 2.7, "0.1", (5.0, 1.6, 0.9), "blue"), B("owner: asha", 6.0, 3.3, "0.2", (4.8, 1.0, 0.9), "green", hot=["0.2"]), B("group: asha", 6.0, 2.1, "0.2", (4.8, 1.0, 0.9), "green", d=10), B("sudo touch", -6.2, 0.2, "1.0", (3.9, 1.3, 0.9), "red", mono=True, sub="runs as root"), go(-4.1, -2.8, 0.2, "1.0", "red"), B("new file", 0, 0.2, "1.0", (5.0, 1.6, 0.9), "blue", d=8), B("owner: root", 6.0, 0.2, "1.1", (4.8, 1.0, 0.9), "red", hot=["1.1"]), T("not where it is, but who made it", 0, -1.7, "1.2", 0.55, "amber")]),
  "Who gets a new file? The rule is simple. You start a program, and it runs under your number. |If it makes a file, |this file gets the number of the program. So it's yours.",
  ("|But if you write sudo in front, the program runs as root. |And so the new file belongs to root, even in your own home. |It doesn't matter where the file is. It matters who made it.", "The owner = who made it"))
L.scene("chown", "chown: change the owner", dict(type="stage", acc="blue", items=[
    B("sudo chown", -5.4, 2.9, "0", (5.4, 1.4, 0.9), "steel", mono=True), B("asha", -0.6, 2.9, "0.1", (3.2, 1.4, 0.9), "green", mono=True, sub="owner", hot=["0.1"]), T(":", 1.35, 2.9, "0.2", 0.9, mono=True), B("team", 3.1, 2.9, "0.2", (2.9, 1.4, 0.9), "blue", mono=True, sub="group", hot=["0.2"]), B("plan.txt", 6.9, 2.9, "0", (3.8, 1.4, 0.9), "amber", mono=True), row("before   -rw-r--r-- root root", 0.8, "1.0", "red", w=11.4, h=0.5), row("after    -rw-r--r-- asha team", -0.3, "1.0", "green", w=11.4, h=0.5, d=14), T("a whole folder:  -R   (check the path twice!)", 0, -1.7, "1.1", 0.5, "amber", mono=False)]),
  "And here's the repair. C H own. |First the new owner. |Then a colon, and the new group. Then the file. You need sudo for it.",
  ("|Only the two names change. The nine letters stay as they were. |With a big R, it goes through a whole folder. But please check the path twice. With the wrong path, you could change the owner of thousands of files of the system, and there's no undo.", "sudo chown owner:group file"))
L.scene("giveaway", "Why can't I give my own file away?", dict(type="stage", acc="red", items=[
    row("$ chown ravi virus.sh", 3.2, "0", "steel", w=9.4, h=0.55), T("Operation not permitted", 0, 2.1, "0", 0.6, "red", d=14), B("I wrote it", -4.8, 0.3, "0.1", (5.2, 1.3, 0.9), "red"), go(-2.0, 2.0, 0.3, "0.1", "red"), B("ravi's name on it", 4.8, 0.3, "0.1", (5.4, 1.3, 0.9), "blue", d=10), T("then nobody could trust an owner any more", 0, -1.4, "0.2", 0.5, "amber")]),
  "It's your own file. But Linux doesn't let you give it to Ravi. Why not? |Think about it. You could write something bad, and then put the name of Ravi on it. |The owner in a list would mean nothing any more. So only root may do it.",
  ("The group is different. You may change the group of your own file, but only to a group in which you're a member yourself.", "Only root gives files away"))
L.scene("umask", "umask: the mask at birth", dict(type="stage", acc="violet", items=[
    *[B(t, -6.0, 3.1 - i * 1.5, "0.1", (4.6, 1.2, 0.9), "steel", mono=True, sub=u, d=i * 8) for i, (t, u) in enumerate([("666", "a file asks for"), ("777", "a folder asks for")])], B("umask 022", 0, 2.35, "0.2", (4.4, 2.6, 0.9), "violet", mono=True, sub="takes w from group, others", hot=["0.2"], h=0.62), *[B(t, 6.0, 3.1 - i * 1.5, "0.3", (4.6, 1.2, 0.9), "green", mono=True, sub=u, d=i * 8) for i, (t, u) in enumerate([("644", "rw-r--r--"), ("755", "rwxr-xr-x")])], T("077  ->  600  700", -4.0, -0.4, "1.0", 0.65, "red", mono=True), T("only for me", -4.0, -1.2, "1.0", 0.42, "soft"), T("027  ->  640  750", 4.0, -0.4, "1.1", 0.65, "amber", mono=True), T("others: nothing", 4.0, -1.2, "1.1", 0.42, "soft")]),
  "And who decides the rights of a new file? |A program usually asks for a lot, six six six for a file, seven seven seven for a folder. |But then comes a mask. Everything that's written in the mask is taken away. Zero two two takes the W from the group and from the others. |And there are our old friends, six four four, and seven five five.",
  ("|With zero seven seven, group and others get nothing. |With zero two seven, the group may read, and the others nothing. I tried all of them. The mask never gives something. It only takes away.", "umask: which rights a new file does not get"))
L.scene("set", "See it, and change it", dict(type="stage", acc="green", items=[
    lap([cmd("umask", "0.1", p="$"), line("0022", "0.1", d=12, color="amber", hl="0.1"), cmd("umask 077", "0.2", p="$"), cmd("touch secret", "0.3", p="$"), cmd("ls -l secret", "0.3", d=20, p="$"), line("-rw------- asha asha secret", "0.3", d=36, color="green", hl="0.3")], x=-2.9, s=1.2, fs=52), T("or 0002", 6.1, 2.8, "0.1", 0.5, "soft"), T("only this terminal", 6.1, 1.4, "1.0", 0.45, "amber"), T("always:  ~/.bashrc", 6.1, 0.3, "1.1", 0.45, "green")]),
  "Let us see it. |U mask alone shows the mask. On many systems, it's zero two two, on some, zero zero two. |Now I set it to zero seven seven, |and make a new file. Only I can read it, from the first moment.",
  ("|This is only true for this terminal, and for new files. Old files don't change. |If you want it always, write it into the file dot bash R C, which you know from the last lessons.", "Only new files, only this terminal"))

L.scene("app1", "Real application 1: a container that may not write", dict(type="stage", acc="blue", items=[
    B("container", -5.4, 2.8, "0", (5.4, 1.6, 0.9), "blue", sub="the database runs as 999"), go(-2.5, 1.2, 2.8, "0.1", "red"), B("/srv/data", 4.6, 2.8, "0", (5.8, 1.6, 0.9), "amber", mono=True, sub="belongs to 1000"), T("Permission denied", 0, 1.3, "0.1", 0.7, "red"), T("the kernel compares only numbers:  999 is not 1000", 0, 0.2, "0.2", 0.5, "soft"), B("$ sudo chown -R 999:999 /srv/data", 0, -1.2, "1.0", (12.4, 1.3, 0.9), "green", mono=True, hot=["1.0"])]),
  "Application one. You start a database in a container, and give it a folder of your computer. |And at once, permission denied. Very many questions in the internet are about this. What's behind it? |In the container, the database has another user number than you. There's only one kernel, and it compares numbers.",
  ("Many people now type seven seven seven, and all doors are open. |The right answer is to give the folder to this number. You can write a number instead of a name, even if your computer has no user with this number. One line, and the database may write, and nobody else.", "First the owner, then the rights"))
L.scene("app2", "Real application 2: the backup that shows everything", dict(type="stage", acc="red", items=[
    B("every night: backup", -5.0, 3.1, "0", (6.6, 1.2, 0.9), "steel"), go(-1.5, 0.6, 3.1, "0.1", "amber"), row("-rw-r--r--  shop.sql", 3.1, "0.1", "red", x=4.8, w=7.8, h=0.52), T("the database: locked.   its copy: open for everybody", 0, 1.6, "0.2", 0.5, "red"), row("umask 077", 0.1, "1.0", "green", w=6.0, h=0.6, hot=["1.0"]), T("first line of the script", 6.4, 0.1, "1.0", 0.36, "soft"), row("-rw-------  shop.sql", -1.3, "1.1", "green", w=7.8, h=0.52)]),
  "Application two. A script saves the database of a shop every night. |And what rights does the new file have? Six four four, because of the mask. |So the database has a password, but its copy can be read by every user on the server, with all customers in it.",
  ("You could change the rights afterwards. But then, there's a short moment when it's open. So good scripts |set the mask first. |Then the file is closed from its first moment. Look into your own backup folder. What do the last three signs say?", "Closed from the first moment"))
L.scene("app3", "Real application 3: files without an owner", dict(type="stage", acc="violet", items=[
    row("-rw-r-----  1007  1007  salaries.ods", 3.1, "0", "amber", w=12.6, h=0.5), T("user 1007 left last year", 0, 2.0, "0.1", 0.5, "soft"), B("new trainee", -3.6, 0.6, "0.2", (5.2, 1.3, 0.9), "blue", sub="gets number 1007"), go(-0.8, 1.6, 0.6, "0.3", "red"), B("reads it", 4.0, 0.6, "0.3", (4.4, 1.3, 0.9), "red", hot=["0.3"]), B("$ sudo find / -xdev -nouser", 0, -1.4, "1.0", (11.4, 1.3, 0.9), "green", mono=True, hot=["1.0"])]),
  "Application three. In an old folder, there's a file with the salaries. It belongs to a number, |because the user was deleted last year. Harmless? |Now a trainee starts, and the system gives out the number one thousand and seven again. |And the file with the salaries belongs to them.",
  ("This is why security checklists for Linux have a point of their own for it. |Find shows all files whose owner doesn't exist any more. Then somebody has to decide. Give it to a real person, or delete it.", "No file without an owner"))

L.doubts(
  ("How do I avoid files of root in my home?", [B("sudo nano ~/plan.txt", -4.2, 2.6, "0.1", (8.0, 1.4, 0.9), "red", mono=True, h=0.5), B("nano ~/plan.txt", 4.6, 2.6, "0.2", (7.0, 1.4, 0.9), "green", mono=True, h=0.5, hot=["0.2"]), T("in your home, you never need sudo", 0, 0.7, "0.3", 0.65, "amber")], "red",
    ("How do I avoid this problem? |Never use sudo |for your own files. |In your home, you don't need it. If something is refused there, look at the owner first.", "")),
  ("Can I make only the group new?", [B("$ chgrp team plan.txt", 0, 2.6, "0.1", (9.4, 1.4, 0.9), "blue", mono=True), T("or:  chown :team plan.txt", 0, 1.1, "0.2", 0.6, "soft", mono=True), T("without sudo, if you are in the team", 0, -0.3, "0.3", 0.5, "green")], "blue",
    ("Can I change only the group? |Yes, with C H G R P. |Or with C H own, and nothing before the colon. |If you're in this group yourself, you don't even need sudo.", "")),
  ("Why does a new file never have an x?", [T("asks for 666, not 777", 0, 2.8, "0.1", 0.75, "amber"), T("so a new file can never start by itself", 0, 1.4, "0.2", 0.55, "green"), T("a compiler asks for 777", 0, 0.2, "0.3", 0.5, "soft")], "amber",
    ("Why does a new text file never have an X? |Because the program doesn't ask for it. |That's a good rule, nothing can be started by accident. |Only programs that make programs, a compiler for example, ask for it.", "")),
  ("Does cp keep the owner?", [B("cp", -4.6, 2.6, "0.1", (5.0, 1.5, 0.9), "blue", mono=True, sub="the copy is yours"), B("sudo cp -a", 4.6, 2.6, "0.2", (6.0, 1.5, 0.9), "green", mono=True, sub="owner and rights stay", hot=["0.2"]), T("for backups: a", 0, 0.7, "0.2", 0.6, "amber", d=14)], "violet",
    ("If I copy a file of somebody else, whose is the copy? |Yours, because you made it. |For backups, you want to keep the owner. Then use A, as root.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("give notes.txt to ravi, and to the group team", 0, 2.8, "0", 0.6, until="1.0"), B("$ sudo chown ravi:team notes.txt", 0, 0.8, "0.1", (12.0, 1.5, 0.9), "green", mono=True, hot=["0.1"], until="1.0"),
    T("umask 027:  a new file?", 0, 2.8, "1", 0.8, until="2.0"), T("640", 0, 0.8, "1.1", 1.3, "green", until="2.0", mono=True), T("rw- r-- ---", 0, -0.6, "1.1", 0.6, "soft", until="2.0", mono=True, d=12),
    T("sudo git clone ...   now git says: denied", 0, 2.8, "2", 0.6), T("the folder belongs to root", 0, 1.3, "2.1", 0.7, "red"), B("$ sudo chown -R asha:asha project", 0, -0.4, "2.1", (12.2, 1.3, 0.9), "green", mono=True, d=20)]),
  "Your turn. Question one. Give this file to Ravi, and to the group team. |C H own, Ravi, colon, team.",
  "Question two. The mask is zero two seven. What rights does a new file get? |Six four zero. The group reads, the others get nothing.",
  "Question three. Somebody has loaded a project with sudo, and now everything is refused. Why? |The whole folder belongs to root. Give it back, with a big R.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="owner", color="green", at="0.1", lines=["who made it,", "not where it is"]), dict(big="chown", color="blue", at="0.2", lines=["owner:group,", "only as root"]), dict(big="umask", color="violet", at="0.3", lines=["takes rights", "at birth"]), dict(big="077", color="red", at="0.4", lines=["for secrets:", "only me"])]),
  "Let us put it together. |A file belongs to the user whose program made it. |C H own changes that, and only root may do it. |U mask takes rights away, at the birth of a file. |And for secrets, set it to zero seven seven, before the file is made.",
  "Now look at your home. Is there a file that belongs to root? Find it, with find, tilde, minus user root.")
L.scene("end", "", dict(type="end", next="root, su and sudo"),
  "We've used sudo in nearly every lesson. But who may use it? Why does it ask for my own password, and not for the password of root? And who writes down what I did? That's the next video. See you there.")
L.save()
