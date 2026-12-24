#!/bin/bash
# Gets a fresh workspace ready for making reels. Run once: bash reels/setup.sh   (from inside the clone, branch town-kit)
set -e; REPO=$(cd "$(dirname "$0")/.." && pwd); mkdir -p /home/claude/reels/fonts/x/package/files /home/claude/reels/out /home/claude/lib/{v,p,site}
[ -e /home/claude/in-this-town ] || ln -s "$REPO" /home/claude/in-this-town
cp -r "$REPO"/reels/. /home/claude/reels/; mv /home/claude/reels/fonts/*.woff2 /home/claude/reels/fonts/x/package/files/; rm -f /home/claude/reels/fonts/x/package/files/*latin-ext*
[ -d "$REPO/one-in-a-hundred/node_modules/playwright-core" ] || (cd "$REPO/one-in-a-hundred" && npm i --no-save --silent playwright-core)
ln -sfn "$REPO/one-in-a-hundred/kit" /home/claude/reels/kit; ln -sfn "$REPO/one-in-a-hundred/node_modules" /home/claude/reels/node_modules
python3 -c "import sherpa_onnx,soundfile,scipy,cv2" 2>/dev/null || pip install -q sherpa-onnx soundfile scipy opencv-python-headless --break-system-packages
echo ready: work in /home/claude/reels
