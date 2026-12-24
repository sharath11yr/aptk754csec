"""Linux 44 - Reading a login attack from logs."""
from lesson import Lesson
L = Lesson(__file__, "lx44", "Reading a login attack from logs", dict(
  title="Read a Real Login Attack from the Logs, Step by Step | Linux for Cyber Security 44",
  playlist="Linux for Cyber Security",
  description="""A log file with 419 lines, from one night. Somebody tried to get in, again and again. Did they make it? You are the detective, and you already know every tool that you need. Six questions, six commands, and the whole story is on the table.

In this lesson:
- The log, and what a failed login looks like
- How many? From where? Against whom?
- The most important question: was there one that worked?
- What did they do after that?
- Build a time line that others can understand
- What you do now, in the right order
- Real applications: a quiet attack that nobody counted, a trap that attackers love, and the mail "new sign-in, was it you?"
- Four common doubts, and three practice questions

The log in this lesson is made for practice. The addresses are reserved for examples.

Commands in this lesson: grep -c, grep -oE, sort | uniq -c | sort -rn, grep Accepted, last, sudo passwd -l, ss -tnp

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["DID THEY", "GET IN?"], items=[dict(k="block", t="411 x Failed", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", mono=True), dict(k="block", t="1 x Accepted", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'log analysis', 'ssh brute force', 'auth.log', 'incident response', 'grep uniq', 'blue team', 'soc analyst', 'learn linux', 'cyber security course']))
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




L.scene("hook", "", dict(type="stage", acc="red", items=[
    *[T(t, -3.4, 3.6 - i * 0.62, "0", 0.4, "soft", mono=True, d=i * 5) for i, t in enumerate(["Failed password for root", "Failed password for admin", "Failed password for root", "Failed password for test", "Failed password for root", "Failed password for ubuntu", "Failed password for asha"])], T("419 lines", 4.8, 3.0, "0.1", 1.0, "amber"), T("one night", 4.8, 1.9, "0.1", 0.55, "soft", d=10), T("did they get in?", 4.8, 0.5, "0.2", 0.75, "red")]),
  "This is a log from one night. Failed, failed, failed. |Four hundred and nineteen lines. |Somebody tried to get into this server. And there's only one question that counts. Did they make it?",
  "Today, you're the detective. You don't need a new command. You only need the right questions, in the right order.")
L.scene("title", "", dict(type="title", text="Reading an attack", n=44, at="0.1"),
  "Lesson forty four. |Reading a login attack from the logs.")
L.scene("line", "First: understand one line", dict(type="stage", acc="blue", items=[
    row("$ less /var/log/auth.log", 3.4, "0", "green", x=-3.4, w=8.6, h=0.54), *[B(t, x, 1.7, a, (w, 1.2, 0.9), c, mono=True, sub=u, hot=[a], h=0.4) for t, u, x, w, a, c in [("02:10:12", "when", -7.0, 2.8, "0.1", "amber"), ("Failed password", "what", -3.4, 4.0, "0.2", "red"), ("for asha", "whom", 0.2, 2.8, "0.3", "violet"), ("from 203.0.113.9", "from where", 4.4, 5.2, "0.4", "blue")]], T("copy the log first. work only on the copy", 0, -0.2, "1.0", 0.6, "green"), T("invalid user = this name doesn't exist here", 0, -1.4, "1.1", 0.48, "soft")]),
  "Before you count, understand one line. |When. |What happened. |Against which user. |And from which address. All the others have the same form, and that's why we can count them.",
  ("|And before you start, make a copy, and work only on the copy. A detective doesn't touch the evidence. |By the way, sometimes it says, invalid user. Then the robot has guessed a name that doesn't exist here at all.", "Understand one line, then count them all"))
L.scene("count", "Question 1 and 2: how many, and from where?", dict(type="stage", acc="amber", items=[
    lap([cmd("grep -c 'Failed password' auth.log", "0", p="$"), line("415", "0.1", color="amber", hl="0.1"), cmd("grep 'Failed password' auth.log |", "0.2", p="$"), line("  grep -oE 'from [0-9.]+' |", "0.2", d=20), line("  sort | uniq -c | sort -rn", "0.2", d=30), line("411 from 203.0.113.9", "0.3", color="red", hl="0.3"), line("  3 from 198.51.100.7", "1.0", color="soft"), line("  1 from 192.168.1.5", "1.1", color="green")], x=-2.8, s=1.28, fs=44), T("only the address", 6.3, 2.4, "0.2", 0.44, "amber"), T("then count", 6.3, 1.7, "0.2", 0.44, "amber", d=10), T("one robot", 6.3, 0.4, "0.3", 0.55, "red")]),
  "How many? Grep, with C, counts. |Four hundred and fifteen. |From where? Take only the address from every line, and then the pipe that you know. Sort, count, and sort by number. |And there it is. Nearly all of them come from one single address.",
  "|Three come from another one. That's the normal noise of the internet. |And one comes from your own network. Remember this one, we'll come back to it.")
L.scene("who", "Question 3: against whom?", dict(type="stage", acc="violet", items=[
    *[dict(k="block", t="", pos=[-4.6 + w / 2, 3.2 - i * 0.95, 0], size=[w, 0.6, 0.6], color=c, at=a, d=i * 6) for i, (n, w, c, a) in enumerate([(223, 8.9, "steel", "0.1"), (70, 2.8, "steel", "0.1"), (40, 1.6, "steel", "0.1"), (32, 1.28, "red", "0.2"), (30, 1.2, "steel", "0.1"), (20, 0.8, "steel", "0.1")])], *[T(t, -6.2, 3.2 - i * 0.95, "0.1", 0.45, "red" if t == "asha" else "soft", mono=True) for i, t in enumerate(["root", "admin", "test", "asha", "ubuntu", "oracle"])], *[T(str(n), x, 3.2 - i * 0.95, "0.1", 0.45, "soft") for i, (n, x) in enumerate([(223, 5.0), (70, -1.0), (40, -2.2), (32, -2.6), (30, -2.7), (20, -3.1)])], T("a real name! how did they know it?", 3.0, 0.5, "0.2", 0.5, "red")]),
  "Against whom? |Root, admin, test, ubuntu, oracle. These names exist on many servers, so every robot tries them. |But look here. Asha! That's a real person on this machine. This isn't blind guessing any more.",
  "Where could they have the name from? Perhaps from the website of the company, or from an old data leak. So now we look very carefully at this one user.")
L.scene("in", "Question 4: was there one that worked?", dict(type="stage", acc="red", items=[
    row("$ grep Accepted auth.log", 3.4, "0", "green", x=-3.4, w=8.6, h=0.56), row("02:10:35  Failed    asha  203.0.113.9", 2.0, "0.2", "steel", w=12.6, h=0.5), row("02:10:44  Accepted  asha  203.0.113.9", 0.8, "0.1", "red", w=12.6, h=0.5, hot=["0.1"]), row("09:01:20  Accepted  asha  192.168.1.5", -0.4, "1.0", "green", w=12.6, h=0.5), T("9 seconds after the last wrong one", 0, -1.8, "0.2", 0.55, "amber", d=14)]),
  "And now, the question that counts. Search for the other word, accepted. |There! At ten past two, a login as Asha worked. From the same address! |Nine seconds before, there was still a wrong one. After thirty one tries, the password was right. They're in.",
  ("|There's a second one, at nine in the morning, from your own network. That's the real Asha, at the desk, with one typing mistake before. So a wrong password alone isn't an attack. But many wrong ones, and then a right one, from the same address, that is.", "Many Failed, then Accepted = they are in"))
L.scene("after", "Question 5: what did they do then?", dict(type="stage", acc="amber", items=[
    row("$ grep 'T02:1[01]' auth.log | grep -v Failed", 3.4, "0", "green", w=13.4, h=0.5), row("02:10:44  Accepted password for asha", 2.0, "0.1", "red", w=13.4, h=0.48), row("02:11:30  sudo: asha ... COMMAND=/usr/sbin/useradd -m support", 0.8, "0.2", "amber", w=14.6, h=0.4, hot=["0.2"]), row("02:11:31  useradd: new user: name=support, UID=1002", -0.4, "0.3", "red", w=13.4, h=0.44, hot=["0.3"]), T("a second way in, with a harmless name", 0, -1.7, "1.0", 0.55, "red")]),
  "What did they do in the house? Take the minutes after it, without the failed ones. |The login. |Forty six seconds later, sudo. Asha is an administrator, so now they are, too! |And they made a new user, with the name support.",
  ("|A harmless name, isn't it? Nobody would ask. And tomorrow, if Asha has a new password, they come back as support. So never look only at the first door. Always ask, which second door have they built?", "Look for the second door"))
L.scene("timeline", "Question 6: tell the story", dict(type="stage", acc="green", items=[
    go(-7.6, 7.6, 2.2, "0", "steel"), *[B(t, x, y, a, (3.7, 1.1, 0.9), c, sub=u, h=0.46, hot=[a]) for t, u, x, y, a, c in [("01:52", "first try", -6.4, 3.2, "0.1", "steel"), ("02:10:44", "they are in", -2.2, 1.2, "0.2", "red"), ("02:11:31", "user support", 2.2, 3.2, "0.3", "amber"), ("09:01", "the real Asha", 6.4, 1.2, "0.4", "green")]], T("time, what, how I know it", 0, -0.6, "1.0", 0.6, "soft"), T("6 lines. everybody understands it", 0, -1.7, "1.1", 0.5, "green")]),
  "Now write it down as a story, by time. |Eight to two, the first try. |Ten past two, they're in. |Under a minute later, there's a second user. |And at nine, Asha comes to work, and doesn't know anything.",
  ("|Write three things for every line. When, what, and how you know it. |With these few lines, your boss understands it, and so does the police, and so do you, in half a year. This is what people in a security team do every day.", "When. What. How do I know it?"))
L.scene("act", "And now? In this order", dict(type="stage", acc="blue", items=[
    *[B(t, -4.3 + (i % 2) * 8.6, 3.2 - (i // 2) * 1.75, a, (7.9, 1.35, 0.9), c, sub=u, hot=[a], h=0.52) for i, (t, u, a, c) in enumerate([("1  call for help", "never alone, and not secretly", "0.1", "amber"), ("2  cut it off the network", "don't switch it off", "0.2", "red"), ("3  save the evidence", "logs, ss, ps", "0.3", "blue"), ("4  close both doors", "asha, support, keys, cron", "0.4", "violet")])], T("5  build it new from a clean copy", 0, -0.4, "1.0", 0.6, "green"), T("6  why was it possible?  password login was on", 0, -1.6, "1.1", 0.5, "soft")]),
  "What do you do now? |First, call somebody. In a company, there's a plan for this. |Take the machine off the network, but don't switch it off, because what's only in the memory would be gone. |Save the logs, the connections, and the processes. |Then lock both users, and look for keys and cron jobs.",
  ("|Somebody was root there, so you can't trust this machine any more. Build it new, from a clean copy. |And ask why it was possible. Here, a password was enough to get in. With keys only, this whole night would've been boring.", "Help, isolate, save, close, rebuild, learn"))

L.scene("app1", "Real application 1: the quiet attack", dict(type="stage", acc="violet", items=[
    B("loud", -4.6, 3.0, "0.1", (6.4, 1.3, 0.9), "red", sub="1 user, 400 passwords", h=0.7), B("quiet", 4.6, 3.0, "0.2", (6.4, 1.3, 0.9), "violet", sub="400 users, 1 password each", h=0.7, hot=["0.2"]), T("no account is locked. nobody notices", 4.6, 1.7, "0.2", 0.42, "violet", d=14), T("Microsoft, found in January 2024", 0, 0.4, "0.3", 0.6, "soft"), T("an old test account, without a second factor", 0, -0.5, "0.3", 0.55, "red", d=12), T("count by user, and by address, and over weeks", 0, -1.8, "1.0", 0.5, "green")]),
  "Application one. Our robot was loud. |Four hundred passwords, everybody sees that. |But there's a quiet way, too. Take many users, and try only one or two passwords for each. No account is locked, and nothing stands out. |In January, twenty twenty four, Microsoft found out that attackers had come in like this. Through an old test account, without a second factor.",
  ("|So a good team doesn't count only by address. It also counts by user, and over a longer time. And it looks for old accounts that nobody needs any more. The same log, only another question.", "The same log, another question"))
L.scene("app2", "Real application 2: a trap that attackers love", dict(type="stage", acc="amber", items=[
    B("honeypot", -4.8, 2.8, "0.1", (5.8, 1.5, 0.9), "amber", sub="a server that is only a trap", h=0.7, hot=["0.1"]), go(-1.7, 0.6, 2.8, "0.2"), T("every visitor is an attacker", 4.6, 3.2, "0.2", 0.5, "red"), T("20,000,000 tries in about 100 days", 4.2, 2.2, "0.3", 0.52, "amber"), T("root  123456  admin  password", 0, 0.4, "0.4", 0.65, "red", mono=True), T("which addresses?  which passwords?  which tools?", 0, -1.2, "1.0", 0.52, "green")]),
  "Application two. Researchers build servers that are only a trap. A honeypot, |with nothing real on it. |Nobody has a reason to come, so every visitor is an attacker. |One student counted about twenty million login tries, in about one hundred days, on one trap. |Most of them wanted to be root, with very simple passwords.",
  ("|From such logs, they learn which addresses attack, which passwords are tried, and what the visitors do when they think they're in. This knowledge goes into the block lists that protect others.", "A trap: every line is an attacker"))
L.scene("app3", "Real application 3: new sign-in, was it you?", dict(type="stage", acc="green", items=[
    dict(k="phone", pos=[-6.0, 1.7, 0], at="0", s=0.8), T("New sign-in. Was it you?", 1.8, 3.2, "0", 0.7, "amber"), T("new device?", -1.4, 1.9, "0.1", 0.55, "soft"), T("other country?", 2.4, 1.9, "0.1", 0.55, "soft", d=10), T("3 at night?", 6.0, 1.9, "0.1", 0.55, "soft", d=20), T("Mumbai 9:00, Paris 9:20: impossible", 2.0, 0.5, "0.2", 0.6, "red"), T("your own eye: is this normal for Asha?", 1.6, -1.0, "1.0", 0.55, "green")]),
  "Application three is in your own pocket. You know this mail. New sign in, was it you? |Behind it, a computer reads the logs, exactly as you did today. Is it a new device? Another country? An unusual time? |In Mumbai at nine, and in Paris at twenty past nine? That's impossible, so somebody else is in your account.",
  ("|Our login at two in the night, from outside, by somebody who always works at nine from the same desk, that would've been such an alarm. If you know what's normal, the strange thing jumps into your eye.", "Know the normal, then see the strange"))

L.doubts(
  ("Can I hack the attacker back?", [T("no. it is forbidden", 0, 2.8, "0.1", 0.85, "red"), T("and mostly it is a stolen computer", 0, 1.6, "0.2", 0.55, "amber"), T("report the address to its provider", 0, 0.4, "0.3", 0.55, "green")], "red",
    ("May I attack them back? |No. It's forbidden, |and mostly it's the computer of another victim, who doesn't know anything. |Report the address. Every provider has a mailbox for abuse.", "")),
  ("My log is full of Failed. Am I hacked?", [T("every server in the internet has this", 0, 2.8, "0.1", 0.62, "amber"), T("look for Accepted", 0, 1.5, "0.2", 0.8, "green")], "amber",
    ("My own log is full of failed logins. Have I been hacked? |No, every server in the internet has this, from its first hour on. |Look for accepted, from addresses that you don't know.", "")),
  ("What if the attacker deleted the lines?", [T("a hole in the time", 0, 2.8, "0.1", 0.7, "red"), T("last,  the journal,  the firewall,  the log server", 0, 1.4, "0.2", 0.5, "green", mono=True)], "violet",
    ("What if they've deleted the lines? |Then look for a hole. An hour without any line on a busy server is strange. |And ask the other witnesses. Last, the journal, the firewall, and best, the copy on another machine.", "")),
  ("Is this a job?", [T("SOC analyst: blue team", 0, 2.8, "0.1", 0.8, "blue"), T("exactly these questions, with bigger tools", 0, 1.5, "0.2", 0.55, "soft"), T("build your own small case, and write it down", 0, 0.3, "0.3", 0.5, "green")], "blue",
    ("Is this a real job? |Yes! It's called S O C analyst, the blue team. |They ask exactly these questions, only with bigger tools. |Solve small cases like this one, write them down, and show them when you apply.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("only the names, counted", 0, 2.8, "0", 0.8, until="1.0"), T("awk, then  sort | uniq -c | sort -rn", 0, 0.8, "0.1", 0.75, "green", until="1.0", mono=True),
    T("200 Failed, 0 Accepted. how bad?", 0, 2.8, "1", 0.8, until="2.0"), T("noise. switch to keys, and sleep well", 0, 0.8, "1.1", 0.7, "green", until="2.0"),
    T("asha gets a new password. finished?", 0, 2.8, "2", 0.8), T("no: support, keys, cron, sudo", 0, 0.8, "2.1", 0.85, "red")]),
  "Your turn. Question one. You want to know which names were tried, and how often. |Cut out the name, and then the same pipe. Sort, count, sort.",
  "Question two. Two hundred failed, and none accepted. How bad is it? |Only noise. But switch to keys, then you'll sleep better.",
  "Question three. Asha gets a new password. Is that enough? |No. There's still the user support, and perhaps a key, or a cron job.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="count", color="amber", at="0.1", lines=["how many, from", "where, whom"]), dict(big="Accepted", color="red", at="0.2", lines=["did one", "work?"]), dict(big="after", color="violet", at="0.3", lines=["which second", "door?"]), dict(big="story", color="green", at="0.4", lines=["when, what,", "how I know it"])]),
  "Let us put it together. |Count. How many, from where, against whom? |Then search for accepted. |Look at the minutes after it, for the second door. |And write the story, with times.",
  "Take the log of your own machine, and answer the first four questions. Perhaps it's boring. That's the best result there is.")
L.scene("end", "", dict(type="end", next="Hardening a Linux server step by step"),
  "Everything in this night was possible, because some small things were left open. A password login. An account that may do everything. No guard at the door. In the next video, we close them all, one after the other, on a fresh server. See you there.")
L.save()
