# Home-server deployment

Deployed 6 October 2026.

- Address: http://192.168.0.30:8088 (home network)
- Host: Ubuntu Server, x86-64; SSH user `legion`
- Directory: `/home/legion/agentic-university-portal`
- Compose project: `agentic-university`
- Container: `agentic-university-portal-1`
- Image: `agentic-university-portal:1.0`
- Persistent volume: `agentic-university-data`, mounted at `/data`
- Restart policy: `unless-stopped`
- Process user: `10001:10001`

The live LAN health endpoint returned `ok`. The first-time setup page and SVG assets loaded successfully from the Mac in Chrome, without page errors. The production owner account is left for the learner to create. Private setup instructions are saved only in the local `First Sign-In.md`, excluded from Git and future Docker builds.

Eight backend tests, desktop/mobile browser workflows, an actual local container-replacement persistence check and a backup/restore round trip passed. All test notes and submissions were confined to a separate QA volume; they were not imported into the home-server portal. The application package retains only approved published teaching materials and course snapshots.

No router forwarding, public internet endpoint, external AI service or grading integration was configured. Private GitHub backups are now enabled hourly at seven minutes past each hour in the legion user crontab. Source and study data have separate private repositories. See `backup/README.md` for coverage, status checks, Mac file sync and tested recovery instructions. Course-state and assessment-ledger revisions remain unchanged.

For future sessions: use the existing deployment and volume. Rebuild with `docker compose up -d --build`; preserve `.env` and `agentic-university-data`. Do not recreate the project from scratch or remove the volume to update the UI.
