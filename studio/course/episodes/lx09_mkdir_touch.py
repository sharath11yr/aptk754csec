"""Linux 09 - mkdir, touch and rmdir: what Linux writes into the list when something is made or removed."""
from lesson import Lesson
L = Lesson(__file__, "lx09", "mkdir, touch, rmdir", dict(
  title="mkdir, touch, rmdir: What Linux Writes When You Create Something | Linux for Cyber Security 09",
  playlist="Linux for Cyber Security",
  description="""A file with zero bytes tells a whole server to restart. How can an empty file say anything? In this lesson you make folders and files, and you see what Linux really writes on the disk.

In this lesson:
- mkdir: one new line in a list, and two entries inside
- mkdir -p: a whole path at once
- touch: why it makes a file, although its job is the time
- A file of zero bytes: what exists, and what does not
- rmdir: why it refuses, and why that is good
- Real applications: WordPress makes a folder for every month, a file that asks for a restart, and changed file times that a defender still finds
- Four common doubts, and three practice questions

Commands in this lesson: mkdir, mkdir -p, touch, rmdir, stat

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["0 BYTES", "SAY A LOT"], items=[dict(k="block", t="$ touch", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True), dict(k="block", t="0 bytes", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", mono=True, hot=["0"], hold=400)]),
  tags=["linux", "mkdir command", "touch command", "rmdir", "linux commands", "linux for beginners", "create file linux", "learn linux", "cyber security course"]))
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

rows = lambda x, y, names, at, w=5.0, c="blue", **k: [B(n, x, y - i * 1.2, at, (w, 0.95, 0.7), c, mono=True, d=i * 5, **k) for i, n in enumerate(names)]
L.scene("hook", "", dict(type="stage", acc="amber", items=[
    B("server", -4.8, 1.8, "0", (5.4, 3.0, 1.4), "blue"), B("reboot-required", 4.0, 2.4, "0.1", (7.2, 1.4, 0.9), "amber", mono=True, hot=["0.1"]), T("nobody reads what is in it", 4.0, 0.9, "0.2", 0.5, "soft"), T("please restart", -4.8, -0.6, "0.3", 0.7, "red"), T("it exists. That is the message", 0, -2.1, "1.1", 0.62, "green")]),
  "Somewhere on an Ubuntu server, |a tiny file appears. |Hardly anybody looks at what's written in it. And still, |the whole server gets restarted because of it. How can that be?",
  "Because sometimes, |a file says something just by being there. Today you'll make files and folders yourself, and you'll see what Linux really writes at that moment.")
L.scene("title", "", dict(type="title", text="mkdir, touch, rmdir", n=9, at="0.1"),
  "Lesson nine. |Make, touch, and remove.")
L.scene("mk", "mkdir: one new line", dict(type="stage", acc="green", items=[
    lap([cmd("mkdir shop", "0.1", p="$"), line("", "0.2"), cmd("ls", "1.0", p="$"), line("notes  photos  shop", "1.0", d=16, color="green", hl="1.0")], x=-3.6, s=1.1, fs=62), B("list of /home/asha", 5.2, 3.0, "0", (6.4, 0.9, 0.7), "amber"), *rows(5.2, 1.7, ["notes", "photos"], "0"), B("shop", 5.2, -0.7, "0.3", (5.0, 0.95, 0.7), "green", mono=True, hot=["0.3"]), T("new line", 5.2, -1.8, "0.3", 0.5, "green")]),
  "M K DIR means, make directory. Directory is only another word for folder. You type |M K DIR, a space, and the name, shop. Enter. |And Linux says nothing. Remember? No news is good news. What has happened? |In the list of your home, there's one new line.",
  "|And L S shows it. That's all that a new folder is, from outside. One more name in the list of its parent.")
L.scene("two", "Is a new folder empty?", dict(type="stage", acc="violet", items=[
    B("shop", 0, 3.0, "0", (6.6, 1.0, 0.8), "green", mono=True), B(".", -2.8, 1.2, "0.1", (4.4, 1.5, 0.9), "amber", mono=True, h=1.0, sub="itself", hot=["0.1"]), B("..", 2.8, 1.2, "0.2", (4.4, 1.5, 0.9), "blue", mono=True, h=1.0, sub="its parent", hot=["0.2"]),
    W([[5.0, 1.2, 0.2], [6.6, 1.9, 0.4], [5.6, 3.2, 0.3], [3.4, 3.0, 0.3]], "1.1", "blue", len=30), B("/home/asha", 0, -1.2, "1.0", (6.6, 1.1, 0.8), "steel", mono=True, until="1.0"), T("this is why  cd ..  works", 0, -0.9, "1.1", 0.65, "green")]),
  "And from inside? Is the new folder empty? Not quite. Linux writes two names into it, at once. |One dot, for the folder itself. |Two dots, for its parent.",
  "Now you understand something from lesson seven. When you type C D, two dots, |Linux just looks up this name, and finds the way back. No magic. It's written there since the first moment.")
L.scene("p", "A whole path at once", dict(type="stage", acc="blue", items=[
    B("mkdir 2026/12/photos", -3.6, 3.0, "0.1", (9.4, 1.1, 0.8), "red", mono=True, until="1.0"), T("No such file or directory", -3.6, 1.7, "0.2", 0.55, "red", until="1.0"), B("mkdir -p 2026/12/photos", -3.6, 3.0, "1.0", (9.8, 1.1, 0.8), "green", mono=True, hot=["1.0"]),
    *[B(n, 3.4 + i * 1.3, 1.6 - i * 1.6, a, (3.8, 1.1, 0.8), "blue", mono=True, d=i * 12) for i, (n, a) in enumerate([("2026", "1.1"), ("12", "1.1"), ("photos", "1.1")])], T("p = parents", -3.6, 0.4, "1.2", 0.75, "amber")]),
  "Now you want three folders, one in the other. |Year, month, photos. You type it in one line, and get |an error. No such file or directory. Of course. Linux wants to write a line into the folder twelve. But twelve doesn't exist yet.",
  ("|Add minus p, and it works. |Linux walks along the path, and makes every folder that's missing. |P stands for parents. And if they're all there already, it doesn't complain.", "mkdir -p = make the whole path"))
L.scene("touch", "touch: a strange name", dict(type="stage", acc="amber", items=[
    B("notes.txt", -4.8, 2.6, "0.1", (5.6, 1.4, 0.9), "blue", mono=True), T("last change", -4.8, 1.2, "0.1", 0.5, "soft"), G("Dec 20 09:14", -4.8, 0.2, "0.1", "steel", s=1.1, mono=True, until="0.2"), G("Dec 23 21:53", -4.8, 0.2, "0.2", "green", s=1.1, mono=True), T("the text stays the same", -4.8, -1.1, "0.3", 0.5, "green"),
    B("new.txt", 4.8, 2.6, "1.2", (5.6, 1.4, 0.9), "green", mono=True, hot=["1.2"]), T("not there?", 4.8, 1.2, "1.1", 0.55, "amber", until="1.2"), T("then make it, empty", 4.8, 1.2, "1.2", 0.55, "green"), T("0 bytes", 4.8, -0.2, "1.2", 0.9, "amber", d=12)]),
  "Now a file. The command is called touch. Why touch? Because its real job is something else. Every file |remembers the time of its last change. When you touch a file, |this time becomes now. |The text inside doesn't change. As if you only put your finger on it.",
  ("And what if there's |no file with this name? Then touch |makes a new one, empty. And because that's so handy, most people use it only for this.", "touch = set the time to now, or make an empty file"))
L.scene("zero", "What is a file with 0 bytes?", dict(type="stage", acc="green", items=[
    B("name", -5.6, 2.4, "0.1", (4.2, 1.5, 0.9), "blue", sub="in the folder's list", hot=["0.1"]), B("card", 0, 2.4, "0.2", (4.6, 1.5, 0.9), "violet", sub="owner, rights, times", hot=["0.2"]), B("content", 5.6, 2.4, "0.3", (4.2, 1.5, 0.9), "steel", sub="0 blocks on the disk", hot=["0.3"]),
    W([[-3.4, 2.4, 0], [-2.9, 2.6, 0.1], [-2.4, 2.4, 0]], "0.2", "green"), T("not yet", 5.6, 0.9, "0.3", 0.6, "red"), T("a book cover, with no pages", 0, -0.8, "1.1", 0.75, "amber")]),
  "Zero bytes. So does it exist at all? Yes. There's |a name in the list of the folder. And there's |a card for it, with owner, rights, and times. Only the third part is missing. |No content. Not one block on the disk is used for it.",
  "Think of |a book with a cover, a title and a number in the library, but no pages. You can find it, you can lend it. There's just nothing to read yet.")
L.scene("rm", "rmdir: the careful one", dict(type="stage", acc="red", items=[
    B("old", -4.8, 2.6, "0.1", (5.4, 1.4, 0.9), "steel", mono=True, sub="empty", until="0.2"), T("gone", -4.8, 2.6, "0.2", 0.9, "green", d=10), B("shop", 4.6, 2.8, "1.0", (6.4, 1.2, 0.9), "blue", mono=True), *rows(4.6, 1.5, ["orders.db"], "1.0", c="green"), T("Directory not empty", 4.6, 0.1, "1.1", 0.65, "red"), T("your safety belt", 0, -1.7, "1.2", 0.75, "green")]),
  "And how do you remove a folder? RM DIR. Remove directory. |This one is empty. RM DIR, old, and |it's gone.",
  ("But |here's a file inside. RM DIR says, |directory not empty, and does nothing. That's annoying? No. |It's a safety belt. This command can never delete your work. The dangerous one comes in lesson eleven.", "rmdir only removes empty folders"))

L.scene("app1", "Real application 1: a new folder every month", dict(type="stage", acc="blue", items=[
    B("WordPress", -5.4, 2.6, "0", (5.0, 1.5, 0.9), "blue"), B("cat.jpg", -5.4, 0.6, "0.1", (3.6, 1.1, 0.7), "green", mono=True), W([[-2.8, 2.6, 0], [-1.6, 2.9, 0.1], [-0.4, 2.8, 0]], "0.2", "amber"), B("uploads", 2.4, 3.0, "0", (5.0, 1.0, 0.8), "steel", mono=True), B("2026", 3.6, 1.6, "0.2", (3.8, 1.0, 0.8), "amber", mono=True), B("12", 4.8, 0.2, "0.2", (3.4, 1.0, 0.8), "amber", mono=True, d=12), G("cat.jpg", 6.0, -1.2, "0.3", "green", s=1.1, mono=True),
    T("programs may not start here", -2.4, -2.1, "1.1", 0.55, "red")]),
  "Where is this used? Application one. Millions of websites run with WordPress. |You upload a photo. Before it's stored, WordPress makes |a folder for the year, and a folder for the month, if they're not there yet. Exactly your minus p. |Then the photo goes in. So no folder gets too full.",
  ("And here's the security part. Strangers can write into this folder. That's why careful owners |tell the web server, never start a program from here. Photos, yes. Programs, no.", "Where strangers may write, nothing may start"))
L.scene("app2", "Real application 2: a file that asks for a restart", dict(type="stage", acc="amber", items=[
    B("update", -5.8, 2.6, "0.1", (3.8, 1.4, 0.9), "green", sub="a new kernel"), B("/run/reboot-required", 1.6, 2.6, "0.2", (8.4, 1.4, 0.9), "amber", mono=True, h=0.55, hot=["0.2"]), W([[-3.8, 2.6, 0], [-3.3, 2.8, 0.1], [-2.8, 2.6, 0]], "0.2", "green"), T("login: System restart required", 1.6, 0.8, "0.3", 0.55, "soft"), T("night tool: file there? restart", 1.6, -0.3, "0.4", 0.55, "blue"), B("memory", -5.8, 0.4, "1.1", (3.8, 1.3, 0.8), "violet"), T("after the restart it is gone", 0, -1.9, "1.2", 0.6, "green")]),
  "Application two, the file from the beginning. An Ubuntu server gets |a new kernel. It's on the disk, but the old one is still running. So the update |leaves this file. Reboot required. |At the login, people see a message. And |tools that work at night only ask, is this file there? If yes, restart.",
  ("And who deletes it? Nobody has to. It lies in slash run, and you know from lesson six, |run lives in the memory. |After the restart, it's gone by itself. Isn't that clever?", "Existing or not existing: that is the message"))
L.scene("app3", "Real application 3: the wrong time", dict(type="stage", acc="violet", items=[
    lap([cmd("stat login.php", "1.0", p="$"), line("Modify: 2020-01-01 10:00", "1.1", color="amber"), line("Change: 2026-12-23 21:59", "1.2", color="green", hl="1.2")], at="1", x=-3.0, s=1.2, fs=54), B("login.php", -4.6, 2.4, "0", (6.0, 1.5, 0.9), "red", mono=True, sub="changed last night", until="1.0"), G("2020", 2.4, 2.4, "0.1", "amber", s=1.6, mono=True, until="1.0"), T("looks old", 2.4, 0.8, "0.2", 0.75, "amber", until="1.0"),
    T("can be set", 6.2, 2.0, "1.1", 0.6, "amber"), T("the kernel's own time", 6.0, 0.7, "1.2", 0.48, "green"), T("they don't match", 6.0, -0.6, "1.3", 0.55, "red")]),
  "Application three. Touch can also set another time than now. And attackers know this. They change a file on a server, and then give it |a time from years ago, so that it |looks old, and nobody checks it. This trick is called timestomping.",
  ("How does a defender see it? |With the command stat. The first time can be set by anybody who owns the file. But there's a second one, the change time. |That one is written by the kernel, at the moment when the card was touched. |Six years between them? Now she knows where to look.", "Modify can be set. Change is written by the kernel"))

L.doubts(
  ("mkdir says: File exists", [B("mkdir shop", -4.6, 2.4, "0", (6.0, 1.4, 0.9), "steel", mono=True), T("File exists", -4.6, 1.0, "0", 0.7, "red", d=10), B("shop", 4.4, 2.4, "0.1", (5.2, 1.4, 0.9), "blue", mono=True, hot=["0.1"]), T("a name only once in a list", 0, -0.7, "0.2", 0.65, "green")], "red",
    ("M K DIR says, file exists. But I want a folder! |There's already something with this name. A folder or a file, it doesn't matter. |In one list, every name can only be there once.", "")),
  ("I typed a space, and got two folders", [B("mkdir my shop", -4.2, 2.6, "0", (7.0, 1.3, 0.9), "red", mono=True), B("my", -5.8, 0.6, "0.1", (3.2, 1.2, 0.8), "blue", mono=True), B("shop", -2.4, 0.6, "0.1", (3.2, 1.2, 0.8), "blue", mono=True, d=6), B('mkdir "my shop"', 4.6, 2.6, "0.2", (7.4, 1.3, 0.9), "green", mono=True, hot=["0.2"]), B("my shop", 4.6, 0.6, "0.2", (4.4, 1.2, 0.8), "green", mono=True, d=10)], "amber",
    ("I wanted one folder, my shop. But I got |two. You know why. A space cuts. |With quotation marks, it's one name. But you can also use it. Three names in one line make three folders.", "")),
  ("Why no .txt needed?", [B("notes", -5.0, 2.4, "0.1", (4.6, 1.4, 0.9), "blue", mono=True), B("notes.txt", 0.4, 2.4, "0.1", (4.8, 1.4, 0.9), "blue", mono=True, d=6), B("notes.jpg", 5.8, 2.4, "0.1", (4.6, 1.4, 0.9), "blue", mono=True, d=12), T("all three: an empty file", 0, 0.8, "0.2", 0.65, "amber"), T("$ file photo   looks inside", 0, -0.9, "0.3", 0.65, "green", mono=True)], "blue",
    ("Do I have to write dot T X T? No. |For the kernel, these are only names. |All three are the same, an empty file. The ending helps you, and your programs. |If you want to know what's really inside, the command file looks into it.", "")),
  ("Permission denied", [B("mkdir /etc/shop", -4.4, 2.4, "0", (7.2, 1.4, 0.9), "red", mono=True), T("Permission denied", -4.4, 1.0, "0", 0.6, "red", d=10), B("list of /etc", 4.6, 2.4, "0.1", (5.6, 1.4, 0.9), "amber", sub="only root may write", hot=["0.1"]), T("new name = writing into the list", 0, -0.8, "0.2", 0.6, "green")], "violet",
    ("Why does Linux say, permission denied? You want to make a folder in E T C. |This list belongs to root. |And to make something new, you have to write into the list of the parent. At home, you may. Here, you may not.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    B("music / rock / old", 0, 2.6, "0", (9.0, 1.3, 0.9), "blue", mono=True, until="1.0"), B("$ mkdir -p music/rock/old", 0, 0.4, "0.1", (11.0, 1.4, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    B("$ touch notes.txt", 0, 2.6, "1", (9.0, 1.3, 0.9), "steel", mono=True, until="2.0"), T("the text stays", 0, 0.8, "1.1", 0.9, "green", until="2.0"), T("only the time is new", 0, -0.6, "1.1", 0.6, "amber", until="2.0", d=10),
    lap([cmd("rmdir shop", "2", p="$"), line("Directory not empty", "2", d=20, color="red"), cmd("ls -a shop", "2.1", p="$"), line(".  ..  .config", "2.1", d=24, color="green", hl="2.1")], at="2", x=0, s=1.2, fs=62)]),
  "Your turn. Question one. You need three folders, one in the other. What do you type? |M K DIR, minus p, and the whole path.",
  "Question two. A file is full of text, and you touch it. What happens to the text? |Nothing. Only the time is new.",
  "Question three. L S shows nothing in this folder, but RM DIR says, not empty. Why? |A hidden file! Lesson eight. L S, minus a.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="mkdir", color="green", at="0.1", lines=["a new line in the", "parent's list"]), dict(big="-p", color="blue", at="0.2", lines=["the whole path"]), dict(big="touch", color="amber", at="0.3", lines=["time = now, or", "an empty file"]), dict(big="rmdir", color="red", at="0.4", lines=["only when", "it is empty"])]),
  "Let us put it together. |M K DIR writes a new line into the list of the parent. |Minus p makes the whole path. |Touch sets the time to now, or makes an empty file. |And RM DIR only removes what's really empty.",
  "Now build a small tree on your own machine, look at it with L S, and take it away again.")
L.scene("end", "", dict(type="end", next="cp and mv: what really moves on the disk"),
  "You can build now. But here's a question. You copy a big film, and it takes a minute. You move it, and it's done before you can blink. Why? That's the next video. See you there.")
L.save()
