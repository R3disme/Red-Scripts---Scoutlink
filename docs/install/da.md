# ScoutLink Scripts - Hurtig installation

Find din klient, følg trinnene, og højreklik på et nick (eller skriv /sl), når du er inde i en kanal.

[Sådan bruger du ScoutLink](../guide/da.md) · [Norsk](no.md) · [Svenska](sv.md) · [English](en.md)

<a id="support"></a>

## Supportniveau

| Klient | Niveau | Kører på |
|---|---|---|
| [Woggle](#woggle) | 💎 Diamant | Windows, Linux |
| [mIRC](#mirc) | 🥇 Guld | Windows |
| [ZoiteChat / HexChat](#zoitechat-hexchat) | 🥇 Guld | Windows, Linux |
| [HexDroid](#hexdroid) | 🥈 Sølv | Android |
| [WeeChat](#weechat) | 🥈 Sølv | Linux, macOS |
| [irssi](#irssi) | 🥈 Sølv | Linux, macOS |
| [Halloy](#halloy) | 🥉 Bronze | Windows, Linux, macOS |

- 💎 **Diamant**: Alt i Guld, og ScoutLink er bygget ind i selve klienten - flag på beskeder der bryder reglerne, besked på mobilen (ntfy) og skift til ChanServ for alt. Privat testversion.
- 🥇 **Guld**: Højreklikmenu, alle kommandoer, ban før kick, autosvar, og scriptet opdaterer sig selv.
- 🥈 **Sølv**: Alle kommandoer, ban før kick, autosvar og opdateringer, men ingen højreklikmenu.
- 🥉 **Bronze**: Advar, kick, forkert kanal, Start en snak og ChanServ som korte kommandoer. Ingen ban og intet autosvar, og du opdaterer selv.

<a id="woggle"></a>

## Woggle

💎 Diamant · Windows, Linux · Privat testversion

1. Installationsprogrammet kan også installere `Woggle`, en privat testversion baseret på Halloy. Den kræver GitHub CLI (`gh`) med adgang til det private arkiv. Uden adgang får du besked om, hvordan du beder om det. Programmet lægges i `~/.local/bin/woggle`, der oprettes et menupunkt, og samme server og kanaler sættes op i `~/.config/halloy/config.toml` med en `[scoutlink]`-sektion til dit sprog. Findes der ingen færdig release, bygges den med `cargo` (installer Rust fra https://rustup.rs), og det kan tage et stykke tid. På Windows henter installationsprogrammet kun den færdige release (`woggle-windows-x86_64.zip`) til `%LOCALAPPDATA%\Programs\halloy-scoutlink`, opretter en genvej i Start-menuen og bruger `%APPDATA%\halloy\config.toml`. Installer GitHub CLI fra https://cli.github.com og kør `gh auth login` først.
2. Dette er en privat testversion. Vil du prøve den, så send R3d en besked på IRC (ScoutLink, nick `R3d`) eller Discord (`akai_shi.`).

![Woggle](../guide/images/12-woggle.png)

<a id="mirc"></a>

## mIRC

🥇 Guld · Windows

1. Kopier linjen i [dist/mirc-install.txt](../../dist/mirc-install.txt) (den står også på downloadsiden).
2. Indsæt den i mIRC og tryk Enter. Vent til der står **ScoutLink OK**.
3. Vælg sprog under ScoutLink, Indstillinger. Du skal bruge mIRC 7.56 eller nyere.

![mIRC](../guide/images/10-mirc-line.png)

<a id="zoitechat-hexchat"></a>

## ZoiteChat / HexChat

🥇 Guld · Windows, Linux

1. Hent [ScoutLink-Setup-Windows.exe](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Windows.exe) eller [ScoutLink-Setup-Linux](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Linux) og kør det.
2. Sæt kryds ved din klient og tryk Installer. Programmet tjekker at Python-tilføjelsen er på plads.
3. Uden programmet: læg [scoutlink.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.py) i mappen `addons` og genstart klienten.

> 📷 *Skærmbillede fra ZoiteChat kommer.*

<a id="hexdroid"></a>

## HexDroid

🥈 Sølv · Android · Knappanel i stedet for højreklik. Siger til, når en ny version er ude.

1. Hent [scoutlink.hex](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.hex) på telefonen.
2. I HexDroid: menuen, **Scripts**, **Import file**, og vælg scoutlink.hex.
3. Skriv `/sl nick` i en kanal for at åbne panelet med knapper.

> 📷 *Skærmbillede fra HexDroid kommer.*

<a id="weechat"></a>

## WeeChat

🥈 Sølv · Linux, macOS

1. Kør ScoutLink-Setup-Linux, eller hent [scoutlink-weechat.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-weechat.py) og gem den som `~/.local/share/weechat/python/scoutlink.py`.
2. Lav et link i `python/autoload`, så starter den af sig selv: `ln -s ../scoutlink.py ~/.local/share/weechat/python/autoload/`
3. Skriv `/python load scoutlink.py`, og så `/sl lang da`.

> 📷 *Skærmbillede fra WeeChat kommer.*

<a id="irssi"></a>

## irssi

🥈 Sølv · Linux, macOS

1. Kør ScoutLink-Setup-Linux, eller hent [scoutlink.pl](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.pl) til `~/.irssi/scripts/`.
2. Lav et link i `autorun`, så starter den af sig selv: `ln -s ../scoutlink.pl ~/.irssi/scripts/autorun/`
3. Skriv `/script load scoutlink`, og så `/sl lang da`.

> 📷 *Skærmbillede fra irssi kommer.*

<a id="halloy"></a>

## Halloy

🥉 Bronze · Windows, Linux, macOS · Kommer med ScoutLink-temaet (lyst og mørkt).

1. Kør installationsprogrammet, eller indsæt indholdet af [scoutlink-halloy.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-halloy.toml) i Halloys `config.toml`.
2. Vil du have ScoutLink-farverne: læg [scoutlink-dark.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-dark.toml) og [scoutlink-light.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-light.toml) i `themes`, og skriv `theme = { light = "scoutlink-light", dark = "scoutlink-dark" }` øverst i `config.toml`.
3. Brug de korte kommandoer, for eksempel `/wcapsd Ola` eller `/kspame Ola`. Ban laver du i mIRC, ZoiteChat/HexChat, WeeChat eller irssi.
4. Installationsprogrammet tilføjer også serveren `chat.scoutlink.net` (port 6697, TLS) med #scandinavia og #help, uden adgangskode, og kan installere Halloy for dig, hvis du ikke har det.

![Halloy](../guide/images/11-halloy.png)
