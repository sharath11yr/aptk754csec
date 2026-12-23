"""Linux 20 - sort, uniq, wc, cut: four small tools that answer who, how many, and which column."""
from lesson import Lesson
L = Lesson(__file__, "lx20", "sort, uniq, wc, cut", dict(
  title="sort, uniq, wc and cut: Turn a Log into an Answer | Linux for Cyber Security 20",
  playlist="Linux for Cyber Security",
  description="""In 2020, nearly sixteen thousand positive test results disappeared on their way from one computer to another, and nobody got an error message. One Linux command with two letters shows such a loss in a moment. In this lesson you learn it, and three friends of it.

In this lesson:
- wc: count lines, words and bytes
- cut: take one column out
- sort: by letters, by numbers, by sizes, and why 100 can come before 9
- uniq: why it needs sort before it
- The famous line: sort | uniq -c | sort -nr
- comm: what is new since yesterday?
- Real applications: the lost test results, one attacker with a hundred names, and a new account that nobody made
- Four common doubts, and three practice questions

Commands in this lesson: wc -l, cut -d -f, sort -n -r -h -u -k, uniq -c -d, comm

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHY IS 100", "BEFORE 9?"], items=[dict(k="block", t="10", pos=[-5.4, -0.9, 0], size=[4.2, 2.0, 0.9], color="blue", at="0", mono=True, h=1.0), dict(k="block", t="100", pos=[0, -0.9, 0], size=[4.2, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400, h=1.0), dict(k="block", t="9", pos=[5.4, -0.9, 0], size=[4.2, 2.0, 0.9], color="green", at="0", mono=True, h=1.0)]),
  tags=["linux", "sort command", "uniq", "cut command", "wc -l", "log analysis", "password spraying", "linux for beginners", "learn linux", "cyber security course"]))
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

L.scene("hook", "", dict(type="stage", acc="red", items=[
    B("laboratories", -5.6, 2.6, "0", (5.0, 1.5, 0.9), "blue", sub="all results"), W([[-3.0, 2.6, 0], [0, 2.9, 0.1], [3.0, 2.6, 0]], "0", "amber"), B("central list", 5.6, 2.6, "0", (5.0, 1.5, 0.9), "green", d=8), T("England, autumn 2020", 0, 4.0, "0", 0.45, "soft"), T("15,841 missing", 0, 0.6, "0.1", 1.0, "red"), T("no error message", 0, -0.9, "0.2", 0.65, "amber"), T("wc -l", 0, -2.0, "1.0", 0.7, "green", mono=True)]),
  "Autumn twenty twenty, in England. Laboratories send their positive test results to a central list. And on the way, |nearly sixteen thousand cases disappear. |There's no error message. For days, nobody notices.",
  "How would you notice it? You count. How many lines went out, how many came in? |One command with two letters does that. It's the first of four small tools, and together they turn a huge list into an answer.")
L.scene("title", "", dict(type="title", text="sort, uniq, wc, cut", n=20, at="0.1"),
  "Lesson twenty. |Four small tools for big lists.")
L.scene("wc", "wc: how many?", dict(type="stage", acc="green", items=[
    lap([cmd("wc auth.log", "0", p="$"), line("  516  7224  45607 auth.log", "0", d=16), line("", "1.0"), cmd("wc -l auth.log", "1.0", p="$"), line("516 auth.log", "1.0", d=16, color="green", hl="1.0")], x=-3.2, s=1.2, fs=54), *[T(t, 5.8, 3.0 - i * 1.0, a, 0.6, c) for i, (t, a, c) in enumerate([("516 lines", "0.1", "green"), ("7224 words", "0.2", "white"), ("45607 bytes", "0.3", "amber")])], T("l = lines", 5.8, -0.6, "1.0", 0.6, "green")]),
  "W C, word count. It gives you three numbers. |The lines, |the words, |and the bytes.",
  ("Most of the time, you only want the lines. |Minus L. And because in Linux nearly everything is one thing per line, this answers a lot of questions. How many files? How many users? How many attacks?", "wc -l = how many?"))
L.scene("cut", "cut: take one column", dict(type="stage", acc="blue", items=[
    *[row(t, 3.2 - i * 1.0, "0", "steel", x=-3.6, w=9.8, d=i * 5) for i, t in enumerate(["root:x:0:0:root:/root:/bin/bash", "daemon:x:1:1:...:/usr/sbin/nologin", "asha:x:1000:1000:...:/bin/bash"])], B("cut -d: -f1", -3.6, -0.4, "0.1", (8.0, 1.2, 0.9), "green", mono=True, hot=["0.1"]), T("d = what is between the columns", -3.6, -1.6, "0.1", 0.42, "amber"), T("f = field, the number of the column", -3.6, -2.2, "0.2", 0.42, "blue"), W([[1.6, 2.2, 0], [2.6, 2.3, 0.1], [3.6, 2.2, 0]], "0.3", "green"), *[row(t, 3.2 - i * 1.0, "0.3", "green", x=6.0, w=4.0, d=i * 6) for i, t in enumerate(["root", "daemon", "asha"])]]),
  "Here's a file with columns. Between them, there's always a colon. How do you get only the names? With cut. |You say what's between the columns, D for delimiter, |and which column you want, F for field. |And you have a clean list of names.",
  "Cut is simple, and very exact. If there are two spaces in a row, it sees an empty column between them. For such lines, there's a better tool in the next lesson.")
L.scene("sort", "sort: why is 100 before 9?", dict(type="stage", acc="amber", items=[
    B("sort", -5.4, 3.3, "0", (4.4, 1.0, 0.9), "red", mono=True), *col(["10", "100", "9"], -5.4, 2.1, "0", "red", w=3.2, h=0.55), B("sort -n", 0, 3.3, "0.3", (4.4, 1.0, 0.9), "green", mono=True), *col(["9", "10", "100"], 0, 2.1, "0.3", "green", w=3.2, h=0.55), B("sort -h", 5.4, 3.3, "1.0", (4.4, 1.0, 0.9), "blue", mono=True), *col(["2K", "500M", "1G"], 5.4, 2.1, "1.0", "blue", w=3.2, h=0.55), T("1 comes before 9", -5.4, -0.9, "0.2", 0.45, "red"), T("as numbers", 0, -0.9, "0.3", 0.45, "green"), T("human sizes", 5.4, -0.9, "1.0", 0.45, "blue"), T("-r  turn around        -k 3  by the third column", 0, -2.0, "1.1", 0.45, "soft")]),
  "Sort brings lines in order. But look at this. Ten, one hundred, nine. |Is that right? For sort, yes! It reads like a dictionary, letter by letter. |And the letter one comes before the letter nine. |With N, it reads real numbers. Now it's as you'd expect.",
  ("|And with H, it even understands sizes for humans, kilo, mega, giga. |R turns the order around, and with K you say by which column.", "Numbers? sort -n"))
L.scene("uniq", "uniq: only looks at its neighbour", dict(type="stage", acc="violet", items=[
    *col(["asha", "ravi", "asha", "asha"], -6.0, 3.3, "0", "steel", w=3.4, h=0.5), T("uniq", -2.9, 1.9, "0.1", 0.6, "red", mono=True), *col(["1 asha", "1 ravi", "2 asha"], 0, 3.3, "0.1", "red", w=3.8, h=0.5), T("asha twice!", 0, 0.2, "0.2", 0.5, "red"), T("sort | uniq", 3.2, -0.6, "1.0", 0.6, "green", mono=True), *col(["3 asha", "1 ravi"], 6.0, 3.3, "1.1", "green", w=3.8, h=0.5), T("first the same ones side by side, then count", 0, -1.8, "1.2", 0.5, "amber")]),
  "Uniq removes double lines, and with C it counts them. But it has very short eyes. |It compares every line only with the line just before it. So Asha comes, then Ravi, then Asha again. |And uniq thinks, that's somebody new!",
  ("That's why you nearly always see |sort in front of it. |Sort puts the same ones side by side, |and then uniq counts right. It isn't a rule to memorize. It follows from how uniq works.", "sort first, then uniq"))
L.scene("famous", "The most famous line of all", dict(type="stage", acc="green", items=[
    B("sort", -6.2, 3.0, "0.1", (3.4, 1.3, 0.9), "blue", mono=True, sub="same ones together", hot=["0.1"]), W([[-4.4, 3.0, 0], [-4.0, 3.1, 0.1], [-3.6, 3.0, 0]], "0.2", "amber"), B("uniq -c", -1.8, 3.0, "0.2", (3.4, 1.3, 0.9), "violet", mono=True, sub="count", hot=["0.2"]), W([[0, 3.0, 0], [0.4, 3.1, 0.1], [0.8, 3.0, 0]], "0.3", "amber"), B("sort -nr", 2.7, 3.0, "0.3", (3.6, 1.3, 0.9), "green", mono=True, sub="biggest first", hot=["0.3"]), W([[4.6, 3.0, 0], [5.0, 3.1, 0.1], [5.4, 3.0, 0]], "0.4", "amber"), B("head", 6.9, 3.0, "0.4", (2.8, 1.3, 0.9), "steel", mono=True, sub="the top"), T("the top list of anything", 0, 1.1, "1.0", 0.8, "amber"), T("pages     addresses     errors     users", 0, -0.4, "1.1", 0.55, "soft")]),
  "And now put it together. |Sort, the same ones stand side by side. |Uniq, C, count them. |Sort again, as numbers, the biggest first. |And head, only the top.",
  ("|With this one line, you make a top list of anything. |Which page is visited most? Which address knocks most often? Which error comes every minute? You only change what goes in at the front.", "sort | uniq -c | sort -nr | head"))

L.scene("app1", "Real application 1: the lost results", dict(type="stage", acc="red", items=[
    B("sent", -5.4, 2.8, "0", (4.8, 1.6, 0.9), "blue", sub="long text list"), W([[-2.8, 2.8, 0], [-1.6, 3.0, 0.1], [-0.4, 2.8, 0]], "0.1", "amber"), B("old table format", 2.0, 2.8, "0.1", (4.8, 1.6, 0.9), "red", sub="full: the rest is cut off", hot=["0.1"]), T("15,841 cases, late", 6.4, 1.2, "0.2", 0.5, "red"), B("wc -l", -5.4, 0.6, "1.0", (4.0, 1.2, 0.9), "green", mono=True), T("=", -1.6, 0.6, "1.0", 1.0), B("wc -l", 2.0, 0.6, "1.0", (4.0, 1.2, 0.9), "green", mono=True, d=8), T("not the same? stop, and ask", 0, -1.4, "1.1", 0.65, "amber")]),
  "Application one, the story from the beginning. The laboratories sent long lists as text. According to the reports, |they were put into a table of an old file format, and this format can only hold a limited number of lines. What didn't fit was cut off, silently. |So thousands of people were told too late that they'd been near a sick person.",
  ("What would a careful person do? |Count the lines before, and count them after. |If the numbers aren't the same, stop. That's one line in a script. You'll do the same with every log and every backup that you copy.", "Count before, count after"))
L.scene("app2", "Real application 2: one attacker, a hundred names", dict(type="stage", acc="violet", items=[
    T("by account", -4.8, 3.4, "0", 0.6), *col(["1 asha", "1 ravi", "1 meena"], -4.8, 2.4, "0.1", "green", w=4.4, h=0.5), T("all quiet?", -4.8, -0.5, "0.1", 0.5, "green", d=20), T("by address", 4.8, 3.4, "0.2", 0.6), row("203.0.113.7:  100 names", 2.4, "0.2", "red", x=4.8, w=7.4, h=0.5, hot=["0.2"]), T("password spraying", 4.8, 1.0, "1.0", 0.7, "red"), T("one password, many accounts", 4.8, 0.1, "1.0", 0.45, "soft", d=12), T("the same log, another column", 0, -1.8, "1.1", 0.6, "amber")]),
  "Application two. Somebody attacks a company. You count the wrong passwords for every account. |Only one for each. All quiet? No! Count again, by another column, the address. |One single address has tried a hundred different names.",
  ("This is called |password spraying. The attacker tries only one common password, but on many accounts. So no account gets locked. You only see it if you |cut another column, and count again. The answer was in the log all the time. It needed another question.", "Turn the list around, count again"))
L.scene("app3", "Real application 3: what is new since yesterday?", dict(type="stage", acc="blue", items=[
    T("yesterday", -5.6, 3.6, "0", 0.55, "soft"), *col(["asha", "meena", "ravi"], -5.6, 2.7, "0", "steel", w=3.8, h=0.5), T("today", 0, 3.6, "0.1", 0.55, "soft"), *col(["asha", "eve", "meena", "ravi"], 0, 2.7, "0.1", "steel", w=3.8, h=0.5), B("comm -13", 5.6, 2.6, "0.2", (4.4, 1.3, 0.9), "blue", mono=True), T("eve", 5.6, 1.0, "0.3", 1.0, "red", mono=True), T("who made this account?", 5.0, -0.3, "1.0", 0.48, "red"), T("sorted lists can be compared", 0, -2.0, "1.1", 0.5, "amber")]),
  "Application three. Every night, a server saves a sorted list of all accounts. |In the morning, there's a new list. |Comm compares two sorted lists, and this option shows only what's new. |Eve.",
  ("|Who made this account? Perhaps a colleague. Perhaps an attacker who wants to come back later. |You can do that with everything that you can put in a list, users, programs, open doors. Know what's normal, and look at what's new.", "New in the list = a question to ask"))

L.doubts(
  ("sort -u or sort | uniq?", [B("sort -u", -4.6, 2.6, "0.1", (5.8, 1.6, 0.9), "blue", mono=True, sub="every line once"), B("sort | uniq -c", 4.6, 2.6, "0.2", (6.4, 1.6, 0.9), "green", mono=True, sub="once, and with a number", hot=["0.2"]), T("uniq -d: only the double ones", 0, 0.4, "0.3", 0.6, "amber")], "blue",
    ("Sort U, or sort and uniq? |If you only want every line once, sort U is enough. |If you also want to count, you need uniq with C. |And D shows only the lines that come more than once.", "")),
  ("cut gives me an empty column", [row('a  b        two spaces', 3.0, "0", "steel", w=9), T("a", -3.4, 1.4, "0.1", 0.8, "green"), T("(empty)", 0, 1.4, "0.1", 0.6, "red", d=8), T("b", 3.4, 1.4, "0.1", 0.8, "green", d=16), T("tr -s ' '   makes one space out of many", 0, -0.4, "0.2", 0.55, "amber", mono=True)], "red",
    ("Why does cut give me an empty column? |Because between two spaces, there's nothing, and cut takes this seriously. |This little helper makes one space out of many. Or you take awk, in the next lesson.", "")),
  ("wc says one line less than I see", [T("line 1  \\n", -3.0, 2.8, "0", 0.7, mono=True), T("line 2", -3.55, 1.7, "0", 0.7, mono=True, d=8), T("no line end here", 2.6, 1.7, "0.1", 0.5, "amber"), T("wc -l  =  1", 0, 0.0, "0.2", 0.8, "red", mono=True)], "amber",
    ("I see two lines, but W C says one! |The last line has no line end. |And W C counts the line ends, not the lines. So good text files finish with an enter.", "")),
  ("Does sort change my file?", [B("sort a.txt", -4.4, 2.6, "0.1", (6.0, 1.5, 0.9), "green", mono=True, sub="only shows it"), B("sort -o a.txt a.txt", 4.4, 2.6, "0.2", (7.4, 1.5, 0.9), "blue", mono=True, sub="writes back, safely", hot=["0.2"]), T("never:  sort a.txt > a.txt", 0, 0.4, "0.3", 0.65, "red", mono=True)], "green",
    ("Does sort change my file? No. |It only shows the result. |With O, it writes it back, after it has read everything. |But never with an arrow into the same file. You know why.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("how many accounts does this machine have?", 0, 2.8, "0", 0.65, until="1.0"), B("$ wc -l /etc/passwd", 0, 0.8, "0.1", (10.4, 1.5, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    T("the biggest folders in /usr, last", 0, 2.8, "1", 0.65, until="2.0"), B("$ du -sh /usr/* | sort -h", 0, 0.8, "1.1", (12.4, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    T("which login shell is used most?", 0, 2.8, "2", 0.65), B("$ cut -d: -f7 /etc/passwd | sort | uniq -c | sort -nr", 0, 0.8, "2.1", (16.4, 1.5, 0.9), "green", mono=True, h=0.46, hot=["2.1"])]),
  "Your turn. Question one. How many accounts does this machine have? |One line in this file is one account. So count the lines.",
  "Question two. Which folders in U S R are the biggest? |D U gives you the sizes, and sort with H puts them in order. The biggest is at the end.",
  "Question three. The seventh column is the shell of every account. Which one comes most often? |Cut the seventh column, and then the famous line.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="wc -l", color="green", at="0.1", lines=["how many", "lines?"]), dict(big="cut", color="blue", at="0.2", lines=["one column:", "-d and -f"]), dict(big="sort -n", color="amber", at="0.3", lines=["numbers as", "numbers"]), dict(big="uniq -c", color="violet", at="0.4", lines=["count, but", "sort first"])]),
  "Let us put it together. |W C counts. |Cut takes one column. |Sort puts in order, with N for numbers. |And uniq counts the same ones, but only if they stand side by side.",
  "Now take any list on your machine, and make a top ten. When you've done it once, you'll do it for the rest of your life.")
L.scene("end", "", dict(type="end", next="sed and awk: change text while it flows"),
  "We can find, count, and sort now. But what if you want to change the text while it flows, or calculate with it? For that, there are two legends of Unix. That's the next video. See you there.")
L.save()
