# How it works (24 December 2026)
A new series the user asked for: 3D cartoons that explain everyday things. Host: Squint, a magnifying glass with one big eye. Instagram: squintlooksinside, id 17841444569707432, connected 24 December 2026. Post there ONLY, and only videos he has approved. Posted at 16:00 and 22:00 UK by a scheduled task, only 22:00 on Wednesday and Sunday (the user, 24 December). status.json holds captions, cover_ms and what is posted.
Library page: tab "how", ids how01, how02... On 24 December he approved the style, had how01 posted, and asked for 10 more (how02 to how11). Every video still needs his own "Good to post".

Setup: run reels/setup.sh, make /home/claude/how, copy this folder in, `npm i three esbuild`, `ln -s <clone>/one-in-a-hundred/kit kit`.
Steps: check facts in proper sources; record (voice Asher UaYTS0wayjmO9KD1LR4R, eleven_v4, 1 take, about 630 credits for 78 s); transcribe (free); `python3 mk.py howNN result.json` inside /home/claude/reels, copy the folder over; write shots.js (copy how01); `./pv.sh howNN [times]` makes a preview sheet; `./render.sh howNN` in the background, about 11 minutes; then ../kit/check_words.py; reels/library_copy.sh for the page copy.
Look: one flat bright colour behind each scene, glossy toy models, a new shot every 2 to 6 seconds, white pill labels, captions in Poppins with key words yellow, 70 to 85 seconds. `z` on a shot pulls the camera back (default 1.2): keep whole objects in frame. Word numbers count from 0; an index past the end stops the build. Our own characters only: do not copy Ricks Clips, Zack D Films or any other channel.

## What the numbers say (1 January, from the daily check; first nine judged videos)
Early signs, not proof. For NEW videos only; do not remake finished ones. This is about choosing the TOPIC and how it is told.
- Best so far: the lift, the plane window and the kettle. The petrol pump, the zip and the door lock held people least.
- Pick topics with a small worry or a secret in them: "would you fall?", "there is a hole in your plane window", a hidden tunnel in something you use every day. A plain "how does this part work" topic needs a stronger reason to care, or leave it.
- Say why it matters to the viewer early (what would happen if it failed, or what people get wrong), then explain. Do not go straight from the question to naming parts.
- Within about 10 seconds give a first surprise that is easy to picture ("It isn't one window. It's three."). Then keep to one moving part at a time, and give another surprise or a "what if" about halfway.
- Keep it true and calm: never make an everyday thing sound more dangerous than it is, and always give the reassuring answer.

## Quicker way (videos 2 to 11, use this)
Import everything from ../common.js: setup(J) gives A, Z, w(line, word), fx; cam([time,x,y,z,width,yaw,pitch],...) frames by how many units fit across the phone; face() puts a face on anything; props.js has car, flow, pipe, spring, bub, cloud, arrow, person, sign. mus.json lists [line, music level]. Files: ./pv.sh ID, then scan.cjs (run inside a folder holding film.js: catches crashes just after a cut), then add the ID to q.txt with ./queue.sh running (about 9 to 12 minutes each), check ck.jpg and that out.mp4 is the full length, ./patch.sh ID from to redoes some frames only, ./ready.sh ID makes the page copy and pushes the full file, meta.py holds titles, covers and captions. Topics used: microwave door, plane window hole, petrol pump, lift, kettle, zip, contactless card, pin lock key, fridge, toilet bend, traffic light loops.
