# NO: Bygger alle klientscriptene fra scripts.yaml og installer.yml. Bruk: python tools/build.py [--check]
# SV: Bygger alla klientskript från scripts.yaml och installer.yml. Användning: python tools/build.py [--check]
# DA: Bygger alle klientscripts fra scripts.yaml og installer.yml. Brug: python tools/build.py [--check]
# EN: Builds every client script from scripts.yaml and installer.yml. Usage: python tools/build.py [--check]
import argparse
import json
import pprint
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts.yaml"
INSTALLER = ROOT / "installer.yml"
EXTRAS = ROOT / "extras"
DIST = ROOT / "dist"

# NO: Disse tegnene ødelegger tolkningen i mIRC eller HexDroid når de står i meldingstekst
# SV: De här tecknen förstör tolkningen i mIRC eller HexDroid när de står i meddelandetext
# DA: Disse tegn ødelægger fortolkningen i mIRC eller HexDroid når de står i beskedtekst
# EN: These break mIRC or HexDroid parsing when used inside message text
FORBIDDEN = set("|;{}$%")
MSG_PH = ("{nick}", "{chan}")
RAW_PH = ("{nick}", "{chan}", "{me}", "{ask}", "{mask_ident}", "{mask_host}", "{uh_ident}", "{uh_host}")
MASK_PH = {"{mask_ident}": "mi", "{mask_host}": "mh", "{uh_ident}": "ui", "{uh_host}": "uh"}


class BuildError(Exception):
    pass


def check_text(text, where, allowed=MSG_PH):
    text = str(text)
    stripped = text
    for p in allowed:
        stripped = stripped.replace(p, "")
    bad = sorted(set(stripped) & FORBIDDEN)
    if bad:
        raise BuildError(f"{where}: contains forbidden character(s) {' '.join(bad)}")
    for m in re.finditer(r"\{(\w+)\}", text):
        if m.group(0) not in allowed:
            raise BuildError(f"{where}: unknown placeholder {m.group(0)}")
    if re.search(r"(^|\s)#(\s|$)", text):
        raise BuildError(f"{where}: a lone # is not allowed")
    if re.search(r"\{(nick|me)\}[A-Za-z0-9_]", text):
        raise BuildError(f"{where}: a placeholder must not be followed directly by a letter or digit")


def check_label(label, where):
    check_text(label, where)
    if any(c in str(label) for c in '/:"'):
        raise BuildError(f"{where}: labels cannot contain / : or \"")


# NO: Et steg har enten et ekte skjermbilde (image) eller en plassholder (placeholder). Aldri tegninger.
# SV: Ett steg har antingen en riktig skärmbild (image) eller en platshållare (placeholder). Aldrig teckningar.
# DA: Et trin har enten et rigtigt skærmbillede (image) eller en pladsholder (placeholder). Aldrig tegninger.
# EN: A step has either a real screenshot (image) or a placeholder. Never drawings.
def check_picture(item, where, langs):
    if item.get("image"):
        imgs = item["image"] if isinstance(item["image"], dict) else {l: item["image"] for l in langs}
        for l in langs:
            img = need(imgs, l, f"{where}.image")
            if not (ROOT / img).exists():
                raise BuildError(f"{where}: image {img} not found")
    elif item.get("placeholder"):
        for l in langs:
            need(item["placeholder"], l, f"{where}.placeholder")
    elif "steps" in item and "level" not in item:
        raise BuildError(f"{where}: needs an image or a placeholder")


def placeholder_md(text):
    return f"> 📷 *{text}*"


def need(d, key, where):
    if not isinstance(d, dict) or key not in d:
        raise BuildError(f"{where}.{key} is missing")
    return d[key]


def load():
    for p in (SCRIPTS, INSTALLER):
        if not p.exists():
            raise BuildError(f"{p.name} not found")
    try:
        data = yaml.safe_load(SCRIPTS.read_text(encoding="utf-8"))
        inst = yaml.safe_load(INSTALLER.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise BuildError(f"YAML error: {e}")

    repo = str(need(inst, "repository", "installer.yml"))
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        raise BuildError("installer.yml: repository must look like owner/name")
    version = str(need(inst, "version", "installer.yml"))
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise BuildError("installer.yml: version must look like 1.2.3")
    updates = need(inst, "updates", "installer.yml")
    if updates.get("mode") not in ("ask", "auto"):
        raise BuildError("installer.yml: updates.mode must be ask or auto")
    hours = int(updates.get("check_every_hours", 24))
    if not 1 <= hours <= 168:
        raise BuildError("installer.yml: updates.check_every_hours must be between 1 and 168")
    texts_file = ROOT / "installer" / "texts.yml"
    texts = yaml.safe_load(texts_file.read_text(encoding="utf-8")) if texts_file.exists() else {}
    ui_langs = list(texts)
    if not ui_langs:
        raise BuildError("installer/texts.yml: no languages")
    keys = set(texts[ui_langs[0]])
    for l in ui_langs:
        if not isinstance(l, str):
            raise BuildError(f"installer/texts.yml: language key {l!r} must be in quotes")
        if set(texts[l]) != keys:
            raise BuildError(f"installer/texts.yml: {l} is missing or has extra keys: {', '.join(sorted(keys ^ set(texts[l])))}")
    for i, task in enumerate(inst.get("guide", [])):
        where = f"installer.yml guide[{i}]"
        for k in ("id", "title", "steps"):
            need(task, k, where)
        check_picture(task, where, ui_langs)
        task["images"] = {l: Path(task["image"][l] if isinstance(task["image"], dict) else task["image"]).name
                          for l in ui_langs} if task.get("image") else None
        for l in ui_langs:
            need(task["title"], l, f"{where}.title")
            steps = need(task["steps"], l, f"{where}.steps")
            if not isinstance(steps, list) or not steps:
                raise BuildError(f"{where}.steps.{l} must be a list of steps")
    support = need(inst, "support", "installer.yml")
    for key in ("title", "install_title", "install_intro", "client_word", "level_word", "runs_on_word"):
        for l in ui_langs:
            need(need(support, key, "installer.yml support"), l, f"installer.yml support.{key}")
    for lv in dict.fromkeys(["gold", "silver", "bronze", *need(support, "levels", "installer.yml support")]):
        level = need(support["levels"], lv, "installer.yml support.levels")
        for l in ui_langs:
            need(level["label"], l, f"support.levels.{lv}.label")
            need(level["text"], l, f"support.levels.{lv}.text")
    for i, c in enumerate(need(support, "clients", "installer.yml support")):
        where = f"installer.yml support.clients[{i}]"
        for k in ("name", "level", "runs_on", "steps"):
            need(c, k, where)
        if c["level"] not in support["levels"]:
            raise BuildError(f"{where}: level must be one of {', '.join(support['levels'])}")
        for l in ui_langs:
            need(c["steps"], l, f"{where}.steps")
        check_picture(c, where, ui_langs)
    hal = need(inst, "halloy", "installer.yml")
    srv = need(hal, "server", "installer.yml halloy")
    for k in ("name", "host", "port", "tls"):
        need(srv, k, "installer.yml halloy.server")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", str(srv["name"])) or not isinstance(srv["port"], int) or not isinstance(srv["tls"], bool):
        raise BuildError("installer.yml halloy.server: name must be a plain word, port a number and tls true or false")
    for l in ui_langs:
        chans = need(need(hal, "channels", "installer.yml halloy"), l, "installer.yml halloy.channels")
        if not isinstance(chans, list) or not 1 <= len(chans) <= 3 or not all(isinstance(c, str) and re.fullmatch(r"#[^\s,]+", c) for c in chans):
            raise BuildError(f"installer.yml halloy.channels.{l}: one to three channels like #help")
    for k in ("flatpak", "release_api", "release_url"):
        need(need(hal, "install", "installer.yml halloy"), k, "installer.yml halloy.install")
    data["ui_texts"] = texts
    data["ui_langs"] = ui_langs

    # NO: YAML leser en naken  no:  som False («Norge-problemet»), så språknøkler må stå i anførselstegn
    # SV: YAML läser ett ensamt  no:  som False ("Norgeproblemet"), så språknycklar måste stå inom citattecken
    # DA: YAML læser et nøgent  no:  som False ("Norge-problemet"), så sprognøgler skal stå i anførselstegn
    # EN: YAML reads a bare  no:  as False (the "Norway problem"), so language keys must be quoted
    def keys_are_text(node, where):
        if isinstance(node, dict):
            for k, v in node.items():
                if not isinstance(k, str):
                    raise BuildError(f"{where}: key {k!r} was read as {type(k).__name__}, put it in quotes (for example \"no\":)")
                keys_are_text(v, f"{where}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                keys_are_text(v, f"{where}[{i}]")
    keys_are_text(data, "scripts.yaml")
    keys_are_text(inst, "installer.yml")

    data["repo"] = repo
    data["version"] = version
    data["update_mode"] = updates["mode"]
    data["update_hours"] = hours
    data["installer"] = inst

    langs = list(need(data, "languages", "scripts.yaml"))
    if not langs:
        raise BuildError("languages: at least one language is required")
    shorts = [data["languages"][l]["short"] for l in langs]
    if len(set(shorts)) != len(shorts):
        raise BuildError("languages: short codes must be unique")
    if data.get("default_language") not in langs:
        raise BuildError("default_language must be one of the languages")
    menu_keys = None
    for l in langs:
        m = need(data.get("menu", {}), l, "menu")
        if menu_keys is None:
            menu_keys = set(m)
        elif set(m) != menu_keys:
            raise BuildError(f"menu.{l} must have the same keys as menu.{langs[0]}: {', '.join(sorted(menu_keys ^ set(m)))}")
        for k, v in m.items():
            check_label(str(v).replace("{minutes}", "10"), f"menu.{l}.{k}")
            if not re.fullmatch(r"[a-z_]+", k):
                raise BuildError(f"menu.{l}: key '{k}' must be lowercase letters or _")
    msg_keys = None
    for l in langs:
        m = need(data.get("messages", {}), l, "messages")
        if msg_keys is None:
            msg_keys = set(m)
        elif set(m) != msg_keys:
            raise BuildError(f"messages.{l} must have the same keys as messages.{langs[0]}: {', '.join(sorted(msg_keys ^ set(m)))}")
        for k, v in m.items():
            check_text(v, f"messages.{l}.{k}", allowed=("{new}", "{old}"))
    for l in langs:
        check_label(data["languages"][l]["label"], f"languages.{l}.label")
        for kind in ("rules", "ban"):
            check_text(need(need(data["endings"], l, "endings"), kind, f"endings.{l}"), f"endings.{l}.{kind}")
    ids = set()
    for r in data["reasons"]:
        rid = r["id"]
        if not re.fullmatch(r"[a-z]+", rid):
            raise BuildError(f"reasons: id '{rid}' must be lowercase letters only")
        if rid in ids:
            raise BuildError(f"reasons: duplicate id '{rid}'")
        ids.add(rid)
        if not isinstance(r.get("label"), dict):
            raise BuildError(f"reasons.{rid}.label must have one label per language")
        for l in langs:
            check_label(need(r["label"], l, f"reasons.{rid}.label"), f"reasons.{rid}.label.{l}")
        r.setdefault("warn_pm", False)
        for kind in ("warn", "kick"):
            for l in langs:
                check_text(need(r.get(kind, {}), l, f"reasons.{rid}.{kind}"), f"reasons.{rid}.{kind}.{l}")
    wids = set()
    for w in data["wrong_channel"]:
        if not re.fullmatch(r"[a-z]+", w["id"]):
            raise BuildError(f"wrong_channel: id '{w['id']}' must be lowercase letters only")
        if w["id"] in wids:
            raise BuildError(f"wrong_channel: duplicate id '{w['id']}'")
        wids.add(w["id"])
        check_label(w["label"], f"wrong_channel.{w['id']}.label")
        for kind in ("say", "kick"):
            check_text(w[kind], f"wrong_channel.{w['id']}.{kind}")
    for l in langs:
        for key, text in need(data["starters"], l, "starters").items():
            check_label(str(key), f"starters.{l} label")
            check_text(text, f"starters.{l}.{key}")
    qc = need(data, "quickchat", "scripts.yaml")
    ncat = None
    for l in langs:
        cats = need(qc, l, "quickchat")
        if not isinstance(cats, list) or not cats:
            raise BuildError(f"quickchat.{l} must be a list of categories")
        if ncat is None:
            ncat = len(cats)
        elif len(cats) != ncat:
            raise BuildError(f"quickchat.{l} must have {ncat} categories, like the first language")
        for ci, c in enumerate(cats, 1):
            check_label(need(c, "category", f"quickchat.{l}[{ci}]"), f"quickchat.{l}[{ci}].category")
            items = need(c, "items", f"quickchat.{l}[{ci}]")
            if not isinstance(items, list) or not items:
                raise BuildError(f"quickchat.{l}[{ci}].items must be a list")
            for ii, it in enumerate(items, 1):
                check_label(need(it, "label", f"quickchat.{l}[{ci}].items[{ii}]"), f"quickchat.{l}[{ci}].items[{ii}].label")
                check_text(need(it, "text", f"quickchat.{l}[{ci}].items[{ii}]"), f"quickchat.{l}[{ci}].items[{ii}].text", allowed=("{chan}",))
    for s in data["shortcuts"]:
        if s["action"] not in ("say", "me"):
            raise BuildError(f"shortcuts.{s['name']}: action must be say or me")
        if not re.fullmatch(r"[a-z]+", s["name"]):
            raise BuildError(f"shortcuts: name '{s['name']}' must be lowercase letters only")
        check_text(s["text"], f"shortcuts.{s['name']}", allowed=("{chan}",))
    for i, line in enumerate(data["autoreply"]["lines"]):
        check_text(line, f"autoreply.lines[{i}]", allowed=("{nick}",))
    data["ircop_tree"] = ircop_tree(data)
    names = command_names(data)
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        raise BuildError(f"generated command names collide: {', '.join(sorted(dupes))}")
    return data


def ircop_tree(data):
    op = data.get("ircop") or {}
    tree = []
    for menu in op.get("menus", []):
        check_label(menu["label"], "ircop.menus label")
        items = []
        for it in menu["items"]:
            items.append(raw_item(it, f"ircop.{menu['label']}"))
        tree.append({"label": menu["label"], "children": items})
    durations = [str(d) for d in op.get("durations", [])]
    for d in durations:
        if not re.fullmatch(r"\d+[smhdwy]", d):
            raise BuildError(f"ircop.durations: '{d}' must look like 10m, 1h, 7d")
    for title, ph in (("Gline (ident@host)", "{uh_ident}"), ("Gline (*@host)", "{uh_host}")):
        reasons = []
        for gr in op.get("gline_reasons", []):
            check_label(gr["label"], "ircop.gline_reasons label")
            check_text(gr["text"], f"ircop.gline_reasons.{gr['label']}")
            reasons.append({"label": gr["label"], "children": [
                raw_item({"label": d, "raw": f"GLINE {ph} {d} :{gr['text']}"}, "gline") for d in durations]})
        reasons.append({"label": "Annen grunn", "children": [
            raw_item({"label": d, "raw": f"GLINE {ph} {d} :{{ask}}", "ask": "Grunn"}, "gline") for d in durations]})
        tree.append({"label": title, "children": reasons})
    extra = [raw_item(it, "ircop.gline_extra") for it in op.get("gline_extra", [])]
    if extra:
        tree.append({"label": "Gline verktøy", "children": extra})
    flat = []

    def walk(nodes):
        for n in nodes:
            if "children" in n:
                walk(n["children"])
            else:
                n["index"] = len(flat)
                flat.append(n)
    walk(tree)
    return {"tree": tree, "flat": flat}


def raw_item(it, where):
    check_label(it["label"], f"{where} label")
    raw = it["raw"]
    check_text(raw, f"{where}.{it['label']}", allowed=RAW_PH)
    asks = raw.count("{ask}")
    if asks > 1:
        raise BuildError(f"{where}.{it['label']}: only one {{ask}} per command")
    if asks and not it.get("ask"):
        raise BuildError(f"{where}.{it['label']}: uses {{ask}} but has no ask: prompt")
    if it.get("ask"):
        check_label(it["ask"], f"{where}.{it['label']}.ask")
    masks = [p for p in MASK_PH if p in raw]
    if len(masks) > 1:
        raise BuildError(f"{where}.{it['label']}: only one mask placeholder per command")
    return {"label": str(it["label"]), "raw": raw, "ask": it.get("ask"), "mask": MASK_PH[masks[0]] if masks else None}


def command_names(data):
    names = ["sl"]
    for l, info in data["languages"].items():
        s = info["short"]
        for r in data["reasons"]:
            names += [f"w{r['id']}{s}", f"k{r['id']}{s}", f"kb{r['id']}{s}", f"kbh{r['id']}{s}"]
        names += [f"wo{s}", f"ko{s}", f"kbo{s}", f"kbho{s}"]
    for w in data["wrong_channel"]:
        names += [f"wc{w['id']}", f"kc{w['id']}"]
    for l, info in data["languages"].items():
        for ci, c in enumerate(data["quickchat"][l], 1):
            names += [f"q{info['short']}{ci}_{ii}" for ii in range(1, len(c["items"]) + 1)]
    names += [s["name"] for s in data["shortcuts"]]
    names.append("slban")
    return names


def base_url(data):
    return f"https://github.com/{data['repo']}/releases/latest/download"


def warn_text(data, r, l):
    end = data["endings"][l]["rules"]
    if r["warn_pm"]:
        return f"{r['warn'][l]} ( {end} )"
    return f"{{nick}} - {r['warn'][l]} ( {end} )"


def kick_text(data, r, l):
    return f"{r['kick'][l]} ( {data['endings'][l]['rules']} )"


def ban_text(data, r, l):
    return f"{r['kick'][l]} ( {data['endings'][l]['ban']} )"


def wc_say(w):
    return f"{{nick}} - {w['say']}"


def starter_text(text):
    return f"{{nick}}, {text}"


# NO: mIRC trenger $+ for å lime en identifikator til teksten ved siden av, f.eks. "$nick $+ !"
# SV: mIRC behöver $+ för att limma ihop en identifierare med texten bredvid, t.ex. "$nick $+ !"
# DA: mIRC skal bruge $+ for at lime en identifikator sammen med teksten ved siden af, f.eks. "$nick $+ !"
# EN: mIRC needs $+ to glue an identifier to text next to it, e.g. "$nick $+ !"
def mirc_sub(text, mapping):
    keys = sorted(mapping, key=len, reverse=True)
    pattern = "(" + "|".join(re.escape(k) for k in keys) + ")"
    parts = [p for p in re.split(pattern, text) if p]
    out = ""
    prev_ident = False
    for p in parts:
        if p in mapping:
            if out and not out.endswith(" "):
                out += " $+ "
            out += mapping[p]
            prev_ident = True
        else:
            if prev_ident and not p.startswith(" "):
                out += " $+ "
            out += p
            prev_ident = False
    return out


def m_msg(text, nick="$1"):
    return mirc_sub(text, {"{nick}": nick, "{chan}": "$chan"})


def m_raw(item):
    raw = item["raw"]
    mapping = {"{nick}": "$1", "{chan}": "$chan", "{me}": "$me", "{ask}": f'$$?="{item["ask"]}"' if item["ask"] else ""}
    if item["mask"]:
        for p in MASK_PH:
            mapping[p] = "@MASK@"
        return f"sl.rawmask {item['mask']} $1 {mirc_sub(raw, mapping)}"
    return f".raw {mirc_sub(raw, mapping)}"


def ml(data, lang, key):
    return data["menu"][lang][key].replace("{minutes}", str(data["kickban"]["minutes"]))


def rlabel(r, lang):
    return r["label"][lang]


def build_mirc(data):
    langs = data["languages"]
    mins = data["kickban"]["minutes"]
    default = data["default_language"]
    L = []
    A = L.append
    A('; NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.')
    A('; SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.')
    A('; DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.')
    A('; EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.')
    A(f"alias -l sl.ver return {data['version']}")
    A(f"alias -l sl.base return {base_url(data)}")
    A("alias -l sl.ini return $scriptdir $+ scoutlink.ini")
    A("alias -l sl.ircop return $iif($readini($sl.ini,n,settings,ircop) == 1,$true,$false)")
    A("alias -l sl.autoreply return $iif($readini($sl.ini,n,settings,autoreply) == 0,$false,$true)")
    A("alias -l sl.lang {")
    A("  var %l = $readini($sl.ini,n,settings,lang)")
    A(f"  if ($istok({' '.join(langs)},%l,32)) return %l")
    A(f"  return {default}")
    A("}")
    A("")
    A("alias -l sl.t {")
    A("  goto $1 $+ . $+ $sl.lang")
    for l in langs:
        for key in data["menu"][l]:
            A(f"  :{key}.{l}")
            A(f"  return {ml(data, l, key)}")
    A("  :error")
    A("  reseterror")
    A("  return $1")
    A("}")
    A("")
    A("alias -l sl.m {")
    A("  goto $1 $+ . $+ $sl.lang")
    for l in langs:
        for key, text in data["messages"][l].items():
            A(f"  :{key}.{l}")
            A(f"  return {text.replace('{new}', '@NEW@').replace('{old}', '@OLD@')}")
    A("  :error")
    A("  reseterror")
    A("  return $1")
    A("}")
    A("")
    A("alias -l sl.rl {")
    A("  goto $1 $+ . $+ $sl.lang")
    for l in langs:
        for r in data["reasons"]:
            A(f"  :{r['id']}.{l}")
            A(f"  return {rlabel(r, l)}")
    A("  :error")
    A("  reseterror")
    A("  return $1")
    A("}")
    A("")
    most = max(len(data["starters"][l]) for l in langs)
    A("alias -l sl.cl {")
    A("  goto $1 $+ . $+ $sl.lang")
    for l in langs:
        for i, key in enumerate(data["starters"][l], 1):
            A(f"  :{i}.{l}")
            A(f"  return {key}")
    A("  :error")
    A("  reseterror")
    A("  return")
    A("}")
    A("")
    ncat = len(data["quickchat"][next(iter(langs))])
    qmax = [max(len(data["quickchat"][l][c]["items"]) for l in langs) for c in range(ncat)]
    A("alias -l sl.qn {")
    A("  goto $1 $+ . $+ $sl.lang")
    for l in langs:
        for c in range(ncat):
            A(f"  :{c + 1}.{l}")
            A(f"  return {data['quickchat'][l][c]['category']}")
    A("  :error")
    A("  reseterror")
    A("  return")
    A("}")
    A("")
    A("alias -l sl.ql {")
    A("  goto $1 $+ . $+ $sl.lang")
    for l in langs:
        for c in range(ncat):
            for i, it in enumerate(data["quickchat"][l][c]["items"], 1):
                A(f"  :{c + 1}.{i}.{l}")
                A(f"  return {it['label']}")
    A("  :error")
    A("  reseterror")
    A("  return")
    A("}")
    A("")
    ids = " ".join(r["id"] for r in data["reasons"])
    A("alias -l sl.bt {")
    A(f"  goto $iif($istok({ids},$1,32),$1,x) $+ . $+ $sl.lang")
    for l in langs:
        for r in data["reasons"]:
            A(f"  :{r['id']}.{l}")
            A(f"  return {m_msg(ban_text(data, r, l), nick='$2')}")
        A(f"  :x.{l}")
        A(f"  return {data['endings'][l]['ban']}")
    A("  :error")
    A("  reseterror")
    A("  return")
    A("}")
    A("")
    A("alias -l sl.go {")
    A("  goto $1 $+ . $+ $2 $+ . $+ $sl.lang")
    for l, info in langs.items():
        s = info["short"]
        for r in data["reasons"]:
            for act in ("w", "k", "kb", "kbh"):
                A(f"  :{act}.{r['id']}.{l}")
                A(f"  {act}{r['id']}{s} $3")
                A("  return")
        for i, text in enumerate(data["starters"][l].values(), 1):
            A(f"  :c.{i}.{l}")
            A(f"  say {m_msg(starter_text(text), nick='$3')}")
            A("  return")
        for c, cat in enumerate(data["quickchat"][l], 1):
            for i, it in enumerate(cat["items"], 1):
                A(f"  :q.{c}.{i}.{l}")
                A(f"  say {m_msg(it['text'])}")
                A("  return")
        for act in ("w", "k", "kb", "kbh"):
            A(f"  :o{act}.x.{l}")
            A(f"  {act}o{s} $3 $4-")
            A("  return")
    A("  :error")
    A("  reseterror")
    A("}")
    A("")
    A("alias -l sl.other {")
    A("  var %r = $input($sl.t(other_prompt),e,ScoutLink)")
    A("  if (%r == $null) return")
    A("  sl.go o $+ $1 x $2 %r")
    A("}")
    A("")
    # NO: Kjenner ikke mIRC adressen ennå, spør vi serveren (USERHOST) og kicker først når banet er satt.
    # EN: If mIRC does not know the address yet, ask the server (USERHOST) and kick only once the ban is set.
    # NO: sl.kb <maskype> <sekunder, 0 = permanent> <kanal> <nick> <grunn>
    # EN: sl.kb <mask type> <seconds, 0 = permanent> <channel> <nick> <reason>
    A("alias -l sl.kb {")
    A("  if ($address($4,5)) {")
    A("    if ($2) ban -u $+ $2 $3 $4 $1")
    A("    else ban $3 $4 $1")
    A("    msg ChanServ KICK $3 $4 $5-")
    A("    return")
    A("  }")
    A("  set -u30 %sl.kb. $+ $4 $1 $2 $3")
    A("  set -u30 %sl.kbr. $+ $4 $5-")
    A("  .userhost $4")
    A("}")
    A("")
    A("alias slban {")
    A("  if (!$2) {")
    A("    echo -a ScoutLink: /slban <nick> <minutes or perm> [reason-id]")
    A("    return")
    A("  }")
    A("  if ($2 == perm) {")
    A("    if ($me !isop $chan) {")
    A("      echo -a ScoutLink: $sl.m(ban_perm_ops)")
    A("      return")
    A("    }")
    A("    sl.kb 0 0 $chan $1 $sl.bt($3,$1)")
    A("    return")
    A("  }")
    A("  if ($2 !isnum 1-) {")
    A("    echo -a ScoutLink: /slban <nick> <minutes or perm> [reason-id]")
    A("    return")
    A("  }")
    A("  sl.kb 0 $int($calc($2 * 60)) $chan $1 $sl.bt($3,$1)")
    A("}")
    A("")
    A("raw 302:*:{")
    A("  var %i = 2, %hit = 0")
    A("  while ($gettok($1-,%i,32)) {")
    A("    var %e = $v1, %n = $remove($gettok(%e,1,61),*)")
    A("    if (%sl.kb. [ $+ [ %n ] ]) {")
    A("      var %job = $v1")
    A("      var %r = %sl.kbr. [ $+ [ %n ] ]")
    A("      unset %sl.kb. $+ %n %sl.kbr. $+ %n")
    A("      var %addr = %n $+ ! $+ $mid($gettok(%e,2,61),2)")
    A("      var %m = $mask(%addr,$gettok(%job,1,32))")
    A("      if ($gettok(%job,2,32)) ban -u $+ $gettok(%job,2,32) $gettok(%job,3,32) %m")
    A("      else ban $gettok(%job,3,32) %m")
    A("      msg ChanServ KICK $gettok(%job,3,32) %n %r")
    A("      inc %hit")
    A("    }")
    A("    inc %i")
    A("  }")
    A("  if (%hit) haltdef")
    A("}")
    A("")
    A("alias -l sl.rawmask {")
    A("  var %m = $address($2,$iif($istok(mi ui,$1,32),0,2))")
    A("  if (!%m) {")
    A("    .userhost $2")
    A("    echo -a ScoutLink: $2 - $sl.m(retry)")
    A("    return")
    A("  }")
    A("  if ($istok(ui uh,$1,32)) var %m = $gettok(%m,2,33)")
    A("  .raw $replace($3-,@MASK@,%m)")
    A("}")
    A("")
    A("alias -l sl.newer {")
    A("  var %i = 1")
    A("  while (%i <= 3) {")
    A("    var %a = $gettok($1,%i,46), %b = $gettok($2,%i,46)")
    A("    if (%a > %b) return $true")
    A("    if (%a < %b) return $false")
    A("    inc %i")
    A("  }")
    A("  return $false")
    A("}")
    A("")
    A("alias sl.set {")
    A("  writeini -n $qt($sl.ini) settings $1 $2")
    A("  echo -a ScoutLink: $1 = $2")
    A("}")
    A("")
    A("alias sl.upd.check {")
    A("  if ($version < 7.56) {")
    A("    if ($1 == manual) echo -a ScoutLink: $sl.m(old_mirc)")
    A("    return")
    A("  }")
    A("  set %sl.upd.manual $iif($1 == manual,1,0)")
    A("  var %f = $scriptdir $+ scoutlink.version.tmp")
    A("  write -c $qt(%f)")
    A("  noop $urlget($sl.base $+ /version.txt,gf,%f,sl.upd.got)")
    A("}")
    A("")
    A("alias sl.upd.got {")
    A("  var %f = $scriptdir $+ scoutlink.version.tmp")
    A("  if ($urlget($1).state != ok) {")
    A("    if (%sl.upd.manual) echo -a ScoutLink: $sl.t(update_failed)")
    A("    .remove $qt(%f)")
    A("    return")
    A("  }")
    A("  var %v = $remove($read(%f,n,1),v,$cr,$lf,$chr(32))")
    A("  .remove $qt(%f)")
    if data["update_mode"] == "ask":
        A("  if ($sl.newer(%v,$sl.ver)) .timersl.ask 1 1 sl.upd.ask %v")
    else:
        A("  if ($sl.newer(%v,$sl.ver)) sl.upd.get")
    A("  elseif (%sl.upd.manual) echo -a ScoutLink $sl.ver $+ : $sl.t(up_to_date)")
    A("}")
    A("")
    A("alias sl.upd.ask {")
    A("  if ($input(ScoutLink $1 ( $+ $sl.ver -> $1 $+ ) - $sl.t(update) ?,yq,ScoutLink)) sl.upd.get")
    A("}")
    A("")
    A("alias sl.upd.get {")
    A("  var %f = $scriptdir $+ scoutlink.mrc.tmp")
    A("  write -c $qt(%f)")
    A("  noop $urlget($sl.base $+ /scoutlink.mrc,gf,%f,sl.upd.done)")
    A("}")
    A("")
    A("alias sl.upd.done {")
    A("  var %f = $scriptdir $+ scoutlink.mrc.tmp")
    A("  if ($urlget($1).state != ok || !$read(%f,nw,alias -l sl.ver *)) {")
    A("    echo -a ScoutLink: $sl.m(update_broken)")
    A("    .remove $qt(%f)")
    A("    return")
    A("  }")
    A("  var %nv = $gettok($read(%f,nw,alias -l sl.ver *),4,32)")
    A("  .copy -o $qt(%f) $qt($script)")
    A("  .remove $qt(%f)")
    A("  echo -a ScoutLink: $replace($sl.m(updated),@NEW@,%nv)")
    A("  .timersl.reload 1 1 .reload -rs $qt($script)")
    A("}")
    A("")
    # NO: CONNECT i stedet for START, så mIRC ikke spør om "initialization commands" når scriptet lastes.
    # EN: CONNECT instead of START, so mIRC does not ask about "initialization commands" when the script loads.
    A("on *:CONNECT:{")
    A("  if ($timer(sl.upd)) return")
    A("  if ($version < 7.56) echo -a ScoutLink: $sl.m(old_mirc)")
    A(f"  .timersl.upd 0 {data['update_hours'] * 3600} sl.upd.check")
    A("  .timersl.first 1 30 sl.upd.check")
    A("}")
    A("")
    A("alias sl {")
    A("  if ($1 == update) sl.upd.check manual")
    A("  elseif ($1 == ircop) sl.set ircop $iif($sl.ircop,0,1)")
    A("  elseif ($1 == autoreply) sl.set autoreply $iif($sl.autoreply,0,1)")
    A(f"  elseif ($istok({' '.join(langs)},$1,32)) sl.set lang $1")
    A("  elseif ($1 == version) echo -a ScoutLink $sl.ver")
    A(f"  else echo -a ScoutLink $sl.ver - /sl update - /sl ircop - /sl autoreply - /sl {'|'.join(langs).replace('|', '/')}")
    A("}")
    A("")
    A("menu nicklist {")
    A("  ScoutLink")

    def action_menu(depth, act, key, reasons_cmd, wrong=None, other=None):
        d = "." * depth
        A(f"  {d}$sl.t({key})")
        for r in data["reasons"]:
            A(f"  {d}.$sl.rl({r['id']}):{reasons_cmd(r)}")
        if wrong:
            A(f"  {d}.$sl.t(wrong)")
            for w in data["wrong_channel"]:
                A(f"  {d}..{w['label']}:{wrong(w)}")
        if other:
            A(f"  {d}.-")
            A(f"  {d}.$sl.t(other):{other}")

    action_menu(1, "w", "warn", lambda r: f"sl.go w {r['id']} $1", wrong=lambda w: f"wc{w['id']} $1", other="sl.other w $1")
    action_menu(1, "k", "kick", lambda r: f"sl.go k {r['id']} $1", wrong=lambda w: f"kc{w['id']} $1", other="sl.other k $1")
    A("  .$sl.t(ban)")
    for r in data["reasons"]:
        A(f"  ..$sl.rl({r['id']}):sl.go kb {r['id']} $1")
    A("  ..-")
    A("  ..$sl.t(other):sl.other kb $1")
    A("  ..$sl.t(ban_wide)")
    for r in data["reasons"]:
        A(f"  ...$sl.rl({r['id']}):sl.go kbh {r['id']} $1")
    A("  ...-")
    A("  ...$sl.t(other):sl.other kbh $1")
    A("  .$sl.t(ban_for)")
    for key, arg in (("ban_five", "5"), ("ban_thirty", "30"), ("ban_hour", "60"), ("ban_day", "1440")):
        A(f"  ..$sl.t({key})")
        for r in data["reasons"]:
            A(f"  ...$sl.rl({r['id']}):slban $1 {arg} {r['id']}")
    A("  ..$sl.t(ban_custom)")
    for r in data["reasons"]:
        A(f"  ...$sl.rl({r['id']}):slban $1 $$input($sl.t(ban_min_prompt),e,ScoutLink) {r['id']}")
    A("  ..$iif($me isop $chan,$sl.t(ban_perm))")
    for r in data["reasons"]:
        A(f"  ...$sl.rl({r['id']}):slban $1 perm {r['id']}")
    A("  .$sl.t(chat)")
    for i in range(1, most + 1):
        A(f"  ..$sl.cl({i}):sl.go c {i} $1")
    A("  .$sl.t(quick)")
    for c in range(1, ncat + 1):
        A(f"  ..$sl.qn({c})")
        for i in range(1, qmax[c - 1] + 1):
            A(f"  ...$sl.ql({c}.{i}):sl.go q {c}.{i} $1")
    A("  .-")
    A("  .ChanServ")
    for label, cmd in (("Op", "OP"), ("Deop", "DEOP"), ("Voice", "VOICE"), ("Devoice", "DEVOICE")):
        A(f"  ..{label}:msg ChanServ {cmd} $chan $1")
    tree = data["ircop_tree"]["tree"]
    if tree:
        A("  .$iif($sl.ircop,IRCop)")

        def walk(nodes, depth):
            for n in nodes:
                dots = "." * depth
                if "children" in n:
                    A(f"  {dots}{n['label']}")
                    walk(n["children"], depth + 1)
                else:
                    A(f"  {dots}{n['label']}:{m_raw(n)}")
        walk(tree, 2)
    A("  .-")
    A("  .$sl.t(languages)")
    for l, info in langs.items():
        s = info["short"]
        A(f"  ..{info['label']}")
        for act, key in (("w", "warn"), ("k", "kick"), ("kb", "ban"), ("kbh", "ban_wide")):
            A(f"  ...{ml(data, l, key)}")
            for r in data["reasons"]:
                A(f"  ....{rlabel(r, l)}:{act}{r['id']}{s} $1")
        A(f"  ...{ml(data, l, 'chat')}")
        for key, text in data["starters"][l].items():
            A(f"  ....{key}:say {m_msg(starter_text(text))}")
        A(f"  ...{ml(data, l, 'quick')}")
        for cat in data["quickchat"][l]:
            A(f"  ....{cat['category']}")
            for it in cat["items"]:
                A(f"  .....{it['label']}:say {m_msg(it['text'])}")
    A("  .$sl.t(settings)")
    A("  ..$sl.t(language)")
    for l, info in langs.items():
        A(f"  ...$style($iif($sl.lang == {l},1,0)) {info['label']}:sl.set lang {l}")
    A("  ..$style($iif($sl.ircop,1,0)) $sl.t(ircop_toggle):sl.set ircop $iif($sl.ircop,0,1)")
    A("  ..$style($iif($sl.autoreply,1,0)) $sl.t(autoreply):sl.set autoreply $iif($sl.autoreply,0,1)")
    A("  ..-")
    A("  ..$sl.t(update):sl.upd.check manual")
    A("  ..$sl.t(version) $sl.ver:sl version")
    A("}")
    A("")
    for l, info in langs.items():
        s = info["short"]
        for r in data["reasons"]:
            rid = r["id"]
            if r["warn_pm"]:
                A(f"alias w{rid}{s} msg $$1 {m_msg(warn_text(data, r, l))}")
            else:
                A(f"alias w{rid}{s} say {m_msg(warn_text(data, r, l), nick='$$1')}")
            A(f"alias k{rid}{s} msg ChanServ KICK $chan $$1 {m_msg(kick_text(data, r, l))}")
            A(f"alias kb{rid}{s} sl.kb 0 {mins * 60} $chan $$1 {m_msg(ban_text(data, r, l))}")
            A(f"alias kbh{rid}{s} sl.kb 2 {mins * 60} $chan $$1 {m_msg(ban_text(data, r, l))}")
        rules = data["endings"][l]["rules"]
        ban = data["endings"][l]["ban"]
        A(f"alias wo{s} say $$1 - $$2- ( {rules} )")
        A(f"alias ko{s} msg ChanServ KICK $chan $$1 $$2- ( {rules} )")
        A(f"alias kbo{s} sl.kb 0 {mins * 60} $chan $$1 $$2- ( {ban} )")
        A(f"alias kbho{s} sl.kb 2 {mins * 60} $chan $$1 $$2- ( {ban} )")
    for w in data["wrong_channel"]:
        A(f"alias wc{w['id']} say {m_msg(wc_say(w), nick='$$1')}")
        A(f"alias kc{w['id']} msg ChanServ KICK $chan $$1 {m_msg(w['kick'])}")
    for sc in data["shortcuts"]:
        A(f"alias {sc['name']} {sc['action']} {m_msg(sc['text'])}")
    ar = data["autoreply"]
    if ar["enabled"]:
        A("")
        A("on *:OPEN:?:*:{")
        A("  if (!$sl.autoreply) return")
        A(f"  if ($istok({' '.join(ar['exempt'])},$nick,32)) return")
        A("  var %n = $ini($sl.ini,autoreply,0)")
        A("  if (%n) {")
        A("    var %i = 1")
        A("    while (%i <= %n) {")
        A("      .msg $nick $replace($readini($sl.ini,n,autoreply,$ini($sl.ini,autoreply,%i)),$+($chr(123),nick,$chr(125)),$nick)")
        A("      inc %i")
        A("    }")
        A("    return")
        A("  }")
        for line in ar["lines"]:
            A(f"  .msg $nick {m_msg(line, nick='$nick')}")
        A("}")
    return "\n".join(L) + "\n"


def client_payload(data):
    payload = {k: data[k] for k in ("default_language", "languages", "menu", "messages", "endings", "kickban", "reasons", "wrong_channel", "starters", "quickchat", "shortcuts", "autoreply")}
    payload["ircop"] = data["ircop_tree"]["tree"]
    payload["base_url"] = base_url(data)
    payload["update_mode"] = data["update_mode"]
    payload["update_hours"] = data["update_hours"]
    return payload


def build_hexchat(data):
    template = (ROOT / "tools" / "templates" / "hexchat_plugin.py").read_text(encoding="utf-8")
    text = template.replace("__VERSION__", repr(data["version"]))
    return text.replace("__DATA__", pprint.pformat(client_payload(data), width=110, sort_dicts=False))


def build_weechat(data):
    template = (ROOT / "tools" / "templates" / "weechat_script.py").read_text(encoding="utf-8")
    payload = client_payload(data)
    del payload["ircop"]
    text = template.replace("__VERSION__", repr(data["version"]))
    return text.replace("__DATA__", pprint.pformat(payload, width=110, sort_dicts=False))


def build_irssi(data):
    template = (ROOT / "tools" / "templates" / "irssi_script.pl").read_text(encoding="utf-8")
    payload = client_payload(data)
    del payload["ircop"]
    # NO: Perl husker ikke rekkefølgen i en hash, så rekkefølgen på «Start en prat» sendes med.
    # EN: Perl hashes do not keep order, so the order of the chat starters is sent along.
    payload["starter_order"] = {l: list(v) for l, v in data["starters"].items()}
    text = template.replace("__VERSION__", data["version"])
    return text.replace("__DATA__", json.dumps(payload, ensure_ascii=False, indent=1))


def hex_sub(text):
    out = text.replace("{nick}", "@@NICK@@").replace("{chan}", "@@CHAN@@").replace("{me}", "@@ME@@")
    for p, code in MASK_PH.items():
        out = out.replace(p, f"@@{code.upper()}@@")
    return out


HALLOY_BEGIN = "# >>> ScoutLink"
HALLOY_END = "# <<< ScoutLink"


# NO: Halloy har ingen skript, bare aliaser. Ett alias kan sende én kommando, så ban (ban + kick) er ikke med.
# SV: Halloy har inga skript, bara alias. Ett alias kan skicka ett kommando, så ban (ban + kick) finns inte med.
# DA: Halloy har ingen scripts, kun aliaser. Et alias kan sende én kommando, så ban (ban + kick) er ikke med.
# EN: Halloy has no scripting, only aliases. An alias sends one command, so ban (ban + kick) is left out.
def build_halloy(data):
    def h(text):
        return text.replace("{nick}", "$1").replace("{chan}", "$channel")

    def kick(text):
        return f"/raw PRIVMSG ChanServ :KICK $channel $1 {h(text)}"

    aliases = []
    for l, info in data["languages"].items():
        s = info["short"]
        for r in data["reasons"]:
            rid = r["id"]
            if r["warn_pm"]:
                aliases.append((f"w{rid}{s}", f"/msg $1 {h(warn_text(data, r, l))}"))
            else:
                aliases.append((f"w{rid}{s}", f"/msg $channel {h(warn_text(data, r, l))}"))
            aliases.append((f"k{rid}{s}", kick(kick_text(data, r, l))))
        rules = data["endings"][l]["rules"]
        aliases.append((f"wo{s}", f"/msg $channel $1 - $2- ( {rules} )"))
        aliases.append((f"ko{s}", f"/raw PRIVMSG ChanServ :KICK $channel $1 $2- ( {rules} )"))
        for i, text in enumerate(data["starters"][l].values(), 1):
            aliases.append((f"chat{s}{i}", f"/msg $channel {h(starter_text(text))}"))
        for ci, cat in enumerate(data["quickchat"][l], 1):
            for ii, it in enumerate(cat["items"], 1):
                aliases.append((f"q{s}{ci}_{ii}", f"/msg $channel {h(it['text'])}"))
    for w in data["wrong_channel"]:
        aliases.append((f"wc{w['id']}", f"/msg $channel {h(wc_say(w))}"))
        aliases.append((f"kc{w['id']}", kick(w["kick"])))
    for cmd in ("op", "deop", "voice", "devoice"):
        aliases.append((f"cs{cmd}", f"/raw PRIVMSG ChanServ :{cmd.upper()} $channel $1"))
    for sc in data["shortcuts"]:
        aliases.append((sc["name"], f"/me {h(sc['text'])}" if sc["action"] == "me" else f"/msg $channel {h(sc['text'])}"))
    L = [
        "# NO: ScoutLink for Halloy. Lim inn i config.toml. Har du allerede [buffer.commands.aliases], kopier bare linjene mellom >>> og <<<.",
        "# SV: ScoutLink för Halloy. Klistra in i config.toml. Har du redan [buffer.commands.aliases], kopiera bara raderna mellan >>> och <<<.",
        "# DA: ScoutLink til Halloy. Indsæt i config.toml. Har du allerede [buffer.commands.aliases], så kopier kun linjerne mellem >>> og <<<.",
        "# EN: ScoutLink for Halloy. Paste into config.toml. If you already have [buffer.commands.aliases], copy only the lines between >>> and <<<.",
        "[buffer.commands.aliases]",
        f"{HALLOY_BEGIN} {data['version']}",
    ]
    L += [f"{name} = {json.dumps(value, ensure_ascii=False)}" for name, value in aliases]
    L.append(HALLOY_END)
    return "\n".join(L) + "\n"


def build_hexdroid(data):
    langs = data["languages"]
    mins = data["kickban"]["minutes"]
    url = base_url(data)
    # NO: Matcher et USERHOST-svar som  Ola=+ident@host
    # SV: Matchar ett USERHOST-svar som  Ola=+ident@host
    # DA: Matcher et USERHOST-svar som  Ola=+ident@host
    # EN: Matches a USERHOST reply such as  Ola=+ident@host
    rx = '"([^\\s:=*]+)\\*?=[+-]([^\\s@]+)@(\\S+)"'
    L = []
    L.append('; NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.')
    L.append('; SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.')
    L.append('; DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.')
    L.append('; EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.')
    L.append('; NO: Innstillinger: %sl_lang = språk, %sl_ircop = IRCop-panel (1 = på), %sl_autoreply = autosvar (1 = på)')
    L.append('; SV: Inställningar: %sl_lang = språk, %sl_ircop = IRCop-panel (1 = på), %sl_autoreply = autosvar (1 = på)')
    L.append('; DA: Indstillinger: %sl_lang = sprog, %sl_ircop = IRCop-panel (1 = til), %sl_autoreply = autosvar (1 = til)')
    L.append('; EN: Settings: %sl_lang = language, %sl_ircop = IRCop panel (1 = on), %sl_autoreply = auto reply (1 = on)')
    L.append("on LOAD {")
    L.append(f"  set %sl_lang {data['default_language']}")
    L.append("  set %sl_ircop 0")
    L.append("  set %sl_autoreply 1")
    L.append(f"  set %sl_version {data['version']}")
    L.append("  set %sl_m $map()")
    L.append("  set %sl_wpm $map()")
    L.append("  set %sl_pk $map()")
    L.append("  set %sl_pc $map()")
    L.append("  set %sl_pt $map()")
    L.append("  set %sl_pd $map()")
    L.append(f"  set %sl_dur {mins * 60 * 1000}")
    L.append("  set %sl_seen $map()")
    L.append("  set %sl_ex $map()")
    L.append("  set %sl_mode w")
    L.append(f"  set %sl_modename {ml(data, data['default_language'], 'warn')}")
    for r in data["reasons"]:
        if r["warn_pm"]:
            L.append(f"  setat %sl_wpm {r['id']} 1")
        for l in langs:
            L.append(f"  setat %sl_m w.{r['id']}.{l} {hex_sub(warn_text(data, r, l))}")
            L.append(f"  setat %sl_m k.{r['id']}.{l} {hex_sub(kick_text(data, r, l))}")
            L.append(f"  setat %sl_m b.{r['id']}.{l} {hex_sub(ban_text(data, r, l))}")
    for w in data["wrong_channel"]:
        L.append(f"  setat %sl_m cs.{w['id']} {hex_sub(wc_say(w))}")
        L.append(f"  setat %sl_m ck.{w['id']} {hex_sub(w['kick'])}")
    for l in langs:
        for i, text in enumerate(data["starters"][l].values(), 1):
            L.append(f"  setat %sl_m st.{l}.{i} {hex_sub(starter_text(text))}")
        for ci, cat in enumerate(data["quickchat"][l], 1):
            for ii, it in enumerate(cat["items"], 1):
                L.append(f"  setat %sl_m qc.{l}.{ci}.{ii} {hex_sub(it['text'])}")
        L.append(f"  setat %sl_m end.rules.{l} {data['endings'][l]['rules']}")
        L.append(f"  setat %sl_m end.ban.{l} {data['endings'][l]['ban']}")
    for it in data["ircop_tree"]["flat"]:
        if not it["ask"]:
            L.append(f"  setat %sl_m ir.{it['index']} {hex_sub(it['raw'])}")
            if it["mask"]:
                L.append(f"  setat %sl_m irm.{it['index']} 1")
    for n in data["autoreply"]["exempt"]:
        L.append(f"  setat %sl_ex {n.lower()} 1")
    L.append("  sidebar add scoutlink sl_open ScoutLink")
    L.append("  timer 30000 sl_updcheck")
    L.append("}")
    L.append("")
    L.append("alias sl_fill {")
    L.append("  set %sl_t $replace($replace($replace(%sl_t, @@NICK@@, $1), @@CHAN@@, $2), @@ME@@, $me)")
    L.append("}")
    L.append("")
    L.append("alias sl_act {")
    L.append("  set -l %k $1")
    L.append("  set -l %key $2")
    L.append("  set -l %n $3")
    L.append("  set -l %c $4")
    L.append("  if (!%n || !%c) { toast ScoutLink: mangler nick eller kanal | return }")
    L.append("  if (%key == -) { set %sl_t $5- } else { set %sl_t $get(%sl_m, %key) }")
    L.append("  sl_fill %n %c")
    L.append("  if (%k == say) { msg %c %sl_t }")
    L.append("  elseif (%k == pm) { msg %n %sl_t }")
    L.append("  elseif (%k == kick) { raw PRIVMSG ChanServ :KICK %c %n %sl_t }")
    L.append("  elseif (%k == cs) { raw PRIVMSG ChanServ :%key %c %n }")
    L.append("  elseif (%k == raw) { raw %sl_t }")
    L.append("  else {")
    L.append("    set -l %lk $lower(%n)")
    L.append("    setat %sl_pk %lk %k")
    L.append("    setat %sl_pc %lk %c")
    L.append("    setat %sl_pt %lk %sl_t")
    L.append("    setat %sl_pd %lk %sl_dur")
    L.append("    raw USERHOST %n")
    L.append("  }")
    L.append("}")
    L.append("")
    L.append("on NUMERIC {")
    L.append("  if ($code != 302) { return }")
    L.append(f"  set -l %nk $re_group($text, {rx}, 1)")
    L.append("  if (!%nk) { return }")
    L.append("  set -l %lk $lower(%nk)")
    L.append("  set -l %pk $get(%sl_pk, %lk)")
    L.append("  if (!%pk) { return }")
    L.append(f"  set -l %u $re_group($text, {rx}, 2)")
    L.append(f"  set -l %h $re_group($text, {rx}, 3)")
    L.append("  set -l %c $get(%sl_pc, %lk)")
    L.append("  set -l %t $get(%sl_pt, %lk)")
    L.append("  set -l %d $get(%sl_pd, %lk)")
    L.append("  setat %sl_pk %lk 0")
    L.append("  if (%pk == kbi || %pk == kbh) {")
    L.append("    if (%pk == kbi) { set -l %mask *!%u@%h } else { set -l %mask *!*@%h }")
    L.append("    raw MODE %c +b %mask")
    L.append("    raw PRIVMSG ChanServ :KICK %c %nk %t")
    L.append("    if (%d != 0) { timer %d sl_unban %c %mask }")
    L.append("  }")
    L.append("  else {")
    L.append("    set -l %t $replace(%t, @@MI@@, *!%u@%h)")
    L.append("    set -l %t $replace(%t, @@MH@@, *!*@%h)")
    L.append("    set -l %t $replace(%t, @@UI@@, %u@%h)")
    L.append("    set -l %t $replace(%t, @@UH@@, *@%h)")
    L.append("    raw %t")
    L.append("  }")
    L.append("  halt")
    L.append("}")
    L.append("")
    L.append("on SIGNAL:sl_unban { raw MODE $1 -b $2 }")
    L.append("")
    L.append("on SIGNAL:sl_updcheck {")
    L.append(f"  http.get {url}/version.txt sl_updgot")
    L.append(f"  timer {data['update_hours'] * 3600 * 1000} sl_updcheck")
    L.append("}")
    L.append("")
    L.append("on SIGNAL:sl_updgot {")
    L.append("  if ($httpok != true) { return }")
    L.append("  set -l %new $split($replace($trim($httpbody), v, ), .)")
    L.append("  set -l %old $split(%sl_version, .)")
    L.append("  set -l %i 0")
    L.append("  while (%i < 3) {")
    L.append("    if ($get(%new, %i) > $get(%old, %i)) {")
    L.append("      toast ScoutLink: ny versjon er klar")
    L.append(f"      echo -s ScoutLink $trim($httpbody) er klar. Last ned {url}/scoutlink.hex og importer den i Scripts.")
    L.append("      return")
    L.append("    }")
    L.append("    if ($get(%new, %i) < $get(%old, %i)) { return }")
    L.append("    inc %i")
    L.append("  }")
    L.append("}")
    L.append("")
    for l, info in langs.items():
        s = info["short"]
        for r in data["reasons"]:
            rid = r["id"]
            wk = "pm" if r["warn_pm"] else "say"
            L.append(f"alias w{rid}{s} {{ sl_act {wk} w.{rid}.{l} $1 $chan }}")
            L.append(f"alias k{rid}{s} {{ sl_act kick k.{rid}.{l} $1 $chan }}")
            L.append(f"alias kb{rid}{s} {{ sl_act kbi b.{rid}.{l} $1 $chan }}")
            L.append(f"alias kbh{rid}{s} {{ sl_act kbh b.{rid}.{l} $1 $chan }}")
        L.append(f"alias wo{s} {{ sl_act say - $1 $chan $1 - $2- ( $get(%sl_m, end.rules.{l}) ) }}")
        L.append(f"alias ko{s} {{ sl_act kick - $1 $chan $2- ( $get(%sl_m, end.rules.{l}) ) }}")
        L.append(f"alias kbo{s} {{ sl_act kbi - $1 $chan $2- ( $get(%sl_m, end.ban.{l}) ) }}")
        L.append(f"alias kbho{s} {{ sl_act kbh - $1 $chan $2- ( $get(%sl_m, end.ban.{l}) ) }}")
    for w in data["wrong_channel"]:
        L.append(f"alias wc{w['id']} {{ sl_act say cs.{w['id']} $1 $chan }}")
        L.append(f"alias kc{w['id']} {{ sl_act kick ck.{w['id']} $1 $chan }}")
    for sc in data["shortcuts"]:
        text = sc["text"].replace("{chan}", "$chan")
        if sc["action"] == "me":
            L.append(f"alias {sc['name']} {{ me {text} }}")
        else:
            L.append(f"alias {sc['name']} {{ msg $chan {text} }}")
    L.append("")
    L.append("alias sl {")
    L.append("  if (!$1) { toast Bruk: /sl nick | return }")
    L.append("  if ($1 == update) { signal sl_updcheck | return }")
    L.append("  set %sl_nick $1")
    L.append("  set %sl_chan $chan")
    L.append("  sl_draw")
    L.append("}")
    L.append("")
    L.append("alias sl_open {")
    L.append("  if (!%sl_nick) { toast Skriv /sl nick i en kanal først | return }")
    L.append("  sl_draw")
    L.append("}")
    L.append("")
    L.append("alias sl_setlang { set %sl_lang $1 | sl_draw }")
    L.append("alias sl_setmode { set %sl_mode $1 | set %sl_modename $2- | sl_draw }")
    L.append("")
    L.append("alias sl_reason {")
    L.append("  set -l %r $1")
    L.append("  if (%sl_mode == w) {")
    L.append("    set -l %k say")
    L.append("    if ($get(%sl_wpm, %r)) { set -l %k pm }")
    L.append("    sl_act %k w.%r.%sl_lang %sl_nick %sl_chan")
    L.append("  }")
    L.append("  elseif (%sl_mode == k) { sl_act kick k.%r.%sl_lang %sl_nick %sl_chan }")
    L.append("  elseif (%sl_mode == bi) { sl_act kbi b.%r.%sl_lang %sl_nick %sl_chan }")
    L.append("  else { sl_act kbh b.%r.%sl_lang %sl_nick %sl_chan }")
    L.append("  toast Sendt")
    L.append("}")
    L.append("")
    L.append("alias sl_wc {")
    L.append("  if (%sl_mode == w) { sl_act say cs.$1 %sl_nick %sl_chan } else { sl_act kick ck.$1 %sl_nick %sl_chan }")
    L.append("  toast Sendt")
    L.append("}")
    L.append("")
    L.append("alias sl_quick { sl_act say qc.%sl_lang.$1.$2 %sl_nick %sl_chan | toast Sendt }")
    L.append("alias sl_setdur { set %sl_dur $1 | toast OK }")
    L.append("")
    L.append("alias slban {")
    L.append("  if (!$1 || !$2) { toast Bruk: /slban nick 5, 30, 60, 1440 eller perm | return }")
    L.append("  set -l %prev %sl_dur")
    L.append("  if ($2 == perm) { set %sl_dur 0 }")
    L.append("  elseif ($2 == 5) { set %sl_dur 300000 }")
    L.append("  elseif ($2 == 10) { set %sl_dur 600000 }")
    L.append("  elseif ($2 == 30) { set %sl_dur 1800000 }")
    L.append("  elseif ($2 == 60) { set %sl_dur 3600000 }")
    L.append("  elseif ($2 == 1440) { set %sl_dur 86400000 }")
    L.append("  else { toast Bruk: /slban nick 5, 30, 60, 1440 eller perm | return }")
    L.append("  if ($3) { sl_act kbi b.$3.%sl_lang $1 $chan } else { sl_act kbi - $1 $chan ( $get(%sl_m, end.ban.%sl_lang) ) }")
    L.append("  set %sl_dur %prev")
    L.append("}")
    L.append("")
    L.append("alias sl_start { sl_act say st.%sl_lang.$1 %sl_nick %sl_chan | toast Sendt }")
    L.append("alias sl_cs { sl_act cs $1 %sl_nick %sl_chan | toast Sendt }")
    L.append("")
    L.append("alias sl_ir {")
    L.append("  if ($get(%sl_m, irm.$1)) { sl_act rawmask ir.$1 %sl_nick %sl_chan } else { sl_act raw ir.$1 %sl_nick %sl_chan }")
    L.append("  toast Sendt")
    L.append("}")
    L.append("")
    L.append("alias sl_draw {")
    for i, l in enumerate(langs):
        kw = "if" if i == 0 else "elseif"
        L.append(f"  {kw} (%sl_lang == {l}) {{ sl_draw_{l} }}")
    L.append("}")
    for l in langs:
        modes = (("w", ml(data, l, "warn")), ("k", ml(data, l, "kick")), ("bi", ml(data, l, "ban")), ("bh", ml(data, l, "ban_wide")))
        L.append("")
        L.append(f"alias sl_draw_{l} {{")
        L.append("  view {")
        L.append("    column gap 8 pad 12 {")
        L.append('      text "ScoutLink  %sl_nick  %sl_chan" bold')
        L.append("      row gap 6 wrap {")
        for l2, info2 in langs.items():
            bg = " bg #2e7d32" if l2 == l else ""
            L.append(f'        button "{info2["label"]}" sl_setlang {l2}{bg}')
        L.append("      }")
        L.append("      row gap 6 wrap {")
        for m, label in modes:
            L.append(f'        button "{label}" sl_setmode {m} {label}')
        L.append("      }")
        L.append('      text "> %sl_modename" bold')
        L.append("      row gap 6 wrap {")
        for r in data["reasons"]:
            L.append(f'        button "{rlabel(r, l)}" sl_reason {r["id"]}')
        L.append("      }")
        L.append(f'      text "{ml(data, l, "wrong")}" bold')
        L.append("      row gap 6 wrap {")
        for w in data["wrong_channel"]:
            L.append(f'        button "{w["label"]}" sl_wc {w["id"]}')
        L.append("      }")
        L.append(f'      text "{ml(data, l, "ban_for")}" bold')
        L.append("      row gap 6 wrap {")
        L.append(f'        button "{ml(data, l, "ban")}" sl_setdur {mins * 60 * 1000}')
        for key, ms in (("ban_five", 300000), ("ban_thirty", 1800000), ("ban_hour", 3600000), ("ban_day", 86400000), ("ban_perm", 0)):
            L.append(f'        button "{ml(data, l, key)}" sl_setdur {ms}')
        L.append("      }")
        L.append(f'      text "{ml(data, l, "chat")}" bold')
        L.append("      row gap 6 wrap {")
        for i, key in enumerate(data["starters"][l], 1):
            L.append(f'        button "{key}" sl_start {i}')
        L.append("      }")
        L.append(f'      text "{ml(data, l, "quick")}" bold')
        for ci, cat in enumerate(data["quickchat"][l], 1):
            L.append(f'      text "{cat["category"]}"')
            L.append("      row gap 6 wrap {")
            for ii, it in enumerate(cat["items"], 1):
                L.append(f'        button "{it["label"]}" sl_quick {ci} {ii}')
            L.append("      }")
        L.append('      text "ChanServ" bold')
        L.append("      row gap 6 wrap {")
        for label, cmd in (("Op", "OP"), ("Deop", "DEOP"), ("Voice", "VOICE"), ("Devoice", "DEVOICE")):
            L.append(f'        button "{label}" sl_cs {cmd}')
        if data["ircop_tree"]["flat"]:
            L.append('        button "IRCop" sl_irdraw')
        L.append("      }")
        L.append("    }")
        L.append("  }")
        L.append("}")
    if data["ircop_tree"]["flat"]:
        L.append("")
        L.append("alias sl_irdraw {")
        L.append("  if (%sl_ircop != 1) { toast IRCop er av. Sett %%sl_ircop 1 øverst i scriptet. | return }")
        L.append("  view {")
        L.append("    column gap 8 pad 12 {")
        L.append('      text "IRCop  %sl_nick  %sl_chan" bold')
        L.append('      button "Tilbake" sl_draw')

        def walk(nodes, prefix):
            for n in nodes:
                if "children" in n:
                    usable = [c for c in flat_nodes(n) if not c["ask"]]
                    if not usable:
                        continue
                    if any("children" not in c and not c["ask"] for c in n["children"]):
                        L.append(f'      text "{prefix}{n["label"]}" bold')
                        L.append("      row gap 6 wrap {")
                        for c in n["children"]:
                            if "children" not in c and not c["ask"]:
                                L.append(f'        button "{c["label"]}" sl_ir {c["index"]}')
                        L.append("      }")
                    walk([c for c in n["children"] if "children" in c], f"{prefix}{n['label']} - ")
        walk(data["ircop_tree"]["tree"], "")
        L.append("    }")
        L.append("  }")
        L.append("}")
    ar = data["autoreply"]
    if ar["enabled"]:
        L.append("")
        L.append("on TEXT {")
        L.append("  if (%sl_autoreply != 1 || $isprivate != true || $isme == true) { return }")
        L.append("  set -l %lk $lower($nick)")
        L.append("  if ($get(%sl_ex, %lk) || $get(%sl_seen, %lk)) { return }")
        L.append("  setat %sl_seen %lk 1")
        for line in ar["lines"]:
            L.append(f"  msg $nick {line.replace('{nick}', '$nick')}")
        L.append("}")
    return "\n".join(L) + "\n"


def flat_nodes(node):
    out = []
    for c in node["children"]:
        if "children" in c:
            out += flat_nodes(c)
        else:
            out.append(c)
    return out


def build_guide(data, lang):
    inst = data["installer"]
    tx = data["ui_texts"][lang]
    L = [f"# {inst['installer']['title']} - {tx['guide_title']}", ""]
    others = " · ".join(f"[{data['ui_texts'][l]['lang_name']}]({l}.md)" for l in data["ui_langs"] if l != lang)
    L.append(f"{tx['this_version'].format(v=data['version'])} · [{tx['open_release']}](https://github.com/{data['repo']}/releases/latest) · {others}")
    L.append("")
    feats = inst.get("features")
    if feats:
        items = (feats.get("items") or {}).get(lang)
        title = (feats.get("title") or {}).get(lang)
        if not items or not title:
            raise BuildError(f"installer.yml: features mangler språket '{lang}' (title og items)")
        L.append('<a id="features"></a>')
        L.append("")
        L.append(f"## {title}")
        L.append("")
        L.extend(f"- {item}" for item in items)
        L.append("")
    L += support_table(data, lang, "../install/{}.md".format(lang))
    L.append(f"## {tx['guide_pick']}")
    L.append("")
    for task in inst.get("guide", []):
        L.append(f"- [{task['title'][lang]}](#{task['id']})")
    L.append("")
    for task in inst.get("guide", []):
        L.append(f'<a id="{task["id"]}"></a>')
        L.append("")
        L.append(f"## {task['title'][lang]}")
        L.append("")
        for i, s in enumerate(task["steps"][lang], 1):
            L.append(f"{i}. {s}")
        L.append("")
        if task["images"]:
            L.append(f"![{task['title'][lang]}](images/{task['images'][lang]})")
        else:
            L.append(placeholder_md(task["placeholder"][lang]))
        L.append("")
    return "\n".join(L)


def support_table(data, lang, install_link):
    sup = data["installer"]["support"]
    L = ['<a id="support"></a>', "", f"## {sup['title'][lang]}", ""]
    L.append(f"| {sup['client_word'][lang]} | {sup['level_word'][lang]} | {sup['runs_on_word'][lang]} |")
    L.append("|---|---|---|")
    for c in sup["clients"]:
        lv = sup["levels"][c["level"]]
        anchor = re.sub(r"[^a-z0-9]+", "-", c["name"].lower()).strip("-")
        L.append(f"| [{c['name']}]({install_link}#{anchor}) | {lv['icon']} {lv['label'][lang]} | {c['runs_on']} |")
    L.append("")
    for lv in sup["levels"].values():
        L.append(f"- {lv['icon']} **{lv['label'][lang]}**: {lv['text'][lang]}")
    L.append("")
    return L


def build_install(data, lang):
    sup = data["installer"]["support"]
    base = base_url(data)
    others = " · ".join(f"[{data['ui_texts'][l]['lang_name']}]({l}.md)" for l in data["ui_langs"] if l != lang)
    L = [f"# {data['installer']['installer']['title']} - {sup['install_title'][lang]}", "",
         f"{sup['install_intro'][lang]}", "",
         f"[{data['ui_texts'][lang]['guide_title']}](../guide/{lang}.md) · {others}", ""]
    L += support_table(data, lang, "")
    for c in sup["clients"]:
        lv = sup["levels"][c["level"]]
        anchor = re.sub(r"[^a-z0-9]+", "-", c["name"].lower()).strip("-")
        L += [f'<a id="{anchor}"></a>', "", f"## {c['name']}", "",
              f"{lv['icon']} {lv['label'][lang]} · {c['runs_on']}" + (f" · {c['note'][lang]}" if c.get("note") else ""), ""]
        for i, s in enumerate(c["steps"][lang], 1):
            L.append(f"{i}. {s.replace('{base}', base)}")
        L.append("")
        if c.get("image"):
            L.append(f"![{c['name']}](../guide/images/{Path(c['image']).name})")
        else:
            L.append(placeholder_md(c["placeholder"][lang]))
        L.append("")
    return "\n".join(L)


def build_guide_index(data):
    L = [f"# {data['installer']['installer']['title']}", ""]
    for l in data["ui_langs"]:
        tx = data["ui_texts"][l]
        sup = data["installer"]["support"]
        L.append(f"- {tx['lang_name']}: [{sup['install_title'][l]}](install/{l}.md) · [{tx['guide_title']}](guide/{l}.md)")
    L.append("")
    return "\n".join(L)


def build_installer_config(data):
    inst = data["installer"]
    cfg = {
        "repository": data["repo"],
        "version": data["version"],
        "base_url": base_url(data),
        "release_url": f"https://github.com/{data['repo']}/releases/latest",
        "api_latest": f"https://api.github.com/repos/{data['repo']}/releases/latest",
        "guide_url": f"https://github.com/{data['repo']}/blob/main/docs/guide/{{lang}}.md",
        "title": inst["installer"]["title"],
        "publisher": inst["installer"]["publisher"],
        "texts": data["ui_texts"],
        "halloy": inst["halloy"],
        "guide": [{"id": g["id"], "title": g["title"], "steps": g["steps"], "image": g["images"], "placeholder": g.get("placeholder")} for g in inst.get("guide", [])],
        "scripts": {
            "default_language": data["default_language"],
            "languages": data["languages"],
            "menu": data["menu"],
            "endings": data["endings"],
            "kickban": data["kickban"],
            "reasons": data["reasons"],
            "wrong_channel": data["wrong_channel"],
            "starters": data["starters"],
            "autoreply": data["autoreply"],
        },
    }
    return json.dumps(cfg, ensure_ascii=False, indent=1) + "\n"


# NO: Én linje som limes inn i mIRC og installerer scriptet uten noe program, så Windows ikke viser advarsler
# SV: En rad som klistras in i mIRC och installerar skriptet utan något program, så att Windows inte visar varningar
# DA: Én linje som indsættes i mIRC og installerer scriptet uden noget program, så Windows ikke viser advarsler
# EN: One line pasted into mIRC that installs the script without any program, so Windows shows no warnings
def build_mirc_oneliner(data):
    url = base_url(data) + "/scoutlink.mrc"
    parts = [
        "//if ($version < 7.56) { echo -a ScoutLink: mIRC 7.56+ | halt }",
        "var %d = $mircdir $+ scripts",
        "var %f = %d $+ \\scoutlink.mrc",
        "if (!$isdir(%d)) mkdir $qt(%d)",
        "var %b = %d $+ \\slboot.mrc",
        "write -c $qt(%f)",
        # NO: Et lite hjelpescript lastes ned først. Det laster scoutlink.mrc når nedlastingen er ferdig, uansett hvor treg nettet er.
        # EN: A tiny helper script loads scoutlink.mrc when the download has finished, however slow the network is.
        "write -c $qt(%b) alias sl.boot $chr(123) if ( $chr(36) $+ urlget( $+ $chr(36) $+ 1).state == ok) .load -rs $qt(%f)"
        " $chr(124) echo -a ScoutLink $chr(36) $+ iif( $+ $chr(36) $+ isalias(sl),OK - høyreklikk på et nick / right-click a nick,: nedlasting feilet / download failed)"
        " $chr(124) .timer 1 1 .unload -rs $qt(%b) $chr(125)",
        ".load -rs $qt(%b)",
        f"noop $urlget({url},gf,%f,sl.boot)",
        f".timersl.upd 0 {data['update_hours'] * 3600} sl.upd.check",
        "echo -a ScoutLink: laster ned / downloading ...",
    ]
    line = " | ".join(parts)
    if len(line) > 900:
        raise BuildError("the mIRC install line is too long")
    return line + "\n"


def outputs(data):
    files = {
        "dist/mirc/scoutlink.mrc": build_mirc(data),
        "dist/hexchat/scoutlink.py": build_hexchat(data),
        "dist/hexdroid/scoutlink.hex": build_hexdroid(data),
        "dist/weechat/scoutlink-weechat.py": build_weechat(data),
        "dist/irssi/scoutlink.pl": build_irssi(data),
        "dist/halloy/scoutlink-halloy.toml": build_halloy(data),
        "dist/version.txt": data["version"] + "\n",
        "dist/mirc-install.txt": build_mirc_oneliner(data),
        "dist/installer-config.json": build_installer_config(data),
        "docs/GUIDE.md": build_guide_index(data),
    }
    for l in data["ui_langs"]:
        files[f"docs/guide/{l}.md"] = build_guide(data, l)
        files[f"docs/install/{l}.md"] = build_install(data, l)
    if EXTRAS.exists():
        for p in sorted(EXTRAS.rglob("*")):
            if p.is_file():
                files["dist/" + p.relative_to(EXTRAS).as_posix()] = p.read_text(encoding="utf-8")
    return files


def main():
    ap = argparse.ArgumentParser(description="Build every client script from scripts.yaml and installer.yml")
    ap.add_argument("--check", action="store_true", help="validate and report whether generated files are up to date, without writing")
    args = ap.parse_args()
    try:
        data = load()
        files = outputs(data)
    except BuildError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    existing = {"dist/" + p.relative_to(DIST).as_posix() for p in DIST.rglob("*") if p.is_file()} if DIST.exists() else set()
    stale = [n for n, c in files.items() if not (ROOT / n).exists() or (ROOT / n).read_text(encoding="utf-8") != c]
    extra = sorted(existing - set(files))
    if args.check:
        if stale or extra:
            for n in stale:
                print(f"out of date: {n}")
            for n in extra:
                print(f"not generated: {n}")
            return 3
        print(f"everything is up to date (v{data['version']})")
        return 0
    for n in extra:
        (ROOT / n).unlink()
    for n, c in files.items():
        path = ROOT / n
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(c, encoding="utf-8", newline="\n")
    print(f"built v{data['version']}: {len(files)} file(s), {len(stale)} changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
