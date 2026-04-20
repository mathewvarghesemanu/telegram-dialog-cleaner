# Telegram Dialog Cleaner

Deletes empty Telegram dialogs caused by "X joined Telegram" notifications — contacts who joined but never messaged you.

## What it does

Scans all user dialogs. Flags any that are empty or contain only `MessageActionContactSignUp` service messages. Optionally deletes them.

## Requirements

- Python 3.12+
- Telegram API credentials ([get them here](https://my.telegram.org/apps))

## Setup

```bash
# Install dependencies
uv sync
# or
pip install telethon
```

Set environment variables:

```bash
export TG_API_ID=your_api_id
export TG_API_HASH=your_api_hash
```

## Usage

Dry run (safe, no changes):

```bash
python delete_joined_dialogs.py
```

Actually delete:

```bash
python delete_joined_dialogs.py --delete
```

First run opens a Telegram auth prompt. Session saved to `session.session`.

## How it works

1. Iterates all dialogs, skips bots, groups, channels, self
2. Fetches last 5 messages per user dialog
3. Flags dialog if empty or all messages are "joined Telegram" service messages
4. Prints candidates, then deletes if `--delete` passed

## Warning

Deletion is permanent and cannot be undone from this tool. Always dry-run first.
