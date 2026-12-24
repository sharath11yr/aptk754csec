"""Reels for Linux 48, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 48, "selinux")
L = reel(1, "Root, and still: permission denied", "A second guard asks which program you are.", "I am root. Why am I DENIED?")
L.scene("a", "The second guard", dict(type="stage", acc="green", items=[M("person", 0, 3.4, "0", 0.85, "red"), down(0, 2.4, 1.8, "0.1"), B("guard 1: who are you?", 0, 1.1, "0.1", (8.6, 1.2, 0.8), "blue", h=0.62), T("root: yes", 0, 0.0, "0.1", 0.55, "green", d=12), B("guard 2: which program?", 0, -1.3, "0.2", (8.6, 1.2, 0.8), "green", h=0.62, hot=["0.2"]), T("web server reads passwords: no", 0, -2.4, "0.2", 0.55, "red", d=12), T("both must say yes", 0, -3.6, "1.0", 0.7, "amber")]),
  "|There are two guards in the kernel. The first one asks, who are you? Root may pass. |But the second one asks, which program are you, and is that your job? A web server doesn't need the passwords. So, no!",
  "|Both must say yes. On Ubuntu, it's App Armor. On Red Hat and Fedora, it's S E Linux.")
END(L, "Two guards, two questions.", "Not only who,", "also what")
L = reel(2, "The wall behind every Android app", "SELinux is enforced since Android 5.", "Your phone runs this secret guard")
L.scene("a", "Step by step", dict(type="stage", acc="green", items=[M("phone", 0, 2.6, "0", 0.95), *[rw(t, -0.5 - i * 1.2, a, c, w=8.8, h=0.52, hot=[a]) for i, (t, a, c) in enumerate([("4.3  only writes it down", "0.1", "steel"), ("4.4  a few parts", "0.2", "amber"), ("5.0  everything", "0.2", "green")])], T("each part has only its own job", 0, -4.1, "1.0", 0.55, "amber")]),
  "|It came step by step. In Android four point three, it only wrote down what it would have stopped. |Then it stopped a few parts, and since version five, it's on for everything.",
  "|So if somebody breaks into the part that plays videos, this part can still only play videos. It can't simply read your messages.")
END(L, "First watch, then stop.", "First watch,", "then enforce")
L = reel(3, "Error 403, but the rights are correct", "SELinux label: restorecon -Rv.", "Rights are 644. Why 403 Forbidden?")
L.scene("a", "The label", dict(type="stage", acc="amber", items=[rw("mv ~/index.html /var/www/html", 3.8, "0", "steel", w=9.2, h=0.46), T("403 Forbidden", 0, 2.5, "0", 0.95, "red"), rw("ls -Z", 1.0, "0.1", "blue", w=4.6, h=0.75, hot=["0.1"]), T("user_home_t", 0, -0.2, "0.2", 0.8, "amber", mono=True), rw("restorecon -Rv /var/www/html", -1.9, "1.0", "green", w=9.2, h=0.49, hot=["1.0"]), T("200 OK", 0, -3.4, "1.1", 1.0, "green")]),
  "|Look with a big Z. Every file on Fedora or Red Hat has a label. |This one says, I'm from a home. When you move a file, it keeps its old label. And the web server may not read things from homes.",
  "|Restore con gives it the label of its new place. |And the page is there. The guard was never off.")
END(L, "Repair the label, not the guard.", "Fix the label", "keep the guard")
L = reel(4, "Don't type setenforce 0", "Read, repair, test - and leave SELinux on.", "The worst Linux advice on the internet")
L.scene("a", "And now?", dict(type="stage", acc="red", items=[rw("setenforce 0", 3.6, "0", "red", w=7.0, h=0.8), T("the guard goes home", 0, 2.3, "0.1", 0.65, "red"), T("for ALL programs", 0, 1.4, "0.1", 0.65, "red", d=10), *[B(t, 0, 0.0 - i * 1.55, a, (7.8, 1.45, 0.8), "green", h=0.52, subh=0.75, sub=u, hot=[a]) for i, (t, u, a) in enumerate([("1  read", "what was denied?", "1.0"), ("2  repair", "the label, the profile", "1.1"), ("3  test", "with the guard on", "1.2")])]]),
  "|Yes, your page works. But you've sent the guard home, for all programs, because of one wrong label. The attacker says, thank you.",
  "|Do it like this. Read what was denied. |Repair the label, or the profile. |And test it, with the guard on. It takes ten minutes.")
END(L, "Read it, repair it, leave it on.", "Don't switch", "it off")
L = reel(5, "The escape that failed in 2019", "runc CVE-2019-5736 and SELinux.", "Hackers escaped Docker. But not here")
L.scene("a", "Why not here?", dict(type="stage", acc="violet", items=[B("bad container", 0, 3.5, "0.1", (7.0, 1.2, 0.8), "red", h=0.65), down(0, 2.8, 1.6, "0.1", "red"), dict(k="block", t="", pos=[0, 1.2, 0], size=[8.6, 0.5, 1.6], color="green", at="0.2", hot=["0.2"]), B("runc, on the real machine", 0, -0.2, "0.1", (8.4, 1.2, 0.8), "blue", h=0.55), T("container label + system file", 0, -1.6, "0.2", 0.55, "soft"), T("= no", 0, -2.5, "0.2", 0.9, "green", d=8), T("CVE-2019-5736", 0, -3.7, "1.0", 0.55, "amber")]),
  "|A bad container could write over the program that starts all containers. Then it was root on the real machine. |But with S E Linux on, a program with a container label may not write to a system file. So the attack failed.",
  "|The rule was there before anybody knew the hole. The update was needed anyway, but the machine was still healthy.")
END(L, "It knows the job, not the attack.", "It knows", "your job")
L = reel(6, "How to read an AppArmor denial", "journalctl -k | grep DENIED, aa-status, complain mode.", "Program broken on Ubuntu? Search this word")
L.scene("a", "Search for DENIED", dict(type="stage", acc="blue", items=[rw("journalctl -k | grep DENIED", 3.7, "0.1", "green", w=9.2, h=0.52, hot=["0.1"]), T("apparmor=\"DENIED\"", 0, 2.2, "0.2", 0.7, "red", mono=True), T("name=\"/data/song.mp3\"", 0, 1.2, "0.2", 0.6, "amber", mono=True, d=8), T("which program, which file", 0, 0.1, "0.2", 0.55, "soft", d=16), rw("aa-complain  profile", -1.6, "1.0", "amber", w=8.4, h=0.6), T("a week: only write it down", 0, -2.6, "1.0", 0.52, "soft", d=10), T("then enforce again", 0, -3.5, "1.1", 0.65, "green")]),
  "|Search the log of the kernel for one word, denied. |And there it stands. Which program, and which file. App Armor has stopped it, because this folder isn't in its list.",
  "|You can put this one profile into complain mode, look what the program needs, and add it. |Then switch it on again.")
END(L, "Search for denied first.", "Search for", "DENIED")
