# ScoutLink Scripts - Sådan bruger du ScoutLink

Denne installation er version 0.0.3 · [Åbn downloadsiden](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest) · [Norsk](no.md) · [Svenska](sv.md) · [English](en.md)

<a id="features"></a>

## Funktioner

- **Højreklikmenu på hvert nick**: advar, kick og ban i 10 minutter, altid med link til reglerne.
- **Fire sprog**: dansk, norsk, svensk og engelsk. Under *Andet sprog* sender du beskeden på det sprog personen skriver på.
- **Forkert kanal**: send nogen til den rigtige sprogkanal (#english, #deutsch, #scandinavia (dk) og flere) med en besked på deres eget sprog.
- **Start en snak**: venlige spørgsmål om lejr, mad, ture og mærker, der får stille folk til at snakke.
- **Ban på to måder**: kun personen (`*!ident@host`) eller hele adressen (`*!*@host`), hvis de kommer tilbage med et nyt navn. Bannet fjernes af sig selv.
- **Egen grund**: skriv din egen tekst, når ingen af årsagerne passer.
- **Korte kommandoer** til dem der skriver hurtigt, for eksempel `/wcapsd Ola` eller `/kbspamd Ola`, og `/rules` eller `/safety` for at minde alle om reglerne.
- **ChanServ med ét klik**: op, deop, voice og devoice.
- **IRCop-menu** (slås til i indstillingerne): modes, SAJoin/SAPart, Sanick, Nicklock, flood- og brugergrænse, topiclock og mere.
- **Autosvar**: et venligt svar, når nogen sender dig en privat besked, med et hint om at bruge kanalen eller #help.
- **Opdaterer sig selv**: leder efter en ny version én gang i døgnet og spørger, før den opdaterer. Dine indstillinger beholdes.
- **Virker i mIRC, ZoiteChat/HexChat og HexDroid**, med installationsprogram til Windows og Linux, eller én linje du indsætter i mIRC.
- **Øv uden at sende**: installationsprogrammet viser, hvad der ville ske i kanalen, uden at sende noget.

<a id="support"></a>

## Supportniveau

| Klient | Niveau | Kører på |
|---|---|---|
| [mIRC](../install/da.md#mirc) | 🥇 Guld | Windows |
| [ZoiteChat / HexChat](../install/da.md#zoitechat-hexchat) | 🥇 Guld | Windows, Linux |
| [HexDroid](../install/da.md#hexdroid) | 🥈 Sølv | Android |
| [WeeChat](../install/da.md#weechat) | 🥈 Sølv | Linux, macOS |
| [irssi](../install/da.md#irssi) | 🥈 Sølv | Linux, macOS |
| [Halloy](../install/da.md#halloy) | 🥉 Bronze | Windows, Linux, macOS |
| [halloy-scoutlink](../../README.md#halloy-scoutlink) | 🧪 Test | Linux |

- 🥇 **Guld**: Højreklikmenu, alle kommandoer, ban før kick, autosvar, og scriptet opdaterer sig selv.
- 🥈 **Sølv**: Alle kommandoer, ban før kick, autosvar og opdateringer, men ingen højreklikmenu.
- 🥉 **Bronze**: Advar, kick, forkert kanal, Start en snak og ChanServ som korte kommandoer. Ingen ban og intet autosvar, og du opdaterer selv.
- 🧪 **Test**: Egen Halloy-version med ScoutLink-panel ved højreklik, ban før kick, autosvar, indstillinger bag tandhjulet og egne grupper for IRCop og op. Privat testversion som opdateres med nye versioner, se [README](../../README.md#halloy-scoutlink).

## Hvad vil du gøre?

- [Advare nogen](#warn)
- [Smide nogen ud](#kick)
- [Lukke nogen ude i 10 minutter](#ban)
- [Sende nogen til den rigtige kanal](#wrong)
- [Få gang i kanalen](#chat)
- [Gøre det hurtigere med kommandoer](#commands)
- [Skifte sprog, IRCop og autosvar](#settings)
- [Holde scriptet opdateret](#update)
- [Bruge ScoutLink på mobilen](#phone)
- [Installere i mIRC uden program](#mirc-line)

<a id="warn"></a>

## Advare nogen

1. Højreklik på nicket i nicklisten.
2. Vælg ScoutLink, så Advar.
3. Vælg årsag. Advarslen sendes i kanalen med et link til reglerne.

![Advare nogen](images/01-warn.png)

<a id="kick"></a>

## Smide nogen ud

1. Højreklik på nicket, vælg ScoutLink og Kick.
2. Vælg årsag. ChanServ smider personen ud med begrundelsen.
3. Findes årsagen ikke? Vælg Egen grund og skriv den selv.

![Smide nogen ud](images/02-kick.png)

<a id="ban"></a>

## Lukke nogen ude i 10 minutter

1. Højreklik, vælg ScoutLink og Ban 10 min.
2. Vælg årsag. Personen bannes og smides ud.
3. Bannet fjernes af sig selv efter 10 minutter. Kommer de tilbage med nyt navn? Brug Hele adressen.

![Lukke nogen ude i 10 minutter](images/03-ban.png)

<a id="wrong"></a>

## Sende nogen til den rigtige kanal

1. Højreklik, vælg ScoutLink, Advar og Forkert kanal.
2. Vælg kanalen for det sprog de skriver på, for eksempel #english.
3. De får en besked på deres eget sprog om hvor de skal gå hen.

![Sende nogen til den rigtige kanal](images/04-wrong-channel.png)

<a id="chat"></a>

## Få gang i kanalen

1. Højreklik på en der er stille, vælg ScoutLink og Start en snak.
2. Vælg et emne, for eksempel Lejr eller Mad.
3. Du stiller dem et venligt spørgsmål i kanalen.

![Få gang i kanalen](images/05-start-chat.png)

<a id="commands"></a>

## Gøre det hurtigere med kommandoer

1. Skriv handling + årsag + sprog + nick, for eksempel /wcapsd Ola.
2. Handling: w = advar, k = kick, kb = ban, kbh = ban hele adressen.
3. Sprog: d = dansk, n = norsk, s = svensk, e = engelsk. Egen grund: /kod Ola tekst.

![Gøre det hurtigere med kommandoer](images/06-commands.png)

<a id="settings"></a>

## Skifte sprog, IRCop og autosvar

1. Højreklik på et nick, vælg ScoutLink og Indstillinger.
2. Vælg Sprog for at skifte sprog på menuen og beskederne.
3. Slå IRCop-menu og Autosvar til eller fra. Dine valg beholdes ved opdateringer.

![Skifte sprog, IRCop og autosvar](images/07-settings-da.png)

<a id="update"></a>

## Holde scriptet opdateret

1. Scriptet leder efter en ny version én gang i døgnet.
2. Når en ny version er ude, bliver du spurgt om at opdatere. Tryk Ja.
3. Vil du tjekke med det samme? Skriv /sl update.

![Holde scriptet opdateret](images/08-update.png)

<a id="phone"></a>

## Bruge ScoutLink på mobilen

1. Installer HexDroid og hent scoutlink.hex fra downloadsiden.
2. I HexDroid: tryk på menuen, Scripts og Import file, og vælg scoutlink.hex.
3. Skriv /sl og nicket i en kanal for at åbne panelet med knapper.

> 📷 *Skærmbillede fra HexDroid kommer.*

<a id="mirc-line"></a>

## Installere i mIRC uden program

1. Åbn downloadsiden og kopier mIRC-linjen. Der skal ikke bruges nogen .exe, så Windows viser ingen advarsel.
2. Indsæt linjen i mIRC og tryk Enter. Du skal bruge mIRC 7.56 eller nyere.
3. Vent til der står ScoutLink OK. Vælg sprog og IRCop under ScoutLink, Indstillinger.

![Installere i mIRC uden program](images/10-mirc-line.png)
