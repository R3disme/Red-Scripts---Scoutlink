# NO: Laster de ferdige scriptene i late-som-klienter og sjekker at hver kommando sender riktig linje.
#     Kjør etter tools/build.py:  python tools/test_clients.py
# SV: Laddar de färdiga skripten i låtsasklienter och kontrollerar att varje kommando skickar rätt rad.
# DA: Indlæser de færdige scripts i lade-som-om-klienter og tjekker at hver kommando sender den rigtige linje.
# EN: Loads the built scripts into fake clients and checks that each command sends the right line.
#     Run after tools/build.py:  python tools/test_clients.py
import importlib.util
import os
import re
import sys
import tempfile
import subprocess
import tomllib
import types

sys.dont_write_bytecode = True
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import build  # noqa: E402

DATA = build.load()
CHAN = "#scandinavia"
USERS = {"Ola": "ola@ti-0-12-34.bb.example.net", "Per": "per@scout.no"}
failures = []
checks = [0]


def check(name, got, want):
    checks[0] += 1
    if got != want:
        failures.append("{}:\n    got:  {!r}\n    want: {!r}".format(name, got, want))


def expected(data):
    """What every client must send, as (command, args, irc-ish line)."""
    l, r = "no", next(x for x in data["reasons"] if x["id"] == "caps")
    s = data["languages"][l]["short"]
    rules = data["endings"][l]["rules"]
    ban_end = data["endings"]["en"]["ban"]
    spam = next(x for x in data["reasons"] if x["id"] == "spam")
    eng = next(x for x in data["wrong_channel"] if x["id"] == "eng")
    return [
        ("wcaps" + s, "Ola", "msg {} Ola - {} ( {} )".format(CHAN, r["warn"][l], rules)),
        ("kspame", "Ola", "msg ChanServ KICK {} Ola {} ( {} )".format(CHAN, spam["kick"]["en"], data["endings"]["en"]["rules"])),
        ("wo" + s, "Per egen grunn | $me", "msg {} Per - egen grunn | $me ( {} )".format(CHAN, rules)),
        ("wceng", "Per", "msg {} Per - {}".format(CHAN, eng["say"].replace("{chan}", CHAN))),
        ("kbspame", "Ola", ["mode {} +b *!ola@ti-0-12-34.bb.example.net".format(CHAN),
                            "msg ChanServ KICK {} Ola {} ( {} )".format(CHAN, spam["kick"]["en"], ban_end)]),
        ("kbhspame", "Ola", ["mode {} +b *!*@ti-0-12-34.bb.example.net".format(CHAN),
                             "msg ChanServ KICK {} Ola {} ( {} )".format(CHAN, spam["kick"]["en"], ban_end)]),
    ]


def norm(line):
    line = line.lstrip("/")
    head, _, rest = line.partition(" ")
    return head.lower() + " " + rest


def load_module(name, path, fake):
    sys.modules[fake.__name__] = fake
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- HexChat / ZoiteChat
def test_hexchat():
    sent, hooks, servers, timers = [], {}, {}, []
    hc = types.ModuleType("hexchat")
    hc.EAT_ALL, hc.EAT_NONE = 3, 0

    class Ctx:
        def command(self, c):
            sent.append(c)

        def set(self):
            pass

    class U:
        def __init__(self, nick, host):
            self.nick, self.host, self.prefix = nick, host, ""

    known = {"Ola": USERS["Ola"]}
    hc.command = lambda c: sent.append(c)
    hc.prnt = lambda *_: None
    hc.get_info = lambda k: {"channel": CHAN, "nick": "Tester", "configdir": tempfile.gettempdir()}.get(k)
    hc.get_list = lambda k: [U(n, h) for n, h in known.items()]
    hc.nickcmp = lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower())
    hc.get_context = lambda: Ctx()
    hc.hook_command = lambda name, cb, help=None: hooks.__setitem__(name.lower(), cb)
    hc.hook_server = lambda name, cb: servers.__setitem__(name, cb)
    hc.hook_print = hc.hook_unload = lambda *a, **k: None
    hc.hook_timer = lambda ms, cb: timers.append(ms)
    hc.unhook = lambda *a: None
    load_module("sl_hexchat", ROOT / "dist" / "hexchat" / "scoutlink.py", hc)
    for cmd, args, want in expected(DATA):
        sent.clear()
        words = [cmd] + args.split(" ")
        hooks[cmd]([w for w in words], [" ".join(words[i:]) for i in range(len(words))], None)
        got = [norm(c) for c in sent if not c.startswith("menu")]
        check("hexchat /" + cmd, got, want if isinstance(want, list) else [want])
    # NO: Ban med valgt varighet, permanent bare for ops, og hurtigchat
    # EN: Ban with a chosen duration, permanent for ops only, and quick chat
    sent.clear()
    timers.clear()
    hooks["slban"](["slban", "Ola", "30", "spam"], ["slban Ola 30 spam", "Ola 30 spam", "30 spam", "spam"], None)
    check("hexchat slban 30", [norm(c) for c in sent],
          ["mode {} +b *!{}".format(CHAN, USERS["Ola"]),
           "msg ChanServ KICK {} Ola {} ( {} )".format(CHAN, next(x for x in DATA["reasons"] if x["id"] == "spam")["kick"]["no"],
                                                       DATA["endings"]["no"]["ban"])])
    check("hexchat slban 30 unban timer", timers, [30 * 60 * 1000])
    sent.clear()
    hooks["slban"](["slban", "Ola", "perm"], ["slban Ola perm", "Ola perm", "perm"], None)
    check("hexchat slban perm needs op", sent, [])
    sent.clear()
    hooks["sl"](["sl", "quick", "no", "1", "1"], ["sl quick no 1 1"] * 5, None)
    check("hexchat quick chat", sent, ["msg {} {}".format(CHAN, DATA["quickchat"]["no"][0]["items"][0]["text"].replace("{chan}", CHAN))])
    # NO: Ukjent adresse: USERHOST først, så ban og kick når svaret kommer
    # EN: Unknown address: USERHOST first, then ban and kick when the reply arrives
    sent.clear()
    known.pop("Ola")
    hooks["kbspame"](["kbspame", "Ola"], ["kbspame Ola", "Ola"], None)
    check("hexchat userhost request", sent[:], ["quote USERHOST Ola"])
    sent.clear()
    reply = ":srv 302 Tester :Ola=+" + USERS["Ola"]
    servers["302"](reply.split(" "), [reply.split(" ", i)[-1] for i in range(len(reply.split(" ")))], None)
    check("hexchat userhost reply", [norm(c) for c in sent][:1], ["mode {} +b *!{}".format(CHAN, USERS["Ola"])])


# ---------------------------------------------------------------- WeeChat
def test_weechat():
    sent, hooks, signals = [], {}, {}
    wc = types.ModuleType("weechat")
    wc.WEECHAT_RC_OK, wc.WEECHAT_HOOK_PROCESS_RUNNING = 0, -1
    opts = {}
    known = {"Ola": USERS["Ola"]}
    il = {}
    wc.register = lambda *a: True
    wc.config_get_plugin = lambda k: opts.get(k, "")
    wc.config_set_plugin = lambda k, v: opts.__setitem__(k, v)
    wc.config_is_set_plugin = lambda k: k in opts
    wc.prnt = lambda *a: None
    wc.command = lambda buf, line: sent.append(line)
    wc.buffer_get_string = lambda buf, k: {"localvar_server": "test", "localvar_channel": CHAN}.get(k, "")
    wc.hook_command = lambda name, *a: hooks.__setitem__(name.split("|")[-1], (a[-2], a[-1]))
    wc.hook_signal = lambda name, cb, data: signals.__setitem__(name, cb)
    timers = []
    wc.hook_timer = lambda ms, *a: timers.append(ms)
    wc.hook_process = wc.hook_process_hashtable = lambda *a: None
    wc.current_buffer = lambda: "buf"
    wc.info_get = lambda *a: "Tester"
    wc.info_get_hashtable = lambda name, d: {"text": d["message"].split(" :", 1)[-1]}

    def infolist_get(name, ptr, args):
        nick = args.split(",")[2]
        il["row"] = known.get(nick)
        il["done"] = False
        return "il"

    def infolist_next(_):
        ok = il["row"] is not None and not il["done"]
        il["done"] = True
        return ok

    wc.infolist_get = infolist_get
    wc.infolist_next = infolist_next
    wc.infolist_string = lambda _, k: il["row"] or ""
    wc.infolist_free = lambda _: None
    mod = load_module("sl_weechat", ROOT / "dist" / "weechat" / "scoutlink-weechat.py", wc)
    for cmd, args, want in expected(DATA):
        sent.clear()
        cb, data = hooks[cmd]
        getattr(mod, cb)(data, "buf", args)
        check("weechat /" + cmd, [norm(c) for c in sent], want if isinstance(want, list) else [want])
    sent.clear()
    timers.clear()
    cb, data = hooks["slban"]
    getattr(mod, cb)(data, "buf", "Ola 60 spam")
    check("weechat slban 60", [norm(c) for c in sent][:1], ["mode {} +b *!{}".format(CHAN, USERS["Ola"])])
    check("weechat slban 60 unban timer", timers, [60 * 60 * 1000])
    sent.clear()
    getattr(mod, cb)(data, "buf", "Ola perm")
    check("weechat slban perm needs op", sent, [])
    getattr(mod, "_cmd_sl")("", "buf", "quick no 1 1")
    check("weechat quick chat", sent, ["/msg {} {}".format(CHAN, DATA["quickchat"]["no"][0]["items"][0]["text"].replace("{chan}", CHAN))])
    sent.clear()
    known.pop("Ola")
    cb, data = hooks["kbspame"]
    getattr(mod, cb)(data, "buf", "Ola")
    check("weechat userhost request", sent[:], ["/quote -server test USERHOST Ola"])
    sent.clear()
    getattr(mod, "_on_302")("", "test,irc_in2_302", ":srv 302 Tester :Ola=+" + USERS["Ola"])
    check("weechat userhost reply", [norm(c) for c in sent][:1], ["mode {} +b *!{}".format(CHAN, USERS["Ola"])])
    for sc in DATA["shortcuts"]:
        if sc["name"] not in hooks:
            failures.append("weechat: shortcut /{} missing".format(sc["name"]))


# ---------------------------------------------------------------- irssi (no irssi in CI: check the embedded data)
def test_irssi():
    text = (ROOT / "dist" / "irssi" / "scoutlink.pl").read_text(encoding="utf-8")
    m = re.search(r"<<'__JSON__'\);\n(.*?)\n__JSON__\n", text, re.S)
    if not m:
        failures.append("irssi: embedded JSON not found")
        return
    import json
    data = json.loads(m.group(1))
    check("irssi languages", sorted(data["languages"]), sorted(DATA["languages"]))
    check("irssi starter order", data["starter_order"]["no"], list(DATA["starters"]["no"]))
    check("irssi quick chat", data["quickchat"], DATA["quickchat"])
    check("irssi slban command", "alias('slban'" in text and "sub timed_ban" in text, True)
    for bad in (r"\bsub m\b", r"\bsub tell\b"):
        if re.search(bad, text):
            failures.append("irssi: {} clashes with a Perl built-in".format(bad))


# ---------------------------------------------------------------- Halloy
def test_quickchat_data():
    langs = list(DATA["languages"])
    check("quickchat languages", sorted(DATA["quickchat"]), sorted(langs))
    check("quickchat same categories", len({len(DATA["quickchat"][l]) for l in langs}), 1)
    mirc = (ROOT / "dist" / "mirc" / "scoutlink.mrc").read_text(encoding="utf-8")
    hal = (ROOT / "dist" / "halloy" / "scoutlink-halloy.toml").read_text(encoding="utf-8")
    check("mirc quick chat menu", "$sl.ql(1.1):sl.go q 1.1 $1" in mirc and ":q.1.1.no" in mirc, True)
    check("mirc slban alias", "alias slban {" in mirc, True)
    check("mirc 10 minute ban kept", "alias kbspamn sl.kb 0 600 $chan $$1" in mirc, True)
    check("halloy quick chat alias", "qn1_1 = " in hal, True)


def test_halloy():
    text = (ROOT / "dist" / "halloy" / "scoutlink-halloy.toml").read_text(encoding="utf-8")
    aliases = tomllib.loads(text)["buffer"]["commands"]["aliases"]
    for name, value in aliases.items():
        if "\n" in value or not value.startswith("/"):
            failures.append("halloy {}: one command per alias, starting with /".format(name))
    want = expected(DATA)
    check("halloy /wcapsn", aliases["wcapsn"].replace("$channel", CHAN).replace("$1", "Ola"), "/" + want[0][2])
    check("halloy /kspame", aliases["kspame"], "/raw PRIVMSG ChanServ :KICK $channel $1 " + want[1][2].split(" Ola ", 1)[1])
    for name in ("kbspame", "kbhspame"):
        if name in aliases:
            failures.append("halloy: /{} cannot work (one command per alias)".format(name))


# ---------------------------------------------------------------- installer: Halloy merge, install and uninstall
def test_installer():
    sys.argv = ["setup.py"]
    spec = importlib.util.spec_from_file_location("sl_setup", ROOT / "installer" / "setup.py")
    setup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(setup)
    alias_text = (ROOT / "dist" / "halloy" / "scoutlink-halloy.toml").read_text(encoding="utf-8")
    old = 'theme = "x"\n\n[buffer.commands.aliases]\nrules = "/msg $channel my own rules"\n\n[servers.a]\nserver = "x"\n'
    new = setup.halloy_merge(old, alias_text)
    cfg = tomllib.loads(new)
    check("halloy merge keeps own alias", cfg["buffer"]["commands"]["aliases"]["rules"], "/msg $channel my own rules")
    check("halloy merge adds aliases", "wcapsn" in cfg["buffer"]["commands"]["aliases"], True)
    check("halloy merge twice is stable", setup.halloy_merge(new, alias_text), new)
    check("halloy strip", tomllib.loads("\n".join(setup.halloy_strip(new.splitlines()))), tomllib.loads(old))
    # server block: added once, never a password, own servers and own aliases untouched
    srv_cfg = setup.CONFIG["halloy"]["server"]
    spec = setup.halloy_server_spec({"lang": "no", "nick": "Ola Nordmann"}, "")
    check("halloy server nick is cleaned", spec["nickname"], "OlaNordmann")
    check("halloy server channels", spec["channels"], setup.CONFIG["halloy"]["channels"]["no"])
    check("halloy english channels", setup.halloy_server_spec({"lang": "en"}, "")["channels"][0], "#english")
    check("halloy nick fallback is not empty", bool(setup.halloy_server_spec({"lang": "no", "nick": "123"}, "")["nickname"]), True)
    withsrv = setup.halloy_merge(old, alias_text, spec)
    got = tomllib.loads(withsrv)["servers"]["scoutlink"]
    check("halloy server block", got, {"nickname": "OlaNordmann", "server": srv_cfg["host"], "port": srv_cfg["port"],
                                       "use_tls": srv_cfg["tls"], "channels": spec["channels"]})
    check("halloy server has no password", any("pass" in k for k in got), False)
    check("halloy server keeps own server", tomllib.loads(withsrv)["servers"]["a"], {"server": "x"})
    check("halloy server merge twice is stable", setup.halloy_merge(withsrv, alias_text, spec), withsrv)
    check("halloy server strip restores config", tomllib.loads("\n".join(setup.halloy_strip(withsrv.splitlines()))), tomllib.loads(old))
    sec = tomllib.loads(setup.halloy_add_scoutlink_section(withsrv, "da"))["scoutlink"]
    check("halloy test section", sec, {"language": "da", "servers": ["scoutlink"]})
    own = withsrv + '\n[scoutlink]\nlanguage = "sv"\n'
    check("halloy test section kept if present", setup.halloy_add_scoutlink_section(own, "da"), own)
    check("halloy test option platforms", setup.halloy_test_available(), sys.platform.startswith("linux") or os.name == "nt")
    check("halloy test windows asset", setup.HAL_TEST_ASSET_WINDOWS[0], "woggle-windows-x86_64.zip")
    check("halloy test linux members", setup.halloy_test_members(["x/halloy-scoutlink", "halloy-scoutlink.png"], "linux"),
          ("x/halloy-scoutlink", "halloy-scoutlink.png"))
    check("halloy test windows members", setup.halloy_test_members(["halloy-scoutlink.exe", "halloy-scoutlink.ico"], "windows"),
          ("halloy-scoutlink.exe", "halloy-scoutlink.ico"))
    check("woggle linux members", setup.halloy_test_members(["woggle", "woggle.png"], "linux"), ("woggle", "woggle.png"))
    check("woggle windows members prefer new", setup.halloy_test_members(["halloy-scoutlink.exe", "woggle.exe", "woggle.ico"], "windows"),
          ("woggle.exe", "woggle.ico"))
    check("woggle desktop name", "Name=Woggle\n" in setup.HAL_TEST_DESKTOP, True)
    with tempfile.TemporaryDirectory() as h:
        h = Path(h)
        old_desktop = h / ".local" / "share" / "applications" / "halloy-scoutlink.desktop"
        old_desktop.parent.mkdir(parents=True)
        old_desktop.write_text("[Desktop Entry]\nName=Halloy (ScoutLink)\n")
        (h / ".local" / "bin").mkdir(parents=True)
        (h / ".local" / "bin" / "halloy-scoutlink").write_text("x")
        binary = h / "b"
        binary.write_text("x")
        setup.halloy_test_write_launcher(binary, None, home=h)
        check("woggle replaces old launcher", (old_desktop.exists(), (h / ".local/bin/halloy-scoutlink").exists(),
                                               (h / ".local/bin/woggle").exists(),
                                               (h / ".local/share/applications/woggle.desktop").exists()),
              (False, False, True, True))
    check("halloy test desktop icon", "Icon=woggle\n" in setup.HAL_TEST_DESKTOP, True)
    check("halloy test linux asset", setup.HAL_TEST_ASSET_LINUX, ("woggle-linux-x86_64*", "halloy-scoutlink-linux-x86_64*"))
    # Test builds are prereleases: the download must name the tag, plain "latest" never finds them.
    calls = []
    real_run = setup.halloy_test_run
    setup.halloy_test_run = lambda cmd, timeout=None, **kw: (
        calls.append(cmd), subprocess.CompletedProcess(cmd, 0, "v9.9.9\n" if cmd[1:3] == ["release", "list"] else "", ""))[1]
    try:
        check("halloy test latest tag", setup.halloy_test_latest_tag(), "v9.9.9")
        setup.halloy_test_from_release(lambda m: None)
        dl = next((c for c in calls if c[1:3] == ["release", "download"]), [])
        check("halloy test download names tag", dl[3:4], ["v9.9.9"])
    finally:
        setup.halloy_test_run = real_run
    renick = setup.halloy_server_spec({"lang": "no"}, withsrv)
    check("halloy update keeps chosen nick", renick["nickname"], "OlaNordmann")
    mine = old + '\n[servers.sl]\nnickname = "me"\nserver = "CHAT.scoutlink.net"\n'
    check("halloy own scoutlink server is kept", "[servers.scoutlink]" in setup.halloy_merge(mine, alias_text, spec), False)
    taken = old + '\n[servers.scoutlink]\nserver = "irc.example.org"\n'
    both = tomllib.loads(setup.halloy_merge(taken, alias_text, spec))["servers"]
    check("halloy name conflict keeps both", (both["scoutlink"]["server"], both["scoutlink-irc"]["server"]),
          ("irc.example.org", srv_cfg["host"]))
    check("halloy no server without spec", "servers.scoutlink" in setup.halloy_merge(old, alias_text), False)
    check("halloy msi asset picks x64", setup.halloy_msi_asset({"assets": [
        {"name": "halloy-aarch64.msi", "browser_download_url": "u1"}, {"name": "halloy.zip", "browser_download_url": "z"},
        {"name": "halloy-x86_64.msi", "browser_download_url": "u2"}]}, "AMD64"), ("halloy-x86_64.msi", "u2"))
    try:
        setup.halloy_msi_asset({"assets": [{"name": "a.zip", "browser_download_url": "z"}]})
        failures.append("halloy msi asset: no .msi must raise")
    except ValueError:
        pass
    check("halloy offer mode", setup.halloy_offer()["mode"] in ("flatpak", "cmd", "msi", "mac"), True)
    with tempfile.TemporaryDirectory() as home:
        files = {n: setup.resource(n).read_bytes() for n in (setup.MRC, setup.PY) + setup.NEW_FILES}
        hpath = Path(home) / "h2"
        hpath.mkdir()
        (hpath / "config.toml").write_text(old, encoding="utf-8")
        hc = setup.Client("halloy", "halloy", hpath)
        notes = setup.install(hc, files, {"ircop": False, "lang": "da", "autoreply": True, "nick": "Kari"})
        check("halloy install reports server", notes[0][0], "halloy_server_added")
        installed = tomllib.loads((hpath / "config.toml").read_text(encoding="utf-8"))
        check("halloy install server nick", installed["servers"]["scoutlink"]["nickname"], "Kari")
        check("halloy install backup is the original", (hpath / "config.toml.bak-scoutlink").read_text(encoding="utf-8"), old)
        setup.install(hc, files, {"ircop": False, "lang": "da", "autoreply": True})
        check("halloy reinstall keeps nick", tomllib.loads((hpath / "config.toml").read_text(encoding="utf-8"))["servers"]["scoutlink"]["nickname"], "Kari")
        # Woggle has its own folder; the real Halloy folder stays untouched.
        cfg_home = Path(home) / "cfg"
        os.environ["XDG_CONFIG_HOME"] = str(cfg_home)
        os.environ["APPDATA"] = str(cfg_home)
        try:
            wdir = cfg_home / "woggle"
            wdir.mkdir(parents=True)
            (wdir / "config.toml").write_text(old, encoding="utf-8")
            setup.halloy_test_write_config(files, {"ircop": False, "lang": "no", "autoreply": True})
            check("woggle config goes to woggle folder", (wdir / "config.toml").exists(), True)
            check("woggle install leaves halloy folder alone", (cfg_home / "halloy").exists(), False)
            for tag, want in (("v1.1.0", True), ("v1.0.0", True), ("v1.2.0", False), ("v1.10.0", False), ("", False), ("nightly", False)):
                check("woggle " + (tag or "no tag") + " reads halloy folder", setup.woggle_reads_halloy_folder(tag), want)
            check("woggle config keeps existing settings",
                  tomllib.loads((wdir / "config.toml").read_text(encoding="utf-8")).get("servers", {}).get("scoutlink") is not None, True)
        finally:
            os.environ.pop("XDG_CONFIG_HOME", None)
            os.environ.pop("APPDATA", None)
        setup.uninstall(hc)
        check("halloy uninstall leaves only the user's config", tomllib.loads((hpath / "config.toml").read_text(encoding="utf-8")), tomllib.loads(old))
        for kind, sub in (("weechat", "weechat"), ("irssi", ".irssi"), ("halloy", "halloy")):
            path = Path(home) / sub
            path.mkdir()
            c = setup.Client(kind, kind, path)
            setup.install(c, files, {"ircop": False, "lang": "no", "autoreply": True})
            check(kind + " installed version", c.installed_version(), DATA["version"])
            setup.uninstall(c)
            check(kind + " uninstalled", c.installed_version(), None)


for t in (test_hexchat, test_weechat, test_irssi, test_quickchat_data, test_halloy, test_installer):
    try:
        t()
    except Exception as e:
        failures.append("{}: {}: {}".format(t.__name__, type(e).__name__, e))
if failures:
    print("FAIL\n" + "\n".join(failures))
    sys.exit(1)
print("all client tests passed ({} checks)".format(checks[0]))
