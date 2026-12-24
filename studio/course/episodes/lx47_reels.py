"""Reels for Linux 47, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 47, "linux permissions")
L = reel(1, "What does the + in ls -l mean?", "There is an ACL behind it: getfacl shows it.", "rw-r-----+   What is this plus?")
L.scene("a", "The plus sign", dict(type="stage", acc="amber", items=[rw("rw-r-----+  report", 3.7, "0", "steel", w=8.6, h=0.66), rw("getfacl report", 2.0, "0.1", "green", w=7.2, h=0.66, hot=["0.1"]), T("user::rw-", 0, 0.6, "0.2", 0.6, "soft", mono=True), T("user:ravi:r--", 0, -0.3, "0.2", 0.75, "amber", mono=True, d=8), T("group::r--", 0, -1.2, "0.2", 0.6, "soft", mono=True, d=14), T("other::---", 0, -2.0, "0.2", 0.6, "soft", mono=True, d=18), T("a list with names", 0, -3.4, "1.0", 0.7, "green")]),
  "|Ask with get F A C L. |And now you see it. Behind the normal rights, there's a list with names. Here, Ravi may read this file, too, and nobody else.",
  "|It's called an A C L, an access control list. Like the man at the door, who has a list with the names of the guests.")
END(L, "A plus means, there's a list.", "+ = a list", "use getfacl")
L = reel(2, "Give one person access, not everybody", "setfacl -m u:ravi:r file instead of chmod 777.", "Stop using chmod 777. Do this")
L.scene("a", "One name", dict(type="stage", acc="green", items=[rw("chmod 777 report", 3.7, "0.1", "red", w=8.0, h=0.62), T("the whole world", 0, 2.6, "0.1", 0.6, "red", d=12), rw("setfacl -m u:ravi:r report", 1.0, "0.2", "green", w=9.0, h=0.53, hot=["0.2"]), M("person", -2.3, -1.4, "0.3", 1.1, "green"), T("ravi: yes", -2.3, -3.4, "0.3", 0.6, "green"), M("person", 2.3, -1.4, "0.3", 1.1, "red"), T("eve: denied", 2.3, -3.4, "0.3", 0.6, "red")]),
  "|Many people type seven, seven, seven. Then the whole world may read and change it. |Better, set F A C L. M for modify, a user, Ravi, may read. |I tested it. Ravi can open the file, and Eve still gets, permission denied.",
  "And when the work is done, you take the name away again, with X.")
END(L, "One name, not the whole world.", "One name", "not 777")
L = reel(3, "On the list, and still denied", "chmod changes the ACL mask.", "He is on the list, but still DENIED")
L.scene("a", "The mask", dict(type="stage", acc="red", items=[rw("chmod 600 report", 3.7, "0.1", "amber", w=8.0, h=0.62, hot=["0.1"]), T("user:ravi:r--", 0, 2.1, "0.2", 0.8, "white", mono=True), T("#effective:---", 0, 1.1, "0.2", 0.8, "red", mono=True, d=8), rw("mask::---", -0.6, "0.3", "red", w=6.0, h=0.75, hot=["0.3"]), T("the most that", 0, -2.0, "1.0", 0.65, "amber"), T("an entry can get", 0, -2.9, "1.0", 0.65, "amber", d=6)]),
  "|Somebody had typed C H mod, six hundred, after that. |His name is still there. But look at the word effective. Nothing! |The reason is the mask.",
  "|It says how much every entry of the list can get at most. And on a file with such a list, C H mod changes the mask. So set the right again with set F A C L, and it's repaired.")
END(L, "After C H mod, check the mask.", "With a +", "check the mask")
L = reel(4, "Root, cut into 41 pieces", "Linux capabilities give one right, not all.", "Root is not one power. It's 41 pieces")
L.scene("a", "One piece", dict(type="stage", acc="violet", items=[*[B("", -3.9 + (i % 9) * 0.98, 4.0 - (i // 9) * 0.8, "0", (0.84, 0.66, 0.6), "green" if i == 10 else "red", d=i // 2) for i in range(41)], T("bind: Permission denied", 0, -0.5, "0.1", 0.62, "red", mono=True), rw("setcap cap_net_bind_service=ep web", -1.7, "0.2", "green", w=9.2, h=0.4, hot=["0.2"]), T("listening on 80", 0, -2.9, "0.3", 0.7, "green", mono=True), T("still a normal user", 0, -3.8, "1.0", 0.55, "amber")]),
  "|I wrote a small web server. It wants door eighty, but that's only for root. Denied! |So I give it one single piece, the right to open such a door. |And it works.",
  "|The program still runs as a normal user. If somebody breaks into it, they've got one piece, not the whole machine.")
END(L, "Give one piece, never everything.", "One piece", "not all of root")
L = reel(5, "The backdoor that find doesn't see", "getcap -r / finds programs with hidden powers.", "This Linux backdoor hides from find")
L.scene("a", "Where is it?", dict(type="stage", acc="red", items=[rw("find / -perm -4000", 3.8, "0.1", "steel", w=8.0, h=0.6), T("nothing strange", 0, 2.7, "0.1", 0.6, "soft", d=12), rw("getcap -r / 2>/dev/null", 1.2, "0.2", "green", w=8.8, h=0.56, hot=["0.2"]), T("ping  cap_net_raw=ep", 0, -0.2, "0.2", 0.6, "green", mono=True, d=12), T("python3  cap_setuid=ep", 0, -1.3, "0.3", 0.66, "red", mono=True), T("can become any user!", 0, -2.5, "0.3", 0.65, "red", d=12)]),
  "|The team looks for programs with an S. Nothing. |But there's a second list, with get cap. Ping has a small power, that's normal. |And Python can become any user? That's never normal! Everybody who can start it could become root.",
  "So a check of a server always needs both lists.")
END(L, "Two lists, not one.", "find S", "and getcap")
L = reel(6, "Root in Docker isn't real root", "14 of 41 capabilities, --cap-drop=ALL.", "You're root in Docker. Or are you?")
L.scene("a", "Is it?", dict(type="stage", acc="blue", items=[B("container", 0, 3.4, "0", (7.6, 1.8, 0.9), "violet", h=0.75, subh=0.75, sub="id: uid=0(root)"), T("14 of 41 pieces", 0, 1.5, "0.1", 0.85, "amber"), *[T(t, 0, 0.3 - i * 0.9, "0.2", 0.6, "red", d=i * 9) for i, t in enumerate(["set the clock: no", "load a module: no", "change the network: no"])], rw("--cap-drop=ALL", -3.3, "1.0", "green", w=7.4, h=0.68, hot=["1.0"])]),
  "|No! Docker takes most of the pieces away, before it starts. Only fourteen are left. |So this root can't set the clock, can't load a kernel module, and can't change the network of the machine.",
  "|Good teams go further. They drop all of them, and add only the one that's really needed.")
END(L, "Drop all, add one.", "Drop all", "add one")
