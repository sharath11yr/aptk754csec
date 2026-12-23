"""Reels for Linux 05, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux boot"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx05_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 5, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "What happens after the power button?", "Firmware, GRUB, kernel, systemd, login. Five runners of one relay race.", "Power button to login: what happens in between?")
R = [("firmware", "0.1", "steel"), ("GRUB", "0.2", "amber"), ("kernel", "1.0", "green"), ("systemd", "1.1", "violet"), ("login", "1.2", "green")]
L.scene("a", "What happens in between?", dict(type="stage", acc="amber", items=[*[B(t, 0.6, 3.7 - i * 1.75, "0", (6.2, 1.25, 0.8), c, d=i * 4, hot=[a]) for i, (t, a, c) in enumerate(R)],
    G("baton", -3.4, 5.0, "0", "amber", s=0.75, to=[dict(at="0.1", pos=[-3.4, 3.7, 1.2]), dict(at="0.2", pos=[-3.4, 1.95, 1.2]), dict(at="1.0", pos=[-3.4, 0.2, 1.2]), dict(at="1.1", pos=[-3.4, -1.55, 1.2]), dict(at="1.2", pos=[-3.4, -3.3, 1.2])])]),
  "You press the power button. What happens until the login? Think of a relay race. First runs |the firmware, a chip on the board. It wakes the machine. Then |GRUB, it puts Linux into the memory.",
  "Now the kernel runs, and finds the hardware. It starts |system D, and that starts all the helpers, network, time, sound. And at the end stands |the login.")
END(L, "If one runner falls, the race stops exactly there. So you know where to look.", "Know the order,", "find the fault")

L = reel(2, "The key inside the locked car", "The kernel needs a driver to read the disk, but the driver is on the disk. The initramfs is the answer.", "Linux has a problem at every start: the key is inside the car")
L.scene("a", "How does Linux read its disk?", dict(type="stage", acc="blue", items=[B("kernel", 0, 3.6, "0", (5.2, 1.5, 0.9), "green", hot=["0"]), dict(k="disk", pos=[0, -2.6, 0], s=1.7, at="0"), T("needs a driver", 0, 2.2, "0.1", 0.75, "amber", until="1.1"), T("the driver is in here!", 0, -4.2, "0.2", 0.75, "red", until="1.2"),
    dict(k="block", t="", pos=[0, 0.4, 0], size=[7.0, 2.2, 1.2], color="blue", glass=True, at="1.0"), T("suitcase in the memory", 0, 1.9, "1.1", 0.5, "blue"), G("disk driver", 0, 0.4, "1.0", "amber", s=1.0, to=[dict(at="1.2", pos=[0, -1.4, 1.2], len=26)]), T("open", 0, -4.2, "1.2", 0.9, "green")]),
  "Every time Linux starts, it has a funny problem. To read the disk, the kernel needs |a driver. And where is the driver? |On the disk. Like a key that's locked inside the car.",
  "The answer is a small suitcase. It's called |the init ram F S. The boot loader puts it into the memory, before Linux starts. The kernel opens it, |takes the driver, and the disk is open.")
END(L, "First the small suitcase, then the big system.", "First the suitcase,", "then the system")

L = reel(3, "The rear camera has 2 seconds", "In the US the picture of the rear camera must appear within two seconds after reverse is selected. So the start order matters.", "Why your car's camera must be faster than its music")
L.scene("a", "Who must be first?", dict(type="stage", acc="green", items=[dict(k="car", pos=[-0.7, 1.6, 0], rot=[0, 0.35, 0], s=1.1, at="0", on="0.1"), T("2 seconds", 0, -0.6, "0.2", 1.2, "red", until="1.0"), B("1  camera", 0, -0.9, "1.0", (7.0, 1.2, 0.7), "green", hot=["1.0"]), B("2  music", 0, -2.4, "1.1", (7.0, 1.2, 0.7), "steel"), B("3  maps", 0, -3.9, "1.1", (7.0, 1.2, 0.7), "steel", d=10)]),
  "You start your car, and go straight into reverse. |The camera must show if a child is behind you. In the United States, the rule says, the picture must be there |within two seconds.",
  "But the car's computer has to start first. So the engineers change the order. The camera starts very early. |Music and maps have to wait.")
END(L, "What's important for safety, starts first.", "Safety first,", "music later")

L = reel(4, "How does a phone check itself?", "Verified boot: every step of the start checks the next one before it runs.", "Your phone checks itself at every start")
L.scene("a", "Is my system still real?", dict(type="stage", acc="violet", items=[*[B(t, -0.6, 3.6 - i * 2.0, "0.1" if i == 0 else "0.2", (6.2, 1.4, 0.8), c, d=i * 9, hot=["1.0"] if i == 2 else []) for i, (t, c) in enumerate([("key in the chip", "amber"), ("boot loader", "steel"), ("kernel", "steel"), ("Android", "steel")])], *[T("ok", 3.6, 1.6 - i * 2.0, "0.3", 0.8, "green", d=i * 9, **({"until": "1.0"} if i else {})) for i in range(3)],
    T("no!", 3.6, -0.4, "1.0", 0.9, "red"), T("changed: stop", 0, -4.1, "1.1", 0.95, "red")]),
  "How does your phone know, that nobody has changed its system? In the chip is |a key that nobody can change. Then |every step checks the next one, |before it lets it run.",
  "Somebody has changed the kernel? Then the check fails. The phone |warns you, or doesn't start at all.")
END(L, "It is called verified boot. Trust begins in the chip, and is checked step by step.", "Check first,", "then start")

L = reel(5, "8.5 million computers in a circle", "19 July 2024: a bad file of a security program was loaded early in the start. Crash, restart, crash.", "8.5 million computers crashed at the start. Why?")
L.scene("a", "19 July 2024", dict(type="stage", acc="red", items=[*[B(t, 0, 3.4 - i * 2.4, "0" if i == 0 else "0.1", (6.0, 1.4, 0.8), c, d=i * 9, hot=["0.2"] if i else []) for i, (t, c) in enumerate([("start", "steel"), ("load bad file", "red"), ("crash", "red")])], P([[0, 2.6, 0.2], [0.3, 2.2, 0.4], [0, 1.8, 0.2]], "0.1", "red"), P([[0, 0.2, 0.2], [0.3, -0.2, 0.4], [0, -0.6, 0.2]], "0.1", "red", d=9), P([[-3.1, -1.4, 0.2], [-4.3, 1.0, 0.6], [-3.1, 3.4, 0.2]], "0.2", "red", len=30),
    T("safe mode: start with less", 0, -3.4, "1.0", 0.68, "green"), T("remove the bad file", 0, -4.5, "1.1", 0.68, "green")]),
  "In one day, about eight and a half million Windows computers crashed. Why? A security program |got a bad file, and loads it at every start. So, start, load, crash. |Start, load, crash. A circle.",
  ("How do you get out? Start with less. In safe mode, only the most important parts run. So people could |remove the bad file, and start again. On Linux, the same place is the GRUB menu.", ""))
END(L, "If a computer can't start, don't try harder. Start with less.", "Can't start?", "Start with less")

L = reel(6, "Your password doesn't protect the disk", "Somebody can start another system from a USB stick and read an unencrypted disk. Disk encryption stops this.", "Your laptop password doesn't protect your files")
L.scene("a", "Is the password enough?", dict(type="stage", acc="red", items=[B("login", 0, 3.4, "0", (5.6, 1.4, 0.8), "green", hot=["0"]), G("USB Linux", -2.6, 1.6, "0.1", "red", s=0.95, to=[dict(at="0.2", pos=[0, -0.2, 1.2], len=24)]), dict(k="disk", pos=[0, -1.8, 0], s=1.7, at="0"), T("reads everything", 0, -3.6, "0.2", 0.8, "red", until="1.0"), dict(k="lock", pos=[2.9, 0.2, 0.6], s=1.3, at="1.0", color="green"), T("encrypted: only noise", 0, -3.6, "1.0", 0.75, "green")]),
  "Your laptop has a password. But is your disk safe, if somebody steals it? He doesn't need your login. He starts |his own Linux from a stick, and |reads your disk directly.",
  "The answer is disk encryption. Then the disk is only noise, without your key. |Switch it on when you install the system.")
END(L, "The login protects the door. Encryption protects the room.", "Encrypt the disk,", "not only the door")
