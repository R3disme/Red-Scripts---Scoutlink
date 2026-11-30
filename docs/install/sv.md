# ScoutLink Scripts - Snabb installation

Hitta din klient, följ stegen och högerklicka på ett nick (eller skriv /sl) när du är inne i en kanal.

[Så använder du ScoutLink](../guide/sv.md) · [Norsk](no.md) · [Dansk](da.md) · [English](en.md)

<a id="support"></a>

## Stödnivå

| Klient | Nivå | Körs på |
|---|---|---|
| [Woggle](#woggle) | 💎 Diamant | Windows, Linux |
| [mIRC](#mirc) | 🥇 Guld | Windows |
| [ZoiteChat / HexChat](#zoitechat-hexchat) | 🥇 Guld | Windows, Linux |
| [HexDroid](#hexdroid) | 🥈 Silver | Android |
| [WeeChat](#weechat) | 🥈 Silver | Linux, macOS |
| [irssi](#irssi) | 🥈 Silver | Linux, macOS |
| [Halloy](#halloy) | 🥉 Brons | Windows, Linux, macOS |

- 💎 **Diamant**: Allt i Guld, och ScoutLink är inbyggt i själva klienten - flaggor på meddelanden som bryter mot reglerna, notiser i mobilen (ntfy) och byte till ChanServ för allt. Privat testversion.
- 🥇 **Guld**: Högerklicksmeny, alla kommandon, ban före kick, autosvar, och skriptet uppdaterar sig självt.
- 🥈 **Silver**: Alla kommandon, ban före kick, autosvar och uppdateringar, men ingen högerklicksmeny.
- 🥉 **Brons**: Varna, kick, fel kanal, Starta ett samtal och ChanServ som korta kommandon. Ingen ban och inget autosvar, och du uppdaterar själv.

<a id="woggle"></a>

## Woggle

💎 Diamant · Windows, Linux · Privat testversion

1. Installationsprogrammet kan också installera `Woggle`, en privat testversion baserad på Halloy. Den kräver GitHub CLI (`gh`) med åtkomst till det privata arkivet. Utan åtkomst får du ett meddelande om hur du ber om det. Programmet läggs i `~/.local/bin/woggle`, en menypost skapas, och samma server och kanaler ställs in i `~/.config/halloy/config.toml` med en `[scoutlink]`-sektion för ditt språk. Finns ingen färdig release byggs den med `cargo` (installera Rust från https://rustup.rs), och det kan ta en stund. På Windows hämtar installationsprogrammet bara den färdiga releasen (`woggle-windows-x86_64.zip`) till `%LOCALAPPDATA%\Programs\halloy-scoutlink`, lägger till en genväg i Startmenyn och använder `%APPDATA%\halloy\config.toml`. Installera GitHub CLI från https://cli.github.com och kör `gh auth login` först.
2. Det här är en privat testversion. Vill du prova den, skicka ett meddelande till R3d på IRC (ScoutLink, nick `R3d`) eller Discord (`akai_shi.`).

![Woggle](../guide/images/12-woggle.png)

<a id="mirc"></a>

## mIRC

🥇 Guld · Windows

1. Kopiera raden i [dist/mirc-install.txt](../../dist/mirc-install.txt) (den finns också på nedladdningssidan).
2. Klistra in den i mIRC och tryck Enter. Vänta tills det står **ScoutLink OK**.
3. Välj språk under ScoutLink, Inställningar. Du behöver mIRC 7.56 eller nyare.

![mIRC](../guide/images/10-mirc-line.png)

<a id="zoitechat-hexchat"></a>

## ZoiteChat / HexChat

🥇 Guld · Windows, Linux

1. Ladda ner [ScoutLink-Setup-Windows.exe](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Windows.exe) eller [ScoutLink-Setup-Linux](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/ScoutLink-Setup-Linux) och kör det.
2. Kryssa i din klient och tryck Installera. Programmet kontrollerar att Python-tillägget finns.
3. Utan programmet: lägg [scoutlink.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.py) i mappen `addons` och starta om klienten.

> 📷 *Skärmbild från ZoiteChat kommer.*

<a id="hexdroid"></a>

## HexDroid

🥈 Silver · Android · Knappanel i stället för högerklick. Säger till när en ny version finns.

1. Ladda ner [scoutlink.hex](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.hex) på telefonen.
2. I HexDroid: menyn, **Scripts**, **Import file**, och välj scoutlink.hex.
3. Skriv `/sl nick` i en kanal för att öppna panelen med knappar.

> 📷 *Skärmbild från HexDroid kommer.*

<a id="weechat"></a>

## WeeChat

🥈 Silver · Linux, macOS

1. Kör ScoutLink-Setup-Linux, eller ladda ner [scoutlink-weechat.py](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-weechat.py) och spara den som `~/.local/share/weechat/python/scoutlink.py`.
2. Gör en länk i `python/autoload`, så startar den av sig själv: `ln -s ../scoutlink.py ~/.local/share/weechat/python/autoload/`
3. Skriv `/python load scoutlink.py`, och sedan `/sl lang sv`.

> 📷 *Skärmbild från WeeChat kommer.*

<a id="irssi"></a>

## irssi

🥈 Silver · Linux, macOS

1. Kör ScoutLink-Setup-Linux, eller ladda ner [scoutlink.pl](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.pl) till `~/.irssi/scripts/`.
2. Gör en länk i `autorun`, så startar den av sig själv: `ln -s ../scoutlink.pl ~/.irssi/scripts/autorun/`
3. Skriv `/script load scoutlink`, och sedan `/sl lang sv`.

> 📷 *Skärmbild från irssi kommer.*

<a id="halloy"></a>

## Halloy

🥉 Brons · Windows, Linux, macOS · Kommer med ScoutLink-temat (ljust och mörkt).

1. Kör installationsprogrammet, eller klistra in innehållet i [scoutlink-halloy.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-halloy.toml) i Halloys `config.toml`.
2. Vill du ha ScoutLink-färgerna: lägg [scoutlink-dark.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-dark.toml) och [scoutlink-light.toml](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink-light.toml) i `themes`, och skriv `theme = { light = "scoutlink-light", dark = "scoutlink-dark" }` överst i `config.toml`.
3. Använd de korta kommandona, till exempel `/wcapss Ola` eller `/kspame Ola`. Ban gör du i mIRC, ZoiteChat/HexChat, WeeChat eller irssi.
4. Installationsprogrammet lägger också till servern `chat.scoutlink.net` (port 6697, TLS) med #scandinavia och #help, utan lösenord, och kan installera Halloy åt dig om du inte har det.

![Halloy](../guide/images/11-halloy.png)
