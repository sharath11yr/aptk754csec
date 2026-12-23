"""Linux 29 - SUID, SGID and the sticky bit: a program with the rights of its owner."""
from lesson import Lesson
L = Lesson(__file__, "lx29", "SUID, SGID, sticky bit", dict(
  title="SUID, SGID and the Sticky Bit: The Strange s in rwsr-xr-x | Linux for Cyber Security 29",
  playlist="Linux for Cyber Security",
  description="""A normal user may not even read the file with the passwords. But every normal user can change their own password in it, without sudo. How can that be? The answer is one small letter: an s. And it is one of the first things that attackers and defenders look for on a Linux machine.

In this lesson:
- The riddle: who writes into /etc/shadow?
- SUID: the program runs with the rights of its owner
- Why this is useful, and why it is dangerous
- SGID on a folder: a team folder that works
- The sticky bit: why you can't delete other people's files in /tmp
- Real applications: twelve years of PwnKit, a repair with one letter, and ping without its s
- Four common doubts, and three practice questions

Commands in this lesson: ls -l /usr/bin/passwd, find / -perm -4000, chmod u-s, chmod g+s, ls -ld /tmp

Practise only on systems that are yours, or where you have permission.

Watch the playlist in order. Every video builds on the last one.

#linux #cybersecurity #linuxforbeginners""",
  thumb=dict(lines=["WHAT IS THIS", "SMALL s ?"], items=[dict(k="block", t="rwxr-xr-x", pos=[-4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="steel", at="0", mono=True), dict(k="block", t="rwsr-xr-x", pos=[4.4, -0.9, 0], size=[7.0, 2.0, 0.9], color="red", at="0", mono=True, hot=["0"], hold=400)]),
  tags=['linux', 'suid', 'sgid', 'sticky bit', 'pwnkit', 'privilege escalation defense', 'linux permissions', 'linux security', 'learn linux', 'cyber security course']))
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
    B("asha", -6.2, 2.8, "0", (3.4, 1.4, 0.9), "green", mono=True), B("passwd", -0.8, 2.8, "0", (4.2, 1.4, 0.9), "blue", mono=True), go(-4.3, -3.1, 2.8, "0", "green"), row("-rw-r----- root shadow", 1.3, "0.1", "red", x=5.0, w=7.4, h=0.46), B("/etc/shadow", 5.6, 2.8, "0.1", (4.8, 1.4, 0.9), "violet", mono=True), go(1.5, 3.0, 2.8, "0.2", "green"), T("may not even read it ...", 0, -0.3, "0.1", 0.55, "red"), T("... but the new password gets in?", 0, -1.3, "0.2", 0.55, "green")]),
  "Asha is a normal user, and wants a new password. That's one command, without sudo. |But the password is in the file shadow, and Asha may not even read this file! |And still, the new password gets in. Who wrote it?",
  "In the rights of this one program, there's a small letter that you haven't seen yet. It's one of the first things that attackers look for on a Linux machine, and defenders, too.")
L.scene("title", "", dict(type="title", text="SUID, SGID, sticky bit", n=29, at="0.1"),
  "Lesson twenty nine. |S U I D, S G I D, and the sticky bit.")
L.scene("s", "The s instead of the x", dict(type="stage", acc="amber", items=[
    lap([cmd("ls -l /usr/bin/passwd", "0", p="$"), line("-rwsr-xr-x root root passwd", "0", d=16, color="amber", hl="0.1")], x=-3.0, s=1.2, fs=52), T("s", 6.1, 2.8, "0.1", 1.6, "red", mono=True), T("x + SUID", 6.1, 1.5, "0.1", 0.55, "soft"), T("runs as its owner,", 6.1, 0.3, "0.2", 0.45, "green"), T("not as you", 6.1, -0.4, "0.2", 0.45, "green", d=8)]),
  "Let us look at the program. |Do you see it? In the piece for the owner, there's no X, but an S. That's S U I D, set user I D. |It means, this program doesn't run with your rights. It runs with the rights of its owner. And the owner is root.",
  ("Think of a post box in a wall. You can't go into the office, but you can put your letter through the slot, and somebody inside puts it in the right place. This program is the slot.", "SUID: runs with the rights of the owner"))
L.scene("how", "What happens inside", dict(type="stage", acc="green", items=[
    B("asha = 1000", -6.0, 3.0, "0.1", (4.4, 1.3, 0.9), "green", mono=True, h=0.5, sub="starts passwd"), go(-3.6, -2.4, 3.0, "0.2"), B("who started me?  1000", 1.2, 3.5, "0.2", (6.6, 1.0, 0.9), "blue", h=0.46), B("which rights?  0", 1.2, 2.2, "0.3", (6.6, 1.0, 0.9), "red", h=0.46, hot=["0.3"]), B("/etc/shadow", 6.6, 0.2, "1.1", (4.4, 1.3, 0.9), "violet", mono=True, sub="only line: asha"), T("old password right?", -4.6, 0.7, "1.0", 0.5, "amber"), T("only asha's own line!", -4.6, -0.3, "1.0", 0.5, "amber", d=16), go(-1.4, 4.2, 0.2, "1.1", "green"), T("the program itself must be strict", 0, -1.7, "1.2", 0.55, "red")]),
  "Inside, it's very clever. |Asha starts the program. |And now it has two numbers. Who started me? One thousand. |With which rights do I work? Zero, root. I made such a program for a test, and Linux showed me exactly these two numbers.",
  ("So the program knows who you are. |It asks for your old password, and it only changes your own line. |Then it writes, as root, and it's finished. |But do you see the point? All the security is now in this program. If it has one mistake, everybody can use the rights of root.", "Two numbers: who started it, and whose rights"))
L.scene("sgid", "s for the group: a folder for a team", dict(type="stage", acc="blue", items=[
    B("team folder", -5.2, 3.0, "0", (5.4, 1.4, 0.9), "amber", sub="group: team"), B("report by asha", 3.6, 3.0, "0.1", (6.4, 1.3, 0.9), "red", sub="group: asha   ravi can't change it"), B("$ sudo chmod g+s project", -3.6, 0.9, "0.2", (8.6, 1.2, 0.9), "green", mono=True, h=0.48, hot=["0.2"]), T("drwxrwsr-x", 5.0, 0.9, "0.2", 0.75, "blue", mono=True), B("new report", 0, -1.0, "1.0", (7.6, 1.4, 0.9), "green", sub="group: team, by itself", hot=["1.0"])]),
  "The S can also be at the group. On a folder, it's harmless, and very useful. A team shares a folder. |Asha makes a new report, but it belongs to the group Asha. So Ravi can't work with it. |Now we set S G I D on the folder.",
  ("|From now on, every new file in it gets the group of the folder, by itself. I tried it, and even new folders in it take over the S. Together with a mask that lets the group write, the team can work.", "g+s on a folder: new files get its group"))
L.scene("sticky", "t: the sticky bit", dict(type="stage", acc="violet", items=[
    T("drwxrwxrwt   /tmp", 0, 3.4, "0", 0.9, "violet", mono=True), T("everybody may write here", 0, 2.3, "0.1", 0.5, "soft"), B("asha.tmp", -4.6, 0.9, "0.2", (4.6, 1.2, 0.9), "green", mono=True), B("ravi: rm asha.tmp", 3.8, 0.9, "0.2", (7.0, 1.2, 0.9), "blue", mono=True, h=0.5, d=10), T("Operation not permitted", 0, -0.6, "0.3", 0.65, "red"), T("only the owner may delete it", 0, -1.7, "1.0", 0.55, "green")]),
  "And there's a third letter, a T at the very end. You find it at the folder slash T M P. |Everybody may write here, because programs need a place for small temporary files. But you know, whoever may write into a folder may also delete in it. |So could Ravi delete the files of Asha? |No! Because of the T.",
  ("|With the sticky bit, only the owner of a file may delete or rename it, or the owner of the folder, or root. A long time ago, this bit had another job, to keep a program in the memory, so it stuck there. Only the name is left.", "t: in this folder, only delete what is yours"))
L.scene("num", "The fourth number", dict(type="stage", acc="amber", items=[
    *[B(t, -5.7 + i * 5.7, 2.6, a, (5.0, 1.9, 0.9), c, mono=True, sub=u, hot=[a], h=1.0) for i, (t, u, a, c) in enumerate([("4", "SUID    4755", "0.1", "red"), ("2", "SGID    2775", "0.2", "blue"), ("1", "sticky    1777", "0.3", "violet")])], B("$ find / -xdev -perm -4000 2>/dev/null", 0, 0.1, "1.0", (14.0, 1.3, 0.9), "green", mono=True, hot=["1.0"]), T("my small test machine: 11 programs", 0, -1.4, "1.1", 0.5, "soft")]),
  "Now you understand numbers with four digits. |A four in front is S U I D. |A two is S G I D. |And a one is the sticky bit.",
  ("And with that, you can find all programs with an S. You know this line from the lesson about find. |On my small test machine, there are eleven, and they're all well known. Passwd, S U, sudo, mount, and some more. Write down your list today. If there's one more tomorrow, you want to know why.", "Know your list"))

L.scene("app1", "Real application 1: twelve years of PwnKit", dict(type="stage", acc="red", items=[
    row("-rwsr-xr-x root root pkexec", 3.2, "0", "amber", w=11, h=0.52), go(-6.4, 6.4, 1.6, "0.1", "red"), T("May 2009", -6.0, 0.9, "0.1", 0.5, "soft"), T("January 2022", 5.8, 0.9, "0.2", 0.5, "red"), T("one mistake in one program with an s", 0, 0.1, "0.2", 0.55, "red"), B("every user", -4.2, -1.4, "0.3", (4.6, 1.2, 0.9), "blue"), go(-1.7, 1.5, -1.4, "0.3", "red"), B("root", 4.0, -1.4, "0.3", (4.6, 1.2, 0.9), "red", mono=True, d=8)]),
  "Application one. There's a program called P K exec. It has an S, and it's on nearly every big Linux system. |In May two thousand nine, a small mistake came into it. |And only in January twenty twenty two, the company Qualys found it. More than twelve years later! |Every normal user could become root with it. They called it Pwn Kit.",
  ("Nobody had done something wrong with the rights. The S was right. But the program had a mistake. That's why every S is a risk, and why you want as few of them as possible, and all updates.", "Every s = a program that must be perfect"))
L.scene("app2", "Real application 2: a repair with one letter", dict(type="stage", acc="green", items=[
    T("the update is not there yet", 0, 3.6, "0", 0.55, "amber"), row("-rwsr-xr-x pkexec", 2.4, "0.1", "red", w=8.6, h=0.55), B("$ sudo chmod 0755 /usr/bin/pkexec", 0, 0.9, "0.1", (12.4, 1.3, 0.9), "green", mono=True, hot=["0.1"]), row("-rwxr-xr-x pkexec", -0.7, "0.2", "green", w=8.6, h=0.55), T("the mistake is still there, but without power", 0, -1.9, "1.0", 0.5, "soft")]),
  "Application two is about the same evening. Imagine a company with a thousand servers, and the update isn't ready for all of them. What do you do? |Qualys and other security teams gave the same advice. Take the S away. |Now the program runs with the rights of whoever starts it.",
  ("|The mistake is still in it, but there's no power behind it any more. Some windows that ask for a password don't work for a while, that's the price. Then comes the update, and brings the S back. One letter gave a thousand servers time.", "No s, no power"))
L.scene("app3", "Real application 3: ping without its s", dict(type="stage", acc="blue", items=[
    B("ping, for many years", -4.6, 3.0, "0", (7.0, 1.3, 0.9), "red", sub="SUID root, for one small thing"), T("raw packets", 4.6, 3.0, "0.1", 0.6, "amber"), B("one single right", -4.6, 0.9, "0.2", (7.0, 1.3, 0.9), "amber", sub="cap_net_raw", hot=["0.2"]), B("a safe door in the kernel", 4.6, 0.9, "0.3", (7.4, 1.3, 0.9), "green", sub="today on many systems", hot=["0.3"]), T("less power for the same job", 0, -1.2, "1.0", 0.7, "green")]),
  "Application three shows how Linux gets better. Do you know ping? It asks another computer, are you there? For many years, it had an S, all the power of root, |only because it had to build one special kind of packet. Then the power was cut into small pieces, |and ping got only one of them. |And today, on many systems, the kernel has a safe door for exactly this job, and ping needs nothing at all.",
  ("|The same work, with less and less power. That's how good security grows. If you find a program with an S, ask the same question. Does it really need all of this?", "Give one right, not all"))

L.doubts(
  ("Can I put an s on my own script?", [T("#!/bin/bash  with s", 0, 2.8, "0", 0.7, "amber", mono=True), T("Linux ignores it", 0, 1.4, "0.1", 0.85, "red"), T("too easy to trick a script", 0, 0.2, "0.2", 0.5, "soft")], "red",
    ("Can I give an S to my own script, so that it runs as root? |Linux ignores the S on scripts. I tried it. |Scripts are too easy to trick. Use a small rule for sudo instead.", "")),
  ("What is a big S?", [T("rwSr--r--", 0, 2.8, "0", 0.95, "amber", mono=True), T("s, but no x under it", 0, 1.4, "0.1", 0.6, "red"), T("it can't be started: mostly a mistake", 0, 0.3, "0.1", 0.5, "soft", d=12)], "amber",
    ("Sometimes it's a capital S. What's that? |It means, S U I D is set, but the X is missing under it. So it can't even be started. It's mostly a mistake.", "")),
  ("Is every program with an s dangerous?", [B("/usr/bin/passwd", -4.4, 2.6, "0.1", (6.6, 1.4, 0.9), "green", mono=True, sub="known, needed"), B("/tmp/.x", 4.6, 2.6, "0.2", (5.4, 1.4, 0.9), "red", mono=True, sub="alarm!", hot=["0.2"]), T("a known place, a known package", 0, 0.7, "0.3", 0.55, "amber")], "red",
    ("Is every S an attack? No. |The system needs some of them. |But an S on a file in T M P, or in a home folder, is an alarm. |Ask, which package does it belong to?", "")),
  ("Is chmod 1777 the same as 777?", [T("777", -4.4, 2.6, "0.1", 1.2, "red", mono=True), T("all may delete everything", -4.4, 1.3, "0.1", 0.45, "soft"), T("1777", 4.4, 2.6, "0.2", 1.2, "amber", mono=True), T("only delete your own", 4.4, 1.3, "0.2", 0.45, "soft")], "violet",
    ("So is one seven seven seven the same as seven seven seven? |With three sevens, everybody can delete everything. |With the one in front, only their own files. It's made for places like T M P, not for your website.", "")))
L.scene("practice", "Try it yourself: three questions", dict(type="stage", acc="violet", items=[
    row("-rwsr-xr-x root root mount", 2.8, "0", "steel", w=11, h=0.55, until="1.0"), T("ravi starts it. with whose rights?", 0, 1.5, "0", 0.55, "soft", until="1.0", d=10), T("root", 0, 0.0, "0.1", 1.1, "red", until="1.0"),
    T("new files should belong to the group team", 0, 2.8, "1", 0.65, until="2.0"), B("$ chmod g+s project", 0, 0.8, "1.1", (9.0, 1.5, 0.9), "green", mono=True, hot=["1.1"], until="2.0"),
    row("-rwsr-xr-x root root /home/guest/.cache/x", 2.8, "2", "red", w=14, h=0.5), T("found this morning. what now?", 0, 1.6, "2", 0.55, "soft", d=10), T("don't start it, don't delete it: report it", 0, 0.0, "2.1", 0.65, "amber")]),
  "Your turn. Question one. Ravi starts this program. With whose rights does it run? |With the rights of root.",
  "Question two. In a team folder, all new files should get the group of the folder. |G, plus S.",
  "Question three. You find this in the home of a guest. What do you do? |Don't start it, and don't delete it at once. It's a trace. Tell the security team, and look who made it, and when.")
L.scene("recap", "Recap", dict(type="cards", acc="green", items=[
    dict(big="SUID", color="red", at="0.1", lines=["runs with the", "owner's rights"]), dict(big="SGID", color="blue", at="0.2", lines=["folder gives", "its group"]), dict(big="t", color="violet", at="0.3", lines=["delete only", "your own"]), dict(big="-4000", color="green", at="0.4", lines=["find them all,", "know your list"])]),
  "Let us put it together. |With S U I D, a program runs with the rights of its owner. |S G I D on a folder gives its group to all new files. |With the T, you can only delete your own files. |And with find, you see all programs with an S.",
  "Now run this search on your own machine, and write the list into a file. That's a real job of a security team, and you can do it now.")
L.scene("end", "", dict(type="end", next="What is a process? ps and top"),
  "We've said many times, a program runs as this user, or as that user. But what does it mean, it runs? What does the computer keep for it, and how can hundreds of them run at the same time? That's the next video. See you there.")
L.save()
