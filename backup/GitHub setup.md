# One-time GitHub setup

Completed 6 October 2026: both private repositories were verified, their first snapshots were pushed, fresh GitHub clones were checksum-verified, and portal recovery was tested. Hourly server backups are enabled. The instructions below are retained for future setup/reference.

## Create two empty private repositories

Use https://github.com/new under `Chr1sDr01d`:

1. `agentic-university-portal`
2. `agentic-university-study-records`

Choose **Private** for both. Leave README, licence and .gitignore unticked.

## Add the two public deploy keys

Open each repository's **Settings → Deploy keys → Add deploy key**. Tick **Allow write access**. A separate key is required for each repository.

### Application repository

Title: `University code backup`

```text
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAID3IxZ/GwvI35hNk1l0T+YQ1WJu3IK2YnKzPiWv4ey9B university-backup-code
```

### Study records repository

Title: `University study backup`

```text
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIGwVtwA4tNt3jFE2HXCaGUrN9MKXYFBMSvp092jIxZ3o university-backup-records
```

These are public keys, safe to paste into GitHub. Their private counterparts remain on the server. Do not send private keys or passwords in chat.

## Confirmed operation

Repositories:

- https://github.com/Chr1sDr01d/agentic-university-portal
- https://github.com/Chr1sDr01d/agentic-university-study-records

Each repository accepted its own deploy key and was inaccessible through the unauthenticated GitHub API (404). Fresh SSH clones matched the pushed commits. All portal and local Student Work snapshot checksums passed; the portal data restored successfully in an isolated Docker container.

An hourly job is installed in the existing `legion` user crontab at seven minutes past each hour. The cron service is active. Previous crontab entries were preserved in `/home/legion/university-backups/crontab-before-university.txt`. Latest success/error details are in `/home/legion/university-backups/status.json`.

Mac-only edits after the initial snapshot need `sync_local_work.py` before the server can include them. See the recovery and coverage guide in `README.md`.
