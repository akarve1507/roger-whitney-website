set -e
cd /tmp; for f in a1.js a2.js mkhtml.py side_patch.py parts.txt; do cp bk9/$f $f; done; python3 fixa9.py; python3 fixb1.py; cp mix.js /home/claude/admin/
node /tmp/tidy_names.js /tmp/bk11/data.raw.js /home/claude/one/data.js /home/claude/admin/data.js
cd /home/claude/one && python3 /tmp/patch.py && node --check world.js && node --check site.js && bash /tmp/sync.sh && python3 /tmp/mkhtml.py && python3 /tmp/join.py && python3 /tmp/glidefix.py && python3 /tmp/extra_admin.py && python3 /tmp/cv_admin.py && python3 /tmp/kit_admin.py && python3 /tmp/more_admin.py && python3 /tmp/later_admin.py && python3 /tmp/connect_admin.py && node --check /home/claude/admin/admin.js && echo built
