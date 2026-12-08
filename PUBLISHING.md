# Publishing the Grade 5 site to GoDaddy

**Automatic publishing (from the first launch on):** every merge into `main` builds, checks and publishes to the live site, the same as the Grade 8 site. The pre-publish gate blocks a broken build, and each run backs up what it replaces (artifact `publish-backup-and-log`, kept 90 days). To make it fully hands-off, untick Required reviewers on the `godaddy-production` environment; with it ticked, each run waits for one approval click. To pause auto-publishing, disable the workflow in the Actions tab.

**Only changed files are uploaded.** The server keeps a small `.g5-publish-state.json` (a fingerprint per file); each publish uploads just the files whose fingerprint changed, backs up only those, and a dry run lists them. The very first publish (or if that file is ever deleted) uploads everything once.

The manual steps below still work for dry runs and one-off publishes.

## The safe path
1. **Preview** (automatic): every merge into `main` updates https://fouroh3.github.io/mrpolsky-grade-five/ (noindex). This never touches GoDaddy.
2. **Dry run** (no approval needed, changes nothing): in GitHub, Actions > "Grade 5 - publish to GoDaddy" > Run workflow with mode `dry-run`. It does the production build, self-hosts the photos, runs the pre-publish checks and prints exactly what would be uploaded.
3. **Publish**: same workflow, mode `publish`, confirm text `PUBLISH GRADE 5`. It also waits for approval in the `godaddy-production` environment.

## One-time setup (Daniel)
- Repo Settings > Environments > New environment `godaddy-production`; add yourself as a required reviewer (the approval is asked on every run, including dry runs). The default branch is `main`; the workflow lives there and publishes it.
- Add these secrets to that environment: `G5_FTP_HOST`, `G5_FTP_USER`, `G5_FTP_PASS`, and `G5_FTP_DIR` if the site is not in the FTP root. Use an FTPS account limited to the gradefive site folder.
- Run a dry run first.

## What the production build does
- `python3 scripts/build.py --production --launch`: live Google Analytics (G-479K2VMMQ0) and AdSense tags, indexable pages, sitemap, `.htaccess` with the old-URL redirects, and the review-only home and subject hubs published too.
- `python3 tools/selfhost_photos.py`: downloads every Wikimedia photo into `assets/photos/` so the live site has no hotlinks.
- `python3 tools/prepublish_check.py`: stops the run if a page is noindex, has no analytics or ad tag, links to a missing page or image, hotlinks a photo, includes a private file, or links an old PDF that isn't a known file on the old server.
- `scripts/publish_ftps.py`: add-only upload. It backs up every live file it replaces (kept 90 days as the workflow artifact `publish-backup-and-log`), uploads `.htaccess` last, deletes only the 19 private files, and never touches any `ewExternalFiles/` folder.

## After publishing
Full checklist (Search Console sitemap, Google removal of private files, Pinterest, home-screen test): see [LAUNCH-EXTRAS.md](LAUNCH-EXTRAS.md).
1. `python3 tools/old_site/check_file_links.py --live https://gradefive.mrpolsky.com/` (every linked old PDF answers 200).
2. Spot-check the top old Google addresses redirect correctly (Regions hub, Cordillera, Interior Plains, the Hatchet question PDFs).
3. File the Google removal request for the private files (student names, class list, consent forms).
4. Search Console: submit `https://gradefive.mrpolsky.com/sitemap.xml`.

## Roll back
Download the `publish-backup-and-log` artifact; `backup/` holds every file that was replaced, in the same folder layout.
