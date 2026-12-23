"""Linux 43 - If, loops and functions."""
from lesson import Lesson
L = Lesson(__file__, "lx43", "If, loops and functions", dict(
  title="If, Loops and Functions: Scripts That Decide by Themselves | Linux for Cyber Security 43",
  playlist="Linux for Cyber Security",
  description="""Your script tells you every morning how full the disk is. But it can't decide if that is good or bad. Three small words change that: if, for, and a name for a block of lines. Then your script thinks a little, and works for fifty servers at once.

In this lesson:
- if: a question with yes or no, and who really answers it
- The tests: -f, -d, -z, -gt
- for: the same for every one
- while read: line by line through a file
- Functions: give a block a name
- Real applications: a guard that only wakes you when it counts, a small alarm against password robots, and the update that stopped 8 million computers
- Four common doubts, and three practice questions

Commands in this lesson: if, then, else, fi, for, do, done, while read, function, [ -f file ], (( a > b )), exit

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["SCRIPTS THAT", "DECIDE"], items=[dict(k="block", t="if disk > 90", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", mono=True), dict(k="block", t="wake me up", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'bash if else', 'bash for loop', 'while read', 'bash functions', 'shell scripting', 'crowdstrike outage', 'linux for beginners', 'learn linux', 'cyber security course']))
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
    *[T(t, -5.2, 3.2 - i * 0.9, "0", 0.55, "soft", mono=True, d=i * 8) for i, t in enumerate(["Mon  Disk: 40%", "Tue  Disk: 41%", "Wed  Disk: 95%", "Thu  Disk: 100%"])], T("nobody read it", -5.2, -0.8, "0.1", 0.55, "red"), go(-1.8, 0.6, 1.9, "0.2", "green"), B("more than 90?", 4.2, 2.9, "0.2", (6.0, 1.3, 0.9), "amber", h=0.6, hot=["0.2"]), T("yes: wake me up!", 4.2, 1.4, "0.3", 0.6, "red"), T("no: be quiet", 4.2, 0.4, "0.3", 0.55, "green", d=12)]),
  "Your script sends you the disk, every morning. Forty percent, forty one. After a week, nobody reads it any more. |On Wednesday, it was ninety five. On Thursday, the server stopped. |A good script would ask itself, is it more than ninety? |If yes, wake me up. If no, be quiet.",
  "It's the difference between a list and a helper. And you need only three things for it. If, loops, and functions.")
L.scene("title", "", dict(type="title", text="If, loops, functions", n=43, at="0.1"),
  "Lesson forty three. |If, loops, and functions.")
L.scene("if", "if: a question with yes or no", dict(type="stage", acc="amber", items=[
    lap([line("used=95", "0", color="soft"), line("if (( used > 90 )); then", "0.1", color="amber", hl="0.1"), line("  echo \"ALARM: $used %\"", "0.2", color="red"), line("else", "0.3", color="soft"), line("  echo \"fine\"", "0.3", d=4, color="green"), line("fi", "0.4", color="amber")], x=-3.2, s=1.25, fs=54), T("(( )) for numbers", 5.9, 2.8, "0.1", 0.5, "amber"), T("then: if yes", 5.9, 1.8, "0.2", 0.5, "red"), T("else: if no", 5.9, 0.9, "0.3", 0.5, "green"), T("fi = if, backwards!", 5.9, 0.0, "0.4", 0.5, "amber")]),
  "Here's how it looks. |If, and then a question. With two round brackets, you can calculate and compare numbers. |Then, that's what happens if the answer is yes. |Else, if it's no. |And at the end, F I. That's if, written backwards. No joke!",
  "You can read it like a sentence. If the used space is more than ninety, then raise the alarm, else, say fine. The spaces at the beginning of a line are only for your eyes, but please use them.")
L.scene("exit", "Who really answers?", dict(type="stage", acc="green", items=[
    row('if grep -q "asha" /etc/passwd; then', 3.2, "0.1", "green", w=12, h=0.54, hot=["0.1"]), B("grep", -5.4, 1.3, "0.2", (3.6, 1.3, 0.9), "blue", mono=True), go(-3.4, -1.8, 1.3, "0.2", "amber"), T("0", 0, 1.3, "0.2", 1.4, "green", mono=True), T("= yes", 2.2, 1.3, "0.2", 0.6, "green"), T("1, 2, 3 ...  = no", 5.8, 1.3, "0.3", 0.55, "red"), T("0 = no mistake. there are many ways to fail, one to win", 0, -0.4, "1.0", 0.5, "soft"), T("so if can ask every command", 0, -1.5, "1.1", 0.6, "amber")]),
  "And here's the secret of if. |It doesn't understand questions at all. It only runs a command, |and looks at its number at the end. Zero means yes. |Everything else means no.",
  ("|Why is zero a yes? Because there's only one way to succeed, but many ways to fail. You know these numbers from kill, and from curl. |So if can ask every command on your system. Is this user there? Does this server answer?", "if runs a command: 0 = yes"))
L.scene("test", "The most useful questions", dict(type="stage", acc="blue", items=[
    *[B(t, -5.2 + (i % 2) * 10.4 - (i % 2) * 0.0, 3.1 - (i // 2) * 1.7, a, (5.8, 1.3, 0.9), c, mono=True, sub=u, h=0.52, hot=[a]) for i, (t, u, a, c) in enumerate([('[ -f "$file" ]', "is it a file?", "0.1", "green"), ('[ -d "$dir" ]', "is it a folder?", "0.2", "blue"), ('[ -z "$name" ]', "is it empty?", "0.3", "red"), ('[ "$a" = "$b" ]', "the same text?", "0.4", "violet")])], T("spaces inside the brackets, always", 0, -0.2, "1.0", 0.6, "amber"), row('[ -z "$dir" ] && exit 1', -1.7, "1.1", "red", w=9.6, h=0.56, hot=["1.1"])]),
  "For files and texts, there are square brackets. |F, is there a file with this name? |D, is it a folder? |Z, is this empty? |And the equals sign, are both texts the same?",
  ("|The bracket is a command by itself, so it needs a space on both sides. That's the most frequent mistake of all beginners. |And here's the test that was missing in the last lesson. Is the name of the folder empty? Then stop at once.", "Spaces in [ ]. Quotes around $"))
L.scene("for", "for: the same for every one", dict(type="stage", acc="violet", items=[
    row("for s in web1 web2 db1; do", 3.4, "0.1", "violet", x=-3.0, w=9.2, h=0.54, hot=["0.1"]), row('  ssh "$s" "df -h /"', 2.3, "0.2", "green", x=-3.0, w=9.2, h=0.54), row("done", 1.2, "0.3", "violet", x=-3.0, w=9.2, h=0.54), *[B(t, 5.8, 3.4 - i * 1.25, "0.2", (3.8, 1.0, 0.9), "blue", mono=True, d=i * 22, h=0.55) for i, t in enumerate(["web1", "web2", "db1"])], row("for f in *.log; do gzip \"$f\"; done", -0.7, "1.0", "amber", w=12, h=0.52, hot=["1.0"]), T("while read -r line: through a file, line by line", 0, -2.0, "1.1", 0.5, "soft")]),
  "And now the loop. |For S, in, and then a list. The first time, S is web one, |and everything between do and done runs. Then S is web two, then D B one. |Three servers, or three hundred, the script stays the same.",
  ("|With a star, the list is made of files. Every log file, one after the other. |And with while, read, you go through a file, line by line, until it's at its end.", "for each one: do this. done"))
L.scene("func", "Functions: give a block a name", dict(type="stage", acc="green", items=[
    lap([line("alarm() {", "0.1", color="green", hl="0.1"), line("  echo \"$(date +%T) ALARM: $1\"", "0.2", color="amber"), line("}", "0.1", color="green"), line("alarm \"disk full\"", "0.3", color="red", hl="0.3"), line("alarm \"web1 is silent\"", "0.3", d=14, color="red")], x=-3.0, s=1.28, fs=48), T("your own command", 6.1, 2.4, "0.1", 0.46, "green"), T("$1 = what you say", 6.1, 1.4, "0.2", 0.44, "amber"), T("change it in one place", 6.1, 0.0, "1.0", 0.4, "soft")]),
  "If you need the same lines in three places, don't copy them. |Give them a name, two brackets, and the lines between curly ones. That's a function. |Inside, dollar one is what you say behind it. |And now you've got your own command, alarm.",
  ("|If you want to send it to your phone one day, you change it in one place, and not in three. And your script can be read like a text.", "Used twice? Give it a name"))

L.scene("app1", "Real application 1: a guard that only wakes you when it counts", dict(type="stage", acc="amber", items=[
    lap([line("for s in web1 web2 db1; do", "0.1", color="violet"), line("  used=$(ssh \"$s\" df / | awk", "0.2", color="blue"), line("    'NR==2{print $5+0}')", "0.2", d=4, color="blue"), line("  if (( used > 90 )); then", "0.3", color="amber"), line("    alarm \"$s: $used %\"", "0.3", d=6, color="red"), line("  fi", "0.3", d=8, color="amber"), line("done", "0.1", d=8, color="violet")], x=-3.0, s=1.28, fs=44), T("web1   40", 6.2, 2.6, "0.4", 0.5, "green", mono=True), T("web2   38", 6.2, 1.8, "0.4", 0.5, "green", mono=True, d=12), T("db1   95 !", 6.2, 1.0, "0.4", 0.6, "red", mono=True, d=24), T("silence = fine", 6.2, -0.4, "1.0", 0.48, "soft")]),
  "Application one. Now we put it together. |For every server, |ask how full the disk is, and take only the number. |If it's more than ninety, raise the alarm. |Two are fine, and you hear nothing. One is at ninety five, and you get one message.",
  ("|Real monitoring systems do exactly this, only with nicer pictures. And the limit is the important part. If a guard shouts too often, people stop listening. Then the one real alarm is lost.", "Only shout when it counts"))
L.scene("app2", "Real application 2: a small guard against password robots", dict(type="stage", acc="red", items=[
    row("grep 'Failed' | awk | sort | uniq -c", 3.4, "0.1", "blue", w=12, h=0.52), row("while read -r n ip; do", 2.1, "0.2", "violet", x=-3.0, w=8.8, h=0.52), row("  if (( n > 20 )); then", 1.0, "0.3", "amber", x=-3.0, w=8.8, h=0.52), row("    sudo ufw deny from \"$ip\"", -0.1, "0.4", "red", x=-3.0, w=8.8, h=0.5, hot=["0.4"]), T("203.0.113.9   412", 5.4, 1.6, "0.3", 0.48, "red", mono=True), T("198.51.100.7   2", 5.4, 0.7, "0.3", 0.48, "green", mono=True, d=10), T("fail2ban does this, and lets them go after some time", 0, -1.7, "1.0", 0.5, "green")]),
  "Application two. Do you remember the pipe that counts failed logins? |For every address, you get a number. |While read takes them, line by line, |and asks, more than twenty? |Then the firewall closes the door for this address.",
  ("|That's the idea of a famous program, fail to ban. It does it better. It watches all the time, and it opens the door again after some minutes. Because perhaps it was only Asha, on holiday, with a forgotten password. So on a real server, take the ready program. But now you know what's inside.", "Count, compare, close: fail2ban"))
L.scene("app3", "Real application 3: all at once, or one after the other?", dict(type="stage", acc="violet", items=[
    T("19 July 2024", -5.6, 3.3, "0", 0.6, "soft"), T("more than 8 million computers", 2.4, 3.3, "0.1", 0.7, "red"), T("one bad update. everywhere at once", 0, 2.2, "0.1", 0.55, "red", d=16), *[B(t, -5.7 + i * 5.7, 0.6, a, (4.6, 1.3, 0.9), c, sub=u, h=0.7) for i, (t, u, a, c) in enumerate([("1", "one test machine", "1.0", "green"), ("10", "is everything fine?", "1.1", "amber"), ("all", "only now", "1.2", "blue")])], go(-3.2, -2.5, 0.6, "1.1"), go(2.5, 3.2, 0.6, "1.2"), T("if it fails: break", 0, -1.4, "1.2", 0.65, "red", mono=True, d=12)]),
  "Application three. July, twenty twenty four. |A security company, CrowdStrike, sends a bad update to all its customers at the same time. More than eight million Windows computers crash. Airports stand still, and hospitals, too. The repair was ready soon, but many machines had to be repaired by hand.",
  ("A loop is powerful. It also makes your mistake a hundred times. So good people do it in rings. |First one machine. |Then ten, and look if everything's fine. |And only then, all. And if one fails, break. This word leaves the loop at once. The company itself now does it this way.", "A loop repeats your mistakes, too"))

L.doubts(
  ("[ 5 > 3 ] makes a strange file", [T("> means: write into a file!", 0, 2.8, "0.1", 0.7, "red"), row("[ 5 -gt 3 ]     or     (( 5 > 3 ))", 1.2, "0.2", "green", w=11.8, h=0.56, hot=["0.2"])], "red",
    ("I wrote, five, greater, three, in square brackets. Now there's a file named three! |Because this sign means, write into a file. |Take G T, greater than, or the round brackets.", "")),
  ("= or == or -eq?", [B("=", -4.6, 2.6, "0.1", (5.6, 1.5, 0.9), "violet", mono=True, sub="for texts, in [ ]", h=0.9), B("==", 4.6, 2.6, "0.2", (5.6, 1.5, 0.9), "amber", mono=True, sub="for numbers, in (( ))", h=0.9)], "blue",
    ("One equals sign or two? |In square brackets, one, for texts. |In round ones, two, for numbers. There, only one would mean, set the value!", "")),
  ("My loop never ends", [T("Ctrl C", 0, 2.8, "0.1", 1.0, "amber", mono=True), T("does something change in every round?", 0, 1.4, "0.2", 0.6, "red"), T("i=$((i+1))", 0, 0.2, "0.2", 0.6, "green", mono=True, d=14)], "amber",
    ("My loop never ends! |First, Control C. |Then look if something changes in every round. Often, the line that counts up is missing.", "")),
  ("When should I take Python?", [T("starting programs, files: bash", 0, 2.8, "0.1", 0.62, "green"), T("calculating, data, more than 100 lines: Python", 0, 1.5, "0.2", 0.55, "blue")], "violet",
    ("When should I take Python instead? |To start programs and move files, bash is perfect. |If you calculate a lot, or your script gets longer than about a hundred lines, take Python. That's a course of its own here.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T('if [$a = "x"]; then', 0, 2.8, "0", 0.8, "red", until="1.0", mono=True), T('spaces, and quotes:  [ "$a" = "x" ]', 0, 0.8, "0.1", 0.75, "green", until="1.0", mono=True),
    T("make a copy of every .conf file", 0, 2.8, "1", 0.8, until="2.0"), B('for f in *.conf; do cp "$f" "$f.bak"; done', 0, 0.8, "1.1", (14.8, 1.4, 0.9), "green", mono=True, hot=["1.1"], until="2.0"),
    T("stop, if the folder is not there", 0, 2.8, "2", 0.8), B('[ -d "$dir" ] || exit 1', 0, 0.8, "2.1", (11, 1.4, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. What's wrong here? |The spaces in the brackets are missing, and the quotation marks around the dollar.",
  "Question two. Make a copy of every conf file. |For F, in star dot conf, copy it, with bak at the end.",
  "Question three. Stop, if the folder isn't there. |D, is it a folder? Or else, exit.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="if", color="amber", at="0.1", lines=["runs a command:", "0 means yes"]), dict(big="for", color="violet", at="0.2", lines=["the same,", "for every one"]), dict(big="name()", color="green", at="0.3", lines=["your own", "command"]), dict(big="break", color="red", at="0.4", lines=["first one,", "then all"])]),
  "Let us put it together. |If runs a command, and zero means yes. |For does the same for every one in the list. |A function is your own command. |And do it first for one machine, then for all.",
  "Now take your morning report, and teach it to be quiet, as long as everything is fine.")
L.scene("end", "", dict(type="end", next="Reading a login attack from logs"),
  "You can read logs, count, compare, and decide. Now we use all of it for a real case. A log from a night in which somebody tried to get in, hundreds of times. Did they make it? You're the detective. That's the next video. See you there.")
L.save()
