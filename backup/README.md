# Separate private GitHub backups

## Contents

- `Chr1sDr01d/agentic-university-portal`: application code, Docker configuration template, tests, branding, curriculum snapshots, published teaching materials and these recovery tools.
- `Chr1sDr01d/agentic-university-study-records`: portal notes (Markdown), all note revisions, checklists, submission metadata and original files, audit history, plus a snapshot of the Mac's Student Work directory. `application-version.json` links each study snapshot to the code commit needed to restore it.

Neither backup includes the portal password hash, session key, setup code, SSH private keys or production `.env`. After recovery, create a new portal password. Configure the restored server's address from `.env.example`. GitHub keeps the study content as readable private files, not an encrypted archive; anyone given access to the study repository can read it.

## Server operation

`python3 /home/legion/agentic-university-portal/backup/run_backup.py`

The server job uses the SQLite backup API, captures committed records, verifies original upload hashes, and pushes ordinary commits. It never force-pushes. Unchanged records do not generate new commits. Failures preserve existing remote history and pending local commits for the next attempt. A failed GitHub push is NOT recorded as a successful backup.

Server state lives at `/home/legion/university-backups/`. Read `status.json` for the last confirmed success and latest error. Repository keys are separate and limited to their repository. The unauthenticated privacy check stops if a repository becomes public; keep both repositories private and do not rename them without updating and re-verifying configuration.

Use the line in `university-backup.crontab` in the existing `legion` user crontab; it runs seven minutes past each hour in the server timezone. No administrator password or persistent desktop login is needed.

The hourly schedule was enabled on 6 October 2026 after successful pushes to both verified private repositories and a restore test from fresh GitHub clones. At most approximately one hour of newly saved portal work is outside GitHub between successful runs. A network or GitHub failure increases that gap. Check status after outages; no email or push notifications are configured.

## Local files on the Mac

Run `python3 backup/sync_local_work.py` from the portal source directory after editing local Student Work files. It copies a fresh snapshot to the server over SSH for the next successful backup. It covers Student Work except the portal folder itself, common credential files and dependency/cache folders. It does not back up other Obsidian vaults or the separate Agentic University faculty repository. The original faculty repository remains a reference copy. From portal v2 onward, authoritative faculty state is in the portal database and is included in these study backups.

This Mac sync is manual. Portal notes/submissions saved in the web app are captured by the server job automatically once enabled. Unsaved browser edits are not saved data and cannot be backed up. A file only edited on the Mac after its last sync is not yet backed up remotely.

## Recover after losing the server and laptop

1. On a replacement computer, authenticate to GitHub and clone both private repositories. A GitHub account recovery method must also be available independently of those lost devices.
2. In the study repository, read `application-version.json`. Check out that commit in the code repository. To recover an earlier point in time, first check out the desired study-records commit, then its matching code commit.
3. On a Python environment with the code repository's `requirements.txt` installed, run:

   `python app/git_backup.py restore --source /absolute/path/to/study-repo/portal --target /absolute/path/to/empty-restored-data`

   This verifies backup checksums and restores notes, note history, checklists, every submission attempt, original uploaded files and audit history. It refuses to overwrite an existing data directory. It does not execute uploaded code.
4. Build the portal image and copy the contents of `empty-restored-data` into a NEW Docker volume mounted at `/data`. Set ownership to `10001:10001`. Set `PORTAL_VOLUME` to that new volume in `.env` and start Compose. Keep any old volume until recovery is verified.
5. Read the newly generated setup code with `docker compose exec portal python manage.py setup-code`, open the portal and choose a new password. Check several notes and download original submissions before retiring old copies.
6. Copy `local-student-work/` back to your Mac's Student Work folder as needed. This is a separate snapshot and is not imported into the portal database. Do not copy `snapshot-manifest.json` as a student document.
7. Generate new repository deploy keys on the replacement server, revoke the lost server's keys and re-enable backups after a successful test.

Git history is the retention policy: earlier snapshots remain in commits. Do not squash, force-push or delete these repositories if you want that history. This is an off-device recovery copy, not immutable storage: repository deletion or compromise can remove it. A periodic additional backup to another provider or offline drive protects against that separate failure.

Original submission files are stored individually; backup stops on files at or above 95 MiB, below GitHub's 100 MiB limit. The portal currently limits a submission request to 32 MiB. For future large datasets or model weights, arrange separate object storage or Git LFS before including them. See [GitHub file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) and [deploy keys](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/managing-deploy-keys).

## Version 2 records

Backups also contain lecture progress, quiz attempts, lecture feedback, faculty decisions, frozen assessment packets and published material revisions. Agent credentials are excluded. Reprovision role credentials after Git recovery.
