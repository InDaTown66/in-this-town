# Mythology and strange history reels
Two Instagram accounts. Reels are 45 to 55 seconds. The user approved both looks on 24 December ("these are perfect"): keep them.

- **Mythology** (`medusa/`): moving Greek vase. Orange clay, black, dark red. Voice Godric `e3QeyTDAV2HFkT1D0JKL`, eleven_v4, low and slow.
- **Strange history** (`dance/`): medieval paper puppets, 12 moves a second. Voice Michael `QngvLQR8bsLR5bzoa6Vv`, eleven_v4, dry and amused.

How to make one: check the facts in proper sources first (say "some reports say" where they are disputed), write script.json, record, put the mp3 and transcript json in takes/, run ../kit/voice.py, draw shots.js (one shot every 2 to 3 seconds), run ../build.py, look at stills, run ../kit/render.sh, then ../kit/check_words.py. `kit` is a link to ../one-in-a-hundred/kit. Copy the drawing functions from medusa or dance. No sexual violence or gore on screen.

Files to post are on the videos branch in reels/. status.json holds captions, times and what is posted.

## Library and approval
The user's Episode library page (artifact slug fedc2388-396d-43d5-bddf-60d61b0d5966) holds every video of every account. On 24 December he asked to approve videos there. His clicks are documents in its database, collection `reviews`, id = video id (ep08, myth01, hist01): `{status:"yes"|"changes", note, rev, at}`. Only he can write there from the page. Claude must NEVER write, change or delete anything in `reviews`. A yes counts only if its `rev` equals the video's `rev` in library.json. "changes" means do not post.
To add a video: `bash reels/library_copy.sh in.mp4 out.mp4 <cover seconds> poster.jpg` (720p, about 10 MB). Upload the mp4 with upload_asset (it goes in the page's file storage, 1 GB in all; the page's own files are nearly full at 256 MB, so never add videos with publish_files). Publish p/<id>.jpg and the updated library.json with publish_files, mode patch, base_version from list_files. In library.json use the asset's url ("/_blob/...") as `video`. Fields: id, account (levi, myths, history), n, title, seconds, status (needs-yes, scheduled, posted), post_at (UK "YYYY-MM-DD HH:MM"), caption, video, poster, rev. After a post, set status to "posted" and post_at to the real time with edit_version on path library.json. If a video is remade, raise its `rev` by 1, so an old yes no longer counts. Always read the live library.json first with read_file. Never change index.html.
