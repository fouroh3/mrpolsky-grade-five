# Launch extras and what to do right after publishing

Everything below that can be automated is already in the build. This page is the human to-do list.

## Already built in (no action needed)
- **sitemap.xml and robots.txt**: the production build allows crawling and lists every page with a last-changed date. The private review build is noindex and `Disallow: /`.
- **Canonical URL** on every page (https://gradefive.mrpolsky.com/...).
- **Share cards**: every page has its own 1200x630 card showing that page's own hero picture and title in one shared layout (`og:image`, `twitter:card=summary_large_image`) in `site/assets/social/`.
- **Pinterest**: every subject, unit and lesson page also has a tall 2:3 (1000x1500) pin image (`pin:media`, Pinterest rich pins on) and a "Save to Pinterest" link in the footer.
- **Home-screen pinning**: web app manifest (name, icons incl. maskable, subject shortcuts), `apple-touch-icon`, `favicon.ico` and SVG favicon, theme colour.
- **Structured data**: WebSite, LearningResource (lessons), CollectionPage (hubs), BreadcrumbList, free-to-use and student audience.
- **Google Analytics** G-479K2VMMQ0, **AdSense** ca-pub-1733322131653865 and `ads.txt`, same as Grade 8; production only.
- **404 page** (`404.html`, noindex) wired up in `.htaccess`; private old files answer 404.
- **Pre-publish check** (`tools/prepublish_check.py`) now also fails the run if a share image, pin image, web-app icon or sitemap entry is missing.

When a lesson title or description changes, run `python3 scripts/build.py --production --launch`, then `python3 scripts/social_cards.py` (needs node and the playwright package; takes about 20 seconds), and commit the new cards.

## Right after the publish run finishes
1. Open https://gradefive.mrpolsky.com/ , /sitemap.xml , /robots.txt , /manifest.webmanifest and a made-up address (should show the 404 page).
2. **Google Search Console** (property `mrpolsky.com`, your personal Google account): Sitemaps > add `https://gradefive.mrpolsky.com/sitemap.xml` > Submit. Then URL Inspection on the home page, Regions of Canada hub, Cordillera, Interior Plains and Hatchet pages > Request indexing.
3. **Remove the private student files from Google** (do this the same day; the files must already be gone from the server so they answer 404):
   - Search Console > Removals > New request > Temporary removals > "Remove this URL only", one request per address below. Or use https://search.google.com/search-console/remove-outdated-content for each one.
   - Then search `site:gradefive.mrpolsky.com "Student Names"` and `site:gradefive.mrpolsky.com filetype:pdf` in a day or two to confirm they are gone. Temporary removals last about 6 months; the 404 makes it permanent once Google re-crawls.
- https://gradefive.mrpolsky.com/News/ewExternalFiles/Student%20Names.pdf
- https://gradefive.mrpolsky.com/News/ewExternalFiles/Room%2017%20Class%20List.pdf
- https://gradefive.mrpolsky.com/News/ewExternalFiles/HS%20Consent%202021.pdf
- https://gradefive.mrpolsky.com/News/ewExternalFiles/OnlineGuide_HowtoOrder_Final.pdf
- https://gradefive.mrpolsky.com/News/ewExternalFiles/Terry%20Fox%20Notice%202018.pdf
- https://gradefive.mrpolsky.com/News/ewExternalFiles/Wonder%20-%20Book.pdf
- https://gradefive.mrpolsky.com/News/ewExternalFiles/Tuck%20Everlasting.pdf
- https://gradefive.mrpolsky.com/News/ewExternalFiles/Book%20-%20Full%20Text.pdf
- https://gradefive.mrpolsky.com/News/Entries/2018/1/ewExternalFiles/Room%2017%20Class%20List.pdf
- https://gradefive.mrpolsky.com/News/Entries/2019/1/ewExternalFiles/Student%20Names.pdf
- https://gradefive.mrpolsky.com/News/Entries/2021/9/ewExternalFiles/HS%20Consent%202021.pdf
- https://gradefive.mrpolsky.com/News/Entries/2021/5/ewExternalFiles/HS%20Consent%202021.pdf
- https://gradefive.mrpolsky.com/News/Entries/2022/5/ewExternalFiles/HS%20Consent%202021.pdf
- https://gradefive.mrpolsky.com/News/Entries/2018/9/ewExternalFiles/Terry%20Fox%20Notice%202018.pdf
- https://gradefive.mrpolsky.com/News/Entries/2018/9/ewExternalFiles/OnlineGuide_HowtoOrder_Final.pdf
- https://gradefive.mrpolsky.com/News/Entries/2021/3/ewExternalFiles/Tuck%20Everlasting.pdf
- https://gradefive.mrpolsky.com/News/Entries/2022/5/ewExternalFiles/Tuck%20Everlasting.pdf
- https://gradefive.mrpolsky.com/News/Entries/2022/1/ewExternalFiles/Wonder%20-%20Book.pdf
- https://gradefive.mrpolsky.com/News/Entries/2022/4/ewExternalFiles/Book%20-%20Full%20Text.pdf
4. **Google Analytics**: Realtime report should show your own visit within a minute (property 254009687; check the data stream is `gradefive.mrpolsky.com`).
5. **AdSense**: Sites > confirm `gradefive.mrpolsky.com` is listed and "Ready". `ads.txt` should show "Authorized".
6. **Share and pin test**: paste a lesson link into https://developers.facebook.com/tools/debug/ and https://www.linkedin.com/post-inspector/ (card should show the blue/orange/teal/amber title card). For Pinterest, claim the site (Settings > Claimed accounts > website, add the meta tag or upload file they give you) and validate a lesson at https://developers.pinterest.com/tools/url-debugger/ to switch on rich pins.
7. **Home screen test**: on an iPad or phone, Share > Add to Home Screen (iOS) or Install app (Chrome on Android). The icon should say "Grade 5".
8. Optional: add the site to **Bing Webmaster Tools** (import from Search Console) and submit the same sitemap.

## Expect
Rankings come back over weeks, not days: Google re-crawls from the old addresses through the 301 redirects. Check Search Console > Page indexing after a week for any "Not found (404)" addresses that were popular on the old site, and tell me so I can add redirects.
