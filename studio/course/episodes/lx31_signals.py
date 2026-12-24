"""Linux 31 - Signals: kill, Ctrl C, Ctrl Z."""
from lesson import Lesson
L = Lesson(__file__, "lx31", "Signals", dict(
  title="kill, Ctrl C, Ctrl Z: Signals in Linux | Linux for Cyber Security 31",
  playlist="Linux for Cyber Security",
  description="""The command is called kill. But most of the time it doesn't kill anything. It sends a short message, and the program may even say no. In this lesson you learn what really happens when you press Ctrl C, and why kill -9 should be your last idea, not your first.

In this lesson:
- A signal: a tap on the shoulder
- Ctrl C, Ctrl Z, fg, bg and &
- kill: TERM asks, KILL doesn't ask
- What a program does in its last second
- pkill and killall, and how to hit only the right one
- nohup and tmux: when your work must go on without you
- Real applications: ten seconds to say goodbye, new settings without a pause, and the kernel that kills on its own
- Four common doubts, and three practice questions

Commands in this lesson: kill, kill -9, kill -l, Ctrl+C, Ctrl+Z, jobs, fg, bg, pkill, pgrep -a, nohup

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["KILL DOES", "NOT KILL ?"], items=[dict(k="block", t="kill", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="green", at="0", mono=True), dict(k="block", t="kill -9", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'kill command', 'kill -9', 'sigterm vs sigkill', 'ctrl c ctrl z', 'linux signals', 'exit code 137', 'linux for beginners', 'learn linux', 'cyber security course']))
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
    lap([cmd("kill 4120", "0", p="$"), cmd("ps -p 4120", "0.1", p="$"), line(" PID TTY   TIME CMD", "0.1", d=12, color="soft"), line("4120 pts/0 0:09 convert", "0.1", d=16, color="red", hl="0.1")], x=-3.0, s=1.2, fs=52), T("still alive!", 6.1, 2.6, "0.1", 0.75, "red"), T("kill does not kill", 6.1, 0.8, "0.2", 0.5, "amber")]),
  "A program hangs. You type kill, and its number. |But look, it's still there! Is the command broken? |No. The command kill doesn't kill at all. It only sends a short message.",
  "And the program may read it, and think about it, and even ignore it. Why did somebody build it like this? Because in most cases, it saves your data. Let me show you.")
L.scene("title", "", dict(type="title", text="Signals", n=31, at="0.1"),
  "Lesson thirty one. |Signals. Kill, control C, control Z.")
L.scene("tap", "A signal is a tap on the shoulder", dict(type="stage", acc="green", items=[
    B("you", -6.4, 2.6, "0", (3.2, 1.4, 0.9), "blue"), go(-4.6, -2.4, 2.6, "0.1", "amber"), B("kernel", -0.4, 2.6, "0.1", (3.6, 1.4, 0.9), "amber", sub="may you do this?"), go(1.6, 3.8, 2.6, "0.2", "green"), B("process", 6.0, 2.6, "0.2", (3.8, 1.4, 0.9), "green"), T("only a number, no text", 0, 1.0, "0.3", 0.55, "soft"), *[B(t, -6.0 + i * 6.0, -0.7, a, (5.4, 1.4, 0.9), c, sub=u, hot=[a], h=0.5) for i, (t, u, a, c) in enumerate([("clean up, then stop", "the usual way", "1.0", "green"), ("ignore it", "allowed", "1.1", "amber"), ("nothing prepared", "then the kernel stops it", "1.2", "red")])]]),
  "A signal is like a tap on the shoulder. You tell the kernel, please tap this process. |The kernel looks if you may do that. You can only tap your own ones, only root can tap everybody. |Then the process is interrupted. |There's no text in it, only a number, what kind of tap it was.",
  ("And then, there are three possibilities. |The program has prepared something for this moment, it cleans up, and stops. |Or it ignores it. |Or it has prepared nothing, then the kernel stops it.", "Signal = a tap with a number"))
L.scene("keys", "Ctrl C and Ctrl Z", dict(type="stage", acc="blue", items=[
    B("Ctrl + C", -4.6, 3.0, "0.1", (6.4, 1.4, 0.9), "red", sub="INT: please stop"), B("Ctrl + Z", 4.6, 3.0, "0.2", (6.4, 1.4, 0.9), "violet", sub="TSTP: freeze"), T("frozen: no core, but it keeps its memory", 4.4, 1.6, "0.2", 0.4, "soft", d=12), B("fg", -5.6, -0.2, "1.0", (4.4, 1.4, 0.9), "green", mono=True, sub="to the front again"), B("bg", 0, -0.2, "1.1", (4.4, 1.4, 0.9), "blue", mono=True, sub="go on in the background"), B("command &", 5.6, -0.2, "1.2", (4.8, 1.4, 0.9), "amber", mono=True, sub="start it there at once")]),
  "Two taps are on your keyboard. |Control C means, please stop. |Control Z means, freeze. The program isn't finished. It stands still in the middle of its work, and waits.",
  ("|With F G, it comes back to the front, and goes on. |With B G, it goes on in the background, and you can type something else. |And with an ampersand at the end, you start it there from the beginning. Many beginners press control Z to quit a program, and after an hour, they have ten frozen editors.", "Ctrl C = stop.   Ctrl Z = freeze"))
L.scene("two", "TERM asks. KILL doesn't", dict(type="stage", acc="red", items=[
    B("kill 4120", -4.8, 3.2, "0", (6.6, 1.2, 0.9), "green", mono=True, sub="signal 15, TERM"), *[B(t, -4.8, 1.7 - i * 1.05, "0.1", (6.6, 0.85, 0.8), "steel", h=0.42, d=i * 14) for i, t in enumerate(["save the open work", "close the files", "say goodbye to the others"])], B("kill -9 4120", 4.8, 3.2, "1.0", (6.6, 1.2, 0.9), "red", mono=True, sub="signal 9, KILL", hot=["1.0"]), T("the program is never asked", 4.8, 1.6, "1.1", 0.48, "red"), T("half a file. a lock left behind", 4.8, 0.6, "1.2", 0.45, "amber")]),
  "And now, kill. Without a number, it sends TERM, that means, please finish. |A good program now saves its work, closes its files, and says goodbye. That needs a moment, and that's why it was still there.",
  ("|With minus nine, it's different. |This signal doesn't go to the program at all. The kernel just takes the process away. It can't be ignored, but nothing is saved, either. |There may be half a file on the disk, or a lock that nobody opens any more. So first kill, wait some seconds, and only then, minus nine.", "First kill. Wait. Then, if you must, kill -9"))
L.scene("name", "Hit the right one", dict(type="stage", acc="amber", items=[
    lap([cmd("pgrep -a python", "0.1", p="$"), line("5201 python3 shop.py", "0.1", d=12, color="green"), line("5388 python3 test.py", "0.1", d=16, color="amber", hl="0.2"), cmd("pkill -f test.py", "0.2", p="$")], x=-3.0, s=1.2, fs=54), T("look first", 6.1, 2.8, "0.1", 0.6, "green"), T("then shoot", 6.1, 1.8, "0.2", 0.6, "amber"), T("pkill python:", 6.1, 0.3, "1.0", 0.45, "red", mono=True), T("the shop is gone, too", 6.1, -0.4, "1.0", 0.4, "red", d=8)]),
  "You don't have to look for the number. |P grep shows all processes with this name, and with A, the whole line. |P kill sends the signal to the ones that fit. Here, only to the test.",
  ("|If you only say python, the shop is gone, too. So always look with P grep first, with exactly the same words. And never as root, if you don't need it. Then the worst thing that can happen is your own.", "First pgrep, then pkill"))
L.scene("stay", "When it must go on without you", dict(type="stage", acc="violet", items=[
    B("your laptop", -6.0, 2.8, "0", (4.0, 1.4, 0.9), "blue", sub="the lid closes"), go(-3.8, -1.7, 2.8, "0.1", "red"), B("shell", 0, 2.8, "0", (3.2, 1.4, 0.9), "steel"), go(1.8, 3.6, 2.8, "0.1", "red", d=12), B("long copy", 6.0, 2.8, "0", (4.4, 1.4, 0.9), "red", sub="HUP: stops!"), row("$ nohup ./copy.sh &", 0.6, "1.0", "green", x=-4.2, w=7.6, h=0.52, hot=["1.0"]), row("$ tmux", 0.6, "1.1", "blue", x=4.6, w=6.0, h=0.55, hot=["1.1"]), T("ignores the goodbye", -4.2, -0.4, "1.0", 0.42, "soft"), T("a room that stays open", 4.6, -0.4, "1.1", 0.42, "soft")]),
  "You're connected to a server, a copy needs three hours, and you close your laptop. |The connection is gone, and your programs usually get the signal H U P, hang up. It comes from the time of the telephone. And the copy stops in the middle.",
  ("|With no hup in front, the program ignores this tap, and goes on. |Or you use tmux. It's a room on the server which stays open. You leave, you come back tomorrow, and everything is as before.", "Long work on a server: nohup or tmux"))

L.scene("app1", "Real application 1: ten seconds to say goodbye", dict(type="stage", acc="blue", items=[
    B("docker stop shop", -5.4, 2.8, "0", (5.6, 1.3, 0.9), "blue", mono=True, h=0.48), go(-2.4, -1.4, 2.8, "0.1"), B("TERM", 0.2, 2.8, "0.1", (3.0, 1.3, 0.9), "green", mono=True), go(1.9, 3.7, 2.8, "0.2", "amber"), T("10 s", 2.8, 3.5, "0.2", 0.55, "amber"), B("KILL", 5.5, 2.8, "0.2", (3.2, 1.3, 0.9), "red", mono=True, hot=["0.2"]), T("finish the orders, close the database", 0, 1.2, "1.0", 0.55, "green"), T("Kubernetes: 30 seconds, then KILL", 0, 0.1, "1.1", 0.5, "soft"), T("always 10 seconds? your program ignores TERM", 0, -1.3, "1.2", 0.5, "red")]),
  "Application one. A shop runs in a container, and gets a new version. What does docker stop do? Exactly what you've learned. |First TERM, please finish. |Then it waits for some seconds, normally ten on Linux, and only then comes KILL.",
  ("|In this time, a good shop finishes the open orders, and closes its database. |Big systems with Kubernetes do the same, with thirty seconds. |And if your container always needs exactly ten seconds to stop, you know the reason now. Your program ignores the polite message.", "TERM, wait, KILL"))
L.scene("app2", "Real application 2: new settings without a pause", dict(type="stage", acc="green", items=[
    B("nginx, the master", -5.2, 2.7, "0", (5.8, 1.4, 0.9), "blue"), T("HUP", -1.1, 3.3, "0.1", 0.6, "amber", mono=True), go(-2.0, -0.2, 2.7, "0.1", "amber"), B("new workers", 4.0, 3.3, "0.2", (6.4, 1.1, 0.9), "green", sub="new settings, new visitors", hot=["0.2"]), B("old workers", 4.0, 1.5, "0.3", (6.4, 1.1, 0.9), "steel", sub="finish their visitors, then go"), T("nobody is thrown out", 0, -0.2, "1.0", 0.7, "green"), T("mistake in the settings? the old ones stay", 0, -1.4, "1.1", 0.48, "soft")]),
  "Application two. A web server has thousands of visitors, and you change its settings. Must you stop it? No. |You send it the signal H U P. For a server, this old signal has a new meaning, read your settings again. |It starts new workers with the new settings. |And the old ones serve their visitors to the end, and then they go.",
  ("|Nobody is thrown out, and nobody notices anything. |And if there's a mistake in the new settings, it stays with the old ones. So a signal can also be a friendly message, not only the end.", "HUP to a server = read your settings again"))
L.scene("app3", "Real application 3: the kernel kills on its own", dict(type="stage", acc="red", items=[
    dict(k="ram", pos=[-6.2, 2.4, 0], at="0", s=1.1), T("memory: full", -6.2, 0.9, "0", 0.5, "red"), B("shop 200 MB", -1.0, 3.2, "0.1", (4.6, 1.0, 0.9), "blue", h=0.44), B("database 6 GB", -1.0, 1.9, "0.1", (4.6, 1.0, 0.9), "red", h=0.44, d=8, hot=["0.2"]), go(1.6, 3.8, 1.9, "0.2", "red"), T("signal 9", 5.8, 1.9, "0.2", 0.7, "red"), row("Out of memory: Killed process 912 (postgres)", -0.3, "1.0", "amber", w=14, h=0.52), T("exit code 137  =  128 + 9", 0, -1.6, "1.1", 0.65, "green", mono=True)]),
  "Application three. A database is suddenly gone, at night, without a word in its own log. Who did it? |The memory was full. In this case, the kernel has to save the machine, and it chooses a process, often the biggest one. |It gets signal nine, and can't even write a last line.",
  ("But the kernel writes it down, |in its own log. Out of memory, killed process. |And if you ever see the code one hundred and thirty seven, you can read it now. One hundred twenty eight, plus nine. Somebody sent signal nine.", "137 = killed with signal 9"))

L.doubts(
  ("kill -9 doesn't work, either!", [T("D", -4.4, 2.8, "0.1", 1.2, "amber", mono=True), T("waits deep in the kernel, for a disk", -4.0, 1.5, "0.1", 0.42, "soft"), T("Z", 4.4, 2.8, "0.2", 1.2, "violet", mono=True), T("is dead already", 4.4, 1.5, "0.2", 0.42, "soft")], "red",
    ("Even minus nine doesn't help. How can that be? |If P S shows a D, it's waiting deep in the kernel, mostly for a broken disk or network. |And if it shows a Z, it's a zombie. You can't kill what's already dead.", "")),
  ("May I kill the processes of others?", [B("your own: yes", -4.6, 2.6, "0.1", (6.0, 1.4, 0.9), "green"), B("others: no", 4.6, 2.6, "0.2", (6.0, 1.4, 0.9), "red", sub="only root"), T("the same user number decides", 0, 0.7, "0.2", 0.5, "soft", d=12)], "blue",
    ("Can I stop the processes of other users? |Only your own. |For the others, you need root. It's the same number again that decides about files, too.", "")),
  ("How do I stop a program in a loop?", [T("Ctrl C", 0, 3.0, "0.1", 0.8, "green"), T("Ctrl \\", 0, 1.8, "0.2", 0.8, "amber"), T("a second terminal: pkill", 0, 0.6, "0.3", 0.65, "blue")], "green",
    ("My program runs in a loop, what do I press? |First, control C. |If it ignores that, control and backslash, that's a stronger one. |And if this doesn't help, a second terminal, and P kill.", "")),
  ("Why do attackers care about signals?", [B("security agent", -4.8, 2.6, "0.1", (6.0, 1.4, 0.9), "green"), go(-1.5, 1.2, 2.6, "0.1", "red"), B("kill", 3.4, 2.6, "0.1", (4.0, 1.4, 0.9), "red", mono=True, d=10), T("a silent watchman is an alarm", 0, 0.6, "0.2", 0.6, "amber")], "violet",
    ("What has this got to do with security? |The first thing that many attackers do is to stop the program that watches. |So a good company also gets an alarm when a watchman becomes silent.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    T("vim is gone: [1]+ Stopped", 0, 2.8, "0", 0.75, until="1.0", mono=True), T("fg", 0, 0.8, "0.1", 1.3, "green", until="1.0", mono=True),
    T("a database hangs. what do you type first?", 0, 2.8, "1", 0.65, until="2.0"), T("kill 912, and wait", 0, 0.8, "1.1", 0.9, "green", until="2.0", mono=True),
    T("container: exit code 137", 0, 2.8, "2", 0.75), T("signal 9: memory full, or somebody did it", 0, 0.8, "2.1", 0.65, "red")]),
  "Your turn. Question one. You pressed control Z, and vim is gone. How do you get it back? |F G. It was only frozen.",
  "Question two. A database hangs. What do you type first? |Kill, without minus nine, and give it time to save.",
  "Question three. A container ended with one hundred and thirty seven. What happened? |Signal nine. Mostly the memory was full, or it was too slow to say goodbye.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="signal", color="amber", at="0.1", lines=["a tap with", "a number"]), dict(size=0.56, big="Ctrl C, Z", color="blue", at="0.2", lines=["stop, or", "freeze"]), dict(big="TERM 15", color="green", at="0.3", lines=["asks: finish", "your work"]), dict(big="KILL 9", color="red", at="0.4", lines=["doesn't ask,", "saves nothing"])]),
  "Let us put it together. |A signal is a tap on the shoulder. |Control C asks to stop, and control Z freezes. |Kill asks politely, and gives time to save. |And minus nine takes the process away. Keep it for the end.",
  "Now start sleep, one thousand, freeze it, bring it back, send it to the background, and stop it with kill. Then you've used everything.")
L.scene("end", "", dict(type="end", next="Services and systemd"),
  "A web server has to run day and night. Who starts it when the machine boots? And who starts it again, if it crashes at three in the morning? That's the job of number one, and that's the next video. See you there.")
L.save()
