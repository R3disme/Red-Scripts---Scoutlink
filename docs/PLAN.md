# Plan og testresultater

## Testet

Testet med `tools/testircd.py`, mIRC 7.86 og HexChat 2.16 (samme Python-tillegg som ZoiteChat).

| Hva | mIRC | HexChat |
|---|---|---|
| Installasjonslinjen fra README (laster ned fra siste release og laster scriptet) | OK | - |
| Høyreklikkmenyen: Advar, Kick, Ban 10 min, Feil kanal, Start en prat, Innstillinger | OK | menyen finnes |
| Korte kommandoer (`/kspame`, `/kbswears`, `/kbhdated`, `/won`) | OK | OK |
| `/wcapsn` (advarsel) | OK fra menyen | OK |
| Ban 10 min setter `*!ident@host`, Hele adressen setter `*!*@host` | OK | OK |
| `/sl update` | OK | OK |

Funnet og rettet:

- mIRC spurte «Run initialization commands?» når scriptet ble lastet, med **Nei** som standardknapp. Oppdateringssjekken starter nå når du kobler til en server, så spørsmålet kommer ikke lenger.
- `/sl update` i mIRC skrev bare «0.0.1: OK». Nå står det «du har nyeste versjon» (eller feilmeldingen) på språket du har valgt, i både mIRC og ZoiteChat/HexChat.
- Guiden brukte tegnede illustrasjoner. Nå er det ekte skjermbilder fra mIRC, ett for hvert tema.

## Neste steg

1. **Installasjonslinjen venter fast 8 sekunder** før den laster scriptet. På treg nett (leir, skole) kan filen være tom når den lastes. Bedre: sjekk hvert halve sekund i opptil 30 sekunder om `$urlget(id).state` er `ok`, og last først da. Linjen må holde seg under 900 tegn.
2. **Kick kan komme før ban** når mIRC ikke kjenner adressen til nicket ennå (`/ban` venter på svar fra serveren, kicket sendes med en gang). Bedre: hvis `$address(nick,0)` er tom, send kicket når banet er satt. Lagre grunnen i en variabel i stedet for å sende den gjennom en timer, så egen grunn med `|` eller `$` ikke kan kjøres som kommando.
3. **Mobilbildet i guiden** er fortsatt en illustrasjon. Ta et ekte skjermbilde fra HexDroid.
4. **Innstillinger i installasjonsprogrammet**: vis et ekte bilde av menyen for språket som er valgt, ikke bare det norske.
5. **Automatisk test i CI**: start `tools/testircd.py`, last `dist/hexchat/scoutlink.py` i en enkel Python-klient som later som den er HexChat, og sjekk at hver kommando sender riktig linje. Da oppdages feil før release.
6. **Flere språk i meldingene i ZoiteChat/HexChat**: noen meldinger (for eksempel «oppdatert til ..., laster inn på nytt») er bare på norsk.
