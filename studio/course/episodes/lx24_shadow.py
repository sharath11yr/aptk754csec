"""Linux 24 - Passwords and /etc/shadow: how Linux checks a password that it doesn't know."""
from lesson import Lesson
L = Lesson(__file__, "lx24", "Passwords", dict(
  title="Passwords and /etc/shadow: Linux Doesn't Know Your Password | Linux for Cyber Security 24",
  playlist="Linux for Cyber Security",
  description="""You type your password, and Linux says: correct. But Linux doesn't know your password. It has never stored it. So how can it know? In this lesson you see the whole way, from the keyboard to the yes or no, and why it is slow on purpose.

In this lesson:
- The meat grinder: what a hash is, and why there is no way back
- How a login is checked, step by step
- Salt: why two people with the same password have different hashes
- Slow on purpose: 575,000 guesses in one second, or only 7
- /etc/shadow, part by part
- What makes a password strong: length
- Real applications: LinkedIn and the missing salt, how to check a password without saying it, and a door that nobody can open
- Four common doubts, and three practice questions

Commands in this lesson: passwd, sudo passwd -l, sudo grep /etc/shadow, chage -l

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["LINUX DOESN'T", "KNOW IT"], items=[dict(k="block", t="password", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True), dict(k="block", t="$y$j9T$...", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400)]),
  tags=["linux", "etc shadow", "password hash", "salt", "yescrypt", "password security", "linkedin breach", "linux for beginners", "learn linux", "cyber security course"]))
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
L.scene("hook", "", dict(type="stage", acc="green", items=[
    B("you", -5.8, 2.6, "0", (4.0, 1.5, 0.9), "blue", sub="type your password"), go(-3.6, 3.6, 2.6, "0", "amber"), B("Linux", 5.8, 2.6, "0", (4.0, 1.5, 0.9), "green", sub="correct!", d=8), dict(k="lock", pos=[0, 0.4, 0], at="0", s=0.9), T("it does not know your password", 0, -1.7, "0.1", 0.75, "red")]),
  "You type your password, and Linux opens the door. So Linux knows it, right? |No! It has never stored it. Nowhere on the whole disk is your password.",
  "Even the most powerful user, root, can't look it up. So how can Linux know that you typed the right one? That's one of the most beautiful tricks in security.")
L.scene("title", "", dict(type="title", text="Passwords", n=24, at="0.1"),
  "Lesson twenty four. |Passwords, and the file E T C, shadow.")
L.scene("hash", "A hash: there is no way back", dict(type="stage", acc="amber", items=[
    B("sunflower7", -5.8, 2.6, "0", (4.6, 1.3, 0.9), "blue", mono=True), go(-3.4, -1.9, 2.6, "0.1"), B("hash", 0, 2.6, "0.1", (3.4, 1.7, 1.1), "amber", hot=["0.1"]), go(1.9, 3.4, 2.6, "0.2", "green"), B("9f2c61...", 5.8, 2.6, "0.2", (4.6, 1.3, 0.9), "green", mono=True), go(3.4, -3.4, 1.2, "1.0", "red"), T("no way back", 0, 0.5, "1.0", 0.7, "red"), T("same in  =  same out,  always", 0, -0.9, "1.1", 0.55, "green"), T("one letter different  =  everything different", 0, -1.8, "1.2", 0.5, "amber")]),
  "Think of a machine that grinds things. You put your password in at the front. |It cuts, mixes, and turns it, |and at the end, a row of strange letters comes out. This is called a hash.",
  ("From flour, you can't make a grain again. And |from the hash, you can't make the password. But two things are certain. |The same password always gives the same hash. |And if only one letter is different, everything is different.", "Hash: only one direction"))
L.scene("login", "What happens at the login", dict(type="stage", acc="blue", items=[
    B("you type", -6.2, 3.0, "0.1", (3.8, 1.2, 0.9), "blue"), go(-4.2, -2.6, 3.0, "0.2"), B("hash", -0.8, 3.0, "0.2", (3.2, 1.2, 0.9), "amber"), W([[0.9, 3.0, 0], [2.2, 2.7, 0.1], [3.4, 2.2, 0]], "0.2", "amber"), B("same?", 5.2, 1.7, "1.0", (3.4, 1.4, 1.0), "green", hot=["1.0"]), B("/etc/shadow", -4.6, 0.4, "0.3", (5.4, 1.2, 0.9), "violet", mono=True, sub="the stored hash"), W([[-1.8, 0.4, 0], [1.0, 0.6, 0.1], [3.4, 1.3, 0]], "0.3", "violet"), T("yes: come in", 5.2, 0.2, "1.1", 0.55, "green"), T("no: wait a moment, try again", 5.0, -0.6, "1.1", 0.42, "red", d=12), T("the password itself is forgotten at once", 0, -2.0, "1.2", 0.5, "soft")]),
  "So this is the way at the login. |You type your password. |Linux puts it through the same machine. |And in the file E T C, shadow, there's the hash from the day when you chose your password.",
  ("|Now it only compares the two hashes. |The same? Come in. Different? Then the password was wrong. |What you typed is forgotten at once. So a thief who steals this file has only the flour, not the grain.", "Linux compares hashes, not passwords"))
L.scene("salt", "Salt: the same password, two hashes", dict(type="stage", acc="violet", items=[
    B("asha", -6.6, 2.9, "0", (2.8, 1.1, 0.9), "blue"), B("ravi", -6.6, 1.1, "0", (2.8, 1.1, 0.9), "blue"), B("test123", -3.2, 2.9, "0.1", (3.2, 1.1, 0.9), "steel", mono=True), B("test123", -3.2, 1.1, "0.1", (3.2, 1.1, 0.9), "steel", mono=True), B("+ abcdefgh", 0.6, 2.9, "0.2", (3.6, 1.1, 0.9), "amber", mono=True, hot=["0.2"]), B("+ ijklmnop", 0.6, 1.1, "0.2", (3.6, 1.1, 0.9), "amber", mono=True, hot=["0.2"]), go(2.6, 3.8, 2.9, "0.3", "green"), go(2.6, 3.8, 1.1, "0.3", "green"), B("mtjCt3Dh...", 6.2, 2.9, "0.3", (4.2, 1.1, 0.9), "green", mono=True), B("hkG6TH/s...", 6.2, 1.1, "0.3", (4.2, 1.1, 0.9), "green", mono=True), T("salt is not secret. it only has to be different", 0, -0.6, "1.0", 0.5, "amber"), T("one big ready-made list is worth nothing", 0, -1.7, "1.1", 0.5, "green")]),
  "Asha and Ravi have chosen |the same bad password. Would they have the same hash? Then a thief would see it at once. So Linux adds something. |Some random letters, different for every user. This is called salt. |And look, the two hashes have nothing in common. I made these two for you with a real tool.",
  ("|The salt isn't secret. It's written next to the hash. What's it good for? Without it, a thief could take a ready list with the hashes of a billion passwords, and only look them up. |With salt, this list is worth nothing. Every user has to be attacked alone.", "Salt = random letters for every user"))
L.scene("slow", "Slow on purpose", dict(type="stage", acc="red", items=[
    T("guesses in one second, one core of my machine", 0, 3.8, "0", 0.45, "soft"), dict(k="block", t="", pos=[-1.2, 2.5, 0], size=[13.4, 0.9, 0.7], color="red", at="0.1"), T("SHA-256:   575,000", -1.2, 2.5, "0.1", 0.55, z=0.7, d=8), dict(k="block", t="", pos=[-6.4, 1.0, 0], size=[3.0, 0.9, 0.7], color="amber", at="0.2"), T("$6$  sha512crypt:   about 200", 0.0, 1.0, "0.2", 0.55, "amber"), dict(k="block", t="", pos=[-7.6, -0.5, 0], size=[0.6, 0.9, 0.7], color="green", at="0.3", hot=["0.3"]), T("$y$  yescrypt:   about 7", -1.4, -0.5, "0.3", 0.55, "green"), T("you: 0.15 s,   the thief: years", 0, -2.0, "1.0", 0.6, "green")]),
  "What can the thief still do? Guess! Take a word, add the salt, make the hash, compare. So the question is, how many guesses in one second? I tried it on my test machine. |With a normal fast hash, more than five hundred thousand. |With the older method of Linux, about two hundred. |And with the new one, yescrypt, about seven.",
  ("For you at the login, it's a small part of a second. |For somebody who has to try billions, it's years. A thief has faster machines than mine, but the new method also needs a lot of memory, and that makes big machines expensive. So a password hash is slow on purpose.", "Fast hash: good for files.   Slow hash: good for passwords"))
L.scene("file", "/etc/shadow, part by part", dict(type="stage", acc="blue", items=[
    T("asha:$y$j9T$o8MJ...$FFcX...:20445:0:99999:7:::", 0, 3.5, "0", 0.55, mono=True), *[B(t, x, 1.7, a, (w, 1.2, 0.9), c, mono=True, sub=u, h=0.5, hot=[a]) for t, u, x, w, a, c in [("$y$", "which method", -6.6, 3.0, "0.1", "amber"), ("j9T", "how slow", -3.2, 3.0, "0.2", "red"), ("o8MJ...", "salt", 0.2, 3.0, "0.3", "violet"), ("FFcX...", "the hash", 3.6, 3.0, "0.4", "green"), ("20445", "last change", 7.0, 3.0, "1.0", "blue")]], row("-rw-r-----  root shadow  /etc/shadow", -0.4, "1.1", "steel", w=12.6, h=0.46), T("only root and its helpers may read it", 0, -1.4, "1.1", 0.45, "green", d=12)]),
  "Now you can read this wild line. Between the dollar signs, |first the method, Y for yescrypt. |Then, how slow it should be. |Then the salt. |And then the hash itself.",
  ("Behind it comes |the day of the last change, counted in days since nineteen seventy, and some rules about the age. |And look at the rights. A normal user can't even read this file. Even flour isn't given away.", "$method$cost$salt$hash"))

L.scene("app1", "Real application 1: LinkedIn, and the missing salt", dict(type="stage", acc="red", items=[
    B("LinkedIn, 2012", -5.2, 3.1, "0", (6.0, 1.2, 0.9), "blue"), T("fast hash", 1.6, 3.4, "0.1", 0.65, "red"), T("no salt", 6.2, 3.4, "0.2", 0.65, "red"), B("117 million", 0, 1.5, "0.3", (8.4, 1.4, 0.9), "red", sub="e-mails and password hashes for sale, 2016", hot=["0.3"]), T('"90 % cracked in 72 hours"', 0, -0.1, "0.4", 0.6, "amber"), T("says the site that got the list", 0, -0.9, "0.4", 0.38, "soft", d=10), T("then the thieves try them everywhere", 0, -2.0, "1.0", 0.55, "red")]),
  "Application one. In twenty twelve, thieves stole the user list of LinkedIn. The passwords were hashed, but with |a fast method, and |without salt. Four years later, |more than a hundred million of them were for sale. |A site that had got the list said, we've cracked ninety percent in three days.",
  ("And what do thieves do with that? |They try the same password at your mail, at your bank, everywhere. That's why everybody says, never use a password twice. It's not your fault when a website is robbed. But it's in your hand how much it costs you.", "One website, one password"))
L.scene("app2", "Real application 2: ask, without saying it", dict(type="stage", acc="green", items=[
    B("your password", -5.8, 3.0, "0", (4.8, 1.2, 0.9), "blue"), go(-3.2, -2.0, 3.0, "0.1"), B("21BD1 0018A45...", 1.4, 3.0, "0.1", (6.4, 1.2, 0.9), "amber", mono=True, h=0.5), B("21BD1", -4.4, 1.0, "0.2", (3.6, 1.2, 0.9), "green", mono=True, sub="only this is sent", hot=["0.2"]), go(-2.4, 1.0, 1.0, "0.2", "green"), B("Pwned Passwords", 4.4, 1.0, "0.2", (6.4, 1.2, 0.9), "violet", sub="answers with hundreds of endings"), T("your computer compares at home", 0, -0.7, "0.3", 0.55, "green"), T("found? change it, everywhere", 0, -1.9, "1.0", 0.6, "red")]),
  "Application two. Is your password in one of these stolen lists? You'd like to ask, but you can't just send your password to a stranger. The service Have I Been Pwned found a clever way. |Your computer makes the hash, |and sends only the first five letters of it. The service answers with all endings that it knows for these five. |And your own computer looks if yours is there.",
  ("So the other side never learns your password, not even the whole hash. Password managers use this service, too. |And if it's found, change it, everywhere where you used it.", "Ask with a small piece, compare at home"))
L.scene("app3", "Real application 3: a door that nobody can open", dict(type="stage", acc="violet", items=[
    row("www-data:*:...", 3.2, "0.1", "steel", x=-4.6, w=7.4, h=0.5), row("ravi:!$y$j9T$...", 1.9, "0.2", "red", x=-4.6, w=7.4, h=0.5, hot=["0.2"]), T("no password fits a star", 4.4, 3.2, "0.1", 0.5, "amber"), T("locked: passwd -l", 4.4, 1.9, "0.2", 0.5, "red"), B("ssh key", -4.6, 0.1, "1.0", (5.0, 1.2, 0.9), "green", sub="may still open the door!"), T("so also check ~/.ssh/authorized_keys", 3.4, 0.1, "1.0", 0.4, "amber", d=10), T("empty second field = no password at all!", 0, -1.7, "1.1", 0.55, "red")]),
  "Application three. In your own file, you'll see strange signs. |A star means, there's no password for this account. No hash of this world is a star, so nobody can log in with a password. |And an exclamation mark in front means, locked. That's what happens when somebody leaves the company.",
  ("But be careful. |With an S S H key, this person could perhaps still come in. So check that, too. |And the opposite is the worst. An empty field means no password at all, just press enter. Security checks look for this first.", "* or ! = no password login"))

L.doubts(
  ("Can root see my password?", [B("root", -4.6, 2.6, "0", (4.4, 1.5, 0.9), "red", mono=True), T("see it: no", 3.0, 3.0, "0.1", 0.7, "green"), T("set a new one: yes", 3.6, 1.9, "0.2", 0.6, "amber"), T("nobody from support needs your password", 0, 0.2, "0.3", 0.55, "red")], "red",
    ("Can the administrator see my password? |No. There's only the hash. |But they can set a new one. |So if somebody from support asks for your password, it's a lie.", "")),
  ("Is a hash the same as encryption?", [B("encryption", -4.6, 2.6, "0.1", (6.0, 1.6, 0.9), "blue", sub="with a key: there and back"), B("hash", 4.6, 2.6, "0.2", (6.0, 1.6, 0.9), "amber", sub="no key: only one way", hot=["0.2"]), T('"we send you your password": leave!', 0, 0.4, "0.3", 0.55, "red")], "blue",
    ("Is a hash the same as encryption? |Encryption has a key, and you can go back. |A hash has no key, and no way back. |So if a website can send you your old password, it stored it in a wrong way. Leave.", "")),
  ("What makes a password strong?", [T("P@ss1!", -4.8, 2.6, "0.1", 0.8, "red", mono=True), T("short, in every list", -4.8, 1.5, "0.1", 0.42, "soft"), T("river-lamp-cactus-train", 3.4, 2.6, "0.2", 0.62, "green", mono=True), T("long, and easy for you", 3.4, 1.5, "0.2", 0.42, "soft"), T("length beats strange signs", 0, -0.2, "0.3", 0.65, "amber")], "green",
    ("What makes a password strong? |Short with strange signs isn't enough. The guessing programs know these tricks. |Four or five random words are long, and you can remember them. |Length beats strange signs. And for all the others, take a password manager.", "")),
  ("I typed nothing, no stars. Is it broken?", [lap([cmd("sudo ls", "0", p="$"), line("[sudo] password for asha:", "0", d=14, color="amber")], x=-3.0, s=1.2, fs=52), T("on purpose", 6.0, 2.4, "0.1", 0.65, "green"), T("nobody sees how long it is", 6.0, 1.3, "0.1", 0.38, "soft", d=10)], "violet",
    ("When I type my password in the terminal, I see nothing, not even stars! |That's on purpose. Nobody behind you should see how long it is. Just type, and press enter.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    row("$y$j9T$salt$hash", 2.8, "0", "steel", w=9, h=0.55, until="1.0"), T("which method?", 0, 1.5, "0", 0.6, "soft", until="1.0", d=10), T("yescrypt", 0, 0.0, "0.1", 1.0, "green", until="1.0"),
    T("two users, exactly the same hash", 0, 2.8, "1", 0.7, until="2.0"), T("no salt: a bad system", 0, 0.8, "1.1", 0.85, "red", until="2.0"),
    T("a colleague leaves today", 0, 2.8, "2", 0.7), B("$ sudo passwd -l ravi", 0, 0.8, "2.1", (9.8, 1.4, 0.9), "green", mono=True, hot=["2.1"]), T("+ SSH keys, + other logins", 0, -0.8, "2.1", 0.5, "amber", d=14)]),
  "Your turn. Question one. A hash begins with dollar Y. Which method is it? |Yescrypt, the slow one. Good.",
  "Question two. In a stolen list, two users have exactly the same hash. What does that tell you? |There was no salt. And both have the same password.",
  "Question three. A colleague leaves today. What do you do? |Lock the password. And don't forget the keys, and the other logins.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="hash", color="amber", at="0.1", lines=["one way,", "no way back"]), dict(big="salt", color="violet", at="0.2", lines=["different for", "every user"]), dict(big="slow", color="red", at="0.3", lines=["7 guesses, not", "half a million"]), dict(big="long", color="green", at="0.4", lines=["length makes", "it strong"])]),
  "Let us put it together. |Linux only stores a hash, and there's no way back. |Salt makes every hash different. |It's slow on purpose, against guessing. |And a long password makes guessing hopeless.",
  "Now do one thing for yourself. Is there a password that you use twice? Change one of them today.")
L.scene("end", "", dict(type="end", next="Reading rwx: who may do what"),
  "We've seen strange letters in front of every file. R, W, X, and some lines. They decide who may open the file shadow, and who may not. Now you'll learn to read them in one second. That's the next video. See you there.")
L.save()
