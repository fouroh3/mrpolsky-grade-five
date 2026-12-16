# Image rulebook (Grade 5)

Daniel, Dec 16 2026: photos must never overpower or interrupt the content and flow, anywhere on the site. Judge every placement by eye. Exceptions are for clearly important images that deserve to be enlarged.

## Rule 0: every image has a job
Before adding an image, name its job. If it only decorates, do not add it. Use the table to pick the category, then follow that category's size and placement.

| Category | Job | Where | Size and placement |
|---|---|---|---|
| **Illustrating photo** (`photos` key) | Shows the real thing the nearby text explains | Learn It, beside the first plain-text idea(s) | Side column (290px max) next to the text, as tall as that text. Picture, then a one-line caption and the credit. The "Notice:" question goes in a slim line under the row. Never taller than the text beside it. Phones: stacks under the text as a 16:9 strip (200px max). |
| **Second photo** | A different angle on the same lesson | After Learn It, "See the real thing" | Compact card (760px max, picture about 240px wide beside its caption). Add one only if it shows something the first does not. Maximum 2 per lesson. |
| **Feature image** (`"big": true` on the photo) | A clearly important image that earns space: a primary source, a map, a diagram you must read, a famous artefact | Full-width card in "See the real thing" | Up to the 760px content width. Needs a reason: students must look closely, or detail is lost when small. Say why in the PR. |
| **Story or timeline photo** | Puts a face or place to a true story | Inside the true-story block, beside the timeline | Small figure beside the beats. One per story. |
| **Character portrait** | Who is speaking in a character chat | Chat header | Round, whole head centred. Real people: licensed Commons portraits. Fictional characters: Daniel's own images. Tap to enlarge. |
| **Diagram or visual** (`visual` / `viz`) | Explains an idea | Inside its idea | Full width of that idea. Drawn, labelled, honest about scope. |
| **Hero, card and share art** | Identity and navigation | Hubs, cards, social share | Hubs only. Never inside lesson text. |
| **Interactive graphics** | The thing students manipulate | Explore | Themed to the topic, no extra decoration. |

## Choosing the image
- Licence: Public domain, CC0, CC BY or CC BY-SA from Wikimedia Commons. Credit shown under every photo.
- At least 480px wide. Check the real content by eye before writing alt text.
- No identifiable children. Real people only as licensed portraits.
- Caption: one line, plain description plus a lesson link. Do not state facts you have not verified.
- One image per idea at most. Never two photos back to back. Space them out.
- Prefer images that show a concept: an object, a place, a process. Skip generic mood shots.

## Checks before a PR
- Look at the real page at desktop, iPad and phone widths. Photo beside its text, equal height, no sideways scroll.
- Save before and after screenshots to `/mnt/project-files/grade5/photo-size-check/`.
- Use the `photos` key and the shared builder only. Do not add per-page image CSS.
