#!/bin/zsh
cd ~/Desktop/animation/demo/ep0
EP=ep05 /opt/homebrew/bin/blender -b -P build_ep.py -- scale 0.6 > log_ep05.txt 2>&1 \
&& ../.venv/bin/python mux_ep.py ep05 >> log_ep05.txt 2>&1 \
&& (cd ~/Desktop/animation/java-course/production && ../../demo/.venv/bin/python assemble.py ep05 >> ~/Desktop/animation/demo/ep0/log_ep05.txt 2>&1 && cp out/ep05.mp4 ~/Desktop/animation/videos_made_by_claude/ && echo "ep05 done" >> ~/Desktop/animation/demo/ep0/progress.txt)
