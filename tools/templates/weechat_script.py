# NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.
# SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.
# DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.
# EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.
import os

import weechat

NAME = "scoutlink"
VERSION = __VERSION__
DATA = __DATA__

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


def _ban_now(buffer, chan, nick, kind, text, minutes, userhost):
    user, _, host = userhost.partition("@")
    mask = "*!{}@{}".format(user, host) if kind == "ident" else "*!*@{}".format(host)
    _cmd(buffer, "/mode {} +b {}".format(chan, mask))
    _kick(buffer, chan, nick, text)
    if minutes > 0:
        weechat.hook_timer(minutes * 60 * 1000, 0, 1, "_unban", "\t".join((buffer, chan, mask)))


def _kickban(buffer, chan, nick, kind, text, minutes=None):
    server, _ = _ctx(buffer)
    if minutes is None:
        minutes = DATA["kickban"]["minutes"]
    userhost = _host(server, chan, nick)
    if userhost:
        _ban_now(buffer, chan, nick, kind, text, minutes, userhost)
        return
    _pending[(server, nick.lower())] = (buffer, chan, nick, kind, text, minutes)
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


def _minutes(word):
    if word.lower() in ("perm", "permanent", "0"):
        return 0
    value = int(word)
    if value < 1:
        raise ValueError(word)
    return value


def _am_op(server, chan):
    me = weechat.info_get("irc_nick", server)
    il = weechat.infolist_get("irc_nick", "", "{},{},{}".format(server, chan, me))
    prefix = ""
    if il:
        if weechat.infolist_next(il):
            prefix = weechat.infolist_string(il, "prefix")
        weechat.infolist_free(il)
    return bool(prefix.strip()) and prefix.strip()[0] in "@&~"


def _timed_ban(buffer, chan, nick, minutes, reason_id):
    server, _ = _ctx(buffer)
    lang = _lang()
    end = DATA["endings"][lang]["ban"]
    if reason_id:
        r = _find(DATA["reasons"], "id", reason_id)
        if r is None:
            raise KeyError(reason_id)
        text = "{} ( {} )".format(_fill(r["kick"][lang], nick, chan), end)
    else:
        text = end
    if minutes == 0 and not _am_op(server, chan):
        _say_me(buffer, _m("ban_perm_ops"))
        return
    _kickban(buffer, chan, nick, "ident", text, minutes)


def _quick_list(buffer):
    for ci, cat in enumerate(DATA["quickchat"][_lang()], 1):
        weechat.prnt(buffer, "  {} {}: {}".format(ci, cat["category"], ", ".join(
            "{}={}".format(ii, it["label"]) for ii, it in enumerate(cat["items"], 1))))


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
    p("  /slban <nick> <minutes|perm> [reason-id]   /sl quick [<lang>] <category> <nr>")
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
        elif a == "ban":
            _timed_ban(buffer, chan, args[1], _minutes(args[2]), args[3] if len(args) > 3 else "")
        elif a == "quick":
            if len(args) < 3:
                _quick_list(buffer)
                return
            lang = _code(args[1]) if len(args) > 3 else _lang()
            first = 2 if len(args) > 3 else 1
            item = DATA["quickchat"][lang][int(args[first]) - 1]["items"][int(args[first + 1]) - 1]
            _cmd(buffer, "/msg {} {}".format(chan, item["text"].replace("{chan}", chan)))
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

    alias("slban", ["ban"], True)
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
