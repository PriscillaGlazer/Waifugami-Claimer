# Your bot token
TOKEN = "your-token-here"

# Channel IDs the bot works in. It only claims in these channels and posts MESSAGE_TEXT in each one on a timer. Empty = does nothing.
CHANNEL_WHITELIST = [
    # 123456789012345678,
    # 123456789012345678,

]

# Message posted in the whitelisted channel
MESSAGE_TEXT = "Shitload"

# Seconds between each round of messages, Keep it at 255 since shittygami is pretty slow
MESSAGE_INTERVAL = 255

# ---------- Auto-claim settings ----------

# True = claim everything that spawns (overrides everything below), False = claim only what is specified below
CLAIM_ALL = True

# True = also claim every event character, on top of the rarity toggles below. (works independently: events are claimed even if their rarity is off)
CLAIM_EVENTS = True

# Rarities: flip each one to True (claim) or False (skip)
CLAIM = {
    "Alpha":   False,
    "Beta":    False,
    "Gamma":   False,
    "Delta":   False,
    "Epsilon": False,
    "Zeta":    True,
    "Omega":   True,
    "Sigma":   True,
    "Bait":    True,
}
