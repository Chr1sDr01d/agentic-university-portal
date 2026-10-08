# Version 2 deployment and recovery

This release adds an additive schema-v1-to-v2 migration. The migration retains all existing notes, files, checks, timestamps and account data. Lecture checkmarks have their own records: an existing weekly check remains labelled as a legacy weekly record and is not expanded into inferred lecture completions.

Before production replacement, stop the portal briefly, capture the whole persistent volume and source directory into a private server backup, and tag the previous image for rollback. Build and rehearse migration against a separate volume/copy first. Keep `.env`, the production named volume and other server services intact.

Start the v2 student portal, then run `docker compose exec -T portal python manage.py import-faculty`. This imports the inspected initial revision-0 faculty packet only. It refuses to overwrite existing authority and rejects non-initial records requiring reconciliation. Start `agent-api` only after import. The portal's curriculum snapshot and initial faculty curriculum were checked for exact equality.

The server database is now the faculty authority. Existing local faculty mirrors remain reference copies; use the agent API for state changes. The original initial packet is included in the source package. No existing portal study check is evidence of a grade or completed academic outcome.

## Backups

Both the full ZIP backup and credential-free Git export include lectures, progress, attempt explanations, feedback, proposals, faculty state and history, and all published material versions. Existing submission bytes remain hash-verified. Source backups now include tools and API documentation. V1 Git exports remain restorable; v2 exports restore to an empty destination. Existing private hourly backups use the extended exporter without changing their schedule.

The full ZIP format remains `portal-backup-v1` because its SQLite-plus-uploads container format is unchanged. The study JSON and Git records format advance to v2. A private faculty bundle may include assessment evidence and unreleased reports: only the Director API and owner backup/restore paths expose it. Student JSON exports exclude it and agent administration audit details.

Restore creates an independent data directory or volume. Full restore revokes all agent API credentials and regenerates session keys; Git restore contains no credentials and requires fresh owner setup. Never restore over the live database.

## Rollback

Stop both v2 services. Restore the pre-upgrade source and image together with the pre-upgrade data into a new volume; point the restored Compose file to that volume. Keep the v2 volume untouched for recovery of any newer records. Do not run v1 against a v2 database, delete the original volume, or discard records created after deployment. Verify a saved note, upload and checkmark before reopening access.
