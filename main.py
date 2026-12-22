import asyncio
import json
import os
import re

import discord
from discord.ext import tasks

from config import (
    CHANNEL_WHITELIST,
    CLAIM,
    CLAIM_ALL,
    CLAIM_EVENTS,
    MESSAGE_INTERVAL,
    MESSAGE_TEXT,
    TOKEN,
)

CHARACTERS_FILE = "data/characters.json"
EVENTS_FILE = "data/events.json"

WAIFUGAMI_ID = 722418701852344391

THUMBNAIL_RARITIES = {
    "69bb14608ca16a4b": "Alpha",
    "98aae4a85a0df484": "Beta",
    "8b73cd336e3774b0": "Delta",
    "1330514da5566e55": "Gamma",
    "4c36c6e97f7a22e5": "Epsilon",
    "a9321b18df8f7556": "Zeta",
    "424c75feaa629697": "Omega",
    "2f5a061b4088f24b": "Sigma",
}

SERIAL_ID_PATTERN = re.compile(r"/catalog/(.*?)/([^/]+)/")
THUMBNAIL_PATTERN = re.compile(r"/([^/]+)\.png")
IMAGE_KEY_PATTERN = re.compile(r"/catalog/[^/]+/([^/]+)/images/(\d+)")


def load_characters():
    if not os.path.exists(CHARACTERS_FILE):
        return {}
    try:
        with open(CHARACTERS_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error loading {CHARACTERS_FILE}: {e}")
        return {}


def load_events():
    if not os.path.exists(EVENTS_FILE):
        return set()
    try:
        with open(EVENTS_FILE, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error loading {EVENTS_FILE}: {e}")
        return set()

    ids = set()

    def walk(node):
        if isinstance(node, dict):
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
        elif isinstance(node, str):
            match = IMAGE_KEY_PATTERN.search(node)
            if match:
                ids.add(match.groups())

    walk(data)
    return ids


characters_data = load_characters()
events = load_events()


def get_rarity(thumbnail_url):
    match = THUMBNAIL_PATTERN.search(thumbnail_url)
    if not match:
        return "Bait"
    return THUMBNAIL_RARITIES.get(match.group(1), "Bait")


def is_event(image_url, rarity):
    if rarity == "Sigma":
        return False
    match = IMAGE_KEY_PATTERN.search(image_url)
    return bool(match) and match.groups() in events


def should_process(message):
    return (
        message.author.id == WAIFUGAMI_ID
        and message.channel.id in CHANNEL_WHITELIST
    )


client = discord.Client(help_command=None)


@tasks.loop(seconds=MESSAGE_INTERVAL)
async def send_messages():
    for i, channel_id in enumerate(CHANNEL_WHITELIST):
        channel = client.get_channel(channel_id)
        if channel is None:
            print(f"Channel {channel_id} not found")
        else:
            try:
                await channel.send(MESSAGE_TEXT)
            except discord.HTTPException as e:
                print(f"Couldn't send in {channel_id}: {e}")

        if i < len(CHANNEL_WHITELIST) - 1:
            await asyncio.sleep(2.5)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    if not CHANNEL_WHITELIST:
        print("CHANNEL_WHITELIST is empty, so nothing will happen.")
    elif not send_messages.is_running():
        send_messages.start()


@client.event
async def on_message(message):
    if not should_process(message):
        return

    for embed in message.embeds:
        if "A waifu/husbando appeared!" not in (embed.description or ""):
            continue

        image_url = embed.image.url if embed.image else None
        thumbnail_url = embed.thumbnail.url if embed.thumbnail else None
        if not (image_url and thumbnail_url):
            continue

        match = SERIAL_ID_PATTERN.search(image_url)
        if not match:
            continue

        character = characters_data.get(match.group(2))
        if not character:
            continue

        rarity = get_rarity(thumbnail_url)
        event = is_event(image_url, rarity)

        if CLAIM_ALL:
            should_claim = True
        else:
            should_claim = (CLAIM_EVENTS and event) or CLAIM.get(rarity, False)

        if should_claim:
            name = character["character_name"]
            await message.channel.send(f".claim {name}")
            print(f"Claimed {name}! Event: {event} | Rarity: {rarity}")

# Russian Made.
def main():
    if not TOKEN:
        raise SystemExit("Missing TOKEN. Set it in config.py")
    client.run(TOKEN)


if __name__ == "__main__":
    main()
