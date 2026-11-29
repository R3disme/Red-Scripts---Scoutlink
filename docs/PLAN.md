# Plan og testresultater

## Testet

Testet mot `tools/testircd.py` i ekte klienter: mIRC 7.86, HexChat 2.16 (samme Python-tillegg som ZoiteChat), WeeChat 4.10, irssi 1.4.5 og Halloy 2026.10.

| Hva | mIRC | HexChat | WeeChat | irssi | Halloy |
|---|---|---|---|---|---|
| Installasjon (linjen fra README, installasjonsprogram eller manuelt) | OK | OK | OK | OK | OK |
| Advar, kick, egen grunn, feil kanal, Start en prat | OK | OK | OK | OK | OK |
| Ban, ban hele adressen, ban før kick | OK | OK | OK | OK | finnes ikke |
| Ban når adressen er ukjent (USERHOST først) | OK | OK | OK | OK | - |
| ChanServ op/voice, `/rules`, `/regler` | OK | OK | OK | OK | OK |
| Autosvar på privatmelding | OK | OK | OK | OK | finnes ikke |
| `/sl update` mot ekte release | OK | OK | OK | OK | - |

`tools/test_clients.py` sjekker det samme automatisk ved hver push (30 sjekker).

## Gjort i denne runden

- **Installasjonslinjen i mIRC** venter ikke lenger fast 8 sekunder. Den laster scriptet når nedlastingen er ferdig, uansett hvor tregt nettet er.
- **Ban før kick i mIRC**: kjenner ikke mIRC adressen, spør scriptet serveren først og kicker når banet er satt. Egen grunn lagres i en variabel, så `|` og `$` aldri kjøres.
- **Beskjeder på alle språk** i ZoiteChat/HexChat og mIRC (ny `messages:` i `scripts.yaml`).
- **Innstillingsbildet** finnes på alle fire språk, og installasjonsprogrammet viser det som passer.
- **Nye klienter**: WeeChat og irssi (sølv), Halloy (bronse) med ScoutLink-tema. Installasjonsprogrammet finner og installerer dem.
- **Støttenivå** (gull, sølv, bronse) og **rask installasjon** på alle fire språk. README er bare lenker.
- **Plassholdere** i stedet for tegninger der det ikke finnes ekte skjermbilder ennå.
- **Automatisk test** i workeren.

## Neste steg

1. **Ekte skjermbilder** for HexDroid, ZoiteChat, WeeChat og irssi (plassholderne i guiden og hurtigguiden).
2. **Ban i Halloy**: Halloy kan bare sende én kommando per alias. Hvis ScoutLink bruker Anope, kan `ChanServ BAN #kanal +10m nick grunn` gjøre ban og kick i én kommando. Sjekk med `/msg ChanServ HELP BAN` på ScoutLink først.
3. **AdiIRC** bruker mIRC-script og kan trolig bruke `scoutlink.mrc` som det er. Ikke testet.
4. **Språk i WeeChat og irssi fra installasjonsprogrammet**: i dag velger du språk med `/sl lang`.
5. **Oppdatering i WeeChat og irssi** er testet til «du har nyeste versjon». Selve nedlastingen kan først testes når en release har `scoutlink-weechat.py` og `scoutlink.pl`.
