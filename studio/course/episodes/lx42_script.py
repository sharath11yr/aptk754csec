"""Linux 42 - Your first bash script."""
from lesson import Lesson
L = Lesson(__file__, "lx42", "Your first bash script", dict(
  title="Your First Bash Script: Let the Computer Type for You | Linux for Cyber Security 42",
  playlist="Linux for Cyber Security",
  description="""Every morning, the same four commands. Then write them into a file, and the computer types them for you. That is a program, and you wrote it. You already know nearly everything that you need.

In this lesson:
- A script is only a list of commands
- #! : the first line that everybody asks about
- chmod +x and ./ : why it doesn't start at first
- Variables, and the command inside a sentence: $( )
- $1: say something to your script
- set -euo pipefail: stop at the first mistake
- Real applications: an installer that erased disks because of two missing quotation marks, the script that deleted 34 million files at a university, and the morning report of an admin
- Four common doubts, and three practice questions

Commands in this lesson: nano morning.sh, chmod +x, ./morning.sh, bash -x, bash -n, set -euo pipefail

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["YOUR FIRST", "PROGRAM"], items=[dict(k="block", t="#!/bin/bash", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="amber", at="0", mono=True), dict(k="block", t="./morning.sh", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'bash script', 'shell scripting', 'shebang', 'bash variables', 'set -e', 'bash quotes', 'linux for beginners', 'learn linux', 'cyber security course']))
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




L.scene("hook", "", dict(type="stage", acc="amber", items=[
    *[row(t, 3.4 - i * 1.05, "0", "steel", x=-4.6, w=6.4, h=0.56, d=i * 10) for i, t in enumerate(["$ date", "$ df -h /", "$ uptime", "$ tail auth.log"])], T("every morning", -4.6, -0.9, "0", 0.55, "soft"), go(-1.1, 1.0, 1.8, "0.1", "green"), B("./morning.sh", 4.8, 1.8, "0.1", (6.4, 1.8, 0.9), "green", mono=True, sub="one line", hot=["0.1"], h=0.8), T("your first program", 4.8, -0.2, "0.2", 0.65, "amber")]),
  "Every morning, you check your server. The date, the disk, the load, the logs. Always the same four commands. |Now imagine you type only one. The computer does the rest, in the same order, and never forgets one. |That's a program. And you can write it today.",
  "You won't have to learn a new language for it. You've been speaking it for forty one lessons. You only have to write it down.")
L.scene("title", "", dict(type="title", text="Your first script", n=42, at="0.1"),
  "Lesson forty two. |Your first bash script.")
L.scene("list", "A script is a list of commands", dict(type="stage", acc="green", items=[
    lap([line("#!/bin/bash", "0.2", color="amber", hl="0.2"), line("# morning report", "0.3", color="soft"), line("echo \"Good morning\"", "0.1", color="green"), line("date", "0.1", d=6, color="green"), line("df -h /", "0.1", d=12, color="green"), line("uptime", "0.1", d=18, color="green")], x=-3.4, s=1.25, fs=54), T("who reads this file?", 5.8, 2.7, "0.2", 0.5, "amber"), T("bash, please", 5.8, 1.9, "0.2", 0.5, "amber", d=12), T("# = only for people", 5.8, 0.9, "0.3", 0.45, "soft"), T("from top to bottom", 5.8, -0.1, "1.0", 0.5, "green")]),
  "Open nano, and make a file, morning dot S H. |In it, you write the commands, one per line, exactly as you'd type them. |And in the very first line, hash, exclamation mark, slash bin, slash bash. It tells the kernel who shall read this file. |Any other line with a hash is a note for people. The computer skips it.",
  ("|Then bash goes through it from top to bottom, one line after the other. It waits until one command is ready, then it takes the next. There's no more magic in it.", "Line 1: who reads it. Then: commands"))
L.scene("run", "Why it doesn't start at first", dict(type="stage", acc="red", items=[
    row("$ ./morning.sh", 3.3, "0.1", "steel", x=-3.6, w=7.6, h=0.6), T("Permission denied", 4.4, 3.3, "0.1", 0.65, "red"), row("$ chmod +x morning.sh", 1.8, "0.2", "amber", x=-3.6, w=7.6, h=0.52, hot=["0.2"]), T("yes, this is a program", 4.4, 1.8, "0.2", 0.5, "amber"), row("$ ./morning.sh", 0.3, "0.3", "green", x=-3.6, w=7.6, h=0.6, hot=["0.3"]), T("it runs!", 4.4, 0.3, "0.3", 0.75, "green"), T("./ = here, in this folder", 0, -1.4, "1.0", 0.55, "soft")]),
  "Now start it. |Permission denied! Everybody gets this the first time. And you know why. |The file has no X. So give it one. |And now, it runs. Your first program!",
  ("|And why the point and the slash in front? Because bash looks for programs only in the folders of your path, and this folder isn't one of them. You know it from lesson twenty two, and you know that it's a good protection.", "chmod +x once, then ./name"))
L.scene("vars", "Give it a memory", dict(type="stage", acc="blue", items=[
    row('name="asha"', 3.3, "0.1", "green", x=-4.4, w=6.6, h=0.6, hot=["0.1"]), T("no spaces around =", 4.0, 3.3, "0.1", 0.5, "red"), row('echo "Hello, $name"', 1.9, "0.2", "blue", x=-3.8, w=7.8, h=0.56), T("Hello, asha", 4.4, 1.9, "0.2", 0.6, "green", mono=True), row('today=$(date +%F)', 0.4, "0.3", "amber", x=-3.8, w=7.8, h=0.56, hot=["0.3"]), T("run this, and take its answer", 4.6, 0.4, "0.3", 0.42, "amber"), row('cp notes.txt "notes-$today.txt"', -1.2, "1.0", "violet", w=11.6, h=0.54)]),
  "Your script can remember things. |A name, an equals sign, and the content. But no spaces around the equals sign. Bash would think that name is a command. |With a dollar in front, you get the content back. |And this is the most useful sign of all. Dollar, and brackets. Bash runs the command inside, and puts its answer here.",
  ("|So now you can build a name with the date of today, and every day, you've got a new copy. One line, and you have a small backup.", "$name = the content.   $(cmd) = the answer"))
L.scene("args", "Say something to your script", dict(type="stage", acc="violet", items=[
    row("$ ./backup.sh  photos  /mnt/usb", 3.1, "0", "steel", w=11.6, h=0.56), B("$0", -5.0, 1.1, "0.1", (3.4, 1.4, 0.9), "steel", mono=True, sub="its own name", h=0.7), B("$1", 0, 1.1, "0.2", (3.4, 1.4, 0.9), "green", mono=True, sub="photos", h=0.7, hot=["0.2"]), B("$2", 5.0, 1.1, "0.3", (3.4, 1.4, 0.9), "blue", mono=True, sub="/mnt/usb", h=0.7, hot=["0.3"]), T('folder="${1:-photos}"', 0, -0.9, "1.0", 0.6, "amber", mono=True), T("nothing said? then take photos", 0, -1.9, "1.0", 0.45, "soft", d=12)]),
  "How do you tell the script what you want? You write it behind the name, as with every other command. |Dollar zero is the script itself. |Dollar one is the first word. |Dollar two, the second. So the same script works for every folder.",
  ("|And if somebody forgets the word? With these signs, you give it a value for this case. Nothing said, then take photos. It looks strange, but you'll see it in many scripts.", "$1, $2 = the words behind the name"))
L.scene("safe", "Stop at the first mistake", dict(type="stage", acc="red", items=[
    row("cd /mnt/usb/old", 3.3, "0.1", "red", x=-3.8, w=7.4, h=0.56), T("the stick isn't there!", 4.6, 3.3, "0.1", 0.5, "red"), row("rm *.jpg", 2.1, "0.2", "red", x=-3.8, w=7.4, h=0.56, hot=["0.2"]), T("... in the wrong folder", 4.6, 2.1, "0.2", 0.5, "red"), B("set -euo pipefail", 0, 0.4, "0.3", (9.0, 1.3, 0.9), "green", mono=True, h=0.7, hot=["0.3"]), T("e: stop at an error", -5.4, -1.1, "1.0", 0.46, "green"), T("u: unknown name = error", 0, -1.1, "1.1", 0.46, "amber"), T("pipefail: in a pipe, too", 5.6, -1.1, "1.2", 0.46, "blue")]),
  "Now something very important. A script doesn't think. |It wants to go into a folder on the stick, but the stick isn't there. Bash prints an error, and just goes on! |And the next line deletes all pictures, in the wrong folder. |So write this line at the beginning, always.",
  ("|E, stop at the first error. |U, if you use a name that doesn't exist, that's an error, too. |And pipe fail, you know it from lesson eighteen. With this line, your script stops, before it does something stupid.", "Line 2 of every script"))

L.scene("app1", "Real application 1: two missing quotation marks", dict(type="stage", acc="red", items=[
    T("November 2001", -5.4, 3.3, "0", 0.6, "soft"), B("iTunes 2.0, installer", 3.0, 3.3, "0", (8.0, 1.1, 0.9), "blue", h=0.5), row("name of the disk:  My Disk", 1.8, "0.1", "amber", w=10, h=0.52), T("$disk   ->   My    and    Disk", 0, 0.6, "0.2", 0.65, "red", mono=True), T('"$disk"   ->   My Disk', 0, -0.4, "1.0", 0.65, "green", mono=True), T("some people lost a whole disk", 0, -1.7, "0.3", 0.55, "red")]),
  "Application one. In two thousand and one, Apple brings out a new version of iTunes. The installer is a script, and it wants to delete an old copy. |But some people have a disk with a space in its name. |Without quotation marks, bash makes two words out of it, and the command hits something completely different. |Some people lost everything on a disk. Apple took the installer back on the same day.",
  ("|The repair was nearly only quotation marks. So here's the rule for your whole life. A dollar always goes into quotation marks. Always.", 'Always "$name", never $name'))
L.scene("app2", "Real application 2: when a name is empty", dict(type="stage", acc="amber", items=[
    T("Kyoto University, December 2021", -4.2, 3.5, "0", 0.55, "soft"), dict(k="rack", pos=[6.6, 0.6, 0], at="0", s=0.95), row("delete old logs in  $folder", 2.0, "0.1", "amber", x=-2.6, w=9.4, h=0.56), T("new script, while the old one runs", -2.6, 0.9, "0.2", 0.5, "blue"), row("delete old logs in  ???", -0.3, "0.3", "red", x=-2.6, w=9.4, h=0.56, hot=["0.3"]), T("34 million files: gone", -2.6, -1.6, "0.4", 0.75, "red"), T("set -u  stops at a missing name", -2.6, -2.5, "1.0", 0.46, "green")]),
  "Application two. A big computer at Kyoto University, in Japan. Every day, |a script deletes old log files. |One day, a new version is copied over it, while the old one is still running. Bash reads a script piece by piece, so it continues in the middle of the new text. |And there, the names were never filled! |Thirty four million files of the researchers were deleted. Seventy seven terabytes.",
  ("|Nobody had asked, is there something in the name at all? With U, the script stops at a name that was never set. And for an empty one, you test it, and that's in the next lesson.", "Before you delete: is the name empty?"))
L.scene("app3", "Real application 3: the morning report", dict(type="stage", acc="green", items=[
    lap([line("#!/bin/bash", "0.1", color="soft"), line("set -euo pipefail", "0.1", d=4, color="soft"), line("echo \"Date: $(date +%F)\"", "0.2", color="green"), line("echo \"Disk: $(df -h / | awk", "0.3", color="blue"), line("     'NR==2{print $5}')\"", "0.3", d=4, color="blue"), line("echo \"Bad logins: $(grep -c", "0.4", color="red"), line("     'Failed' /var/log/auth.log)\"", "0.4", d=4, color="red")], x=-3.2, s=1.28, fs=42), T("Date: 2026-12-24", 6.0, 2.6, "0.2", 0.44, "green", mono=True), T("Disk: 33%", 6.0, 1.4, "0.3", 0.44, "blue", mono=True), T("Bad logins: 412", 6.0, 0.2, "0.4", 0.44, "red", mono=True), T("+ cron, 07:00", 6.0, -1.0, "1.0", 0.5, "amber")]),
  "Application three is yours. A small report, as many administrators have one. |The first lines, you know them. |The date. |How full is the disk? D F, and A W K takes the one number that you need. |And how many failed logins? Grep counts them.",
  ("|Give it to cron, for seven o'clock. And when you drink your coffee, the answer is already there. Look at it. Nearly every word in this script was a lesson of its own. And now they work together.", "All your lessons, in ten lines"))

L.doubts(
  ("How do I find the mistake?", [row("$ bash -x morning.sh", 2.8, "0.1", "amber", w=9.4, h=0.62, hot=["0.1"]), T("+ name=asha", 0, 1.5, "0.1", 0.55, "soft", mono=True, d=14), T("shows every line, before it runs", 0, 0.4, "0.2", 0.55, "green")], "amber",
    ("My script does something wrong. How do I find the mistake? |Start it with bash, minus X. |Then you see every line with its real values, just before it runs.", "")),
  ("bad interpreter: ^M. What is that?", [T("written on Windows", 0, 2.8, "0.1", 0.7, "amber"), T("an invisible sign at the end of every line", 0, 1.6, "0.1", 0.5, "soft", d=12), row("$ sed -i 's/\\r$//' morning.sh", 0.2, "0.2", "green", w=11, h=0.55)], "red",
    ("It says, bad interpreter. What's that? |The file was written on Windows. There, every line has an invisible sign at its end. |This line takes it away.", "")),
  ("Must the name end with .sh?", [T("no. Linux doesn't care", 0, 2.8, "0.1", 0.75, "green"), T("the first line and the x decide", 0, 1.6, "0.2", 0.55, "amber"), T(".sh is only for you", 0, 0.5, "0.2", 0.5, "soft", d=12)], "green",
    ("Must the name end with dot S H? |No, Linux doesn't care. |The first line, and the X, decide. The ending is only for you.", "")),
  ("My cd in the script does nothing", [B("your shell", -4.6, 2.6, "0.1", (5.4, 1.5, 0.9), "blue", sub="stays where it is"), B("the script", 4.6, 2.6, "0.1", (5.4, 1.5, 0.9), "violet", sub="a process of its own", d=10), T("source script.sh:  in your own shell", 0, 0.7, "0.2", 0.55, "green", mono=True)], "violet",
    ("My script says C D, but afterwards, I'm still in the old folder! |The script is a process of its own. It walks, not you. |With source, bash reads the lines in your own shell.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T('name = "asha"', 0, 2.8, "0", 0.95, "red", until="1.0", mono=True), T("no spaces around the =", 0, 0.8, "0.1", 0.95, "green", until="1.0"),
    T("./test.sh: Permission denied", 0, 2.8, "1", 0.8, "red", until="2.0", mono=True), B("$ chmod +x test.sh", 0, 0.8, "1.1", (9.0, 1.4, 0.9), "green", mono=True, hot=["1.1"], until="2.0"),
    T("a file name with the date of today", 0, 2.8, "2", 0.75), B('"log-$(date +%F).txt"', 0, 0.8, "2.1", (10.4, 1.4, 0.9), "green", mono=True, hot=["2.1"])]),
  "Your turn. Question one. What's wrong in this line? |The spaces. Without them, it's right.",
  "Question two. Permission denied. What's missing? |The X. C H mod, plus X.",
  "Question three. You want a file name with today's date. |Dollar, brackets, and date inside.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="#!", color="amber", at="0.1", lines=["who shall", "read this file"]), dict(big="set -euo", color="red", at="0.2", lines=["stop at the", "first mistake"]), dict(size=0.5, big='"$name"', color="green", at="0.3", lines=["always in", "quotation marks"]), dict(big="$( )", color="blue", at="0.4", lines=["the answer of", "a command"])]),
  "Let us put it together. |The first line says who reads the file. |The second one stops at the first mistake. |Every dollar goes into quotation marks. |And dollar with brackets takes the answer of a command.",
  "Now write your own morning report, with three lines that you really want to know every day.")
L.scene("end", "", dict(type="end", next="If, loops and functions"),
  "Your script says, the disk is ninety five percent full. Every morning, and nobody reads it. Couldn't it decide by itself when it's serious, and only then wake you up? And do it for fifty servers? That's the next video. See you there.")
L.save()
