# NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.
# SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.
# DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.
# EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.
__module_name__ = "ScoutLink"
__module_version__ = __VERSION__
__module_description__ = "ScoutLink Scandinavia ChanOp and IRCop tools"

import json
import os
import threading
import urllib.request

try:
    import hexchat
except ImportError:
    import zoitechat as hexchat

DATA = __DATA__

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


def _kickban(chan, nick, kind, text, minutes=None):
    ctx = hexchat.get_context()
    if minutes is None:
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

        if minutes > 0:
            hexchat.hook_timer(minutes * 60 * 1000, unban)

    _with_userhost(nick, go)


def _minutes(word):
    if word.lower() in ("perm", "permanent", "0"):
        return 0
    value = int(word)
    if value < 1:
        raise ValueError(word)
    return value


def _am_op(chan):
    me = hexchat.get_info("nick") or ""
    for u in hexchat.get_list("users") or []:
        if hexchat.nickcmp(u.nick, me) == 0:
            return bool(u.prefix) and u.prefix[0] in "@&~"
    return False


def _timed_ban(chan, nick, minutes, reason_id):
    lang = _current_lang()
    end = _ending(lang, "ban")
    if reason_id:
        r = _reason(reason_id)
        if r is None:
            raise KeyError(reason_id)
        text = "{} ( {} )".format(_fill(r["kick"][lang], nick, chan), end)
    else:
        text = end
    if minutes == 0 and not _am_op(chan):
        hexchat.prnt("ScoutLink: " + _m("ban_perm_ops"))
        return
    _kickban(chan, nick, "ident", text, minutes)


def _quick(lang, ci, ii, chan):
    cat = DATA["quickchat"][lang][ci - 1]
    _say(chan, cat["items"][ii - 1]["text"].replace("{chan}", chan))


def _quick_list():
    lang = _current_lang()
    for ci, cat in enumerate(DATA["quickchat"][lang], 1):
        hexchat.prnt("  {} {}: {}".format(ci, cat["category"], ", ".join(
            "{}={}".format(ii, it["label"]) for ii, it in enumerate(cat["items"], 1))))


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
    p("  /slban <nick> <minutes|perm> [reason-id]   /sl quick [<lang>] <category> <nr>")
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
        elif action == "ban":
            _timed_ban(chan, args[1], _minutes(args[2]), args[3] if len(args) > 3 else "")
        elif action == "bani":
            _timed_ban(chan, args[2], _minutes(args[3]), args[1])
        elif action == "banask":
            hexchat.command('getstr " " "sl bani {} {}" "{}"'.format(args[1], args[2], _t("ban_min_prompt")))
        elif action == "quick":
            if len(args) < 3:
                _quick_list()
                return
            lang = _lang(args[1]) if len(args) > 3 else _current_lang()
            first = 2 if len(args) > 3 else 1
            _quick(lang, int(args[first]), int(args[first + 1]), chan)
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


def _quick_menu(base, lang):
    _menu(base)
    for ci, cat in enumerate(DATA["quickchat"][lang], 1):
        _menu("{}/{}".format(base, cat["category"]))
        for ii, it in enumerate(cat["items"], 1):
            _menu("{}/{}/{}".format(base, cat["category"], it["label"]), "sl quick {} {} {}".format(lang, ci, ii))


def _build_menu():
    hexchat.command('menu del "{}"'.format(ROOT))
    lang = _current_lang()
    _menu(ROOT)
    _reason_menu("{}/{}".format(ROOT, _t("warn")), "warn", "warno", lang, wrong="wc")
    _reason_menu("{}/{}".format(ROOT, _t("kick")), "kick", "kicko", lang, wrong="kc")
    ban = "{}/{}".format(ROOT, _t("ban"))
    _reason_menu(ban, "kb", "kbo", lang)
    _reason_menu("{}/{}".format(ban, _t("ban_wide")), "kbh", "kbho", lang)
    dur = "{}/{}".format(ROOT, _t("ban_for"))
    _menu(dur)
    for key, arg in (("ban_five", "5"), ("ban_thirty", "30"), ("ban_hour", "60"), ("ban_day", "1440"), ("ban_perm", "perm")):
        _menu("{}/{}".format(dur, _t(key)))
        for r in DATA["reasons"]:
            _menu("{}/{}/{}".format(dur, _t(key), r["label"][lang]), "sl bani {} %s {}".format(r["id"], arg))
    _menu("{}/{}".format(dur, _t("ban_custom")))
    for r in DATA["reasons"]:
        _menu("{}/{}/{}".format(dur, _t("ban_custom"), r["label"][lang]), "sl banask {} %s".format(r["id"]))
    chat = "{}/{}".format(ROOT, _t("chat"))
    _menu(chat)
    for i, key in enumerate(DATA["starters"][lang], 1):
        _menu("{}/{}".format(chat, key), "sl start {} {} %s".format(lang, i))
    quick = "{}/{}".format(ROOT, _t("quick"))
    _quick_menu(quick, lang)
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
        _quick_menu("{}/{}".format(base, _t("quick", l)), l)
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
    hexchat.hook_command("SLBAN", _make_alias(["ban"], True), help="/SLBAN <nick> <minutes|perm> [reason-id]")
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
