"""Reels for Linux 10, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "mv command"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx10_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 10, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "Copy: 1 minute. Move: 0 seconds. Why?", "cp writes every byte again. mv only changes a line in a folder's list.", "Copy: 1 minute. Move: 0 seconds. Why?")
L.scene("a", "Why is moving so fast?", dict(type="stage", acc="amber", items=[B("film.mp4", 0, 4.0, "0", (6.4, 1.2, 0.8), "blue", mono=True, sub="8 GB"), B("copy", 0, 2.1, "0", (6.4, 1.1, 0.8), "red", hot=["0.1"]), *[B("", -3.0 + i * 1.0, 0.8, "0.1", (0.85, 0.85, 0.6), "red", d=i * 9) for i in range(7)], T("reads and writes every byte", 0, -0.3, "0.1", 0.52, "red"), B("move", 0, -1.7, "1.0", (6.4, 1.1, 0.8), "green", hot=["1.0"]), T("one line in a list", 0, -2.9, "1.1", 0.7, "green"), T("the film stays", 0, -4.0, "1.2", 0.6, "soft")]),
  "You copy a film of eight gigabytes, and it takes a minute. Clear. |Linux reads every byte, and writes it again. But why does moving take no time?",
  "|Because moving doesn't move the film. |Linux only writes its name into another list, with the same number. |The film itself stays where it is on the disk.")
END(L, "Copy moves the bytes. Move only changes a name.", "mv never touches", "the film")

L = reel(2, "Where is the rename command?", "Linux renames with mv. For the kernel, moving and renaming are the same thing.", "Linux has no simple rename command?")
L.scene("a", "How do you rename a file?", dict(type="stage", acc="green", items=[B("list of the folder", 0, 3.8, "0", (7.6, 1.0, 0.8), "amber"), B("film.mp4", -1.2, 2.4, "0", (5.2, 1.1, 0.7), "blue", mono=True, until="1.0"), B("holiday.mp4", -1.2, 2.4, "1.0", (5.2, 1.1, 0.7), "green", mono=True, hot=["1.0"]), B("1188", 2.7, 2.4, "0", (2.2, 1.1, 0.7), "steel", mono=True, hot=["1.1"]), B("mv film.mp4 holiday.mp4", 0, 0.2, "0.1", (8.6, 1.3, 0.8), "steel", mono=True, h=0.52, hot=["0.1"]), T("same number, same bytes", 0, -1.7, "1.1", 0.62, "green"), T("only the name is new", 0, -2.8, "1.1", 0.62, "amber", d=12)]),
  "You want to give a file another name, and you look for a command called rename. You don't need it. |Type M V, the old name, the new name.",
  "|In the list of the folder, only the name changes. |The number stays, and the bytes stay. For the kernel, moving and renaming are the same thing.")
END(L, "To move and to rename is the same thing: a new line in a list.", "mv old new", "= rename")

L = reel(3, "Three weeks of work, gone", "cp and mv overwrite without asking. The option -i makes them ask first.", "One copy command deleted 3 weeks of work")
L.scene("a", "How could that happen?", dict(type="stage", acc="red", items=[B("cp new.txt report.txt", 0, 3.8, "0.1", (8.6, 1.3, 0.8), "steel", mono=True, h=0.55), B("report.txt", 0, 1.8, "0", (7.0, 1.4, 0.8), "blue", mono=True, sub="three weeks of work", until="0.2"), B("report.txt", 0, 1.8, "0.2", (7.0, 1.4, 0.8), "red", mono=True, sub="written over", hot=["0.2"]), T("no question, no warning", 0, 0.2, "0.2", 0.62, "red", d=14), B("cp -i new.txt report.txt", 0, -1.7, "1.0", (8.6, 1.3, 0.8), "green", mono=True, h=0.52, hot=["1.0"]), T("overwrite 'report.txt'?", 0, -3.2, "1.1", 0.5, "green", mono=True)]),
  "This file holds three weeks of work. Then somebody |copies another file to the same name. |Linux writes over it. No question, no warning, no recycle bin.",
  "|Add minus i. It means interactive, talk to me. |Now Linux asks before it writes over a file, and you can say no.")
END(L, "One small letter saves your work.", "Always safe:", "cp -i, mv -i")

L = reel(4, "What is a .crdownload file?", "Chrome keeps an unfinished download under another name, and renames it when the last byte is there.", "What is this strange .crdownload file?")
L.scene("a", "Why this strange name?", dict(type="stage", acc="blue", items=[B("film.mp4.crdownload", 0, 3.4, "0", (8.6, 1.4, 0.8), "amber", mono=True, h=0.58, until="1.0", hot=["0"]), B("film.mp4", 0, 3.4, "1.0", (8.6, 1.4, 0.8), "green", mono=True, hot=["1.0"]), *[B("", -3.3 + i * 1.1, 1.5, "0.1", (0.95, 1.1, 0.7), "blue", d=i * 12) for i in range(7)], T("half a film is no film", 0, 0.0, "0.2", 0.65, "amber"), T("last byte: one rename", 0, -1.6, "1.0", 0.7, "green"), T("so this step takes no time", 0, -2.8, "1.1", 0.55, "soft")]),
  "You download a film with Chrome, and in the folder there's this strange name. Why? |The bytes are still coming in. |Half a film isn't a film, so it doesn't get the real name yet.",
  "|When the last byte is there, Chrome gives it the right name. One rename. |That's why the last step takes no time, even for a huge file.")
END(L, "The real name means, now it's complete.", "Real name =", "complete")

L = reel(5, "How do you hear ransomware?", "One program that renames 100 files in one second is a clear alarm for defenders.", "100 renames in 1 second = ALARM")
L.scene("a", "What gives it away?", dict(type="stage", acc="red", items=[*[B(n + ".docx", 0, 4.0 - i * 1.2, "0", (6.4, 1.0, 0.7), "blue", mono=True, d=i * 3, until="0.1") for i, n in enumerate(["bill", "plan", "team"])], *[B(n + ".locked", 0, 4.0 - i * 1.2, "0.1", (6.4, 1.0, 0.7), "red", mono=True, d=i * 5) for i, n in enumerate(["bill", "plan", "team"])], B("100 new endings, 1 second", 0, -0.4, "1.0", (8.4, 1.3, 0.8), "amber", h=0.52, hot=["1.0"]), B("ALARM", 0, -2.2, "1.1", (5.4, 1.4, 0.8), "red", hot=["1.1"]), T("stop the program", 0, -3.7, "1.2", 0.7, "green")]),
  "Ransomware locks all your files, and asks for money. And very often, |every file gets a new ending. One after the other, very fast. What gives it away?",
  "The speed. |No human changes a hundred endings in one second. A security program counts, and |raises the alarm. |Then the program can be stopped, before the next ten thousand files.")
END(L, "A normal command, but not a normal speed.", "Watch the speed,", "not the command")

L = reel(6, "Change a website without anybody noticing", "A new version is copied into its own folder, then one rename switches all visitors.", "New website, 0 seconds offline. How?")
L.scene("a", "How does it change in one moment?", dict(type="stage", acc="green", items=[G("current", 0, 4.0, "0", "amber", s=1.5, mono=True), B("version 41", -2.1, 0.8, "0", (3.9, 1.6, 0.8), "blue"), B("version 42", 2.1, 0.8, "0.2", (3.9, 1.6, 0.8), "green", hot=["1.1"]), P([[-0.4, 3.4, 0.2], [-1.6, 2.6, 0.3], [-2.1, 1.7, 0.2]], "0", "blue", until="1.0"), P([[0.4, 3.4, 0.2], [1.6, 2.6, 0.3], [2.1, 1.7, 0.2]], "1.0", "green", len=8), T("half old, half new: errors", 0, -1.2, "0.1", 0.55, "red", until="1.0"), T("one rename", 0, -1.2, "1.0", 0.85, "green"), T("old or new, never in between", 0, -2.6, "1.1", 0.55, "soft")]),
  "Thousands of people are on a website, and it gets a new version. If you |copy file after file, the page is half old and half new for a while. So the new version |waits in its own folder.",
  "|Then one name is replaced, with a single rename. For the kernel, that's one step. |Every visitor sees the old one or the new one. Never something in between.")
END(L, "Prepare slowly. Switch in one step.", "Prepare slowly,", "switch at once")
