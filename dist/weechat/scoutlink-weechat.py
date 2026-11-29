# NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.
# SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.
# DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.
# EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.
import os

import weechat

NAME = "scoutlink"
VERSION = '0.0.4'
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
 'base_url': 'https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download',
 'update_mode': 'ask',
 'update_hours': 24}

_pending = {}
_replied = set()
_cbs = {}


def _get(key, default):
    v = weechat.config_get_plugin(key)
    return v if v else default


def _lang():
    l = _get("lang", DATA["default_language"])
    return l if l in DATA["languages"] else DATA["default_language"]


def _on(key, default):
    return _get(key, "on" if default else "off") == "on"


def _t(key, lang=None):
    return DATA["menu"][lang or _lang()][key].replace("{minutes}", str(DATA["kickban"]["minutes"]))


def _m(key, **values):
    text = DATA["messages"][_lang()][key]
    for k, v in values.items():
        text = text.replace("{" + k + "}", str(v))
    return text


def _say_me(buffer, text):
    weechat.prnt(buffer, "ScoutLink: " + text)


def _code(code):
    if code in DATA["languages"]:
        return code
    for l, info in DATA["languages"].items():
        if info["short"] == code:
            return l
    return None


def _find(items, key, value):
    for it in items:
        if it[key] == value:
            return it
    return None


def _fill(text, nick, chan):
    return text.replace("{nick}", nick).replace("{chan}", chan)


def _ctx(buffer):
    return weechat.buffer_get_string(buffer, "localvar_server"), weechat.buffer_get_string(buffer, "localvar_channel")


def _cmd(buffer, line):
    weechat.command(buffer, line)


def _kick(buffer, chan, nick, text):
    _cmd(buffer, "/msg ChanServ KICK {} {} {}".format(chan, nick, text))


def _host(server, chan, nick):
    il = weechat.infolist_get("irc_nick", "", "{},{},{}".format(server, chan, nick))
    host = ""
    if il:
        if weechat.infolist_next(il):
            host = weechat.infolist_string(il, "host")
        weechat.infolist_free(il)
    return host if "@" in host else ""


def _unban(data, _remaining):
    buffer, chan, mask = data.split("\t")
    if weechat.buffer_get_string(buffer, "localvar_channel"):
        _cmd(buffer, "/mode {} -b {}".format(chan, mask))
    return weechat.WEECHAT_RC_OK


def _ban_now(buffer, chan, nick, kind, text, userhost):
    user, _, host = userhost.partition("@")
    mask = "*!{}@{}".format(user, host) if kind == "ident" else "*!*@{}".format(host)
    _cmd(buffer, "/mode {} +b {}".format(chan, mask))
    _kick(buffer, chan, nick, text)
    weechat.hook_timer(DATA["kickban"]["minutes"] * 60 * 1000, 0, 1, "_unban", "\t".join((buffer, chan, mask)))


def _kickban(buffer, chan, nick, kind, text):
    server, _ = _ctx(buffer)
    userhost = _host(server, chan, nick)
    if userhost:
        _ban_now(buffer, chan, nick, kind, text, userhost)
        return
    _pending[(server, nick.lower())] = (buffer, chan, nick, kind, text)
    weechat.command(buffer, "/quote -server {} USERHOST {}".format(server, nick))


def _on_302(_data, signal, signal_data):
    server = signal.split(",")[0]
    parsed = weechat.info_get_hashtable("irc_message_parse", {"message": signal_data})
    params = parsed.get("text", "") if parsed else ""
    for entry in params.split():
        if "=" not in entry:
            continue
        nick, _, rest = entry.partition("=")
        job = _pending.pop((server, nick.rstrip("*").lower()), None)
        if job:
            _ban_now(*job, rest[1:])
    return weechat.WEECHAT_RC_OK


def _warn(buffer, r, lang, nick, chan):
    body = _fill(r["warn"][lang], nick, chan)
    end = DATA["endings"][lang]["rules"]
    if r.get("warn_pm"):
        _cmd(buffer, "/msg {} {} ( {} )".format(nick, body, end))
    else:
        _cmd(buffer, "/msg {} {} - {} ( {} )".format(chan, nick, body, end))


def _usage(buffer):
    p = lambda s: weechat.prnt(buffer, s)
    p("ScoutLink {}: {}".format(VERSION, _m("help")))
    p("  /w<reason><lang> <nick>   /k<reason><lang> <nick>   /kb<reason><lang> <nick>   /kbh<reason><lang> <nick>")
    p("  /wo<lang> /ko<lang> /kbo<lang> /kbho<lang> <nick> <text>")
    p("  /wc<id> /kc<id> <nick>   /sl start <lang> <nr> <nick>   /sl op|deop|voice|devoice <nick>")
    p("  /sl update   /sl autoreply   /sl lang <{}>   /sl version".format("|".join(DATA["languages"])))
    p("  {}: {}".format(_m("reasons"), ", ".join(r["id"] for r in DATA["reasons"])))
    p("  {}: {}".format(_m("langs"), ", ".join("{} ({})".format(l, i["short"]) for l, i in DATA["languages"].items())))
    p("  wc/kc: " + ", ".join(w["id"] for w in DATA["wrong_channel"]))


def run(buffer, args):
    _server, chan = _ctx(buffer)
    if not args:
        _usage(buffer)
        return
    a = args[0].lower()
    try:
        if a == "update":
            _check_update(buffer, True)
        elif a == "version":
            _say_me(buffer, VERSION)
        elif a == "autoreply":
            weechat.config_set_plugin("autoreply", "off" if _on("autoreply", True) else "on")
            _say_me(buffer, "{} = {}".format(_t("autoreply"), _t("on") if _on("autoreply", True) else _t("off")))
        elif a == "lang":
            l = _code(args[1])
            if l is None:
                _usage(buffer)
                return
            weechat.config_set_plugin("lang", l)
            _say_me(buffer, "{} = {}".format(_t("language"), DATA["languages"][l]["label"]))
        elif a in ("op", "deop", "voice", "devoice"):
            _cmd(buffer, "/msg ChanServ {} {} {}".format(a.upper(), chan, args[1]))
        elif a in ("warn", "kick", "kb", "kbh"):
            r, lang, nick = _find(DATA["reasons"], "id", args[1]), _code(args[2]), args[3]
            if r is None or lang is None:
                _usage(buffer)
            elif a == "warn":
                _warn(buffer, r, lang, nick, chan)
            elif a == "kick":
                _kick(buffer, chan, nick, "{} ( {} )".format(_fill(r["kick"][lang], nick, chan), DATA["endings"][lang]["rules"]))
            else:
                text = "{} ( {} )".format(_fill(r["kick"][lang], nick, chan), DATA["endings"][lang]["ban"])
                _kickban(buffer, chan, nick, "ident" if a == "kb" else "host", text)
        elif a in ("warno", "kicko", "kbo", "kbho"):
            lang, nick, reason = _code(args[1]), args[2], " ".join(args[3:]).strip()
            if lang is None or not reason:
                _usage(buffer)
            elif a == "warno":
                _cmd(buffer, "/msg {} {} - {} ( {} )".format(chan, nick, reason, DATA["endings"][lang]["rules"]))
            elif a == "kicko":
                _kick(buffer, chan, nick, "{} ( {} )".format(reason, DATA["endings"][lang]["rules"]))
            else:
                _kickban(buffer, chan, nick, "ident" if a == "kbo" else "host",
                         "{} ( {} )".format(reason, DATA["endings"][lang]["ban"]))
        elif a in ("wc", "kc"):
            w, nick = _find(DATA["wrong_channel"], "id", args[1]), args[2]
            if w is None:
                _usage(buffer)
            elif a == "wc":
                _cmd(buffer, "/msg {} {} - {}".format(chan, nick, _fill(w["say"], nick, chan)))
            else:
                _kick(buffer, chan, nick, _fill(w["kick"], nick, chan))
        elif a == "start":
            lang = _code(args[1])
            items = list(DATA["starters"][lang].values())
            nick = args[3]
            _cmd(buffer, "/msg {} {}, {}".format(chan, nick, _fill(items[int(args[2]) - 1], nick, chan)))
        else:
            _usage(buffer)
    except (IndexError, ValueError, KeyError, TypeError):
        _usage(buffer)


def _cmd_sl(_data, buffer, args):
    run(buffer, args.split())
    return weechat.WEECHAT_RC_OK


def _alias_cb(data, buffer, args):
    prefix, takes_text = _cbs[data]
    words = args.split()
    if not words or (takes_text and len(words) < 2):
        _usage(buffer)
    else:
        run(buffer, prefix + words)
    return weechat.WEECHAT_RC_OK


def _shortcut_cb(data, buffer, _args):
    action, text = _cbs[data]
    _server, chan = _ctx(buffer)
    _cmd(buffer, "/{} {}".format(action, text.replace("{chan}", chan)))
    return weechat.WEECHAT_RC_OK


def _on_privmsg(_data, signal, signal_data):
    ar = DATA["autoreply"]
    if not ar["enabled"] or not _on("autoreply", True):
        return weechat.WEECHAT_RC_OK
    server = signal.split(",")[0]
    msg = weechat.info_get_hashtable("irc_message_parse", {"message": signal_data})
    nick, target, text = msg.get("nick", ""), msg.get("channel", ""), msg.get("text", "")
    me = weechat.info_get("irc_nick", server)
    if not nick or target.lower() != me.lower() or text.startswith("\x01"):
        return weechat.WEECHAT_RC_OK
    key = (server, nick.lower())
    if key in _replied or nick.lower() in {n.lower() for n in ar["exempt"]}:
        return weechat.WEECHAT_RC_OK
    _replied.add(key)
    buffer = weechat.buffer_search("irc", "server." + server)
    for line in ar["lines"]:
        weechat.command(buffer, "/msg {} {}".format(nick, line.replace("{nick}", nick)))
    return weechat.WEECHAT_RC_OK


def _version_tuple(v):
    try:
        return tuple(int(x) for x in v.strip().lstrip("v").split(".")[:3])
    except ValueError:
        return (0, 0, 0)


def _script_path():
    return os.path.join(weechat.info_get("weechat_data_dir", "") or weechat.info_get("weechat_dir", ""), "python", NAME + ".py")


def _check_update(buffer, manual):
    data = "{}\t{}".format(buffer, "1" if manual else "0")
    weechat.hook_process("url:" + DATA["base_url"] + "/version.txt", 20000, "_got_version", data)


def _got_version(data, _command, rc, out, _err):
    buffer, manual = data.split("\t")
    if rc == weechat.WEECHAT_HOOK_PROCESS_RUNNING:
        return weechat.WEECHAT_RC_OK
    latest = (out or "").strip()
    if rc != 0 or not latest:
        if manual == "1":
            _say_me(buffer, _t("update_failed"))
        return weechat.WEECHAT_RC_OK
    if _version_tuple(latest) > _version_tuple(VERSION):
        if manual == "1" or DATA["update_mode"] == "auto":
            tmp = _script_path() + ".tmp"
            weechat.hook_process_hashtable("url:" + DATA["base_url"] + "/" + NAME + "-weechat.py", {"file_out": tmp},
                                           60000, "_got_script", "\t".join((buffer, latest, tmp)))
        else:
            _say_me(buffer, _m("update_ready", new=latest, old=VERSION))
    elif manual == "1":
        _say_me(buffer, "{}: {}".format(VERSION, _t("up_to_date")))
    return weechat.WEECHAT_RC_OK


def _got_script(data, _command, rc, _out, _err):
    buffer, latest, tmp = data.split("\t")
    if rc == weechat.WEECHAT_HOOK_PROCESS_RUNNING:
        return weechat.WEECHAT_RC_OK
    try:
        with open(tmp, encoding="utf-8") as f:
            ok = rc == 0 and "weechat.register" in f.read()
    except OSError:
        ok = False
    if not ok:
        _say_me(buffer, _m("update_broken"))
        return weechat.WEECHAT_RC_OK
    os.replace(tmp, _script_path())
    _say_me(buffer, _m("updated", new=latest))
    weechat.command("", "/wait 1 /python reload " + NAME)
    return weechat.WEECHAT_RC_OK


def _periodic(_data, _remaining):
    _check_update(weechat.current_buffer(), False)
    return weechat.WEECHAT_RC_OK


def _register():
    for key, default in (("lang", DATA["default_language"]), ("autoreply", "on")):
        if not weechat.config_is_set_plugin(key):
            weechat.config_set_plugin(key, default)
    weechat.hook_command("sl", "ScoutLink", "update | autoreply | lang <{}> | version".format("|".join(DATA["languages"])),
                         "", "update || autoreply || lang " + " || lang ".join(DATA["languages"]) + " || version", "_cmd_sl", "")

    def alias(name, prefix, takes_text=False):
        _cbs[name] = (prefix, takes_text)
        weechat.hook_command(name, "ScoutLink", "<nick>" + (" <text>" if takes_text else ""), "", "%(nicks)", "_alias_cb", name)

    for lang, info in DATA["languages"].items():
        s = info["short"]
        for r in DATA["reasons"]:
            rid = r["id"]
            alias("w" + rid + s, ["warn", rid, lang])
            alias("k" + rid + s, ["kick", rid, lang])
            alias("kb" + rid + s, ["kb", rid, lang])
            alias("kbh" + rid + s, ["kbh", rid, lang])
        alias("wo" + s, ["warno", lang], True)
        alias("ko" + s, ["kicko", lang], True)
        alias("kbo" + s, ["kbo", lang], True)
        alias("kbho" + s, ["kbho", lang], True)
    for w in DATA["wrong_channel"]:
        alias("wc" + w["id"], ["wc", w["id"]])
        alias("kc" + w["id"], ["kc", w["id"]])
    for sc in DATA["shortcuts"]:
        _cbs[sc["name"]] = (sc["action"], sc["text"])
        weechat.hook_command("2000|" + sc["name"], "ScoutLink", "", "", "", "_shortcut_cb", sc["name"])
    weechat.hook_signal("*,irc_in2_302", "_on_302", "")
    weechat.hook_signal("*,irc_in2_privmsg", "_on_privmsg", "")
    weechat.hook_timer(DATA["update_hours"] * 3600 * 1000, 0, 0, "_periodic", "")
    weechat.hook_timer(30 * 1000, 0, 1, "_periodic", "")
    _say_me("", "{} {}".format(VERSION, _m("loaded_cmd")))


if weechat.register(NAME, "ScoutLink Scandinavia", VERSION, "AGPL-3.0", "ScoutLink ChanOp tools", "", ""):
    _register()
