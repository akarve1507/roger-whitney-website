set -e
cp /tmp/dx/{site.js,world.js,index.html,data.js} /home/claude/one/; cp /tmp/dx/list.json /home/claude/one/files/; cd /tmp; python3 big_patch.py; python3 reader_patch.py; python3 calm_patch.py; python3 pro_patch.py; node --check /home/claude/one/site.js
python3 /tmp/drop_patch.py /home/claude/one/
python3 /tmp/mkhome.py
