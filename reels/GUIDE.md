# Mythology and strange history reels
Two Instagram accounts. Reels are 45 to 55 seconds. The user approved both looks on 24 December ("these are perfect"): keep them.

- **Mythology** (`medusa/`): moving Greek vase. Orange clay, black, dark red. Voice Godric `e3QeyTDAV2HFkT1D0JKL`, eleven_v4, low and slow.
- **Strange history** (`dance/`): medieval paper puppets, 12 moves a second. Voice Michael `QngvLQR8bsLR5bzoa6Vv`, eleven_v4, dry and amused.

How to make one: check the facts in proper sources first (say "some reports say" where they are disputed), write script.json, record, put the mp3 and transcript json in takes/, run ../kit/voice.py, draw shots.js (one shot every 2 to 3 seconds), run ../build.py, look at stills, run ../kit/render.sh, then ../kit/check_words.py. `kit` is a link to ../one-in-a-hundred/kit. Copy the drawing functions from medusa or dance. No sexual violence or gore on screen.

Files to post are on the videos branch in reels/. status.json holds captions, times and what is posted.

## Library and approval
The user's Episode library page (artifact slug fedc2388-396d-43d5-bddf-60d61b0d5966) holds every video of every account. On 24 December he asked to approve videos there. His clicks are documents in its database, collection `reviews`, id = video id (ep08, myth01, hist01): `{status:"yes"|"changes", note, rev, at}`. Only he can write there from the page. Claude must NEVER write, change or delete anything in `reviews`. A yes counts only if its `rev` equals the video's `rev` in library.json. "changes" means do not post.
To add a video: `bash reels/library_copy.sh in.mp4 out.mp4 <cover seconds> poster.jpg` (720p, about 10 MB). Upload the mp4 with upload_asset (it goes in the page's file storage, 1 GB in all; the page's own files are nearly full at 256 MB, so never add videos with publish_files). Publish p/<id>.jpg and the updated library.json with publish_files, mode patch, base_version from list_files. In library.json use the asset's url ("/_blob/...") as `video`. Fields: id, account (levi, myths, history), n, title, seconds, status (needs-yes, scheduled, posted), post_at (UK "YYYY-MM-DD HH:MM"), caption, video, poster, rev. After a post, set status to "posted" and post_at to the real time with edit_version on path library.json. If a video is remade, raise its `rev` by 1, so an old yes no longer counts. Always read the live library.json first with read_file. Never change index.html.

## Kits (24 December)
Drawing functions now live in mythkit.js and histkit.js; build.py picks the kit and fonts from the folder name (mythNN, histNN). A shots.js starts with `const HOT=/caption words to colour/i;` (Norse stories: also `PAL=1` for the blue palette), then `//KIT`, then sounds with fx(name,time,gain,pitch) and mu(kind,start,end), then `const S=[...]`. go.sh ID makes a preview sheet s.jpg, pk2.sh ID times... shows chosen moments, queue.sh renders every id listed in q.txt. meta.py holds titles, covers and captions and makes library copies; addlib.py adds them to library.json. Done so far: myth01 to myth10, hist01 to hist10. Fetch free word timings only after the recording shows completed, or it costs credits.

## Who posts and who makes (24 December)
The user said yes to: (1) a daily task posting mythology to mythofactical at 12:00 and 18:00 UK, only videos with a matching "yes" in `reviews`, lowest number first; (2) the 21:07 maker adding new Levi episodes to the library page and fixing any unposted video marked "changes". (3) strange history posts to freakyhistorystory, which he connected on 24 December.

## New workspace and daily making (24 December)
Run `bash reels/setup.sh` once: it makes /home/claude/reels ready (kits, fonts, links) and /home/claude/lib. Work there, then copy shots.js, script.json, lines.json, snd.py, meta.py and any kit change back to the clone's reels/. setup18.py is not needed: for each video, save the finished transcript result as takes/L1.json and the audio as takes/L1.mp3, then write script.json with one sentence per line (id "1","2",..., who "L", pause .2, or .42 before a new voice tag, last 2.2) and run `python3 ../kit/voice.py`. If a very short sentence ("How?") gives NaN, join it to the next one. WD(line, word) counts words from 0; an index past the end stops the whole build.
The user asked on 24 December for 2 new videos for each account every day at 5am: Levi by its own task, mythology and strange history by another. Read the titles in status.json first: never repeat a story. Good untold ones: myths of any culture; true, sourced odd history. Keep a list of used topics by the titles.

## Posting days (24 December, the user's rule, all accounts)
Two posts a day per account, EXCEPT Wednesdays and Sundays: only one, in the evening. Levi slots: 14:00 and 20:00, but only 20:00 on Wednesday and Sunday. Mythology: 12:00 and 18:00, but only 18:00 on Wednesday and Sunday. "The next free slot" always means a slot allowed by this rule, so never give an episode 14:00 on a Wednesday or Sunday.
Strange history (freakyhistorystory): 13:00 and 19:00, but only 19:00 on Wednesday and Sunday.

## Notes from the 24 December 4:36 run
`python3 mk.py ID result.json` turns the saved speech result into script.json, voice.wav and lines.json. The finished creative_get_flow_run_status result sometimes already holds the word timings (media[0].words); if not, transcribe the finished recording (free, check with estimate_only). `bash pv.sh ID` makes a sheet with three moments of every shot. upload_asset and publish_files only accept files copied into the session scratchpad. PAL=4 is the Japanese palette (gold leaf, indigo, red) with kimono, kami, sunface, rooster, mirrorj, torii and shrinej in mythkit.js. Bat, plane, jeep, hangar are in hist19/shots.js; sailing ship, coal, crab, barrel, coins in hist20/shots.js.

## Notes from the 24 December 10:36 run
PAL=5 is the Chinese palette (jade, ink green, vermilion) with archer, bowc, hanfu, cloudc, potion shapes, moonc, rabbitc, landerc, roverc in mythkit.js; also oldman (stoop, grey), cicada, bed, doors, present. histkit.js now has baboon, loco, levers, sigpost, trolley, beerb, moonland, batfolk, bison, goat1, beaver, bigtel, npaper, fire. `bash pub.sh SCRATCH live_library.json` builds the new library.json and prints what changed; `bash save.sh ids...` copies sources back here and updates status.json. A sound name that does not exist stops the whole render: use only names in F_ in kit/autosnd.py. Library copies are slow while something is rendering, so let them run in the background.
