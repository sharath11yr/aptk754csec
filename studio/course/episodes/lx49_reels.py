"""Reels for Linux 49, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 49, "auditd")
L = reel(1, "Who read this file last night?", "auditctl -w FILE -p r -k NAME", "Who opened my file at 3 am?")
L.scene("a", "The witness", dict(type="stage", acc="green", items=[B("the kernel", 0, 3.5, "0.1", (8.0, 1.8, 0.9), "steel", h=0.7, subh=0.75, sub="sees every open"), rw("auditctl -w salaries.csv", 1.6, "0.2", "green", w=8.8, h=0.58, hot=["0.2"]), rw("-p r   -k salaries", 0.4, "0.2", "green", w=8.8, h=0.58, d=10), rw("ausearch -i -k salaries", -1.4, "1.0", "blue", w=8.8, h=0.58, hot=["1.0"]), T("03:12  ravi  cat", 0, -2.9, "1.0", 0.85, "amber", mono=True, d=20)]),
  "|Every program must ask the kernel, before it can open a file. So the kernel is the perfect witness. But it only writes down what you ask for. |Watch this file, P, R, everybody who reads it, and give it a name.",
  "|Next time, you search for this name, and there it is. The time, the person, and the program.")
END(L, "Give the witness an order.", "No rule,", "no witness")
L = reel(2, "Five admins, one root. Who was it?", "auid stays the same, even after sudo.", "sudo can't hide you from this")
L.scene("a", "The number that stays", dict(type="stage", acc="amber", items=[B("ravi logs in", 0, 3.6, "0.1", (8.0, 1.2, 0.8), "blue", h=0.6), T("uid=ravi   auid=ravi", 0, 2.4, "0.1", 0.55, "soft", mono=True, d=10), B("sudo -i", 0, 1.0, "0.2", (8.0, 1.2, 0.8), "red", h=0.7, mono=True), T("uid=root   auid=ravi", 0, -0.2, "0.2", 0.55, "amber", mono=True, d=10), B("rm report", 0, -1.6, "0.3", (8.0, 1.2, 0.8), "red", h=0.7, mono=True), T("uid=root   auid=ravi", 0, -2.8, "0.3", 0.55, "amber", mono=True, d=10)]),
  "|At the login, the kernel writes down a second number. The audit user I D. |Then comes sudo, and the normal number changes to root. But the second one stays. |So if a report is deleted, you still read, Ravi.",
  "|It isn't there to punish somebody. It also proves who it was not, and that's good for the other four.")
END(L, "Root has a name behind it.", "uid changes", "auid stays")
L = reel(3, "Why does a website start a shell?", "An execve rule for www-data finds web shells.", "The best alarm for a web server")
L.scene("a", "What's wrong here?", dict(type="stage", acc="red", items=[B("nginx, php", 0, 3.5, "0.1", (7.6, 1.8, 0.9), "blue", h=0.7, mono=True, subh=0.75, sub="user www-data"), down(0, 2.7, 1.8, "0.2", "red"), B("bash", 0, 1.0, "0.2", (7.6, 1.4, 0.9), "red", h=0.9, mono=True, hot=["0.2"]), T("ALARM", 0, -0.7, "0.2", 1.2, "amber", d=16), T("-S execve -F euid=33", 0, -2.2, "1.0", 0.66, "green", mono=True), T("write down each start", 0, -3.2, "1.0", 0.55, "soft", d=10)]),
  "|A web server sends pages. That's all. |If its user suddenly starts a shell, somebody has probably found a hole in the website, and is typing commands.",
  "|So you tell the kernel, write it down, each time when user thirty three starts a program. Watch for a week what's normal, and then switch the alarm on.")
END(L, "Watch for what should never happen.", "Never normal?", "best alarm")
L = reel(4, "12 months of logs: why so long?", "PCI DSS: 12 months, 3 of them ready at once.", "Why shops must keep logs for a year")
L.scene("a", "The rule", dict(type="stage", acc="blue", items=[T("PCI DSS", 0, 3.9, "0.1", 0.8, "blue"), *[B(str(i + 1), -3.0 + (i % 4) * 2.0, 2.3 - (i // 4) * 1.3, "0.1", (1.8, 1.1, 0.8), "green" if i > 8 else "steel", h=0.6, d=i * 3) for i in range(12)], T("last 3: ready at once", 0, -1.8, "0.2", 0.65, "green"), T("found after months", 0, -3.0, "1.0", 0.65, "amber"), T("when did it begin?", 0, -3.9, "1.0", 0.6, "soft", d=10)]),
  "|It's in the rules for everybody who works with card numbers. Keep the logs for twelve months, |and the last three must be ready at once.",
  "|The reason is simple. Many break-ins are found only after months. Then you ask, when did it begin, and what did they see? If your logs are two weeks old, nobody can tell you.")
END(L, "Keep logs longer than attacks.", "Old logs", "tell the start")
L = reel(5, "The first thing an attacker deletes", "Send audit logs to a second server.", "Hackers delete THIS first")
L.scene("a", "The log", dict(type="stage", acc="red", items=[M("rack", -2.6, 2.4, "0", 0.85), T("your server", -2.6, 0.2, "0", 0.5, "soft"), T("log: deleted", -2.6, -0.7, "0.1", 0.55, "red"), go(-1.0, 1.0, 2.4, "0.2", "green"), M("rack", 2.6, 2.4, "0.2", 0.85), T("second server", 2.6, 0.2, "0.2", 0.5, "soft"), T("log: still there", 2.6, -0.7, "0.2", 0.55, "green"), T("silent since 02:00?", 0, -2.4, "1.0", 0.8, "amber"), T("that's an alarm, too", 0, -3.5, "1.0", 0.6, "soft", d=10)]),
  "|The log! It's the only witness. Somebody with root can clean it, or switch the service off. |But if every line goes to a second server at once, it's too late for them. What's there can't be deleted from here.",
  "|And the best part? If the witness suddenly says nothing, you know that something is wrong.")
END(L, "Silence is an alarm, too.", "Send the log", "away, at once")
L = reel(6, "Diary or witness?", "journald is what programs say, auditd what the kernel sees.", "Your logs don't tell the whole truth")
L.scene("a", "The difference", dict(type="stage", acc="violet", items=[B("journal", 0, 3.4, "0.1", (8.2, 1.8, 0.9), "blue", h=0.8, subh=0.75, sub="what programs tell"), T("a bad program tells nothing", 0, 1.9, "0.1", 0.55, "red", d=20), B("audit log", 0, 0.1, "0.2", (8.2, 1.8, 0.9), "green", h=0.8, subh=0.75, sub="what the kernel sees", hot=["0.2"]), T("nobody goes around it", 0, -1.4, "0.2", 0.55, "green", d=20), T("you need both", 0, -3.0, "1.0", 0.9, "amber")]),
  "|The normal logs are like a diary. Each program writes its own story, if it wants to. A bad program simply writes nothing. |But audit D gets its lines from the kernel. And no program can open a file without the kernel.",
  "|The diary tells you why. The witness tells you what really happened. You need both.")
END(L, "A log is what somebody says.", "Diary", "plus witness")
