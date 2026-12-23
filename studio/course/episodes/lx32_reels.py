"""Reels for Linux 32, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
P = lambda pts, at, color="amber", **k: dict(k="wire", pts=pts, at=at, color=color, r=k.pop("r", 0.09), **k)
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "systemd"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx32_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 32, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

person = lambda x, y, at, color, s=1.1, **k: dict(k="person", pos=[x, y, 0], at=at, color=color, s=s, **k)

row = lambda t, y, at="0", c="steel", w=8.4, h=0.5, x=0, **k: B(t, x, y, at, (w, 0.95, 0.7), c, mono=True, h=h, **k)
L = reel(1, "Who restarts the server at 3 am?", "systemd restarts a crashed service with Restart=on-failure.", "3 am. The shop crashes. One second later it runs")
L.scene("a", "Who did that?", dict(type="stage", acc="green", items=[T("03:00:07", 0, 4.1, "0", 0.85, "soft", mono=True), B("shop: crashed", 0, 2.6, "0", (7.4, 1.2, 0.8), "red"), B("shop: running", 0, 0.9, "0.1", (7.4, 1.2, 0.8), "green", sub="03:00:08", hot=["0.1"]), B("systemd = PID 1", 0, -0.9, "0.2", (7.4, 1.2, 0.8), "amber", sub="watches all services"), row("Restart=on-failure", -2.7, "1.0", "green", h=0.62, hot=["1.0"]), T("a restart is no repair", 0, -4.0, "1.1", 0.55, "red")]),
  "It's three in the morning. A shop crashes, |and one second later, it's running again. Nobody was there. Who did that? |Process number one, system D. It starts all services, and watches them.",
  "|This one line in the file of the service is enough. |But remember, a restart is no repair. In the morning, look into the journal, and find the first mistake.")
END(L, "Number one never sleeps.", "Restart=", "on-failure")

L = reel(2, "start is not enable", "start runs now, enable makes a link for every boot.", "It worked yesterday. After the reboot it is gone")
L.scene("a", "What did you forget?", dict(type="stage", acc="amber", items=[B("start", 0, 3.6, "0.1", (7.0, 1.5, 0.8), "green", mono=True, sub="now, until the next boot", h=0.8), B("enable", 0, 1.6, "0.2", (7.0, 1.5, 0.8), "blue", mono=True, sub="at every boot, but not now", h=0.8, hot=["0.2"]), T("it only makes a soft link", 0, 0.1, "1.0", 0.6, "amber"), row("systemctl enable --now shop", -1.7, "1.1", "green", w=8.9, h=0.48, hot=["1.1"]), T("both in one line", 0, -3.0, "1.1", 0.6, "green", d=12)]),
  "Your web server worked yesterday. Then you rebooted the machine, and it's gone. What did you forget? |Start means only now. |Enable means, at every boot.",
  "|And enable does something very simple. It puts a soft link into a folder, and at boot, everything with a link there is started. |With this line, you get both, now and always.")
END(L, "Start is now, enable is always.", "enable --now", "does both")

L = reel(3, "Your own service in 6 lines", "A unit file: After, User, ExecStart, Restart, WantedBy.", "Your program should always run. 6 lines")
L.scene("a", "Which lines?", dict(type="stage", acc="violet", items=[row("After=network.target", 3.8, "0.1", "blue", h=0.55), row("User=www-data", 2.6, "0.2", "amber", h=0.55, hot=["0.2"]), row("ExecStart=/srv/shop/run", 1.4, "0.3", "green", h=0.52), row("Restart=on-failure", 0.2, "1.0", "red", h=0.55, hot=["1.0"]), row("WantedBy=multi-user.target", -1.0, "1.1", "violet", w=8.8, h=0.48), T("/etc/systemd/system/shop.service", 0, -2.5, "1.2", 0.42, "soft", mono=True), T("daemon-reload, enable --now", 0, -3.6, "1.2", 0.52, "green", d=12)]),
  "Your own program should run day and night. You need only a small text file. Which lines? |After the network is ready. |As which user? Never as root! |And which program, with its full path.",
  "|If it crashes, start it again. |And it belongs to a normal boot. |Save it in this folder, tell system D to read it, and switch it on. A few headings, and you're ready.")
END(L, "A service is only a small text file.", "A service =", "a text file")

L = reel(4, "The virus that comes back after every reboot", "Attackers create systemd services; list enabled units and new files.", "You removed it. After the reboot it is back")
L.scene("a", "Who starts it again?", dict(type="stage", acc="red", items=[B("strange program", 0, 3.7, "0", (7.4, 1.2, 0.8), "red", sub="stopped yesterday"), B("systemd", 0, 1.9, "0.1", (7.4, 1.2, 0.8), "amber", sub="starts it at every boot"), row("network-helper.service", 0.2, "0.2", "red", h=0.56, hot=["0.2"]), T("a harmless name", 0, -0.9, "0.2", 0.5, "soft", d=10), row("ls -lt /etc/systemd/system", -2.4, "1.0", "green", w=8.8, h=0.5, hot=["1.0"]), T("which file is new?", 0, -3.6, "1.1", 0.6, "green")]),
  "You found a bad program on your server, and stopped it. After the reboot, it's there again. Who starts it? |Your own system! |The attacker has made a service, with a harmless name. Groups that make digital money on other people's servers really do this.",
  "|So look into this folder, sorted by time. |Which file is new, and who made it? Good companies have an alarm for every new service.")
END(L, "Look at what starts at every boot.", "Check what", "starts at boot")

L = reel(5, "How safe is your service? 9.0 UNSAFE", "systemd-analyze security scores a service; a few lines build a cage.", "Linux gives your program a mark. Mine: 9.0 UNSAFE")
L.scene("a", "How do you make it better?", dict(type="stage", acc="blue", items=[row("systemd-analyze security", 4.0, "0", "steel", h=0.56), T("9.0  UNSAFE", 0, 2.7, "0", 0.95, "red", d=14), row("ProtectSystem=strict", 1.2, "0.1", "green", h=0.56), row("ProtectHome=yes", 0.1, "0.2", "green", h=0.56), row("PrivateTmp=yes", -1.0, "0.3", "green", h=0.56), T("+ 2 more:  7.7", 0, -2.5, "1.0", 0.85, "amber"), T("every line: a smaller room", 0, -3.8, "1.1", 0.55, "green")]),
  "This command gives every service a mark, from zero to ten. Ten is the worst, and my small program got nine. How do you make it better? |The system can only be read. |The homes are not there. |And it gets its own T M P.",
  "|With these, and two more lines, it went down to seven point seven. A start! |Every line makes the room smaller. If somebody breaks into this program, they're standing in a small, empty room.")
END(L, "Build a cage around every service.", "Small room,", "small damage")

L = reel(6, "Service failed. What now?", "systemctl status, then journalctl -u, and read the first error.", "Active: failed. Don't search the internet yet!")
L.scene("a", "What do you do first?", dict(type="stage", acc="green", items=[row("systemctl status shop", 3.9, "0.1", "blue", h=0.56, hot=["0.1"]), T("is it running? what was last?", 0, 2.8, "0.1", 0.48, "soft", d=10), row("journalctl -u shop", 1.4, "0.2", "green", h=0.6, hot=["0.2"]), T("everything it said", 0, 0.3, "0.2", 0.48, "soft", d=10), row("start repeated too quickly", -1.3, "1.0", "steel", h=0.5), row("out of memory", -2.5, "1.1", "red", h=0.62, hot=["1.1"]), T("the first mistake counts", 0, -3.9, "1.1", 0.6, "amber", d=12)]),
  "The status is, failed. Don't search the internet yet. What do you do first? |Look at the status. Is it running, and what did it say last? |Then the journal, only for this service.",
  "|The last line is mostly only the end of the story. |Scroll up to the first mistake. Here it is, the memory was full. This is the line that you need.")
END(L, "Status, journal, first mistake.", "Find the first", "mistake")
