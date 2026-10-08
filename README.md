# Agentic University — private study portal

A single-learner portal for the approved general-AI course. It contains all 48 teaching weeks, the full evening timetable, the 16-week practicum, Week 1 lectures and transcripts, and a curated resource library.

## What you can do

- Read the syllabus and access the published student packs, slides and transcripts.
- Check off study activities for each taught week and research week.
- Save per-week notes and course-wide notes; earlier saved note versions remain available.
- Filter the reading/video library and track which resources you have studied.
- Browse sessions, deadlines, projects and research milestones; download calendar files.
- Upload up to ten files per submission copy with an assistance declaration. Copies are immutable and numbered; each file receives a SHA-256 checksum.
- Download a full backup and a portable JSON study-record export.

The checklists are personal study records. A stored submission is not automatically sent to a marker, marked, or entered into the formal faculty ledger. Personal study records do not award grades. The separate role-scoped faculty API supports Director-controlled assessment activation and evidence-validated grades; see AGENT-API.md. It does not generate assessed answers. No AI chatbot or automatic model invocation is enabled; local agents can connect through the authenticated API over SSH. Its persistent memory consists of the records, notes, history and files you save.

## Start on your Ubuntu server

The prepared configuration is for `legion@192.168.0.30`, port **8088**. Existing services on 8080/8081/5001 are unaffected.

1. Copy this complete directory to `~/agentic-university-portal`.
2. Copy `.env.example` to `.env` and verify the server address.
3. Start the application:

```sh
docker compose up -d --build
docker compose exec portal python manage.py setup-code
```

4. Visit **http://192.168.0.30:8088** on your home network. Enter the one-time setup code and choose your own password (12+ characters). The setup code cannot create another owner once setup is complete.

No setup code or password is baked into the image. A missing `.env` binds to localhost only. For a local Mac test, leave `.env` absent and visit `http://127.0.0.1:8088`.

## Persistent storage and updates

The named Docker volume **agentic-university-data** is mounted at `/data` and contains:

- `portal.sqlite3`: checklists, notes, note history, account password hash, immutable submission metadata and audit history.
- `uploads/`: the uploaded files, stored under generated identifiers.
- `session.key`: the private signing key, retained across restarts.
- `setup.code`: first-owner setup token.

The database uses SQLite with WAL journalling and revision checks to prevent an older browser tab from overwriting a newer saved note. Gunicorn runs one worker with four threads so submission and backup operations share a consistent lock. Keep this worker count at one unless the locking design is changed.

Rebuilding or replacing the container retains the named volume. **Do not run `docker compose down -v` or remove this volume** unless intentionally deleting your records. Replacing the container is not the same as backing up the disk.

To update:

1. Download a full backup from **Student records** and store it on a different device.
2. Update the application files, keeping the existing `.env` and volume name.
3. Run `docker compose up -d --build`.
4. Confirm login, saved notes and a previously uploaded file still work.

Schema versions 1 and 2 are supported; version 1 migrates additively to version 2. See UPGRADE.md. A later schema change must ship an explicit migration and recovery procedure; the app refuses an unknown schema version rather than changing it silently.

## Backups and recovery

Use **Student records → Download full backup**. It captures a consistent SQLite snapshot, committed uploads and a checksum manifest. The portable JSON export is useful for inspection but does not include file bytes and is not a full restore archive. Keep backups private: they include personal work and the password hash. Backups do not include teaching materials; retain the application package as well.

Restore into a NEW volume, preserving the old one. Put the backup in a directory named `backups` inside the deployment folder, stop the portal, then run:

```sh
docker compose stop portal
docker volume create agentic-university-restored
docker run --rm --user 0 \
  -v agentic-university-restored:/restore \
  -v "$PWD/backups:/backups:ro" \
  agentic-university-portal:1.0 \
  python manage.py restore --archive /backups/YOUR-BACKUP.zip --target /restore
docker run --rm --user 0 \
  -v agentic-university-restored:/restore \
  agentic-university-portal:1.0 chown -R 10001:10001 /restore
```

Change `PORTAL_VOLUME` in `.env` to `agentic-university-restored`, then run `docker compose up -d`. Sign in using the existing password. Session-signing material is regenerated on the restored volume, so old browser sessions cannot access it. Restore checks paths and file hashes and requires an empty target; it never overwrites an existing working volume. Verify a note and file download after restoring before discarding any old backup or volume.

If you forget your password, use an interactive server terminal:

```sh
docker compose exec portal python manage.py reset-password
```

The new password is entered without echo. Existing sessions are invalidated.

## Publishing later weekly materials

Published teaching content is packaged in `app/materials/`; `app/seed/materials.json` lists each file's ID, title, filename and week ID. Add new student-facing packs/slides/transcripts there, update the index, then rebuild. IDs must remain stable and unique. Do not include instructor answer keys, private faculty state or credentials. Only explicitly listed materials are served.

The curriculum and schedule are versioned read-only snapshots in `app/seed/`. Replacing these snapshots does not replace personal records in `/data`. Refresh source material deliberately, preserving IDs; reconciling changed outcomes or assessment contracts remains a Programme Director action.

## Network and privacy

This release is configured for the private home network. Authentication, CSRF checks, request-size limits, login throttling, a non-root container, read-only application filesystem and forced-download submission files are included. Uploaded scripts, notebooks and archives are never executed or extracted by the web application. Pages use local assets; external resources open only when you follow their links.

Direct LAN access uses HTTP. For access beyond a trusted home network, use an HTTPS reverse proxy or a private VPN and review its configuration first. No router port forwarding, public DNS, external publishing or account integrations have been configured. `COOKIE_SECURE=true` is for HTTPS access; a proxy must preserve the original Host and compatible request scheme/origin handling. The current app does not trust forwarded headers automatically.

## Testing

The backend tests cover authentication, CSRF/origin checks, login throttling, revision conflicts, note history, file hashes, immutable upload copies, persistence across app restarts, backup/restore, traversal rejection and password-session invalidation.

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt pytest
pytest -q tests
```

Browser and container validation results are recorded in `VALIDATION.md` after testing. The application supports modern desktop and mobile browsers; Docker uses the official multi-architecture Python base image, with deployment verified on the available host.

## Lecture practice and faculty API

Individual lecture cards support completion, optional five-question practice quizzes with explanations and unlimited retries, and feedback. Practice has no effect on grades. Student records display released assessment feedback. See [agent API](AGENT-API.md) and [migration/recovery](UPGRADE.md).
