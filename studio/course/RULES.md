# How every Cyber lesson and reel is made
- Easy first: short sentences, daily words, one small idea at a time. A picture from daily life comes before the technical word. The student should feel "this is easy".
- Clear and complete: say what it is, why it exists, why it has that name, and what happens inside the machine, step by step.
- Show it, do not only say it: every sentence has something moving in 3D on the spoken word.
- One topic per video. 2 to 3 REAL APPLICATIONS at the end of the topic: a real system (web server, Android app sandbox, a security engineer at work) shown working step by step, with real program names, files and commands. Not fun facts, and not only a comparison. Then the questions students feel shy to ask.
- Every command: what the letters mean, why this name, what we type on the left, what the machine does on the right, what comes back.
- Defensive and legal: always "with permission".
- Reels are written and rendered separately (1080x1920), 5 or more for each lesson. Never cropped from the long video.
- Everything is uploaded PRIVATE. The owner reviews, then it is made public.
- Facts (dates, names, numbers) are checked before the script is final.
- No self-promotion at the end: no channel name, no logo card, no "follow", "subscribe" or "comment". A reel ends on the one idea to remember; a lesson ends on what comes next.

## Every lesson, step by step (from the owner's plan, 23 December 2026)
1. One topic, one video, in the order of SYLLABUS.md, from zero. Every fact, command and number is checked on a reliable source, or run on a real machine, before it is written.
2. Order: a surprising question from real life, the topic step by step, worked examples, 2 to 3 real applications (new ones, see APPLICATIONS.md), common doubts (each one with its own picture: `L.doubts`), 3 practice questions, recap.
3. Always show where a process starts, which way it goes, and where it ends. Nothing to memorize: say why it works.
4. Before rendering: stills of every scene (course_stills.mjs), `node course_openings.mjs <dir> <props>` must say 0 empty, and look at the thumbnail (course_thumb.mjs, `thumb` in the lesson file).
5. After rendering: check_video.py (sound, speech, pictures) and course_empty.py. Upload private. Nothing goes public until the owner says yes.
6. Reels: 5 or more for each lesson, never cut from the long video. From lesson 6 on 50 to 60 seconds (owner's rule): an opening that makes curious, the topic explained in detail, a scene with several real uses, one clear idea at the end. The openings must differ from reel to reel, in words and in picture: "Did you ever wonder ...?", "Did you know ...?", "Let's learn about ...", a direct question, a surprising fact. The added part is in episodes/longer/lxNN.py; then run queue_build.py. Look at the picture sheet too: a check can miss something.
7. Only one failed part is made again, never the whole video. Every install has a time limit and a retry (ci.sh).
- Opening of every reel (owner, 24 December 2026): the FIRST sentence names the topic in plain words, as a question or a small observation ("What happens when we type ls in Linux?"), and the topic stands on the screen from the first moment. All openings are in episodes/longer/openings_*.txt, and they are varied.

## Visuals are the main thing (owner, 25 December 2026) - this rule wins over all others about pictures
- "Bring animations, not text, they won't understand like that." "Visuals are our main thing."
- The story is ACTED: people, thieves, keys, coats, tickets, files, phones and servers in real places do what the voice says (set type "act", src/act.tsx; pattern: episodes/sb27_acted.py). Lists of sentences and rows of boxes are not a picture.
- Test: with the sound off, a beginner must understand what happens. On the screen stand only the title and a few labels of one to three words.
- Something moves on every sentence; no picture stands still for more than about three seconds.
- Owner, 25 December 2026: explain everything with respect to WHERE IT REALLY WORKS. A story from daily life is only the door; then the video shows the real thing at its real place (the web server in the data centre, the phone, the bank app, the engineer at work), acted out, step by step, with the real command or screen.
