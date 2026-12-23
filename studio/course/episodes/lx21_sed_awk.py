"""Linux 21 - sed and awk: change text while it flows, and calculate with columns."""
from lesson import Lesson
L = Lesson(__file__, "lx21", "sed and awk", dict(
  title="sed and awk: Change and Calculate Text | Linux for Cyber Security 21",
  playlist="Linux for Cyber Security",
  description="""You have to give a log file to somebody else, but there are thousands of private addresses in it. One line hides them all. Another line tells you which computer carried the most data out of the building. Two tools from the seventies, and still used every day.

In this lesson:
- sed: s, slash, old, slash, new
- Why the letter g changes everything
- Print or delete lines with sed
- Change a file with -i, and keep a copy
- awk: $1, $2, and what a line looks like to it
- Conditions, sums and counters
- grep, sed or awk: which one when?
- Real applications: hide addresses in a log, who sent the most data out, and the same change on a hundred servers
- Four common doubts, and three practice questions

Commands in this lesson: sed s///, sed -n, sed -i.bak, awk

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["CHANGE 1,000", "LINES AT ONCE"], items=[dict(k="block", t="sed", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="blue", at="0", mono=True, h=1.0), dict(k="block", t="awk", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400, h=1.0)]),
  tags=["linux", "sed command", "awk command", "text processing", "log analysis", "data exfiltration", "linux for beginners", "linux commands", "learn linux", "cyber security course"]))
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
col = lambda ts, x, y, at="0", c="steel", w=4.4, step=5, dy=0.95, **k: [row(t, y - i * dy, at, c, x=x, w=w, d=i * step, **k) for i, t in enumerate(ts)]

L.scene("hook", "", dict(type="stage", acc="amber", items=[
    *[row(f"{ip}  GET /page", 3.2 - i * 1.0, "0", "steel", x=-4.2, w=8.0, d=i * 4, h=0.46) for i, ip in enumerate(["203.0.113.77", "198.51.100.23", "192.0.2.145"])], T("private!", -4.2, -0.3, "0.1", 0.7, "red"), W([[0.1, 2.2, 0], [0.5, 2.3, 0.1], [0.9, 2.2, 0]], "1.0", "amber"), *[row(f"{ip}  GET /page", 3.2 - i * 1.0, "1.0", "green", x=5.0, w=7.6, d=i * 6, h=0.46) for i, ip in enumerate(["203.0.113.0", "198.51.100.0", "192.0.2.0"])], T("one line of typing", 5.0, -0.3, "1.1", 0.6, "green")]),
  "Another company wants to help you with a problem, and asks for your log. But in every line, there's the address of a visitor. |That's private. You can't just give it away. And there are fifty thousand lines.",
  "Do you change them by hand? |Look. The last part of every address is now a zero. |One line of typing, and it was done in a moment.")
L.scene("title", "", dict(type="title", text="sed and awk", n=21, at="0.1"),
  "Lesson twenty one. |Sed and awk. Change text, and calculate with it.")
L.scene("sed", "sed: old, new", dict(type="stage", acc="blue", items=[
    *[B(t, x, 3.0, a, (w, 1.5, 0.9), c, mono=True, sub=u, hot=[a], h=0.85) for t, x, w, a, c, u in [("s", -6.6, 2.4, "0.1", "blue", "substitute"), ("/", -4.7, 1.0, "0.1", "steel", ""), ("cat", -2.4, 3.2, "0.2", "red", "old"), ("/", -0.1, 1.0, "0.2", "steel", ""), ("dog", 2.2, 3.2, "0.3", "green", "new"), ("/", 4.5, 1.0, "0.3", "steel", "")]], row("the cat is here", 0.8, "1.0", "red", x=-4.6, w=7.0, h=0.5), W([[-1.0, 0.8, 0], [0, 0.9, 0.1], [1.0, 0.8, 0]], "1.1", "amber"), row("the dog is here", 0.8, "1.1", "green", x=4.6, w=7.0, h=0.5), T("sed = stream editor: it changes the text while it flows", 0, -1.2, "1.2", 0.5, "soft")]),
  "Sed first. Its most important sentence has three parts. |S, for substitute, that means, put something else in its place. |Then the old text. |Then the new one. Between them, there are slashes, like small walls.",
  ("|The line comes in, |and goes out changed. |Sed means stream editor. It doesn't open a window. It changes the text while it flows past, line by line. The file itself stays as it was.", "sed 's/old/new/'"))
L.scene("g", "The letter g", dict(type="stage", acc="green", items=[
    row("a a a", 3.2, "0", "steel", w=5, h=0.6), B("s/a/b/", -4.6, 1.6, "0.1", (5.4, 1.2, 0.9), "red", mono=True), T("b a a", -4.6, 0.3, "0.1", 1.0, "red", mono=True, d=12), T("only the first in every line", -4.6, -0.9, "0.1", 0.42, "soft", d=20), B("s/a/b/g", 4.6, 1.6, "1.0", (5.4, 1.2, 0.9), "green", mono=True, hot=["1.0"]), T("b b b", 4.6, 0.3, "1.0", 1.0, "green", mono=True, d=12), T("g = global, all of them", 4.6, -0.9, "1.0", 0.42, "soft", d=20)]),
  "There's one trap. Three times the letter A in one line. |Without anything behind the last slash, sed only changes the first one, and goes to the next line.",
  ("|With a G at the end, for global, it changes all of them. If somebody hides private data, and forgets this letter, half of it is still there. So always look at the result.", "g = every one in the line"))
L.scene("more", "Print, delete, and change the file", dict(type="stage", acc="violet", items=[
    B("sed -n '2,3p'", -5.7, 2.8, "0.1", (5.1, 1.5, 0.9), "blue", mono=True, sub="show only lines 2 to 3", hot=["0.1"], h=0.55), B("sed '/asha/d'", 0, 2.8, "0.2", (5.1, 1.5, 0.9), "red", mono=True, sub="drop lines with asha", hot=["0.2"], h=0.55), B("sed -i.bak ...", 5.7, 2.8, "1.0", (5.1, 1.5, 0.9), "green", mono=True, sub="change the file itself", hot=["1.0"], h=0.55), T("config        config.bak", 5.4, 1.2, "1.1", 0.45, "amber", mono=True), T("new               old", 5.4, 0.5, "1.1", 0.42, "soft"), T("without -i: only the screen changes", 0, -1.4, "1.2", 0.55, "green")]),
  "Sed can do two more useful things. |Show only some lines, here from two to three. That's nice for a long file. |And drop lines that have a word in them.",
  ("And |with I, in place, it changes the file itself. If you write an ending behind it, |sed keeps the old file under this name. |So first try it without I, look at the screen, and then, with a copy, for real.", "First look, then -i.bak"))
L.scene("awk", "awk: a line is a row of columns", dict(type="stage", acc="amber", items=[
    *[B(t, -6.0 + i * 4.0, 3.0, "0", (3.6, 1.2, 0.9), "steel", mono=True, d=i * 5, h=0.5) for i, t in enumerate(["203.0.113.7", "/film.mp4", "200", "5120"])], *[T(f"${i + 1}", -6.0 + i * 4.0, 1.7, "0.1", 0.9, "amber", mono=True, d=i * 8) for i in range(4)], T("$0 = the whole line        many spaces are no problem", 0, 0.5, "0.2", 0.48, "soft"), B("awk '{print $1, $4}'", 0, -0.9, "1.0", (10.0, 1.2, 0.9), "green", mono=True, hot=["1.0"]), T("203.0.113.7  5120", 0, -2.1, "1.0", 0.6, "green", mono=True, d=14)]),
  "Now awk. The name comes from three people, Aho, Weinberger, and Kernighan. When awk sees a line, it cuts it into columns by itself. |Dollar one, dollar two, dollar three, dollar four. |And it doesn't matter how many spaces are between them.",
  ("So, |print column one and column four. The curly brackets say, do this with every line. That's easier than cut, isn't it? But awk can do much more.", "$1 = first column"))
L.scene("calc", "awk can decide, and calculate", dict(type="stage", acc="green", items=[
    B("$3 == 404", -5.4, 3.0, "0.1", (5.6, 1.4, 0.9), "blue", mono=True, sub="only if this is true", hot=["0.1"]), B("{ print $2 }", 1.6, 3.0, "0.2", (6.0, 1.4, 0.9), "green", mono=True, sub="then do this", hot=["0.2"]), T("which pages are missing?", 0, 1.6, "0.3", 0.55, "amber"), B("{ s += $4 }  END { print s }", 0, 0.3, "1.0", (13.0, 1.3, 0.9), "violet", mono=True, hot=["1.0"]), *[T(t, -5.0 + i * 5.0, -1.2, "1.1", 0.6, c, d=i * 14) for i, (t, c) in enumerate([("5120", "white"), ("+ 800", "white"), ("= 5920", "green")])], T("like a shopping bill", 0, -2.1, "1.1", 0.42, "soft", d=30)]),
  "A line for awk has two parts. |First a condition. Only if column three is four hundred and four. |Then, in the brackets, what to do. Print column two. |So you see all pages that weren't found.",
  ("And it can calculate. |Add column four of every line to S. And at the end, print S. |It works like the bill in a shop. Every line is added, and at the end, there's the sum.", "condition { what to do }"))
L.scene("which", "grep, sed or awk?", dict(type="stage", acc="violet", items=[
    *[B(t, -5.6 + i * 5.6, 2.4, a, (5.0, 2.0, 1.0), c, mono=True, sub=u, hot=[a], h=0.95) for i, (t, u, a, c) in enumerate([("grep", "find lines", "0.1", "blue"), ("sed", "change text", "0.2", "amber"), ("awk", "columns and sums", "0.3", "green")])], T("they are friends: one after the other in a pipe", 0, -0.2, "1.0", 0.55, "soft")]),
  "So which one do you take? |Grep, if you want to find lines. |Sed, if you want to change text. |Awk, if you work with columns, or calculate.",
  "|And they're friends. Often, you see all three in one line, one behind the other. Now it doesn't look like magic any more, does it?")

L.scene("app1", "Real application 1: hide the visitors", dict(type="stage", acc="blue", items=[
    row("203.0.113.77  GET /shop", 3.2, "0", "red", w=9.6, h=0.5), B("sed -E 's/([0-9]+\\.[0-9]+\\.[0-9]+)\\.[0-9]+/\\1.0/g'", 0, 1.6, "0.1", (16.0, 1.2, 0.9), "steel", mono=True, h=0.46, hot=["0.1"]), T("( ... )  remember this part", -4.6, 0.4, "0.2", 0.48, "amber"), T("\\1  and put it back here", 4.6, 0.4, "0.3", 0.48, "green"), row("203.0.113.0   GET /shop", -0.8, "0.4", "green", w=9.6, h=0.5), T("Google Analytics did the same: last part to zero", 0, -2.0, "1.0", 0.45, "soft")]),
  "Application one, our log from the beginning. |This is the line. It looks wild, but you know nearly all of it from the last lessons. Three groups of digits with dots. |The round brackets say, remember this part. |And backslash one puts it back. Then comes a dot, and a zero. |So the country and the network can still be seen, but not the one computer.",
  ("|Google Analytics had an option which did the same, the last part became a zero. It isn't perfect protection, but it's a good first step. And always look at the result, before you send it.", "Hide what the other side doesn't need"))
L.scene("app2", "Real application 2: who carried the data out?", dict(type="stage", acc="red", items=[
    B("{ sum[$1] += $4 }", -4.0, 3.1, "0.1", (8.4, 1.3, 0.9), "violet", mono=True, sub="one counter for every computer", hot=["0.1"]), T("... | sort -nr", 4.4, 3.1, "0.2", 0.6, "blue", mono=True), *[dict(k="block", t="", pos=[-7.2 + w / 2, 1.2 - i * 1.1, 0], size=[w, 0.75, 0.7], color=c, at="0.3", d=i * 8, glass=False) for i, (w, c) in enumerate([(12.0, "red"), (1.2, "green"), (0.8, "green")])], *[T(t, x, 1.2 - i * 1.1, "0.3", 0.45, z=0.8, d=i * 8 + 8) for i, (t, x) in enumerate([("printer-pc   48 GB, at night", -1.2, ), ("asha   0.9 GB", -3.9), ("ravi   0.6 GB", -4.3)])], T("a printer computer?", 4.0, -1.0, "1.0", 0.55, "red")]),
  "Application two. Thieves don't only break in, they carry data out. The firewall writes down, who sent how many bytes. |Awk makes one counter for every computer, and adds all its lines. |Then sort, the biggest first. |And look at this. The small computer next to the printer has sent forty eight gigabytes, in one night. This is an example, but it's how such a case looks.",
  ("|Why would it do that? Defenders call this exfiltration. There may be a harmless reason, for example a backup. But now you know which computer you have to ask first.", "Add it up, and the big one stands out"))
L.scene("app3", "Real application 3: the same change on 100 servers", dict(type="stage", acc="green", items=[
    B("sed -i.bak 's/old-dns/new-dns/' config", 0, 3.3, "0.1", (14.0, 1.2, 0.9), "green", mono=True, h=0.5, hot=["0.1"]), *[B("", -7.0 + (i % 15) * 1.0, 1.7 - (i // 15) * 0.95, "0.2", (0.8, 0.75, 0.6), "blue", d=i) for i in range(45)], T("1. one test server   2. look: diff   3. all others", 0, -1.3, "1.0", 0.55, "amber"), T("config.bak = the way back", 0, -2.2, "1.1", 0.45, "green")]),
  "Application three. A hundred servers, and in every one, the same line of a config file has to be changed. With an editor, that's a day of work, and somewhere you'd make a typing mistake. |With sed, it's one line, |and it's the same on every machine.",
  ("But the same power can also break a hundred servers at once. So professionals do it like this. |First on one test server. Then compare the old and the new file with diff. Then all the others. |And the copy is the way back.", "Fast tool, slow start"))

L.doubts(
  ("There are slashes in my text", [B("s/\\/var\\/log/\\/data/", 0, 3.0, "0", (10.0, 1.2, 0.9), "red", mono=True), T("hard to read", 0, 1.8, "0", 0.45, "red", d=12), B("s|/var/log|/data|", 0, 0.4, "0.1", (10.0, 1.2, 0.9), "green", mono=True, hot=["0.1"]), T("any sign can be the wall", 0, -0.8, "0.2", 0.5, "green")], "blue",
    ("What if there are slashes in my text, like in a path? |Then take another wall, for example this bar. |Sed takes the sign after the S as the wall, whatever it is.", "")),
  ("Why single quotes?", [B("awk \"{print $1}\"", -4.6, 2.6, "0.1", (6.8, 1.4, 0.9), "red", mono=True, sub="the shell takes $1 away"), B("awk '{print $1}'", 4.6, 2.6, "0.2", (6.8, 1.4, 0.9), "green", mono=True, sub="it arrives at awk", hot=["0.2"]), T("' '  =  shell, hands off", 0, 0.4, "0.2", 0.6, "amber", d=14)], "red",
    ("Why do I need single quotation marks? |In double ones, the shell reads dollar one first, and replaces it, with nothing. |In single ones, the shell keeps its hands off, and awk gets it.", "")),
  ("My columns have commas", [row("asha,42,Pune", 3.0, "0", "steel", w=6, h=0.55), B("awk -F, '{print $3}'", 0, 1.4, "0.1", (9.6, 1.3, 0.9), "green", mono=True, hot=["0.1"]), T("Pune", 0, 0.1, "0.1", 0.7, "green", d=14), T("F = field separator", 0, -1.2, "0.2", 0.5, "soft")], "green",
    ("What if there are commas between my columns? |Say it with a big F, and the sign. |F for field separator. For E T C, passwd, you'd take a colon.", "")),
  ("Must I learn all of awk?", [B("{print $1}", -5.4, 2.4, "0.1", (4.6, 1.4, 0.9), "green", mono=True), B("$3 > 100", 0, 2.4, "0.1", (4.6, 1.4, 0.9), "blue", mono=True, d=10), B("s += $4", 5.4, 2.4, "0.1", (4.6, 1.4, 0.9), "violet", mono=True, d=20), T("these three are most of the daily work", 0, 0.5, "0.2", 0.55, "amber")], "amber",
    ("Awk is a whole language. Must I learn all of it? No. |Print a column, a condition, a sum. |With these three, you can do most of the daily work. For more, there's man, and later Python.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("change every http: to https:", 0, 2.8, "0", 0.7, until="1.0"), B("$ sed 's/http:/https:/g' links.txt", 0, 0.8, "0.1", (14.0, 1.5, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    T("only the names from /etc/passwd", 0, 2.8, "1", 0.7, until="2.0"), B("$ awk -F: '{print $1}' /etc/passwd", 0, 0.8, "1.1", (14.0, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    T("add up column 2", 0, 2.8, "2", 0.7), B("$ awk '{s+=$2} END {print s}' bill.txt", 0, 0.8, "2.1", (15.0, 1.5, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. You want to change every H T T P to H T T P S, also if there are two in one line. |S, old, new, and don't forget the G.",
  "Question two. Only the names out of the file of all accounts, this time with awk. |F and a colon, then print column one.",
  "Question three. Add up all numbers of column two. |Add them to S, and print it at the end.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="s/a/b/g", color="blue", at="0.1", lines=["old, new,", "all of them"]), dict(big="-i.bak", color="amber", at="0.2", lines=["change the file,", "keep a copy"]), dict(big="$1 $2", color="green", at="0.3", lines=["columns", "for awk"]), dict(big="END", color="violet", at="0.4", lines=["at the end,", "the sum"])]),
  "Let us put it together. |Sed puts new text in the place of the old one. |With I, it changes the file, and keeps a copy. |Awk sees columns. |And it can add them up.",
  "Now take a small text file, and play with it. As long as you don't write the I, nothing can break.")
L.scene("end", "", dict(type="end", next="Variables, PATH and environment"),
  "Dollar one belongs to awk. But the shell also has names with a dollar in front, and one of them decides which program really starts when you type a command. Attackers love it. That's the next video. See you there.")
L.save()
