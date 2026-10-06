# Validation — 6 October 2026

## Completed locally

- Eight backend tests passed: authentication and access control, CSRF/origin checks, persistent checklists, revision conflicts, note history, immutable submission copies, file hashes, download behaviour, backup/restore, malicious archive paths, password/session invalidation and login throttling.
- Docker image built and ran on the Mac's ARM64 Docker engine with a non-root process, read-only application filesystem and a separate persistent volume.
- A real container replacement retained the exact notes, checklist records, submission metadata and uploaded file bytes.
- Browser testing passed in Chrome: first-time account setup, sign-in, progress updates, saved notes after reload, sixteen research weeks, library filtering, timetable filtering, submission upload and full-backup download.
- All six application sections were checked at a 390-pixel mobile viewport without page overflow. Desktop screenshots were reviewed.
- Browser test data and credentials are confined to the separate local QA volume and are not included in the deployment package.

## Content and scope

- All 48 canonical teaching weeks and the sixteen-week practicum are included.
- The complete dated timetable and 23 selected learning resources are included.
- Fifteen explicitly published material files include the Week 1 pack, three PowerPoints, their transcripts, calendar exports, full study plan and resource guide.
- Existing faculty state and assessment ledgers remain unchanged. Portal checkmarks do not imply assessed mastery or formal progression.
- Source access limits and teaching-time refresh requirements are recorded in the resource guide.

## Remote deployment

Docker image built and started successfully on the Ubuntu x86-64 server at 192.168.0.30:8088. Live LAN health and setup-page checks are recorded in DEPLOYMENT.md. No production account has been created by the tests.

The original SVG logo and crest were rendered and visually inspected. Desktop and mobile study flows passed after branding was applied.

## Private GitHub backup preparation — 6 October 2026

Nine backend tests pass, including deterministic credential-free exports, note history, multiple submission attempts, checksums, safe restore into an empty directory and fresh account setup after restore. A read-only snapshot of the production data was restored successfully into an isolated temporary directory inside the running container. The live database was not modified. Original local Student Work files were copied to the server's separate records staging directory.

GitHub upload and hourly scheduling remain pending creation/access verification of the two private repositories and registration of their separate public deploy keys. Prepared snapshots on the server are not yet an off-device GitHub backup. See `backup/GitHub setup.md` and `backup/README.md`.
