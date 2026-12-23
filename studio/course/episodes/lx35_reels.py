"""Reels for Linux 35, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux disks"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx35_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 35, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "The disk is full, but there is no big file", "A deleted file still held open by a program: lsof +L1.", "df: 100% full. du: only 12 GB. Where is the rest?")
L.scene("a", "Where are 238 GB?", dict(type="stage", acc="red", items=[T("df: 100 %", 0, 4.0, "0", 0.9, "red", mono=True), T("du: 12 GB", 0, 2.9, "0", 0.9, "green", mono=True, d=8), B("app.log", 0, 1.3, "0.1", (7.2, 1.2, 0.8), "steel", mono=True, sub="deleted yesterday"), B("java", 0, -0.4, "0.2", (7.2, 1.2, 0.8), "red", mono=True, sub="still holds it open", hot=["0.2"]), row("sudo lsof +L1", -2.2, "1.0", "green", h=0.65, hot=["1.0"]), T("restart it: space is back", 0, -3.6, "1.1", 0.58, "green")]),
  "The disk is full. But if you add up all folders, it's only twelve gigabytes. Where's the rest? |Yesterday, somebody deleted a huge log. |But the program still has it open, and goes on writing.",
  "In Linux, a file really dies only when the last one lets it go. |This command shows files that are open, but have no name any more. |Restart this program, and the space is back at once.")
END(L, "Deleted isn't gone, while somebody holds it.", "Deleted,", "but not gone")

L = reel(2, "Why you must eject a USB stick", "Data waits in memory; umount writes the rest.", "The copy is ready. Pull it out? Half the film is lost")
L.scene("a", "Why is that?", dict(type="stage", acc="amber", items=[B("cp: ready!", 0, 3.8, "0", (7.0, 1.1, 0.8), "blue", mono=True), W(0, 3.2, 2.6, "0.1", "amber"), B("memory", 0, 1.8, "0.1", (7.0, 1.2, 0.8), "amber", sub="fast: here it is now", hot=["0.1"]), W(0, 1.1, 0.4, "0.2", "red"), B("USB stick", 0, -0.4, "0.2", (7.0, 1.2, 0.8), "red", sub="slow: only half of it"), row("sudo umount /mnt/stick", -2.2, "1.0", "green", w=8.6, h=0.52, hot=["1.0"]), T("writes the rest, then closes", 0, -3.6, "1.1", 0.52, "green")]),
  "Your computer says, the copy is ready. You pull out the stick, and half of the film is missing. Why is that? |To be fast, Linux first writes everything into the memory. |Only then, slowly, it goes onto the stick.",
  "|U mount, or eject, |writes the rest, and then closes the door. So when your computer says, please wait, it's really still writing.")
END(L, "First eject, then pull.", "First eject,", "then pull")

L = reel(3, "Your password does not protect your disk", "A thief mounts the disk elsewhere; only encryption (LUKS) helps.", "Your laptop is stolen. Is your password enough?")
L.scene("a", "Is it enough?", dict(type="stage", acc="violet", items=[T("password: very strong", 0, 4.0, "0", 0.6, "green"), T("no!", 0, 2.9, "0.1", 1.0, "red"), B("disk taken out", 0, 1.4, "0.2", (7.4, 1.1, 0.8), "red"), B("another computer: root", 0, -0.1, "0.2", (7.4, 1.1, 0.8), "red", d=12, h=0.5), T("all rights are worthless", 0, -1.3, "0.3", 0.55, "red"), B("LUKS", 0, -2.8, "1.0", (7.4, 1.3, 0.8), "green", sub="the whole disk is only noise", h=0.7, hot=["1.0"]), T("lsblk: a line with crypt?", 0, -4.2, "1.1", 0.5, "amber")]),
  "Your laptop is stolen, but the password is very strong. Is it enough? |No! |The thief takes out the disk, and puts it into another computer, where they are root. |And for root, all your rights are worthless.",
  "|Only encryption helps. On Linux, it's called LUKS, and you can switch it on when you install the system. Without the password, there's only noise. |Look with L S B L K. Is there a line with crypt?")
END(L, "Rights protect a running system, not a disk.", "Encrypt", "the disk")

L = reel(4, "Where is my USB stick on Linux?", "No drive letters: mount gives a disk a folder in the tree.", "No D:, no E: . Where is my USB stick?")
L.scene("a", "Where is it?", dict(type="stage", acc="green", items=[row("/", 3.9, "0.1", "green", w=2.4, h=0.8), *[row(t, 2.4, "0.1", "steel", x=x, w=2.7, h=0.5, d=10) for t, x in [("etc", -3.0), ("home", 0.0), ("mnt", 3.0)]], row("/mnt/stick", 0.7, "0.2", "amber", w=6.4, h=0.7, hot=["0.2"]), T("a folder is the door to it", 0, -0.5, "0.2", 0.58, "amber", d=10), row("sudo mount /dev/sdb1 /mnt/stick", -2.1, "1.0", "green", w=8.9, h=0.42, hot=["1.0"]), T("what,  and where", 0, -3.4, "1.0", 0.58, "green", d=12)]),
  "You plug in a stick, and there's no new letter. Where is it? |Linux has only one tree, and it begins with slash. |The stick becomes a folder in this tree. The folder is the door, and behind it is the other disk.",
  "|This is called mount. What, and where. On a desktop, it happens by itself. Programs don't even notice that there's another disk behind the door. That's why a server can get more space, and nobody has to change anything.")
END(L, "One tree, and every disk is a folder.", "Mount =", "a door in the tree")

L = reel(5, "Never plug in a stick you found", "Unknown USB sticks can carry malware or act as a keyboard.", "A USB stick on the parking place. Plug it in?")
L.scene("a", "What could happen?", dict(type="stage", acc="red", items=[B("USB stick: \"salaries\"", 0, 3.6, "0", (8.0, 1.4, 0.8), "amber", h=0.55), T("1  a file that wants to be opened", 0, 1.9, "0.1", 0.52, "red"), T("2  it says: I am a keyboard", 0, 0.8, "0.2", 0.55, "red"), T("and types commands, very fast", 0, 0.0, "0.2", 0.5, "red", d=14), T("don't plug it in", 0, -1.8, "1.0", 0.8, "green"), T("security team", 0, -3.2, "1.1", 0.7, "green")]),
  "You find a stick on the parking place. On it, somebody has written, salaries. What could happen? |There may be a file that waits for your click. |Or it isn't a stick at all. It tells your computer, I'm a keyboard, and types commands, faster than you can see.",
  "The name on it was chosen to make you curious. |So don't plug it in, not even for one second, to find the owner. |Give it to the security team. They have a computer that's made for this.")
END(L, "Curious is good. Plugging in isn't.", "Found a stick?", "Don't plug it in")

L = reel(6, "Find what fills your disk in 10 seconds", "df -h for the disk, du -sh | sort -h for the folder.", "Your disk is 93% full. Two commands")
L.scene("a", "What fills it?", dict(type="stage", acc="blue", items=[row("df -h", 3.9, "0.1", "blue", w=6.0, h=0.75, hot=["0.1"]), T("which disk?   /  93 %", 0, 2.7, "0.1", 0.55, "red", d=10), row("du -sh /var/* | sort -h", 1.1, "0.2", "green", w=8.6, h=0.52, hot=["0.2"]), row("1.2G  cache", -0.4, "1.0", "steel", w=6.8, h=0.6), row("4.1G  lib", -1.5, "1.0", "steel", w=6.8, h=0.6, d=6), row("180G  log", -2.6, "1.1", "red", w=6.8, h=0.7, hot=["1.1"]), T("found!", 0, -3.9, "1.1", 0.75, "green", d=12)]),
  "Your disk is nearly full. What fills it? You need two commands. |D F, with H, shows which disk is full. |And D U adds up the folders. Send it through a pipe to sort, and the biggest one is at the end.",
  "|Cache, one gigabyte. Lib, four. |And there are the logs, one hundred and eighty! Found. Now you go into this folder, and do the same again, until you see the file.")
END(L, "D F for the disk, D U for the folder.", "df, then du,", "then sort")
