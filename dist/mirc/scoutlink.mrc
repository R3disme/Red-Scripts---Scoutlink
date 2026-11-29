; NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.
; SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.
; DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.
; EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.
alias -l sl.ver return 0.0.5
alias -l sl.base return https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest/download
alias -l sl.ini return $scriptdir $+ scoutlink.ini
alias -l sl.ircop return $iif($readini($sl.ini,n,settings,ircop) == 1,$true,$false)
alias -l sl.autoreply return $iif($readini($sl.ini,n,settings,autoreply) == 0,$false,$true)
alias -l sl.lang {
  var %l = $readini($sl.ini,n,settings,lang)
  if ($istok(da no sv en,%l,32)) return %l
  return no
}

alias -l sl.t {
  goto $1 $+ . $+ $sl.lang
  :root.da
  return ScoutLink
  :warn.da
  return Advar
  :kick.da
  return Kick
  :ban.da
  return Ban 10 min
  :ban_wide.da
  return Hele adressen (*!*@host)
  :other.da
  return Egen grund...
  :other_prompt.da
  return Grund
  :wrong.da
  return Forkert kanal
  :chat.da
  return Start en snak
  :chanserv.da
  return ChanServ
  :ircop.da
  return IRCop
  :languages.da
  return Andet sprog
  :settings.da
  return Indstillinger
  :language.da
  return Sprog
  :ircop_toggle.da
  return IRCop-menu
  :autoreply.da
  return Autosvar
  :update.da
  return Søg efter opdatering
  :version.da
  return Version
  :up_to_date.da
  return du har den nyeste version
  :update_failed.da
  return kunne ikke søge efter opdateringer
  :on.da
  return til
  :off.da
  return fra
  :root.no
  return ScoutLink
  :warn.no
  return Advar
  :kick.no
  return Kick
  :ban.no
  return Ban 10 min
  :ban_wide.no
  return Hele adressen (*!*@host)
  :other.no
  return Egen grunn...
  :other_prompt.no
  return Grunn
  :wrong.no
  return Feil kanal
  :chat.no
  return Start en prat
  :chanserv.no
  return ChanServ
  :ircop.no
  return IRCop
  :languages.no
  return Annet språk
  :settings.no
  return Innstillinger
  :language.no
  return Språk
  :ircop_toggle.no
  return IRCop-meny
  :autoreply.no
  return Autosvar
  :update.no
  return Se etter oppdatering
  :version.no
  return Versjon
  :up_to_date.no
  return du har nyeste versjon
  :update_failed.no
  return kunne ikke se etter oppdateringer
  :on.no
  return på
  :off.no
  return av
  :root.sv
  return ScoutLink
  :warn.sv
  return Varna
  :kick.sv
  return Kicka
  :ban.sv
  return Banna 10 min
  :ban_wide.sv
  return Hela adressen (*!*@host)
  :other.sv
  return Egen anledning...
  :other_prompt.sv
  return Anledning
  :wrong.sv
  return Fel kanal
  :chat.sv
  return Starta ett samtal
  :chanserv.sv
  return ChanServ
  :ircop.sv
  return IRCop
  :languages.sv
  return Annat språk
  :settings.sv
  return Inställningar
  :language.sv
  return Språk
  :ircop_toggle.sv
  return IRCop-meny
  :autoreply.sv
  return Autosvar
  :update.sv
  return Sök efter uppdatering
  :version.sv
  return Version
  :up_to_date.sv
  return du har den senaste versionen
  :update_failed.sv
  return kunde inte söka efter uppdateringar
  :on.sv
  return på
  :off.sv
  return av
  :root.en
  return ScoutLink
  :warn.en
  return Warn
  :kick.en
  return Kick
  :ban.en
  return Ban 10 min
  :ban_wide.en
  return Whole address (*!*@host)
  :other.en
  return Own reason...
  :other_prompt.en
  return Reason
  :wrong.en
  return Wrong channel
  :chat.en
  return Start a chat
  :chanserv.en
  return ChanServ
  :ircop.en
  return IRCop
  :languages.en
  return Other language
  :settings.en
  return Settings
  :language.en
  return Language
  :ircop_toggle.en
  return IRCop menu
  :autoreply.en
  return Auto reply
  :update.en
  return Check for update
  :version.en
  return Version
  :up_to_date.en
  return you have the newest version
  :update_failed.en
  return could not check for updates
  :on.en
  return on
  :off.en
  return off
  :error
  reseterror
  return $1
}

alias -l sl.m {
  goto $1 $+ . $+ $sl.lang
  :loaded_cmd.da
  return er klar - skriv /sl for hjælp
  :loaded.da
  return er klar - højreklik på et nick, eller skriv /sl
  :help.da
  return højreklik på et nick, eller skriv:
  :reasons.da
  return grunde
  :langs.da
  return sprog
  :update_ready.da
  return @NEW@ er klar (du har @OLD@). Skriv /sl update for at opdatere.
  :updated.da
  return opdateret til @NEW@, indlæser igen
  :update_broken.da
  return opdateringen mislykkedes
  :ircop_off.da
  return IRCop-menuen er slået fra (/sl ircop)
  :retry.da
  return prøv igen om et sekund
  :old_mirc.da
  return mIRC 7.56 eller nyere skal bruges til opdateringer
  :loaded_cmd.no
  return er klar - skriv /sl for hjelp
  :loaded.no
  return er klar - høyreklikk på et nick, eller skriv /sl
  :help.no
  return høyreklikk på et nick, eller skriv:
  :reasons.no
  return årsaker
  :langs.no
  return språk
  :update_ready.no
  return @NEW@ er klar (du har @OLD@). Skriv /sl update for å oppdatere.
  :updated.no
  return oppdatert til @NEW@, laster inn på nytt
  :update_broken.no
  return oppdateringen feilet
  :ircop_off.no
  return IRCop-menyen er av (/sl ircop)
  :retry.no
  return prøv igjen om et sekund
  :old_mirc.no
  return mIRC 7.56 eller nyere trengs for oppdateringer
  :loaded_cmd.sv
  return är redo - skriv /sl för hjälp
  :loaded.sv
  return är redo - högerklicka på ett nick, eller skriv /sl
  :help.sv
  return högerklicka på ett nick, eller skriv:
  :reasons.sv
  return anledningar
  :langs.sv
  return språk
  :update_ready.sv
  return @NEW@ finns (du har @OLD@). Skriv /sl update för att uppdatera.
  :updated.sv
  return uppdaterad till @NEW@, laddar om
  :update_broken.sv
  return uppdateringen misslyckades
  :ircop_off.sv
  return IRCop-menyn är avstängd (/sl ircop)
  :retry.sv
  return försök igen om en sekund
  :old_mirc.sv
  return mIRC 7.56 eller nyare behövs för uppdateringar
  :loaded_cmd.en
  return is ready - type /sl for help
  :loaded.en
  return is ready - right-click a nick, or type /sl
  :help.en
  return right-click a nick, or type:
  :reasons.en
  return reasons
  :langs.en
  return languages
  :update_ready.en
  return @NEW@ is out (you have @OLD@). Type /sl update to update.
  :updated.en
  return updated to @NEW@, reloading
  :update_broken.en
  return the update failed
  :ircop_off.en
  return the IRCop menu is off (/sl ircop)
  :retry.en
  return try again in a second
  :old_mirc.en
  return mIRC 7.56 or newer is needed for updates
  :error
  reseterror
  return $1
}

alias -l sl.rl {
  goto $1 $+ . $+ $sl.lang
  :swear.da
  return Bande
  :spam.da
  return Spam
  :caps.da
  return Store bogstaver
  :date.da
  return Dating
  :nick.da
  return Grimt nick
  :swear.no
  return Banning
  :spam.no
  return Spam
  :caps.no
  return Store bokstaver
  :date.no
  return Dating
  :nick.no
  return Stygt nick
  :swear.sv
  return Svordomar
  :spam.sv
  return Spam
  :caps.sv
  return Versaler
  :date.sv
  return Dejting
  :nick.sv
  return Fult nick
  :swear.en
  return Swearing
  :spam.en
  return Spam
  :caps.en
  return Caps lock
  :date.en
  return Dating
  :nick.en
  return Bad nick
  :error
  reseterror
  return $1
}

alias -l sl.cl {
  goto $1 $+ . $+ $sl.lang
  :1.da
  return Aktivitet
  :2.da
  return Tur
  :3.da
  return Mad
  :4.da
  return Turmad
  :5.da
  return Mærke
  :6.da
  return Spil
  :7.da
  return Job
  :8.da
  return Lejr
  :9.da
  return Dyr
  :10.da
  return Sang
  :11.da
  return Bål
  :12.da
  return Knob
  :13.da
  return Gruppe
  :14.da
  return Hobby
  :15.da
  return Film
  :16.da
  return Sport
  :17.da
  return Natur
  :18.da
  return Telt
  :1.no
  return Aktivitet
  :2.no
  return Tur
  :3.no
  return Mat
  :4.no
  return Turmat
  :5.no
  return Merke
  :6.no
  return Lek
  :7.no
  return Jobb
  :8.no
  return Leir
  :9.no
  return Dyr
  :10.no
  return Sang
  :11.no
  return Bål
  :12.no
  return Knute
  :13.no
  return Gruppe
  :14.no
  return Hobby
  :15.no
  return Film
  :16.no
  return Sport
  :17.no
  return Natur
  :18.no
  return Telt
  :1.sv
  return Aktivitet
  :2.sv
  return Tur
  :3.sv
  return Mat
  :4.sv
  return Turmat
  :5.sv
  return Märke
  :6.sv
  return Spel
  :7.sv
  return Jobb
  :8.sv
  return Läger
  :9.sv
  return Djur
  :10.sv
  return Sång
  :11.sv
  return Eld
  :12.sv
  return Knop
  :13.sv
  return Kår
  :14.sv
  return Hobby
  :15.sv
  return Film
  :16.sv
  return Sport
  :17.sv
  return Natur
  :18.sv
  return Tält
  :1.en
  return Activity
  :2.en
  return Camping
  :3.en
  return Food
  :4.en
  return Badge
  :5.en
  return Games
  :6.en
  return Job
  :7.en
  return Animal
  :8.en
  return Song
  :9.en
  return Campfire
  :10.en
  return Knots
  :11.en
  return Group
  :12.en
  return Hobby
  :13.en
  return Film
  :14.en
  return Sport
  :15.en
  return Nature
  :16.en
  return Tent
  :error
  reseterror
  return
}

alias -l sl.go {
  goto $1 $+ . $+ $2 $+ . $+ $sl.lang
  :w.swear.da
  wsweard $3
  return
  :k.swear.da
  ksweard $3
  return
  :kb.swear.da
  kbsweard $3
  return
  :kbh.swear.da
  kbhsweard $3
  return
  :w.spam.da
  wspamd $3
  return
  :k.spam.da
  kspamd $3
  return
  :kb.spam.da
  kbspamd $3
  return
  :kbh.spam.da
  kbhspamd $3
  return
  :w.caps.da
  wcapsd $3
  return
  :k.caps.da
  kcapsd $3
  return
  :kb.caps.da
  kbcapsd $3
  return
  :kbh.caps.da
  kbhcapsd $3
  return
  :w.date.da
  wdated $3
  return
  :k.date.da
  kdated $3
  return
  :kb.date.da
  kbdated $3
  return
  :kbh.date.da
  kbhdated $3
  return
  :w.nick.da
  wnickd $3
  return
  :k.nick.da
  knickd $3
  return
  :kb.nick.da
  kbnickd $3
  return
  :kbh.nick.da
  kbhnickd $3
  return
  :c.1.da
  say $3 $+ , hvad synes du er den sjoveste spejderaktivitet?
  return
  :c.2.da
  say $3 $+ , hvornår var du sidst på spejdertur? :)
  return
  :c.3.da
  say $3 $+ , hvad er din yndlingsmad?
  return
  :c.4.da
  say $3 $+ , hvad er det bedste du har lavet over bål?
  return
  :c.5.da
  say $3 $+ , hvilket aktivitetsmærke er dit yndlingsmærke?
  return
  :c.6.da
  say $3 $+ , hvilken leg er din yndlingsleg til spejder?
  return
  :c.7.da
  say $3 $+ , hvad vil du arbejde med, når du bliver stor?
  return
  :c.8.da
  say $3 $+ , har du været på spejderlejr? Hvad er det bedste ved at være på lejr?
  return
  :c.9.da
  say $3 $+ , hvad er dit yndlingsdyr?
  return
  :c.10.da
  say $3 $+ , hvad er din yndlingssang at synge ved bålet?
  return
  :c.11.da
  say $3 $+ , hvad kan du bedst lide at lave ved bålet?
  return
  :c.12.da
  say $3 $+ , hvilket knob er du bedst til?
  return
  :c.13.da
  say $3 $+ , hvad hedder din spejdergruppe, og hvor ligger den?
  return
  :c.14.da
  say $3 $+ , hvad kan du allerbedst lide at lave i din fritid?
  return
  :c.15.da
  say $3 $+ , hvilken film har du set for nylig, som du kan anbefale?
  return
  :c.16.da
  say $3 $+ , dyrker du nogen sport ved siden af spejder?
  return
  :c.17.da
  say $3 $+ , hvad er det flotteste sted, du har været i naturen?
  return
  :c.18.da
  say $3 $+ , har du sovet i telt? Hvordan gik det? :)
  return
  :ow.x.da
  wod $3 $4-
  return
  :ok.x.da
  kod $3 $4-
  return
  :okb.x.da
  kbod $3 $4-
  return
  :okbh.x.da
  kbhod $3 $4-
  return
  :w.swear.no
  wswearn $3
  return
  :k.swear.no
  kswearn $3
  return
  :kb.swear.no
  kbswearn $3
  return
  :kbh.swear.no
  kbhswearn $3
  return
  :w.spam.no
  wspamn $3
  return
  :k.spam.no
  kspamn $3
  return
  :kb.spam.no
  kbspamn $3
  return
  :kbh.spam.no
  kbhspamn $3
  return
  :w.caps.no
  wcapsn $3
  return
  :k.caps.no
  kcapsn $3
  return
  :kb.caps.no
  kbcapsn $3
  return
  :kbh.caps.no
  kbhcapsn $3
  return
  :w.date.no
  wdaten $3
  return
  :k.date.no
  kdaten $3
  return
  :kb.date.no
  kbdaten $3
  return
  :kbh.date.no
  kbhdaten $3
  return
  :w.nick.no
  wnickn $3
  return
  :k.nick.no
  knickn $3
  return
  :kb.nick.no
  kbnickn $3
  return
  :kbh.nick.no
  kbhnickn $3
  return
  :c.1.no
  say $3 $+ , hva synes du er den aller artigste speideraktiviteten?
  return
  :c.2.no
  say $3 $+ , når var du sist på speidertur? :)
  return
  :c.3.no
  say $3 $+ , hva er din favorittmat?
  return
  :c.4.no
  say $3 $+ , hva er det beste du har laget på bål?
  return
  :c.5.no
  say $3 $+ , hvilket aktivitetsmerke er ditt favorittmerke?
  return
  :c.6.no
  say $3 $+ , hvilken lek er din favorittlek i speideren?
  return
  :c.7.no
  say $3 $+ , hva har du lyst til å jobbe med når du blir stor?
  return
  :c.8.no
  say $3 $+ , har du vært på speiderleir? Hva er det beste med å være på leir?
  return
  :c.9.no
  say $3 $+ , hva er ditt favorittdyr?
  return
  :c.10.no
  say $3 $+ , hvilken sang liker du best å synge rundt bålet?
  return
  :c.11.no
  say $3 $+ , hva liker du best å gjøre ved bålet?
  return
  :c.12.no
  say $3 $+ , hvilken knute er du best på?
  return
  :c.13.no
  say $3 $+ , hva heter speidergruppa di, og hvor holder dere til?
  return
  :c.14.no
  say $3 $+ , hva liker du aller best å gjøre på fritida?
  return
  :c.15.no
  say $3 $+ , hvilken film har du sett i det siste som du kan anbefale?
  return
  :c.16.no
  say $3 $+ , driver du med noe sport ved siden av speideren?
  return
  :c.17.no
  say $3 $+ , hva er det fineste stedet du har vært i naturen?
  return
  :c.18.no
  say $3 $+ , har du sovet i telt? Hvordan gikk det? :)
  return
  :ow.x.no
  won $3 $4-
  return
  :ok.x.no
  kon $3 $4-
  return
  :okb.x.no
  kbon $3 $4-
  return
  :okbh.x.no
  kbhon $3 $4-
  return
  :w.swear.sv
  wswears $3
  return
  :k.swear.sv
  kswears $3
  return
  :kb.swear.sv
  kbswears $3
  return
  :kbh.swear.sv
  kbhswears $3
  return
  :w.spam.sv
  wspams $3
  return
  :k.spam.sv
  kspams $3
  return
  :kb.spam.sv
  kbspams $3
  return
  :kbh.spam.sv
  kbhspams $3
  return
  :w.caps.sv
  wcapss $3
  return
  :k.caps.sv
  kcapss $3
  return
  :kb.caps.sv
  kbcapss $3
  return
  :kbh.caps.sv
  kbhcapss $3
  return
  :w.date.sv
  wdates $3
  return
  :k.date.sv
  kdates $3
  return
  :kb.date.sv
  kbdates $3
  return
  :kbh.date.sv
  kbhdates $3
  return
  :w.nick.sv
  wnicks $3
  return
  :k.nick.sv
  knicks $3
  return
  :kb.nick.sv
  kbnicks $3
  return
  :kbh.nick.sv
  kbhnicks $3
  return
  :c.1.sv
  say $3 $+ , vad tycker du är den roligaste scoutaktiviteten?
  return
  :c.2.sv
  say $3 $+ , när var du senast på hajk? :)
  return
  :c.3.sv
  say $3 $+ , vad är din favoritmat?
  return
  :c.4.sv
  say $3 $+ , vad är det godaste du har lagat över lägereld?
  return
  :c.5.sv
  say $3 $+ , vilket aktivitetsmärke är ditt favoritmärke?
  return
  :c.6.sv
  say $3 $+ , vilken lek är din favoritlek på scouterna?
  return
  :c.7.sv
  say $3 $+ , vad vill du jobba med när du blir stor?
  return
  :c.8.sv
  say $3 $+ , har du varit på scoutläger? Vad är det bästa med att vara på läger?
  return
  :c.9.sv
  say $3 $+ , vilket är ditt favoritdjur?
  return
  :c.10.sv
  say $3 $+ , vilken sång tycker du bäst om att sjunga vid lägerelden?
  return
  :c.11.sv
  say $3 $+ , vad tycker du är roligast att göra vid lägerelden?
  return
  :c.12.sv
  say $3 $+ , vilken knop är du bäst på?
  return
  :c.13.sv
  say $3 $+ , vad heter din scoutkår, och var håller ni till?
  return
  :c.14.sv
  say $3 $+ , vad gör du helst på fritiden?
  return
  :c.15.sv
  say $3 $+ , vilken film har du sett på sistone som du kan rekommendera?
  return
  :c.16.sv
  say $3 $+ , håller du på med någon sport vid sidan av scouterna?
  return
  :c.17.sv
  say $3 $+ , vilket är det finaste stället du har varit på i naturen?
  return
  :c.18.sv
  say $3 $+ , har du sovit i tält? Hur gick det? :)
  return
  :ow.x.sv
  wos $3 $4-
  return
  :ok.x.sv
  kos $3 $4-
  return
  :okb.x.sv
  kbos $3 $4-
  return
  :okbh.x.sv
  kbhos $3 $4-
  return
  :w.swear.en
  wsweare $3
  return
  :k.swear.en
  ksweare $3
  return
  :kb.swear.en
  kbsweare $3
  return
  :kbh.swear.en
  kbhsweare $3
  return
  :w.spam.en
  wspame $3
  return
  :k.spam.en
  kspame $3
  return
  :kb.spam.en
  kbspame $3
  return
  :kbh.spam.en
  kbhspame $3
  return
  :w.caps.en
  wcapse $3
  return
  :k.caps.en
  kcapse $3
  return
  :kb.caps.en
  kbcapse $3
  return
  :kbh.caps.en
  kbhcapse $3
  return
  :w.date.en
  wdatee $3
  return
  :k.date.en
  kdatee $3
  return
  :kb.date.en
  kbdatee $3
  return
  :kbh.date.en
  kbhdatee $3
  return
  :w.nick.en
  wnicke $3
  return
  :k.nick.en
  knicke $3
  return
  :kb.nick.en
  kbnicke $3
  return
  :kbh.nick.en
  kbhnicke $3
  return
  :c.1.en
  say $3 $+ , what is your favourite Scouting activity?
  return
  :c.2.en
  say $3 $+ , when did you last go camping? :)
  return
  :c.3.en
  say $3 $+ , what is your favourite food?
  return
  :c.4.en
  say $3 $+ , what is your favourite Scout badge?
  return
  :c.5.en
  say $3 $+ , what is your favourite game to play at Scouts?
  return
  :c.6.en
  say $3 $+ , what job do you want to do when you're older?
  return
  :c.7.en
  say $3 $+ , what is your favourite animal?
  return
  :c.8.en
  say $3 $+ , what is your favourite song to sing round the campfire?
  return
  :c.9.en
  say $3 $+ , what do you like best to do at the campfire?
  return
  :c.10.en
  say $3 $+ , which knot are you best at?
  return
  :c.11.en
  say $3 $+ , what is your Scout group called, and where is it based?
  return
  :c.12.en
  say $3 $+ , what do you like doing most in your free time?
  return
  :c.13.en
  say $3 $+ , seen any good films lately that you can recommend?
  return
  :c.14.en
  say $3 $+ , do you do any sport besides Scouting?
  return
  :c.15.en
  say $3 $+ , what is the most beautiful place you have been in nature?
  return
  :c.16.en
  say $3 $+ , have you slept in a tent? How did it go? :)
  return
  :ow.x.en
  woe $3 $4-
  return
  :ok.x.en
  koe $3 $4-
  return
  :okb.x.en
  kboe $3 $4-
  return
  :okbh.x.en
  kbhoe $3 $4-
  return
  :error
  reseterror
}

alias -l sl.other {
  var %r = $input($sl.t(other_prompt),e,ScoutLink)
  if (%r == $null) return
  sl.go o $+ $1 x $2 %r
}

alias -l sl.kb {
  if ($address($3,5)) {
    ban -u600 $2 $3 $1
    msg ChanServ KICK $2 $3 $4-
    return
  }
  set -u30 %sl.kb. $+ $3 $1 $2
  set -u30 %sl.kbr. $+ $3 $4-
  .userhost $3
}

raw 302:*:{
  var %i = 2, %hit = 0
  while ($gettok($1-,%i,32)) {
    var %e = $v1, %n = $remove($gettok(%e,1,61),*)
    if (%sl.kb. [ $+ [ %n ] ]) {
      var %job = $v1
      var %r = %sl.kbr. [ $+ [ %n ] ]
      unset %sl.kb. $+ %n %sl.kbr. $+ %n
      var %addr = %n $+ ! $+ $mid($gettok(%e,2,61),2)
      ban -u600 $gettok(%job,2,32) $mask(%addr,$gettok(%job,1,32))
      msg ChanServ KICK $gettok(%job,2,32) %n %r
      inc %hit
    }
    inc %i
  }
  if (%hit) haltdef
}

alias -l sl.rawmask {
  var %m = $address($2,$iif($istok(mi ui,$1,32),0,2))
  if (!%m) {
    .userhost $2
    echo -a ScoutLink: $2 - $sl.m(retry)
    return
  }
  if ($istok(ui uh,$1,32)) var %m = $gettok(%m,2,33)
  .raw $replace($3-,@MASK@,%m)
}

alias -l sl.newer {
  var %i = 1
  while (%i <= 3) {
    var %a = $gettok($1,%i,46), %b = $gettok($2,%i,46)
    if (%a > %b) return $true
    if (%a < %b) return $false
    inc %i
  }
  return $false
}

alias sl.set {
  writeini -n $qt($sl.ini) settings $1 $2
  echo -a ScoutLink: $1 = $2
}

alias sl.upd.check {
  if ($version < 7.56) {
    if ($1 == manual) echo -a ScoutLink: $sl.m(old_mirc)
    return
  }
  set %sl.upd.manual $iif($1 == manual,1,0)
  var %f = $scriptdir $+ scoutlink.version.tmp
  write -c $qt(%f)
  noop $urlget($sl.base $+ /version.txt,gf,%f,sl.upd.got)
}

alias sl.upd.got {
  var %f = $scriptdir $+ scoutlink.version.tmp
  if ($urlget($1).state != ok) {
    if (%sl.upd.manual) echo -a ScoutLink: $sl.t(update_failed)
    .remove $qt(%f)
    return
  }
  var %v = $remove($read(%f,n,1),v,$cr,$lf,$chr(32))
  .remove $qt(%f)
  if ($sl.newer(%v,$sl.ver)) .timersl.ask 1 1 sl.upd.ask %v
  elseif (%sl.upd.manual) echo -a ScoutLink $sl.ver $+ : $sl.t(up_to_date)
}

alias sl.upd.ask {
  if ($input(ScoutLink $1 ( $+ $sl.ver -> $1 $+ ) - $sl.t(update) ?,yq,ScoutLink)) sl.upd.get
}

alias sl.upd.get {
  var %f = $scriptdir $+ scoutlink.mrc.tmp
  write -c $qt(%f)
  noop $urlget($sl.base $+ /scoutlink.mrc,gf,%f,sl.upd.done)
}

alias sl.upd.done {
  var %f = $scriptdir $+ scoutlink.mrc.tmp
  if ($urlget($1).state != ok || !$read(%f,nw,alias -l sl.ver *)) {
    echo -a ScoutLink: $sl.m(update_broken)
    .remove $qt(%f)
    return
  }
  var %nv = $gettok($read(%f,nw,alias -l sl.ver *),4,32)
  .copy -o $qt(%f) $qt($script)
  .remove $qt(%f)
  echo -a ScoutLink: $replace($sl.m(updated),@NEW@,%nv)
  .timersl.reload 1 1 .reload -rs $qt($script)
}

on *:CONNECT:{
  if ($timer(sl.upd)) return
  if ($version < 7.56) echo -a ScoutLink: $sl.m(old_mirc)
  .timersl.upd 0 86400 sl.upd.check
  .timersl.first 1 30 sl.upd.check
}

alias sl {
  if ($1 == update) sl.upd.check manual
  elseif ($1 == ircop) sl.set ircop $iif($sl.ircop,0,1)
  elseif ($1 == autoreply) sl.set autoreply $iif($sl.autoreply,0,1)
  elseif ($istok(da no sv en,$1,32)) sl.set lang $1
  elseif ($1 == version) echo -a ScoutLink $sl.ver
  else echo -a ScoutLink $sl.ver - /sl update - /sl ircop - /sl autoreply - /sl da/no/sv/en
}

menu nicklist {
  ScoutLink
  .$sl.t(warn)
  ..$sl.rl(swear):sl.go w swear $1
  ..$sl.rl(spam):sl.go w spam $1
  ..$sl.rl(caps):sl.go w caps $1
  ..$sl.rl(date):sl.go w date $1
  ..$sl.rl(nick):sl.go w nick $1
  ..$sl.t(wrong)
  ...#english:wceng $1
  ...#espanol:wcesp $1
  ...#francais:wcfra $1
  ...#deutsch:wcdeu $1
  ...#portuguese:wcpor $1
  ...#italiano:wcita $1
  ...#scandinavia (dk):wcscada $1
  ...#scandinavia (no):wcscano $1
  ...#scandinavia (se):wcscasv $1
  ...#chinese:wcchi $1
  ...#dutch:wcdut $1
  ...#international:wcint $1
  ..-
  ..$sl.t(other):sl.other w $1
  .$sl.t(kick)
  ..$sl.rl(swear):sl.go k swear $1
  ..$sl.rl(spam):sl.go k spam $1
  ..$sl.rl(caps):sl.go k caps $1
  ..$sl.rl(date):sl.go k date $1
  ..$sl.rl(nick):sl.go k nick $1
  ..$sl.t(wrong)
  ...#english:kceng $1
  ...#espanol:kcesp $1
  ...#francais:kcfra $1
  ...#deutsch:kcdeu $1
  ...#portuguese:kcpor $1
  ...#italiano:kcita $1
  ...#scandinavia (dk):kcscada $1
  ...#scandinavia (no):kcscano $1
  ...#scandinavia (se):kcscasv $1
  ...#chinese:kcchi $1
  ...#dutch:kcdut $1
  ...#international:kcint $1
  ..-
  ..$sl.t(other):sl.other k $1
  .$sl.t(ban)
  ..$sl.rl(swear):sl.go kb swear $1
  ..$sl.rl(spam):sl.go kb spam $1
  ..$sl.rl(caps):sl.go kb caps $1
  ..$sl.rl(date):sl.go kb date $1
  ..$sl.rl(nick):sl.go kb nick $1
  ..-
  ..$sl.t(other):sl.other kb $1
  ..$sl.t(ban_wide)
  ...$sl.rl(swear):sl.go kbh swear $1
  ...$sl.rl(spam):sl.go kbh spam $1
  ...$sl.rl(caps):sl.go kbh caps $1
  ...$sl.rl(date):sl.go kbh date $1
  ...$sl.rl(nick):sl.go kbh nick $1
  ...-
  ...$sl.t(other):sl.other kbh $1
  .$sl.t(chat)
  ..$sl.cl(1):sl.go c 1 $1
  ..$sl.cl(2):sl.go c 2 $1
  ..$sl.cl(3):sl.go c 3 $1
  ..$sl.cl(4):sl.go c 4 $1
  ..$sl.cl(5):sl.go c 5 $1
  ..$sl.cl(6):sl.go c 6 $1
  ..$sl.cl(7):sl.go c 7 $1
  ..$sl.cl(8):sl.go c 8 $1
  ..$sl.cl(9):sl.go c 9 $1
  ..$sl.cl(10):sl.go c 10 $1
  ..$sl.cl(11):sl.go c 11 $1
  ..$sl.cl(12):sl.go c 12 $1
  ..$sl.cl(13):sl.go c 13 $1
  ..$sl.cl(14):sl.go c 14 $1
  ..$sl.cl(15):sl.go c 15 $1
  ..$sl.cl(16):sl.go c 16 $1
  ..$sl.cl(17):sl.go c 17 $1
  ..$sl.cl(18):sl.go c 18 $1
  .-
  .ChanServ
  ..Op:msg ChanServ OP $chan $1
  ..Deop:msg ChanServ DEOP $chan $1
  ..Voice:msg ChanServ VOICE $chan $1
  ..Devoice:msg ChanServ DEVOICE $chan $1
  .$iif($sl.ircop,IRCop)
  ..Modus
  ...Admin:.raw MODE $chan +a $1
  ...De-admin:.raw MODE $chan -a $1
  ...Op:.raw MODE $chan +o $1
  ...Deop:.raw MODE $chan -o $1
  ...Voice:.raw MODE $chan +v $1
  ...Devoice:.raw MODE $chan -v $1
  ..Bruker
  ...Whois:.raw WHOIS $1 $1
  ...Userip:.raw USERIP $1
  ...Check:.raw CHECK $1
  ...SAJoin:.raw SAJOIN $1 $$?="Flytt til kanal"
  ...SAPart:.raw SAPART $1 $chan :Moved by $me
  ...Sanick:.raw SANICK $1 $$?="Nytt nick"
  ...Nicklock:.raw NICKLOCK $1 $$?="Nytt nick"
  ...Nickunlock:.raw NICKUNLOCK $1
  ...NS sendpass:.raw PRIVMSG NickServ :SENDPASS $1
  ..Kanal
  ...Registrer:.raw PRIVMSG ChanServ :REGISTER $chan
  ...Chaninfo:.raw PRIVMSG ChanServ :INFO $chan
  ...Invite only:.raw MODE $chan +i
  ...Fjern invite only:.raw MODE $chan -i
  ...Moderert:.raw MODE $chan +m
  ...Fjern moderert:.raw MODE $chan -m
  ...Flood 4-3:.raw MODE $chan +f 4:3
  ...Flood 5-2:.raw MODE $chan +f 5:2
  ...Fjern flood:.raw MODE $chan -f
  ...Userlimit 40:.raw MODE $chan +l 40
  ...Userlimit 80:.raw MODE $chan +l 80
  ...Fjern userlimit:.raw MODE $chan -l
  ...Topiclock på:.raw PRIVMSG ChanServ :SET $chan TOPICLOCK ON
  ...Topiclock av:.raw PRIVMSG ChanServ :SET $chan TOPICLOCK OFF
  ...Endre topic:.raw PRIVMSG ChanServ :TOPIC $chan $$?="Ny topic"
  ..Gline (ident@host)
  ...Swearing
  ....1h:sl.rawmask ui $1 GLINE @MASK@ 1h :Swearing in $chan
  ....1d:sl.rawmask ui $1 GLINE @MASK@ 1d :Swearing in $chan
  ....7d:sl.rawmask ui $1 GLINE @MASK@ 7d :Swearing in $chan
  ...Flooding
  ....1h:sl.rawmask ui $1 GLINE @MASK@ 1h :Flooding in $chan
  ....1d:sl.rawmask ui $1 GLINE @MASK@ 1d :Flooding in $chan
  ....7d:sl.rawmask ui $1 GLINE @MASK@ 7d :Flooding in $chan
  ...Annen grunn
  ....1h:sl.rawmask ui $1 GLINE @MASK@ 1h : $+ $$?="Grunn"
  ....1d:sl.rawmask ui $1 GLINE @MASK@ 1d : $+ $$?="Grunn"
  ....7d:sl.rawmask ui $1 GLINE @MASK@ 7d : $+ $$?="Grunn"
  ..Gline (*@host)
  ...Swearing
  ....1h:sl.rawmask uh $1 GLINE @MASK@ 1h :Swearing in $chan
  ....1d:sl.rawmask uh $1 GLINE @MASK@ 1d :Swearing in $chan
  ....7d:sl.rawmask uh $1 GLINE @MASK@ 7d :Swearing in $chan
  ...Flooding
  ....1h:sl.rawmask uh $1 GLINE @MASK@ 1h :Flooding in $chan
  ....1d:sl.rawmask uh $1 GLINE @MASK@ 1d :Flooding in $chan
  ....7d:sl.rawmask uh $1 GLINE @MASK@ 7d :Flooding in $chan
  ...Annen grunn
  ....1h:sl.rawmask uh $1 GLINE @MASK@ 1h : $+ $$?="Grunn"
  ....1d:sl.rawmask uh $1 GLINE @MASK@ 1d : $+ $$?="Grunn"
  ....7d:sl.rawmask uh $1 GLINE @MASK@ 7d : $+ $$?="Grunn"
  ..Gline verktøy
  ...Fjern gline:.raw GLINE - $+ $$?="ident@host"
  ...Liste:.raw STATS G
  .-
  .$sl.t(languages)
  ..Dansk
  ...Advar
  ....Bande:wsweard $1
  ....Spam:wspamd $1
  ....Store bogstaver:wcapsd $1
  ....Dating:wdated $1
  ....Grimt nick:wnickd $1
  ...Kick
  ....Bande:ksweard $1
  ....Spam:kspamd $1
  ....Store bogstaver:kcapsd $1
  ....Dating:kdated $1
  ....Grimt nick:knickd $1
  ...Ban 10 min
  ....Bande:kbsweard $1
  ....Spam:kbspamd $1
  ....Store bogstaver:kbcapsd $1
  ....Dating:kbdated $1
  ....Grimt nick:kbnickd $1
  ...Hele adressen (*!*@host)
  ....Bande:kbhsweard $1
  ....Spam:kbhspamd $1
  ....Store bogstaver:kbhcapsd $1
  ....Dating:kbhdated $1
  ....Grimt nick:kbhnickd $1
  ...Start en snak
  ....Aktivitet:say $1 $+ , hvad synes du er den sjoveste spejderaktivitet?
  ....Tur:say $1 $+ , hvornår var du sidst på spejdertur? :)
  ....Mad:say $1 $+ , hvad er din yndlingsmad?
  ....Turmad:say $1 $+ , hvad er det bedste du har lavet over bål?
  ....Mærke:say $1 $+ , hvilket aktivitetsmærke er dit yndlingsmærke?
  ....Spil:say $1 $+ , hvilken leg er din yndlingsleg til spejder?
  ....Job:say $1 $+ , hvad vil du arbejde med, når du bliver stor?
  ....Lejr:say $1 $+ , har du været på spejderlejr? Hvad er det bedste ved at være på lejr?
  ....Dyr:say $1 $+ , hvad er dit yndlingsdyr?
  ....Sang:say $1 $+ , hvad er din yndlingssang at synge ved bålet?
  ....Bål:say $1 $+ , hvad kan du bedst lide at lave ved bålet?
  ....Knob:say $1 $+ , hvilket knob er du bedst til?
  ....Gruppe:say $1 $+ , hvad hedder din spejdergruppe, og hvor ligger den?
  ....Hobby:say $1 $+ , hvad kan du allerbedst lide at lave i din fritid?
  ....Film:say $1 $+ , hvilken film har du set for nylig, som du kan anbefale?
  ....Sport:say $1 $+ , dyrker du nogen sport ved siden af spejder?
  ....Natur:say $1 $+ , hvad er det flotteste sted, du har været i naturen?
  ....Telt:say $1 $+ , har du sovet i telt? Hvordan gik det? :)
  ..Norsk
  ...Advar
  ....Banning:wswearn $1
  ....Spam:wspamn $1
  ....Store bokstaver:wcapsn $1
  ....Dating:wdaten $1
  ....Stygt nick:wnickn $1
  ...Kick
  ....Banning:kswearn $1
  ....Spam:kspamn $1
  ....Store bokstaver:kcapsn $1
  ....Dating:kdaten $1
  ....Stygt nick:knickn $1
  ...Ban 10 min
  ....Banning:kbswearn $1
  ....Spam:kbspamn $1
  ....Store bokstaver:kbcapsn $1
  ....Dating:kbdaten $1
  ....Stygt nick:kbnickn $1
  ...Hele adressen (*!*@host)
  ....Banning:kbhswearn $1
  ....Spam:kbhspamn $1
  ....Store bokstaver:kbhcapsn $1
  ....Dating:kbhdaten $1
  ....Stygt nick:kbhnickn $1
  ...Start en prat
  ....Aktivitet:say $1 $+ , hva synes du er den aller artigste speideraktiviteten?
  ....Tur:say $1 $+ , når var du sist på speidertur? :)
  ....Mat:say $1 $+ , hva er din favorittmat?
  ....Turmat:say $1 $+ , hva er det beste du har laget på bål?
  ....Merke:say $1 $+ , hvilket aktivitetsmerke er ditt favorittmerke?
  ....Lek:say $1 $+ , hvilken lek er din favorittlek i speideren?
  ....Jobb:say $1 $+ , hva har du lyst til å jobbe med når du blir stor?
  ....Leir:say $1 $+ , har du vært på speiderleir? Hva er det beste med å være på leir?
  ....Dyr:say $1 $+ , hva er ditt favorittdyr?
  ....Sang:say $1 $+ , hvilken sang liker du best å synge rundt bålet?
  ....Bål:say $1 $+ , hva liker du best å gjøre ved bålet?
  ....Knute:say $1 $+ , hvilken knute er du best på?
  ....Gruppe:say $1 $+ , hva heter speidergruppa di, og hvor holder dere til?
  ....Hobby:say $1 $+ , hva liker du aller best å gjøre på fritida?
  ....Film:say $1 $+ , hvilken film har du sett i det siste som du kan anbefale?
  ....Sport:say $1 $+ , driver du med noe sport ved siden av speideren?
  ....Natur:say $1 $+ , hva er det fineste stedet du har vært i naturen?
  ....Telt:say $1 $+ , har du sovet i telt? Hvordan gikk det? :)
  ..Svenska
  ...Varna
  ....Svordomar:wswears $1
  ....Spam:wspams $1
  ....Versaler:wcapss $1
  ....Dejting:wdates $1
  ....Fult nick:wnicks $1
  ...Kicka
  ....Svordomar:kswears $1
  ....Spam:kspams $1
  ....Versaler:kcapss $1
  ....Dejting:kdates $1
  ....Fult nick:knicks $1
  ...Banna 10 min
  ....Svordomar:kbswears $1
  ....Spam:kbspams $1
  ....Versaler:kbcapss $1
  ....Dejting:kbdates $1
  ....Fult nick:kbnicks $1
  ...Hela adressen (*!*@host)
  ....Svordomar:kbhswears $1
  ....Spam:kbhspams $1
  ....Versaler:kbhcapss $1
  ....Dejting:kbhdates $1
  ....Fult nick:kbhnicks $1
  ...Starta ett samtal
  ....Aktivitet:say $1 $+ , vad tycker du är den roligaste scoutaktiviteten?
  ....Tur:say $1 $+ , när var du senast på hajk? :)
  ....Mat:say $1 $+ , vad är din favoritmat?
  ....Turmat:say $1 $+ , vad är det godaste du har lagat över lägereld?
  ....Märke:say $1 $+ , vilket aktivitetsmärke är ditt favoritmärke?
  ....Spel:say $1 $+ , vilken lek är din favoritlek på scouterna?
  ....Jobb:say $1 $+ , vad vill du jobba med när du blir stor?
  ....Läger:say $1 $+ , har du varit på scoutläger? Vad är det bästa med att vara på läger?
  ....Djur:say $1 $+ , vilket är ditt favoritdjur?
  ....Sång:say $1 $+ , vilken sång tycker du bäst om att sjunga vid lägerelden?
  ....Eld:say $1 $+ , vad tycker du är roligast att göra vid lägerelden?
  ....Knop:say $1 $+ , vilken knop är du bäst på?
  ....Kår:say $1 $+ , vad heter din scoutkår, och var håller ni till?
  ....Hobby:say $1 $+ , vad gör du helst på fritiden?
  ....Film:say $1 $+ , vilken film har du sett på sistone som du kan rekommendera?
  ....Sport:say $1 $+ , håller du på med någon sport vid sidan av scouterna?
  ....Natur:say $1 $+ , vilket är det finaste stället du har varit på i naturen?
  ....Tält:say $1 $+ , har du sovit i tält? Hur gick det? :)
  ..English
  ...Warn
  ....Swearing:wsweare $1
  ....Spam:wspame $1
  ....Caps lock:wcapse $1
  ....Dating:wdatee $1
  ....Bad nick:wnicke $1
  ...Kick
  ....Swearing:ksweare $1
  ....Spam:kspame $1
  ....Caps lock:kcapse $1
  ....Dating:kdatee $1
  ....Bad nick:knicke $1
  ...Ban 10 min
  ....Swearing:kbsweare $1
  ....Spam:kbspame $1
  ....Caps lock:kbcapse $1
  ....Dating:kbdatee $1
  ....Bad nick:kbnicke $1
  ...Whole address (*!*@host)
  ....Swearing:kbhsweare $1
  ....Spam:kbhspame $1
  ....Caps lock:kbhcapse $1
  ....Dating:kbhdatee $1
  ....Bad nick:kbhnicke $1
  ...Start a chat
  ....Activity:say $1 $+ , what is your favourite Scouting activity?
  ....Camping:say $1 $+ , when did you last go camping? :)
  ....Food:say $1 $+ , what is your favourite food?
  ....Badge:say $1 $+ , what is your favourite Scout badge?
  ....Games:say $1 $+ , what is your favourite game to play at Scouts?
  ....Job:say $1 $+ , what job do you want to do when you're older?
  ....Animal:say $1 $+ , what is your favourite animal?
  ....Song:say $1 $+ , what is your favourite song to sing round the campfire?
  ....Campfire:say $1 $+ , what do you like best to do at the campfire?
  ....Knots:say $1 $+ , which knot are you best at?
  ....Group:say $1 $+ , what is your Scout group called, and where is it based?
  ....Hobby:say $1 $+ , what do you like doing most in your free time?
  ....Film:say $1 $+ , seen any good films lately that you can recommend?
  ....Sport:say $1 $+ , do you do any sport besides Scouting?
  ....Nature:say $1 $+ , what is the most beautiful place you have been in nature?
  ....Tent:say $1 $+ , have you slept in a tent? How did it go? :)
  .$sl.t(settings)
  ..$sl.t(language)
  ...$style($iif($sl.lang == da,1,0)) Dansk:sl.set lang da
  ...$style($iif($sl.lang == no,1,0)) Norsk:sl.set lang no
  ...$style($iif($sl.lang == sv,1,0)) Svenska:sl.set lang sv
  ...$style($iif($sl.lang == en,1,0)) English:sl.set lang en
  ..$style($iif($sl.ircop,1,0)) $sl.t(ircop_toggle):sl.set ircop $iif($sl.ircop,0,1)
  ..$style($iif($sl.autoreply,1,0)) $sl.t(autoreply):sl.set autoreply $iif($sl.autoreply,0,1)
  ..-
  ..$sl.t(update):sl.upd.check manual
  ..$sl.t(version) $sl.ver:sl version
}

alias wsweard say $$1 - Vær venlig at lade være med at bande. ( Læs vores regler på www.scoutlink.net/rules )
alias ksweard msg ChanServ KICK $chan $$1 Det er ikke tilladt at bande på ScoutLink! ( Læs vores regler på www.scoutlink.net/rules )
alias kbsweard sl.kb 0 $chan $$1 Det er ikke tilladt at bande på ScoutLink! ( For mere information, se www.scoutlink.net/banned )
alias kbhsweard sl.kb 2 $chan $$1 Det er ikke tilladt at bande på ScoutLink! ( For mere information, se www.scoutlink.net/banned )
alias wspamd say $$1 - Vær venlig ikke at floode. ( Læs vores regler på www.scoutlink.net/rules )
alias kspamd msg ChanServ KICK $chan $$1 Vær venlig ikke at floode kanalen. ( Læs vores regler på www.scoutlink.net/rules )
alias kbspamd sl.kb 0 $chan $$1 Vær venlig ikke at floode kanalen. ( For mere information, se www.scoutlink.net/banned )
alias kbhspamd sl.kb 2 $chan $$1 Vær venlig ikke at floode kanalen. ( For mere information, se www.scoutlink.net/banned )
alias wcapsd say $$1 - Brug ikke store bogstaver! - det er som at RÅBE! ( Læs vores regler på www.scoutlink.net/rules )
alias kcapsd msg ChanServ KICK $chan $$1 Brug ikke store bogstaver - det er som at RÅBE! ( Læs vores regler på www.scoutlink.net/rules )
alias kbcapsd sl.kb 0 $chan $$1 Brug ikke store bogstaver - det er som at RÅBE! ( For mere information, se www.scoutlink.net/banned )
alias kbhcapsd sl.kb 2 $chan $$1 Brug ikke store bogstaver - det er som at RÅBE! ( For mere information, se www.scoutlink.net/banned )
alias wdated say $$1 - ScoutLink er en spejderchat - IKKE et sted at finde en kæreste. ( Læs vores regler på www.scoutlink.net/rules )
alias kdated msg ChanServ KICK $chan $$1 ScoutLink er en spejderchat - IKKE en datingside. ( Læs vores regler på www.scoutlink.net/rules )
alias kbdated sl.kb 0 $chan $$1 ScoutLink er en spejderchat - IKKE en datingside. ( For mere information, se www.scoutlink.net/banned )
alias kbhdated sl.kb 2 $chan $$1 ScoutLink er en spejderchat - IKKE en datingside. ( For mere information, se www.scoutlink.net/banned )
alias wnickd msg $$1 Dit nick er upassende for ScoutLink. Skift det med kommandoen /nick nytnick, hvor du erstatter nytnick med dit NYE nick. ( Læs vores regler på www.scoutlink.net/rules )
alias knickd msg ChanServ KICK $chan $$1 Dit nick er upassende for ScoutLink. Skift det venligst! ( Læs vores regler på www.scoutlink.net/rules )
alias kbnickd sl.kb 0 $chan $$1 Dit nick er upassende for ScoutLink. Skift det venligst! ( For mere information, se www.scoutlink.net/banned )
alias kbhnickd sl.kb 2 $chan $$1 Dit nick er upassende for ScoutLink. Skift det venligst! ( For mere information, se www.scoutlink.net/banned )
alias wod say $$1 - $$2- ( Læs vores regler på www.scoutlink.net/rules )
alias kod msg ChanServ KICK $chan $$1 $$2- ( Læs vores regler på www.scoutlink.net/rules )
alias kbod sl.kb 0 $chan $$1 $$2- ( For mere information, se www.scoutlink.net/banned )
alias kbhod sl.kb 2 $chan $$1 $$2- ( For mere information, se www.scoutlink.net/banned )
alias wswearn say $$1 - Vær så snill og IKKE bann! ( Les reglene våre på www.scoutlink.net/rules )
alias kswearn msg ChanServ KICK $chan $$1 Stygt språk er ikke tillatt i kanalen! ( Les reglene våre på www.scoutlink.net/rules )
alias kbswearn sl.kb 0 $chan $$1 Stygt språk er ikke tillatt i kanalen! ( For mer informasjon, se www.scoutlink.net/banned )
alias kbhswearn sl.kb 2 $chan $$1 Stygt språk er ikke tillatt i kanalen! ( For mer informasjon, se www.scoutlink.net/banned )
alias wspamn say $$1 - Ikke flood kanalen! (ikke send masse unødvendige meldinger) ( Les reglene våre på www.scoutlink.net/rules )
alias kspamn msg ChanServ KICK $chan $$1 Ikke flood kanalen! ( Les reglene våre på www.scoutlink.net/rules )
alias kbspamn sl.kb 0 $chan $$1 Ikke flood kanalen! ( For mer informasjon, se www.scoutlink.net/banned )
alias kbhspamn sl.kb 2 $chan $$1 Ikke flood kanalen! ( For mer informasjon, se www.scoutlink.net/banned )
alias wcapsn say $$1 - Ikke bruk store bokstaver - det regnes som ROPING! ( Les reglene våre på www.scoutlink.net/rules )
alias kcapsn msg ChanServ KICK $chan $$1 Ikke bruk store bokstaver! Det regnes som ROPING! ( Les reglene våre på www.scoutlink.net/rules )
alias kbcapsn sl.kb 0 $chan $$1 Ikke bruk store bokstaver! Det regnes som ROPING! ( For mer informasjon, se www.scoutlink.net/banned )
alias kbhcapsn sl.kb 2 $chan $$1 Ikke bruk store bokstaver! Det regnes som ROPING! ( For mer informasjon, se www.scoutlink.net/banned )
alias wdaten say $$1 - ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste. ( Les reglene våre på www.scoutlink.net/rules )
alias kdaten msg ChanServ KICK $chan $$1 ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste. ( Les reglene våre på www.scoutlink.net/rules )
alias kbdaten sl.kb 0 $chan $$1 ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste. ( For mer informasjon, se www.scoutlink.net/banned )
alias kbhdaten sl.kb 2 $chan $$1 ScoutLink er en speiderchat - IKKE et sted for å finne kjæreste. ( For mer informasjon, se www.scoutlink.net/banned )
alias wnickn msg $$1 Nicket ditt er upassende for ScoutLink. Bytt det med kommandoen /nick nyttnick, der du bytter ut nyttnick med det NYE nicket ditt. ( Les reglene våre på www.scoutlink.net/rules )
alias knickn msg ChanServ KICK $chan $$1 Nicket ditt er upassende. Vennligst bytt det! ( Les reglene våre på www.scoutlink.net/rules )
alias kbnickn sl.kb 0 $chan $$1 Nicket ditt er upassende. Vennligst bytt det! ( For mer informasjon, se www.scoutlink.net/banned )
alias kbhnickn sl.kb 2 $chan $$1 Nicket ditt er upassende. Vennligst bytt det! ( For mer informasjon, se www.scoutlink.net/banned )
alias won say $$1 - $$2- ( Les reglene våre på www.scoutlink.net/rules )
alias kon msg ChanServ KICK $chan $$1 $$2- ( Les reglene våre på www.scoutlink.net/rules )
alias kbon sl.kb 0 $chan $$1 $$2- ( For mer informasjon, se www.scoutlink.net/banned )
alias kbhon sl.kb 2 $chan $$1 $$2- ( For mer informasjon, se www.scoutlink.net/banned )
alias wswears say $$1 - Svär inte här. ( Läs reglerna på www.scoutlink.net/rules )
alias kswears msg ChanServ KICK $chan $$1 Det är inte tillåtet att svära på ScoutLink! ( Läs reglerna på www.scoutlink.net/rules )
alias kbswears sl.kb 0 $chan $$1 Det är inte tillåtet att svära på ScoutLink! ( För mer information, se www.scoutlink.net/banned )
alias kbhswears sl.kb 2 $chan $$1 Det är inte tillåtet att svära på ScoutLink! ( För mer information, se www.scoutlink.net/banned )
alias wspams say $$1 - Översvämma inte kanalen med skräp och struntprat. ( Läs reglerna på www.scoutlink.net/rules )
alias kspams msg ChanServ KICK $chan $$1 Översvämma inte kanalen med skräp och struntprat. ( Läs reglerna på www.scoutlink.net/rules )
alias kbspams sl.kb 0 $chan $$1 Översvämma inte kanalen med skräp och struntprat. ( För mer information, se www.scoutlink.net/banned )
alias kbhspams sl.kb 2 $chan $$1 Översvämma inte kanalen med skräp och struntprat. ( För mer information, se www.scoutlink.net/banned )
alias wcapss say $$1 - Använd inte stora bokstäver - det räknas som att skrika och det gör ont i öronen! ( Läs reglerna på www.scoutlink.net/rules )
alias kcapss msg ChanServ KICK $chan $$1 Använd inte stora bokstäver - det räknas som att SKRIKA! ( Läs reglerna på www.scoutlink.net/rules )
alias kbcapss sl.kb 0 $chan $$1 Använd inte stora bokstäver - det räknas som att SKRIKA! ( För mer information, se www.scoutlink.net/banned )
alias kbhcapss sl.kb 2 $chan $$1 Använd inte stora bokstäver - det räknas som att SKRIKA! ( För mer information, se www.scoutlink.net/banned )
alias wdates say $$1 - ScoutLink är en scoutchatt - INTE ett ställe att dejta på! ( Läs reglerna på www.scoutlink.net/rules )
alias kdates msg ChanServ KICK $chan $$1 ScoutLink är en scoutchatt - INTE ett ställe att dejta på! ( Läs reglerna på www.scoutlink.net/rules )
alias kbdates sl.kb 0 $chan $$1 ScoutLink är en scoutchatt - INTE ett ställe att dejta på! ( För mer information, se www.scoutlink.net/banned )
alias kbhdates sl.kb 2 $chan $$1 ScoutLink är en scoutchatt - INTE ett ställe att dejta på! ( För mer information, se www.scoutlink.net/banned )
alias wnicks msg $$1 Ditt nick är olämpligt för ScoutLink. Byt det med kommandot /nick nyttnick, där du byter ut nyttnick mot ditt NYA nick. ( Läs reglerna på www.scoutlink.net/rules )
alias knicks msg ChanServ KICK $chan $$1 Ditt nick är olämpligt för ScoutLink. Byt det, tack! ( Läs reglerna på www.scoutlink.net/rules )
alias kbnicks sl.kb 0 $chan $$1 Ditt nick är olämpligt för ScoutLink. Byt det, tack! ( För mer information, se www.scoutlink.net/banned )
alias kbhnicks sl.kb 2 $chan $$1 Ditt nick är olämpligt för ScoutLink. Byt det, tack! ( För mer information, se www.scoutlink.net/banned )
alias wos say $$1 - $$2- ( Läs reglerna på www.scoutlink.net/rules )
alias kos msg ChanServ KICK $chan $$1 $$2- ( Läs reglerna på www.scoutlink.net/rules )
alias kbos sl.kb 0 $chan $$1 $$2- ( För mer information, se www.scoutlink.net/banned )
alias kbhos sl.kb 2 $chan $$1 $$2- ( För mer information, se www.scoutlink.net/banned )
alias wsweare say $$1 - Please do NOT swear in here. ( Read our rules at www.scoutlink.net/rules )
alias ksweare msg ChanServ KICK $chan $$1 No swearing allowed on ScoutLink! ( Read our rules at www.scoutlink.net/rules )
alias kbsweare sl.kb 0 $chan $$1 No swearing allowed on ScoutLink! ( For more information go to www.scoutlink.net/banned )
alias kbhsweare sl.kb 2 $chan $$1 No swearing allowed on ScoutLink! ( For more information go to www.scoutlink.net/banned )
alias wspame say $$1 - Please don't flood the channel with rubbish. ( Read our rules at www.scoutlink.net/rules )
alias kspame msg ChanServ KICK $chan $$1 Please don't flood the channel with rubbish. ( Read our rules at www.scoutlink.net/rules )
alias kbspame sl.kb 0 $chan $$1 Please don't flood the channel with rubbish. ( For more information go to www.scoutlink.net/banned )
alias kbhspame sl.kb 2 $chan $$1 Please don't flood the channel with rubbish. ( For more information go to www.scoutlink.net/banned )
alias wcapse say $$1 - Please don't use capital letters - it counts as SHOUTING and it hurts our ears! ( Read our rules at www.scoutlink.net/rules )
alias kcapse msg ChanServ KICK $chan $$1 Don't use capital letters - it counts as SHOUTING! ( Read our rules at www.scoutlink.net/rules )
alias kbcapse sl.kb 0 $chan $$1 Don't use capital letters - it counts as SHOUTING! ( For more information go to www.scoutlink.net/banned )
alias kbhcapse sl.kb 2 $chan $$1 Don't use capital letters - it counts as SHOUTING! ( For more information go to www.scoutlink.net/banned )
alias wdatee say $$1 - ScoutLink is a scout chat - NOT a dating service. ( Read our rules at www.scoutlink.net/rules )
alias kdatee msg ChanServ KICK $chan $$1 ScoutLink is a scout chat - NOT a dating service. ( Read our rules at www.scoutlink.net/rules )
alias kbdatee sl.kb 0 $chan $$1 ScoutLink is a scout chat - NOT a dating service. ( For more information go to www.scoutlink.net/banned )
alias kbhdatee sl.kb 2 $chan $$1 ScoutLink is a scout chat - NOT a dating service. ( For more information go to www.scoutlink.net/banned )
alias wnicke msg $$1 Your nick is not suitable for ScoutLink. Please change it with the command /nick newnick, replacing newnick with your NEW nick. ( Read our rules at www.scoutlink.net/rules )
alias knicke msg ChanServ KICK $chan $$1 Your nick is not suitable for ScoutLink. Please change it! ( Read our rules at www.scoutlink.net/rules )
alias kbnicke sl.kb 0 $chan $$1 Your nick is not suitable for ScoutLink. Please change it! ( For more information go to www.scoutlink.net/banned )
alias kbhnicke sl.kb 2 $chan $$1 Your nick is not suitable for ScoutLink. Please change it! ( For more information go to www.scoutlink.net/banned )
alias woe say $$1 - $$2- ( Read our rules at www.scoutlink.net/rules )
alias koe msg ChanServ KICK $chan $$1 $$2- ( Read our rules at www.scoutlink.net/rules )
alias kboe sl.kb 0 $chan $$1 $$2- ( For more information go to www.scoutlink.net/banned )
alias kbhoe sl.kb 2 $chan $$1 $$2- ( For more information go to www.scoutlink.net/banned )
alias wceng say $$1 - If you want to write in English, please /part $chan and /join #english
alias kceng msg ChanServ KICK $chan $$1 If you want to write in English, please /join #english
alias wcesp say $$1 - Si quieres hablar en español, escribe /part $chan y /join #espanol
alias kcesp msg ChanServ KICK $chan $$1 Si quieres hablar en español, escribe /join #espanol
alias wcfra say $$1 - Pour parler en français, tapez /part $chan puis /join #francais. Merci !
alias kcfra msg ChanServ KICK $chan $$1 Pour parler en français, tapez /join #francais. Merci !
alias wcdeu say $$1 - Wenn du Deutsch schreiben möchtest, tippe bitte /part $chan und /join #deutsch
alias kcdeu msg ChanServ KICK $chan $$1 Wenn du Deutsch schreiben möchtest, tippe bitte /join #deutsch
alias wcpor say $$1 - Se você quer falar português, por favor digite /part $chan e /join #portuguese
alias kcpor msg ChanServ KICK $chan $$1 Se você quer falar português, por favor digite /join #portuguese
alias wcita say $$1 - Se vuoi parlare italiano, scrivi /part $chan e /join #italiano
alias kcita msg ChanServ KICK $chan $$1 Se vuoi parlare italiano, scrivi /join #italiano
alias wcscada say $$1 - Hvis du vil skrive på dansk, så skriv /part $chan og /join #scandinavia
alias kcscada msg ChanServ KICK $chan $$1 Hvis du vil skrive på dansk, så skriv /join #scandinavia
alias wcscano say $$1 - Hvis du vil skrive på norsk, vennligst skriv /part $chan og /join #scandinavia
alias kcscano msg ChanServ KICK $chan $$1 Hvis du vil skrive på norsk, vennligst skriv /join #scandinavia
alias wcscasv say $$1 - Om du vill prata svenska, vänligen skriv /part $chan och /join #scandinavia
alias kcscasv msg ChanServ KICK $chan $$1 Om du vill prata svenska, vänligen skriv /join #scandinavia
alias wcchi say $$1 - 如果你想说中文，请输入 /part $chan 然后 /join #chinese
alias kcchi msg ChanServ KICK $chan $$1 如果你想说中文，请输入 /join #chinese
alias wcdut say $$1 - Als je Nederlands wilt praten, typ /part $chan en /join #dutch
alias kcdut msg ChanServ KICK $chan $$1 Als je Nederlands wilt praten, typ /join #dutch
alias wcint say $$1 - The only languages allowed in $chan are Norwegian, Danish and Swedish. To chat in another language, please /part $chan and /join #international
alias kcint msg ChanServ KICK $chan $$1 The only languages allowed in $chan are Norwegian, Danish and Swedish. To chat in another language, please /join #international
alias rules me reminds people to read the ScoutLink rules at https://scoutlink.net/rules
alias regler say Husk å lese ScoutLink-reglene på https://scoutlink.net/rules
alias safety say Please remember to read the safety info at https://www.scoutlink.net/safety/
alias sikkerhet say Husk å lese sikkerhetsinformasjonen på https://www.scoutlink.net/safety/

on *:OPEN:?:*:{
  if (!$sl.autoreply) return
  if ($istok(ChanServ NickServ MemoServ OperServ BotServ HostServ Global,$nick,32)) return
  var %n = $ini($sl.ini,autoreply,0)
  if (%n) {
    var %i = 1
    while (%i <= %n) {
      .msg $nick $replace($readini($sl.ini,n,autoreply,$ini($sl.ini,autoreply,%i)),$+($chr(123),nick,$chr(125)),$nick)
      inc %i
    }
    return
  }
  .msg $nick Hello $nick $+ ! I normally don't reply to private messages. Try talking in the channel so more people can join in. If you need help, join #help (type /join #help) or tell me what you need help with.
  .msg $nick If you just want to chat, please use the channels instead of private messages (see https://www.scoutlink.net/rules/)
}
