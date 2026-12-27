<div align="center">

<img src="pixoohub/web/static/favicon.svg" width="88" height="88" alt="">

# Pixoo Hub

**Plugins for your Divoom Pixoo 64.**

Runs small plugins and decides which one gets the screen. When none has anything to show, the display turns off.

[![Release](https://img.shields.io/github/v/tag/Yezun-hikari/Pixoo64-Marketplace?label=release&color=e2542a)](https://github.com/Yezun-hikari/Pixoo64-Marketplace/releases)
[![Tests](https://github.com/Yezun-hikari/Pixoo64-Marketplace/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/Yezun-hikari/Pixoo64-Marketplace/actions/workflows/tests.yml)
[![Docker image](https://github.com/Yezun-hikari/Pixoo64-Marketplace/actions/workflows/docker-publish.yml/badge.svg?branch=main)](https://github.com/Yezun-hikari/Pixoo64-Marketplace/actions/workflows/docker-publish.yml)
[![License](https://img.shields.io/github/license/Yezun-hikari/Pixoo64-Marketplace?label=license&color=e2542a)](LICENSE)

[Plugins](#plugins) · [Installation](#installation) · [Usage](#usage) · [Write a plugin](docs/PLUGINS.md) · [Development](#development)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/hub-dark.png">
  <img src="docs/images/hub-light.png" width="820" alt="Web UI of Pixoo Hub with a live preview of the display and the list of installed plugins">
</picture>

</div>

## Features

- **Plugin catalog:** install and update plugins from GitHub repositories in the web UI
- **Screen arbitration:** priority or rotation when several plugins want the screen at once
- **Isolation:** each plugin runs in its own process, so a crash or hang can't take the hub down
- **Display control:** brightness, quiet hours, and either off or the Divoom clock when idle
- **Live preview:** see the display in the browser, even without a device
- **Docker image** for `linux/amd64` and `linux/arm64`, including 64-bit Raspberry Pi OS

The web UI is in German.

## Plugins

These are in the catalog from the start. Others can be added by URL.

| Plugin | Shows |
|---|---|
| [Spotify](https://github.com/Yezun-hikari/Spotify-Plugin) | Cover art of the current song. Stays dark when you play on your phone or tablet. |
| [Steam](https://github.com/Yezun-hikari/Steam-Plugin) | Pixel art from the Divoom gallery for the game you're playing |
| [AniWorld](https://github.com/Yezun-hikari/AniWorld-Plugin) | Progress of the running AniWorld Downloader job |

To build your own, see [Writing a plugin](docs/PLUGINS.md). A plugin needs little more than a `plugin.json` and a Python class.

## Installation

### Docker (recommended)

You need Docker with Compose.

**1. Download the Compose file**

```bash
mkdir pixoo-hub && cd pixoo-hub
curl -O https://raw.githubusercontent.com/Yezun-hikari/Pixoo64-Marketplace/main/docker-compose.yml
```

**2. Start the hub**

```bash
docker compose up -d
```

**3. Connect the Pixoo**

Open `http://<host>:8000` and enter the IP address of the Pixoo under *Gerät & Anzeige*. The Divoom app shows it under device information.

If the field is empty, the hub searches by itself: it asks Divoom's cloud for devices on your network, then scans the local /24 network. From Docker's default bridge network the scan can't see your LAN. Either enter the IP or use `network_mode: host`, as described in [`docker-compose.yml`](docker-compose.yml).

> [!WARNING]
> The web UI has no login, and plugins run as code with the hub's permissions. Keep the hub inside your home network and only install plugins you trust.

### Updating

```bash
docker compose pull && docker compose up -d
```

| Image tag | Content |
|---|---|
| `latest` | Newest release |
| Version, e.g. `2.0.1` | That release |
| `dev` | Current state of the `main` branch |

### Without Docker

Python 3.10 or later and git are required.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m pixoohub
```

<details>
<summary><b>Upgrading from 1.x</b></summary>

Version 2 changes the plugin interface. Plugins written for 1.x no longer run and are marked as incompatible in the catalog.

To keep your settings, copy your old `settings.json` to `data/settings.json` before the first start. The Pixoo IP, the display mode and the plugin credentials are taken over once. The old `plugins/` folder and `repositories.json` are no longer used; install the plugins again from the catalog.

</details>

## Usage

| Tab | What you do there |
|---|---|
| **Plugins** | Order the plugins; the topmost has the highest priority. Click one to change its settings, read its log, update or remove it. |
| **Katalog** | Install plugins, add the URL of a plugin repository, check for updates |
| **Gerät & Anzeige** | Device IP, brightness, priority or rotation, idle behaviour, quiet hours |

## Configuration

Everything about the display and the plugins is set in the web UI. A few basics are environment variables:

| Variable | Default | Meaning |
|---|---|---|
| `TZ` | `Europe/Berlin` in the Compose file | Time zone for quiet hours |
| `PIXOOHUB_PORT` | `8000` | HTTP port, also `--port` |
| `PIXOOHUB_HOST` | `0.0.0.0` | Address to listen on, also `--host` |
| `PIXOOHUB_DATA` | `/data` in Docker, otherwise `./data` | Data directory |

Settings, installed plugins and their data all live in the data directory, which the Compose file mounts as `./data`. Plugin credentials are stored there in plain text, so treat backups accordingly.

## Development

```bash
pip install -r requirements-dev.txt
python -m pytest
```

An emulator stands in for a real Pixoo. Start it, then set the device IP in the hub to `127.0.0.1:8090`. Every image sent to it is saved in `out/`.

```bash
python tests/fake_pixoo.py --port 8090 --dump out/
```

| Path | Content |
|---|---|
| `pixoohub/display.py` | Picks the plugin that gets the screen and sends its frames |
| `pixoohub/device.py` | Pixoo HTTP API and device discovery |
| `pixoohub/manager.py`, `host.py` | Installing, updating and running plugins |
| `pixoohub/sdk/` | SDK and process runner for plugins |
| `pixoohub/web/` | HTTP API and web UI |

How the hub and plugins talk to each other is described in [Writing a plugin](docs/PLUGINS.md#how-it-works). Please report bugs and ideas as an [issue](https://github.com/Yezun-hikari/Pixoo64-Marketplace/issues).

## License

[MIT](LICENSE)

Pixoo Hub is not affiliated with Divoom, Spotify or Valve. The screenshot shows demo data.
