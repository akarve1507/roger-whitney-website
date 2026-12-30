# Working on this website

This is the website of Roger Whitney, Computer Science, San Diego State University. It is a static website: HTML, CSS and plain JavaScript, with no framework. GitHub Pages serves the files at the top of this project.

## The one rule

Edit the files in `source/`. The files with the same names at the top are built from them, and the next build replaces any change made there.

```
npm install          first time only
npm run build        builds the website from source/
npm start            opens it at http://localhost:8000
npm run check        opens every page at three sizes and reports problems
```

Build and check before every commit. Commit the built files too, because GitHub Pages serves them as they are.

## Where things are

| Place | What it holds |
| --- | --- |
| `source/site/index.html` | The page and all its styles |
| `source/site/site.js` | Home, Courses, Library, Schedule, search and the reader |
| `source/site/world.js` | The sky, water, light and portrait, drawn with three.js |
| `source/site/kit.js`, `page.js`, `page.html` | Pages made of blocks, added in the admin |
| `source/site/live.js`, `mix.js`, `rule.js`, `fonts.js` | Saved choices, changing looks, small rules, font list |
| `source/admin/` | The admin |
| `data.js` | The list of courses and files. Edit it directly |
| `files/c/` | Lectures and assignments |
| `files/list.json`, `files/z/` | The Library's files and downloads |
| `files/spring.json`, `files/fall.json` | The class schedules |
| `text-*.js`, `index-data.js` | The words inside every lecture, for search |
| `sky/`, `*.jpg`, `*.woff2` | Pictures and fonts |

## Common changes

**Words, email, office or the current class.** They are in `source/site/index.html` and `source/site/site.js`. Search for the words you see on the screen. The same words are also in `source/admin/admin.js`, where the admin keeps its starting values; change both.

**Add a lecture.** The course must be in `COURSES` first.

```
pip install pypdf
python3 tools/add_lecture.py "Spring 2027" "CS 668" "Introduction" intro.pdf
```

Use `--assignment`, `--syllabus` or `--other` for the other kinds. A new file appears in its course at once. The words inside it are not in the search until the search files are made again.

**Add a course.** Add a row at the end of `COURSES` in `data.js`: year, `"s"` for spring or `"f"` for fall, course code, name, group number, and a link or `""`. Copy the group number from an earlier class with the same name. Never move or delete a row, because every file points to its course by position.

**`DOCS` in `data.js`.** Each row is: file path, title, course position, kind, and type.
- Kind: 0 lecture, 1 syllabus, 2 assignment, 3 other page, 4 code or data.
- Type: `p` PDF, `h` web page, `z` download, `t` text.
- Add rows only at the end, because the search files count on the order.

**PDFs.** `files/c/map.json` gives, for each path, the PDF number, the first page (from 0) and the number of pages. The PDF is `files/c/<course position>-<number>.pdf`.

## The admin

`npm run build:admin` adds the admin at `#admin`. It keeps its data in a database, through `db.doc(path).get()` and `.set()`, `db.collection(path)` and `assets.upload()`. Search `source/admin/admin.js` and `source/site/site.js` for `window.claude` to find where that database is connected.

GitHub Pages has no database, so the admin can't save there until one is connected. Until then, use `npm run build`, which leaves the admin out.

Never put a password, secret key or service key in this project. Everyone can read it.

## How it should look and feel

- Calm, professional and easy to read, with large text and large buttons.
- Everything must work with a mouse, a touchpad, a finger and the keyboard.
- The portrait is his own photo. Do not redraw, flip or change his face.
- Keep each main page inside one screen. Long lists have Up and Down buttons.
- Use the same words everywhere: Lectures, Assignments, Syllabus, Library, Schedule.
- Check at 390, 1440 and 1920 pixels wide or more.

## Search engines, AI assistants and link previews

`source/website.json` holds the facts: address, title, description, position, email and subjects. The build uses it and `data.js` to make these files. Never edit them by hand.

- `robots.txt` and `sitemap.xml`: tell search engines what they may read
- `llms.txt` and `llms-full.txt`: a plain summary and a list of every lecture, for AI assistants
- `404.html`: the page for a wrong address
- The title, description, preview picture and facts at the top of `index.html`

**When the website moves,** set `"address"` to the new address, starting with `https://` and ending with `/`, then build. Without an address, the build leaves out the sitemap and the main link.

**When the professor wants people to find it,** set `"findable"` to `true`, then build. Until then, the website asks search engines to stay away.

`share.jpg` is the picture shown when someone sends the link. `icon-32.png` and `icon-180.png` are the tab and phone icons.

## What is left out

Lectures about student work and solutions were left out on purpose. They show as "Assignment solution" in `data.js` and are hidden on the website. Do not add them back.
