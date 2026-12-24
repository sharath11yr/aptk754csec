"""Reels for Linux 51, written separately for the vertical screen. Understanding and defence only."""
from scenekit import *
reel = reels(__file__, 51, "rootkit")
L = reel(1, "When your own computer lies to you", "A rootkit filters the answers of the kernel.", "Your computer can lie to you")
L.scene("a", "Who is lying?", dict(type="stage", acc="red", items=[B("ps", 0, 3.8, "0.1", (4.4, 1.2, 0.8), "blue", h=0.85, mono=True), down(0, 3.1, 2.4, "0.1"), B("the filter", 0, 1.6, "0.2", (6.8, 1.2, 0.8), "red", h=0.7, hot=["0.2"]), down(0, 0.9, 0.2, "0.1"), B("the kernel", 0, -0.6, "0.1", (8.4, 1.4, 0.9), "steel", h=0.75), T("977 strange", 0, -2.1, "0.2", 0.7, "red", mono=True, d=10), T("taken out of the answer", 0, -3.0, "0.2", 0.6, "amber", d=16)]),
  "|The tool P S asks the kernel, and shows you the answer. |But a rootkit sits in between, like a corrupt secretary, who reads every letter. One line is taken out, and nobody notices it.",
  "|So P S isn't lying. It was lied to. That's why you need a second view, from outside. The attacker had to be root before, so your updates are the first wall.")
END(L, "Don't trust only one view.", "Look from inside", "and outside")
L = reel(2, "How to find what hides", "Compare the view from inside with one from outside.", "How defenders catch a hidden hacker")
L.scene("a", "Two views", dict(type="stage", acc="amber", items=[B("server says", 0, 3.6, "0.1", (8.2, 1.8, 0.9), "blue", h=0.6, subh=0.75, sub="no connection"), B("router says", 0, 1.6, "0.2", (8.2, 1.8, 0.9), "red", h=0.6, subh=0.75, sub="2 GB sent tonight", hot=["0.2"]), T("not the same", 0, 0.1, "0.2", 0.8, "amber", d=16), T("start from a clean USB stick", 0, -1.6, "0.3", 0.58, "green"), T("look at the disk again", 0, -2.5, "0.3", 0.58, "green", d=10), T("don't clean: install new", 0, -3.8, "1.0", 0.6, "white")]),
  "|Ask the server. It says, no connection. |Then ask somebody else, the router outside. It has seen two gigabytes tonight! |Or start the machine from a clean U S B stick, and look at its disk. Now the filter isn't running, and it can't hide anything.",
  "|And if you find something, save the evidence, and install the system new.")
END(L, "Compare inside and outside.", "Two views,", "one truth")
L = reel(3, "17 days inside the home of Linux", "kernel.org, August 2011.", "Hackers broke into the home of Linux")
L.scene("a", "kernel.org, 2011", dict(type="stage", acc="blue", items=[T("17 days", 0, 3.3, "0.1", 1.7, "red"), T("until somebody noticed it", 0, 2.0, "0.1", 0.55, "soft", d=10), rw("error: Xnest ...", 0.5, "0.2", "amber", w=8.0, h=0.65, hot=["0.2"]), T("not even installed here!", 0, -0.6, "0.2", 0.58, "amber", d=14), T("git: a fingerprint", 0, -2.2, "1.0", 0.75, "green"), T("for every version", 0, -3.1, "1.0", 0.75, "green", d=8)]),
  "|They had a rootkit on several servers, and it took seventeen days until somebody noticed it. |The hint was a small error in the log, from a program that wasn't even installed there.",
  "|And the source of Linux? It was safe. In git, every version has a fingerprint, and thousands of people have a copy. One changed letter, and everybody would've seen it.")
END(L, "A strange small error is a hint.", "Small error,", "big hint")
L = reel(4, "Key was rejected by service", "Secure Boot refuses unsigned modules: sign the driver.", "Key was rejected by service? Not a bug!")
L.scene("a", "Not a bug", dict(type="stage", acc="violet", items=[rw("modprobe nvidia", 3.8, "0", "steel", w=7.6, h=0.7), T("Key was rejected", 0, 2.6, "0", 0.75, "red", mono=True), T("SecureBoot enabled", 0, 1.1, "0.1", 0.7, "green", mono=True), T("who signed this driver?", 0, 0.1, "0.1", 0.6, "amber", d=14), B("sign it with your key", 0, -1.6, "1.0", (8.2, 1.2, 0.8), "green", h=0.58, hot=["1.0"]), B("say yes at the restart", 0, -3.1, "1.1", (8.2, 1.2, 0.8), "green", h=0.58, hot=["1.1"])]),
  "|It's the guard, and it's doing its job. Secure Boot is on, and the kernel doesn't know who has signed this driver. A module gets the full power of the kernel, so it asks.",
  "|Don't switch it off. Sign the driver with your own key. |At the restart, a blue window asks if you trust it. Only somebody in front of the machine can say yes.")
END(L, "Sign it, don't switch it off.", "Keep Secure", "Boot on")
L = reel(5, "One switch that even root can't undo", "sysctl kernel.modules_disabled=1", "Even root can't undo this Linux switch")
L.scene("a", "The switch", dict(type="stage", acc="green", items=[rw("sysctl kernel.modules_disabled=1", 3.6, "0.1", "green", w=9.3, h=0.44, hot=["0.1"]), T("no new modules", 0, 2.2, "0.1", 0.8, "green", d=12), rw("sysctl kernel.modules_disabled=0", 0.6, "0.2", "red", w=9.3, h=0.44), T("Invalid argument", 0, -0.6, "0.2", 0.75, "red", mono=True, d=12), T("only a restart", 0, -1.7, "0.2", 0.6, "amber", d=20), T("server: yes   laptop: no", 0, -3.4, "1.0", 0.68, "white")]),
  "|With this one, the kernel takes no new module any more. So a rootkit that comes as a module stays outside. |And you can't set it back. Not even as root! Only a restart does it.",
  "|Perfect for a server that never gets a new device. But on your laptop, the next U S B stick may not work. So think first.")
END(L, "Close the door after the start.", "Start, load,", "then lock")
L = reel(6, "What lives in your kernel right now?", "lsmod and modinfo.", "See what's inside your kernel right now")
L.scene("a", "Look inside", dict(type="stage", acc="blue", items=[lap([cmd("lsmod", "0.1"), line("btusb        77824", "0.1", d=12, color="soft"), line("snd_hda     200704", "0.1", d=18, color="soft"), line("usb_storage  90112", "0.2", color="green", hl="0.2"), cmd("modinfo usb_storage", "1.0"), line("signer: Build key", "1.0", d=16, color="amber", hl="1.0")], x=0, y=0.6, s=1.15, fs=62), T("put in a USB stick", 0, -2.4, "0.2", 0.7, "green"), T("and look again", 0, -3.3, "0.2", 0.7, "green", d=8)]),
  "|Type L S mod. These are modules, small parts of the kernel. Bluetooth, sound, and so on. |Now put in a U S B stick, and type it again. There's a new line! Your kernel has just grown, without a restart.",
  "|And mod info tells you more about it, for example, who has signed it.")
END(L, "Know who lives in your kernel.", "lsmod", "then modinfo")
