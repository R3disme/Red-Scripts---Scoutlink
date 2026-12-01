# NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.
# SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.
# DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.
# EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.
use strict;
use warnings;
use utf8;
use Irssi;
use JSON::PP;
use POSIX ();

our $VERSION = '0.0.10';
our %IRSSI = (
    authors     => 'ScoutLink Scandinavia',
    name        => 'scoutlink',
    description => 'ScoutLink ChanOp tools',
    license     => 'AGPL-3.0',
);

my $DATA = JSON::PP->new->decode(<<'__JSON__');
{
 "default_language": "no",
 "languages": {
  "da": {
   "label": "Dansk",
   "short": "d"
  },
  "no": {
   "label": "Norsk",
   "short": "n"
  },
  "sv": {
   "label": "Svenska",
   "short": "s"
  },
  "en": {
   "label": "English",
   "short": "e"
  }
 },
 "menu": {
  "da": {
   "root": "ScoutLink",
   "warn": "Advar",
   "kick": "Kick",
   "ban": "Ban {minutes} min",
   "ban_wide": "Hele adressen (*!*@host)",
   "quick": "Hurtigchat",
   "ban_for": "Ban (vælg tid)",
   "ban_five": "5 minutter",
   "ban_thirty": "30 minutter",
   "ban_hour": "1 time",
   "ban_day": "24 timer",
   "ban_custom": "Egen tid...",
   "ban_perm": "Permanent (kun for ops)",
   "ban_min_prompt": "Antal minutter",
   "other": "Egen grund...",
   "other_prompt": "Grund",
   "wrong": "Forkert kanal",
   "chat": "Start en snak",
   "chanserv": "ChanServ",
   "ircop": "IRCop",
   "languages": "Andet sprog",
   "settings": "Indstillinger",
   "language": "Sprog",
   "ircop_toggle": "IRCop-menu",
   "autoreply": "Autosvar",
   "update": "Søg efter opdatering",
   "version": "Version",
   "up_to_date": "du har den nyeste version",
   "update_failed": "kunne ikke søge efter opdateringer",
   "on": "til",
   "off": "fra"
  },
  "no": {
   "root": "ScoutLink",
   "warn": "Advar",
   "kick": "Kick",
   "ban": "Ban {minutes} min",
   "ban_wide": "Hele adressen (*!*@host)",
   "quick": "Hurtigchat",
   "ban_for": "Ban (velg tid)",
   "ban_five": "5 minutter",
   "ban_thirty": "30 minutter",
   "ban_hour": "1 time",
   "ban_day": "24 timer",
   "ban_custom": "Egen tid...",
   "ban_perm": "Permanent (bare for ops)",
   "ban_min_prompt": "Antall minutter",
   "other": "Egen grunn...",
   "other_prompt": "Grunn",
   "wrong": "Feil kanal",
   "chat": "Start en prat",
   "chanserv": "ChanServ",
   "ircop": "IRCop",
   "languages": "Annet språk",
   "settings": "Innstillinger",
   "language": "Språk",
   "ircop_toggle": "IRCop-meny",
   "autoreply": "Autosvar",
   "update": "Se etter oppdatering",
   "version": "Versjon",
   "up_to_date": "du har nyeste versjon",
   "update_failed": "kunne ikke se etter oppdateringer",
   "on": "på",
   "off": "av"
  },
  "sv": {
   "root": "ScoutLink",
   "warn": "Varna",
   "kick": "Kicka",
   "ban": "Banna {minutes} min",
   "ban_wide": "Hela adressen (*!*@host)",
   "quick": "Snabbchatt",
   "ban_for": "Ban (välj tid)",
   "ban_five": "5 minuter",
   "ban_thirty": "30 minuter",
   "ban_hour": "1 timme",
   "ban_day": "24 timmar",
   "ban_custom": "Egen tid...",
   "ban_perm": "Permanent (bara för ops)",
   "ban_min_prompt": "Antal minuter",
   "other": "Egen anledning...",
   "other_prompt": "Anledning",
   "wrong": "Fel kanal",
   "chat": "Starta ett samtal",
   "chanserv": "ChanServ",
   "ircop": "IRCop",
   "languages": "Annat språk",
   "settings": "Inställningar",
   "language": "Språk",
   "ircop_toggle": "IRCop-meny",
   "autoreply": "Autosvar",
   "update": "Sök efter uppdatering",
   "version": "Version",
   "up_to_date": "du har den senaste versionen",
   "update_failed": "kunde inte söka efter uppdateringar",
   "on": "på",
   "off": "av"
  },
  "en": {
   "root": "ScoutLink",
   "warn": "Warn",
   "kick": "Kick",
   "ban": "Ban {minutes} min",
   "ban_wide": "Whole address (*!*@host)",
   "quick": "Quick chat",
   "ban_for": "Ban (pick a time)",
   "ban_five": "5 minutes",
   "ban_thirty": "30 minutes",
   "ban_hour": "1 hour",
   "ban_day": "24 hours",
   "ban_custom": "Custom time...",
   "ban_perm": "Permanent (ops only)",
   "ban_min_prompt": "Number of minutes",
   "other": "Own reason...",
   "other_prompt": "Reason",
   "wrong": "Wrong channel",
   "chat": "Start a chat",
   "chanserv": "ChanServ",
   "ircop": "IRCop",
   "languages": "Other language",
   "settings": "Settings",
   "language": "Language",
   "ircop_toggle": "IRCop menu",
   "autoreply": "Auto reply",
   "update": "Check for update",
   "version": "Version",
   "up_to_date": "you have the newest version",
   "update_failed": "could not check for updates",
   "on": "on",
   "off": "off"
  }
 },
 "messages": {
  "da": {
   "loaded_cmd": "er klar - skriv /sl for hjælp",
   "loaded": "er klar - højreklik på et nick, eller skriv /sl",
   "help": "højreklik på et nick, eller skriv:",
   "reasons": "grunde",
   "langs": "sprog",
   "update_ready": "{new} er klar (du har {old}). Skriv /sl update for at opdatere.",
   "updated": "opdateret til {new}, indlæser igen",
   "update_broken": "opdateringen mislykkedes",
   "ircop_off": "IRCop-menuen er slået fra (/sl ircop)",
   "retry": "prøv igen om et sekund",
   "old_mirc": "mIRC 7.56 eller nyere skal bruges til opdateringer",
   "ban_perm_ops": "Permanent ban kræver, at du er op i kanalen"
  },
  "no": {
   "loaded_cmd": "er klar - skriv /sl for hjelp",
   "loaded": "er klar - høyreklikk på et nick, eller skriv /sl",
   "help": "høyreklikk på et nick, eller skriv:",
   "reasons": "årsaker",
   "langs": "språk",
   "update_ready": "{new} er klar (du har {old}). Skriv /sl update for å oppdatere.",
   "updated": "oppdatert til {new}, laster inn på nytt",
   "update_broken": "oppdateringen feilet",
   "ircop_off": "IRCop-menyen er av (/sl ircop)",
   "retry": "prøv igjen om et sekund",
   "old_mirc": "mIRC 7.56 eller nyere trengs for oppdateringer",
   "ban_perm_ops": "Permanent ban krever at du er op i kanalen"
  },
  "sv": {
   "loaded_cmd": "är redo - skriv /sl för hjälp",
   "loaded": "är redo - högerklicka på ett nick, eller skriv /sl",
   "help": "högerklicka på ett nick, eller skriv:",
   "reasons": "anledningar",
   "langs": "språk",
   "update_ready": "{new} finns (du har {old}). Skriv /sl update för att uppdatera.",
   "updated": "uppdaterad till {new}, laddar om",
   "update_broken": "uppdateringen misslyckades",
   "ircop_off": "IRCop-menyn är avstängd (/sl ircop)",
   "retry": "försök igen om en sekund",
   "old_mirc": "mIRC 7.56 eller nyare behövs för uppdateringar",
   "ban_perm_ops": "Permanent ban kräver att du är op i kanalen"
  },
  "en": {
   "loaded_cmd": "is ready - type /sl for help",
   "loaded": "is ready - right-click a nick, or type /sl",
   "help": "right-click a nick, or type:",
   "reasons": "reasons",
   "langs": "languages",
   "update_ready": "{new} is out (you have {old}). Type /sl update to update.",
   "updated": "updated to {new}, reloading",
   "update_broken": "the update failed",
   "ircop_off": "the IRCop menu is off (/sl ircop)",
   "retry": "try again in a second",
   "old_mirc": "mIRC 7.56 or newer is needed for updates",
   "ban_perm_ops": "A permanent ban needs you to be an op in the channel"
  }
 },
 "endings": {
  "da": {
   "rules": "Læs vores regler på www.scoutlink.net/rules",
   "ban": "For mere information, se www.scoutlink.net/banned"
  },
  "no": {
   "rules": "Les reglene våre på www.scoutlink.net/rules",
   "ban": "For mer informasjon, se www.scoutlink.net/banned"
  },
  "sv": {
   "rules": "Läs reglerna på www.scoutlink.net/rules",
   "ban": "För mer information, se www.scoutlink.net/banned"
  },
  "en": {
   "rules": "Read our rules at www.scoutlink.net/rules",
   "ban": "For more information go to www.scoutlink.net/banned"
  }
 },
 "kickban": {
  "minutes": 10
 },
 "reasons": [
  {
   "id": "swear",
   "label": {
    "da": "Bande",
    "no": "Banning",
    "sv": "Svordomar",
    "en": "Swearing"
   },
   "warn": {
    "da": "Vær venlig at lade være med at bande.",
    "no": "Vær så snill og IKKE bann!",
    "sv": "Svär inte här.",
    "en": "Please do NOT swear in here."
   },
   "kick": {
    "da": "Det er ikke tilladt at bande på ScoutLink!",
    "no": "Stygt språk er ikke tillatt i kanalen!",
    "sv": "Det är inte tillåtet att svära på ScoutLink!",
    "en": "No swearing allowed on ScoutLink!"
   },
   "warn_pm": false
  },
  {
   "id": "spam",
   "label": {
    "da": "Spam",
    "no": "Spam",
    "sv": "Spam",
    "en": "Spam"
   },
   "warn": {
    "da": "Vær venlig ikke at floode.",
    "no": "Ikke flood kanalen! (ikke send masse unødvendige meldinger)",
    "sv": "Översvämma inte kanalen med skräp och struntprat.",
    "en": "Please don't flood the channel with rubbish."
   },
   "kick": {
    "da": "Vær venlig ikke at floode kanalen.",
    "no": "Ikke flood kanalen!",
    "sv": "Översvämma inte kanalen med skräp och struntprat.",
    "en": "Please don't flood the channel with rubbish."
   },
   "warn_pm": false
  },
  {
   "id": "caps",
   "label": {
    "da": "Store bogstaver",
    "no": "Store bokstaver",
    "sv": "Versaler",
    "en": "Caps lock"
   },
   "warn": {
    "da": "Brug ikke store bogstaver! - det er som at RÅBE!",
    "no": "Ikke bruk store bokstaver - det regnes som ROPING!",
    "sv": "Använd inte stora bokstäver - det räknas som att skrika och det gör ont i öronen!",
    "en": "Please don't use capital letters - it counts as SHOUTING and it hurts our ears!"
   },
   "kick": {
    "da": "Brug ikke store bogstaver - det er som at RÅBE!",
    "no": "Ikke bruk store bokstaver! Det regnes som ROPING!",
    "sv": "Använd inte stora bokstäver - det räknas som att SKRIKA!",
    "en": "Don't use capital letters - it counts as SHOUTING!"
   },
   "warn_pm": false
  },
  {
   "id": "date",
   "label": {
    "da": "Dating",
    "no": "Dating",
    "sv": "Dejting",
    "en": "Dating"
   },
   "warn": {
    "da": "ScoutLink er en spejderchat - IKKE et sted at finde en kæreste.",
    "no": "ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste.",
    "sv": "ScoutLink är en scoutchatt - INTE ett ställe att dejta på!",
    "en": "ScoutLink is a scout chat - NOT a dating service."
   },
   "kick": {
    "da": "ScoutLink er en spejderchat - IKKE en datingside.",
    "no": "ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste.",
    "sv": "ScoutLink är en scoutchatt - INTE ett ställe att dejta på!",
    "en": "ScoutLink is a scout chat - NOT a dating service."
   },
   "warn_pm": false
  },
  {
   "id": "nick",
   "label": {
    "da": "Grimt nick",
    "no": "Stygt nick",
    "sv": "Fult nick",
    "en": "Bad nick"
   },
   "warn_pm": true,
   "warn": {
    "da": "Dit nick er upassende for ScoutLink. Skift det med kommandoen /nick nytnick, hvor du erstatter nytnick med dit NYE nick.",
    "no": "Nicket ditt er upassende for ScoutLink. Bytt det med kommandoen /nick nyttnick, der du bytter ut nyttnick med det NYE nicket ditt.",
    "sv": "Ditt nick är olämpligt för ScoutLink. Byt det med kommandot /nick nyttnick, där du byter ut nyttnick mot ditt NYA nick.",
    "en": "Your nick is not suitable for ScoutLink. Please change it with the command /nick newnick, replacing newnick with your NEW nick."
   },
   "kick": {
    "da": "Dit nick er upassende for ScoutLink. Skift det venligst!",
    "no": "Nicket ditt er upassende. Vennligst bytt det!",
    "sv": "Ditt nick är olämpligt för ScoutLink. Byt det, tack!",
    "en": "Your nick is not suitable for ScoutLink. Please change it!"
   }
  }
 ],
 "wrong_channel": [
  {
   "id": "eng",
   "label": "#english",
   "say": "If you want to write in English, please /part {chan} and /join #english",
   "kick": "If you want to write in English, please /join #english"
  },
  {
   "id": "esp",
   "label": "#espanol",
   "say": "Si quieres hablar en español, escribe /part {chan} y /join #espanol",
   "kick": "Si quieres hablar en español, escribe /join #espanol"
  },
  {
   "id": "fra",
   "label": "#francais",
   "say": "Pour parler en français, tapez /part {chan} puis /join #francais. Merci !",
   "kick": "Pour parler en français, tapez /join #francais. Merci !"
  },
  {
   "id": "deu",
   "label": "#deutsch",
   "say": "Wenn du Deutsch schreiben möchtest, tippe bitte /part {chan} und /join #deutsch",
   "kick": "Wenn du Deutsch schreiben möchtest, tippe bitte /join #deutsch"
  },
  {
   "id": "por",
   "label": "#portuguese",
   "say": "Se você quer falar português, por favor digite /part {chan} e /join #portuguese",
   "kick": "Se você quer falar português, por favor digite /join #portuguese"
  },
  {
   "id": "ita",
   "label": "#italiano",
   "say": "Se vuoi parlare italiano, scrivi /part {chan} e /join #italiano",
   "kick": "Se vuoi parlare italiano, scrivi /join #italiano"
  },
  {
   "id": "scada",
   "label": "#scandinavia (dk)",
   "say": "Hvis du vil skrive på dansk, så skriv /part {chan} og /join #scandinavia",
   "kick": "Hvis du vil skrive på dansk, så skriv /join #scandinavia"
  },
  {
   "id": "scano",
   "label": "#scandinavia (no)",
   "say": "Hvis du vil skrive på norsk, vennligst skriv /part {chan} og /join #scandinavia",
   "kick": "Hvis du vil skrive på norsk, vennligst skriv /join #scandinavia"
  },
  {
   "id": "scasv",
   "label": "#scandinavia (se)",
   "say": "Om du vill prata svenska, vänligen skriv /part {chan} och /join #scandinavia",
   "kick": "Om du vill prata svenska, vänligen skriv /join #scandinavia"
  },
  {
   "id": "chi",
   "label": "#chinese",
   "say": "如果你想说中文，请输入 /part {chan} 然后 /join #chinese",
   "kick": "如果你想说中文，请输入 /join #chinese"
  },
  {
   "id": "dut",
   "label": "#dutch",
   "say": "Als je Nederlands wilt praten, typ /part {chan} en /join #dutch",
   "kick": "Als je Nederlands wilt praten, typ /join #dutch"
  },
  {
   "id": "int",
   "label": "#international",
   "say": "The only languages allowed in {chan} are Norwegian, Danish and Swedish. To chat in another language, please /part {chan} and /join #international",
   "kick": "The only languages allowed in {chan} are Norwegian, Danish and Swedish. To chat in another language, please /join #international"
  }
 ],
 "starters": {
  "da": {
   "Aktivitet": "hvad synes du er den sjoveste spejderaktivitet?",
   "Tur": "hvornår var du sidst på spejdertur? :)",
   "Mad": "hvad er din yndlingsmad?",
   "Turmad": "hvad er det bedste du har lavet over bål?",
   "Mærke": "hvilket aktivitetsmærke er dit yndlingsmærke?",
   "Spil": "hvilken leg er din yndlingsleg til spejder?",
   "Job": "hvad vil du arbejde med, når du bliver stor?",
   "Lejr": "har du været på spejderlejr? Hvad er det bedste ved at være på lejr?",
   "Dyr": "hvad er dit yndlingsdyr?",
   "Sang": "hvad er din yndlingssang at synge ved bålet?",
   "Bål": "hvad kan du bedst lide at lave ved bålet?",
   "Knob": "hvilket knob er du bedst til?",
   "Gruppe": "hvad hedder din spejdergruppe, og hvor ligger den?",
   "Hobby": "hvad kan du allerbedst lide at lave i din fritid?",
   "Film": "hvilken film har du set for nylig, som du kan anbefale?",
   "Sport": "dyrker du nogen sport ved siden af spejder?",
   "Natur": "hvad er det flotteste sted, du har været i naturen?",
   "Telt": "har du sovet i telt? Hvordan gik det? :)"
  },
  "no": {
   "Aktivitet": "hva synes du er den aller artigste speideraktiviteten?",
   "Tur": "når var du sist på speidertur? :)",
   "Mat": "hva er din favorittmat?",
   "Turmat": "hva er det beste du har laget på bål?",
   "Merke": "hvilket aktivitetsmerke er ditt favorittmerke?",
   "Lek": "hvilken lek er din favorittlek i speideren?",
   "Jobb": "hva har du lyst til å jobbe med når du blir stor?",
   "Leir": "har du vært på speiderleir? Hva er det beste med å være på leir?",
   "Dyr": "hva er ditt favorittdyr?",
   "Sang": "hvilken sang liker du best å synge rundt bålet?",
   "Bål": "hva liker du best å gjøre ved bålet?",
   "Knute": "hvilken knute er du best på?",
   "Gruppe": "hva heter speidergruppa di, og hvor holder dere til?",
   "Hobby": "hva liker du aller best å gjøre på fritida?",
   "Film": "hvilken film har du sett i det siste som du kan anbefale?",
   "Sport": "driver du med noe sport ved siden av speideren?",
   "Natur": "hva er det fineste stedet du har vært i naturen?",
   "Telt": "har du sovet i telt? Hvordan gikk det? :)"
  },
  "sv": {
   "Aktivitet": "vad tycker du är den roligaste scoutaktiviteten?",
   "Tur": "när var du senast på hajk? :)",
   "Mat": "vad är din favoritmat?",
   "Turmat": "vad är det godaste du har lagat över lägereld?",
   "Märke": "vilket aktivitetsmärke är ditt favoritmärke?",
   "Spel": "vilken lek är din favoritlek på scouterna?",
   "Jobb": "vad vill du jobba med när du blir stor?",
   "Läger": "har du varit på scoutläger? Vad är det bästa med att vara på läger?",
   "Djur": "vilket är ditt favoritdjur?",
   "Sång": "vilken sång tycker du bäst om att sjunga vid lägerelden?",
   "Eld": "vad tycker du är roligast att göra vid lägerelden?",
   "Knop": "vilken knop är du bäst på?",
   "Kår": "vad heter din scoutkår, och var håller ni till?",
   "Hobby": "vad gör du helst på fritiden?",
   "Film": "vilken film har du sett på sistone som du kan rekommendera?",
   "Sport": "håller du på med någon sport vid sidan av scouterna?",
   "Natur": "vilket är det finaste stället du har varit på i naturen?",
   "Tält": "har du sovit i tält? Hur gick det? :)"
  },
  "en": {
   "Activity": "what is your favourite Scouting activity?",
   "Camping": "when did you last go camping? :)",
   "Food": "what is your favourite food?",
   "Badge": "what is your favourite Scout badge?",
   "Games": "what is your favourite game to play at Scouts?",
   "Job": "what job do you want to do when you're older?",
   "Animal": "what is your favourite animal?",
   "Song": "what is your favourite song to sing round the campfire?",
   "Campfire": "what do you like best to do at the campfire?",
   "Knots": "which knot are you best at?",
   "Group": "what is your Scout group called, and where is it based?",
   "Hobby": "what do you like doing most in your free time?",
   "Film": "seen any good films lately that you can recommend?",
   "Sport": "do you do any sport besides Scouting?",
   "Nature": "what is the most beautiful place you have been in nature?",
   "Tent": "have you slept in a tent? How did it go? :)"
  }
 },
 "quickchat": {
  "no": [
   {
    "category": "Hilsen",
    "items": [
     {
      "label": "Velkommen",
      "text": "Velkommen til {chan}! Hyggelig at du er her :)"
     },
     {
      "label": "Hei",
      "text": "Hei og hallo! Fint å se deg her i {chan}"
     },
     {
      "label": "Ny her",
      "text": "Er du ny her? Spør gjerne om hva som helst, vi hjelper deg :)"
     },
     {
      "label": "God dag",
      "text": "God dag, speidervenner! Hvordan går det med dere i dag?"
     },
     {
      "label": "Hyggelig",
      "text": "Så hyggelig at du kom innom {chan} i dag!"
     },
     {
      "label": "Tilbake",
      "text": "Velkommen tilbake! Så fint å se deg igjen :)"
     }
    ]
   },
   {
    "category": "Regler",
    "items": [
     {
      "label": "Reglene",
      "text": "Husk å lese reglene våre på https://www.scoutlink.net/rules"
     },
     {
      "label": "Sikkerhet",
      "text": "Les sikkerhetsinformasjonen på https://www.scoutlink.net/safety/ før du chatter"
     },
     {
      "label": "Personlig info",
      "text": "Ikke del telefonnummer, adresse eller passord i chatten, hverken her eller privat"
     },
     {
      "label": "Vær snill",
      "text": "Husk å være snill og høflig mot alle i {chan}"
     },
     {
      "label": "Stygt språk",
      "text": "Stygt språk hører ikke hjemme her, takk for at du holder tonen god"
     },
     {
      "label": "Fremmede",
      "text": "Møt aldri noen du har truffet på nettet uten at en voksen vet om det"
     }
    ]
   },
   {
    "category": "Hjelp",
    "items": [
     {
      "label": "Trenger hjelp",
      "text": "Trenger du hjelp? Skriv i kanalen #help, så kommer en voksen og hjelper deg"
     },
     {
      "label": "Bli med",
      "text": "Du kan bli med i en kanal ved å skrive /join og navnet, for eksempel /join #scandinavia"
     },
     {
      "label": "Kallenavn",
      "text": "Vil du ha et eget kallenavn? Skriv /nick og navnet du vil ha, for eksempel /nick Ola"
     },
     {
      "label": "Registrere",
      "text": "Du kan registrere kallenavnet ditt med /msg NickServ REGISTER passord e-post, men spør en voksen først"
     },
     {
      "label": "Annet språk",
      "text": "Vil du snakke et annet språk? Skriv /list for å se alle kanalene"
     },
     {
      "label": "Spørsmål",
      "text": "Har du et spørsmål om ScoutLink? Se https://www.scoutlink.net eller spør her i kanalen"
     }
    ]
   },
   {
    "category": "Hold praten i gang",
    "items": [
     {
      "label": "Fortell",
      "text": "Fortell gjerne litt om speidergruppa di, det vil vi gjerne høre!"
     },
     {
      "label": "Så flott",
      "text": "Så flott! Fortell mer :)"
     },
     {
      "label": "Hva synes dere",
      "text": "Hva synes dere andre? Alle er velkomne til å bli med i praten!"
     },
     {
      "label": "Stille",
      "text": "Det ble litt stille her, hva har dere gjort på speideren i det siste?"
     },
     {
      "label": "Bra jobbet",
      "text": "Bra jobbet, alle sammen, dere er flotte!"
     },
     {
      "label": "Takk",
      "text": "Takk for at du er så hyggelig å prate med :)"
     }
    ]
   },
   {
    "category": "Farvel",
    "items": [
     {
      "label": "Hadet",
      "text": "Hadet bra! Takk for praten, kom gjerne tilbake snart :)"
     },
     {
      "label": "God natt",
      "text": "God natt og sov godt!"
     },
     {
      "label": "Må gå",
      "text": "Jeg må dessverre gå nå, ha det gøy videre, alle sammen!"
     },
     {
      "label": "Snakkes",
      "text": "Snakkes snart! Ha en fin dag :)"
     },
     {
      "label": "Vær beredt",
      "text": "Ha en fin tur videre, og vær beredt!"
     }
    ]
   }
  ],
  "da": [
   {
    "category": "Hilsen",
    "items": [
     {
      "label": "Velkommen",
      "text": "Velkommen til {chan}! Det er hyggeligt, at du er her :)"
     },
     {
      "label": "Hej",
      "text": "Hej og goddag! Dejligt at se dig her i {chan}"
     },
     {
      "label": "Ny her",
      "text": "Er du ny her? Spørg endelig om hvad som helst, vi hjælper dig :)"
     },
     {
      "label": "God dag",
      "text": "God dag, spejdervenner! Hvordan går det med jer i dag?"
     },
     {
      "label": "Hyggeligt",
      "text": "Hvor er det hyggeligt, at du kiggede forbi {chan} i dag!"
     },
     {
      "label": "Tilbage",
      "text": "Velkommen tilbage! Dejligt at se dig igen :)"
     }
    ]
   },
   {
    "category": "Regler",
    "items": [
     {
      "label": "Reglerne",
      "text": "Husk at læse vores regler på https://www.scoutlink.net/rules"
     },
     {
      "label": "Sikkerhed",
      "text": "Læs sikkerhedsinformationen på https://www.scoutlink.net/safety/ før du chatter"
     },
     {
      "label": "Personlig info",
      "text": "Del aldrig telefonnummer, adresse eller adgangskode i chatten, hverken her eller privat"
     },
     {
      "label": "Vær sød",
      "text": "Husk at være sød og høflig over for alle i {chan}"
     },
     {
      "label": "Grimt sprog",
      "text": "Grimt sprog hører ikke til her, tak fordi du holder tonen god"
     },
     {
      "label": "Fremmede",
      "text": "Mød aldrig nogen, du har truffet på nettet, uden at en voksen ved det"
     }
    ]
   },
   {
    "category": "Hjælp",
    "items": [
     {
      "label": "Brug for hjælp",
      "text": "Har du brug for hjælp? Skriv i kanalen #help, så kommer en voksen og hjælper dig"
     },
     {
      "label": "Kom med",
      "text": "Du kan komme ind i en kanal ved at skrive /join og navnet, for eksempel /join #scandinavia"
     },
     {
      "label": "Kaldenavn",
      "text": "Vil du have et eget kaldenavn? Skriv /nick og det navn, du vil have, for eksempel /nick Ole"
     },
     {
      "label": "Registrere",
      "text": "Du kan registrere dit kaldenavn med /msg NickServ REGISTER adgangskode e-mail, men spørg en voksen først"
     },
     {
      "label": "Andet sprog",
      "text": "Vil du tale et andet sprog? Skriv /list for at se alle kanalerne"
     },
     {
      "label": "Spørgsmål",
      "text": "Har du et spørgsmål om ScoutLink? Se https://www.scoutlink.net eller spørg her i kanalen"
     }
    ]
   },
   {
    "category": "Hold snakken i gang",
    "items": [
     {
      "label": "Fortæl",
      "text": "Fortæl endelig lidt om din spejdergruppe, det vil vi gerne høre!"
     },
     {
      "label": "Hvor flot",
      "text": "Hvor flot! Fortæl mere :)"
     },
     {
      "label": "Hvad synes I",
      "text": "Hvad synes I andre? Alle er velkomne til at være med i snakken!"
     },
     {
      "label": "Stille",
      "text": "Det blev lidt stille her, hvad har I lavet i spejder på det seneste?"
     },
     {
      "label": "Godt klaret",
      "text": "Godt klaret, alle sammen, I er seje!"
     },
     {
      "label": "Tak",
      "text": "Tak fordi du er så rar at snakke med :)"
     }
    ]
   },
   {
    "category": "Farvel",
    "items": [
     {
      "label": "Farvel",
      "text": "Farvel og tak for snakken, kom endelig snart igen :)"
     },
     {
      "label": "Godnat",
      "text": "Godnat og sov godt!"
     },
     {
      "label": "Må gå",
      "text": "Jeg må desværre gå nu, god fornøjelse videre, alle sammen!"
     },
     {
      "label": "Vi ses",
      "text": "Vi ses snart! Hav en dejlig dag :)"
     },
     {
      "label": "Vær beredt",
      "text": "God tur videre, og vær beredt!"
     }
    ]
   }
  ],
  "sv": [
   {
    "category": "Hälsningar",
    "items": [
     {
      "label": "Välkommen",
      "text": "Välkommen till {chan}! Vad kul att du är här :)"
     },
     {
      "label": "Hej",
      "text": "Hej och hallå! Roligt att se dig här i {chan}"
     },
     {
      "label": "Ny här",
      "text": "Är du ny här? Fråga gärna vad som helst, vi hjälper dig :)"
     },
     {
      "label": "God dag",
      "text": "God dag, scoutkompisar! Hur mår ni idag?"
     },
     {
      "label": "Vad kul",
      "text": "Vad kul att du tittade in i {chan} idag!"
     },
     {
      "label": "Tillbaka",
      "text": "Välkommen tillbaka! Kul att se dig igen :)"
     }
    ]
   },
   {
    "category": "Regler",
    "items": [
     {
      "label": "Reglerna",
      "text": "Kom ihåg att läsa våra regler på https://www.scoutlink.net/rules"
     },
     {
      "label": "Säkerhet",
      "text": "Läs säkerhetsinformationen på https://www.scoutlink.net/safety/ innan du chattar"
     },
     {
      "label": "Personlig info",
      "text": "Dela aldrig telefonnummer, adress eller lösenord i chatten, varken här eller privat"
     },
     {
      "label": "Var snäll",
      "text": "Kom ihåg att vara snäll och artig mot alla i {chan}"
     },
     {
      "label": "Fult språk",
      "text": "Fult språk hör inte hemma här, tack för att du håller en bra ton"
     },
     {
      "label": "Främlingar",
      "text": "Träffa aldrig någon du bara känner från nätet utan att en vuxen vet om det"
     }
    ]
   },
   {
    "category": "Hjälp",
    "items": [
     {
      "label": "Behöver hjälp",
      "text": "Behöver du hjälp? Skriv i kanalen #help, så kommer en vuxen och hjälper dig"
     },
     {
      "label": "Gå med",
      "text": "Du går med i en kanal genom att skriva /join och namnet, till exempel /join #scandinavia"
     },
     {
      "label": "Smeknamn",
      "text": "Vill du ha ett eget smeknamn? Skriv /nick och namnet du vill ha, till exempel /nick Olle"
     },
     {
      "label": "Registrera",
      "text": "Du kan registrera ditt smeknamn med /msg NickServ REGISTER lösenord e-post, men fråga en vuxen först"
     },
     {
      "label": "Annat språk",
      "text": "Vill du prata ett annat språk? Skriv /list för att se alla kanaler"
     },
     {
      "label": "Fråga",
      "text": "Har du en fråga om ScoutLink? Titta på https://www.scoutlink.net eller fråga här i kanalen"
     }
    ]
   },
   {
    "category": "Håll samtalet igång",
    "items": [
     {
      "label": "Berätta",
      "text": "Berätta gärna lite om din scoutkår, det vill vi gärna höra!"
     },
     {
      "label": "Vad bra",
      "text": "Vad bra! Berätta mer :)"
     },
     {
      "label": "Vad tycker ni",
      "text": "Vad tycker ni andra? Alla får vara med i snacket!"
     },
     {
      "label": "Tyst",
      "text": "Det blev lite tyst här, vad har ni gjort på scouterna på sistone?"
     },
     {
      "label": "Bra jobbat",
      "text": "Bra jobbat allihop, ni är fantastiska!"
     },
     {
      "label": "Tack",
      "text": "Tack för att du är så trevlig att prata med :)"
     }
    ]
   },
   {
    "category": "Hej då",
    "items": [
     {
      "label": "Hej då",
      "text": "Hej då och tack för snacket, kom gärna tillbaka snart :)"
     },
     {
      "label": "Godnatt",
      "text": "Godnatt och sov gott!"
     },
     {
      "label": "Måste gå",
      "text": "Jag måste tyvärr gå nu, ha det kul allihop!"
     },
     {
      "label": "Vi ses",
      "text": "Vi ses snart! Ha en fin dag :)"
     },
     {
      "label": "Var redo",
      "text": "Ha en fin tur vidare, och var redo!"
     }
    ]
   }
  ],
  "en": [
   {
    "category": "Greetings",
    "items": [
     {
      "label": "Welcome",
      "text": "Welcome to {chan}! Great to have you here :)"
     },
     {
      "label": "Hello",
      "text": "Hello and hi! Nice to see you in {chan}"
     },
     {
      "label": "New here",
      "text": "Are you new here? Ask us anything, we are happy to help :)"
     },
     {
      "label": "Good day",
      "text": "Good day, fellow Scouts! How is everyone doing today?"
     },
     {
      "label": "Glad you came",
      "text": "So glad you popped into {chan} today!"
     },
     {
      "label": "Welcome back",
      "text": "Welcome back! Lovely to see you again :)"
     }
    ]
   },
   {
    "category": "Rules",
    "items": [
     {
      "label": "The rules",
      "text": "Please remember to read our rules at https://www.scoutlink.net/rules"
     },
     {
      "label": "Safety",
      "text": "Read the safety info at https://www.scoutlink.net/safety/ before you chat"
     },
     {
      "label": "Personal info",
      "text": "Never share your phone number, address or passwords in the chat, here or in private"
     },
     {
      "label": "Be kind",
      "text": "Please be kind and polite to everyone in {chan}"
     },
     {
      "label": "Bad language",
      "text": "Bad language does not belong here, thanks for keeping the chat friendly"
     },
     {
      "label": "Strangers",
      "text": "Never meet anyone you only know from the internet without a grown-up knowing"
     }
    ]
   },
   {
    "category": "Help",
    "items": [
     {
      "label": "Need help",
      "text": "Need help? Write in the channel #help and a grown-up will come and help you"
     },
     {
      "label": "Join a channel",
      "text": "You can join a channel by typing /join and its name, for example /join #english"
     },
     {
      "label": "Nickname",
      "text": "Want a nickname of your own? Type /nick and the name you want, for example /nick Sam"
     },
     {
      "label": "Register",
      "text": "You can register your nickname with /msg NickServ REGISTER password email, but ask a grown-up first"
     },
     {
      "label": "Other language",
      "text": "Want to chat in another language? Type /list to see all the channels"
     },
     {
      "label": "Question",
      "text": "Got a question about ScoutLink? Have a look at https://www.scoutlink.net or ask here in the channel"
     }
    ]
   },
   {
    "category": "Keep chatting",
    "items": [
     {
      "label": "Tell us",
      "text": "Tell us a bit about your Scout group, we would love to hear it!"
     },
     {
      "label": "Sounds great",
      "text": "That sounds great! Tell us more :)"
     },
     {
      "label": "What do you think",
      "text": "What do the rest of you think? Everyone is welcome to join in!"
     },
     {
      "label": "Quiet",
      "text": "It got a bit quiet in here, what have you been up to at Scouts lately?"
     },
     {
      "label": "Well done",
      "text": "Well done, everyone, you are awesome!"
     },
     {
      "label": "Thanks",
      "text": "Thank you for being so nice to talk to :)"
     }
    ]
   },
   {
    "category": "Goodbye",
    "items": [
     {
      "label": "Bye",
      "text": "Goodbye and thanks for the chat, come back soon :)"
     },
     {
      "label": "Good night",
      "text": "Good night and sleep well!"
     },
     {
      "label": "Have to go",
      "text": "I am afraid I have to go now, have fun, everyone!"
     },
     {
      "label": "See you",
      "text": "See you soon! Have a lovely day :)"
     },
     {
      "label": "Be prepared",
      "text": "Have a great trip, and be prepared!"
     }
    ]
   }
  ]
 },
 "shortcuts": [
  {
   "name": "rules",
   "action": "me",
   "text": "reminds people to read the ScoutLink rules at https://scoutlink.net/rules"
  },
  {
   "name": "regler",
   "action": "say",
   "text": "Husk å lese ScoutLink-reglene på https://scoutlink.net/rules"
  },
  {
   "name": "safety",
   "action": "say",
   "text": "Please remember to read the safety info at https://www.scoutlink.net/safety/"
  },
  {
   "name": "sikkerhet",
   "action": "say",
   "text": "Husk å lese sikkerhetsinformasjonen på https://www.scoutlink.net/safety/"
  }
 ],
 "autoreply": {
  "enabled": true,
  "exempt": [
   "ChanServ",
   "NickServ",
   "MemoServ",
   "OperServ",
   "BotServ",
   "HostServ",
   "Global"
  ],
  "lines": [
   "Hello {nick}! I normally don't reply to private messages. Try talking in the channel so more people can join in. If you need help, join #help (type /join #help) or tell me what you need help with.",
   "If you just want to chat, please use the channels instead of private messages (see https://www.scoutlink.net/rules/)"
  ]
 },
 "base_url": "https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download",
 "update_mode": "ask",
 "update_hours": 24,
 "starter_order": {
  "da": [
   "Aktivitet",
   "Tur",
   "Mad",
   "Turmad",
   "Mærke",
   "Spil",
   "Job",
   "Lejr",
   "Dyr",
   "Sang",
   "Bål",
   "Knob",
   "Gruppe",
   "Hobby",
   "Film",
   "Sport",
   "Natur",
   "Telt"
  ],
  "no": [
   "Aktivitet",
   "Tur",
   "Mat",
   "Turmat",
   "Merke",
   "Lek",
   "Jobb",
   "Leir",
   "Dyr",
   "Sang",
   "Bål",
   "Knute",
   "Gruppe",
   "Hobby",
   "Film",
   "Sport",
   "Natur",
   "Telt"
  ],
  "sv": [
   "Aktivitet",
   "Tur",
   "Mat",
   "Turmat",
   "Märke",
   "Spel",
   "Jobb",
   "Läger",
   "Djur",
   "Sång",
   "Eld",
   "Knop",
   "Kår",
   "Hobby",
   "Film",
   "Sport",
   "Natur",
   "Tält"
  ],
  "en": [
   "Activity",
   "Camping",
   "Food",
   "Badge",
   "Games",
   "Job",
   "Animal",
   "Song",
   "Campfire",
   "Knots",
   "Group",
   "Hobby",
   "Film",
   "Sport",
   "Nature",
   "Tent"
  ]
 }
}
__JSON__

my %pending;
my %replied;

sub lang_now {
    my $l = Irssi::settings_get_str('scoutlink_lang');
    return exists $DATA->{languages}{$l} ? $l : $DATA->{default_language};
}

sub t {
    my ($key, $lang) = @_;
    my $text = $DATA->{menu}{$lang // lang_now()}{$key};
    $text =~ s/\{minutes\}/$DATA->{kickban}{minutes}/g;
    return $text;
}

sub msg_t {
    my ($key, %v) = @_;
    my $text = $DATA->{messages}{lang_now()}{$key};
    for my $k (keys %v) { $text =~ s/\{$k\}/$v{$k}/g; }
    return $text;
}

sub say_me { Irssi::print("ScoutLink: $_[0]"); }

sub code {
    my ($c) = @_;
    return undef unless defined $c;
    return $c if exists $DATA->{languages}{$c};
    for my $l (keys %{ $DATA->{languages} }) {
        return $l if $DATA->{languages}{$l}{short} eq $c;
    }
    return undef;
}

sub find_by {
    my ($list, $id) = @_;
    for my $it (@$list) { return $it if $it->{id} eq $id; }
    return undef;
}

sub fill {
    my ($text, $nick, $chan) = @_;
    $text =~ s/\{nick\}/$nick/g;
    $text =~ s/\{chan\}/$chan/g;
    return $text;
}

sub send_cmd { my ($server, $line) = @_; $server->command($line); }

sub kick {
    my ($server, $chan, $nick, $text) = @_;
    send_cmd($server, "MSG ChanServ KICK $chan $nick $text");
}

sub ban_now {
    my ($server, $chan, $nick, $kind, $text, $minutes, $userhost) = @_;
    my ($user, $host) = split /\@/, $userhost, 2;
    my $mask = $kind eq 'ident' ? "*!$user\@$host" : "*!*\@$host";
    send_cmd($server, "MODE $chan +b $mask");
    kick($server, $chan, $nick, $text);
    return unless $minutes > 0;
    my $tag = $server->{tag};
    Irssi::timeout_add_once($minutes * 60 * 1000, sub {
        my $s = Irssi::server_find_tag($tag);
        $s->command("MODE $chan -b $mask") if $s;
    }, undef);
}

sub kickban {
    my ($server, $chan, $nick, $kind, $text, $minutes) = @_;
    $minutes = $DATA->{kickban}{minutes} unless defined $minutes;
    my $c = $server->channel_find($chan);
    my $n = $c ? $c->nick_find($nick) : undef;
    if ($n && $n->{host} && $n->{host} =~ /\@/) {
        ban_now($server, $chan, $nick, $kind, $text, $minutes, $n->{host});
        return;
    }
    $pending{ $server->{tag} . "\t" . lc $nick } = [$chan, $nick, $kind, $text, $minutes];
    $server->send_raw("USERHOST $nick");
}

sub on_302 {
    my ($server, $data) = @_;
    my (undef, $list) = split / :/, $data, 2;
    return unless defined $list;
    my $hit = 0;
    for my $entry (split ' ', $list) {
        my ($nick, $rest) = split /=/, $entry, 2;
        next unless defined $rest;
        $nick =~ s/\*$//;
        my $job = delete $pending{ $server->{tag} . "\t" . lc $nick };
        next unless $job;
        ban_now($server, @$job, substr($rest, 1));
        $hit = 1;
    }
    Irssi::signal_stop() if $hit;
}

sub parse_minutes {
    my ($w) = @_;
    return 0 if $w =~ /^(perm|permanent|0)$/i;
    return $w + 0 if $w =~ /^\d+$/ && $w > 0;
    return undef;
}

sub timed_ban {
    my ($server, $chan, $nick, $word, $rid) = @_;
    my $minutes = parse_minutes($word);
    return usage() unless defined $minutes;
    my $lang = lang_now();
    my $end = $DATA->{endings}{$lang}{ban};
    my $text = $end;
    if (length $rid) {
        my $r = find_by($DATA->{reasons}, $rid) or return usage();
        $text = fill($r->{kick}{$lang}, $nick, $chan) . " ( $end )";
    }
    if ($minutes == 0) {
        my $c = $server->channel_find($chan);
        return say_me(msg_t('ban_perm_ops')) unless $c && $c->{chanop};
    }
    return kickban($server, $chan, $nick, 'ident', $text, $minutes);
}

sub quick_list {
    my $lang = lang_now();
    my $ci = 0;
    for my $cat (@{ $DATA->{quickchat}{$lang} }) {
        $ci++;
        my $ii = 0;
        Irssi::print("  $ci $cat->{category}: " . join(', ', map { ++$ii . "=$_->{label}" } @{ $cat->{items} }));
    }
}

sub warn_user {
    my ($server, $r, $lang, $nick, $chan) = @_;
    my $body = fill($r->{warn}{$lang}, $nick, $chan);
    my $end = $DATA->{endings}{$lang}{rules};
    if ($r->{warn_pm}) {
        send_cmd($server, "MSG $nick $body ( $end )");
    } else {
        send_cmd($server, "MSG $chan $nick - $body ( $end )");
    }
}

sub usage {
    say_me("$VERSION: " . msg_t('help'));
    Irssi::print("  /w<reason><lang> <nick>   /k<reason><lang> <nick>   /kb<reason><lang> <nick>   /kbh<reason><lang> <nick>");
    Irssi::print("  /wo<lang> /ko<lang> /kbo<lang> /kbho<lang> <nick> <text>");
    Irssi::print("  /wc<id> /kc<id> <nick>   /sl start <lang> <nr> <nick>   /sl op|deop|voice|devoice <nick>");
    Irssi::print("  /slban <nick> <minutes|perm> [reason-id]   /sl quick [<lang>] <category> <nr>");
    Irssi::print("  /sl update   /sl autoreply   /sl lang <" . join('|', sort keys %{ $DATA->{languages} }) . ">   /sl version");
    Irssi::print("  " . msg_t('reasons') . ": " . join(', ', map { $_->{id} } @{ $DATA->{reasons} }));
    Irssi::print("  " . msg_t('langs') . ": " . join(', ', map { "$_ ($DATA->{languages}{$_}{short})" } sort keys %{ $DATA->{languages} }));
    Irssi::print("  wc/kc: " . join(', ', map { $_->{id} } @{ $DATA->{wrong_channel} }));
}

sub run {
    my ($server, $witem, @a) = @_;
    my $chan = ($witem && $witem->{type} eq 'CHANNEL') ? $witem->{name} : '';
    return usage() unless @a;
    my $act = lc shift @a;
    if ($act eq 'update') { return check_update(1); }
    if ($act eq 'version') { return say_me($VERSION); }
    if ($act eq 'autoreply') {
        my $on = !Irssi::settings_get_bool('scoutlink_autoreply');
        Irssi::settings_set_bool('scoutlink_autoreply', $on);
        return say_me(t('autoreply') . ' = ' . t($on ? 'on' : 'off'));
    }
    if ($act eq 'lang') {
        my $l = code($a[0]) or return usage();
        Irssi::settings_set_str('scoutlink_lang', $l);
        return say_me(t('language') . ' = ' . $DATA->{languages}{$l}{label});
    }
    return say_me('/connect') unless $server && $server->{connected};
    if ($act =~ /^(op|deop|voice|devoice)$/ && @a) {
        return send_cmd($server, 'MSG ChanServ ' . uc($act) . " $chan $a[0]");
    }
    if ($act =~ /^(warn|kick|kb|kbh)$/ && @a >= 3) {
        my ($r, $lang, $nick) = (find_by($DATA->{reasons}, $a[0]), code($a[1]), $a[2]);
        return usage() unless $r && $lang;
        return warn_user($server, $r, $lang, $nick, $chan) if $act eq 'warn';
        my $body = fill($r->{kick}{$lang}, $nick, $chan);
        return kick($server, $chan, $nick, "$body ( $DATA->{endings}{$lang}{rules} )") if $act eq 'kick';
        return kickban($server, $chan, $nick, $act eq 'kb' ? 'ident' : 'host', "$body ( $DATA->{endings}{$lang}{ban} )");
    }
    if ($act =~ /^(warno|kicko|kbo|kbho)$/ && @a >= 3) {
        my ($lang, $nick) = (code($a[0]), $a[1]);
        my $reason = join(' ', @a[2 .. $#a]);
        return usage() unless $lang && length $reason;
        return send_cmd($server, "MSG $chan $nick - $reason ( $DATA->{endings}{$lang}{rules} )") if $act eq 'warno';
        return kick($server, $chan, $nick, "$reason ( $DATA->{endings}{$lang}{rules} )") if $act eq 'kicko';
        return kickban($server, $chan, $nick, $act eq 'kbo' ? 'ident' : 'host', "$reason ( $DATA->{endings}{$lang}{ban} )");
    }
    if ($act =~ /^(wc|kc)$/ && @a >= 2) {
        my ($w, $nick) = (find_by($DATA->{wrong_channel}, $a[0]), $a[1]);
        return usage() unless $w;
        return send_cmd($server, "MSG $chan $nick - " . fill($w->{say}, $nick, $chan)) if $act eq 'wc';
        return kick($server, $chan, $nick, fill($w->{kick}, $nick, $chan));
    }
    if ($act eq 'ban' && @a >= 2) {
        return timed_ban($server, $chan, $a[0], $a[1], $a[2] // '');
    }
    if ($act eq 'quick') {
        return quick_list() if @a < 2;
        my $lang = @a > 2 ? (code($a[0]) or return usage()) : lang_now();
        my ($ci, $ii) = @a > 2 ? @a[1, 2] : @a[0, 1];
        my $cat = $DATA->{quickchat}{$lang}[$ci - 1] or return usage();
        my $item = $cat->{items}[$ii - 1] or return usage();
        (my $out = $item->{text}) =~ s/\{chan\}/$chan/g;
        return send_cmd($server, "MSG $chan $out");
    }
    if ($act eq 'start' && @a >= 3) {
        my $lang = code($a[0]) or return usage();
        my $map = $DATA->{starters}{$lang};
        my @keys = @{ $DATA->{starter_order}{$lang} };
        my $text = $map->{ $keys[$a[1] - 1] // '' } // return usage();
        return send_cmd($server, "MSG $chan $a[2], " . fill($text, $a[2], $chan));
    }
    usage();
}

sub alias {
    my ($name, $prefix, $takes_text) = @_;
    Irssi::command_bind($name, sub {
        my ($args, $server, $witem) = @_;
        my @w = split ' ', $args;
        return usage() if !@w || ($takes_text && @w < 2);
        run($server, $witem, @$prefix, @w);
    }, 'ScoutLink');
}

sub on_private {
    my ($server, $msg, $nick) = @_;
    my $ar = $DATA->{autoreply};
    return unless $ar->{enabled} && Irssi::settings_get_bool('scoutlink_autoreply');
    return if $msg =~ /^\x01/;
    my $key = $server->{tag} . "\t" . lc $nick;
    return if $replied{$key} || grep { lc $_ eq lc $nick } @{ $ar->{exempt} };
    $replied{$key} = 1;
    for my $line (@{ $ar->{lines} }) {
        (my $out = $line) =~ s/\{nick\}/$nick/g;
        $server->command("MSG $nick $out");
    }
}

sub version_num {
    my ($v) = @_;
    $v //= '';
    $v =~ s/^\s*v//;
    my @p = (split(/\./, $v), 0, 0, 0);
    return sprintf('%05d%05d%05d', map { /^(\d+)/ ? $1 : 0 } @p[0 .. 2]);
}

# NO: Henter i en egen prosess, så irssi ikke fryser mens nettet er tregt.
# EN: Downloads in a child process, so irssi does not freeze on a slow network.
sub fetch {
    my ($url, $done) = @_;
    pipe(my $r, my $w) or return $done->(undef);
    my $pid = fork();
    return $done->(undef) unless defined $pid;
    if (!$pid) {
        close $r;
        my $body;
        eval {
            require HTTP::Tiny;
            if (HTTP::Tiny->can_ssl) {
                my $res = HTTP::Tiny->new(timeout => 20, agent => 'ScoutLink-irssi')->get($url);
                $body = $res->{content} if $res->{success};
            } elsif (open(my $c, '-|', 'curl', '-fsSL', '--max-time', '20', $url)) {
                # NO: Uten IO::Socket::SSL kan ikke Perl hente https, så vi bruker curl.
                # EN: Without IO::Socket::SSL Perl cannot fetch https, so use curl.
                local $/;
                my $out = <$c>;
                $body = $out if close($c);
            }
        };
        print $w (defined $body ? "OK\n$body" : "ERR\n");
        close $w;
        POSIX::_exit(0);
    }
    close $w;
    Irssi::pidwait_add($pid);
    my $buf = '';
    my $tag;
    $tag = Irssi::input_add(fileno($r), Irssi::INPUT_READ, sub {
        my $n = sysread($r, my $chunk, 65536);
        if ($n) { $buf .= $chunk; return; }
        Irssi::input_remove($tag);
        close $r;
        my ($state, $body) = split /\n/, $buf, 2;
        $done->(($state // '') eq 'OK' ? $body : undef);
    }, undef);
}

sub script_path { return Irssi::get_irssi_dir() . '/scripts/scoutlink.pl'; }

sub check_update {
    my ($manual) = @_;
    fetch("$DATA->{base_url}/version.txt", sub {
        my ($latest) = @_;
        if (!defined $latest || $latest !~ /\d/) {
            say_me(t('update_failed')) if $manual;
            return;
        }
        $latest =~ s/\s+//g;
        if (version_num($latest) gt version_num($VERSION)) {
            if ($manual || $DATA->{update_mode} eq 'auto') {
                install_update($latest);
            } else {
                say_me(msg_t('update_ready', new => $latest, old => $VERSION));
            }
        } elsif ($manual) {
            say_me("$VERSION: " . t('up_to_date'));
        }
    });
}

sub install_update {
    my ($latest) = @_;
    fetch("$DATA->{base_url}/scoutlink.pl", sub {
        my ($body) = @_;
        if (!defined $body || $body !~ /our %IRSSI/) {
            say_me(msg_t('update_broken'));
            return;
        }
        my $path = script_path();
        if (open(my $fh, '>:raw', "$path.tmp")) {
            print $fh $body;
            close $fh;
            rename("$path.tmp", $path);
            say_me(msg_t('updated', new => $latest));
            Irssi::timeout_add_once(500, sub { Irssi::command('script load scoutlink') }, undef);
        } else {
            say_me(msg_t('update_broken'));
        }
    });
}

Irssi::settings_add_str('scoutlink', 'scoutlink_lang', $DATA->{default_language});
Irssi::settings_add_bool('scoutlink', 'scoutlink_autoreply', $DATA->{autoreply}{enabled} ? 1 : 0);

Irssi::command_bind('sl', sub {
    my ($args, $server, $witem) = @_;
    run($server, $witem, split ' ', $args);
}, 'ScoutLink');

for my $lang (keys %{ $DATA->{languages} }) {
    my $s = $DATA->{languages}{$lang}{short};
    for my $r (@{ $DATA->{reasons} }) {
        my $id = $r->{id};
        alias("w$id$s", ['warn', $id, $lang]);
        alias("k$id$s", ['kick', $id, $lang]);
        alias("kb$id$s", ['kb', $id, $lang]);
        alias("kbh$id$s", ['kbh', $id, $lang]);
    }
    alias("wo$s", ['warno', $lang], 1);
    alias("ko$s", ['kicko', $lang], 1);
    alias("kbo$s", ['kbo', $lang], 1);
    alias("kbho$s", ['kbho', $lang], 1);
}
alias('slban', ['ban'], 1);
for my $w (@{ $DATA->{wrong_channel} }) {
    alias("wc$w->{id}", ['wc', $w->{id}]);
    alias("kc$w->{id}", ['kc', $w->{id}]);
}
for my $sc (@{ $DATA->{shortcuts} }) {
    my ($action, $text) = ($sc->{action}, $sc->{text});
    Irssi::command_bind($sc->{name}, sub {
        my ($args, $server, $witem) = @_;
        return unless $witem && $witem->{type} eq 'CHANNEL';
        (my $out = $text) =~ s/\{chan\}/$witem->{name}/g;
        $witem->command(($action eq 'me' ? 'ME ' : 'SAY ') . $out);
    }, 'ScoutLink');
}

Irssi::signal_add('event 302', \&on_302);
Irssi::signal_add('message private', \&on_private);
Irssi::timeout_add($DATA->{update_hours} * 3600 * 1000, sub { check_update(0) }, undef);
Irssi::timeout_add_once(30 * 1000, sub { check_update(0) }, undef);
say_me("$VERSION " . msg_t('loaded_cmd'));
