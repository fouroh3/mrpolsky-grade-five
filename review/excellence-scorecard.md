# Excellence scorecard

Scored against EXCELLENCE.md on the review preview. ✓ met · ◐ partly · ✗ missing.
Last review: Dec 1 2026, 07:40 UTC (before the shared tools in PR #8 and each unit's round 2 landed).

| Unit | Parity (beats old page) | H1 Hero | H2 Centrepiece | H3 Picture cards | H5 Word wall | L1 Ideas + visuals | L2 Read-aloud | L4 Quick check | L5 Video jobs | L6 Interactive per lesson | L9 Feedback per choice | L11–13 Go further / grown-ups | 320px + dark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Place Value & Decimals | ✗ no audit | ◐ plain block art | ✗ (sent back) | ◐ small, busy | ✓ (PR #8) | ✓ | ✓ (PR #8) | ✗ | ✗ | ✓ | ◐ | ✗ | ✓ |
| Regions of Canada | ✗ no audit | ✓ real map | ✓ region explorer | ◐ chips, no pictures | ✓ (PR #8) | ✗ text only | ✓ (PR #8) | ✗ | ✗ | ✗ map only | ◐ | ✗ | ✓ |
| Matter & Particles | ✗ no audit | ✓ | ✓ Particle Lab | ✗ text rows | ✓ (PR #8) | ◐ 1 per lesson | ✓ (PR #8) | ✗ | ✗ | ✓ | ◐ | ✗ | ✓ |
| Hatchet | ◐ PR #7 | ✓ | ✓ Brian's lake | ✓ | ✓ (PR #8) | ✗ text only | ✓ (PR #8) | ◐ PR #7 | ◐ PR #7 | ✗ hub map only | ◐ PR #7 | ◐ PR #7 | ✓ |
| Story Writing | ✗ | ✓ | ✓ Story Spine | ✓ | ✓ (PR #8) | ◐ | ✓ (PR #8) | ✗ | ✗ | ◐ round 2 | ◐ | ✗ | ✓ |
| Ancient Civilizations | ✓ review/parity doc (not yet audited by me) | ✓ river-valley scene | ✓ world explorer | ✓ 12 picture cards | ✓ | ✓ 2 visuals/lesson | ✓ | ✓ all 12 | ✓ all 12 | ◐ 6 interactives for 12 lessons (modes) | ✓ feedback on all | ✓ all 12 | ◐ dark-mode source heading dim |

## New requirement (Daniel, Dec 1 2026)
Immersive, creative and text-light (EXCELLENCE.md section 1b). People are one option, not a rule: each lesson uses the experience that best fits its topic. Ancient Civilizations and Regions of Canada start at ✗.
| Grammar and Spelling | ◐ (2 PDFs kept; other old links to confirm) | ✓ | ✓ Fix-It Factory | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ (Playwright at 375 and 1366; dark mode via ?dark=1) |
| Ancient Civilizations | — not on preview yet | | | | | | | | | | | | |

## Fixes sent
- **Place Value**: real centrepiece on a dark stage (Place Value Studio), richer hero, larger picture cards, all round-2 fields, parity audit vs old math.html.
- **Regions**: round-2 fields, one hands-on interactive per region beyond the map, parity audit vs every old Regions page/PDF.
- **Matter**: picture cards for every lesson, 2+ visuals per lesson, tighter Particle Lab box, round-2 fields, parity audit (Mixtures, Acids & Bases, pH, Scientific Method, Study Guide must land somewhere).
- **Hatchet / Story Writing**: chapter questions become writing boxes saved on the device with "compare with a strong answer", Learn It visuals, one hands-on Explore per chapter lesson.
- **Ancient Civilizations**: hero scene + centrepiece, picture cards, round-2 fields, pronunciations for names.

## Targeted check, Dec 8 2026 (base at ee0cddb, PR #70)
Scope: home, 4 subject pages, every unit hub and the first lesson of each of the 24 units, at 375 and 1440 wide, plus one dark check of the home page. Automated: page errors, sideways scroll, broken images, HTTP status, and whether each first lesson has a big-picture opener. Visual: home in dark mode only. The table above is still the Dec 1 view; this check did not re-score each column.

- 24 of 24 hubs and first lessons: no page errors, no sideways scroll, no broken images at 375 or 1440, HTTP 200.
- Every first lesson has a big-picture opener.
- Not checked: lessons beyond the first in each unit, dark mode beyond the home page, 320px, video embeds playing, interactives, and the live-edit units' newest changes (six threads are still merging content).
- Open before launch: re-score the columns above per unit once the content threads finish; full-width Playwright sweep (all lessons, 320/375/768/1366/1920, light and dark).
