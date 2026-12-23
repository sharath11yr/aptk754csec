"""Linux 17 - Input, output and error: the three channels of every program, and the arrows that turn them."""
from lesson import Lesson
L = Lesson(__file__, "lx17", "The arrows > >> 2>", dict(
  title="> >> 2> : Input, Output and Error in Linux | Linux for Cyber Security 17",
  playlist="Linux for Cyber Security",
  description="""A company made a backup of its database every day. In fact, the program failed every day, and it even said so. But the error message went to a place where nobody saw it. Every program has three channels, and in this lesson you learn to turn them.

In this lesson:
- The three channels: 0 input, 1 output, 2 error
- > writes into a file, >> adds at the end
- Why > empties the file before the command even starts
- 2> sends the errors somewhere else
- 2>&1, and why the order matters
- /dev/null: the hole that swallows everything
- Real applications: containers that write their diary into two channels, the backup that failed in silence, and a log that nobody can empty
- Four common doubts, and three practice questions

Commands in this lesson: >, >>, <, 2>, 2>&1, /dev/null, set -o noclobber

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["ONE ARROW", "FILE GONE"], items=[dict(k="block", t=">", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400, h=1.1), dict(k="block", t=">>", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, h=1.1)]),
  tags=["linux", "redirection", "stdout stderr", "2>&1", "dev null", "linux commands", "linux for beginners", "append only log", "learn linux", "cyber security course"]))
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

prog = lambda t, x, y, at="0", s=(4.4, 2.6, 1.2), **k: B(t, x, y, at, s, "blue", mono=True, **k)
L.scene("hook", "", dict(type="stage", acc="red", items=[
    *[B(d, -6.6 + i * 3.3, 3.0, "0", (2.9, 1.3, 0.8), "steel", d=i * 6, sub="backup") for i, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"])], *[T("failed", -6.6 + i * 3.3, 1.8, "0.1", 0.5, "red", d=i * 5) for i in range(5)], B("error message", -3.6, 0.0, "0.2", (6.4, 1.2, 0.9), "red", hot=["0.2"]), W([[-0.3, 0.0, 0], [0.8, 0.2, 0.1], [2.0, 0.0, 0]], "0.2", "red", d=14), T("nobody", 4.0, 0.0, "0.2", 0.8, "soft", d=24), T("where do messages go?", 0, -1.8, "1.0", 0.65, "amber")]),
  "In twenty seventeen, a well known company lost data of its customers. They wanted to take the daily backup. |But it had failed, again and again. The program had even complained. |Only, the message never reached anybody.",
  "|So where does a program send its words? And who decides about that? You do, with one small arrow. But the same arrow can also empty your best file in a moment.")
L.scene("title", "", dict(type="title", text="Input, output, error", n=17, at="0.1"),
  "Lesson seventeen. |The three channels of every program.")
L.scene("three", "Three channels", dict(type="stage", acc="blue", items=[
    prog("program", 0, 2.0), dict(k="keys", pos=[-6.4, 1.9, 0], at="0.1", s=0.52), W([[-4.7, 2.0, 0], [-3.5, 2.2, 0.1], [-2.3, 2.0, 0]], "0.1", "white"), T("0  input", -6.6, 3.6, "0.1", 0.6), W([[2.3, 2.5, 0], [3.4, 2.8, 0.1], [4.4, 2.8, 0]], "0.2", "green"), B("1  output", 6.6, 2.8, "0.2", (4.2, 1.1, 0.9), "green", hot=["0.2"]), W([[2.3, 1.5, 0], [3.4, 1.1, 0.1], [4.4, 1.1, 0]], "0.3", "red"), B("2  error", 6.6, 1.1, "0.3", (4.2, 1.1, 0.9), "red", hot=["0.3"]),
    T("both end on your screen", 4.4, -0.8, "1.0", 0.55, "amber"), T("so they look the same", 4.4, -1.6, "1.0", 0.45, "soft", d=14)]),
  "When a program starts, it gets three open channels from the shell. |Zero is the input, normally your keyboard. |One is the output, the results. |And two is the error channel, for complaints.",
  ("Normally, |one and two both end on your screen. That's why you've never noticed that there are two. But they're two different pipes. And we can turn every one of them alone.", "0 = input    1 = output    2 = error"))
L.scene("one", "One arrow: into a file", dict(type="stage", acc="green", items=[
    B("$ ls > list.txt", 0, 3.4, "0", (8.4, 1.2, 0.9), "steel", mono=True), prog("ls", -5.6, 1.0, s=(3.4, 1.8, 1.0)), W([[-3.8, 1.0, 0], [-1.0, 1.6, 0.1], [2.4, 1.0, 0]], "0.1", "green"), B("list.txt", 5.0, 1.0, "0.1", (4.8, 1.8, 0.9), "green", mono=True, sub="the result is in here", hot=["0.1"]), T("the screen stays empty", 0, -0.7, "0.2", 0.55, "soft"), T("ls doesn't know it. The shell turned the channel", 0, -1.8, "1.1", 0.5, "amber")]),
  "We start with the output. L S, arrow, and a file name. |The arrow shows the way. The result doesn't go to the screen, it goes into the file. |And the screen stays empty.",
  "Who does this? Not L S. It knows nothing about it, and writes into channel one, as always. |The shell has turned the channel, before L S started. Keep this in mind. It explains everything that comes now.")
L.scene("danger", "The arrow that empties a file", dict(type="stage", acc="red", items=[
    B("$ sort names.txt > names.txt", 0, 3.4, "0", (12.4, 1.2, 0.9), "steel", mono=True), B("names.txt", -4.8, 1.4, "0", (5.4, 1.5, 0.9), "blue", mono=True, sub="200 names", until="0.1"), B("names.txt", -4.8, 1.4, "0.1", (5.4, 1.5, 0.9), "red", mono=True, sub="0 bytes", hot=["0.1"]), T("1  shell opens the file: empty", 3.6, 1.9, "0.1", 0.48, "red"), T("2  sort starts, and reads nothing", 3.6, 0.9, "0.2", 0.48, "amber"),
    B(">", -4.8, -1.0, "1.0", (3.4, 1.3, 0.9), "red", mono=True, sub="empty, then write", h=0.7), B(">>", 0.4, -1.0, "1.1", (3.6, 1.3, 0.9), "green", mono=True, sub="add at the end", hot=["1.1"], h=0.7), T("set -o noclobber", 6.0, -1.0, "1.2", 0.45, "blue", mono=True)]),
  "Look at this line. It should sort the names, and write them back. A very natural idea. But |the first thing that happens is, the shell opens the file for writing, and makes it empty. |Only then does sort start, and there's nothing left to read. Two hundred names are gone.",
  ("So remember. |One arrow makes the file empty first. |Two arrows add at the end, and what's there stays. |And this setting tells the shell, never write over an existing file with one arrow.", ">  new      >>  add"))
L.scene("err", "2> : turn the errors", dict(type="stage", acc="amber", items=[
    B("$ ls a.txt nothing > out.txt 2> err.txt", 0, 3.4, "0", (15.4, 1.2, 0.9), "steel", mono=True), prog("ls", -5.8, 1.0, s=(3.4, 2.2, 1.0)), W([[-4.0, 1.5, 0], [-1.4, 2.0, 0.1], [1.0, 1.8, 0]], "0.1", "green"), B("out.txt", 4.6, 1.8, "0.1", (7.0, 1.1, 0.9), "green", mono=True, sub="a.txt"), W([[-4.0, 0.5, 0], [-1.4, 0.0, 0.1], [1.0, 0.2, 0]], "0.2", "red"), B("err.txt", 4.6, 0.2, "0.2", (7.0, 1.1, 0.9), "red", mono=True, sub="cannot access 'nothing'", hot=["0.2"]),
    T("1>  and  >  are the same", 0, -1.7, "1.1", 0.6, "soft", mono=True)]),
  "Now both channels. We ask for one file that exists, and one that doesn't. |The good answer goes through channel one, into the first file. |The complaint goes through channel two, into the second one. That's the two in front of the arrow.",
  "And what about a normal arrow? There's a hidden one in front. |One arrow, and arrow without a number, are the same.")
L.scene("both", "2>&1, and why the order matters", dict(type="stage", acc="violet", items=[
    B("> all.txt  2>&1", -4.6, 3.2, "0", (7.4, 1.2, 0.9), "green", mono=True, h=0.55), T("1 -> file", -4.6, 1.9, "0.1", 0.55, "green"), T("2 -> where 1 goes: file", -4.6, 1.0, "0.2", 0.5, "green"), T("both in the file", -4.6, -0.2, "0.2", 0.65, "green", d=20), B("2>&1  > all.txt", 4.6, 3.2, "1.0", (7.4, 1.2, 0.9), "red", mono=True, h=0.55), T("2 -> where 1 goes: screen", 4.6, 1.9, "1.1", 0.5, "red"), T("1 -> file", 4.6, 1.0, "1.2", 0.55), T("errors on the screen", 4.6, -0.2, "1.2", 0.6, "red", d=14), T("&1 = the place where channel 1 goes now", 0, -1.7, "0.3", 0.5, "amber")]),
  "You'll see this strange thing everywhere. Two, arrow, and one. It's easy, if you read from left to right. |First, channel one goes to the file. |Then, two goes to the same place as one. |So both are in the file.",
  ("And now the other way round. |Two goes where one goes. At this moment, that's still the screen. |Then one is turned to the file. Two doesn't follow. It got the place, not the friend. So first the file, then the two.", "Read it from left to right"))
L.scene("null", "The hole: /dev/null", dict(type="stage", acc="blue", items=[
    B("$ find / -name a.txt 2> /dev/null", 0, 3.4, "0", (13.6, 1.2, 0.9), "steel", mono=True), prog("find", -5.8, 1.0, s=(3.8, 1.9, 1.0)), W([[-3.8, 1.4, 0], [-1.6, 1.9, 0.1], [0.8, 1.7, 0]], "0.1", "green"), T("the result: on the screen", 4.6, 1.7, "0.1", 0.5, "green"), W([[-3.8, 0.6, 0], [-1.6, 0.1, 0.1], [1.4, 0.2, 0]], "0", "red"), dict(k="block", t="/dev/null", pos=[4.4, 0.1, 0], size=[5.6, 1.4, 0.9], color="steel", at="0", mono=True, sub="nothing comes back"), B("$ sort < names.txt", 0, -1.6, "1.0", (8.4, 1.1, 0.9), "violet", mono=True, hot=["1.0"])]),
  "Do you remember find, with its hundreds of permission errors? Send channel two into dev null. It's a file that forgets everything that you write into it. |Only the real answer is left.",
  "And there's an arrow in the other direction, too. |With this one, the program reads its input from a file, and not from the keyboard. So channel zero can be turned as well.")

L.scene("app1", "Real application 1: the diary of a container", dict(type="stage", acc="blue", items=[
    B("nginx", -6.0, 1.9, "0", (4.0, 2.2, 1.1), "green", mono=True, sub="in a container"), B("access.log", -0.6, 2.8, "0.1", (4.6, 1.2, 0.9), "blue", mono=True, sub="-> /dev/stdout", hot=["0.1"]), B("error.log", -0.6, 1.0, "0.2", (4.6, 1.2, 0.9), "red", mono=True, sub="-> /dev/stderr", hot=["0.2"]), W([[1.8, 2.8, 0], [2.8, 2.7, 0.1], [3.8, 2.3, 0]], "0.3", "green"), W([[1.8, 1.0, 0], [2.8, 1.1, 0.1], [3.8, 1.5, 0]], "0.3", "red"), B("docker logs", 6.2, 1.9, "0.3", (4.6, 1.6, 0.9), "violet", mono=True), T("the container can go, the diary stays outside", 0, -1.0, "1.1", 0.55, "amber")]),
  "Application one. A web server writes a diary. In a container, that's a problem, because its files can disappear with it. So the makers of the N G I N X image did something clever. |The diary for visits is only a soft link to channel one. |The diary for errors is a link to channel two. |And Docker catches both channels.",
  ("The web server still thinks that it writes into two files. But every line comes out at the front, |where one tool collects it for hundreds of containers. You know both ideas already, the link and the channel.", "Channel 1: visits.   Channel 2: errors"))
L.scene("app2", "Real application 2: the backup that failed in silence", dict(type="stage", acc="red", items=[
    B("GitLab, 2017", -5.6, 3.2, "0", (5.6, 1.1, 0.9), "violet"), B("pg_dump", -5.6, 1.3, "0.1", (4.6, 1.5, 0.9), "red", mono=True, sub="wrong version: stops", hot=["0.1"]), W([[-3.2, 1.3, 0], [-2.4, 1.5, 0.1], [-1.6, 1.3, 0]], "0.2", "red"), B("e-mail", 0.2, 1.3, "0.2", (3.4, 1.5, 0.9), "amber", sub="with the error"), W([[2.0, 1.3, 0], [2.8, 1.5, 0.1], [3.6, 1.3, 0]], "0.3", "red"), B("rejected", 5.8, 1.3, "0.3", (4.2, 1.5, 0.9), "steel", sub="by the mail server", hot=["0.3"]), T("no message  is not  all is well", 0, -0.6, "1.0", 0.65, "amber"), T("backup.sh >> backup.log 2>&1", 0, -1.8, "1.1", 0.5, "green", mono=True)]),
  "Application two, the story from the beginning. It's GitLab, a big platform for programmers. They told everything openly, and everybody could learn from it. |The backup program had the wrong version, and stopped with an error. |The error was sent by e-mail. |But the mail server rejected these mails. So nobody knew.",
  ("What do we learn? |No message doesn't mean that everything's fine. So |write both channels into a log, check that the backup file is really there, and big enough, and try to restore it. And never send the errors of a backup to dev null.", "An error that nobody sees is the worst error"))
L.scene("app3", "Real application 3: a log that can only grow", dict(type="stage", acc="green", items=[
    B("$ > auth.log", -5.2, 3.0, "0.1", (5.4, 1.2, 0.9), "red", mono=True, hot=["0.1"]), T("the traces are gone", -5.2, 1.8, "0.1", 0.48, "red", d=12), B("$ sudo chattr +a auth.log", 3.4, 3.0, "1.0", (9.4, 1.2, 0.9), "green", mono=True, hot=["1.0"]), T(">>  works", 0.6, 1.5, "1.1", 0.7, "green", mono=True), T(">  Operation not permitted", 3.4, 0.4, "1.2", 0.55, "red", mono=True), T("root could take it away: so also send logs to another machine", 0, -1.6, "1.3", 0.45, "amber")]),
  "Application three, for defenders. After a break-in, many attackers want to remove their traces. |One arrow, and the diary of all logins is empty. It's a well known trick.",
  ("But Linux has an answer. |This switch, a for append, makes a file that can only grow. I tested it. |Two arrows, a new line at the end, that works. |One arrow, operation not permitted. Even deleting it is refused. |Root could take the switch away again. So good teams also send every line to another machine at once.", "+a: add yes, empty no"))

L.doubts(
  ("I used > and my file is empty!", [B("report.txt", -4.6, 2.6, "0", (5.8, 1.5, 0.9), "red", mono=True, sub="0 bytes"), T("no undo", -4.6, 1.2, "0.1", 0.7, "red"), T("take the backup", 4.4, 2.8, "0.2", 0.6, "green"), T("set -o noclobber", 4.4, 1.6, "0.3", 0.6, "blue", mono=True)], "red",
    ("I took one arrow, and my file is empty! |There's no undo. |Only a backup helps. |And this setting protects you the next time. Then the shell says, cannot overwrite existing file.", "")),
  ("Why do I still see errors with > ?", [B("$ ls nothing > out.txt", 0, 3.0, "0", (10.6, 1.2, 0.9), "steel", mono=True), T("cannot access 'nothing'", 0, 1.6, "0", 0.5, "red", mono=True, d=12), T("the arrow turned only channel 1", 0, 0.4, "0.1", 0.6, "amber"), T("add  2>&1", 0, -0.8, "0.2", 0.7, "green", mono=True)], "amber",
    ("Why do I still see the errors, although I've written the arrow? |Because it only turned channel one. |If you want both in the file, add two, arrow, and one.", "")),
  ("Can I see it AND save it?", [B("$ ls | tee list.txt", 0, 2.8, "0.1", (9.4, 1.3, 0.9), "blue", mono=True, hot=["0.1"]), T("screen", -3.6, 0.8, "0.2", 0.7, "green"), T("file", 3.6, 0.8, "0.2", 0.7, "green", d=10), T("tee -a  adds at the end", 0, -0.6, "0.3", 0.55, "soft")], "green",
    ("Can I see the result, and save it, too? Yes, |with tee. It's named after the letter T, like a pipe with two exits. |One to the screen, one to the file. |And with minus A, it adds at the end. The line in front of it is our next lesson.", "")),
  ("sudo and > : Permission denied. Why?", [B("$ sudo echo hi > /etc/x", 0, 3.0, "0", (11.0, 1.2, 0.9), "red", mono=True), T("sudo: only for echo", -4.6, 1.4, "0.1", 0.5), T("the arrow: your shell, without rights", 4.2, 1.4, "0.2", 0.45, "red"), B("$ echo hi | sudo tee /etc/x", 0, -0.4, "0.3", (12.4, 1.2, 0.9), "green", mono=True, hot=["0.3"])], "violet",
    ("I write sudo, and still get permission denied. Why? |Sudo is only for the command. |The file is opened by your own shell, and that has no special rights. |So let tee open the file, and give the rights to tee.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("add one line to notes.txt", 0, 2.8, "0", 0.75, until="1.0"), B('$ echo "milk" >> notes.txt', 0, 0.8, "0.1", (12.0, 1.5, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    B("$ cat a.txt b.txt > a.txt", 0, 2.6, "1", (11.6, 1.4, 0.9), "red", mono=True, until="2.0"), T("a.txt is emptied first", 0, 0.8, "1.1", 0.8, "red", until="2.0"),
    T("results in one file, errors in another", 0, 2.8, "2", 0.7), B("$ command > ok.txt 2> bad.txt", 0, 0.8, "2.1", (13.0, 1.5, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. You want to add one line to your notes. How many arrows? |Two. With one, all the other notes would be gone.",
  "Question two. What's wrong with this line? |The shell empties the first file before cat can read it. Write into a new file.",
  "Question three. Results in one file, errors in another one? |A normal arrow for the results. And for the errors, an arrow with a number two in front.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="0 1 2", color="blue", at="0.1", lines=["input, output,", "error"]), dict(big=">", color="red", at="0.2", lines=["empty first,", "then write"]), dict(big=">>", color="green", at="0.3", lines=["add at", "the end"]), dict(big="2>&1", color="violet", at="0.4", lines=["errors to the", "same place"])]),
  "Let us put it together. |Every program has three channels, input, output, and error. |One arrow makes the file empty, and then writes. |Two arrows add. |And two, arrow, and one, sends the errors to the same place.",
  "Now try it. Send a list into a file, and an error into another. And look with cat, what's in them.")
L.scene("end", "", dict(type="end", next="Pipes: why small tools beat big programs"),
  "We've sent the output of a program into a file. But what if we send it straight into another program? Then something wonderful happens. Small tools become a machine. That's the next video. See you there.")
L.save()
