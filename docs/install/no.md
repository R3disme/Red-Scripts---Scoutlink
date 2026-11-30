# ScoutLink Scripts - Rask installasjon

Finn klienten din, følg stegene, og høyreklikk på et nick (eller skriv /sl) når du er inne i en kanal.

[Slik bruker du ScoutLink](../guide/no.md) · [Dansk](da.md) · [Svenska](sv.md) · [English](en.md)

<a id="support"></a>

## Støttenivå

| Klient | Nivå | Kjører på |
|---|---|---|
| [Woggle](#woggle) | 💎 Diamant | Windows, Linux |
| [mIRC](#mirc) | 🥇 Gull | Windows |
| [ZoiteChat / HexChat](#zoitechat-hexchat) | 🥇 Gull | Windows, Linux |
| [HexDroid](#hexdroid) | 🥈 Sølv | Android |
| [WeeChat](#weechat) | 🥈 Sølv | Linux, macOS |
| [irssi](#irssi) | 🥈 Sølv | Linux, macOS |
| [Halloy](#halloy) | 🥉 Bronse | Windows, Linux, macOS |

- 💎 **Diamant**: Alt i Gull, og ScoutLink er bygget inn i selve klienten - flagg på meldinger som bryter reglene, varsel på mobilen (ntfy) og bytte til ChanServ for alt. Privat testversjon.
- 🥇 **Gull**: Høyreklikkmeny, alle kommandoer, ban før kick, autosvar, og scriptet oppdaterer seg selv.
- 🥈 **Sølv**: Alle kommandoer, ban før kick, autosvar og oppdateringer, men ingen høyreklikkmeny.
- 🥉 **Bronse**: Advar, kick, feil kanal, Start en prat og ChanServ som korte kommandoer. Ingen ban og ingen autosvar, og du oppdaterer selv.

<a id="woggle"></a>

## Woggle

💎 Diamant · Windows, Linux · Privat testversjon

1. Installasjonsprogrammet kan også installere `Woggle`, en privat testversjon basert på Halloy. Den krever GitHub CLI (`gh`) med tilgang til det private arkivet. Uten tilgang får du beskjed om hvordan du ber om det. Programmet legges i `~/.local/bin/woggle`, det lages en menyoppføring, og samme server og kanaler settes opp i `~/.config/halloy/config.toml` med en `[scoutlink]`-seksjon for språket ditt. Finnes det ingen ferdig release, bygges den med `cargo` (installer Rust fra https://rustup.rs), og det kan ta en stund. På Windows laster installasjonsprogrammet bare ned den ferdige releasen (`woggle-windows-x86_64.zip`) til `%LOCALAPPDATA%\Programs\halloy-scoutlink`, legger til en snarvei i Start-menyen og bruker `%APPDATA%\halloy\config.toml`. Installer GitHub CLI fra https://cli.github.com og kjør `gh auth login` først.
2. Dette er en privat testversjon. Vil du prøve den, send R3d en melding på IRC (ScoutLink, nick `R3d`) eller Discord (`akai_shi.`).

![Woggle](../guide/images/12-woggle.png)

<a id="mirc"></a>

## mIRC

🥇 Gull · Windows

1. Kopier linjen i [dist/mirc-install.txt](../../dist/mirc-install.txt) (den står også på nedlastingssiden).
2. Lim den inn i mIRC og trykk Enter. Vent til det står **ScoutLink OK**.
3. Velg språk under ScoutLink, Innstillinger. Du trenger mIRC 7.56 eller nyere.

![mIRC](../guide/images/10-mirc-line.png)

<a id="zoitechat-hexchat"></a>

## ZoiteChat / HexChat

🥇 Gull · Windows, Linux

1. Last ned [ScoutLink-Setup-Windows.exe](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Windows.exe) eller [ScoutLink-Setup-Linux](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Linux) og kjør det.
2. Kryss av for klienten din og trykk Installer. Programmet sjekker at Python-tillegget er på plass.
3. Uten programmet: legg [scoutlink.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.py) i `addons`-mappen og start klienten på nytt.

> 📷 *Skjermbilde fra ZoiteChat kommer.*

<a id="hexdroid"></a>

## HexDroid

🥈 Sølv · Android · Knappepanel i stedet for høyreklikk. Gir beskjed når en ny versjon er ute.

1. Last ned [scoutlink.hex](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.hex) på telefonen.
2. I HexDroid: menyen, **Scripts**, **Import file**, og velg scoutlink.hex.
3. Skriv `/sl nick` i en kanal for å åpne panelet med knapper.

> 📷 *Skjermbilde fra HexDroid kommer.*

<a id="weechat"></a>

## WeeChat

🥈 Sølv · Linux, macOS

1. Kjør ScoutLink-Setup-Linux, eller last ned [scoutlink-weechat.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-weechat.py) og lagre den som `~/.local/share/weechat/python/scoutlink.py`.
2. Lag en lenke i `python/autoload`, så starter den av seg selv: `ln -s ../scoutlink.py ~/.local/share/weechat/python/autoload/`
3. Skriv `/python load scoutlink.py`, og så `/sl lang no`.

> 📷 *Skjermbilde fra WeeChat kommer.*

<a id="irssi"></a>

## irssi

🥈 Sølv · Linux, macOS

1. Kjør ScoutLink-Setup-Linux, eller last ned [scoutlink.pl](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.pl) til `~/.irssi/scripts/`.
2. Lag en lenke i `autorun`, så starter den av seg selv: `ln -s ../scoutlink.pl ~/.irssi/scripts/autorun/`
3. Skriv `/script load scoutlink`, og så `/sl lang no`.

> 📷 *Skjermbilde fra irssi kommer.*

<a id="halloy"></a>

## Halloy

🥉 Bronse · Windows, Linux, macOS · Kommer med ScoutLink-temaet (lyst og mørkt).

1. Kjør installasjonsprogrammet, eller lim innholdet i [scoutlink-halloy.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-halloy.toml) inn i Halloys `config.toml`.
2. Vil du ha ScoutLink-fargene: legg [scoutlink-dark.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-dark.toml) og [scoutlink-light.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-light.toml) i `themes`, og skriv `theme = { light = "scoutlink-light", dark = "scoutlink-dark" }` øverst i `config.toml`.
3. Bruk de korte kommandoene, for eksempel `/wcapsn Ola` eller `/kspame Ola`. Ban gjør du i mIRC, ZoiteChat/HexChat, WeeChat eller irssi.
4. Installasjonsprogrammet legger også inn serveren `chat.scoutlink.net` (port 6697, TLS) med #scandinavia og #help, uten passord, og kan installere Halloy for deg hvis du ikke har det.

![Halloy](../guide/images/11-halloy.png)
