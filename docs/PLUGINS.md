# Writing a plugin

[Back to the README](../README.md)

A plugin is a git repository with these files:

```
plugin.json        metadata and settings form
plugin.py          the code
icon.png           square, 128×128 is plenty
requirements.txt   optional
```

## plugin.json

```json
{
  "id": "clock",
  "name": "Clock",
  "version": "1.0.0",
  "description": "A clock.",
  "author": "you",
  "entry": "plugin.py",
  "hub_api": 2,
  "settings": [
    { "type": "header", "label": "Look" },
    { "name": "color", "label": "Color", "type": "select", "options": ["red", "green"], "default": "red" },
    { "name": "seconds", "label": "Show seconds", "type": "switch", "default": false }
  ]
}
```

`id` must be lowercase (`a-z 0-9 - _`) and stay the same forever; it names the plugin's
directories and settings. `hub_api` must be `2`.

Settings field types: `header`, `note`, `text`, `password`, `textarea`, `number`
(`min`/`max`), `slider` (`min`/`max`/`step`), `switch`, `select` and `multiselect`
(`options`: strings or `{"value", "label"}`), and `action` — a button that calls
`on_action()` in the running plugin with the current form values. Every field can have
`info` (help text below it) and `placeholder`. `password` values are never sent back to the
browser.

## plugin.py

A minimal clock:

```python
import time
from pixoohub.sdk import Plugin, ActionResult


class Clock(Plugin):
    interval = 1.0                 # seconds between tick() calls

    def setup(self):
        # self.config: saved settings. Raise here if they're unusable;
        # the error is shown in the UI and the plugin isn't restarted.
        self.color = (255, 0, 0) if self.cfg("color") == "red" else (0, 255, 0)

    def tick(self):
        img = self.canvas()        # 64×64 black PIL image
        self.text(img, time.strftime("%H:%M"), (22, 29), self.color)
        self.show(img)             # claim the screen
        # self.release()           # ...or give it back when there's nothing to show
        # return 10                # optional: seconds until the next tick

    def on_action(self, name, values):
        return ActionResult("Done.")
```

## SDK reference

| Member | Purpose |
|---|---|
| `self.show(img_or_list, speed_ms=100)` | Claim the screen with a PIL image or an animation (max. 40 frames). Other sizes are scaled. Sending the same frame again costs nothing. |
| `self.release()` | Nothing to show. If no other plugin wants the screen, it turns off. |
| `self.status(text, level)` | One line shown in the UI. `level`: `info`, `warn`, `error`. |
| `self.config`, `self.cfg(key, default, cast)` | Saved settings. Changing them restarts the plugin. |
| `self.storage` | Small persistent key/value store (`get`, `set`, `delete`) for tokens, caches, … |
| `self.data_dir` | A private directory that survives updates. |
| `self.log` | A logger; output appears in the plugin's log in the UI. |
| `self.sleep(s)`, `self.stopping` | For long-running work inside `tick()`. |
| `self.text(img, text, xy, color)` | 3×5 pixel font, one LED per pixel. |

## Errors and restarts

An exception in `tick()` is logged, shown as status and retried with backoff. The process
is restarted if it dies. `on_action()` runs in a separate thread.

## Dependencies

Packages from `requirements.txt` are installed into the hub's data directory (those
the hub already ships — Pillow, requests, pycryptodome — are not installed again).

## Trying it out

Push the repository, add its `https://` URL under *Katalog* and install it. The plugin's status
and log are shown under *Plugins*. No Pixoo at hand? The [emulator](../README.md#development)
and the live preview in the web UI are enough.

## How it works

The hub starts every plugin as `python -m pixoohub.sdk.runner` and talks to it with
newline-delimited JSON over stdin/stdout (see `pixoohub/sdk/runner.py`). Plugins only ever
send frames to the hub; a single thread in the hub owns the device, picks the winning
plugin, limits the push rate and dedupes identical frames.
