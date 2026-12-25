cd /home/claude/life
python3 room.py room r/room.png 1920 1080 56; python3 room.py room_night r/room_night.png 1920 1080 56
python3 room.py room_tall r/tall.png 1080 1920 40; python3 room.py room_tall_night r/tall_night.png 1080 1920 40
python3 room.py jars r/jars.png 1440 900 48; python3 room.py books r/books.png 1440 900 48
for w in lake peaks coast snow lake2 dusk shore; do python3 land.py $w r/$w.png 1440 900 32; done
echo done > r/done
