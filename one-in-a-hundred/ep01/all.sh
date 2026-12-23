cd /home/claude/ep1; (for k in "0 900 p0.mp4" "900 1800 p1.mp4" "1800 2640 p2.mp4"; do node run.cjs render $k; done) > a.log 2>&1 & 
cd /home/claude/ep1; (for k in "2640 3500 p3.mp4" "3500 4400 p4.mp4" "4400 9999 p5.mp4"; do node run.cjs render $k; done) > b.log 2>&1 &
wait; echo done > finished
