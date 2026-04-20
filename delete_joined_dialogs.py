# /// script
# dependencies = ["telethon"]
# ///
import asyncio
import argparse
import os

from telethon import TelegramClient
from telethon.tl.types import MessageService, MessageActionContactSignUp, User


async def main(dry_run: bool):
    api_id = int(os.environ["TG_API_ID"])
    api_hash = os.environ["TG_API_HASH"]

    client = TelegramClient("session", api_id, api_hash)
    await client.start()

    candidates = []
    async for dialog in client.iter_dialogs():
        entity = dialog.entity

        if not isinstance(entity, User) or entity.bot or entity.is_self:
            continue

        msgs = await client.get_messages(dialog, limit=5)

        if not msgs:
            candidates.append(dialog)
            continue

        all_join_service = all(
            isinstance(m, MessageService)
            and isinstance(m.action, MessageActionContactSignUp)
            for m in msgs
        )
        if all_join_service:
            candidates.append(dialog)

    print(f"Found {len(candidates)} empty 'joined Telegram' dialogs:\n")
    for d in candidates:
        print(f"  - {d.name} (id={d.id})")

    if dry_run:
        print("\nDRY RUN — no changes made. Pass --delete to remove these dialogs.")
        await client.disconnect()
        return

    print("\nDeleting...")
    for d in candidates:
        await client.delete_dialog(d.entity)
        print(f"  Deleted: {d.name}")

    print("\nDone.")
    await client.disconnect()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Delete empty Telegram dialogs caused by 'X joined Telegram' notifications."
    )
    parser.add_argument(
        "--delete",
        action="store_true",
        help="Actually delete dialogs (default is dry-run).",
    )
    args = parser.parse_args()

    asyncio.run(main(dry_run=not args.delete))
