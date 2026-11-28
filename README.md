# Red scripts - ScoutLink

ChanOp- og IRCop-script for ScoutLink Scandinavia, laget for **mIRC** (Windows), **ZoiteChat/HexChat** (Linux og Windows) og **HexDroid** (Android). Alt lages fra én kilde, så alle klienter får de samme meldingene på dansk, norsk, svensk og engelsk.

**Funksjoner:** [norsk](docs/guide/no.md#features) · [dansk](docs/guide/da.md#features) · [svensk](docs/guide/sv.md#features) · [engelsk](docs/guide/en.md#features)

## Installer

Last ned fra [siste release](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest):

| Plattform | Fil | Slik gjør du |
|---|---|---|
| mIRC (enklest) | ingen | Lim inn linjen under i mIRC og trykk Enter. Ingen program, ingen advarsel fra Windows. |
| Windows | `ScoutLink-Setup-Windows.exe` | For deg som vil ha veiviseren. Windows kan si «Windows beskyttet PC-en». Trykk **Mer info → Kjør likevel**. |
| Linux | `ScoutLink-Setup-Linux` | `chmod +x ScoutLink-Setup-Linux && ./ScoutLink-Setup-Linux` |
| Android | `scoutlink.hex` | I HexDroid: meny → **Scripts** → **Import file**. |

**mIRC-linjen** (krever mIRC 7.56 eller nyere). Den står også i hver release og i [`dist/mirc-install.txt`](dist/mirc-install.txt):

```
//if ($version < 7.56) { echo -a ScoutLink: mIRC 7.56+ | halt } | var %d = $mircdir $+ scripts | var %f = %d $+ \scoutlink.mrc | if (!$isdir(%d)) mkdir $qt(%d) | write -c $qt(%f) | noop $urlget(https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download/scoutlink.mrc,gf,%f,noop) | .timer 1 8 load -rs $qt(%f) $chr(124) echo -a ScoutLink OK - høyreklikk på et nick / right-click a nick | .timersl.upd 0 86400 sl.upd.check | echo -a ScoutLink: laster ned / downloading ...
```

Velg språk, IRCop og autosvar etterpå under **ScoutLink → Innstillinger**.

Installasjonsprogrammet finner klientene dine, sjekker oppsettet, spør om rolle og innstillinger, og viser til slutt en guide. Du kan også **øve uten å sende**. Kjør det igjen for å oppdatere, reparere eller avinstallere.

Scriptene i mIRC og ZoiteChat/HexChat ser selv etter oppdateringer én gang i døgnet og spør før de oppdaterer. Skriv `/sl update` for å sjekke med en gang. På mobil får du beskjed når en ny versjon er ute.

Guiden finnes på [norsk](docs/guide/no.md), [dansk](docs/guide/da.md), [svensk](docs/guide/sv.md) og [engelsk](docs/guide/en.md).

## Menyen

Høyreklikk på et nick og velg **ScoutLink**:

```
ScoutLink ›
  Advar ›          årsaker · Feil kanal › · Egen grunn...
  Kick ›           årsaker · Feil kanal › · Egen grunn...
  Ban 10 min ›     årsaker · Egen grunn... · Hele adressen ›
  Start en prat ›
  ChanServ ›       Op · Deop · Voice · Devoice
  IRCop ›          bare når IRCop er slått på
  Annet språk ›    alt det over på de andre språkene
  Innstillinger ›  Språk · IRCop-meny · Autosvar · Se etter oppdatering
```

Korte kommandoer: handling + årsak + språk, for eksempel `/wcapsn Ola` (advar, caps, norsk), `/kspame Ola` (kick, spam, engelsk), `/kbswears Ola` (ban, banning, svensk), `/kbhdated Ola` (ban hele adressen, dating, dansk). Egen grunn: `/won Ola tekst`, `/kon Ola tekst`, `/kbon Ola tekst`.

## Bidra

Alt du trenger å endre ligger i to filer:

- **`scripts.yaml`**: meldinger, årsaker, språk, menytekster, feil kanal, Start en prat, autosvar og IRCop-menyen.
- **`installer.yml`**: hvor repoet ligger, versjon, oppdateringer, installasjonsprogrammet og guiden.

Tekstene i selve installasjonsprogrammet ligger i `installer/texts.yml`. Alt i `dist/` og `docs/guide/*.md` lages automatisk. Ikke rediger de filene for hånd.

### Bygg lokalt

```sh
pip install -r requirements.txt
python tools/build.py
```

`python tools/build.py --check` sjekker at alt er gyldig og oppdatert uten å skrive noe. Byggingen stopper med en tydelig feilmelding hvis noe er galt, for eksempel et tegn som ikke virker i alle klienter (`| ; { } $ %`) eller et språk som mangler.

Vil du at dette skal skje automatisk hver gang du committer:

```sh
git config core.hooksPath .githooks
```

Bygger du lokalt før du pusher, har workeren ingenting å bygge. Den bare sjekker at alt stemmer, og er ferdig på noen sekunder. Skriv `[skip ci]` i commit-meldingen hvis du ikke vil at den skal kjøre i det hele tatt.

Vil du teste installasjonsprogrammet uten å bygge det: `python installer/setup.py`.

### Teste mot en lokal IRC-server

`tools/testircd.py` er en liten IRC-server uten avhengigheter. Den har #scandinavia og språkkanalene, noen brukere (Kari, Per, Ola, Nora, Sven) og en enkel ChanServ som forstår KICK, OP og VOICE. Du får op når du joiner, og alt klienten sender, skrives ut i terminalen.

```sh
python tools/testircd.py
```

Koble til `127.0.0.1` port `6667` i mIRC, høyreklikk på et nick og prøv menyen. Få brukerne til å snakke med `nc 127.0.0.1 6668` og for eksempel `say Ola #scandinavia HEI ALLE SAMMEN!!!`. Skriv `rejoin` for å hente tilbake alle som er kastet ut.

ZoiteChat/HexChat kobler til med TLS. Lag et sertifikat og start serveren med `--tls-port 6697` (se toppen av `tools/testircd.py`), og koble til med `/server -insecure 127.0.0.1 6697`.

### Utgivelser

Workeren i `.github/workflows/build.yml` kjører ved hver push til `main`:

1. Den validerer og bygger alle filene, og committer dem hvis de ikke var oppdatert.
2. Hvis `scripts.yaml`, `installer.yml`, `installer/`, `tools/` eller guidebildene er endret siden forrige release, øker den versjonen (`0.1.0` → `0.1.1`) og lager en ny release `vX.Y.Z` merket **Latest**.
3. Den bygger installasjonsprogrammet for Windows og Linux og legger alt ved releasen.

Vil du lage en større versjon, endrer du `version:` i `installer.yml` selv, for eksempel til `0.2.0`. Lenker som slutter på `/releases/latest/download/...` peker alltid på nyeste versjon. Gamle versjoner ligger igjen som `v0.1.0`, `v0.1.1` og så videre.

Flytter repoet, endrer du `repository:` i `installer.yml`. Neste release bruker da de nye lenkene.

> **Sikkerhet:** Alle som har scriptet installert, oppdaterer til det som blir publisert som nyeste release. Bare folk du stoler på bør kunne pushe til `main`. Andre bidrar via pull request.

### Hvor innstillingene lagres

| Klient | Script | Innstillinger |
|---|---|---|
| mIRC | `scripts\scoutlink.mrc` | `scripts\scoutlink.ini` |
| ZoiteChat/HexChat | `addons/scoutlink.py` | `scoutlink.json` |
| HexDroid | importert `scoutlink.hex` | linjene `%sl_lang`, `%sl_ircop` og `%sl_autoreply` øverst i scriptet |

Innstillingene ligger i egne filer, så de beholdes når scriptet oppdateres.

### Krav

- mIRC 7.56 eller nyere for automatiske oppdateringer.
- ZoiteChat/HexChat med Python-tillegget. På Arch: `sudo pacman -S --needed python-cffi`. Installasjonsprogrammet sjekker dette for deg.
