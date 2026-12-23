"""Reels for Linux 01, written separately for the vertical screen. 5 to 7 for every lesson."""
from lesson import Lesson
T = lambda t, x, y, at, h=0.6, color="white", **k: dict(k="text", t=t, pos=[x, y, k.pop("z", 0.3)], h=h, color=color, at=at, **k)
B = lambda t, x, y, at, size=(7.6, 1.4, 0.7), color="steel", **k: dict(k="block", t=t, pos=[x, y, k.pop("z", 0)], size=list(size), color=color, at=at, **k)
W = lambda x, a, b, at, color="amber": dict(k="wire", pts=[[x, a, 0.1], [x, (a + b) / 2, 0.1], [x, b, 0.1]], at=at, color=color, r=0.09)
TAGS = ["linux", "linux shorts", "cyber security", "linux for beginners", "learn linux"]
def reel(n, title, desc, yt=None):
    return Lesson(__file__, f"lx01_r{n}", title, dict(title=(yt or title) + " #shorts", description=desc + "\n\nFull lesson: Linux for Cyber Security, lesson 1, on this channel.\n\n#shorts #linux #cybersecurity", tags=TAGS), portrait=True, speed=0.98)
# the last picture is the one idea to remember. Never our own name (owner's rule: no self-promotion at the end)
END = lambda L, say, a, b: (L.scene("end", "", dict(type="stage", items=[T("Remember", 0, 3.2, "0", 0.6, "soft"), T(a, 0, 1.6, "0", 1.0, d=6), T(b, 0, 0.1, "0", 1.0, "green", d=14)]), say), L.save())

L = reel(1, "What is a kernel?", "What is a kernel? Think of a waiter in a restaurant.", "What is a kernel? Think of a waiter")
L.scene("a", "What is a kernel?", dict(type="stage", acc="amber", items=[
    B("Kitchen", 0, 3.4, "0.1", (6.4, 2.0, 1.2), "steel", hot=["1.2"]), dict(k="person", pos=[0, -0.45, 0], color="amber", at="1.1", s=1.35, to=[dict(at="1.2", pos=[0, 0.5, 0]), dict(at="1.3", pos=[0, -0.45, 0])]), T("waiter", 2.7, 0.2, "1.1", 0.65),
    dict(k="person", pos=[0, -4.4, 0], color="blue", at="0", s=1.25), T("you", 2.4, -4.0, "0", 0.65), dict(k="block", t="", pos=[0, 2.1, 0], size=[8.6, 0.16, 2.0], color="red", at="0.2"), T("not allowed", -2.7, 1.55, "0.2", 0.55, "red", until="1.1"),
    dict(k="tag", t="food", pos=[-1.8, 1.4, 1.2], at="1.3", color="green", s=1.2, to=[dict(at="1.3", d=12, pos=[-2.4, -3.8, 1.2], len=34)])]),
  "You're hungry. The food is in |the kitchen. But |you're not allowed to walk in.", "So you tell |the waiter. The waiter |goes inside, and |brings your food. Simple, right?")
L.scene("b", "What is a kernel?", dict(type="stage", acc="amber", items=[
    B("Hardware", 0, 3.3, "0.3", (7.6, 1.9, 1.0), "steel", sub="the kitchen", hot=["1.2"]), B("Kernel", 0, 0.4, "0.2", (7.6, 1.9, 1.0), "amber", sub="the waiter", hot=["1.1", "1.3"]), B("App", 0, -2.5, "0.1", (7.6, 1.9, 1.0), "blue", sub="you", hot=["1.1", "1.3"]), W(2.8, -1.5, -0.6, "1.1"), W(2.8, 1.4, 2.3, "1.2")]),
  ("A computer works in the same way. |The app is you. |The kernel is the waiter. And |the hardware is the kitchen.", ""),
  ("The app asks. |Please open this photo. The kernel |goes to the disk, and |brings it back. The app never touches the hardware.", "App asks. Kernel brings."))
END(L, "That's all a kernel is. And Linux? Linux is exactly this. A kernel.", "The kernel", "brings it to you")

L = reel(2, "He said: it's just a hobby", "In 1991 a student wrote that his project won't be big. Today it runs the internet.", "He said it's just a hobby. Then it ran the world")
L.scene("a", "Helsinki, 1991", dict(type="stage", acc="amber", items=[dict(k="oldpc", pos=[0, 1.7, 0], rot=[0, 0.12, 0], s=1.55, at="0", fs=62, lines=[dict(t="just a hobby,", at="1.1", type=True), dict(t="won't be big and", at="1.2", type=True), dict(t="professional", at="1.2", type=True, d=42)]), T("Linus Torvalds, age 21", 0, -4.3, "0.1", 0.7)]),
  "Nineteen ninety one. |A student, twenty one years old, is writing a small program at home.", "He tells people on the internet. It's |just a hobby. It |won't be big and professional.")
L.scene("b", "Today", dict(type="stage", acc="green", items=[
    dict(k="phone", pos=[-2.6, 2.7, 0], rot=[0, 0.25, 0], s=0.95, at="0.1"), T("Android phones", -2.5, -0.1, "0.1", 0.48, "soft"), dict(k="rack", pos=[2.5, 2.7, 0], rot=[0, -0.2, 0], s=0.95, at="0.2"), T("web servers", 2.5, -0.1, "0.2", 0.48, "soft"),
    dict(k="rack", pos=[-3.2, -2.5, 0], s=0.6, at="0.3"), dict(k="rack", pos=[-1.4, -2.5, 0], s=0.6, at="0.3", d=6), T("supercomputers", -2.3, -4.6, "0.3", 0.48, "soft"), dict(k="heli", pos=[2.6, -3.2, 0], rot=[0.1, 0.3, 0], s=0.85, at="0.4"), T("Mars", 2.6, -4.9, "0.4", 0.48, "soft")]),
  "Today, that hobby is inside |Android phones. It runs |most web servers. The world's fastest |supercomputers. And it even flew |a helicopter on Mars.", "Its name is Linux.")
END(L, "So the next time you think your project is too small, remember this one.", "Small projects", "can grow big")

L = reel(3, "What happens when you open the camera?", "One touch on the camera app, and four things happen inside your phone.")
L.scene("a", "You touch the camera app", dict(type="stage", acc="green", items=[
    dict(k="phone", pos=[-2.9, 0.8, 0], rot=[0, 0.25, 0], s=1.25, at="0", open="2.2"), *[B(t, 2.0, y, a, (5.2, 1.35, 0.7), c, sub=s, hot=h) for t, y, a, c, s, h in [("Camera app", 4.0, "0.1", "blue", "asks", ["0.1", "2.2"]), ("Android", 1.8, "1.1", "green", "permission?", ["1.1", "1.2"]), ("Linux kernel", -0.4, "1.3", "amber", "camera driver", ["1.3"]), ("Camera", -2.6, "2.1", "steel", "switches on", ["2.1"])]],
    W(3.6, 3.3, 2.5, "1.1"), W(3.6, 1.1, 0.3, "1.3"), W(3.6, -1.1, -1.9, "2.1")]),
  "You touch the camera app. And you think, |the app opens the camera. No. It can't. It isn't allowed.",
  "It has to ask. |Android checks. Did you give this app permission? |Yes. Then the request goes down to |the Linux kernel.",
  ("And the kernel |switches on the real camera, and |sends the picture back to your screen. All this in less than a second.", "The app can only ask"))
END(L, "That's why your phone asks you, allow this app to use the camera? Now you know who's asking.", "Apps ask.", "Linux decides.")

L = reel(4, "How does one processor run many apps?", "One core runs one program at a time. So how does everything run together?")
L.scene("a", "One core, many apps?", dict(type="stage", acc="green", items=[dict(k="share", names=["Music", "Chat", "Browser"], pos=[0, 1.6, 0], at="0.1", step=30, s=0.98), T("one turn = a few milliseconds", 0, -3.3, "1.1", 0.56, "amber")]),
  "Music is playing. A chat is open. A page is loading. But |one core of your processor can run only one program at a time. So how?",
  ("Watch closely. The kernel gives |a few thousandths of a second to the first one. Stop. Next one. Stop. Next one. It never lets anybody sit for long.", "Very fast turns"),
  "It's like one teacher with three students. A little time for each one, again and again. So fast, that nobody feels alone.")
END(L, "So your apps aren't running together. They're taking turns. This is one of the four jobs of the Linux kernel.", "One core,", "taking turns")

L = reel(5, "Ubuntu, Kali, Red Hat: what's the difference?", "Same kernel, different packages. That is what a Linux distribution means.")
L.scene("a", "Are these different Linuxes?", dict(type="stage", acc="amber", items=[
    *[dict(k="distro", t=t, color=c, items=i, pos=[x, y, 0], at=a, s=0.98) for t, c, i, x, y, a in [("Ubuntu", "red", ["easy desktop", "daily use"], -2.3, 2.8, "0.1"), ("Red Hat", "violet", ["long support", "companies"], 2.3, 2.8, "0.2"), ("Kali", "blue", ["security tools", "testers"], -2.3, -2.2, "0.3"), ("Android", "green", ["touch system", "phones"], 2.3, -2.2, "1.4")]]]),
  "|Ubuntu. |Red Hat. |Kali. Are these all different Linuxes? No. Look inside the boxes. See the yellow cube? It's the same in every box.",
  ("That cube is the Linux kernel. |Ubuntu packs it for daily use. |Red Hat packs it for companies. |Kali adds tools for security testers. And even |Android has it inside.", "Same engine, different cars"))
END(L, "It's like the same engine in different cars. Learn one, and you can drive them all.", "Learn one,", "know them all")

L = reel(6, "Is Kali Linux illegal?", "Kali Linux is legal. What matters is permission.")
L.scene("a", "Is Kali Linux illegal?", dict(type="stage", acc="blue", items=[dict(k="distro", t="Kali", color="blue", items=["security tools", "for testers"], pos=[0, 2.2, 0], at="0", s=1.35, until="1.2"), T("No", 0, -2.4, "0.1", 1.8, "green", flat=False, until="1.0"), T("a box of tools", 0, -2.2, "1.1", 0.85, until="1.2"),
    dict(k="person", pos=[-2.6, 3.4, 0], color="green", at="1.2", s=1.1), dict(k="lock", pos=[2.2, 3.7, 0], at="1.2", s=1.2, open="1.2"), T("your house: fine", 0, 1.6, "1.2", 0.68, "green"), dict(k="person", pos=[-2.6, -1.4, 0], color="red", at="1.3", s=1.1), dict(k="lock", pos=[2.2, -1.1, 0], at="1.3", s=1.2), T("without permission: a crime", 0, -3.3, "1.3", 0.62, "red")]),
  "Is Kali Linux illegal? Many students are scared to even install it. The answer is, |no.",
  ("Kali is |a box of tools. Think of a locksmith. Opening |your own lock is fine. Opening somebody else's lock, |without asking, is a crime. The tool is the same. The permission is different.", "The tool is legal. Permission decides."))
END(L, "So practise only on your own machine, or on labs made for practice.", "Practise only", "with permission")

L = reel(7, "Why can't a game read your bank app?", "Every Android app is a separate Linux user. The Linux kernel keeps them apart.", "Why can't a game read your bank app?")
L.scene("a", "Same phone, two apps", dict(type="stage", acc="green", items=[
    dict(k="phone", pos=[0, -1.4, 0], rot=[0, -0.3, 0], s=1.45, at="0"),
    B("Bank app", -2.4, 4.0, "0.1", (4.4, 1.5, 0.7), "green", hot=["1.1"]), B("Game", 2.4, 4.0, "0.2", (4.4, 1.5, 0.7), "red", hot=["0.3", "1.2"]),
    dict(k="tag", t="read it?", pos=[2.6, 2.7, 1.4], at="0.3", color="red", to=[dict(at="0.3", d=12, pos=[-2.4, 2.7, 1.4], len=26)], until="1.1"),
    dict(k="tag", t="user 10145", pos=[0, -1.0, 2.0], at="1.1", color="green", to=[dict(at="1.1", d=14, pos=[-2.5, 2.7, 1.4], len=24)]), dict(k="tag", t="user 10162", pos=[0, -1.0, 2.0], at="1.2", color="red", to=[dict(at="1.2", d=10, pos=[2.5, 2.7, 1.4], len=24)])]),
  "You have |a bank app and |a game on the same phone. Why can't the game |read your bank details?",
  "Because when you install an app, Android makes |a separate Linux user, only for that app. And |the next app gets a different one.")
L.scene("b", "The kernel checks", dict(type="stage", acc="green", items=[
    B("Bank app", -2.4, 4.0, "0", (4.4, 1.5, 0.7), "green", sub="user 10145", hot=["0.2"]), B("Game", 2.4, 4.0, "0", (4.4, 1.5, 0.7), "red", sub="user 10162", hot=["1.1"]), B("Linux kernel", 0, 0.9, "0.2", (8.6, 1.6, 1.0), "amber", sub="same user?", hot=["0.3", "1.2"]), B("bank file", 0, -2.4, "0.1", (5.4, 1.6, 0.7), "green", sub="owner: 10145", hot=["0.4"]),
    dict(k="tag", t="open", pos=[-2.4, 2.8, 1.2], at="0.2", color="green", to=[dict(at="0.3", pos=[-2.4, 2.0, 1.2], len=14), dict(at="0.4", pos=[-1.6, -1.2, 1.2], len=30)], until="1.0"), dict(k="tag", t="open", pos=[2.4, 2.8, 1.2], at="1.1", color="red", to=[dict(at="1.1", d=12, pos=[2.4, 1.9, 1.2], len=16), dict(at="1.2", pos=[2.4, 3.0, 1.2], len=20)]), T("permission denied", 0, -4.0, "1.2", 0.7, "red")]),
  "The bank file |belongs to user one zero one four five. |The bank app asks. |The kernel checks. Same user. |Allowed.",
  ("Now |the game asks for the same file. Different user. |Permission denied. The game never sees it.", "Every app is a separate Linux user"))
END(L, "This happens on your phone, all day, and you never notice. That's the Linux kernel, protecting you.", "One app,", "one Linux user")

L = reel(8, "How do engineers stop a password attack?", "Thousands of failed passwords in the log, and the one command that blocks them.")
L.scene("a", "A real attack in the log", dict(type="stage", acc="red", items=[
    dict(k="laptop", pos=[0, -1.2, 0], s=1.24, at="0", title="login log of a server", fs=54, lines=[dict(t="sudo tail -f auth.log", p="$", at="0.1", type=True), *[dict(t="Failed password 203.0.113.9", at="0.2", d=i * 14, color="red") for i in range(4)], dict(t="sudo ufw insert 1 deny", p="$", at="1.2", type=True), dict(t="     from 203.0.113.9", at="1.2", type=True, d=56), dict(t="Rule inserted", at="1.2", d=112, color="green")]), T("one address, thousands of guesses", 0, -4.3, "1.1", 0.52, "red", until="1.2"), T("blocked by the kernel", 0, -4.3, "1.3", 0.72, "green")]),
  "This is the login log of |a Linux server. |Failed password. Failed password. Failed password.", ("|Somebody is guessing the password, thousands of times. So the engineer types |one command. Block this address. And from now on, |the Linux kernel drops everything that comes from it.", ""))
END(L, "The attacker keeps knocking. But nobody hears it. This is a real job, and it starts with Linux.", "Read the log,", "block the attack")
