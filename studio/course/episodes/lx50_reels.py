"""Reels for Linux 50, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 50, "docker")
L = reel(1, "A container starts in 4 milliseconds", "It is a process, not a computer.", "How can this start in 0.004 seconds?")
L.scene("a", "House or flat?", dict(type="stage", acc="violet", items=[T("virtual machine", 0, 4.1, "0.1", 0.55, "blue"), B("program", 0, 3.1, "0.1", (8, 1.0, 0.8), "green", h=0.55), B("its own kernel", 0, 1.9, "0.1", (8, 1.0, 0.8), "red", h=0.55, d=8), B("your kernel", 0, 0.7, "0.1", (8, 1.0, 0.8), "blue", h=0.55, d=16), T("container", 0, -0.8, "0.2", 0.55, "violet"), B("program", 0, -1.8, "0.2", (8, 1.0, 0.8), "green", h=0.55), B("your kernel", 0, -3.0, "0.2", (8, 1.0, 0.8), "blue", h=0.55, d=8)]),
  "|A virtual machine is like a house. It brings its own kernel, and that must start first. |A container is only a flat in your house. The kernel is running already.",
  "|So nothing has to start, only one more process, with a wall around it. That's the whole secret. If you type P S outside, you can even see it.")
END(L, "It's a process with a wall.", "Not a computer", "a process")
L = reel(2, "Build a container without Docker", "unshare + chroot.", "I built Docker with ONE command")
L.scene("a", "One line", dict(type="stage", acc="green", items=[rw("sudo unshare --pid --fork --uts", 3.9, "0.1", "green", w=9.2, h=0.46), rw("--mount --net chroot box sh", 2.8, "0.1", "green", w=9.2, h=0.46, d=10), T("its own process list:", 0, 1.2, "0.2", 0.5, "soft"), T("1  sh", 0, 0.4, "0.2", 0.85, "green", mono=True, d=8), T("its own name:", 0, -0.7, "0.3", 0.5, "soft"), T("box", 0, -1.5, "0.3", 0.85, "amber", mono=True, d=8), T("the same kernel", 0, -3.1, "1.0", 0.75, "blue")]),
  "|Unshare gives a process new glasses, so it sees its own small world. And C H root gives it a new root folder. |Inside, there's only one process. |I change the name of the computer, and outside, nothing happens.",
  "|Only the kernel is the same one. Docker does this, too, with more comfort and more care.")
END(L, "New glasses, new folder.", "It's Linux,", "not magic")
L = reel(3, "exit 137: who killed my container?", "Memory limit and the OOM killer.", "Exit code 137. What does it mean?")
L.scene("a", "137", dict(type="stage", acc="amber", items=[T("limit: 50 MB", 0, 3.9, "0.1", 0.75, "amber"), B("", 0, 2.8, "0.1", (2.4, 0.9, 0.8), "green"), T("wanted: 200 MB", 0, 1.4, "0.1", 0.75, "red", d=16), B("", 0, 0.3, "0.1", (9.0, 0.9, 0.8), "red", d=16), T("Killed", 0, -1.2, "0.2", 1.1, "red"), T("137 = 128 + 9", 0, -2.9, "1.0", 0.95, "green", mono=True), T("9 = the kill signal", 0, -3.9, "1.0", 0.55, "soft", d=12)]),
  "|I gave my container fifty megabytes, and the program in it wanted two hundred. |The kernel ended it, at once. The rest of the machine didn't feel anything.",
  "|And the number? One hundred and twenty eight, plus nine. Nine is the kill signal that you know. So with one three seven, look at the memory first, and then at the program.")
END(L, "One three seven, look at memory.", "137?", "check memory")
L = reel(4, "Your container is gone. And the data?", "The writable layer dies, use a volume.", "He deleted a container and lost everything")
L.scene("a", "Where was it?", dict(type="stage", acc="red", items=[*[B(t, 0, 0.0 + i * 1.3, a, (8.2, 1.1, 0.9), c, h=0.58, hot=[a] if i == 3 else []) for i, (t, a, c) in enumerate([("a small Linux", "0.1", "blue"), ("the database", "0.1", "violet"), ("settings", "0.1", "steel"), ("what you write", "0.2", "red")])], T("read only", 0, -1.1, "0.1", 0.5, "soft"), rw("-v data:/var/lib/data", -2.6, "1.0", "green", w=8.6, h=0.6, hot=["1.0"]), T("a volume stays", 0, -3.7, "1.0", 0.65, "green", d=12)]),
  "|An image is a pile of layers, and nobody can change them. |When the container runs, everything that you write goes into one thin layer on top. Delete the container, and this layer is gone.",
  "|So give it a volume, a place on the real machine. The container goes, and the data stays. It's one more word in the line.")
END(L, "Data belongs in a volume.", "No volume,", "no data")
L = reel(5, "Tesla, and the open control panel", "Kubernetes console without a password, 2018.", "Hackers mined coins in Tesla's cloud")
L.scene("a", "February 2018", dict(type="stage", acc="red", items=[B("control panel", 0, 3.5, "0.1", (8.0, 1.8, 0.9), "blue", h=0.75, subh=0.75, sub="no password", hot=["0.1"]), *[B(t, -2.9 + (i % 3) * 2.9, 1.4 - (i // 3) * 1.4, "0.2", (2.7, 1.2, 0.8), "red" if i > 3 else "steel", h=0.5, d=i * 6) for i, t in enumerate(["app", "app", "app", "app", "mining", "mining"])], T("and keys for the cloud", 0, -1.6, "0.3", 0.65, "amber"), T("password + closed network", 0, -3.1, "1.0", 0.62, "green")]),
  "|The panel for all containers stood open on the internet, without a password. |Strangers had started their own containers there, to earn coins. |And in one container, there were keys to the cloud. Researchers of Red Lock found it, and reported it.",
  "|No clever trick was needed. A password, and a closed network, and the story ends there.")
END(L, "New technology, old mistake.", "Close the", "control panel")
L = reel(6, "But it works on my machine!", "An image brings its own files.", "\"But it works on my machine!\"")
L.scene("a", "Three machines", dict(type="stage", acc="green", items=[*[B(t, 0, 3.6 - i * 1.4, "0.1", (8.2, 1.15, 0.8), c, h=0.6, d=i * 10) for i, (t, c) in enumerate([("asha: Python 3.12", "green"), ("ravi: Python 3.8", "red"), ("server: Python 3.10", "amber")])], rw("docker run team/app:1.4", -1.2, "0.2", "green", w=8.8, h=0.58, hot=["0.2"]), T("the same box, everywhere", 0, -2.4, "0.2", 0.6, "white", d=12), T("a fixed version, not latest", 0, -3.7, "1.0", 0.55, "amber")]),
  "|Three machines, three versions of Python. No wonder! |With an image, the program brings its own files along. The same box runs on all three.",
  "|One tip. Always write the version, one point four, and not, latest. Otherwise, next month, two people have two different boxes again, and the quarrel starts from the beginning.")
END(L, "Bring your own files.", "Same box,", "same result")
