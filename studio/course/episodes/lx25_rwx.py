"""Linux 25 - Reading rwx: who may do what with a file, and what the same letters mean on a folder."""
from lesson import Lesson
L = Lesson(__file__, "lx25", "Reading rwx", dict(
  title="rwx Explained: Who May Do What in Linux | Linux for Cyber Security 25",
  playlist="Linux for Cyber Security",
  description="""In front of every file there are ten strange signs. Whoever can read them knows in one second who may open the file, who may change it, and who may start it. And there is a surprise: sometimes everybody may read a file, only its owner may not.

In this lesson:
- Ten signs, cut into four pieces
- r, w, x on a file
- r, w, x on a folder: the part that nearly everybody gets wrong
- How the kernel decides: only one group counts, the first that fits
- See who you are, and what you may do
- Real applications: a key that SSH refuses, homes that were open for years, and a folder where you can go in but not look around
- Four common doubts, and three practice questions

Commands in this lesson: ls -l, ls -ld, stat, id, namei -l

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["READ IT IN", "1 SECOND"], items=[dict(k="block", t=t, pos=[-5.6 + i * 5.6, -0.9, 0], size=[5.0, 2.0, 0.9], color=c, at="0", mono=True, h=1.0) for i, (t, c) in enumerate([("rwx", "green"), ("r-x", "blue"), ("r--", "red")])]),
  tags=["linux", "linux permissions", "rwx", "file permissions", "ls -l", "ssh key permissions", "linux for beginners", "linux security", "learn linux", "cyber security course"]))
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

L.scene("hook", "", dict(type="stage", acc="amber", items=[
    T("-rw-r-----   root  shadow   /etc/shadow", 0, 3.2, "0", 0.7, "amber", mono=True), *trio(-4.4, 1.2, "rw-", "0.1", "green", "?"), *trio(0, 1.2, "r--", "0.1", "blue", "?"), *trio(4.4, 1.2, "---", "0.1", "red", "?"), T("who may open the passwords?", 0, -1.6, "1.0", 0.65)]),
  "Do you remember this line? It's the file with all password hashes. And |in front of it, there are some letters and lines. They look like a secret code.",
  "|But they answer one of the most important questions in security. Who may open this file? After this lesson, you'll read them in one second.")
L.scene("title", "", dict(type="title", text="Reading rwx", n=25, at="0.1"),
  "Lesson twenty five. |R, W, X. Who may do what?")
L.scene("ten", "Ten signs, four pieces", dict(type="stage", acc="green", items=[
    T("-rwxr-xr--", 0, 4.0, "0", 0.75, "amber", mono=True), B("-", -7.4, 2.8, "0.1", (1.3, 1.5, 0.9), "steel", mono=True, h=0.9), T("kind", -7.4, 1.6, "0.1", 0.42, "soft"), *trio(-3.9, 2.8, "rwx", "0.2", "green", "owner"), *trio(1.1, 2.8, "r-x", "0.3", "blue", "group"), *trio(6.1, 2.8, "r--", "0.4", "amber", "all others"), T("always in the same order:  r  w  x", 0, 0.1, "1.0", 0.6, "soft"), T("a line = no", 0, -1.0, "1.1", 0.7, "red")]),
  "There are ten signs. Don't read them as one word, cut them into pieces. |The first one is the kind. A line for a file, D for a folder, L for a link. |Then three signs for the owner. |Three for the group. |And three for all others.",
  ("|In every piece, the order is always the same. Read, write, execute. |If there's a line, this right is missing. So here, the owner may do everything, the group may read and start it, and the others may only read.", "1 kind + owner + group + others"))
L.scene("file", "On a file", dict(type="stage", acc="blue", items=[
    *[B(t, -5.7 + i * 5.7, 2.4, a, (5.0, 2.0, 1.0), c, mono=True, sub=u, hot=[a], h=1.1) for i, (t, u, a, c) in enumerate([("r", "read what is in it", "0.1", "green"), ("w", "change what is in it", "0.2", "amber"), ("x", "start it as a program", "0.3", "red")])], T("delete it?   not decided here", 0, 0.2, "1.0", 0.65, "red"), T("the name is in the folder. so the folder decides", 0, -0.9, "1.1", 0.5, "soft")]),
  "What do the letters mean on a file? |R, read. You may see what's in it, and copy it. |W, write. You may change it. |X, execute. You may start it as a program.",
  ("|And who may delete it? That's not here! |You know from lesson eleven, the name is in the list of the folder. So the rights of the folder decide.", "r read   w write   x start"))
L.scene("folder", "On a folder, it means something else", dict(type="stage", acc="violet", items=[
    *[B(t, -5.7 + i * 5.7, 2.9, a, (5.0, 1.7, 1.0), c, mono=True, sub=u, hot=[a], h=1.0) for i, (t, u, a, c) in enumerate([("r", "read the list of names", "0.1", "green"), ("w", "change the list", "0.2", "amber"), ("x", "walk through the door", "0.3", "red")])], T("ls", -5.7, 1.4, "0.1", 0.6, "green", mono=True, d=12), T("new, rename, delete", 0, 1.4, "0.2", 0.45, "amber", d=12), T("cd, and open files in it", 5.7, 1.4, "0.3", 0.42, "red", d=12), T("x without r: go in, but don't look around", 0, -0.3, "1.0", 0.55), T("r without x: see the names, reach nothing", 0, -1.4, "1.1", 0.55, "soft")]),
  "And now the part that many people never learned. A folder is a list, so the letters mean something else. |R, you may read the list. |W, you may change the list. Make files, rename, and delete. |And X is the door. Without it, you can't go in, and can't reach anything in it.",
  ("I tested the strange cases. |X without R, you can't see the list. But if you know the exact name, you can open the file. |R without X, you see the names, and nothing else, only question marks.", "Folder: r = list, w = change it, x = the door"))
L.scene("decide", "How the kernel decides", dict(type="stage", acc="green", items=[
    B("are you the owner?", -5.2, 3.2, "0.1", (6.0, 1.1, 0.9), "green"), B("are you in the group?", -5.2, 1.6, "0.2", (6.0, 1.1, 0.9), "blue"), B("then you are the others", -5.2, 0.0, "0.3", (6.0, 1.1, 0.9), "amber"), *trio(1.2, 3.2, "---", "0.1", "red"), *trio(1.2, 1.6, "rwx", "0.2", "blue"), *trio(1.2, 0.0, "rwx", "0.3", "amber"), T("yes: stop here", 5.8, 3.2, "1.0", 0.5, "red"), T("the owner is refused!", 5.8, 1.6, "1.1", 0.5, "red"), T("everybody else may", 5.8, 0.0, "1.1", 0.5, "green", d=14), T("root is asked nearly nothing", 0, -1.8, "1.2", 0.5, "soft")]),
  "How does the kernel decide? It asks three questions, in this order. |Are you the owner? Then only the first three signs count, and it stops. |If not, are you in the group? Then only the middle ones. |If not, you're one of the others.",
  ("Only one piece counts, the first that fits. And this gives a funny result. I tried it. |The owner has no rights, but everybody else has all. |Now the owner is refused, and all others may read! |Only root is different. For it, the kernel doesn't ask when it wants to read or write.", "The first that fits decides, and only that one"))
L.scene("see", "Look at the whole way", dict(type="stage", acc="blue", items=[
    lap([cmd("ls -ld /home/ravi", "0.1", p="$"), line("drwxr-x--- ravi ravi /home/ravi", "0.1", d=14, color="amber", hl="0.1"), line("", "1.0"), cmd("namei -l /home/ravi/a.txt", "1.0", p="$"), line("drwxr-xr-x root root /", "1.0", d=14), line("drwxr-xr-x root root home", "1.0", d=18), line("drwxr-x--- ravi ravi ravi", "1.0", d=22, color="red", hl="1.1"), line("-rw-r--r-- ravi ravi a.txt", "1.0", d=26)], x=-2.8, s=1.28, fs=46), T("d = the folder itself", 6.2, 2.6, "0.1", 0.42, "amber"), T("every door on the way", 6.2, 0.6, "1.0", 0.42), T("closed here!", 6.2, -0.7, "1.1", 0.55, "red")]),
  "A small tip. If you want to see the rights of a folder, and not of the things in it, |add a D. Otherwise, L S goes in.",
  ("And if a file says, everybody may read, but you still get permission denied? Then a door on the way is closed. |This command shows every folder on the way. |Here it is. No X for the others.", "To reach a file, every door must be open"))

L.scene("app1", "Real application 1: the key that SSH refuses", dict(type="stage", acc="red", items=[
    row("-rw-r--r--  asha  server-key.pem", 3.2, "0", "red", w=12, h=0.5), T("WARNING: UNPROTECTED PRIVATE KEY FILE!", 0, 2.0, "0.1", 0.55, "red", mono=True), T("everybody on this machine could read it", 0, 1.1, "0.2", 0.48, "amber"), row("$ chmod 600 server-key.pem", -0.3, "1.0", "steel", w=10.4, h=0.5), row("-rw-------  asha  server-key.pem", -1.4, "1.0", "green", w=12, h=0.5, d=12)]),
  "Application one happens to nearly everybody who gets a cloud server. You download a key, you want to connect, and you get |a big warning. Unprotected private key file. And the key is ignored. |Why? Look at the last three signs. Everybody on this computer may read your secret key.",
  ("So the program protects you from yourself. |The repair is one command, and you'll understand it in the next lesson. After that, only the owner has rights, and the connection works.", "A secret file: nothing for group and others"))
L.scene("app2", "Real application 2: homes that were open for years", dict(type="stage", acc="amber", items=[
    B("before 2021", -4.8, 3.0, "0.1", (5.6, 1.1, 0.9), "steel"), *trio(-4.8, 1.2, "r-x", "0.1", "red", "all others"), B("since Ubuntu 21.04", 4.8, 3.0, "1.0", (6.6, 1.1, 0.9), "green"), *trio(4.8, 1.2, "---", "1.0", "green", "all others"), T("others could look into your home", 0, -1.0, "0.2", 0.5, "red"), T("check:  ls -ld ~", 0, -2.0, "1.1", 0.65, "green", mono=True)]),
  "Application two. For many years, when you made a new user on Ubuntu, |the last three signs of the home folder were R, line, X. |So every other user of the machine could go in and look around. Nobody had broken anything. It was simply made like this, in a time when people shared.",
  ("In twenty twenty one, |Ubuntu changed it for new users. Now, the others have nothing. But old machines that were only updated kept the old rights. |So look at your own home. One line, and you know.", "Old defaults stay, until somebody looks"))
L.scene("app3", "Real application 3: go in, but don't look around", dict(type="stage", acc="violet", items=[
    *trio(-5.4, 2.8, "--x", "0", "violet", "all others"), B("/srv/share", 0.2, 2.8, "0", (5.0, 1.4, 0.9), "violet", mono=True), B("ls:  refused", 0.2, 1.0, "0.1", (5.0, 1.0, 0.9), "red", mono=True), B("x7Kq92/plan.pdf", 6.2, 2.8, "0.2", (5.0, 1.4, 0.9), "green", mono=True, h=0.45, sub="if you know the name", hot=["0.2"]), T("the web server can deliver it, nobody can list it", 0, -0.6, "1.0", 0.5, "amber"), T("but: a hidden name is not a lock", 0, -1.8, "1.1", 0.6, "red")]),
  "Application three uses the strange case. A folder where the others only have the X. |Nobody can see what's in it. |But whoever knows the exact name can open it. |Administrators use this for web folders. The server can deliver a page, but nobody else can list the files.",
  ("Do you know links in the internet with a long, random name? It's the same idea. |But remember, a hidden name isn't a lock. Names get into logs, and into chats. For real secrets, you need real rights.", "x without r: useful, but no lock"))

L.doubts(
  ("I may write, but not read?", [*trio(0, 2.8, "-w-", "0", "amber"), T("like a letter box", 0, 0.9, "0.1", 0.75, "green"), T("put in: yes.   take out: no", 0, -0.3, "0.2", 0.55)], "amber",
    ("Can somebody have W, but no R? Yes. |It's like a letter box. |You can put something in, but you can't read what's there. Rare, but possible.", "")),
  ("Is x needed for a script?", [B("./run.sh", -4.6, 2.6, "0.1", (5.6, 1.4, 0.9), "red", mono=True, sub="needs x, and r"), B("bash run.sh", 4.6, 2.6, "0.2", (5.6, 1.4, 0.9), "green", mono=True, sub="needs only r", hot=["0.2"]), T("so: no x is not a wall against running it", 0, 0.4, "0.3", 0.5, "amber")], "red",
    ("Does a script need the X? |If you start it by its own name, yes. |But if you give it to bash, bash only reads it, and then R is enough. |So a missing X doesn't stop somebody who really wants to run it.", "")),
  ("I can delete a file that I can't read?", [row("-rw-------  root  secret.txt", 3.0, "0", "red", w=10.6, h=0.5), T("in your own folder", 0, 1.8, "0.1", 0.55), T("rm secret.txt: works", 0, 0.7, "0.1", 0.65, "red", d=12), T("you change your list, not the file", 0, -0.7, "0.2", 0.55, "amber")], "violet",
    ("There's a file of root in my home. I can't read it, but I can delete it? |Yes! The folder is yours, and the list is yours. |You only take a name out of your own list.", "")),
  ("What is the + or the s at the end?", [T("rwxr-xr-x+", -4.4, 2.6, "0.1", 0.7, "blue", mono=True), T("more rules: getfacl", -4.4, 1.5, "0.1", 0.45, "soft"), T("rwsr-xr-x", 4.4, 2.6, "0.2", 0.7, "red", mono=True), T("special: lesson 29", 4.4, 1.5, "0.2", 0.45, "soft")], "blue",
    ("Sometimes there's a plus, or an S. What's that? |A plus means, there are more rules for single people. |An S instead of an X is something special, and dangerous. It gets its own lesson.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    row("-rwxr-x---  asha  team  tool", 2.8, "0", "steel", w=11, h=0.55, until="1.0"), T("may a stranger start it?", 0, 1.5, "0", 0.6, "soft", until="1.0", d=10), T("no: ---", 0, 0.0, "0.1", 1.0, "red", until="1.0"),
    row("drwxr-xr-x  asha  asha  photos", 2.8, "1", "steel", w=11.6, h=0.55, until="2.0"), T("may ravi delete a photo?", 0, 1.5, "1", 0.6, "soft", until="2.0", d=10), T("no: no w on the folder", 0, 0.0, "1.1", 0.8, "red", until="2.0"),
    T("file: r for all.   still: Permission denied", 0, 2.8, "2", 0.6), T("a door on the way is closed", 0, 1.0, "2.1", 0.8, "amber"), T("namei -l", 0, -0.5, "2.1", 0.7, "green", mono=True, d=14)]),
  "Your turn. Question one. A stranger, not Asha, and not in the team. May they start this tool? |No. The last three signs are only lines.",
  "Question two. This is a folder. May Ravi delete a photo in it? |No. That would need the W on the folder.",
  "Question three. Everybody may read the file, but you get permission denied. Why? |A folder on the way has no X for you. Look at every door.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(size=0.5, big="1+3+3+3", color="green", at="0.1", lines=["kind, owner,", "group, others"]), dict(big="file", color="blue", at="0.2", lines=["read, change,", "start"]), dict(big="folder", color="violet", at="0.3", lines=["list, change it,", "the door"]), dict(big="first fit", color="amber", at="0.4", lines=["only one piece", "decides"])]),
  "Let us put it together. |One sign for the kind, then owner, group, and others. |On a file, read, change, and start. |On a folder, the list, changing it, and the door. |And only the first piece that fits decides.",
  "Now look at your home with L S, minus L A, and read ten lines aloud. After the tenth, you won't need to think any more.")
L.scene("end", "", dict(type="end", next="chmod: change the rights"),
  "Reading is easy now. But how do you change these rights? And what do the famous numbers mean, seven five five, six four four, and the dangerous seven seven seven? That's the next video. See you there.")
L.save()
