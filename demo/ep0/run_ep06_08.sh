#!/bin/zsh
cd ~/Desktop/animation/demo/ep0
while ! grep -q "ep05 done" progress.txt; do sleep 20; done
for E in ep06 ep07 ep08; do
  EP=$E /opt/homebrew/bin/blender -b -P build_ep.py -- scale 0.6 > log_$E.txt 2>&1 \
  && ../.venv/bin/python mux_ep.py $E >> log_$E.txt 2>&1 \
  && (cd ~/Desktop/animation/java-course/production && ../../demo/.venv/bin/python assemble.py $E >> ~/Desktop/animation/demo/ep0/log_$E.txt 2>&1 && cp out/$E.mp4 ~/Desktop/animation/videos_made_by_claude/ && echo "$E done" >> ~/Desktop/animation/demo/ep0/progress.txt)
done
echo ALL_06_08_DONE >> progress.txt
