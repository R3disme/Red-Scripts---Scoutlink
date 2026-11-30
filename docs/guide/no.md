# ScoutLink Scripts - Slik bruker du ScoutLink

Denne installasjonen er versjon 0.0.8 · [Åpne nedlastingssiden](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest) · [Dansk](da.md) · [Svenska](sv.md) · [English](en.md)

<a id="features"></a>

## Funksjoner

- **Ban i valgt tid**: 5 minutter, 30 minutter, 1 time, 24 timer, egen tid eller permanent (bare for ops).
- **Hurtigchat**: ferdige hilsener, regler, hjelp, oppmuntring og farvel som sies i kanalen med ett klikk.
- **Høyreklikkmeny på hvert nick**: advar, kick og ban i 10 minutter, alltid med lenke til reglene.
- **Fire språk**: dansk, norsk, svensk og engelsk. Under *Annet språk* sender du meldingen på språket personen skriver på.
- **Feil kanal**: send noen til riktig språkkanal (#english, #deutsch, #scandinavia (no) og flere) med en melding på deres eget språk.
- **Start en prat**: vennlige spørsmål om leir, mat, turer og merker som får stille folk til å snakke.
- **Ban på to måter**: bare personen (`*!ident@host`) eller hele adressen (`*!*@host`) hvis de kommer tilbake med nytt navn. Bannet fjernes av seg selv.
- **Egen grunn**: skriv din egen tekst når ingen av årsakene passer.
- **Korte kommandoer** for de som skriver fort, for eksempel `/wcapsn Ola` eller `/kbspame Ola`, og `/regler` eller `/sikkerhet` for å minne alle på reglene.
- **ChanServ med ett klikk**: op, deop, voice og devoice.
- **IRCop-meny** (slås på i innstillingene): modus, SAJoin/SAPart, Sanick, Nicklock, flood- og brukergrense, topiclock og mer.
- **Autosvar**: et vennlig svar når noen sender deg privatmelding, med hint om å bruke kanalen eller #help.
- **Oppdaterer seg selv**: ser etter ny versjon én gang i døgnet og spør før den oppdaterer. Innstillingene dine beholdes.
- **Fungerer i mIRC, ZoiteChat/HexChat og HexDroid**, med installasjonsprogram for Windows og Linux, eller én linje du limer inn i mIRC.
- **Øv uten å sende**: installasjonsprogrammet viser hva som ville skjedd i kanalen, uten å sende noe.

<a id="support"></a>

## Støttenivå

| Klient | Nivå | Kjører på |
|---|---|---|
| [Woggle](../install/no.md#woggle) | 💎 Diamant (test) | Windows, Linux |
| [mIRC](../install/no.md#mirc) | 🥇 Gull | Windows |
| [ZoiteChat / HexChat](../install/no.md#zoitechat-hexchat) | 🥇 Gull | Windows, Linux |
| [HexDroid](../install/no.md#hexdroid) | 🥈 Sølv | Android |
| [WeeChat](../install/no.md#weechat) | 🥈 Sølv | Linux, macOS |
| [irssi](../install/no.md#irssi) | 🥈 Sølv | Linux, macOS |
| [Halloy](../install/no.md#halloy) | 🥉 Bronse | Windows, Linux, macOS |

- 💎 **Diamant**: Alt i Gull, og ScoutLink er bygget inn i selve klienten: flagg på meldinger som bryter reglene, varsel på mobilen (ntfy) og bytte til ChanServ for alt. Privat testversjon.
- 🥇 **Gull**: Høyreklikkmeny, alle kommandoer, ban før kick, autosvar, og scriptet oppdaterer seg selv.
- 🥈 **Sølv**: Alle kommandoer, ban før kick, autosvar og oppdateringer, men ingen høyreklikkmeny.
- 🥉 **Bronse**: Advar, kick, feil kanal, Start en prat og ChanServ som korte kommandoer. Ingen ban og ingen autosvar, og du oppdaterer selv.

## Hva vil du gjøre?

- [Advare noen](#warn)
- [Kaste ut noen](#kick)
- [Stenge noen ute i 10 minutter](#ban)
- [Ban i valgt tid](#bantime)
- [Hurtigchat](#quickchat)
- [Sende noen til riktig kanal](#wrong)
- [Få liv i kanalen](#chat)
- [Gjøre det raskere med kommandoer](#commands)
- [Bytte språk, IRCop og autosvar](#settings)
- [Holde scriptet oppdatert](#update)
- [Bruke ScoutLink på mobilen](#phone)
- [Installere i mIRC uten program](#mirc-line)

<a id="warn"></a>

## Advare noen

1. Høyreklikk på nicket i nicklisten.
2. Velg ScoutLink, så Advar.
3. Velg årsak. Advarselen sendes i kanalen med en lenke til reglene.

![Advare noen](images/01-warn.png)

<a id="kick"></a>

## Kaste ut noen

1. Høyreklikk på nicket, velg ScoutLink og Kick.
2. Velg årsak. ChanServ kaster personen ut med begrunnelsen.
3. Finnes ikke årsaken? Velg Egen grunn og skriv den selv.

![Kaste ut noen](images/02-kick.png)

<a id="ban"></a>

## Stenge noen ute i 10 minutter

1. Høyreklikk, velg ScoutLink og Ban 10 min.
2. Velg årsak. Personen bannes og kastes ut.
3. Bannet fjernes av seg selv etter 10 minutter. Kommer de tilbake med nytt navn? Bruk Hele adressen.

![Stenge noen ute i 10 minutter](images/03-ban.png)

<a id="bantime"></a>

## Ban i valgt tid

1. Høyreklikk, velg ScoutLink og Ban (velg tid). Velg 5 minutter, 30 minutter, 1 time eller 24 timer, så årsak.
2. Egen tid lar deg skrive antall minutter selv. Permanent vises bare hvis du er op i kanalen.
3. Foretrekker du kommandoer? Skriv `/slban Ola 30 spam` (nick, minutter eller `perm`, og eventuelt årsak). I HexDroid finnes 5, 10, 30, 60, 1440 og perm. I Halloy finnes ikke ban, der bruker du en annen klient.

> 📷 *Skjermbilde av Ban (velg tid)-menyen kommer.*

<a id="quickchat"></a>

## Hurtigchat

1. Høyreklikk, velg ScoutLink og Hurtigchat.
2. Velg kategori (Hilsen, Regler, Hjelp, Hold praten i gang eller Farvel) og så meldingen. Den sies i kanalen du står i.
3. Uten meny: `/sl quick` viser listen, og `/sl quick 1 2` sier melding 2 i kategori 1. I Halloy heter de for eksempel `/qn1_1`.

> 📷 *Skjermbilde av Hurtigchat-menyen kommer.*

<a id="wrong"></a>

## Sende noen til riktig kanal

1. Høyreklikk, velg ScoutLink, Advar og Feil kanal.
2. Velg kanalen for språket de skriver på, for eksempel #english.
3. De får en melding på sitt eget språk om hvor de skal gå.

![Sende noen til riktig kanal](images/04-wrong-channel.png)

<a id="chat"></a>

## Få liv i kanalen

1. Høyreklikk på noen som er stille, velg ScoutLink og Start en prat.
2. Velg et tema, for eksempel Leir eller Mat.
3. Du spør dem et vennlig spørsmål i kanalen.

![Få liv i kanalen](images/05-start-chat.png)

<a id="commands"></a>

## Gjøre det raskere med kommandoer

1. Skriv handling + årsak + språk + nick, for eksempel /wcapsn Ola.
2. Handling: w = advar, k = kick, kb = ban, kbh = ban hele adressen.
3. Språk: d = dansk, n = norsk, s = svensk, e = engelsk. Egen grunn: /kon Ola tekst.

![Gjøre det raskere med kommandoer](images/06-commands.png)

<a id="settings"></a>

## Bytte språk, IRCop og autosvar

1. Høyreklikk på et nick, velg ScoutLink og Innstillinger.
2. Velg Språk for å bytte språk på menyen og meldingene.
3. Slå IRCop-meny og Autosvar av eller på. Det du velger, beholdes ved oppdateringer.

![Bytte språk, IRCop og autosvar](images/07-settings-no.png)

<a id="update"></a>

## Holde scriptet oppdatert

1. Scriptet ser etter ny versjon én gang i døgnet.
2. Når en ny versjon er ute, får du spørsmål om å oppdatere. Trykk Ja.
3. Vil du sjekke med en gang? Skriv /sl update.

![Holde scriptet oppdatert](images/08-update.png)

<a id="phone"></a>

## Bruke ScoutLink på mobilen

1. Installer HexDroid og last ned scoutlink.hex fra nedlastingssiden.
2. I HexDroid: trykk menyen, Scripts og Import file, og velg scoutlink.hex.
3. Skriv /sl og nicket i en kanal for å åpne panelet med knapper.

> 📷 *Skjermbilde fra HexDroid kommer.*

<a id="mirc-line"></a>

## Installere i mIRC uten program

1. Åpne nedlastingssiden og kopier mIRC-linjen. Det trengs ingen .exe, så Windows viser ingen advarsel.
2. Lim linjen inn i mIRC og trykk Enter. Du trenger mIRC 7.56 eller nyere.
3. Vent til det står ScoutLink OK. Velg språk og IRCop under ScoutLink, Innstillinger.

![Installere i mIRC uten program](images/10-mirc-line.png)
