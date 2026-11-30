# ScoutLink Scripts - Så använder du ScoutLink

Den här installationen är version 0.0.8 · [Öppna nedladdningssidan](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest) · [Norsk](no.md) · [Dansk](da.md) · [English](en.md)

<a id="features"></a>

## Funktioner

- **Ban i vald tid**: 5 minuter, 30 minuter, 1 timme, 24 timmar, egen tid eller permanent (bara för ops).
- **Snabbchatt**: färdiga hälsningar, regler, hjälp, uppmuntran och hej då som sägs i kanalen med ett klick.
- **Högerklicksmeny på varje nick**: varna, kicka och banna i 10 minuter, alltid med länk till reglerna.
- **Fyra språk**: danska, norska, svenska och engelska. Under *Annat språk* skickar du meddelandet på det språk personen skriver på.
- **Fel kanal**: skicka någon till rätt språkkanal (#english, #deutsch, #scandinavia (se) och fler) med ett meddelande på deras eget språk.
- **Starta ett samtal**: vänliga frågor om läger, mat, hajker och märken som får tysta personer att prata.
- **Ban på två sätt**: bara personen (`*!ident@host`) eller hela adressen (`*!*@host`) om de kommer tillbaka med ett nytt namn. Bannet tas bort av sig självt.
- **Egen anledning**: skriv din egen text när ingen av anledningarna passar.
- **Korta kommandon** för den som skriver snabbt, till exempel `/wcapss Ola` eller `/kbspams Ola`, och `/rules` eller `/safety` för att påminna alla om reglerna.
- **ChanServ med ett klick**: op, deop, voice och devoice.
- **IRCop-meny** (slås på i inställningarna): lägen, SAJoin/SAPart, Sanick, Nicklock, flood- och användargräns, topiclock och mer.
- **Autosvar**: ett vänligt svar när någon skickar dig ett privat meddelande, med tips om att använda kanalen eller #help.
- **Uppdaterar sig själv**: letar efter en ny version en gång per dygn och frågar innan den uppdaterar. Dina inställningar behålls.
- **Fungerar i mIRC, ZoiteChat/HexChat och HexDroid**, med installationsprogram för Windows och Linux, eller en rad som du klistrar in i mIRC.
- **Öva utan att skicka**: installationsprogrammet visar vad som skulle hända i kanalen, utan att skicka något.

<a id="support"></a>

## Stödnivå

| Klient | Nivå | Körs på |
|---|---|---|
| [Woggle](../install/sv.md#woggle) | 💎 Diamant (test) | Windows, Linux |
| [mIRC](../install/sv.md#mirc) | 🥇 Guld | Windows |
| [ZoiteChat / HexChat](../install/sv.md#zoitechat-hexchat) | 🥇 Guld | Windows, Linux |
| [HexDroid](../install/sv.md#hexdroid) | 🥈 Silver | Android |
| [WeeChat](../install/sv.md#weechat) | 🥈 Silver | Linux, macOS |
| [irssi](../install/sv.md#irssi) | 🥈 Silver | Linux, macOS |
| [Halloy](../install/sv.md#halloy) | 🥉 Brons | Windows, Linux, macOS |

- 💎 **Diamant**: Allt i Guld, och ScoutLink är inbyggt i själva klienten: flaggor på meddelanden som bryter mot reglerna, notiser i mobilen (ntfy) och byte till ChanServ för allt. Privat testversion.
- 🥇 **Guld**: Högerklicksmeny, alla kommandon, ban före kick, autosvar, och skriptet uppdaterar sig självt.
- 🥈 **Silver**: Alla kommandon, ban före kick, autosvar och uppdateringar, men ingen högerklicksmeny.
- 🥉 **Brons**: Varna, kick, fel kanal, Starta ett samtal och ChanServ som korta kommandon. Ingen ban och inget autosvar, och du uppdaterar själv.

## Vad vill du göra?

- [Varna någon](#warn)
- [Kasta ut någon](#kick)
- [Stänga ute någon i 10 minuter](#ban)
- [Ban i vald tid](#bantime)
- [Snabbchatt](#quickchat)
- [Skicka någon till rätt kanal](#wrong)
- [Få liv i kanalen](#chat)
- [Gå snabbare med kommandon](#commands)
- [Byta språk, IRCop och autosvar](#settings)
- [Hålla skriptet uppdaterat](#update)
- [Använda ScoutLink i mobilen](#phone)
- [Installera i mIRC utan program](#mirc-line)

<a id="warn"></a>

## Varna någon

1. Högerklicka på nicket i nicklistan.
2. Välj ScoutLink, sedan Varna.
3. Välj anledning. Varningen skickas i kanalen med en länk till reglerna.

![Varna någon](images/01-warn.png)

<a id="kick"></a>

## Kasta ut någon

1. Högerklicka på nicket, välj ScoutLink och Kicka.
2. Välj anledning. ChanServ kastar ut personen med anledningen.
3. Finns inte anledningen? Välj Egen anledning och skriv den själv.

![Kasta ut någon](images/02-kick.png)

<a id="ban"></a>

## Stänga ute någon i 10 minuter

1. Högerklicka, välj ScoutLink och Banna 10 min.
2. Välj anledning. Personen bannas och kastas ut.
3. Bannet tas bort av sig självt efter 10 minuter. Kommer de tillbaka med nytt namn? Använd Hela adressen.

![Stänga ute någon i 10 minuter](images/03-ban.png)

<a id="bantime"></a>

## Ban i vald tid

1. Högerklicka, välj ScoutLink och Ban (välj tid). Välj 5 minuter, 30 minuter, 1 timme eller 24 timmar, sedan anledning.
2. Egen tid låter dig skriva antal minuter själv. Permanent visas bara om du är op i kanalen.
3. Föredrar du kommandon? Skriv `/slban Ola 30 spam` (nick, minuter eller `perm`, och eventuellt anledning). I HexDroid finns 5, 10, 30, 60, 1440 och perm. Halloy har inte ban, använd en annan klient för det.

> 📷 *Skärmbild av Ban (välj tid)-menyn kommer.*

<a id="quickchat"></a>

## Snabbchatt

1. Högerklicka, välj ScoutLink och Snabbchatt.
2. Välj kategori (Hälsningar, Regler, Hjälp, Håll samtalet igång eller Hej då) och sedan meddelandet. Det sägs i kanalen du står i.
3. Utan meny: `/sl quick` visar listan, och `/sl quick 1 2` säger meddelande 2 i kategori 1. I Halloy heter de till exempel `/qs1_1`.

> 📷 *Skärmbild av Snabbchatt-menyn kommer.*

<a id="wrong"></a>

## Skicka någon till rätt kanal

1. Högerklicka, välj ScoutLink, Varna och Fel kanal.
2. Välj kanalen för språket de skriver på, till exempel #english.
3. De får ett meddelande på sitt eget språk om vart de ska gå.

![Skicka någon till rätt kanal](images/04-wrong-channel.png)

<a id="chat"></a>

## Få liv i kanalen

1. Högerklicka på någon som är tyst, välj ScoutLink och Starta ett samtal.
2. Välj ett ämne, till exempel Läger eller Mat.
3. Du ställer en vänlig fråga till dem i kanalen.

![Få liv i kanalen](images/05-start-chat.png)

<a id="commands"></a>

## Gå snabbare med kommandon

1. Skriv åtgärd + anledning + språk + nick, till exempel /wcapss Ola.
2. Åtgärd: w = varna, k = kick, kb = ban, kbh = ban hela adressen.
3. Språk: d = danska, n = norska, s = svenska, e = engelska. Egen anledning: /kos Ola text.

![Gå snabbare med kommandon](images/06-commands.png)

<a id="settings"></a>

## Byta språk, IRCop och autosvar

1. Högerklicka på ett nick, välj ScoutLink och Inställningar.
2. Välj Språk för att byta språk på menyn och meddelandena.
3. Slå på eller av IRCop-meny och Autosvar. Dina val behålls vid uppdateringar.

![Byta språk, IRCop och autosvar](images/07-settings-sv.png)

<a id="update"></a>

## Hålla skriptet uppdaterat

1. Skriptet letar efter en ny version en gång per dygn.
2. När en ny version finns får du en fråga om att uppdatera. Tryck Ja.
3. Vill du kolla direkt? Skriv /sl update.

![Hålla skriptet uppdaterat](images/08-update.png)

<a id="phone"></a>

## Använda ScoutLink i mobilen

1. Installera HexDroid och hämta scoutlink.hex från nedladdningssidan.
2. I HexDroid: tryck på menyn, Scripts och Import file, och välj scoutlink.hex.
3. Skriv /sl och nicket i en kanal för att öppna panelen med knappar.

> 📷 *Skärmbild från HexDroid kommer.*

<a id="mirc-line"></a>

## Installera i mIRC utan program

1. Öppna nedladdningssidan och kopiera mIRC-raden. Ingen .exe behövs, så Windows visar ingen varning.
2. Klistra in raden i mIRC och tryck Enter. Du behöver mIRC 7.56 eller nyare.
3. Vänta tills det står ScoutLink OK. Välj språk och IRCop under ScoutLink, Inställningar.

![Installera i mIRC utan program](images/10-mirc-line.png)
