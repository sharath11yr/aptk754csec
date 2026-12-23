"""Reels for Linux 34, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "cron"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx34_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 34, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Read 30 2 * * 1 in 5 seconds", "Cron fields: minute, hour, day, month, weekday.", "30 2 * * 1 . What does that mean?")
L.scene("a", "How do you read it?", dict(type="stage", acc="amber", items=[*[row(t, 3.7 - i * 1.25, a, c, w=7.8, h=0.62, hot=[a]) for i, (t, a, c) in enumerate([("30   minute", "0.1", "green"), (" 2   hour", "0.2", "blue"), (" *   day", "0.3", "steel"), (" *   month", "0.3", "steel"), (" 1   weekday", "1.0", "amber")])], T("every Monday, 02:30", 0, -3.4, "1.1", 0.78, "green")]),
  "This is not a secret code. How do you read it? From small to big. |First the minute, thirty. |Then the hour, two. |Then the day, and the month. A star means, every one.",
  "|And the last one is the weekday. One is Monday. |So, every Monday at half past two in the night. Now you can read every line of cron.")
END(L, "Minute, hour, day, month, weekday.", "Minute, hour,", "day, month, weekday")

L = reel(2, "It works by hand, but not in cron", "Cron has a short PATH, another folder and no screen.", "Your script works. In cron: nothing")
L.scene("a", "What is different at night?", dict(type="stage", acc="red", items=[B("a short PATH", 0, 3.6, "0.1", (7.8, 1.3, 0.8), "red", sub="only /usr/bin and /bin", hot=["0.1"]), B("another folder", 0, 1.9, "0.2", (7.8, 1.3, 0.8), "amber", sub="it starts in your home"), B("nobody is there", 0, 0.2, "0.3", (7.8, 1.3, 0.8), "violet", sub="no screen, no password"), T("write full paths", 0, -1.6, "1.0", 0.7, "green"), row(">> backup.log 2>&1", -3.0, "1.1", "green", w=8.0, h=0.6, hot=["1.1"])]),
  "By hand, your script works. At night, nothing happens. What's different? |Cron has a very short path. Your own tools aren't found. |It starts in your home, not in the folder where you tested. |And nobody's there to type a password.",
  "|So write full paths, for everything. |And add this at the end. Then every error is written into a file, and tomorrow, you can read why it failed.")
END(L, "Full paths, and a log.", "Full paths", "and a log")

L = reel(3, "You wanted one backup. You got 60", "* 2 * * * runs every minute from 2:00 to 2:59.", "* 2 * * * . One backup at 2 o'clock?")
L.scene("a", "How often does it run?", dict(type="stage", acc="red", items=[row("* 2 * * *", 3.7, "0", "red", w=8.0, h=0.95), T("2:00  2:01  2:02  2:03 ...", 0, 2.2, "0.1", 0.55, "red", mono=True), T("60 times!", 0, 0.9, "0.1", 1.0, "red", d=14), T("a star = every minute", 0, -0.5, "1.0", 0.6, "amber"), row("0 2 * * *", -2.2, "1.1", "green", w=8.0, h=0.95, hot=["1.1"]), T("once, at 2:00", 0, -3.7, "1.1", 0.62, "green", d=10)]),
  "Somebody wants one backup at two o'clock, and writes this. How often does it run? |Not once. At two, at one past two, at two past two. Sixty times!",
  "|Because a star doesn't mean nothing. It means every one. Here, every minute in this hour. |For two o'clock sharp, you need a zero in front. Then it runs once. This mistake has filled many disks in one night.")
END(L, "A star means every, not nothing.", "* = every", "0 = on the hour")

L = reel(4, "The virus that returns every 60 seconds", "Kinsing writes itself into crontab; remove the line first.", "You kill it. 60 seconds later it is back")
L.scene("a", "Who brings it back?", dict(type="stage", acc="red", items=[B("kdevtmpfsi", 0, 3.7, "0", (7.4, 1.2, 0.8), "red", mono=True, sub="stopped, and back again"), row("* * * * *", 1.9, "0.1", "amber", w=7.4, h=0.9, hot=["0.1"]), T("load it again, every minute", 0, 0.6, "0.1", 0.55, "red", d=12), row("sudo crontab -l -u www-data", -1.2, "1.0", "green", w=8.8, h=0.46), row("ls /etc/cron.d", -2.4, "1.0", "green", w=8.8, h=0.52, d=12), T("first the line, then the process", 0, -4.0, "1.1", 0.52, "amber")]),
  "A miner is running on your server. You stop it, and one minute later, it's back. Who brings it back? |Cron! The malware Kinsing writes itself into this list, and loads itself again, every single minute.",
  "|So look into the lists, of every user, and of the system. |First remove the line, then stop the process. If you do it the other way round, you play this game all night.")
END(L, "First the line, then the process.", "First the line,", "then the virus")

L = reel(5, "Your backup stopped 3 months ago", "Send an ok signal after success; a missing ok is the alarm.", "Your backup runs every night. Are you sure?")
L.scene("a", "Who tells you if it fails?", dict(type="stage", acc="amber", items=[*[B(t, -3.3 + i * 2.2, 3.6, "0.1", (2.0, 1.1, 0.8), c, h=0.42, d=i * 10) for i, (t, c) in enumerate([("Mon", "green"), ("Tue", "green"), ("Wed", "red"), ("Thu", "red")])], T("disk full. cron says nothing", 0, 2.2, "0.1", 0.55, "red", d=40), row("backup.sh && send-ok", 0.4, "1.0", "green", h=0.6, hot=["1.0"]), B("another machine waits", 0, -1.3, "1.1", (8.0, 1.2, 0.8), "blue", sub="no ok until 3:00?"), T("alarm!", 0, -3.2, "1.2", 1.0, "red")]),
  "Your backup runs every night. Are you sure? Who tells you if it fails? |Cron only starts things. If the disk is full on Wednesday, nobody says a word, until the day when you need the backup.",
  "So turn it round. |The script sends an okay, only if everything went well. |Another machine waits for this okay. |If it doesn't come, there's an alarm. Now silence isn't good news any more.")
END(L, "Silence must be the alarm.", "Silence", "= alarm")

L = reel(6, "crontab -r: one key next to e", "crontab -r deletes all jobs without asking.", "e and r are neighbours. One deletes everything")
L.scene("a", "What did you just do?", dict(type="stage", acc="red", items=[B("e", -2.0, 3.4, "0", (3.0, 2.0, 0.9), "green", mono=True, h=1.2, sub="edit"), B("r", 2.0, 3.4, "0", (3.0, 2.0, 0.9), "red", mono=True, h=1.2, sub="remove", hot=["0.1"]), row("$ crontab -r", 1.2, "0.1", "red", w=7.4, h=0.7), T("all jobs gone. no question", 0, 0.0, "0.2", 0.6, "red"), row("crontab -l > jobs.txt", -1.9, "1.0", "green", h=0.56, hot=["1.0"]), T("a copy, today", 0, -3.3, "1.1", 0.75, "green")]),
  "You want to edit your list of jobs. E is for edit. But your finger hits the key next to it. |R. What did you just do? |Remove. Your whole list is gone, and normally, there was no question before.",
  "|So make a copy of it, today. L shows your list, and the arrow writes it into a file. |With this file, you've got everything back in one second.")
END(L, "E edits, R removes everything.", "Make a copy", "today")
