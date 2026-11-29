# NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.
# SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.
# DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.
# EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.
__module_name__ = "ScoutLink"
__module_version__ = '0.0.4'
__module_description__ = "ScoutLink Scandinavia ChanOp and IRCop tools"

import json
import os
import threading
import urllib.request

try:
    import hexchat
except ImportError:
    import zoitechat as hexchat

DATA = {'default_language': 'no',
 'languages': {'da': {'label': 'Dansk', 'short': 'd'},
               'no': {'label': 'Norsk', 'short': 'n'},
               'sv': {'label': 'Svenska', 'short': 's'},
               'en': {'label': 'English', 'short': 'e'}},
 'menu': {'da': {'root': 'ScoutLink',
                 'warn': 'Advar',
                 'kick': 'Kick',
                 'ban': 'Ban {minutes} min',
                 'ban_wide': 'Hele adressen (*!*@host)',
                 'other': 'Egen grund...',
                 'other_prompt': 'Grund',
                 'wrong': 'Forkert kanal',
                 'chat': 'Start en snak',
                 'chanserv': 'ChanServ',
                 'ircop': 'IRCop',
                 'languages': 'Andet sprog',
                 'settings': 'Indstillinger',
                 'language': 'Sprog',
                 'ircop_toggle': 'IRCop-menu',
                 'autoreply': 'Autosvar',
                 'update': 'Søg efter opdatering',
                 'version': 'Version',
                 'up_to_date': 'du har den nyeste version',
                 'update_failed': 'kunne ikke søge efter opdateringer',
                 'on': 'til',
                 'off': 'fra'},
          'no': {'root': 'ScoutLink',
                 'warn': 'Advar',
                 'kick': 'Kick',
                 'ban': 'Ban {minutes} min',
                 'ban_wide': 'Hele adressen (*!*@host)',
                 'other': 'Egen grunn...',
                 'other_prompt': 'Grunn',
                 'wrong': 'Feil kanal',
                 'chat': 'Start en prat',
                 'chanserv': 'ChanServ',
                 'ircop': 'IRCop',
                 'languages': 'Annet språk',
                 'settings': 'Innstillinger',
                 'language': 'Språk',
                 'ircop_toggle': 'IRCop-meny',
                 'autoreply': 'Autosvar',
                 'update': 'Se etter oppdatering',
                 'version': 'Versjon',
                 'up_to_date': 'du har nyeste versjon',
                 'update_failed': 'kunne ikke se etter oppdateringer',
                 'on': 'på',
                 'off': 'av'},
          'sv': {'root': 'ScoutLink',
                 'warn': 'Varna',
                 'kick': 'Kicka',
                 'ban': 'Banna {minutes} min',
                 'ban_wide': 'Hela adressen (*!*@host)',
                 'other': 'Egen anledning...',
                 'other_prompt': 'Anledning',
                 'wrong': 'Fel kanal',
                 'chat': 'Starta ett samtal',
                 'chanserv': 'ChanServ',
                 'ircop': 'IRCop',
                 'languages': 'Annat språk',
                 'settings': 'Inställningar',
                 'language': 'Språk',
                 'ircop_toggle': 'IRCop-meny',
                 'autoreply': 'Autosvar',
                 'update': 'Sök efter uppdatering',
                 'version': 'Version',
                 'up_to_date': 'du har den senaste versionen',
                 'update_failed': 'kunde inte söka efter uppdateringar',
                 'on': 'på',
                 'off': 'av'},
          'en': {'root': 'ScoutLink',
                 'warn': 'Warn',
                 'kick': 'Kick',
                 'ban': 'Ban {minutes} min',
                 'ban_wide': 'Whole address (*!*@host)',
                 'other': 'Own reason...',
                 'other_prompt': 'Reason',
                 'wrong': 'Wrong channel',
                 'chat': 'Start a chat',
                 'chanserv': 'ChanServ',
                 'ircop': 'IRCop',
                 'languages': 'Other language',
                 'settings': 'Settings',
                 'language': 'Language',
                 'ircop_toggle': 'IRCop menu',
                 'autoreply': 'Auto reply',
                 'update': 'Check for update',
                 'version': 'Version',
                 'up_to_date': 'you have the newest version',
                 'update_failed': 'could not check for updates',
                 'on': 'on',
                 'off': 'off'}},
 'messages': {'da': {'loaded_cmd': 'er klar - skriv /sl for hjælp',
                     'loaded': 'er klar - højreklik på et nick, eller skriv /sl',
                     'help': 'højreklik på et nick, eller skriv:',
                     'reasons': 'grunde',
                     'langs': 'sprog',
                     'update_ready': '{new} er klar (du har {old}). Skriv /sl update for at opdatere.',
                     'updated': 'opdateret til {new}, indlæser igen',
                     'update_broken': 'opdateringen mislykkedes',
                     'ircop_off': 'IRCop-menuen er slået fra (/sl ircop)',
                     'retry': 'prøv igen om et sekund',
                     'old_mirc': 'mIRC 7.56 eller nyere skal bruges til opdateringer'},
              'no': {'loaded_cmd': 'er klar - skriv /sl for hjelp',
                     'loaded': 'er klar - høyreklikk på et nick, eller skriv /sl',
                     'help': 'høyreklikk på et nick, eller skriv:',
                     'reasons': 'årsaker',
                     'langs': 'språk',
                     'update_ready': '{new} er klar (du har {old}). Skriv /sl update for å oppdatere.',
                     'updated': 'oppdatert til {new}, laster inn på nytt',
                     'update_broken': 'oppdateringen feilet',
                     'ircop_off': 'IRCop-menyen er av (/sl ircop)',
                     'retry': 'prøv igjen om et sekund',
                     'old_mirc': 'mIRC 7.56 eller nyere trengs for oppdateringer'},
              'sv': {'loaded_cmd': 'är redo - skriv /sl för hjälp',
                     'loaded': 'är redo - högerklicka på ett nick, eller skriv /sl',
                     'help': 'högerklicka på ett nick, eller skriv:',
                     'reasons': 'anledningar',
                     'langs': 'språk',
                     'update_ready': '{new} finns (du har {old}). Skriv /sl update för att uppdatera.',
                     'updated': 'uppdaterad till {new}, laddar om',
                     'update_broken': 'uppdateringen misslyckades',
                     'ircop_off': 'IRCop-menyn är avstängd (/sl ircop)',
                     'retry': 'försök igen om en sekund',
                     'old_mirc': 'mIRC 7.56 eller nyare behövs för uppdateringar'},
              'en': {'loaded_cmd': 'is ready - type /sl for help',
                     'loaded': 'is ready - right-click a nick, or type /sl',
                     'help': 'right-click a nick, or type:',
                     'reasons': 'reasons',
                     'langs': 'languages',
                     'update_ready': '{new} is out (you have {old}). Type /sl update to update.',
                     'updated': 'updated to {new}, reloading',
                     'update_broken': 'the update failed',
                     'ircop_off': 'the IRCop menu is off (/sl ircop)',
                     'retry': 'try again in a second',
                     'old_mirc': 'mIRC 7.56 or newer is needed for updates'}},
 'endings': {'da': {'rules': 'Læs vores regler på www.scoutlink.net/rules',
                    'ban': 'For mere information, se www.scoutlink.net/banned'},
             'no': {'rules': 'Les reglene våre på www.scoutlink.net/rules',
                    'ban': 'For mer informasjon, se www.scoutlink.net/banned'},
             'sv': {'rules': 'Läs reglerna på www.scoutlink.net/rules',
                    'ban': 'För mer information, se www.scoutlink.net/banned'},
             'en': {'rules': 'Read our rules at www.scoutlink.net/rules',
                    'ban': 'For more information go to www.scoutlink.net/banned'}},
 'kickban': {'minutes': 10},
 'reasons': [{'id': 'swear',
              'label': {'da': 'Bande', 'no': 'Banning', 'sv': 'Svordomar', 'en': 'Swearing'},
              'warn': {'da': 'Vær venlig at lade være med at bande.',
                       'no': 'Vær så snill og IKKE bann!',
                       'sv': 'Svär inte här.',
                       'en': 'Please do NOT swear in here.'},
              'kick': {'da': 'Det er ikke tilladt at bande på ScoutLink!',
                       'no': 'Stygt språk er ikke tillatt i kanalen!',
                       'sv': 'Det är inte tillåtet att svära på ScoutLink!',
                       'en': 'No swearing allowed on ScoutLink!'},
              'warn_pm': False},
             {'id': 'spam',
              'label': {'da': 'Spam', 'no': 'Spam', 'sv': 'Spam', 'en': 'Spam'},
              'warn': {'da': 'Vær venlig ikke at floode.',
                       'no': 'Ikke flood kanalen! (ikke send masse unødvendige meldinger)',
                       'sv': 'Översvämma inte kanalen med skräp och struntprat.',
                       'en': "Please don't flood the channel with rubbish."},
              'kick': {'da': 'Vær venlig ikke at floode kanalen.',
                       'no': 'Ikke flood kanalen!',
                       'sv': 'Översvämma inte kanalen med skräp och struntprat.',
                       'en': "Please don't flood the channel with rubbish."},
              'warn_pm': False},
             {'id': 'caps',
              'label': {'da': 'Store bogstaver',
                        'no': 'Store bokstaver',
                        'sv': 'Versaler',
                        'en': 'Caps lock'},
              'warn': {'da': 'Brug ikke store bogstaver! - det er som at RÅBE!',
                       'no': 'Ikke bruk store bokstaver - det regnes som ROPING!',
                       'sv': 'Använd inte stora bokstäver - det räknas som att skrika och det gör ont i '
                             'öronen!',
                       'en': "Please don't use capital letters - it counts as SHOUTING and it hurts our "
                             'ears!'},
              'kick': {'da': 'Brug ikke store bogstaver - det er som at RÅBE!',
                       'no': 'Ikke bruk store bokstaver! Det regnes som ROPING!',
                       'sv': 'Använd inte stora bokstäver - det räknas som att SKRIKA!',
                       'en': "Don't use capital letters - it counts as SHOUTING!"},
              'warn_pm': False},
             {'id': 'date',
              'label': {'da': 'Dating', 'no': 'Dating', 'sv': 'Dejting', 'en': 'Dating'},
              'warn': {'da': 'ScoutLink er en spejderchat - IKKE et sted at finde en kæreste.',
                       'no': 'ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste.',
                       'sv': 'ScoutLink är en scoutchatt - INTE ett ställe att dejta på!',
                       'en': 'ScoutLink is a scout chat - NOT a dating service.'},
              'kick': {'da': 'ScoutLink er en spejderchat - IKKE en datingside.',
                       'no': 'ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste.',
                       'sv': 'ScoutLink är en scoutchatt - INTE ett ställe att dejta på!',
                       'en': 'ScoutLink is a scout chat - NOT a dating service.'},
              'warn_pm': False},
             {'id': 'nick',
              'label': {'da': 'Grimt nick', 'no': 'Stygt nick', 'sv': 'Fult nick', 'en': 'Bad nick'},
              'warn_pm': True,
              'warn': {'da': 'Dit nick er upassende for ScoutLink. Skift det med kommandoen /nick nytnick, '
                             'hvor du erstatter nytnick med dit NYE nick.',
                       'no': 'Nicket ditt er upassende for ScoutLink. Bytt det med kommandoen /nick '
                             'nyttnick, der du bytter ut nyttnick med det NYE nicket ditt.',
                       'sv': 'Ditt nick är olämpligt för ScoutLink. Byt det med kommandot /nick nyttnick, '
                             'där du byter ut nyttnick mot ditt NYA nick.',
                       'en': 'Your nick is not suitable for ScoutLink. Please change it with the command '
                             '/nick newnick, replacing newnick with your NEW nick.'},
              'kick': {'da': 'Dit nick er upassende for ScoutLink. Skift det venligst!',
                       'no': 'Nicket ditt er upassende. Vennligst bytt det!',
                       'sv': 'Ditt nick är olämpligt för ScoutLink. Byt det, tack!',
                       'en': 'Your nick is not suitable for ScoutLink. Please change it!'}}],
 'wrong_channel': [{'id': 'eng',
                    'label': '#english',
                    'say': 'If you want to write in English, please /part {chan} and /join #english',
                    'kick': 'If you want to write in English, please /join #english'},
                   {'id': 'esp',
                    'label': '#espanol',
                    'say': 'Si quieres hablar en español, escribe /part {chan} y /join #espanol',
                    'kick': 'Si quieres hablar en español, escribe /join #espanol'},
                   {'id': 'fra',
                    'label': '#francais',
                    'say': 'Pour parler en français, tapez /part {chan} puis /join #francais. Merci !',
                    'kick': 'Pour parler en français, tapez /join #francais. Merci !'},
                   {'id': 'deu',
                    'label': '#deutsch',
                    'say': 'Wenn du Deutsch schreiben möchtest, tippe bitte /part {chan} und /join #deutsch',
                    'kick': 'Wenn du Deutsch schreiben möchtest, tippe bitte /join #deutsch'},
                   {'id': 'por',
                    'label': '#portuguese',
                    'say': 'Se você quer falar português, por favor digite /part {chan} e /join #portuguese',
                    'kick': 'Se você quer falar português, por favor digite /join #portuguese'},
                   {'id': 'ita',
                    'label': '#italiano',
                    'say': 'Se vuoi parlare italiano, scrivi /part {chan} e /join #italiano',
                    'kick': 'Se vuoi parlare italiano, scrivi /join #italiano'},
                   {'id': 'scada',
                    'label': '#scandinavia (dk)',
                    'say': 'Hvis du vil skrive på dansk, så skriv /part {chan} og /join #scandinavia',
                    'kick': 'Hvis du vil skrive på dansk, så skriv /join #scandinavia'},
                   {'id': 'scano',
                    'label': '#scandinavia (no)',
                    'say': 'Hvis du vil skrive på norsk, vennligst skriv /part {chan} og /join #scandinavia',
                    'kick': 'Hvis du vil skrive på norsk, vennligst skriv /join #scandinavia'},
                   {'id': 'scasv',
                    'label': '#scandinavia (se)',
                    'say': 'Om du vill prata svenska, vänligen skriv /part {chan} och /join #scandinavia',
                    'kick': 'Om du vill prata svenska, vänligen skriv /join #scandinavia'},
                   {'id': 'chi',
                    'label': '#chinese',
                    'say': '如果你想说中文，请输入 /part {chan} 然后 /join #chinese',
                    'kick': '如果你想说中文，请输入 /join #chinese'},
                   {'id': 'dut',
                    'label': '#dutch',
                    'say': 'Als je Nederlands wilt praten, typ /part {chan} en /join #dutch',
                    'kick': 'Als je Nederlands wilt praten, typ /join #dutch'},
                   {'id': 'int',
                    'label': '#international',
                    'say': 'The only languages allowed in {chan} are Norwegian, Danish and Swedish. To chat '
                           'in another language, please /part {chan} and /join #international',
                    'kick': 'The only languages allowed in {chan} are Norwegian, Danish and Swedish. To chat '
                            'in another language, please /join #international'}],
 'starters': {'da': {'Aktivitet': 'hvad synes du er den sjoveste spejderaktivitet?',
                     'Tur': 'hvornår var du sidst på spejdertur? :)',
                     'Mad': 'hvad er din yndlingsmad?',
                     'Turmad': 'hvad er det bedste du har lavet over bål?',
                     'Mærke': 'hvilket aktivitetsmærke er dit yndlingsmærke?',
                     'Spil': 'hvilken leg er din yndlingsleg til spejder?',
                     'Job': 'hvad vil du arbejde med, når du bliver stor?',
                     'Lejr': 'har du været på spejderlejr? Hvad er det bedste ved at være på lejr?',
                     'Dyr': 'hvad er dit yndlingsdyr?',
                     'Sang': 'hvad er din yndlingssang at synge ved bålet?',
                     'Bål': 'hvad kan du bedst lide at lave ved bålet?',
                     'Knob': 'hvilket knob er du bedst til?',
                     'Gruppe': 'hvad hedder din spejdergruppe, og hvor ligger den?',
                     'Hobby': 'hvad kan du allerbedst lide at lave i din fritid?',
                     'Film': 'hvilken film har du set for nylig, som du kan anbefale?',
                     'Sport': 'dyrker du nogen sport ved siden af spejder?',
                     'Natur': 'hvad er det flotteste sted, du har været i naturen?',
                     'Telt': 'har du sovet i telt? Hvordan gik det? :)'},
              'no': {'Aktivitet': 'hva synes du er den aller artigste speideraktiviteten?',
                     'Tur': 'når var du sist på speidertur? :)',
                     'Mat': 'hva er din favorittmat?',
                     'Turmat': 'hva er det beste du har laget på bål?',
                     'Merke': 'hvilket aktivitetsmerke er ditt favorittmerke?',
                     'Lek': 'hvilken lek er din favorittlek i speideren?',
                     'Jobb': 'hva har du lyst til å jobbe med når du blir stor?',
                     'Leir': 'har du vært på speiderleir? Hva er det beste med å være på leir?',
                     'Dyr': 'hva er ditt favorittdyr?',
                     'Sang': 'hvilken sang liker du best å synge rundt bålet?',
                     'Bål': 'hva liker du best å gjøre ved bålet?',
                     'Knute': 'hvilken knute er du best på?',
                     'Gruppe': 'hva heter speidergruppa di, og hvor holder dere til?',
                     'Hobby': 'hva liker du aller best å gjøre på fritida?',
                     'Film': 'hvilken film har du sett i det siste som du kan anbefale?',
                     'Sport': 'driver du med noe sport ved siden av speideren?',
                     'Natur': 'hva er det fineste stedet du har vært i naturen?',
                     'Telt': 'har du sovet i telt? Hvordan gikk det? :)'},
              'sv': {'Aktivitet': 'vad tycker du är den roligaste scoutaktiviteten?',
                     'Tur': 'när var du senast på hajk? :)',
                     'Mat': 'vad är din favoritmat?',
                     'Turmat': 'vad är det godaste du har lagat över lägereld?',
                     'Märke': 'vilket aktivitetsmärke är ditt favoritmärke?',
                     'Spel': 'vilken lek är din favoritlek på scouterna?',
                     'Jobb': 'vad vill du jobba med när du blir stor?',
                     'Läger': 'har du varit på scoutläger? Vad är det bästa med att vara på läger?',
                     'Djur': 'vilket är ditt favoritdjur?',
                     'Sång': 'vilken sång tycker du bäst om att sjunga vid lägerelden?',
                     'Eld': 'vad tycker du är roligast att göra vid lägerelden?',
                     'Knop': 'vilken knop är du bäst på?',
                     'Kår': 'vad heter din scoutkår, och var håller ni till?',
                     'Hobby': 'vad gör du helst på fritiden?',
                     'Film': 'vilken film har du sett på sistone som du kan rekommendera?',
                     'Sport': 'håller du på med någon sport vid sidan av scouterna?',
                     'Natur': 'vilket är det finaste stället du har varit på i naturen?',
                     'Tält': 'har du sovit i tält? Hur gick det? :)'},
              'en': {'Activity': 'what is your favourite Scouting activity?',
                     'Camping': 'when did you last go camping? :)',
                     'Food': 'what is your favourite food?',
                     'Badge': 'what is your favourite Scout badge?',
                     'Games': 'what is your favourite game to play at Scouts?',
                     'Job': "what job do you want to do when you're older?",
                     'Animal': 'what is your favourite animal?',
                     'Song': 'what is your favourite song to sing round the campfire?',
                     'Campfire': 'what do you like best to do at the campfire?',
                     'Knots': 'which knot are you best at?',
                     'Group': 'what is your Scout group called, and where is it based?',
                     'Hobby': 'what do you like doing most in your free time?',
                     'Film': 'seen any good films lately that you can recommend?',
                     'Sport': 'do you do any sport besides Scouting?',
                     'Nature': 'what is the most beautiful place you have been in nature?',
                     'Tent': 'have you slept in a tent? How did it go? :)'}},
 'shortcuts': [{'name': 'rules',
                'action': 'me',
                'text': 'reminds people to read the ScoutLink rules at https://scoutlink.net/rules'},
               {'name': 'regler',
                'action': 'say',
                'text': 'Husk å lese ScoutLink-reglene på https://scoutlink.net/rules'},
               {'name': 'safety',
                'action': 'say',
                'text': 'Please remember to read the safety info at https://www.scoutlink.net/safety/'},
               {'name': 'sikkerhet',
                'action': 'say',
                'text': 'Husk å lese sikkerhetsinformasjonen på https://www.scoutlink.net/safety/'}],
 'autoreply': {'enabled': True,
               'exempt': ['ChanServ', 'NickServ', 'MemoServ', 'OperServ', 'BotServ', 'HostServ', 'Global'],
               'lines': ["Hello {nick}! I normally don't reply to private messages. Try talking in the "
                         'channel so more people can join in. If you need help, join #help (type /join '
                         '#help) or tell me what you need help with.',
                         'If you just want to chat, please use the channels instead of private messages (see '
                         'https://www.scoutlink.net/rules/)']},
 'ircop': [{'label': 'Modus',
            'children': [{'label': 'Admin',
                          'raw': 'MODE {chan} +a {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 0},
                         {'label': 'De-admin',
                          'raw': 'MODE {chan} -a {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 1},
                         {'label': 'Op',
                          'raw': 'MODE {chan} +o {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 2},
                         {'label': 'Deop',
                          'raw': 'MODE {chan} -o {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 3},
                         {'label': 'Voice',
                          'raw': 'MODE {chan} +v {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 4},
                         {'label': 'Devoice',
                          'raw': 'MODE {chan} -v {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 5}]},
           {'label': 'Bruker',
            'children': [{'label': 'Whois',
                          'raw': 'WHOIS {nick} {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 6},
                         {'label': 'Userip', 'raw': 'USERIP {nick}', 'ask': None, 'mask': None, 'index': 7},
                         {'label': 'Check', 'raw': 'CHECK {nick}', 'ask': None, 'mask': None, 'index': 8},
                         {'label': 'SAJoin',
                          'raw': 'SAJOIN {nick} {ask}',
                          'ask': 'Flytt til kanal',
                          'mask': None,
                          'index': 9},
                         {'label': 'SAPart',
                          'raw': 'SAPART {nick} {chan} :Moved by {me}',
                          'ask': None,
                          'mask': None,
                          'index': 10},
                         {'label': 'Sanick',
                          'raw': 'SANICK {nick} {ask}',
                          'ask': 'Nytt nick',
                          'mask': None,
                          'index': 11},
                         {'label': 'Nicklock',
                          'raw': 'NICKLOCK {nick} {ask}',
                          'ask': 'Nytt nick',
                          'mask': None,
                          'index': 12},
                         {'label': 'Nickunlock',
                          'raw': 'NICKUNLOCK {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 13},
                         {'label': 'NS sendpass',
                          'raw': 'PRIVMSG NickServ :SENDPASS {nick}',
                          'ask': None,
                          'mask': None,
                          'index': 14}]},
           {'label': 'Kanal',
            'children': [{'label': 'Registrer',
                          'raw': 'PRIVMSG ChanServ :REGISTER {chan}',
                          'ask': None,
                          'mask': None,
                          'index': 15},
                         {'label': 'Chaninfo',
                          'raw': 'PRIVMSG ChanServ :INFO {chan}',
                          'ask': None,
                          'mask': None,
                          'index': 16},
                         {'label': 'Invite only',
                          'raw': 'MODE {chan} +i',
                          'ask': None,
                          'mask': None,
                          'index': 17},
                         {'label': 'Fjern invite only',
                          'raw': 'MODE {chan} -i',
                          'ask': None,
                          'mask': None,
                          'index': 18},
                         {'label': 'Moderert',
                          'raw': 'MODE {chan} +m',
                          'ask': None,
                          'mask': None,
                          'index': 19},
                         {'label': 'Fjern moderert',
                          'raw': 'MODE {chan} -m',
                          'ask': None,
                          'mask': None,
                          'index': 20},
                         {'label': 'Flood 4-3',
                          'raw': 'MODE {chan} +f 4:3',
                          'ask': None,
                          'mask': None,
                          'index': 21},
                         {'label': 'Flood 5-2',
                          'raw': 'MODE {chan} +f 5:2',
                          'ask': None,
                          'mask': None,
                          'index': 22},
                         {'label': 'Fjern flood',
                          'raw': 'MODE {chan} -f',
                          'ask': None,
                          'mask': None,
                          'index': 23},
                         {'label': 'Userlimit 40',
                          'raw': 'MODE {chan} +l 40',
                          'ask': None,
                          'mask': None,
                          'index': 24},
                         {'label': 'Userlimit 80',
                          'raw': 'MODE {chan} +l 80',
                          'ask': None,
                          'mask': None,
                          'index': 25},
                         {'label': 'Fjern userlimit',
                          'raw': 'MODE {chan} -l',
                          'ask': None,
                          'mask': None,
                          'index': 26},
                         {'label': 'Topiclock på',
                          'raw': 'PRIVMSG ChanServ :SET {chan} TOPICLOCK ON',
                          'ask': None,
                          'mask': None,
                          'index': 27},
                         {'label': 'Topiclock av',
                          'raw': 'PRIVMSG ChanServ :SET {chan} TOPICLOCK OFF',
                          'ask': None,
                          'mask': None,
                          'index': 28},
                         {'label': 'Endre topic',
                          'raw': 'PRIVMSG ChanServ :TOPIC {chan} {ask}',
                          'ask': 'Ny topic',
                          'mask': None,
                          'index': 29}]},
           {'label': 'Gline (ident@host)',
            'children': [{'label': 'Swearing',
                          'children': [{'label': '1h',
                                        'raw': 'GLINE {uh_ident} 1h :Swearing in {chan}',
                                        'ask': None,
                                        'mask': 'ui',
                                        'index': 30},
                                       {'label': '1d',
                                        'raw': 'GLINE {uh_ident} 1d :Swearing in {chan}',
                                        'ask': None,
                                        'mask': 'ui',
                                        'index': 31},
                                       {'label': '7d',
                                        'raw': 'GLINE {uh_ident} 7d :Swearing in {chan}',
                                        'ask': None,
                                        'mask': 'ui',
                                        'index': 32}]},
                         {'label': 'Flooding',
                          'children': [{'label': '1h',
                                        'raw': 'GLINE {uh_ident} 1h :Flooding in {chan}',
                                        'ask': None,
                                        'mask': 'ui',
                                        'index': 33},
                                       {'label': '1d',
                                        'raw': 'GLINE {uh_ident} 1d :Flooding in {chan}',
                                        'ask': None,
                                        'mask': 'ui',
                                        'index': 34},
                                       {'label': '7d',
                                        'raw': 'GLINE {uh_ident} 7d :Flooding in {chan}',
                                        'ask': None,
                                        'mask': 'ui',
                                        'index': 35}]},
                         {'label': 'Annen grunn',
                          'children': [{'label': '1h',
                                        'raw': 'GLINE {uh_ident} 1h :{ask}',
                                        'ask': 'Grunn',
                                        'mask': 'ui',
                                        'index': 36},
                                       {'label': '1d',
                                        'raw': 'GLINE {uh_ident} 1d :{ask}',
                                        'ask': 'Grunn',
                                        'mask': 'ui',
                                        'index': 37},
                                       {'label': '7d',
                                        'raw': 'GLINE {uh_ident} 7d :{ask}',
                                        'ask': 'Grunn',
                                        'mask': 'ui',
                                        'index': 38}]}]},
           {'label': 'Gline (*@host)',
            'children': [{'label': 'Swearing',
                          'children': [{'label': '1h',
                                        'raw': 'GLINE {uh_host} 1h :Swearing in {chan}',
                                        'ask': None,
                                        'mask': 'uh',
                                        'index': 39},
                                       {'label': '1d',
                                        'raw': 'GLINE {uh_host} 1d :Swearing in {chan}',
                                        'ask': None,
                                        'mask': 'uh',
                                        'index': 40},
                                       {'label': '7d',
                                        'raw': 'GLINE {uh_host} 7d :Swearing in {chan}',
                                        'ask': None,
                                        'mask': 'uh',
                                        'index': 41}]},
                         {'label': 'Flooding',
                          'children': [{'label': '1h',
                                        'raw': 'GLINE {uh_host} 1h :Flooding in {chan}',
                                        'ask': None,
                                        'mask': 'uh',
                                        'index': 42},
                                       {'label': '1d',
                                        'raw': 'GLINE {uh_host} 1d :Flooding in {chan}',
                                        'ask': None,
                                        'mask': 'uh',
                                        'index': 43},
                                       {'label': '7d',
                                        'raw': 'GLINE {uh_host} 7d :Flooding in {chan}',
                                        'ask': None,
                                        'mask': 'uh',
                                        'index': 44}]},
                         {'label': 'Annen grunn',
                          'children': [{'label': '1h',
                                        'raw': 'GLINE {uh_host} 1h :{ask}',
                                        'ask': 'Grunn',
                                        'mask': 'uh',
                                        'index': 45},
                                       {'label': '1d',
                                        'raw': 'GLINE {uh_host} 1d :{ask}',
                                        'ask': 'Grunn',
                                        'mask': 'uh',
                                        'index': 46},
                                       {'label': '7d',
                                        'raw': 'GLINE {uh_host} 7d :{ask}',
                                        'ask': 'Grunn',
                                        'mask': 'uh',
                                        'index': 47}]}]},
           {'label': 'Gline verktøy',
            'children': [{'label': 'Fjern gline',
                          'raw': 'GLINE -{ask}',
                          'ask': 'ident@host',
                          'mask': None,
                          'index': 48},
                         {'label': 'Liste', 'raw': 'STATS G', 'ask': None, 'mask': None, 'index': 49}]}],
 'base_url': 'https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download',
 'update_mode': 'ask',
 'update_hours': 24}

ROOT = "$NICK/ScoutLink"
_replied = set()
_pending = {}
_jobs = []
_flat = []


def _plugin_path():
    path = globals().get("__file__")
    if path and os.path.isfile(path):
        return path
    return os.path.join(hexchat.get_info("configdir"), "addons", "scoutlink.py")


def _settings_path():
    return os.path.join(hexchat.get_info("configdir"), "scoutlink.json")


def _settings():
    try:
        with open(_settings_path(), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _save_settings(values):
    s = _settings()
    s.update(values)
    with open(_settings_path(), "w", encoding="utf-8") as f:
        json.dump(s, f, indent=2)


def _ircop():
    return bool(_settings().get("ircop", False))


def _autoreply():
    return bool(_settings().get("autoreply", True))


def _current_lang():
    lang = _settings().get("lang")
    return lang if lang in DATA["languages"] else DATA["default_language"]


def _fill(text, nick, chan):
    me = hexchat.get_info("nick") or ""
    return text.replace("{nick}", nick).replace("{chan}", chan).replace("{me}", me)


def _reason(rid):
    for r in DATA["reasons"]:
        if r["id"] == rid:
            return r
    return None


def _wrong(wid):
    for w in DATA["wrong_channel"]:
        if w["id"] == wid:
            return w
    return None


def _lang(code):
    if code in DATA["languages"]:
        return code
    for l, info in DATA["languages"].items():
        if info["short"] == code:
            return l
    return None


def _ending(lang, kind):
    return DATA["endings"][lang][kind]


def _say(chan, text):
    hexchat.command("msg {} {}".format(chan, text))


def _kick(chan, nick, text):
    hexchat.command("msg ChanServ KICK {} {} {}".format(chan, nick, text))


def _host_of(nick):
    for u in hexchat.get_list("users") or []:
        if hexchat.nickcmp(u.nick, nick) == 0 and u.host and "@" in u.host:
            return u.host
    return None


def _with_userhost(nick, callback):
    userhost = _host_of(nick)
    if userhost:
        callback(userhost)
        return
    _pending[nick.lower()] = (hexchat.get_context(), callback)
    hexchat.command("quote USERHOST {}".format(nick))


def _on_userhost(word, word_eol, _userdata):
    if len(word_eol) < 4:
        return hexchat.EAT_NONE
    handled = False
    for entry in word_eol[3].lstrip(":").split():
        if "=" not in entry:
            continue
        nick, _, rest = entry.partition("=")
        job = _pending.pop(nick.rstrip("*").lower(), None)
        if job is None:
            continue
        ctx, callback = job
        ctx.set()
        callback(rest[1:])
        handled = True
    return hexchat.EAT_ALL if handled else hexchat.EAT_NONE


def _masks(userhost):
    user, _, host = userhost.partition("@")
    return {
        "{mask_ident}": "*!{}@{}".format(user, host),
        "{mask_host}": "*!*@{}".format(host),
        "{uh_ident}": "{}@{}".format(user, host),
        "{uh_host}": "*@{}".format(host),
    }


def _kickban(chan, nick, kind, text):
    ctx = hexchat.get_context()
    minutes = DATA["kickban"]["minutes"]

    def go(userhost):
        mask = _masks(userhost)["{mask_ident}" if kind == "ident" else "{mask_host}"]
        ctx.command("mode {} +b {}".format(chan, mask))
        ctx.command("msg ChanServ KICK {} {} {}".format(chan, nick, text))

        def unban(_userdata):
            try:
                ctx.command("mode {} -b {}".format(chan, mask))
            except Exception:
                pass
            return False

        hexchat.hook_timer(minutes * 60 * 1000, unban)

    _with_userhost(nick, go)


def _raw(item, nick, chan, answer=""):
    text = _fill(item["raw"], nick, chan).replace("{ask}", answer)
    if not item.get("mask"):
        hexchat.command("quote " + text)
        return
    ctx = hexchat.get_context()

    def go(userhost):
        out = text
        for k, v in _masks(userhost).items():
            out = out.replace(k, v)
        ctx.command("quote " + out)

    _with_userhost(nick, go)


def _warn(r, lang, nick, chan):
    end = _ending(lang, "rules")
    body = _fill(r["warn"][lang], nick, chan)
    if r.get("warn_pm"):
        hexchat.command("msg {} {} ( {} )".format(nick, body, end))
    else:
        _say(chan, "{} - {} ( {} )".format(nick, body, end))


def _usage():
    p = hexchat.prnt
    p("ScoutLink {}: {}".format(__module_version__, _m("help")))
    p("  /sl warn|kick|kb|kbh <reason> <lang> <nick>")
    p("  /sl warno|kicko|kbo|kbho <lang> <nick> <text>")
    p("  /sl wc|kc <channel-id> <nick>   /sl start <lang> <nr> <nick>")
    p("  /sl op|deop|voice|devoice <nick>")
    p("  /sl update   /sl ircop   /sl autoreply   /sl lang <{}>   /sl version".format("|".join(DATA["languages"])))
    p("  {}: {}".format(_m("reasons"), ", ".join(r["id"] for r in DATA["reasons"])))
    p("  {}: {}".format(_m("langs"), ", ".join(DATA["languages"])))


def _version_tuple(v):
    try:
        return tuple(int(x) for x in v.strip().lstrip("v").split(".")[:3])
    except ValueError:
        return (0, 0, 0)


def _fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ScoutLink-HexChat"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def _background(work, done):
    box = {}

    def runner():
        try:
            box["result"] = work()
        except Exception as e:
            box["error"] = e

    t = threading.Thread(target=runner, daemon=True)
    t.start()
    ctx = hexchat.get_context()

    def poll(_userdata):
        if t.is_alive():
            return True
        try:
            ctx.set()
        except Exception:
            pass
        done(box.get("result"), box.get("error"))
        return False

    _jobs.append(hexchat.hook_timer(300, poll))


def _install_update(version):
    def work():
        return _fetch(DATA["base_url"] + "/scoutlink.py")

    def done(content, error):
        if error or not content or b"__module_name__" not in content:
            hexchat.prnt("ScoutLink: " + _m("update_broken"))
            return
        path = _plugin_path()
        with open(path, "wb") as f:
            f.write(content)
        hexchat.prnt("ScoutLink: " + _m("updated", new=version))
        hexchat.command("timer 1 py reload {}".format(os.path.basename(path)))

    _background(work, done)


def _check_update(manual=False):
    def work():
        return _fetch(DATA["base_url"] + "/version.txt").decode("utf-8", "replace").strip()

    def done(latest, error):
        if error or not latest:
            if manual:
                hexchat.prnt("ScoutLink: {}".format(_t("update_failed")))
            return
        if _version_tuple(latest) > _version_tuple(__module_version__):
            if manual or DATA["update_mode"] == "auto":
                _install_update(latest)
            else:
                hexchat.prnt("ScoutLink " + _m("update_ready", new=latest, old=__module_version__))
        elif manual:
            hexchat.prnt("ScoutLink {}: {}".format(__module_version__, _t("up_to_date")))

    _background(work, done)


def _periodic(_userdata):
    _check_update(False)
    return True


def _first(_userdata):
    _check_update(False)
    return False


def run(args):
    chan = hexchat.get_info("channel") or ""
    if not args:
        _usage()
        return
    action = args[0].lower()
    try:
        if action == "update":
            _check_update(True)
        elif action == "version":
            hexchat.prnt("ScoutLink {}".format(__module_version__))
        elif action == "ircop":
            _save_settings({"ircop": not _ircop()})
            _build_menu()
            hexchat.prnt("ScoutLink: {} = {}".format(_t("ircop_toggle"), _t("on") if _ircop() else _t("off")))
        elif action == "autoreply":
            _save_settings({"autoreply": not _autoreply()})
            _build_menu()
            hexchat.prnt("ScoutLink: {} = {}".format(_t("autoreply"), _t("on") if _autoreply() else _t("off")))
        elif action == "lang":
            if _lang(args[1]) is None:
                _usage()
                return
            _save_settings({"lang": _lang(args[1])})
            _build_menu()
            hexchat.prnt("ScoutLink: {} = {}".format(_t("language"), DATA["languages"][_current_lang()]["label"]))
        elif action in ("op", "deop", "voice", "devoice"):
            hexchat.command("msg ChanServ {} {} {}".format(action.upper(), chan, args[1]))
        elif action in ("warn", "kick", "kb", "kbh"):
            r, lang, nick = _reason(args[1]), _lang(args[2]), args[3]
            if r is None or lang is None:
                _usage()
                return
            if action == "warn":
                _warn(r, lang, nick, chan)
            elif action == "kick":
                _kick(chan, nick, "{} ( {} )".format(_fill(r["kick"][lang], nick, chan), _ending(lang, "rules")))
            else:
                text = "{} ( {} )".format(_fill(r["kick"][lang], nick, chan), _ending(lang, "ban"))
                _kickban(chan, nick, "ident" if action == "kb" else "host", text)
        elif action in ("warno", "kicko", "kbo", "kbho"):
            lang, nick = _lang(args[1]), args[2]
            reason = " ".join(args[3:]).strip()
            if lang is None or not reason:
                _usage()
                return
            if action == "warno":
                _say(chan, "{} - {} ( {} )".format(nick, reason, _ending(lang, "rules")))
            elif action == "kicko":
                _kick(chan, nick, "{} ( {} )".format(reason, _ending(lang, "rules")))
            else:
                text = "{} ( {} )".format(reason, _ending(lang, "ban"))
                _kickban(chan, nick, "ident" if action == "kbo" else "host", text)
        elif action == "ask":
            hexchat.command('getstr " " "sl {} {} {}" "{}"'.format(args[1], args[2], args[3], _t("other_prompt", _lang(args[2]))))
        elif action in ("wc", "kc"):
            w, nick = _wrong(args[1]), args[2]
            if w is None:
                _usage()
                return
            if action == "wc":
                _say(chan, "{} - {}".format(nick, _fill(w["say"], nick, chan)))
            else:
                _kick(chan, nick, _fill(w["kick"], nick, chan))
        elif action == "start":
            lang = _lang(args[1])
            items = list(DATA["starters"][lang].values())
            nick = args[3]
            _say(chan, "{}, {}".format(nick, _fill(items[int(args[2]) - 1], nick, chan)))
        elif action == "raw":
            if not _ircop():
                hexchat.prnt("ScoutLink: " + _m("ircop_off"))
                return
            item = _flat[int(args[1])]
            nick = args[2]
            answer = " ".join(args[3:]).strip()
            if item.get("ask") and not answer:
                hexchat.command('getstr " " "sl raw {} {}" "{}"'.format(args[1], nick, item["ask"]))
                return
            _raw(item, nick, chan, answer)
        else:
            _usage()
    except (IndexError, ValueError, KeyError):
        _usage()


def _cmd_sl(word, word_eol, _userdata):
    run(word[1:])
    return hexchat.EAT_ALL


def _make_alias(prefix, takes_text=False):
    def cb(word, word_eol, _userdata):
        if len(word) < 2 or (takes_text and len(word) < 3):
            _usage()
            return hexchat.EAT_ALL
        run(prefix + word[1:])
        return hexchat.EAT_ALL
    return cb


def _make_shortcut(action, text):
    def cb(word, word_eol, _userdata):
        chan = hexchat.get_info("channel") or ""
        hexchat.command("{} {}".format(action, text.replace("{chan}", chan)))
        return hexchat.EAT_ALL
    return cb


def _on_private(word, word_eol, _userdata):
    ar = DATA["autoreply"]
    if not ar["enabled"] or not word or not _autoreply():
        return hexchat.EAT_NONE
    nick = word[0]
    key = nick.lower()
    if key in _replied or key in {n.lower() for n in ar["exempt"]}:
        return hexchat.EAT_NONE
    _replied.add(key)
    lines = _settings().get("autoreply_lines") or ar["lines"]
    for line in lines:
        hexchat.command("msg {} {}".format(nick, line.replace("{nick}", nick)))
    return hexchat.EAT_NONE


def _menu(path, command=None, toggle=None):
    if command is None:
        hexchat.command('menu add "{}"'.format(path))
    elif toggle is None:
        hexchat.command('menu add "{}" "{}"'.format(path, command))
    else:
        hexchat.command('menu -t{} add "{}" "{}" "{}"'.format(1 if toggle else 0, path, command, command))


def _flatten(nodes):
    for n in nodes:
        if "children" in n:
            _flatten(n["children"])
        else:
            _flat.append(n)


def _menu_tree(base, nodes):
    for n in nodes:
        path = "{}/{}".format(base, n["label"])
        if "children" in n:
            _menu(path)
            _menu_tree(path, n["children"])
        else:
            _menu(path, "sl raw {} %s".format(_flat.index(n)))


def _t(key, lang=None):
    lang = lang or _current_lang()
    return DATA["menu"][lang][key].replace("{minutes}", str(DATA["kickban"]["minutes"]))


def _m(key, **values):
    text = DATA["messages"][_current_lang()][key]
    for k, v in values.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def _reason_menu(base, act, other, lang, wrong=None):
    _menu(base)
    for r in DATA["reasons"]:
        _menu("{}/{}".format(base, r["label"][lang]), "sl {} {} {} %s".format(act, r["id"], lang))
    if wrong:
        _menu("{}/{}".format(base, _t("wrong", lang)))
        for w in DATA["wrong_channel"]:
            _menu("{}/{}/{}".format(base, _t("wrong", lang), w["label"]), "sl {} {} %s".format(wrong, w["id"]))
    if other:
        _menu(base + "/-")
        _menu("{}/{}".format(base, _t("other", lang)), "sl ask {} {} %s".format(other, lang))


def _build_menu():
    hexchat.command('menu del "{}"'.format(ROOT))
    lang = _current_lang()
    _menu(ROOT)
    _reason_menu("{}/{}".format(ROOT, _t("warn")), "warn", "warno", lang, wrong="wc")
    _reason_menu("{}/{}".format(ROOT, _t("kick")), "kick", "kicko", lang, wrong="kc")
    ban = "{}/{}".format(ROOT, _t("ban"))
    _reason_menu(ban, "kb", "kbo", lang)
    _reason_menu("{}/{}".format(ban, _t("ban_wide")), "kbh", "kbho", lang)
    chat = "{}/{}".format(ROOT, _t("chat"))
    _menu(chat)
    for i, key in enumerate(DATA["starters"][lang], 1):
        _menu("{}/{}".format(chat, key), "sl start {} {} %s".format(lang, i))
    _menu(ROOT + "/-")
    _menu(ROOT + "/ChanServ")
    for label in ("Op", "Deop", "Voice", "Devoice"):
        _menu("{}/ChanServ/{}".format(ROOT, label), "sl {} %s".format(label.lower()))
    if DATA["ircop"] and _ircop():
        _menu(ROOT + "/IRCop")
        _menu_tree(ROOT + "/IRCop", DATA["ircop"])
    _menu(ROOT + "/-")
    other = "{}/{}".format(ROOT, _t("languages"))
    _menu(other)
    for l, info in DATA["languages"].items():
        base = "{}/{}".format(other, info["label"])
        _menu(base)
        for act, key in (("warn", "warn"), ("kick", "kick"), ("kb", "ban"), ("kbh", "ban_wide")):
            _reason_menu("{}/{}".format(base, _t(key, l)), act, None, l)
        c = "{}/{}".format(base, _t("chat", l))
        _menu(c)
        for i, key in enumerate(DATA["starters"][l], 1):
            _menu("{}/{}".format(c, key), "sl start {} {} %s".format(l, i))
    settings = "{}/{}".format(ROOT, _t("settings"))
    _menu(settings)
    _menu("{}/{}".format(settings, _t("language")))
    for l, info in DATA["languages"].items():
        _menu("{}/{}/{}".format(settings, _t("language"), info["label"]), "sl lang {}".format(l), toggle=(l == lang))
    _menu("{}/{}".format(settings, _t("ircop_toggle")), "sl ircop", toggle=_ircop())
    _menu("{}/{}".format(settings, _t("autoreply")), "sl autoreply", toggle=_autoreply())
    _menu(settings + "/-")
    _menu("{}/{}".format(settings, _t("update")), "sl update")
    _menu("{}/{} {}".format(settings, _t("version"), __module_version__), "sl version")


def _unload(_userdata):
    hexchat.command('menu del "{}"'.format(ROOT))
    for h in _jobs:
        try:
            hexchat.unhook(h)
        except Exception:
            pass


def _register():
    _flatten(DATA["ircop"])
    hexchat.hook_command("SL", _cmd_sl, help="/SL update | ircop | autoreply | lang <{}> | version".format("|".join(DATA["languages"])))
    for lang, info in DATA["languages"].items():
        s = info["short"]
        for r in DATA["reasons"]:
            rid = r["id"]
            hexchat.hook_command("W" + rid + s, _make_alias(["warn", rid, lang]))
            hexchat.hook_command("K" + rid + s, _make_alias(["kick", rid, lang]))
            hexchat.hook_command("KB" + rid + s, _make_alias(["kb", rid, lang]))
            hexchat.hook_command("KBH" + rid + s, _make_alias(["kbh", rid, lang]))
        hexchat.hook_command("WO" + s, _make_alias(["warno", lang], True))
        hexchat.hook_command("KO" + s, _make_alias(["kicko", lang], True))
        hexchat.hook_command("KBO" + s, _make_alias(["kbo", lang], True))
        hexchat.hook_command("KBHO" + s, _make_alias(["kbho", lang], True))
    for w in DATA["wrong_channel"]:
        hexchat.hook_command("WC" + w["id"], _make_alias(["wc", w["id"]]))
        hexchat.hook_command("KC" + w["id"], _make_alias(["kc", w["id"]]))
    for sc in DATA["shortcuts"]:
        hexchat.hook_command(sc["name"].upper(), _make_shortcut(sc["action"], sc["text"]))
    hexchat.hook_server("302", _on_userhost)
    hexchat.hook_print("Private Message to Dialog", _on_private)
    hexchat.hook_print("Private Message", _on_private)
    hexchat.hook_unload(_unload)
    hexchat.hook_timer(30 * 1000, _first)
    hexchat.hook_timer(DATA["update_hours"] * 3600 * 1000, _periodic)
    _build_menu()
    hexchat.prnt("ScoutLink {} {}".format(__module_version__, _m("loaded")))


_register()
