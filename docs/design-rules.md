# Design rulebook

Version 3. It applies to both websites unless a rule names one. A rule marked **gate** blocks release.

## 1. Purpose
1. Website 1 presents a senior scholar and teacher during his last months at SDSU. Website 2 presents the person after retirement.
2. Distinguished first, creative second. If a creative idea lowers his standing, it goes.
3. Each site has one central idea, drawn from his real work. Everything else supports it quietly.
4. The test for any element: would it still make sense on another professor's site? If yes, make it specific or remove it.

## 2. Audiences, website 1
All three matter equally. Each gets a clear route from the first screen.

| Audience | Comes for | Must reach within |
|---|---|---|
| Current students | Courses, office hours, advising, contact | 1 click |
| Academics | Papers, code, background | 1 click |
| People following his career | The story, course history, lecture archive | 1 click or a scroll |

5. Practical information is never hidden behind an effect, an animation or a game.
6. The site works for someone who knows nothing about computer science.

## 3. Facts (gate)
7. Every fact traces to a file in `data/`. A fact with no source is not published.
8. Unknown facts are requested from him. They are never guessed or filled with samples in a released page.
9. Counts state their scope, for example "98 courses listed since 1994".
10. Where sources disagree, he decides. The disagreement is recorded in `data/needed.md`.
11. Retirement wording, quotations, and stories about people need his written approval.

## 4. Voice
12. Third person, present tense for current roles, past tense for history.
13. Plain, exact sentences. Average under 20 words.
14. No praise words such as renowned, passionate, visionary or world-class. The record shows it.
15. No invented words, jokes or messages in his voice.
16. Technical terms get a short plain explanation at first use.
17. Buttons say what happens: "Open the syllabus", not "Learn more".
18. Sentence case everywhere. No all-capital labels.

## 5. Structure
19. Website 1 pages: Home, Teaching, Research, Lecture archive, Career, Contact and advising.
20. Navigation has at most six items, stays in one place and uses the same names as the page titles.
21. Every page has one main heading, a clear next step and a route home.
22. Addresses are short and permanent, for example `/teaching/cs-635`.
23. Old links from eli.sdsu.edu are listed so they can be redirected or preserved.

## 6. Typography
24. Two families at most: one for headings, one for text. Both support the mathematical signs we use.
25. Scale: 14, 17, 20, 25, 32, 44, 64, 96. No sizes between these except fluid headings.
26. Body text 17 to 20px, line height 1.5 to 1.65, lines of 45 to 75 characters.
27. Weight and size create hierarchy. Color alone never does.
28. Real quotation marks, dashes and minus signs. Tabular figures wherever numbers line up.
29. Headings are balanced so no line holds a single stray word.

## 7. Color
30. One background, one text color, one accent, two neutral tints. Nothing else without a reason in writing.
31. The accent marks actions and the current item only.
32. No gradients as decoration, no glass effects, no glowing edges.
33. Colors are named by role in the code: background, text, muted, line, accent.
34. Contrast (gate): 4.5:1 for text, 3:1 for large text, controls and meaningful lines.

## 8. Layout and space
35. Twelve columns on desktop, six on tablet, four on phone. Gutter 24px, 16px on phone.
36. Spacing steps: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128.
37. Content stops at 1280px wide. Reading text stops at 680px.
38. Space separates groups. Lines and boxes are used only when space is not enough.
39. No rows of identical cards. No table-style homepage.
40. The first screen has one focal point, and the name is readable within one second.

## 9. Images
41. Real photographs only: him, his classrooms, his campus, his papers and notes.
42. Portrait: natural light, plain setting, at least 2000px on the long side.
43. No stock photos, cartoons, mascots, icons as decoration, or AI images of real people.
44. Every photo records who took it and who gave permission.
45. Alternative text describes what matters in the picture. Decorative images have empty text.
46. SDSU logos and marks are used only with permission and within university rules.

## 10. Drawings and data
47. A drawing made from data uses the real data and says what one unit means.
48. Lines are labelled directly. No separate color key.
49. The same information is available as text for people who cannot see the drawing.

## 11. Motion
50. Motion has one of three jobs: show change, show connection, or answer an action.

| Use | Length | Movement |
|---|---|---|
| Hover, press, focus | 120 to 180 ms | Color or opacity |
| Change of content | 200 to 320 ms | Fade, up to 8px travel |
| Central drawing, once per visit | up to 1,600 ms | Line drawing |

51. Ease out when something arrives, ease in when it leaves. No bouncing.
52. The homepage film is the one place where scrolling moves a camera. The scroll bar stays under the visitor's control, and the menu is always visible. Elsewhere nothing loops, floats or follows the cursor.
53. Only position, scale, opacity and line drawing are animated.
54. All content is present before motion starts (gate).
55. With reduced motion switched on, everything appears in its final state (gate).

## 12. Interaction
56. Every control works by mouse, touch and keyboard (gate).
57. Touch targets are at least 44 by 44px.
58. Focus is always visible: a 3px outline with 3px offset.
59. Links look like links. The current page and current choice are marked by more than color.
60. Every list and form has designed empty, loading, error and success states.

## 13. Phones
61. Design the phone and desktop versions together, starting at 360px.
62. No sideways scrolling of the page, and nothing important available on hover only.
63. Checked on a real iPhone in Safari before release (gate).

## 14. Accessibility (gate)
64. WCAG 2.2 AA.
65. Correct heading order, landmarks, labels and language.
66. Works at 200% zoom and with VoiceOver.
67. Old PDFs are labelled with format and size.

## 15. Speed (gate)
68. Main content visible within 2.5 seconds on a mid-range phone with 4G.
69. First load under 500 KB without photos. The homepage film may use up to 1.2 MB and must show a still image first.
70. Images are sized for the screen and reserve their space, so nothing jumps.

## 16. Privacy and safety (gate)
71. Student names, grades, emails and submitted work are never published.
72. Course files are checked for access keys, private details and other people's copyrighted work.
73. The admin page needs a strong sign-in with a second step. No password is stored in the repository.
74. No advertising trackers. Visitor counting, if any, uses no cookies.

## 17. Admin page
75. Every task can be done on an iPhone in under a minute, without technical words.
76. Draft, preview, publish, undo. Deleting can be reversed for 30 days.
77. It cannot break the design: he edits content, and the rules handle the look.

## 18. Never
Emoji. Fake testimonials. Counters that spin up. Typewriter effects. Carousels that move by themselves. Pop-ups. Sound that starts by itself. Scroll hijacking. Fades on every section. Tracked capitals, except his name in the film title. Decorative numbering. A single colored word in a heading.

## 19. Review
78. The maker checks the work against this file first.
79. The independent reviewer sees only the brief, this file and the result.
80. Findings are graded: must fix, should fix, consider. No release with an open "must fix".
81. Anusha approves each stage. Professor Whitney approves before launch (gate).
