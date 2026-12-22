# Waifugami Auto-Claim Bot

Watches Discord channels for Waifugami spawns and automatically claims the ones you want. It also posts a message in each channel so you don't have to be there!

---

## ⚠️ DISCLAIMER: READ BEFORE USING

- This script automates actions on a Discord account. **Automating a user account (a "selfbot") is against Discord's Terms of Service and can get your account banned.** It may also break the rules of the servers and bots you use it with.
- Anyone who uses this software does so **entirely at their own risk** and is solely responsible for how they use it.
- **Never share your token with anyone.** A leaked token gives full access to your account.

Read the [LICENSE](LICENSE) before using.

---

## Setup

1. Get the code from the repo:
   ```
   git clone https://github.com/PriscillaGlazer/Waifugami-Claimer.git
   cd Waifugami-Claimer
   ```
   No Git? Open the [repo page](https://github.com/PriscillaGlazer/Waifugami-Claimer), click **Code → Download ZIP** and unzip it.
2. Install the requirements:
   ```
   pip install -r requirements.txt
   ```
3. Open `config.py` and fill in your token and channel IDs (see the guide below).
4. Run it:
   ```
   python main.py
   ```

---

## Configuration guide (`config.py`)

Everything you need to change is in `config.py`. You never have to edit `main.py`.

### `TOKEN`

```python
TOKEN = "your-token-here"
```

The login token of the account the bot runs on. Put it between the quotes.

- Treat it like a password. **Anyone who has it controls the account.**
- Never post it in a server, a screenshot, or a public repo.
- If the bot says `Missing TOKEN`, this is still empty.

### `CHANNEL_WHITELIST`

```python
CHANNEL_WHITELIST = [
    123456789012345678,
    987654321098765432,
]
```

The channels the bot is allowed to work in. It **only** reads spawns and sends messages in these channels. Anywhere else, it does nothing.

To get a channel ID:

1. In Discord, go to **User Settings → Advanced** and turn on **Developer Mode**.
2. Right-click the channel and choose **Copy Channel ID**.
3. Paste it into the list. Use numbers only, no quotes, and separate several channels with commas.

If the list is empty, the bot logs in but does nothing.

### `MESSAGE_TEXT`

```python
MESSAGE_TEXT = "Shitload"
```

The text the bot posts in every whitelisted channel on each round. Change it to whatever you want.

### `MESSAGE_INTERVAL`

```python
MESSAGE_INTERVAL = 255
```

How many **seconds** pass between each round of messages. One round means one message in each whitelisted channel (with a 2.5 second pause between channels).

- `255` is about 4 minutes. It's set that way because the game bot is slow.

### `CLAIM_ALL`

```python
CLAIM_ALL = False
```

The master switch.

- `True`: the bot claims **everything** that spawns. All other claim settings are ignored.
- `False`: the bot only claims what `CLAIM_EVENTS` and `CLAIM` allow.

### `CLAIM_EVENTS`

```python
CLAIM_EVENTS = True
```

Controls event characters.

- `True`: **every event character is claimed**, even if its rarity is switched off in `CLAIM`.
- `False`: events get no special treatment. They're only claimed if their rarity is switched on in `CLAIM`, like any other spawn.

Sigma is **never** treated as an event. It always follows its own toggle in `CLAIM`.

### `CLAIM`

```python
CLAIM = {
    "Alpha":   False,
    "Beta":    False,
    "Gamma":   False,
    "Delta":   False,
    "Epsilon": True,
    "Zeta":    True,
    "Omega":   True,
    "Sigma":   True,
    "Bait":    True,
}
```

One switch per rarity. `True` means claim that rarity, `False` means skip it. In the default above, Epsilon, Zeta, Omega, Sigma and Bait get claimed and the rest don't.

### How the settings work together

For every spawn the bot checks, in this order:

1. Is `CLAIM_ALL` on? Claim it.
2. Otherwise, claim it if **either** of these is true:
   - `CLAIM_EVENTS` is on **and** the spawn is an event.
   - Its rarity is `True` in `CLAIM`.
3. If neither is true, skip it.

### Examples

| What you want | Settings |
|---|---|
| Claim everything | `CLAIM_ALL = True` |
| Only events, nothing else | `CLAIM_ALL = False`, `CLAIM_EVENTS = True`, every rarity in `CLAIM` set to `False` |
| Only Omega and Zeta | `CLAIM_ALL = False`, `CLAIM_EVENTS = False`, `Omega` and `Zeta` set to `True`, the rest `False` |
| All events plus every Omega | `CLAIM_ALL = False`, `CLAIM_EVENTS = True`, `Omega = True`, the rest `False` |
| Nothing at all | `CLAIM_ALL = False`, `CLAIM_EVENTS = False`, every rarity `False` |

### Common situations

| Situation | Result |
|---|---|
| `CLAIM_EVENTS = True`, a non-event Omega spawns, `Omega = True` | Claimed (the rarity toggle covers it). |
| `CLAIM_EVENTS = True`, an event Alpha spawns, `Alpha = False` | Claimed (it's an event). |
| `CLAIM_EVENTS = False`, an event Alpha spawns, `Alpha = True` | Claimed (the rarity toggle covers it, event or not). |
| `CLAIM_EVENTS = False`, an event Alpha spawns, `Alpha = False` | Skipped. |
| A Sigma spawns, `Sigma = False`, `CLAIM_EVENTS = True` | Skipped (Sigma is never an event). |

---

## Troubleshooting

| Problem | Likely cause |
|---|---|
| `Missing TOKEN` on start | `TOKEN` in `config.py` is empty. |
| Logs in but nothing happens | `CHANNEL_WHITELIST` is empty or has the wrong IDs. |
| `Channel ... not found` | The ID is wrong, or the account can't see that channel. |
| Never claims anything | Check that `CLAIM_ALL`, `CLAIM_EVENTS` and the `CLAIM` toggles are set the way you intended. |
| Spawns are skipped | The character may be missing from `characters.json`, so update your data files. |

---

## Need help?

If you are still struggling to set up, message **`priscillaglazer`** on Discord.