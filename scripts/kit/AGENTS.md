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
| `source/site/cloud.js`, `supabase/setup.sql` | The connection to Supabase, and its security rules |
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

## The admin and Supabase

The professor signs in at `#admin` and changes the website himself. GitHub Pages can't store anything, so his changes are kept in Supabase.

- `supabase/setup.sql` makes the storage and the security rules. Paste it into the SQL Editor in Supabase, change the email in it, and run it. It is safe to run again.
- `source/website.json` holds `"storage"`: the project `"url"` and the publishable `"key"`. Fill in both, and `"address"`, then run `npm run build`. The build then adds the admin by itself. With no storage, the admin is left out.
- `source/site/cloud.js` connects the two: sign in, forgotten password, reading, saving and uploading.

How it is protected:
- Visitors can read one row only, `site/home`, which is what the live website shows. Drafts and history can be read only by editors.
- An editor is a signed-in person whose confirmed email is in the `editors` table. The rules are in the database, so hiding a button is never the protection.
- The publishable key is made to be public. The secret key, the `service_role` key and the database password must never be in this project. The build stops if it sees a secret key.
- Do not turn off row level security, and do not add a rule that lets visitors write.

`npm run build:admin` builds the admin without storage, to look at its design only.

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
