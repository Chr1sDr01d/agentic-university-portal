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

Both private repositories now contain the initial snapshots. Dedicated-key SSH access succeeded while unauthenticated GitHub repository queries returned 404. Fresh clones matched the pushed commits, all portal/local-file hashes verified, and the cloned portal data restored successfully in an isolated Docker container. Hourly backups were enabled in the existing legion crontab; the cron service is active. See `backup/GitHub setup.md` and `backup/README.md`.

## Version 2 — 8 October 2026

- 17 automated tests pass locally on Python 3.14, covering existing behaviour plus lecture revisions, private quizzes, unlimited retries, feedback, API role isolation, token revocation, marking evidence, idempotent decisions, resubmission caps, solution-release order, future lecture/quiz publishing and both backup/restore formats.
- Chrome desktop/mobile interaction checks pass: lecture completion persists across reload, quiz feedback and explanations appear, lecture feedback saves, grades panel loads, and no JavaScript errors or horizontal mobile overflow occur.
- Server Docker image builds successfully. A separate migration rehearsal preserved every existing check, audit row and uploaded-file hash. Initial faculty curriculum exactly matches the existing portal's 48-week snapshot; initial faculty assessment/progress revisions are zero.
- New practice questions are derived from the three published Week 1 transcripts. Lecture 1 supports S1-W01-LO1/LO2; rational-agent questions support LO1; maths questions are prerequisite practice, not additional assessed outcomes. No active assessed solutions are included. No learner mastery or academic completion is inferred.

### Production verification

- Both production services are healthy: student portal on LAN port 8088, agent API on loopback port 8089.
- Six role credentials were provisioned and verified from the Mac through the SSH tunnel. Tutor access to Director-only state returns 403; no-token API access returns 401; the LAN student listener rejects API paths with 404.
- Existing owner account and personal checkmark are preserved. Faculty import is revision 0 with no assessments or grades. The current faculty folder is `Agentic University/` (the previous `/ai-msc` suffix is stale); its curriculum and empty ledgers were reconciled before import.
- Full and credential-free production backup copies were each restored into separate private directories. Every exported record matched, integrity checks passed, and restored copies had no active agent credentials.
- Rollback backup on the server: `/home/legion/university-backups/upgrade-20261008T210015Z/` (source and full data). Production recovery verification: `/home/legion/university-backups/portal-v2-verification/`.
- Manual final GitHub upload was blocked by automatic approval review pending repository privacy verification. No upload was performed by that rejected run. Existing hourly scheduling was not changed; its last observed confirmed success was 2026-10-08T21:07:01Z. Do not interpret that earlier success as confirmation of the final patch backup.
