# ScoutLink Scripts - Quick install

Find your client, follow the steps, and right-click a nick (or type /sl) once you are in a channel.

[How to use ScoutLink](../guide/en.md) · [Norsk](no.md) · [Dansk](da.md) · [Svenska](sv.md)

<a id="support"></a>

## Support level

| Client | Level | Runs on |
|---|---|---|
| [Woggle](#woggle) | 💎 Diamond | Windows, Linux |
| [mIRC](#mirc) | 🥇 Gold | Windows |
| [ZoiteChat / HexChat](#zoitechat-hexchat) | 🥇 Gold | Windows, Linux |
| [HexDroid](#hexdroid) | 🥈 Silver | Android |
| [WeeChat](#weechat) | 🥈 Silver | Linux, macOS |
| [irssi](#irssi) | 🥈 Silver | Linux, macOS |
| [Halloy](#halloy) | 🥉 Bronze | Windows, Linux, macOS |

- 💎 **Diamond**: Everything in Gold, with ScoutLink built into the client itself - flags on messages that break the rules, phone alerts (ntfy) and a switch to use ChanServ for everything. Private test version.
- 🥇 **Gold**: Right-click menu, every command, ban before kick, auto reply, and the script updates itself.
- 🥈 **Silver**: Every command, ban before kick, auto reply and updates, but no right-click menu.
- 🥉 **Bronze**: Warn, kick, wrong channel, Start a chat and ChanServ as short commands. No ban and no auto reply, and you update it yourself.

<a id="woggle"></a>

## Woggle

💎 Diamond · Windows, Linux · Private test version

1. The installer can also install `Woggle`, a private test build based on Halloy. It needs the GitHub CLI (`gh`) with access to the private repository; without it you get a message on how to ask for access. The binary goes to `~/.local/bin/woggle`, a menu entry is added, and the same server and channels are set up in `~/.config/halloy/config.toml` with a `[scoutlink]` section for your language. If there is no ready-made release it is built with `cargo` (install Rust from https://rustup.rs), which can take a while. On Windows the installer only downloads the ready-made release (`woggle-windows-x86_64.zip`) to `%LOCALAPPDATA%\Programs\halloy-scoutlink`, adds a Start Menu shortcut, and uses `%APPDATA%\halloy\config.toml`; install GitHub CLI from https://cli.github.com and run `gh auth login` first.
2. This is a private test version. If you want to try it, send R3d a message on IRC (ScoutLink, nick `R3d`) or Discord (`akai_shi.`).

![Woggle](../guide/images/12-woggle.png)

<a id="mirc"></a>

## mIRC

🥇 Gold · Windows

1. Copy the line in [dist/mirc-install.txt](../../dist/mirc-install.txt) (it is also on the download page).
2. Paste it into mIRC and press Enter. Wait until it says **ScoutLink OK**.
3. Pick your language under ScoutLink, Settings. You need mIRC 7.56 or newer.

![mIRC](../guide/images/10-mirc-line.png)

<a id="zoitechat-hexchat"></a>

## ZoiteChat / HexChat

🥇 Gold · Windows, Linux

1. Download [ScoutLink-Setup-Windows.exe](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Windows.exe) or [ScoutLink-Setup-Linux](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Linux) and run it.
2. Tick your client and press Install. The program checks that the Python plugin is there.
3. Without the program: put [scoutlink.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.py) in the `addons` folder and restart the client.

> 📷 *ZoiteChat screenshot coming.*

<a id="hexdroid"></a>

## HexDroid

🥈 Silver · Android · Button panel instead of right-click. Tells you when a new version is out.

1. Download [scoutlink.hex](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.hex) on your phone.
2. In HexDroid: the menu, **Scripts**, **Import file**, and choose scoutlink.hex.
3. Type `/sl nick` in a channel to open the panel with buttons.

> 📷 *HexDroid screenshot coming.*

<a id="weechat"></a>

## WeeChat

🥈 Silver · Linux, macOS

1. Run ScoutLink-Setup-Linux, or download [scoutlink-weechat.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-weechat.py) and save it as `~/.local/share/weechat/python/scoutlink.py`.
2. Make a link in `python/autoload` so it starts by itself: `ln -s ../scoutlink.py ~/.local/share/weechat/python/autoload/`
3. Type `/python load scoutlink.py`, then `/sl lang en`.

> 📷 *WeeChat screenshot coming.*

<a id="irssi"></a>

## irssi

🥈 Silver · Linux, macOS

1. Run ScoutLink-Setup-Linux, or download [scoutlink.pl](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.pl) to `~/.irssi/scripts/`.
2. Make a link in `autorun` so it starts by itself: `ln -s ../scoutlink.pl ~/.irssi/scripts/autorun/`
3. Type `/script load scoutlink`, then `/sl lang en`.

> 📷 *irssi screenshot coming.*

<a id="halloy"></a>

## Halloy

🥉 Bronze · Windows, Linux, macOS · Comes with the ScoutLink theme (light and dark).

1. Run the installer, or paste the contents of [scoutlink-halloy.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-halloy.toml) into Halloy's `config.toml`.
2. For the ScoutLink colours: put [scoutlink-dark.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-dark.toml) and [scoutlink-light.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-light.toml) in `themes`, and add `theme = { light = "scoutlink-light", dark = "scoutlink-dark" }` at the top of `config.toml`.
3. Use the short commands, for example `/wcapse Ola` or `/kspame Ola`. Bans are done in mIRC, ZoiteChat/HexChat, WeeChat or irssi.
4. The installer also adds the server `chat.scoutlink.net` (port 6697, TLS) with #english and #help, no password, and can install Halloy for you if you do not have it.

![Halloy](../guide/images/11-halloy.png)
