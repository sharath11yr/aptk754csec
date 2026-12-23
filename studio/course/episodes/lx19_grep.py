"""Linux 19 - grep: find one line in a million, and say it with a pattern."""
from lesson import Lesson
L = Lesson(__file__, "lx19", "grep", dict(
  title="grep: Find One Line in a Million | Linux for Cyber Security 19",
  playlist="Linux for Cyber Security",
  description="""A log file with one million lines, and one of them is the one you need. grep needs less than a tenth of a second. In this lesson you learn to ask it well, even when you don't know exactly what you are looking for.

In this lesson:
- What grep does: line by line, print or forget
- Where the strange name comes from
- The six options you will use every day: -i -n -v -c -r -A
- Patterns: ^ $ . * [ ] and what they mean
- Build a pattern for an IP address, step by step
- Why a pattern should be in quotation marks
- Real applications: Log4Shell and the word jndi, keys that were forgotten in code, and an alarm that listens to a live log
- Four common doubts, and three practice questions

Commands in this lesson: grep, grep -i -n -v -c -r -l -A -E -o -F, tail -f

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["1 LINE IN", "1 MILLION"], items=[dict(k="block", t="$ grep", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400), dict(k="block", t="0.09 s", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", mono=True)]),
  tags=["linux", "grep command", "regular expressions", "log analysis", "log4shell", "linux commands", "linux for beginners", "soc analyst", "learn linux", "cyber security course"]))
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

row = lambda t, y, at="0", c="steel", x=0, w=11, **k: B(t, x, y, at, (w, 0.8, 0.6), c, mono=True, h=0.42, **k)
L.scene("hook", "", dict(type="stage", acc="green", items=[
    *[row("2026-12-23 line ... GET /page ... 200" if i != 3 else "needle here", 3.4 - i * 0.95, "0", "green" if i == 3 else "steel", d=i * 4, hot=["0.1"] if i == 3 else []) for i in range(5)], T("1,000,001 lines", 0, -1.6, "0", 0.55, "soft", until="1.0"), T("0.09 seconds", 0, -1.6, "1.0", 0.9, "amber")]),
  "Here's a diary of a web server with more than a million lines. If you read one line every second, you'd need nearly twelve days, without sleep. |And only one line is important.",
  "|My test machine found it in less than a tenth of a second. The program that did it is about fifty years old. And in security work, no day goes by without it.")
L.scene("title", "", dict(type="title", text="grep", n=19, at="0.1"),
  "Lesson nineteen. |Grep.")
L.scene("what", "Line by line: print, or forget", dict(type="stage", acc="blue", items=[
    B("$ grep error app.log", 0, 3.5, "0", (9.6, 1.1, 0.9), "steel", mono=True), *[row(t, 2.1 - i * 0.95, "0", "steel", x=-4.8, w=6.4, d=i * 4) for i, t in enumerate(["start ok", "error 404", "user asha", "error disk"])], B("error ?", 0.6, 0.7, "0.1", (3.0, 1.4, 0.9), "amber", hot=["0.1"]), W([[2.3, 0.7, 0], [2.9, 0.8, 0.1], [3.5, 0.7, 0]], "0.2", "green"), row("error 404", 1.2, "0.2", "green", x=6.0, w=4.4), row("error disk", 0.2, "0.2", "green", x=6.0, w=4.4, d=12), T("it never keeps the whole file in memory", 0, -2.0, "1.0", 0.45, "soft")]),
  "Grep has a very simple job. It takes one line, and asks, |is my word in it? If yes, |it prints the whole line. If not, it forgets it, and takes the next one.",
  ("|So it doesn't matter how big the file is. A word goes in, and the lines with this word come out. First the word, then the file.", "grep  what  where"))
L.scene("name", "Why is it called grep?", dict(type="stage", acc="violet", items=[
    *[B(t, x, 2.4, a, (4.6, 1.6, 0.9), c, sub=u, mono=True, hot=[a], h=0.8) for t, x, a, c, u in [("g", -5.4, "0.1", "blue", "global: all lines"), ("re", 0, "0.2", "amber", "regular expression"), ("p", 5.4, "0.3", "green", "print")]], T("g/re/p    in the old editor ed", 0, 0.4, "0", 0.6, "soft", mono=True), T("by Ken Thompson", 0, -1.0, "1.0", 0.55)]),
  "And the strange name? In the first editor of Unix, you could type this. |G, go through all lines. |R E, a regular expression, that's a pattern. |P, print them.",
  "|Ken Thompson made a small program of its own out of it. So the name is really the whole instruction. Go everywhere, compare with the pattern, and print.")
L.scene("opts", "Six options for every day", dict(type="stage", acc="green", items=[
    *[B(t, -5.7 + (i % 3) * 5.7, 2.9 - (i // 3) * 2.0, a, (5.1, 1.6, 0.9), c, mono=True, sub=u, hot=[a], h=0.75) for i, (t, u, a, c) in enumerate([("-i", "big and small letters", "0.1", "blue"), ("-n", "with the line number", "0.2", "green"), ("-v", "all lines WITHOUT it", "0.3", "red"), ("-c", "only count", "1.0", "amber"), ("-r", "all files in the folder", "1.1", "violet"), ("-A 3", "and 3 lines after it", "1.2", "blue")])], T("grep -rin password .", 0, -1.2, "1.3", 0.7, "amber", mono=True)]),
  "Six options are enough for nearly every day. |I, big and small letters are the same. |N, tell me the number of the line. |V, turn it around, show me all lines without this word.",
  "|C, only count. |R, search all files in this folder, and everything below. And |A, for after. Show me three more lines behind the hit, because an error often explains itself there. |You can put them together, as always.")
L.scene("pat", "Patterns: when you don't know the word", dict(type="stage", acc="amber", items=[
    *[B(t, -5.7 + (i % 3) * 5.7, 2.9 - (i // 3) * 2.0, a, (5.1, 1.6, 0.9), c, mono=True, sub=u, hot=[a], h=0.75) for i, (t, u, a, c) in enumerate([("^", "start of the line", "0.1", "blue"), ("$", "end of the line", "0.2", "blue"), (".", "any one character", "0.3", "green"), ("[0-9]", "one of these", "1.0", "violet"), ("*", "0 or more of the last", "1.1", "amber"), ("\\.", "really a dot", "1.2", "red")])], T('grep "^root" /etc/passwd', 0, -1.2, "1.3", 0.65, "amber", mono=True)]),
  "Now it gets powerful. What if you don't know the word, but only how it looks? |This little roof means, here the line starts. |The dollar means, here it ends. |And a dot is any one character.",
  "|Square brackets, one of these, here one digit. |A star, the thing before it as often as you like, or not at all. |And a backslash in front of a dot means, I really want a dot. |So this one only shows lines that begin with the word root.")
L.scene("ip", "Build one: an IP address", dict(type="stage", acc="violet", items=[
    row("Failed password from 203.0.113.7 port 4711", 3.4, "0", "steel", w=13), B("[0-9]+", 0, 1.9, "0.1", (6.0, 1.0, 0.9), "blue", mono=True, until="0.2"), B("[0-9]+\\.", 0, 1.9, "0.2", (6.6, 1.0, 0.9), "blue", mono=True, until="0.3"), B("([0-9]+\\.){3}[0-9]+", 0, 1.9, "0.3", (11.6, 1.1, 0.9), "green", mono=True, hot=["0.3"]), T("one or more digits", 0, 0.7, "0.1", 0.5, until="0.2"), T("... and then a dot", 0, 0.7, "0.2", 0.5, until="0.3"), T("three times this, and digits again", 0, 0.7, "0.3", 0.5, "green"),
    T("grep -oE '([0-9]+\\.){3}[0-9]+' auth.log", 0, -0.6, "1.0", 0.5, mono=True), T("203.0.113.7", 0, -1.7, "1.1", 0.8, "amber", mono=True)]),
  "Let us build a real pattern. We want the address in this line. What does an address look like? |Some digits. The plus means one or more. |Then a dot. |This three times, and then digits once more. Done!",
  ("|The option E switches on the bigger language with plus and brackets, and O prints only the part that fits, not the whole line. |There it is. The pattern would also take a wrong address with three hundred in it. For reading a log, that's good enough.", "Say what it looks like, piece by piece"))

L.scene("app1", "Real application 1: December 2021", dict(type="stage", acc="red", items=[
    B("Log4Shell", -5.4, 3.1, "0", (6.0, 1.3, 0.9), "red", sub="December 2021"), row("GET / User-Agent: ${jndi:ldap://...}", 3.1, "0.1", "amber", x=3.6, w=10.4, hot=["0.1"]), B("grep -ri jndi /var/log", 0, 1.2, "0.2", (10.0, 1.2, 0.9), "green", mono=True, hot=["0.2"]), T("${${lower:j}ndi:", -4.2, -0.5, "1.0", 0.55, "red", mono=True), T("hidden: not found", 4.2, -0.5, "1.0", 0.5, "red"), T("found: somebody tried.   nothing found: no proof", 0, -1.9, "1.1", 0.5, "amber")]),
  "Application one. In December twenty twenty one, the whole world had the same question. A library in countless Java programs had a terrible hole. Attackers only had to send |a text with the letters J N D I in it. So within hours, defenders everywhere typed |a line like this. Did somebody already knock on our door?",
  ("But attackers read the same news. |They wrote the word in pieces, so that this search doesn't see it. Then the patterns had to become smarter. And that's an important lesson. |A hit means that somebody tried. But no hit isn't a proof that nothing happened.", "No hit is not the same as no attack"))
L.scene("app2", "Real application 2: the forgotten key", dict(type="stage", acc="amber", items=[
    B("23.8 million", -4.6, 3.0, "0.1", (7.0, 1.5, 0.9), "red", sub="new secrets in public code, 2024", hot=["0.1"]), row('API_KEY = "..."', 3.0, "0", "amber", x=4.8, w=6.4), B('grep -rnE "(KEY|PASSWORD|TOKEN) *="  .', 0, 1.0, "1.0", (13.6, 1.2, 0.9), "green", mono=True, h=0.5, hot=["1.0"]), T("config.py:12: API_KEY = ...", 0, -0.4, "1.1", 0.55, "amber", mono=True), T("found? change the key. deleting the line is not enough", 0, -1.8, "1.2", 0.45, "red")]),
  "Application two. A programmer writes a password into the code, only for a test, and forgets it. Then the code goes to the internet. |In one single year, a company that searches for this counted nearly twenty four million new secrets in public code.",
  ("How do you search in your own project? |R for all files, N for the number, and a bar inside the pattern means or. |In a second, you see the file and the line. |And if it was public already, make a new key. Deleting the line isn't enough, because the old version is still there. Good teams let a program do this search before every upload.", "Search for secrets before others do"))
L.scene("app3", "Real application 3: an ear on the live log", dict(type="stage", acc="blue", items=[
    B("tail -f auth.log", -5.0, 2.8, "0.1", (6.6, 1.4, 0.9), "blue", mono=True, sub="every new line"), W([[-1.6, 2.8, 0], [-0.9, 2.9, 0.1], [-0.2, 2.8, 0]], "0.2", "amber"), B('grep "Accepted"', 3.6, 2.8, "0.2", (6.6, 1.4, 0.9), "green", mono=True, sub="only logins that worked", hot=["0.2"]), *[row(t, 1.0 - i * 1.0, "0.3", c, w=12, d=i * 22) for i, (t, c) in enumerate([("Accepted publickey for asha", "green"), ("Accepted password for backup  03:12", "red")])], T("why is backup here at 3 in the night?", 0, -1.6, "1.0", 0.55, "red")]),
  "Application three. You already know |tail with F, that shows every new line. Now put |grep behind it, and you've built a filter for a live log. You only see logins that worked. |Everything else flows past in silence.",
  ("|And then, at three in the night, a login of an account that never logs in by itself. Big security systems do the same for thousands of machines. Read, compare with patterns, raise an alarm. If you can write good patterns, you understand how they think.", "A pattern + a live log = an alarm"))

L.doubts(
  ("My * does something strange", [B("a*", -4.6, 2.6, "0.1", (4.6, 1.6, 0.9), "blue", mono=True, sub="shell: a, then anything"), B("a.*", 4.6, 2.6, "0.2", (4.6, 1.6, 0.9), "green", mono=True, sub="grep: a, then anything", hot=["0.2"]), T('always:  grep "pattern" file', 0, 0.4, "0.3", 0.65, "amber", mono=True)], "blue",
    ("Why does my star do something strange? In the shell, |a star means anything. In a pattern, it means, the thing before it, many times. |So for anything, you write dot, star. |And put the pattern in quotation marks, or the shell takes it away from you.", "")),
  ("Why does grep find too much?", [row("cat", 3.0, "0", "green", x=-4, w=5), row("category", 2.0, "0", "amber", x=-4, w=5, d=6), row("education", 1.0, "0", "amber", x=-4, w=5, d=12), B("-w", 4.2, 2.6, "0.1", (4.6, 1.5, 0.9), "green", mono=True, sub="only the whole word", hot=["0.1"]), B("-F", 4.2, 0.6, "0.2", (4.6, 1.5, 0.9), "violet", mono=True, sub="no pattern, plain text", hot=["0.2"])], "amber",
    ("Why does grep find too much? You look for cat, and get category and education. |With W, only the whole word counts. |And with F, a dot is only a dot. That's good for addresses.", "")),
  ("grep shows itself in ps", [row("$ ps aux | grep nginx", 3.0, "0", "steel", w=9), row("root   nginx: master process", 1.7, "0.1", "green", w=9), row("asha   grep nginx", 0.7, "0.1", "red", w=9, d=10), T('better:  pgrep -a nginx', 0, -1.0, "0.2", 0.6, "amber", mono=True)], "red",
    ("When I search for a running program, I always find grep itself. Why? |Because grep is running too, and the word is in its own line. |Take P grep. It was made for this.", "")),
  ("grep prints nothing. Error?", [T("0 = found", -4.6, 2.6, "0.1", 0.75, "green"), T("1 = not found", 0.4, 2.6, "0.1", 0.75, "amber", d=12), T("2 = error", 5.4, 2.6, "0.1", 0.75, "red", d=24), T("$ echo $?", 0, 1.0, "0.2", 0.7, mono=True), T("a script can ask: is it in there?", 0, -0.4, "0.3", 0.55, "soft")], "violet",
    ("Grep prints nothing. Is that an error? No, just no hit. |It also leaves a number. Zero, found. One, not found. Two, a real error. |You can see it with echo, dollar, question mark. |So scripts can use grep to ask, is it in there?", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("how many lines have the word error?", 0, 2.8, "0", 0.7, until="1.0"), B("$ grep -ic error app.log", 0, 0.8, "0.1", (12.0, 1.5, 0.9), "green", mono=True, until="1.0", hot=["0.1"]),
    T("a config file without comment lines", 0, 2.8, "1", 0.7, until="2.0"), B('$ grep -v "^#" config', 0, 0.8, "1.1", (11.4, 1.5, 0.9), "green", mono=True, until="2.0", hot=["1.1"]),
    T("which files contain 192.0.2.7 ?", 0, 2.8, "2", 0.7), B('$ grep -rlF "192.0.2.7" .', 0, 0.8, "2.1", (12.0, 1.5, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. How many lines have the word error, in big or small letters? |I and C. Ignore the size, and count.",
  "Question two. A config file is full of comments that begin with a hash. You only want the rest. |V, and the little roof with the hash. All lines that don't begin with it.",
  "Question three. In which files is this address? |R for all files, L for only the names of the files, and F, because the dots are real dots.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="grep", color="green", at="0.1", lines=["what, where:", "line by line"]), dict(big="-i -n -v", color="blue", at="0.2", lines=["any letters,", "number, without"]), dict(big="^ $ . *", color="amber", at="0.3", lines=["start, end,", "any, many"]), dict(big="no hit", color="red", at="0.4", lines=["is not a", "proof"])]),
  "Let us put it together. |Grep goes through a file line by line, and prints what fits. |A few options make it exact. |Patterns describe how something looks. |And if you find nothing, that isn't a proof.",
  "Now take any log on your own machine, and search for the word error. Read the lines around it. You'll be surprised what your computer writes.")
L.scene("end", "", dict(type="end", next="sort, uniq, wc and cut"),
  "Grep gives you the right lines. But a thousand right lines are still too many. Who comes most often? What's in the third column? For that, four small tools are waiting. That's the next video. See you there.")
L.save()
