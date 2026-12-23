"""Reels for Linux 04, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "virtual machine"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx04_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 4, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

L = reel(1, "What is a virtual machine?", "One building, many flats. That is a virtual machine, explained with one picture.", "A computer inside your computer: how?")
FL = lambda t, y, a, c, u=None, h=(): B(t, 0, y, a, (6.6, 1.5, 1.2), c, hot=list(h), **({"until": u} if u else {}))
L.scene("a", "A computer in a computer?", dict(type="stage", acc="amber", items=[B("one building", 0, -3.3, "0", (8.0, 1.1, 1.6), "steel", until="1.0"), B("your real computer", 0, -3.3, "1.0", (8.0, 1.1, 1.6), "steel"),
    FL("flat 1", 3.4, "0.1", "blue", "1.0"), FL("flat 2", 1.5, "0.1", "green", "1.0"), FL("flat 3", -0.4, "0.1", "violet", "1.0"), B("manager", 0, -1.9, "0.2", (8.0, 1.1, 1.4), "amber", hot=["0.2"], until="1.0"),
    FL("Windows", 3.4, "1.0", "blue"), FL("Linux", 1.5, "1.0", "green", None, ["1.1"]), FL("Kali", -0.4, "1.0", "violet", None, ["1.1"]), B("hypervisor", 0, -1.9, "1.0", (8.0, 1.1, 1.4), "amber", hot=["1.2"])]),
  "How can a computer live inside another computer? Think of one building. In it are |many flats. Each has its own door. And |a manager gives everybody a share of water and power.",
  "Now look again. |The building is your real computer. Each flat is |a virtual machine. It thinks it's alone. And the manager is a program, |the hypervisor.")
END(L, "One real computer, many computers inside. Each one behind its own door.", "One building,", "many flats")

L = reel(2, "Is this Linux file safe?", "In February 2016 the website of Linux Mint pointed to a changed file. The SHA256 fingerprint shows a changed download.", "The official website gave out a bad file")
L.scene("a", "February 2016", dict(type="stage", acc="red", items=[B("linuxmint.com", 0, 3.4, "0", (7.0, 1.6, 0.9), "green", mono=True), P([[0, 2.5, 0], [-0.9, 1.7, 0.3], [-1.6, 1.0, 0]], "0.1", "green", until="0.2"), B("real file", -2.3, 0.1, "0.1", (3.9, 1.6, 0.8), "green"), P([[0, 2.5, 0], [0.9, 1.7, 0.3], [1.6, 1.0, 0]], "0.2", "red"), B("changed", 2.3, 0.1, "0.2", (3.9, 1.6, 0.8), "red", hot=["0.2"]), T("back door inside", 0, -2.0, "0.3", 0.8, "red")]),
  "Can you trust a file from the official website? Normally, yes. The download link of Linux Mint led to |the real file. But one day in twenty sixteen, attackers changed the link. It led to |another file, with |a back door inside.")
L.scene("b", "How do you see it?", dict(type="stage", acc="amber", items=[B("9f3a ... 08be", 0, 3.0, "0.1", (7.6, 1.7, 0.8), "green", mono=True, sub="the right fingerprint"), B("41c7 ... e92d", 0, 0.6, "0.2", (7.6, 1.7, 0.8), "red", mono=True, sub="your file", hot=["0.2"]), T("not the same: delete it", 0, -1.6, "0.3", 0.78, "red")]),
  "How do you see it? Every file has a fingerprint, called S H A two fifty six. |This is the right one. |And this is your file. Change one bit, and the whole number changes. |Not the same? Delete it.")
END(L, "One minute of checking, before you trust a download.", "Check the fingerprint,", "then trust the file")

L = reel(3, "Break everything, get it back", "A snapshot is a photo of the whole virtual machine. Restore it and the damage is gone.", "He broke his whole Linux. Ten seconds later it was fine")
L.scene("a", "How do you undo everything?", dict(type="stage", acc="amber", items=[B("clean Linux", 0, 3.6, "0", (6.4, 1.6, 1.0), "green", hot=["1.2"]), G("snapshot", 0, 2.1, "0.1", "amber", s=1.1), P([[-2.4, 2.7, 0], [-2.8, 1.4, 0.2], [-2.4, 0.3, 0]], "0.2", "blue"), B("experiment", 0, -0.5, "0.2", (6.4, 1.6, 1.0), "blue"), P([[-2.4, -1.4, 0], [-2.8, -2.0, 0.2], [-2.4, -2.6, 0]], "1.0", "red"), B("broken", 0, -3.4, "1.0", (6.4, 1.6, 1.0), "red", hot=["1.0"]), P([[3.3, -3.4, 0.2], [4.3, 0, 0.8], [3.3, 3.6, 0.2]], "1.1", "amber", r=0.1, len=40)]),
  "How can you break a whole computer, and not be afraid? First, take |a snapshot. It's a photo of the complete virtual machine. |Then try whatever you want.",
  "|You deleted the wrong folder, and nothing starts? Press |restore. A few seconds later, |you're back at the photo, as if nothing had happened.")
END(L, "Before every experiment, take the photo first.", "Snapshot first,", "then experiment")

L = reel(4, "Erase disk?!", "The Ubuntu installer says: erase disk. In a virtual machine this means only the virtual disk, one file on your computer.", "Erase disk. Will it delete my Windows?")
L.scene("a", "Will it delete my Windows?", dict(type="stage", acc="red", items=[lap([dict(t="Erase disk and", at="0", color="amber"), dict(t="install Ubuntu", at="0", color="amber")], y=0.0, s=1.04, fs=74, until="0.2", title="Ubuntu installer"), T("press it, or not?", 0, -2.8, "0.1", 0.85, "red", until="0.2"),
    B("ubuntu.vdi", 0, 2.8, "0.2", (6.6, 1.9, 0.9), "green", mono=True, sub="the virtual disk: one file", hot=["0.2", "1.0"]), dict(k="block", t="", pos=[0, 0.9, 0], size=[8.2, 0.24, 2.6], color="amber", glass=True, at="1.1", hot=["1.1"]), dict(k="disk", pos=[0, -1.0, 0], s=1.5, at="1.1"), T("your real disk", 0, -2.8, "1.1", 0.8), T("not touched", 0, -3.9, "1.2", 0.8, "green")]),
  "You install Linux in a virtual machine, and it says, erase disk. |Will your Windows be gone? No. Linux sees only |this one. A virtual disk. In reality it's a single file.",
  "|That file is erased, and it was empty anyway. Your real disk is |on the other side of the wall. Linux in the machine |doesn't even know that it exists.")
END(L, "But on a real computer, without a virtual machine, the same button is real.", "In a VM: safe.", "On a real PC: careful!")

L = reel(5, "What is a cloud server?", "The cloud is not in the sky. One strong server, a hypervisor, and many rented virtual machines.", "Where is the cloud, really?")
L.scene("a", "Where is the cloud?", dict(type="stage", acc="blue", items=[dict(k="rack", pos=[0, 0.6, 0], rot=[0, 0.25, 0], s=1.7, at="0.1", until="1.0"), T("a real, strong server", 0, -4.5, "0.1", 0.75, "soft", until="1.0"), B("one real server", 0, -3.2, "1.0", (8.2, 1.1, 1.4), "steel"), B("hypervisor", 0, -1.8, "1.1", (8.2, 1.1, 1.3), "amber", hot=["1.1"]),
    *[B(t, -2.15 + (i % 2) * 4.3, 0.1 + (i // 2) * 1.8, "1.2", (3.9, 1.5, 0.9), c, d=i * 7) for i, (t, c) in enumerate([("shop", "green"), ("school", "blue"), ("game", "violet"), ("yours", "amber")])], T("ready in about a minute", 0, 3.6, "1.3", 0.62, "green")]),
  "People say, our server is in the cloud. Where is it? Not in the sky. In a building, on |a real, very strong server.",
  ("But you don't get the whole server. |A hypervisor cuts it into |many virtual machines, for many customers. You press a button, and in |about a minute, one of them is yours.", ""))
END(L, "The cloud is somebody's building, and you rent a flat.", "The cloud =", "a rented flat")

L = reel(6, "How do experts open a dangerous file?", "Security analysts open strange files in a virtual machine without network, watch them, then restore the snapshot.", "He got a dangerous file, and he opened it")
L.scene("a", "How do they open it safely?", dict(type="stage", acc="violet", items=[dict(k="block", t="", pos=[0, 1.0, -0.6], size=[8.2, 5.2, 2.2], color="violet", glass=True, at="0.1"), G("strange file", 0, -3.4, "0", "red", s=1.15, to=[dict(at="0.2", pos=[0, 2.4, 1.0], len=30)], until="1.2"), T("virtual machine, no network", 0, 4.2, "0.1", 0.52, "violet"),
    *[B(t, 0, y, "1.0", (6.2, 1.1, 0.6), "amber", z=0.9, d=d, until="1.2") for t, y, d in [("which files?", 0.7, 6), ("which address?", -0.7, 30)]], G("snapshot", 0, 1.0, "1.2", "amber", s=1.5), T("all clean again", 0, -2.8, "1.2", 0.85, "green")]),
  "A security analyst gets a strange file. How do you open it, and stay safe? He takes |a virtual machine, and switches the network off. Then he puts |the file inside, and opens it there.",
  "|Now he watches. Which files does it touch? |Which address does it want to call? And when he knows enough, |restore. The machine forgets everything.")
END(L, "Never open it on your own laptop. Behind glass, with no network, and with a snapshot.", "Behind glass,", "then restore")
