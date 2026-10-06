# One-time GitHub setup

The backup code and initial snapshots are prepared. No GitHub copy is confirmed yet.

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

## Return to this chat

Say when both repositories and keys are ready. If you chose different repository names, provide them. If the GitHub connector cannot see the new repositories, grant it access to these two repositories so their privacy can be verified before the first push.

The remaining work is to verify privacy and access, push both initial snapshots, confirm the remote commits and then enable hourly backups on the server. The hourly schedule is not enabled while setup is incomplete. Your existing portal remains operational.
