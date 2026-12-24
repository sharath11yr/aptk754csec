"""Reels for Linux 42, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "bash script"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx42_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 42, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Your first program in 40 seconds", "Write commands in a file, chmod +x, start it.", "You can write a program today. Really")
L.scene("a", "How does it work?", dict(type="stage", acc="green", items=[row("#!/bin/bash", 3.9, "0.1", "amber", w=7.8, h=0.65, hot=["0.1"]), row("date", 2.7, "0.2", "green", w=7.8, h=0.65), row("df -h /", 1.5, "0.2", "green", w=7.8, h=0.65, d=8), T("morning.sh", 0, 0.5, "0.2", 0.5, "soft", mono=True, d=14), row("chmod +x morning.sh", -1.2, "1.0", "blue", w=8.4, h=0.58, hot=["1.0"]), row("./morning.sh", -2.6, "1.1", "green", w=8.4, h=0.7, hot=["1.1"]), T("it runs!", 0, -3.8, "1.1", 0.7, "green", d=12)]),
  "You think that programming is only for experts? You can do it today. How does it work? Open a file. |The first line says, bash shall read this. |Below it, you write commands, exactly as you'd type them.",
  "|Then tell Linux that this file is a program. |And start it. That's all! It goes from top to bottom, and never forgets a line. What do you type every day? Put it in there.")
END(L, "A script is only a list of commands.", "Write it once,", "run it for ever")

L = reel(2, "Two missing quotes erased disks", "iTunes 2.0 installer 2001: unquoted variable with a space.", "Two missing quotation marks. A whole disk was gone")
L.scene("a", "How can that happen?", dict(type="stage", acc="red", items=[T("an installer, 2001", 0, 3.9, "0", 0.55, "soft"), row('disk="My Disk"', 2.6, "0.1", "blue", w=7.8, h=0.65), row("rm $disk", 0.9, "0.2", "red", w=7.8, h=0.7, hot=["0.2"]), T("two words:  My   and   Disk", 0, -0.2, "0.2", 0.5, "red", d=12), row('rm "$disk"', -1.9, "1.0", "green", w=7.8, h=0.7, hot=["1.0"]), T("one name:  My Disk", 0, -3.0, "1.0", 0.5, "green", d=12), T("always in quotes", 0, -4.2, "1.1", 0.68, "amber")]),
  "In two thousand and one, the installer of iTunes erased whole disks of some people. How can that happen? |Their disk had a space in its name. |Without quotation marks, bash makes two words out of it. And then the command hits something completely different.",
  "|With quotation marks, it stays one name. |So a dollar always goes into quotation marks. Not only when you see a space. Always.")
END(L, "A dollar always goes into quotes.", 'Always', '"$name"')

L = reel(3, "The script that deleted 34 million files", "Kyoto University, December 2021: undefined variables in a running script.", "One missing name. 34 million files gone")
L.scene("a", "What did the script do?", dict(type="stage", acc="red", items=[T("Kyoto University, 2021", 0, 3.9, "0", 0.55, "soft"), row('old logs in $FOLDER', 2.5, "0.1", "amber", w=8.2, h=0.6), T("replaced while it was running", 0, 1.3, "0.2", 0.52, "blue"), row('old logs in ???', 0.0, "0.3", "red", w=8.2, h=0.68, hot=["0.3"]), T("34 million files: gone", 0, -1.2, "0.4", 0.68, "red"), row('"${FOLDER:?is empty}"', -2.9, "1.0", "green", w=8.4, h=0.56, hot=["1.0"]), T("empty? then stop", 0, -4.0, "1.0", 0.58, "green", d=12)]),
  "A script at a university should only delete old log files. What did it really do? |It said, delete the old files in this folder. |But somebody replaced the script, while it was running. |So it continued in the middle of the new text, and the name of the folder was never filled. |Thirty four million files of the researchers were deleted.",
  "|These signs protect you. Colon, question mark. If the name is empty, the script stops at once, and tells you why. Write it wherever you delete something.")
END(L, "Before you delete, ask if the name is empty.", "Empty name?", "Stop!")

L = reel(4, "The line every good script starts with", "set -euo pipefail.", "Your script makes a mistake, and just goes on")
L.scene("a", "How do you stop it?", dict(type="stage", acc="amber", items=[row("cd /mnt/usb", 3.8, "0.1", "red", w=7.8, h=0.65), T("error: not there", 0, 2.8, "0.1", 0.5, "red", d=10), row("rm *.jpg", 1.6, "0.2", "red", w=7.8, h=0.65, hot=["0.2"]), T("in the wrong folder!", 0, 0.6, "0.2", 0.55, "red", d=10), row("set -euo pipefail", -1.0, "1.0", "green", w=8.4, h=0.68, hot=["1.0"]), T("e: stop at an error", 0, -2.3, "1.0", 0.5, "green", d=14), T("u: unknown name = error", 0, -3.1, "1.1", 0.5, "amber"), T("pipefail: in a pipe, too", 0, -3.9, "1.2", 0.5, "blue")]),
  "Bash has a strange habit. If a line fails, it prints an error, and goes on with the next one. How do you stop it? Look at this. |The stick isn't there, so C D fails. |And the next line deletes your pictures, in the folder where you are now!",
  "Write this as the second line. |E, stop at the first error. |U, stop at a name that doesn't exist. |And pipe fail, if something breaks in the middle of a pipe. Now it stops, before it does something stupid.")
END(L, "Stop at the first mistake.", "set -euo", "pipefail")

L = reel(5, "Permission denied on your own script?", "chmod +x and ./", "You wrote the script. Linux says: Permission denied")
L.scene("a", "Why may you not start it?", dict(type="stage", acc="blue", items=[row("./morning.sh", 3.8, "0", "steel", w=8.0, h=0.7), T("Permission denied", 0, 2.7, "0", 0.65, "red", d=10), row("-rw-r--r--  morning.sh", 1.0, "0.1", "amber", w=8.4, h=0.56, hot=["0.1"]), T("no x: only a text", 0, 0.0, "0.1", 0.58, "amber", d=12), row("chmod +x morning.sh", -1.8, "1.0", "green", w=8.4, h=0.6, hot=["1.0"]), T("now it is a program", 0, -2.9, "1.0", 0.55, "green", d=10), T("./ = here, in this folder", 0, -4.1, "1.1", 0.5, "soft")]),
  "It's your own file, and Linux says, permission denied. Why may you not start it? |Look at the rights. Read, write, but no X. For Linux, this is only a text.",
  "|C H mod, plus X, and now it's a program. You only do it once. |And the point with the slash means, here, in this folder. Bash doesn't look there by itself, and that protects you from a wrong program with a well known name.")
END(L, "A program needs an X.", "chmod +x", "then ./name")

L = reel(6, "See what your script really does", "bash -x prints each line with real values.", "Your script is wrong, but where?")
L.scene("a", "How do you find the place?", dict(type="stage", acc="violet", items=[row("bash -x backup.sh", 3.8, "0.1", "green", w=8.4, h=0.65, hot=["0.1"]), row("+ folder=photos", 2.0, "0.2", "steel", w=8.4, h=0.56), row("+ target=", 0.8, "1.0", "red", w=8.4, h=0.56, hot=["1.0"]), T("empty!", 0, -0.2, "1.0", 0.75, "red", d=10), row("+ cp photos ''", -1.6, "1.1", "red", w=8.4, h=0.56), T("so that's why", 0, -2.8, "1.1", 0.6, "amber", d=12), T("no guessing", 0, -4.1, "1.1", 0.65, "green", d=24)]),
  "Your script does something wrong, and you stare at it for an hour. How do you find the place? |Start it with bash, minus X. |Now it shows every line, just before it runs, with the real values, and not with the names.",
  "|Look here. The target is empty! |And so the copy fails one line later. The mistake was never where the error was. With X, you see it at once.")
END(L, "Don't guess, look.", "bash -x", "shows it")
