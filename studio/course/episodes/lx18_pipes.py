"""Linux 18 - Pipes: how small programs become one machine."""
from lesson import Lesson
L = Lesson(__file__, "lx18", "Pipes", dict(
  title="Linux Pipes: How Small Tools Beat Big Programs | Linux for Cyber Security 18",
  playlist="Linux for Cyber Security",
  description="""Who tried to break into this server last night, and how often? No special program is needed. Five tiny tools, connected with one small sign, give the answer in a moment.

In this lesson:
- What the bar | really does: channel 1 of the left, channel 0 of the right
- Both programs run at the same time
- The pipe is a small piece of memory: what happens when it is full, or empty
- Build a long line step by step
- Why errors don't go through the pipe
- When a program doesn't listen: xargs
- Real applications: the list of attackers, a backup that says "all right" and is empty, and a server that notices when you pipe it into bash
- Four common doubts, and three practice questions

Commands in this lesson: |, xargs, set -o pipefail

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["SMALL TOOLS", "BIG ANSWER"], items=[dict(k="block", t="grep", pos=[-5.6, -0.9, 0], size=[4.0, 1.8, 0.9], color="blue", at="0", mono=True), dict(k="block", t="|", pos=[-2.8, -0.9, 0], size=[1.0, 1.8, 0.9], color="amber", at="0", mono=True, hot=["0"], hold=400), dict(k="block", t="sort", pos=[0, -0.9, 0], size=[4.0, 1.8, 0.9], color="green", at="0", mono=True), dict(k="block", t="|", pos=[2.8, -0.9, 0], size=[1.0, 1.8, 0.9], color="amber", at="0", mono=True, hot=["0"], hold=400), dict(k="block", t="uniq", pos=[5.6, -0.9, 0], size=[4.0, 1.8, 0.9], color="violet", at="0", mono=True)]),
  tags=["linux", "linux pipes", "pipe command", "xargs", "pipefail", "log analysis", "linux commands", "linux for beginners", "learn linux", "cyber security course"]))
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

def pipe(x0, x1, y, at="0", c="amber", **k): return W([[x0, y, 0], [(x0 + x1) / 2, y + 0.12, 0.1], [x1, y, 0]], at, c, r=0.1, **k)
L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("auth.log", -5.6, 2.9, "0", (5.4, 1.4, 0.9), "steel", mono=True, sub="516 lines from last night"), T("who tried to get in?  how often?", 3.4, 2.9, "0.1", 0.55, "amber"), *[B(t, -6.4 + i * 3.2, 0.9, "0.2", (2.6, 1.1, 0.8), c, mono=True, d=i * 6) for i, (t, c) in enumerate([("grep", "blue"), ("grep", "blue"), ("sort", "green"), ("uniq", "violet"), ("sort", "green")])], *[pipe(-5.0 + i * 3.2, -4.8 + i * 3.2, 0.9, "0.2", d=i * 6 + 6) for i in range(4)], T("412  203.0.113.7", 0, -0.7, "1.0", 0.8, "red", mono=True), T(" 96  198.51.100.23", 0, -1.7, "1.0", 0.6, "amber", mono=True, d=10)]),
  "This is the diary of all logins on a server. More than five hundred lines, only from last night. |Who tried to get in, and how often? |Five tiny programs in a row, connected with one little sign.",
  "|And there's the answer. One address tried it four hundred and twelve times. Nobody has written a program for this question. We've just built it, in one line.")
L.scene("title", "", dict(type="title", text="Pipes", n=18, at="0.1"),
  "Lesson eighteen. |Pipes. How small programs become one machine.")
L.scene("idea", "The idea: a garden hose", dict(type="stage", acc="amber", items=[
    T("1964", -6.2, 3.3, "0.1", 1.0, "amber"), B("programs like a garden hose", 1.6, 3.3, "0.1", (10.4, 1.3, 0.9), "green", hot=["0.1"]), T("1973", -6.2, 1.5, "0.2", 1.0, "amber"), B("pipes in Unix", 1.6, 1.5, "0.2", (10.4, 1.3, 0.9), "blue"), *[B(t, -5.2 + i * 5.2, -0.6, "1.0", (4.0, 1.2, 0.9), "violet", d=i * 8) for i, t in enumerate(["one tool", "one job", "do it well"])], T("and let them work together", 0, -1.9, "1.1", 0.55, "amber")]),
  "The idea is older than Unix. |In nineteen sixty four, Doug McIlroy wrote that programs should be connected like a garden hose. Need another piece? Screw it on. |Nine years later, Ken Thompson built it into Unix.",
  "And it changed how people think about programs. |One tool does one job, and does it well. |And then you connect them. You don't need a program for every question. You need a few good pieces.")
L.scene("what", "What the bar really does", dict(type="stage", acc="blue", items=[
    B("$ ls | wc -l", 0, 3.5, "0", (7.4, 1.1, 0.9), "steel", mono=True), B("ls", -5.4, 1.4, "0", (3.6, 1.8, 1.0), "blue", mono=True), B("wc -l", 5.4, 1.4, "0", (3.6, 1.8, 1.0), "green", mono=True, sub="counts lines"), T("channel 1", -2.4, 2.3, "0.1", 0.42, "blue"), T("channel 0", 2.4, 2.3, "0.2", 0.42, "green"), pipe(-3.5, 3.5, 1.4, "0.1", hot=["0.1"]), T("no file, no disk: only memory", 0, -0.2, "1.0", 0.55, "amber"), T("neither of them knows it", 0, -1.5, "1.1", 0.55, "soft")]),
  "What does the little bar do? You know the channels now. It takes |channel one of the left program, the output, and connects it with |channel zero of the right one, the input. L S writes names, and W C counts lines. So you know how many files are here.",
  ("|There's no file in between, and no disk. The text runs through a piece of memory. |And neither of the two knows about it. L S writes as always, W C reads as always. The shell has connected them.", "a | b :  output of a = input of b"))
L.scene("same", "Both run at the same time", dict(type="stage", acc="green", items=[
    B("sleep 2", -4.8, 3.0, "0.1", (4.4, 1.2, 0.9), "blue", mono=True), pipe(-2.5, 2.5, 3.0, "0.1"), B("sleep 2", 4.8, 3.0, "0.1", (4.4, 1.2, 0.9), "green", mono=True), T("4 seconds?", -4.0, 1.6, "0.1", 0.65, "soft", until="0.2"), T("2.0 seconds", 0, 1.6, "0.2", 0.85, "green"),
    *[dict(k="block", t="", size=[0.85, 0.85, 0.6], pos=[-6.5, -0.4, 0], at="1.0", d=i * 14, color="amber", to=[dict(at="1.0", d=i * 14 + 6, pos=[6.5 - i * 1.0, -0.4, 0], len=34)]) for i in range(5)], T("the first line arrives while the left one still works", 0, -1.8, "1.1", 0.5, "soft")]),
  "And now something that surprises many people. Two programs, each one waits two seconds. |So together it's four seconds, right? No. |Two. Both start at the same time, and run side by side.",
  ("It's like |a kitchen. The first person washes the vegetables, the second one cuts them. The second doesn't wait until all of them are clean. |So the first results are there, while the left program is still reading a huge file.", "Not one after the other. Side by side"))
L.scene("full", "When the pipe is full, or empty", dict(type="stage", acc="amber", items=[
    B("fast", -6.0, 2.2, "0", (3.6, 1.7, 1.0), "blue"), B("slow", 6.0, 2.2, "0", (3.6, 1.7, 1.0), "green"), dict(k="block", t="", pos=[0, 2.2, 0], size=[7.4, 1.3, 0.6], color="amber", glass=True, at="0"), *[B("", -3.0 + i * 1.0, 2.2, "0.1", (0.8, 0.8, 0.5), "amber", d=i * 5) for i in range(7)], T("65,536 bytes", 0, 3.5, "0.1", 0.55, "amber"), T("full: the left one waits", -3.8, 0.4, "0.2", 0.5, "red"), T("empty: the right one waits", 3.8, 0.4, "0.3", 0.5, "red"), T("$ yes | head -n 1", 0, -1.0, "1.0", 0.6, mono=True), T("head leaves: yes is stopped", 0, -1.9, "1.1", 0.5, "green")]),
  "But what if the left one is much faster? The pipe is a small piece of memory. |On Linux, normally sixty four kilobytes. |Is it full? Then the kernel lets the left program sleep. |Is it empty? Then the right one sleeps. So a file of a hundred gigabytes can run through, and needs nearly no memory.",
  "And what if the right one doesn't want any more? |Yes writes the letter Y without an end. Head takes one line, and leaves. |At the next word, the kernel stops the left program, too. Nobody writes into a pipe without a reader.")
L.scene("build", "Build it step by step", dict(type="stage", acc="violet", items=[
    lap([cmd('grep "Failed" auth.log', "0.1", p="$"), line("...Failed password... 203.0.113.7", "0.1", d=16), cmd('... | grep -o "from [0-9.]*"', "0.2", p="$"), line("from 203.0.113.7", "0.2", d=16, color="amber"), cmd("... | sort | uniq -c", "0.3", p="$"), line("412 from 203.0.113.7", "0.3", d=16, color="green"), cmd("... | sort -nr | head -3", "0.4", p="$")], x=-2.8, s=1.28, fs=44), *[T(t, 6.3, 3.3 - i * 1.1, a, 0.42, c) for i, (t, a, c) in enumerate([("only the failed ones", "0.1", "white"), ("only the address", "0.2", "amber"), ("count the same ones", "0.3", "green"), ("biggest first", "0.4", "violet")])], T("arrow up, and add one piece", 5.9, -1.4, "1.0", 0.4, "soft")]),
  "Nobody writes a long line in one go. Watch how it's built. |First, only the lines with a failed login. Look at it. Good. |Then cut out only the address. |Then sort, so that the same ones stand together, and count them. |Then the biggest first, and only the top three.",
  ("|Arrow up, add one piece, look again. If something's wrong, you see at once which piece it was. We'll learn grep, sort and uniq in the next two lessons.", "One piece, one look, next piece"))

L.scene("app1", "Real application 1: the list of attackers", dict(type="stage", acc="red", items=[
    B("server", -6.2, 2.6, "0", (3.8, 1.5, 1.0), "blue"), pipe(-4.1, -2.5, 2.6, "0.1"), B("count", -0.6, 2.6, "0.1", (3.6, 1.5, 1.0), "green", sub="failed logins"), pipe(1.4, 3.0, 2.6, "0.2"), B("block", 5.2, 2.6, "0.2", (4.0, 1.5, 1.0), "red", sub="this address", hot=["0.2"]), T("412 tries in one night", 0, 0.8, "0.1", 0.65, "red", d=14), B("fail2ban", 0, -0.8, "1.0", (5.4, 1.2, 0.9), "violet", mono=True, sub="the same idea, day and night", hot=["1.0"])]),
  "Application one, our example, but for real. Every server on the internet gets such visits, day and night. |You count the failed logins for every address. |And whoever tries hundreds of times gets a closed door.",
  ("|A program called fail to ban does the same, all the time. It reads the diary, counts, and blocks an address for a while. And now you understand its heart. It reads lines, counts, and decides.", "Read, count, decide"))
L.scene("app2", "Real application 2: the backup that says: all right", dict(type="stage", acc="amber", items=[
    B("tar", -5.6, 2.8, "0", (4.0, 1.5, 0.9), "red", mono=True, sub="error: folder missing", hot=["0.1"]), pipe(-3.4, -1.6, 2.8, "0"), B("gzip", 0.6, 2.8, "0", (4.0, 1.5, 0.9), "green", mono=True, sub="fine"), W([[2.8, 2.8, 0], [3.5, 2.9, 0.1], [4.2, 2.8, 0]], "0.2", "green"), B("bad.tgz", 6.2, 2.8, "0.2", (3.8, 1.5, 0.9), "steel", mono=True, sub="45 bytes"), T("result: 0 = all right", 0, 0.9, "0.3", 0.75, "red"), B("set -o pipefail", 0, -0.7, "1.1", (8.0, 1.3, 0.9), "green", mono=True, hot=["1.1"]), T("one fails: the whole line fails", 0, -2.0, "1.1", 0.5, "green", d=14)]),
  "Application two. A backup script packs a folder, and sends it through a pipe into a program that makes it smaller. I tested what happens |if the folder is missing. The left program fails. But the right one is happy, and |writes a file with forty five bytes. And the result of the whole line is? |Zero, all right!",
  ("Because the shell only asks the last program in the row. This is a very common mistake in backup scripts. |One line at the top of a bash script repairs it. Now the whole line fails, as soon as one piece fails.", "Only the last one is asked. pipefail asks all"))
L.scene("app3", "Real application 3: the server that notices", dict(type="stage", acc="violet", items=[
    B("$ curl ... | bash", 0, 3.4, "0", (8.6, 1.2, 0.9), "red", mono=True), B("web server", -5.6, 1.4, "0.1", (4.6, 1.3, 0.9), "steel"), pipe(-3.1, 2.9, 1.4, "0.1", "amber"), B("bash", 5.4, 1.4, "0.1", (4.4, 1.3, 0.9), "blue", mono=True, sub="runs line 1, waits"), T("full pipe: the reading stops", 0, 0.3, "0.2", 0.5, "amber"), T('"ah, nobody is looking"', -4.4, -0.7, "0.3", 0.5, "red"), B("save it   >   read it   >   run it", 0, -2.0, "1.1", (11.6, 1.1, 0.9), "green", hot=["1.1"])]),
  "Application three is a really clever trick. Some guides say, get this script from the internet, and pipe it into bash. |Bash works on the first line, while the rest is still coming. If it's slow, the pipe gets full, |and the reading stops for a moment. |A bad server can measure this, and it knows, this isn't a person who reads, it's a shell. Then it sends other lines.",
  ("So you look at the page in your browser, and it's harmless. But your shell gets something else. Researchers have shown it. |So save the script in a file, read this file, and only then run it.", "What you read must be what you run"))

L.doubts(
  ("Do errors go through the pipe, too?", [B("a", -5.6, 2.4, "0", (3.4, 1.7, 0.9), "blue", mono=True), pipe(-3.8, 3.8, 2.8, "0.1", "green"), B("b", 5.6, 2.4, "0", (3.4, 1.7, 0.9), "green", mono=True), W([[-3.8, 2.0, 0], [-2.6, 1.0, 0.1], [-1.4, 0.4, 0]], "0.1", "red"), T("errors: on the screen", 1.6, 0.4, "0.1", 0.55, "red"), T("a 2>&1 | b    both", 0, -0.9, "0.2", 0.65, "amber", mono=True)], "blue",
    ("Do errors go through the pipe? No. |Only channel one. Channel two goes to the screen, past the pipe. |If you need both, write two, arrow, and one, before the bar.", "")),
  ("Pipe or arrow: what is the difference?", [B("ls > wc", -4.6, 2.6, "0.1", (6.4, 1.5, 0.9), "red", mono=True, sub="makes a FILE with the name wc", hot=["0.1"]), B("ls | wc", 4.6, 2.6, "0.2", (6.4, 1.5, 0.9), "green", mono=True, sub="starts the PROGRAM wc", hot=["0.2"]), T(">  into a file       |  into a program", 0, 0.4, "0.3", 0.55, "amber")], "red",
    ("What's the difference between the pipe and the arrow? |With the arrow, you get a file with the name W C. |With the pipe, the program W C is started. |So, arrow to a file, bar to a program.", "")),
  ("I pipe names into rm, and nothing happens", [B("echo a.txt | rm", -4.4, 2.8, "0", (7.0, 1.3, 0.9), "red", mono=True), T("rm doesn't read channel 0", -4.4, 1.5, "0.1", 0.45, "red"), B("... | xargs ls -l", 4.4, 2.8, "0.2", (7.0, 1.3, 0.9), "green", mono=True, hot=["0.2"]), T("puts the names behind the command", 4.4, 1.5, "0.2", 0.4, "green"), T("find ... -print0 | xargs -0", 0, -0.2, "0.3", 0.6, "amber", mono=True)], "amber",
    ("I pipe names into a command, and it doesn't care! |Some programs never read channel zero. They want the names behind the command. |X args does that. It takes the lines, and puts them there. |If names can have a space, use this pair with a zero.", "")),
  ("cat file | grep: is this wrong?", [B("cat a.txt | grep hi", 0, 2.8, "0", (9.4, 1.2, 0.9), "steel", mono=True), B("grep hi a.txt", 0, 1.0, "0.1", (9.4, 1.2, 0.9), "green", mono=True), T("the same answer, one program less", 0, -0.4, "0.1", 0.55, "green", d=12), T("not wrong, only longer", 0, -1.5, "0.2", 0.5, "soft")], "green",
    ("People laugh about cat with a pipe and grep. Is it wrong? |Grep can open the file itself. So you save one program. |But it's not wrong. For building step by step, it's even handy.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("how many files are in /etc ?", 0, 2.8, "0", 0.75, until="1.0"), B("$ ls /etc | wc -l", 0, 0.8, "0.1", (9.4, 1.5, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    T("a very long list: read it page by page", 0, 2.8, "1", 0.7, until="2.0"), B("$ ls -l /usr/bin | less", 0, 0.8, "1.1", (11.4, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    B("false | true", 0, 2.8, "2", (7.4, 1.4, 0.9), "steel", mono=True), T("result: all right?", 0, 1.4, "2", 0.6, d=10), T("yes. pipefail would say no", 0, 0.0, "2.1", 0.75, "red")]),
  "Your turn. Question one. How many things are in the folder E T C? |L S, bar, W C, minus L.",
  "Question two. A list is too long for your screen. |Send it into less. Now you can scroll and search.",
  "Question three. The left program fails, the right one works. What does the shell say? |All right! Unless pipe fail is switched on.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="a | b", color="blue", at="0.1", lines=["output of a =", "input of b"]), dict(big="both", color="green", at="0.2", lines=["run at", "the same time"]), dict(big="64 KB", color="amber", at="0.3", lines=["full or empty:", "one waits"]), dict(big="pipefail", color="red", at="0.4", lines=["ask all,", "not the last"])]),
  "Let us put it together. |The bar connects the output of one program with the input of the next. |Both run at the same time. |The pipe is small, so the faster one waits. |And pipe fail tells you when one of them failed.",
  "Now build your own line. Start with one piece, look at it, and add the next one.")
L.scene("end", "", dict(type="end", next="grep: find one line in a million"),
  "You've seen the first piece of our machine a few times today. It reads a million lines, and gives you the one that you need. It's the most used tool in security work. That's the next video. See you there.")
L.save()
