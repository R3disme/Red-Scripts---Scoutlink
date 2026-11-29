# Bidra

Alt du trenger å endre ligger i to filer:

- **`scripts.yaml`**: meldinger, årsaker, språk, menytekster, beskjeder, feil kanal, Start en prat, autosvar og IRCop-menyen.
- **`installer.yml`**: hvor repoet ligger, versjon, oppdateringer, installasjonsprogrammet, funksjonslisten, støttenivåene, hurtigguiden og guiden.

Tekstene i selve installasjonsprogrammet ligger i `installer/texts.yml`, og Halloy-temaene i `extras/halloy/themes/`. Alt i `dist/`, `docs/guide/*.md`, `docs/install/*.md` og `docs/GUIDE.md` lages automatisk. Ikke rediger de filene for hånd.

Bilder i guiden skal være ekte skjermbilder. Har du ikke et ennå, bruk `placeholder:` i stedet for `image:`.

## Bygg og test

```sh
pip install -r requirements.txt
python tools/build.py
python tools/test_clients.py
```

`python tools/build.py --check` sjekker at alt er gyldig og oppdatert uten å skrive noe. Byggingen stopper med en tydelig feilmelding hvis noe er galt, for eksempel et tegn som ikke virker i alle klienter (`| ; { } $ %`) eller et språk som mangler.

`tools/test_clients.py` laster de ferdige scriptene for ZoiteChat/HexChat og WeeChat i late-som-klienter og sjekker at kommandoene sender riktige linjer, også ban før kick. Den sjekker også Halloy-aliasene og at installasjonsprogrammet legger inn og fjerner WeeChat, irssi og Halloy riktig. Workeren kjører den på hver push og pull request.

Vil du at byggingen skal skje automatisk hver gang du committer:

```sh
git config core.hooksPath .githooks
```

Vil du teste installasjonsprogrammet uten å bygge det: `python installer/setup.py`.

## Teste mot en lokal IRC-server

`tools/testircd.py` er en liten IRC-server uten avhengigheter. Den har #scandinavia og språkkanalene, noen brukere (Kari, Per, Ola, Nora, Sven) og en enkel ChanServ som forstår KICK, OP og VOICE. Du får op når du joiner, og alt klienten sender, skrives ut i terminalen.

```sh
python tools/testircd.py
```

Koble til `127.0.0.1` port `6667`, høyreklikk på et nick eller bruk de korte kommandoene. Få brukerne til å snakke med `nc 127.0.0.1 6668` og for eksempel `say Ola #scandinavia HEI ALLE SAMMEN!!!`. Skriv `rejoin` for å hente tilbake alle som er kastet ut.

ZoiteChat/HexChat kobler til med TLS. Lag et sertifikat og start serveren med `--tls-port 6697` (se toppen av `tools/testircd.py`), og koble til med `/server -insecure 127.0.0.1 6697`.

## Utgivelser

Workeren i `.github/workflows/build.yml` kjører ved hver push til `main`:

1. Den validerer, bygger og tester alle filene, og committer dem hvis de ikke var oppdatert.
2. Hvis `scripts.yaml`, `installer.yml`, `installer/`, `tools/`, `extras/` eller guidebildene er endret siden forrige release, øker den versjonen (`0.1.0` → `0.1.1`) og lager en ny release `vX.Y.Z` merket **Latest**.
3. Den bygger installasjonsprogrammet for Windows og Linux og legger alt ved releasen.

Vil du lage en større versjon, endrer du `version:` i `installer.yml` selv, for eksempel til `0.2.0`. Lenker som slutter på `/releases/latest/download/...` peker alltid på nyeste versjon.

Flytter repoet, endrer du `repository:` i `installer.yml`. Neste release bruker da de nye lenkene.

> **Sikkerhet:** Alle som har scriptet installert, oppdaterer til det som blir publisert som nyeste release. Bare folk du stoler på bør kunne pushe til `main`. Andre bidrar via pull request.

## Hvor innstillingene lagres

| Klient | Script | Innstillinger |
|---|---|---|
| mIRC | `scripts\scoutlink.mrc` | `scripts\scoutlink.ini` |
| ZoiteChat/HexChat | `addons/scoutlink.py` | `scoutlink.json` |
| HexDroid | importert `scoutlink.hex` | linjene `%sl_lang`, `%sl_ircop` og `%sl_autoreply` øverst i scriptet |
| WeeChat | `python/scoutlink.py` | `plugins.var.python.scoutlink.*` (`/sl lang`, `/sl autoreply`) |
| irssi | `scripts/scoutlink.pl` | `scoutlink_lang` og `scoutlink_autoreply` (`/set`) |
| Halloy | aliaser i `config.toml` mellom `# >>> ScoutLink` og `# <<< ScoutLink` | ingen |

Innstillingene ligger utenfor selve scriptet, så de beholdes når scriptet oppdateres.

## Krav

- mIRC 7.56 eller nyere for automatiske oppdateringer.
- ZoiteChat/HexChat med Python-tillegget. På Arch: `sudo pacman -S --needed python-cffi`. Installasjonsprogrammet sjekker dette for deg.
- WeeChat med Python-tillegget. irssi med Perl, og `curl` eller `IO::Socket::SSL` for oppdateringer.
