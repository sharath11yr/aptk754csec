"""Reels for Linux 02, written separately for the vertical screen. A question first, one example, a clear answer at the end."""
from lesson import Lesson
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber", **k: dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09, **k)
G = lambda t, x, y, at, color="green", **k: dict(k="tag", t=t, pos=[x, y, k.pop("z", 1.2)], at=at, color=color, **k)
lap = lambda lines, y=1.0, s=1.2, at="0", **k: dict(k="laptop", pos=[0, y, 0], s=s, at=at, lines=lines, fs=k.pop("fs", 66), **k)
cmd = lambda t, at, **k: dict(t=t, p="$", at=at, type=True, **k)
out = lambda t, at, color="soft", **k: dict(t=t, at=at, color=color, **k)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux", "linux commands"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx02_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 2, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

L = reel(1, "Why does Linux hide your password?", "You type your password and nothing appears. The keyboard is not broken. This is what really happens.", "Why is nothing shown when you type your Linux password?")
L.scene("a", "You type, and see nothing?", dict(type="stage", acc="violet", items=[
    lap([out("[sudo] password for asha:", "0", "white")], y=0.2, s=1.02, fs=66), dict(k="keys", names=["•", "•", "•"], pos=[0, -3.6, 0], s=0.95, at="0", press=["0.1", "0.2", "1.1"], keep=16), T("nothing?", 0, -1.75, "0.2", 0.9, "red")]),
  "Linux asks for your password. You press |the keys. And |nothing appears. Not even stars.", "Is |your keyboard broken? No.")
L.scene("b", "The secret of the letters", dict(type="stage", acc="violet", items=[
    dict(k="keys", names=["L"], pos=[0, -3.3, 0], s=0.85, at="0", press=["0.1"], keep=30), B("Computer", 0, -0.6, "0", (7.4, 1.8, 0.9), "amber", hot=["0.2", "1.1"]), B("Screen", 0, 2.9, "0", (7.4, 1.8, 0.9), "violet", hot=["0.3"]),
    G("l", 2.2, -2.6, "0.1", s=1.2, to=[dict(at="0.2", pos=[2.2, -0.6, 1.2]), dict(at="0.3", pos=[2.2, 2.9, 1.2])], until="1.0"), G("letter", -2.6, -2.6, "1", s=0.85, to=[dict(at="1.1", pos=[-2.75, -0.6, 1.2])]), B("", 0, 1.15, "1.2", (8.4, 0.18, 1.6), "red"), T("not sent back", 0, 1.7, "1.2", 0.66, "red")]),
  ("Here is the secret. When you press |a key, the letter goes into |the computer first. And the computer |sends it back to the screen.", "Key, computer, then screen"),
  ("For a password, the letter |goes in, but Linux |doesn't send it back. So the person behind you can't see it. He can't even count the letters.", "The letters go in. Nothing comes back."))
END(L, "So type it slowly, trust your fingers, and press Enter. It works.", "It is typed.", "It is just hidden.")

L = reel(2, "What does command not found mean?", "Command not found: the shell searched its list of folders, and there is no program with this name.")
L.scene("a", "What does command not found mean?", dict(type="stage", acc="red", items=[lap([cmd("sl", "0"), out("command not found", "0.1", "#ff7a7a")], y=0.0, s=1.04, fs=72), T("what is not found? where?", 0, -2.6, "0.2", 0.62, "amber")]),
  "You type a command, and Linux says, |command not found. But |what is not found? And where did it look?")
L.scene("b", "The shell has a list", dict(type="stage", acc="amber", items=[
    T("PATH", 0, 4.0, "0", 1.1, "amber"), *[B(t, -0.5, y, "0", (6.6, 1.4, 0.8), "steel", d=i * 8, mono=True, hot=[h]) for i, (t, y, h) in enumerate([("/usr/local/bin", 2.2, "0.2"), ("/usr/bin", 0.2, "0.3"), ("/bin", -1.8, "0.4")])],
    *[T("no", 3.8, y, h, 0.8, "red", d=10) for y, h in [(2.2, "0.2"), (0.2, "0.3"), (-1.8, "0.4")]], G("sl ?", -3.0, 3.2, "0.1", "blue", to=[dict(at="0.2", pos=[-3.0, 2.95, 1.2], len=10), dict(at="0.3", pos=[-3.0, 0.95, 1.2]), dict(at="0.4", pos=[-3.0, -1.05, 1.2])], until="1.0"),
    B("sl", -2.0, -3.9, "1.1", (3.2, 1.3, 0.8), "red", mono=True), B("ls", 2.0, -3.9, "1.2", (3.2, 1.3, 0.8), "green", mono=True)]),
  ("Most commands are small files on the disk. And the shell has a short list of folders, called path. Your word |goes to the first folder. |No. The second. |No. The last. |No.", "PATH: the folders where Linux looks"),
  "So the shell gives up. Here, the reason is simple. |S, L is a typing mistake. The real command is |L, S.")
END(L, "So it means, I looked in all my folders, and there is no program with this name. Check the spelling, or install the program.", "Not in the list?", "Not found.")

L = reel(3, "How does a program start in Linux?", "Every program you start from the shell begins as a copy of the shell. This is fork and exec.", "Your Linux command starts as a COPY of something else")
L.scene("a", "How does a program start?", dict(type="stage", acc="green", items=[
    B("Shell", 0, 2.6, "0", (4.6, 2.2, 1.1), "green", sub="process 2001", to=[dict(at="1.1", pos=[-2.25, 2.6, 0])], s=0.92), T("press Enter", 0, 0.4, "0.1", 0.8, "amber", until="1.0"), B("Kernel", 0, -2.8, "0.2", (8.6, 1.5, 1.0), "amber", hot=["1.1", "2.1"]),
    B("Shell copy", 2.25, 2.6, "1.1", (4.6, 2.2, 1.1), "green", sub="process 2002", s=0.92, d=8, until="2.2"), T("fork", 0, 0.6, "1.2", 1.1, "green", until="2.0"),
    B("ls", 2.25, 2.6, "2.2", (4.6, 2.2, 1.1), "blue", sub="process 2002", s=0.92, hot=["2.2"]), T("exec", 2.25, 0.6, "2.3", 1.1, "blue"), T("waits", -2.25, 0.6, "3.1", 0.8, "soft")]),
  "You type l s, and |press Enter. How does a new program begin? The shell asks |the kernel, and something strange happens.",
  ("First, the kernel makes |a copy of the shell. Now there are two. This is called |fork.", "fork = make a copy"),
  ("Then the copy says, |replace me. And the copy |becomes l s. This is called |exec.", "exec = become the program"),
  "The first shell only |waits. When the program ends, the shell shows the prompt again.")
END(L, "Copy, then become. That's how almost every command starts in Linux.", "fork: copy", "exec: become")

L = reel(4, "How does a shop scanner work?", "Many bar code scanners tell the computer: I am a keyboard. They type the number and press Enter.", "The shop scanner is lying to the computer")
L.scene("a", "How does the shop scanner work?", dict(type="stage", acc="amber", items=[
    dict(k="scanner", pos=[-2.4, 3.0, 0], s=0.82, at="0", on="0.1", off="1.1"), dict(k="packet", pos=[2.3, 3.3, 0], s=0.82, at="0"), lap([out("scan the next item:", "0", "soft"), out("8901234", "1.3", "#4fd6a8"), out("Biscuits   Rs 20", "1.4", "#f2b24a")], y=-4.3, s=0.92, title="shop billing", fs=76), T("I am a keyboard", 0, 1.0, "1.1", 0.8, "green", until="1.2"),
    *[G(c, -2.4, 3.8, "1.2", "amber", d=i * 7, s=0.9, to=[dict(at="1.2", d=i * 7 + 6, pos=[-2.9 + i * 0.95, 1.0, 1.0], len=22)], until="1.4") for i, c in enumerate("8901234")], T("Enter", 0, 1.0, "1.4", 1.0, "green")]),
  "In a shop, the scanner goes |beep, and the price is on the screen. How does the computer know?",
  ("Here is the trick. Many scanners tell the computer, |I am a keyboard. They read the bar code, and |type the digits, one after the other, |very fast. And then they press |Enter by themselves.", ""))
L.scene("b", "Same as your terminal", dict(type="stage", acc="green", items=[B("keys", 0, 3.2, "0", (6.4, 1.6, 0.8), "amber", sub="a finger, or a scanner", hot=["0.1"]), W(0, 2.3, 1.5, "0.2"), B("one line", 0, 0.7, "0.2", (6.4, 1.6, 0.8), "blue", sub="ends with Enter", hot=["0.2"]), W(0, -0.2, -1.0, "0.3"), B("program", 0, -1.8, "0.3", (6.4, 1.6, 0.8), "green", sub="reads it, and answers", hot=["0.3"])]),
  "It's the same road as your Linux terminal. |Keys come in. Enter |ends the line. And |a program reads the line, and answers.")
END(L, "The computer doesn't know who pressed the keys. A finger, or a scanner.", "To the computer,", "it is a keyboard")

L = reel(5, "One wrong input stopped many websites", "On 28 February 2017, one wrong input in one command removed too many servers at Amazon.", "One wrong command. Four hours without websites")
L.scene("a", "28 February 2017", dict(type="stage", acc="red", items=[
    *[dict(k="rack", pos=[-3.3 + (i % 4) * 2.2, 2.9 - (i // 4) * 3.4, -0.4], s=0.56, at="0", d=i * 3, **({"until": "1.2"} if i not in (1, 6) else {})) for i in range(8)], T("remove a few servers", 0, -3.0, "0.2", 0.72, "amber", until="1.2"), T("too many removed", 0, -3.0, "1.2", 0.8, "red"), T("about 4 hours of problems", 0, -4.1, "1.3", 0.6, "soft")]),
  "Can one wrong command stop many websites at the same time? It |really happened. In twenty seventeen, an engineer at Amazon wanted to |remove a few servers.",
  "The command was right. But |one input was typed wrong. |Too many servers were removed. And many websites and apps had problems |for about four hours.")
L.scene("b", "What did they change?", dict(type="stage", acc="green", items=[lap([cmd("command  input", "0"), out("too much: refused", "0.2", "#4fd6a8", hl="0.2")], y=0.0, s=1.04, fs=70, title="example"), T("a safe limit", 0, -2.8, "0.2", 0.9, "green")]),
  "And the lesson? Amazon didn't just say, be careful. They changed |the tool. Now it works slowly, and |refuses to go below a safe number.")
END(L, "A computer does what you type, not what you mean. Read the line again, then press Enter.", "Read it again,", "then press Enter")

L = reel(6, "How did one small command catch an attacker?", "A web server that suddenly runs whoami is a strong alarm for defenders. This is why.", "Three words that catch a hacker: who am I")
L.scene("a", "How can whoami catch an attacker?", dict(type="stage", acc="blue", items=[
    lap([cmd("whoami", "0"), out("www-data", "0.2", "#ff7a7a")], y=0.0, s=1.04, fs=76, until="1.0"), T("a harmless command?", 0, -2.4, "0.1", 0.72, "amber", until="1.0"),
    B("web server", 0, 3.2, "1", (6.8, 1.6, 0.9), "green", sub="its job: send web pages", hot=["1.1"]), W(0, 2.3, 1.5, "1.2", "red"), B("shell", 0, 0.7, "1.2", (6.8, 1.6, 0.9), "red", hot=["1.2"]), W(0, -0.2, -1.0, "1.3", "red"), B("whoami", 0, -1.8, "1.3", (6.8, 1.6, 0.9), "red", mono=True, hot=["1.3"]), B("ALARM", 0, -4.1, "2.2", (6.8, 1.5, 0.9), "amber", hot=["2.2"], on="2.2")]),
  "Who am I. |A tiny command. It only prints |your user name. So how can it catch an attacker?",
  ("Look at |the web server. Its job is to send pages. It doesn't type commands. But an attacker who breaks in often starts |a shell, and asks first, |who am I?", "An attacker wants to know where he is"),
  ("Linux knows |the parent of every program. A web server is the parent of who am I? That's not normal. The security tool |raises an alarm.", ""))
END(L, "The command is harmless. But who started it, that tells the truth.", "Ask who", "started it")
