"""Reels for Linux 46, written separately for the vertical screen."""
from scenekit import *
reel = reels(__file__, 46, "rsync")
L = reel(1, "300 files, but only 24 KB sent", "rsync sends only what has changed.", "Why did my backup send only 24 KB?")
L.scene("a", "How does it know?", dict(type="stage", acc="green", items=[T("yours", -2.4, 3.9, "0", 0.6, "blue"), T("the copy", 2.4, 3.9, "0", 0.6, "green"), *[rw(a, 2.7 - i * 1.2, "0.1", c, w=4.4, h=0.52, x=x, d=i * 5) for x in (-2.4, 2.4) for i, (a, c) in enumerate([("f6  09:10", "steel"), ("f7  18:02" if x < 0 else "f7  09:10", "red"), ("f8  09:10", "steel")])], T("only f7 travels", 0, -1.2, "0.2", 0.75, "green"), rw("rsync -av photos/ /backup/", -2.8, "1.0", "green", w=9.0, h=0.5, hot=["1.0"])]),
  "|R sync looks at two things. The size, and the time of the last change. Both the same? Then nothing is sent. |Only file seven is different, so only file seven travels. In my test, that was twenty four kilobytes, not six megabytes.",
  "|Remember this line. It works over the network, too, and if the connection breaks, you simply start it again.")
END(L, "Copy only what's new.", "Send only", "what is new")
L = reel(2, "tar -xzf: what do the letters mean?", "c create, t list, x extract, z gzip, f file.", "tar -xzf explained in 50 seconds")
L.scene("a", "What they mean", dict(type="stage", acc="amber", items=[*[T(a, -2.9, 3.6 - i * 1.25, at, 1.25, c, mono=True) for i, (a, at, c) in enumerate([("c", "0.1", "green"), ("t", "0.2", "amber"), ("x", "0.2", "violet"), ("z", "0.3", "blue"), ("f", "0.3", "red")])], *[T(a, 1.2, 3.6 - i * 1.25, at, 0.7, "soft") for i, (a, at) in enumerate([("create", "0.1"), ("look inside", "0.2"), ("unpack", "0.2"), ("press", "0.3"), ("file name next", "0.3")])], rw("tar -tzf strange.tar.gz", -3.2, "1.0", "amber", w=8.8, h=0.56, hot=["1.0"])]),
  "|C, create a new box. |T, look what's in it. X, unpack it. |Z means, press it with G zip. And F says, now comes the name of the file. So the F stands at the end.",
  "|And if a box comes from a stranger, always start with the T. Look first, then unpack.")
END(L, "Create, look, unpack.", "c, t, x", "that's all")
L = reel(3, "gzip made my file bigger", "Compression works only when something repeats.", "I compressed a file and it got BIGGER")
L.scene("a", "Why?", dict(type="stage", acc="red", items=[T("text", 0, 4.0, "0.1", 0.6, "soft"), B("1,989 KB", 0, 3.0, "0.1", (8.6, 1.0, 0.8), "blue", h=0.55), B("641 KB", -2.9, 1.7, "0.1", (2.8, 1.0, 0.8), "green", h=0.5, d=20), T("random bytes", 0, 0.3, "0.2", 0.6, "soft"), B("20,000 bytes", 0, -0.7, "0.2", (8.5, 1.0, 0.8), "blue", h=0.55), B("20,026 bytes", 0, -2.0, "0.2", (8.7, 1.0, 0.8), "red", h=0.55, d=20, hot=["0.2"]), T("nothing repeats", 0, -3.5, "1.0", 0.7, "amber")]),
  "|In a text, the same words come again and again. G zip writes them in a shorter way, and only a third is left. |But in random bytes, nothing repeats. So nothing can be saved, and it even needs a few bytes for its own notes.",
  "|That's the whole secret. It doesn't press like a machine. It looks for what repeats.")
END(L, "It only presses what repeats.", "Repeats?", "then press")
L = reel(4, "One slash changes your backup", "rsync photos vs photos/ - and the -n dry run.", "This tiny slash changes your whole backup")
L.scene("a", "One sign", dict(type="stage", acc="amber", items=[rw("rsync -a photos /backup", 3.7, "0.1", "amber", w=8.8, h=0.58), T("/backup/photos/img.jpg", 0, 2.4, "0.1", 0.62, "amber", mono=True, d=16), rw("rsync -a photos/ /backup", 0.6, "0.2", "green", w=8.8, h=0.58), T("/backup/img.jpg", 0, -0.7, "0.2", 0.62, "green", mono=True, d=16), rw("rsync -avn ...", -2.6, "1.0", "blue", w=6.4, h=0.66, hot=["1.0"]), T("shows it, does nothing", 0, -3.8, "1.0", 0.55, "soft", d=12)]),
  "|Without a slash, it takes the folder itself. In the backup, you find a folder photos. |With the slash, it takes only what's in it. All pictures lie directly in the backup, between your other files.",
  "|You don't have to learn it by heart. Put an N into the line. Then it only shows what it would do, and touches nothing.")
END(L, "Not sure? First with N.", "First -n", "then do it")
L = reel(5, "3 TB of a state office, no password", "Oklahoma 2018: an open rsync server.", "3 TB of government files. No password")
L.scene("a", "How was that possible?", dict(type="stage", acc="red", items=[M("rack", 0, 3.0, "0", 0.78), T("port 873, open to all", 0, 0.0, "0.1", 0.65, "red"), T("3 TB", 0, -1.3, "0.2", 1.4, "red"), T("Oklahoma, December 2018", 0, -2.4, "0.2", 0.5, "soft"), rw("rsync -e ssh ...", -3.7, "1.0", "green", w=7.2, h=0.62, hot=["1.0"])]),
  "|R sync can run as a server, with its own door. This one asked nobody for a password. |Researchers of the company Up Guard found it, with millions of files of a state office in Oklahoma. They reported it, and it was closed on the next day.",
  "|So go through S S H, with your key. Then there is no extra door that somebody could forget.")
END(L, "No password means public.", "No password", "= public")
L = reel(6, "A mirror is not a backup", "--delete copies your mistakes, too.", "Your backup deleted your photos, too")
L.scene("a", "What went wrong?", dict(type="stage", acc="red", items=[B("your folder", 0, 3.6, "0", (7.4, 1.2, 0.8), "blue", h=0.65), down(0, 2.9, 2.2, "0", "red"), B("mirror", 0, 1.3, "0", (7.4, 1.8, 0.8), "red", h=0.65, subh=0.75, sub="--delete"), T("deleted here, deleted there", 0, 0.0, "0.1", 0.6, "red"), *[B(t, -3.1 + i * 3.1, -1.8, "1.0", (2.9, 1.3, 0.8), "green", h=0.62, d=i * 7) for i, t in enumerate(["Mon", "Tue", "Wed"])], T("keep the past", 0, -3.4, "1.0", 0.75, "green", d=20)]),
  "|The program did exactly what it was told. With the option delete, the copy becomes a mirror. What's gone here, is gone there. And if a virus encrypts your files, the mirror takes those.",
  "|A backup needs the past. Keep several days, and one copy that isn't connected. Then a mistake from Monday can still be repaired on Wednesday.")
END(L, "A mirror has no memory.", "Mirror", "is not backup")
