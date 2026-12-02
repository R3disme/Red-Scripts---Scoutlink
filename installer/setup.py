# NO: Woggle Scripts-installasjon: en tkinter-veiviser som tools/build_installer.py pakker til ett program.
# SV: Woggle Scripts-installation: en tkinter-guide som tools/build_installer.py paketerar till ett program.
# DA: Woggle Scripts-installation: en tkinter-guide som tools/build_installer.py pakker til ét program.
# EN: Woggle Scripts installer: a tkinter wizard bundled into one executable by tools/build_installer.py.
import argparse
import codecs
import datetime
import getpass
import json
import locale
import os
import re
import shutil
import subprocess
import sys
import threading
import tkinter as tk
import urllib.request
import webbrowser
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog

MRC = "scoutlink.mrc"
PY = "scoutlink.py"
WEE = "scoutlink-weechat.py"
PL = "scoutlink.pl"
HAL = "scoutlink-halloy.toml"
HAL_THEMES = ("scoutlink-dark.toml", "scoutlink-light.toml")
HAL_BEGIN = "# >>> ScoutLink"
HAL_END = "# <<< ScoutLink"
HAL_SRV_BEGIN = "# >>> ScoutLink-server"
HAL_SRV_END = "# <<< ScoutLink-server"
NEW_FILES = (WEE, PL, HAL) + HAL_THEMES
RFILE = "scripts\\scoutlink.mrc"
MIN_MIRC = (7, 56)


def resource_dir():
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS) / "payload"
    return Path(__file__).resolve().parent.parent


def resource(name):
    base = resource_dir()
    for c in (base / name, base / "installer" / "assets" / name, base / "dist" / name, base / "dist" / "mirc" / name, base / "dist" / "hexchat" / name,
              base / "dist" / "weechat" / name, base / "dist" / "irssi" / name, base / "dist" / "halloy" / name,
              base / "dist" / "halloy" / "themes" / name, base / "docs" / "guide" / "images" / name):
        if c.exists():
            return c
    raise FileNotFoundError(name)


CONFIG = json.loads(resource("installer-config.json").read_text(encoding="utf-8"))
SCRIPTS = CONFIG["scripts"]

# NO: Fargene følger ScoutLinks merkevareveileder: lilla, gull, rosa og grønn.
# EN: Colours follow the ScoutLink brand guidelines: purple, gold, pink and green.
APP_NAME = "Woggle Scripts"
BRAND = {"navy": "#1d1756", "yellow": "#ecac00", "lime": "#bed600", "magenta": "#de1c85"}
PALETTES = {
    "light": {"bg": "#f6f5fa", "surface": "#ffffff", "text": "#1f1d2e", "muted": "#5a5870", "border": "#dcdae8",
              "accent": "#1d1756", "accent_hover": "#2b2478", "accent_soft": "#fdf1cf", "accent_text": "#ffffff",
              "button": "#bed600", "button_hover": "#cde33a", "button_text": "#1d1756", "link": "#1a5fa8",
              "badge": "#ecac00", "badge_text": "#1d1756", "rule": "#ecac00", "pink": "#de1c85", "pink_text": "#ffffff",
              "side": "#1d1756", "side_text": "#ffffff", "side_muted": "#b4b0e2", "side_now": "#ecac00",
              "ok": "#5f7000", "warn": "#8f5400", "err": "#c62828", "chat": "#f7f7f9"},
    "dark": {"bg": "#12102e", "surface": "#1c1946", "text": "#f1f1f6", "muted": "#a9a7c8", "border": "#34306a",
             "accent": "#ecac00", "accent_hover": "#f5c040", "accent_soft": "#2c2754", "accent_text": "#1d1756",
             "button": "#bed600", "button_hover": "#cde33a", "button_text": "#1d1756", "link": "#6fb1f0",
             "badge": "#ecac00", "badge_text": "#1d1756", "rule": "#ecac00", "pink": "#de1c85", "pink_text": "#ffffff",
             "side": "#0c0a24", "side_text": "#ffffff", "side_muted": "#9a96cc", "side_now": "#ecac00",
             "ok": "#bed600", "warn": "#ecac00", "err": "#ff6b7a", "chat": "#17143a"},
}


# NO: mIRC 7 sine standardfarger og det grå Windows-utseendet.
# EN: mIRC 7's default colours and the classic grey Windows look.
MIRC = {"face": "#d4d0c8", "title1": "#0a246a", "title2": "#a6caf0", "join": "#009300", "kick": "#7f0000",
        "action": "#9c009c", "info": "#00007f"}
PRACTICE_ME = "Ranger"
PRACTICE_WINDOWS = ("Status", "#scandinavia", "#norge")
PRACTICE_TOPIC = {"#scandinavia": "Welcome to #scandinavia - be kind and read the rules at www.scoutlink.net/rules",
                  "#norge": "Velkommen til #norge"}


def version_tuple(v):
    try:
        return tuple(int(x) for x in str(v).strip().lstrip("v").split(".")[:3])
    except ValueError:
        return (0, 0, 0)


def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "ScoutLink-Setup"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def system_language():
    names = []
    for var in ("LANGUAGE", "LC_ALL", "LC_MESSAGES", "LANG"):
        if os.environ.get(var):
            names.append(os.environ[var])
    try:
        names.append(locale.getlocale()[0] or "")
    except ValueError:
        pass
    if os.name == "nt":
        try:
            import ctypes
            lcid = ctypes.windll.kernel32.GetUserDefaultUILanguage()
            names.append(locale.windows_locale.get(lcid, ""))
        except Exception:
            pass
    for n in names:
        n = n.lower()
        if n.startswith(("nb", "nn", "no")) or "norw" in n:
            return "no"
        if n.startswith("da") or "danish" in n:
            return "da"
        if n.startswith("sv") or "swed" in n:
            return "sv"
        if n.startswith("en"):
            return "en"
    return "no"


def system_dark():
    try:
        if os.name == "nt":
            import winreg
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize")
            return winreg.QueryValueEx(key, "AppsUseLightTheme")[0] == 0
        if "dark" in os.environ.get("GTK_THEME", "").lower():
            return True
        out = subprocess.run(["gsettings", "get", "org.gnome.desktop.interface", "color-scheme"],
                             capture_output=True, text=True, timeout=2).stdout
        return "dark" in out
    except Exception:
        return False


def read_ini(path):
    sections = {}
    order = []
    if not path.exists():
        return sections, order
    current = None
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        s = line.strip()
        if s.startswith("[") and s.endswith("]"):
            current = s[1:-1]
            if current not in sections:
                sections[current] = {}
                order.append(current)
        elif current is not None and "=" in line:
            k, v = line.split("=", 1)
            sections[current][k.strip()] = v
    return sections, order


def write_ini(path, sections, order):
    lines = []
    for name in order:
        if name not in sections:
            continue
        lines.append("[{}]".format(name))
        for k, v in sections[name].items():
            lines.append("{}={}".format(k, v))
        lines.append("")
    path.write_text("\r\n".join(lines), encoding="utf-8")


class Client:
    def __init__(self, kind, label, path, flavor=None):
        self.kind = kind
        self.label = label
        self.path = Path(path)
        self.flavor = flavor or kind

    @property
    def script_file(self):
        if self.kind == "mirc":
            return self.path / "scripts" / MRC
        if self.kind == "weechat":
            return self.path / "python" / "scoutlink.py"
        if self.kind == "irssi":
            return self.path / "scripts" / PL
        if self.kind == "halloy":
            return self.path / "config.toml"
        return self.path / "addons" / PY

    def installed_version(self):
        f = self.script_file
        if not f.exists():
            return None
        text = f.read_text(encoding="utf-8", errors="replace")
        if self.kind == "halloy":
            m = re.search(r"^{} (\S+)".format(re.escape(HAL_BEGIN)), text, re.M)
            return m.group(1) if m else None
        m = (re.search(r"alias -l sl\.ver return (\S+)", text) or re.search(r"__module_version__ = ['\"]([^'\"]+)", text)
             or re.search(r"^VERSION = ['\"]([^'\"]+)", text, re.M) or re.search(r"our \$VERSION = '([^']+)'", text))
        return m.group(1) if m else "?"

    def settings(self):
        if self.kind in ("weechat", "irssi", "halloy"):
            return {}
        if self.kind == "mirc":
            sections, _ = read_ini(self.path / "scripts" / "scoutlink.ini")
            s = sections.get("settings", {})
            items = sorted(sections.get("autoreply", {}).items(), key=lambda kv: int(re.sub(r"\D", "", kv[0]) or 0))
            return {"ircop": s.get("ircop") == "1", "lang": s.get("lang"), "autoreply": s.get("autoreply", "1") != "0",
                    "autoreply_lines": [v for _, v in items]}
        try:
            return json.loads((self.path / "scoutlink.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}


def candidate_dirs():
    home = Path.home()
    out = []
    if os.name == "nt":
        appdata = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))
        out.append(("mirc", "mIRC", appdata / "mIRC", "mirc"))
        out.append(("hexchat", "ZoiteChat", appdata / "ZoiteChat", "zoitechat"))
        out.append(("hexchat", "HexChat", appdata / "HexChat", "hexchat"))
        out.append(("halloy", "Halloy", appdata / "halloy", "halloy"))
    else:
        cfg = Path(os.environ.get("XDG_CONFIG_HOME", home / ".config"))
        out.append(("hexchat", "ZoiteChat", cfg / "zoitechat", "zoitechat"))
        out.append(("hexchat", "HexChat", cfg / "hexchat", "hexchat"))
        out.append(("hexchat", "HexChat (Flatpak)", home / ".var" / "app" / "io.github.Hexchat" / "config" / "hexchat", "flatpak"))
        wine = Path(os.environ.get("WINEPREFIX", home / ".wine"))
        out.append(("mirc", "mIRC (Wine)", wine / "drive_c" / "users" / getpass.getuser() / "AppData" / "Roaming" / "mIRC", "wine"))
        data = Path(os.environ.get("XDG_DATA_HOME", home / ".local" / "share"))
        out.append(("weechat", "WeeChat", data / "weechat", "weechat"))
        out.append(("weechat", "WeeChat (~/.weechat)", home / ".weechat", "weechat"))
        out.append(("irssi", "irssi", home / ".irssi", "irssi"))
        out.append(("halloy", "Halloy", cfg / "halloy", "halloy"))
        out.append(("halloy", "Halloy (Flatpak)", home / ".var" / "app" / "org.squidowl.halloy" / "config" / "halloy", "flatpak"))
        out.append(("halloy", "Halloy (macOS)", home / "Library" / "Application Support" / "halloy", "halloy"))
    return out


def detect_clients():
    found = []
    for kind, label, path, flavor in candidate_dirs():
        if kind == "mirc" and (path / "mirc.ini").exists():
            found.append(Client(kind, label, path, flavor))
        elif kind in ("hexchat", "weechat", "irssi", "halloy") and path.is_dir():
            found.append(Client(kind, label, path, flavor))
    return found


def client_from_folder(path):
    path = Path(path)
    if (path / "mirc.ini").exists():
        return Client("mirc", "mIRC ({})".format(path.name), path, "wine" if os.name != "nt" else "mirc")
    if any((path / n).exists() for n in ("hexchat.conf", "zoitechat.conf", "addons")):
        flavor = "zoitechat" if (path / "zoitechat.conf").exists() else "hexchat"
        return Client("hexchat", "{} ({})".format("ZoiteChat" if flavor == "zoitechat" else "HexChat", path.name), path, flavor)
    if (path / "weechat.conf").exists() or (path / "python" / "autoload").is_dir():
        return Client("weechat", "WeeChat ({})".format(path.name), path)
    if (path / "config").exists() and "irssi" in path.name.lower():
        return Client("irssi", "irssi ({})".format(path.name), path)
    if (path / "config.toml").exists() or (path / "themes").is_dir():
        return Client("halloy", "Halloy ({})".format(path.name), path)
    return None


def mirc_running():
    try:
        if os.name == "nt":
            out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq mirc.exe", "/NH"], capture_output=True, text=True,
                                 creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout
            return "mirc.exe" in out.lower()
        out = subprocess.run(["pgrep", "-fi", "mirc.exe"], capture_output=True, text=True).stdout
        return bool(out.strip())
    except OSError:
        return False


def windows_uninstall_entries():
    entries = []
    try:
        import winreg
    except ImportError:
        return entries
    roots = [(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
             (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
             (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall")]
    for hive, sub in roots:
        try:
            key = winreg.OpenKey(hive, sub)
        except OSError:
            continue
        for i in range(winreg.QueryInfoKey(key)[0]):
            try:
                k = winreg.OpenKey(key, winreg.EnumKey(key, i))
            except OSError:
                continue
            vals = {}
            for name in ("DisplayName", "DisplayVersion", "InstallLocation", "DisplayIcon"):
                try:
                    vals[name] = str(winreg.QueryValueEx(k, name)[0])
                except OSError:
                    pass
            entries.append(vals)
    return entries


# NO: Wine lagrer Windows-registeret som ren tekst i system.reg og user.reg
# SV: Wine sparar Windows-registret som vanlig text i system.reg och user.reg
# DA: Wine gemmer Windows-registreringsdatabasen som ren tekst i system.reg og user.reg
# EN: Wine keeps the Windows registry as plain text in system.reg and user.reg
def wine_uninstall_entries():
    prefix = Path(os.environ.get("WINEPREFIX", Path.home() / ".wine"))
    entries = []
    for reg in (prefix / "system.reg", prefix / "user.reg"):
        if not reg.exists():
            continue
        text = reg.read_text(encoding="utf-8", errors="replace")
        for block in text.split("\n\n"):
            if "\\\\Uninstall\\\\" not in block:
                continue
            vals = dict(re.findall(r'^"(DisplayName|DisplayVersion|InstallLocation|DisplayIcon)"="(.*)"$', block, re.M))
            if vals:
                entries.append({k: v.replace("\\\\", "\\") for k, v in vals.items()})
    return entries


def find_program(name):
    entries = windows_uninstall_entries() if os.name == "nt" else wine_uninstall_entries()
    for e in entries:
        if e.get("DisplayName", "").lower().startswith(name.lower()):
            return e
    return None


def wine_path(p):
    if os.name != "nt" and re.match(r"^[A-Za-z]:\\", p):
        prefix = Path(os.environ.get("WINEPREFIX", Path.home() / ".wine"))
        return str(prefix / ("drive_" + p[0].lower()) / p[3:].replace("\\", "/"))
    return p


def mirc_exe():
    entry = find_program("mIRC")
    candidates = []
    if entry:
        if entry.get("DisplayIcon"):
            candidates.append(entry["DisplayIcon"].split(",")[0].strip('"'))
        if entry.get("InstallLocation"):
            candidates.append(entry["InstallLocation"].rstrip("\\") + "\\mirc.exe")
    if os.name == "nt":
        for pf in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)")):
            if pf:
                candidates.append(str(Path(pf) / "mIRC" / "mirc.exe"))
    else:
        prefix = Path(os.environ.get("WINEPREFIX", Path.home() / ".wine"))
        for pf in ("Program Files", "Program Files (x86)"):
            candidates.append(str(prefix / "drive_c" / pf / "mIRC" / "mirc.exe"))
    for c in candidates:
        c = wine_path(c)
        if Path(c).exists():
            return c
    return None


def check_client(client):
    results = []
    if client.kind in ("weechat", "irssi", "halloy"):
        return results
    if client.kind == "mirc":
        entry = find_program("mIRC")
        ver = entry.get("DisplayVersion") if entry else None
        if ver:
            if version_tuple(ver)[:2] >= MIN_MIRC:
                results.append(("ok", "chk_mirc_ok", {"v": ver}, None))
            else:
                results.append(("warn", "chk_mirc_old", {"v": ver}, None))
        else:
            results.append(("warn", "chk_mirc_unknown", {}, None))
        if mirc_running():
            results.append(("err", "chk_mirc_running", {}, None))
        return results
    if os.name == "nt":
        names = ["ZoiteChat", "HexChat"] if client.flavor == "zoitechat" else ["HexChat", "ZoiteChat"]
        entry = None
        for n in names:
            entry = find_program(n)
            if entry:
                break
        loc = Path(entry["InstallLocation"]) if entry and entry.get("InstallLocation") else None
        if loc and (loc / "plugins").is_dir():
            ok = any("python" in f.name.lower() for f in (loc / "plugins").iterdir())
            results.append(("ok", "chk_py_ok", {}, None) if ok else ("err", "chk_py_missing", {}, "chk_py_win"))
        else:
            results.append(("warn", "chk_py_unknown", {}, "chk_py_win"))
        return results
    if client.flavor == "flatpak":
        out = ""
        try:
            out = subprocess.run(["flatpak", "list", "--columns=application"], capture_output=True, text=True, timeout=10).stdout
        except Exception:
            pass
        fix = "$flatpak install flathub io.github.Hexchat.Plugin.Python"
        if "Hexchat.Plugin.Python" in out:
            results.append(("ok", "chk_py_ok", {}, None))
        else:
            results.append(("err", "chk_py_missing", {}, fix) if out else ("warn", "chk_py_unknown", {}, fix))
        return results
    app = "zoitechat" if client.flavor == "zoitechat" else "hexchat"
    plugin_dirs = [Path(p) / app / "plugins" for p in ("/usr/lib", "/usr/lib64", "/usr/local/lib", "/usr/lib/x86_64-linux-gnu")]
    has_plugin = any(d.is_dir() and any("python" in f.name.lower() for f in d.iterdir()) for d in plugin_dirs)
    cffi_ok = True
    fix = None
    if shutil.which("pacman"):
        cffi_ok = subprocess.run(["pacman", "-Q", "python-cffi"], capture_output=True).returncode == 0
        fix = "$sudo pacman -S --needed python-cffi"
    elif shutil.which("apt"):
        fix = "$sudo apt install {}-python3".format(app)
    elif shutil.which("dnf"):
        fix = "$sudo dnf install {}-python3".format(app)
    if has_plugin and cffi_ok:
        results.append(("ok", "chk_py_ok", {}, None))
    elif any(d.is_dir() for d in plugin_dirs):
        results.append(("err", "chk_py_missing", {}, fix))
    else:
        results.append(("warn", "chk_py_unknown", {}, fix))
    return results


def start_command(client):
    if client.kind == "halloy":
        if client.flavor == "flatpak":
            return ["flatpak", "run", "org.squidowl.halloy"] if shutil.which("flatpak") else None
        exe = shutil.which("halloy")
        return [exe] if exe else None
    if client.kind in ("weechat", "irssi"):
        return None
    if client.kind == "mirc":
        exe = mirc_exe()
        if not exe:
            return None
        if os.name == "nt":
            return [exe]
        return ["wine", exe] if shutil.which("wine") else None
    if client.flavor == "flatpak":
        return ["flatpak", "run", "io.github.Hexchat"] if shutil.which("flatpak") else None
    if os.name == "nt":
        name = "ZoiteChat" if client.flavor == "zoitechat" else "HexChat"
        entry = find_program(name)
        if entry and entry.get("InstallLocation"):
            exe = Path(entry["InstallLocation"]) / "{}.exe".format(name.lower())
            if exe.exists():
                return [str(exe)]
        return None
    exe = shutil.which("zoitechat" if client.flavor == "zoitechat" else "hexchat")
    return [exe] if exe else None


def read_ini_lines(path):
    raw = path.read_bytes()
    bom = raw.startswith(codecs.BOM_UTF8)
    text = raw.decode("utf-8-sig", errors="surrogateescape")
    nl = "\r\n" if "\r\n" in text else "\n"
    return text.split(nl), nl, bom


def write_ini_lines(path, lines, nl, bom):
    path.write_bytes((codecs.BOM_UTF8 if bom else b"") + nl.join(lines).encode("utf-8", errors="surrogateescape"))


def section_bounds(lines, name):
    start = None
    for i, line in enumerate(lines):
        s = line.strip()
        if s.lower() == "[{}]".format(name):
            start = i
        elif start is not None and s.startswith("[") and s.endswith("]"):
            return start, i
    return (start, len(lines)) if start is not None else (None, None)


# NO: mIRC laster remote-scriptene som står under [rfiles] i mirc.ini
# SV: mIRC laddar remote-skripten som står under [rfiles] i mirc.ini
# DA: mIRC indlæser de remote-scripts der står under [rfiles] i mirc.ini
# EN: mIRC loads the remote scripts listed under [rfiles] in mirc.ini
def register_rfile(ini, rel):
    lines, nl, bom = read_ini_lines(ini)
    start, end = section_bounds(lines, "rfiles")
    if start is None:
        while lines and not lines[-1].strip():
            lines.pop()
        lines += ["", "[rfiles]", "n0={}".format(rel), ""]
        write_ini_lines(ini, lines, nl, bom)
        return
    nums = []
    for line in lines[start + 1:end]:
        m = re.match(r"\s*n(\d+)=(.*)", line, re.I)
        if m:
            nums.append(int(m.group(1)))
            if m.group(2).strip().lower().endswith("scoutlink.mrc"):
                return
    insert_at = end
    while insert_at > start + 1 and not lines[insert_at - 1].strip():
        insert_at -= 1
    lines.insert(insert_at, "n{}={}".format(max(nums) + 1 if nums else 0, rel))
    write_ini_lines(ini, lines, nl, bom)


def unregister_rfile(ini):
    if not ini.exists():
        return
    lines, nl, bom = read_ini_lines(ini)
    start, end = section_bounds(lines, "rfiles")
    if start is None:
        return
    lines[start + 1:end] = [l for l in lines[start + 1:end] if not re.match(r"\s*n\d+=.*scoutlink\.mrc\s*$", l, re.I)]
    write_ini_lines(ini, lines, nl, bom)


def link_or_copy(target, link):
    link.parent.mkdir(parents=True, exist_ok=True)
    if link.is_symlink() or link.exists():
        link.unlink()
    try:
        link.symlink_to(os.path.relpath(target, link.parent))
    except OSError:
        shutil.copyfile(target, link)


# NO: Halloy har ingen skript. Aliasene legges i config.toml mellom to merkelinjer, så de kan oppdateres og fjernes.
#     Aliaser du allerede har med samme navn, beholdes.
# EN: Halloy has no scripting. The aliases go into config.toml between two marker lines, so they can be updated
#     and removed. Aliases you already have with the same name are kept.
def halloy_strip(lines):
    out, skip = [], False
    for line in lines:
        if line.strip().startswith(HAL_BEGIN):
            skip = True
            continue
        if skip:
            if line.strip().startswith(HAL_END):
                skip = False
            continue
        out.append(line)
    while out and not out[-1].strip():
        out.pop()
    return out


# NO: Serveren legges i en egen blokk med egne merkelinjer (HAL_SRV_*), og bare hvis ingen server peker til ScoutLink fra før.
#     Passord skrives aldri.
# EN: The server goes into its own block with its own marker lines (HAL_SRV_*), and only if no server already points at
#     ScoutLink. A password is never written.
def irc_nick(name):
    nick = re.sub(r"[^A-Za-z0-9_\-\[\]\\`^{|}]", "", str(name or ""))
    nick = nick.lstrip("-0123456789")
    return nick[:30]


def toml_str(s):
    return json.dumps(str(s), ensure_ascii=False)


def halloy_server_spec(settings, old_text=""):
    cfg = CONFIG["halloy"]
    srv = cfg["server"]
    chans = cfg["channels"].get(settings.get("lang")) or cfg["channels"]["en"]
    kept = re.search(r'^{}\n.*?^nickname = "([^"\n]+)"'.format(re.escape(HAL_SRV_BEGIN)), old_text or "", re.M | re.S)
    try:
        user = getpass.getuser()
    except Exception:
        user = ""
    nick = irc_nick(settings.get("nick")) or (irc_nick(kept.group(1)) if kept else "") or irc_nick(user) or "Scout"
    return {"name": srv["name"], "host": srv["host"], "port": int(srv["port"]), "tls": bool(srv["tls"]),
            "nickname": nick, "channels": list(chans)}


def halloy_server_block(spec, name):
    return [HAL_SRV_BEGIN,
            "[servers.{}]".format(name),
            "nickname = {}".format(toml_str(spec["nickname"])),
            "server = {}".format(toml_str(spec["host"])),
            "port = {}".format(spec["port"]),
            "use_tls = {}".format("true" if spec["tls"] else "false"),
            "channels = [{}]".format(", ".join(toml_str(c) for c in spec["channels"])),
            HAL_SRV_END]


def halloy_merge(config_text, alias_text, server=None):
    import tomllib
    lines = halloy_strip(config_text.splitlines())
    try:
        parsed = tomllib.loads("\n".join(lines))
    except tomllib.TOMLDecodeError as e:
        raise ValueError("config.toml: {}".format(e))
    mine = parsed.get("buffer", {}).get("commands", {}).get("aliases", {})
    block, inside = [], False
    for line in alias_text.splitlines():
        if line.startswith(HAL_BEGIN):
            inside = True
        if inside:
            name = line.split("=", 1)[0].strip()
            if "=" not in line or name not in mine:
                block.append(line)
        if line.strip() == HAL_END:
            break
    head = next((i for i, l in enumerate(lines) if l.strip() == "[buffer.commands.aliases]"), None)
    if head is None:
        while lines and not lines[-1].strip():
            lines.pop()
        lines += ["", "[buffer.commands.aliases]"]
        head = len(lines) - 1
    lines[head + 1:head + 1] = block
    if server and not halloy_has_server(parsed, server["host"]):
        servers = parsed.get("servers", {})
        name = server["name"] if server["name"] not in servers else server["name"] + "-irc"
        lines += [""] + halloy_server_block(server, name)
    text = "\n".join(lines) + "\n"
    tomllib.loads(text)
    return text


def halloy_has_server(parsed, host):
    servers = parsed.get("servers", {})
    return any(isinstance(v, dict) and str(v.get("server", "")).strip().lower() == host.lower() for v in servers.values())


def install(client, files, settings):
    custom = settings.get("autoreply_lines") or []
    if client.kind == "weechat":
        target = client.path / "python" / "scoutlink.py"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(files[WEE])
        link_or_copy(target, client.path / "python" / "autoload" / "scoutlink.py")
        return
    if client.kind == "irssi":
        target = client.path / "scripts" / PL
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(files[PL])
        link_or_copy(target, client.path / "scripts" / "autorun" / PL)
        return
    if client.kind == "halloy":
        cfg = client.path / "config.toml"
        old = cfg.read_text(encoding="utf-8") if cfg.exists() else ""
        spec = halloy_server_spec(settings, old)
        new = halloy_merge(old, files[HAL].decode("utf-8"), spec)
        if old and not (client.path / "config.toml.bak-scoutlink").exists():
            (client.path / "config.toml.bak-scoutlink").write_text(old, encoding="utf-8")
        client.path.mkdir(parents=True, exist_ok=True)
        cfg.write_text(new, encoding="utf-8")
        (client.path / "themes").mkdir(exist_ok=True)
        for t in HAL_THEMES:
            (client.path / "themes" / t).write_bytes(files[t])
        if HAL_SRV_BEGIN in new:
            return [("halloy_server_added", {"chans": ", ".join(spec["channels"]), "nick": spec["nickname"]})]
        return [("halloy_server_kept", {})]
    if client.kind == "mirc":
        scripts = client.path / "scripts"
        scripts.mkdir(parents=True, exist_ok=True)
        (scripts / MRC).write_bytes(files[MRC])
        ini = scripts / "scoutlink.ini"
        sections, order = read_ini(ini)
        if "settings" not in sections:
            sections["settings"] = {}
            order.append("settings")
        sections["settings"]["ircop"] = "1" if settings["ircop"] else "0"
        sections["settings"]["lang"] = settings["lang"]
        sections["settings"]["autoreply"] = "1" if settings["autoreply"] else "0"
        if custom:
            if "autoreply" not in order:
                order.append("autoreply")
            sections["autoreply"] = {"n{}".format(i): line for i, line in enumerate(custom)}
        else:
            sections.pop("autoreply", None)
        write_ini(ini, sections, order)
        register_rfile(client.path / "mirc.ini", RFILE)
        return
    addons = client.path / "addons"
    addons.mkdir(parents=True, exist_ok=True)
    (addons / PY).write_bytes(files[PY])
    f = client.path / "scoutlink.json"
    try:
        current = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        current = {}
    current.update({"ircop": settings["ircop"], "lang": settings["lang"], "autoreply": settings["autoreply"]})
    if custom:
        current["autoreply_lines"] = custom
    else:
        current.pop("autoreply_lines", None)
    f.write_text(json.dumps(current, indent=2, ensure_ascii=False), encoding="utf-8")


def uninstall(client):
    if client.kind in ("weechat", "irssi"):
        sub = "python" if client.kind == "weechat" else "scripts"
        auto = "autoload" if client.kind == "weechat" else "autorun"
        name = "scoutlink.py" if client.kind == "weechat" else PL
        for f in (client.path / sub / auto / name, client.path / sub / name):
            if f.is_symlink() or f.exists():
                f.unlink()
        return
    if client.kind == "halloy":
        cfg = client.path / "config.toml"
        if cfg.exists():
            cfg.write_text("\n".join(halloy_strip(cfg.read_text(encoding="utf-8").splitlines())) + "\n", encoding="utf-8")
        for t in HAL_THEMES:
            f = client.path / "themes" / t
            if f.exists():
                f.unlink()
        return
    if client.kind == "mirc":
        for f in (client.path / "scripts" / MRC, client.path / "scripts" / "scoutlink.ini"):
            if f.exists():
                f.unlink()
        unregister_rfile(client.path / "mirc.ini")
    else:
        for f in (client.path / "addons" / PY, client.path / "scoutlink.json"):
            if f.exists():
                f.unlink()


# NO: Installer Halloy hvis det mangler. Linux: Flatpak (uten administrator). Windows: nyeste .msi fra GitHub. macOS: bare lenke.
# EN: Installs Halloy if it is missing. Linux: Flatpak (no administrator). Windows: the latest .msi from GitHub. macOS: link only.
def halloy_offer():
    inst = CONFIG["halloy"]["install"]
    if sys.platform == "darwin":
        return {"mode": "mac", "url": inst["release_url"]}
    if os.name == "nt":
        return {"mode": "msi", "url": inst["release_url"]}
    cmd = ["flatpak", "install", "--user", "-y", "flathub", inst["flatpak"]]
    if shutil.which("flatpak"):
        return {"mode": "flatpak", "cmd": cmd, "text": " ".join(cmd)}
    return {"mode": "cmd", "cmd": cmd, "text": " ".join(cmd)}


def halloy_present():
    return bool(shutil.which("halloy")) or os.name == "nt" and any(
        (Path(os.environ.get(v, "")) / "Halloy").is_dir() for v in ("ProgramFiles", "LOCALAPPDATA") if os.environ.get(v))


def halloy_msi_asset(release, machine=None):
    import platform
    machine = (machine or platform.machine()).lower()
    arm = machine in ("arm64", "aarch64")
    msis = [a for a in release.get("assets", []) if str(a.get("name", "")).lower().endswith(".msi") and a.get("browser_download_url")]
    if not msis:
        raise ValueError("no .msi in the latest Halloy release")
    want = ("aarch64", "arm64") if arm else ("x86_64", "x64", "amd64")
    pick = next((a for a in msis if any(w in a["name"].lower() for w in want)), msis[0])
    return pick["name"], pick["browser_download_url"]


def install_halloy(offer):
    import tempfile
    inst = CONFIG["halloy"]["install"]
    if offer["mode"] == "flatpak":
        r = subprocess.run(offer["cmd"], capture_output=True, text=True, timeout=1800)
        if r.returncode:
            raise OSError((r.stderr or r.stdout or "flatpak failed").strip().splitlines()[-1])
    elif offer["mode"] == "msi":
        name, url = halloy_msi_asset(json.loads(fetch(inst["release_api"])))
        if not url.startswith("https://github.com/squidowl/halloy/"):
            raise OSError("unexpected download address")
        folder = Path(tempfile.mkdtemp(prefix="halloy-"))
        target = folder / Path(name).name
        target.write_bytes(fetch(url, timeout=300))
        r = subprocess.run(["msiexec", "/i", str(target), "/passive", "/norestart"], timeout=1800)
        if r.returncode not in (0, 3010):
            raise OSError("msiexec {}".format(r.returncode))
    else:
        raise OSError(offer["mode"])


def halloy_client_after_install(offer):
    want_flatpak = offer["mode"] == "flatpak"
    for kind, label, path, flavor in candidate_dirs():
        if kind == "halloy" and (flavor == "flatpak") == want_flatpak:
            return Client(kind, label, path, flavor)
    return None


# NO: Privat testversjon av Halloy (Linux og Windows). Først siste release via gh. Linux bygger fra kildekoden hvis
#     det ikke finnes en release; Windows har ingen kildebygging.
#     Selve konfigurasjonen skrives av den vanlige Halloy-koden over, pluss en [scoutlink]-seksjon.
# EN: Private test build of Halloy (Linux and Windows). First the latest release via gh. Linux builds from source
#     when there is no release; Windows has no source build.
#     The configuration is written by the regular Halloy code above, plus a [scoutlink] section.
HAL_TEST_REPO = "WoggleSL/woggle"
# NO: Woggle het tidligere halloy-scoutlink; eldre utgivelser bruker de gamle navnene.
# EN: Woggle used to be called halloy-scoutlink; older releases use the old names.
HAL_TEST_ASSET_LINUX = ("woggle-linux-x86_64*", "halloy-scoutlink-linux-x86_64*")
HAL_TEST_ASSET_WINDOWS = ("woggle-windows-x86_64.zip", "halloy-scoutlink-windows-x86_64.zip")
HAL_SHORTCUT_PS = (
    "param($Target, $Link, $Icon)\n"
    "$s = (New-Object -ComObject WScript.Shell).CreateShortcut($Link)\n"
    "$s.TargetPath = $Target\n"
    "$s.WorkingDirectory = Split-Path -Parent $Target\n"
    "if ($Icon) { $s.IconLocation = $Icon }\n"
    "$s.Save()\n")
HAL_TEST_MEMBERS = {"linux": (("woggle", "halloy-scoutlink"), ("woggle.png", "halloy-scoutlink.png")),
                    "windows": (("woggle.exe", "halloy-scoutlink.exe"), ("woggle.ico", "halloy-scoutlink.ico"))}
# NO: Nyere kildekode bruker Woggles egen app-id; eldre bruker Halloys.
# EN: Newer source uses Woggle's own app id; older source uses Halloy's.
HAL_TEST_SOURCE_ICONS = ("assets/linux/icons/hicolor/256x256/apps/io.github.WoggleSL.Woggle.png",
                         "assets/linux/icons/hicolor/256x256/apps/org.squidowl.halloy.png")
HAL_TEST_DESKTOP = """[Desktop Entry]
Type=Application
Name=Woggle
Exec={exe} %u
Icon=woggle
StartupWMClass=io.github.WoggleSL.Woggle
Terminal=false
Categories=Network;Chat;IRCClient;
MimeType=x-scheme-handler/irc;x-scheme-handler/ircs;
"""


class HalloyTestError(Exception):
    def __init__(self, key, **kw):
        super().__init__(key)
        self.key = key
        self.kw = kw


def halloy_test_available():
    return sys.platform.startswith("linux") or os.name == "nt"


def halloy_test_asset():
    return HAL_TEST_ASSET_WINDOWS if os.name == "nt" else HAL_TEST_ASSET_LINUX


def halloy_add_scoutlink_section(config_text, lang):
    import tomllib
    parsed = tomllib.loads(config_text)
    if "scoutlink" in parsed:
        return config_text
    text = config_text.rstrip("\n") + "\n\n[scoutlink]\nlanguage = {}\nservers = [\"scoutlink\"]\n".format(toml_str(lang))
    tomllib.loads(text)
    return text


def halloy_test_run(cmd, timeout=None, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)


def halloy_test_has_access():
    if not shutil.which("gh"):
        return False
    if halloy_test_run(["gh", "auth", "status"], 60).returncode:
        return False
    return halloy_test_run(["gh", "repo", "view", HAL_TEST_REPO], 60).returncode == 0


def halloy_test_members(names, kind):
    """Picks the program and the icon out of the archive member names."""
    progs, icons = HAL_TEST_MEMBERS[kind]
    low = {n: Path(n).name.lower() for n in names}

    def pick(wanted):
        return next((n for w in wanted for n, b in low.items() if b == w), None)

    return pick(progs), pick(icons)


def halloy_test_latest_tag():
    """Newest published release, pre-releases included (drafts are skipped)."""
    r = halloy_test_run(["gh", "release", "list", "--repo", HAL_TEST_REPO, "--exclude-drafts", "--limit", "1",
                         "--json", "tagName", "--jq", ".[0].tagName // empty"], 60)
    return r.stdout.strip() if r.returncode == 0 else ""


def halloy_test_from_release(log):
    import platform
    import tempfile
    import tarfile
    if platform.machine().lower() not in ("x86_64", "amd64"):
        return None
    # NO: Testversjonene er forhåndsutgivelser, og de telles aldri som "latest", så taggen må hentes først.
    # EN: Test builds are pre-releases, which never count as "latest", so look up the tag first.
    tag = halloy_test_latest_tag()
    if not tag:
        return None
    log("gh release download " + tag)
    folder = Path(tempfile.mkdtemp(prefix="woggle-"))
    patterns = [a for pattern in halloy_test_asset() for a in ("--pattern", pattern)]
    r = halloy_test_run(["gh", "release", "download", tag, "--repo", HAL_TEST_REPO, *patterns, "--dir", str(folder)], 600)
    files = [f for f in folder.iterdir() if f.is_file()] if r.returncode == 0 else []
    if not files:
        return None
    f = files[0]
    if f.name.endswith(".zip"):
        import zipfile
        with zipfile.ZipFile(f) as z:
            prog, icon = halloy_test_members(z.namelist(), "windows")
            if prog is None:
                return None
            src = folder / "woggle.exe"
            src.write_bytes(z.read(prog))
            ico = None
            if icon:
                ico = folder / "woggle.ico"
                ico.write_bytes(z.read(icon))
        return src, ico
    if f.name.endswith((".tar.gz", ".tgz")):
        with tarfile.open(f) as tar:
            files_in = [m for m in tar.getmembers() if m.isfile()]
            prog, icon = halloy_test_members([m.name for m in files_in], "linux")
            if prog is None:
                return None
            src = folder / "woggle.bin"
            src.write_bytes(tar.extractfile(prog).read())
            png = None
            if icon:
                png = folder / "woggle.png"
                png.write_bytes(tar.extractfile(icon).read())
        return src, png
    return f, None


def halloy_test_from_source(log):
    if os.name == "nt":
        raise HalloyTestError("halloy_test_norelease_win")
    if not shutil.which("cargo"):
        raise HalloyTestError("halloy_test_nocargo")
    src = Path.home() / ".local" / "src" / "woggle"
    if (src / ".git").is_dir():
        log("git pull")
        halloy_test_run(["git", "-C", str(src), "pull", "--ff-only"], 600)
    else:
        src.parent.mkdir(parents=True, exist_ok=True)
        log("gh repo clone")
        r = halloy_test_run(["gh", "repo", "clone", HAL_TEST_REPO, str(src)], 1800)
        if r.returncode:
            raise HalloyTestError("halloy_test_failed", e=(r.stderr or r.stdout or "clone failed").strip().splitlines()[-1])
    log("cargo build --release")
    r = halloy_test_run(["nice", "-n", "15", "cargo", "build", "--release", "-j", "2"], 4 * 3600, cwd=str(src))
    if r.returncode:
        raise HalloyTestError("halloy_test_failed", e=(r.stderr or r.stdout or "cargo failed").strip().splitlines()[-1])
    icon = next((src / p for p in HAL_TEST_SOURCE_ICONS if (src / p).is_file()), None)
    return src / "target" / "release" / "halloy", icon


def halloy_test_write_launcher_windows(binary, icon=None, local=None, appdata=None):
    import tempfile
    local = Path(local or os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    appdata = Path(appdata or os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming")
    old = local / "Programs" / "halloy-scoutlink"
    if (old / "halloy-scoutlink.exe").is_file():
        shutil.rmtree(old, ignore_errors=True)
    exe = local / "Programs" / "woggle" / "woggle.exe"
    exe.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(binary, exe)
    ico = ""
    if icon and Path(icon).is_file():
        ico = str(exe.with_suffix(".ico"))
        shutil.copyfile(icon, ico)
    menu = appdata / "Microsoft" / "Windows" / "Start Menu" / "Programs"
    (menu / "Halloy (ScoutLink).lnk").unlink(missing_ok=True)
    link = menu / "Woggle.lnk"
    link.parent.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix="woggle-ps-"))
    script = folder / "shortcut.ps1"
    script.write_text(HAL_SHORTCUT_PS, encoding="utf-8")
    r = halloy_test_run(["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", str(script),
                         str(exe), str(link), ico], 120)
    if r.returncode:
        raise HalloyTestError("halloy_test_failed", e=(r.stderr or r.stdout or "shortcut failed").strip().splitlines()[-1])
    return exe


def halloy_test_remove_old_linux(home):
    """Removes what earlier versions of this installer put there under the old name."""
    share = home / ".local" / "share"
    old_desktop = share / "applications" / "halloy-scoutlink.desktop"
    if old_desktop.is_file() and "Name=Halloy (ScoutLink)" in old_desktop.read_text(encoding="utf-8", errors="replace"):
        old_desktop.unlink()
        (home / ".local" / "bin" / "halloy-scoutlink").unlink(missing_ok=True)
        (share / "icons" / "hicolor" / "256x256" / "apps" / "halloy-scoutlink.png").unlink(missing_ok=True)


def halloy_test_write_launcher(binary, icon=None, home=None):
    if os.name == "nt" and home is None:
        return halloy_test_write_launcher_windows(binary, icon)
    home = Path(home) if home else Path.home()
    halloy_test_remove_old_linux(home)
    exe = home / ".local" / "bin" / "woggle"
    exe.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(binary, exe)
    exe.chmod(0o755)
    if icon and Path(icon).is_file():
        png = home / ".local" / "share" / "icons" / "hicolor" / "256x256" / "apps" / "woggle.png"
        png.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(icon, png)
    desktop = home / ".local" / "share" / "applications" / "woggle.desktop"
    desktop.parent.mkdir(parents=True, exist_ok=True)
    desktop.write_text(HAL_TEST_DESKTOP.format(exe=exe), encoding="utf-8")
    return exe


def woggle_config_dir(name="woggle"):
    if os.name == "nt":
        return Path(os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming") / name
    return Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / name


def woggle_reads_halloy_folder(tag):
    """Woggle releases before v1.2.0 read their config from the halloy folder."""
    m = re.match(r"v?(\d+)\.(\d+)(?:\.(\d+))?", tag or "")
    if not m:
        return False
    return tuple(int(x or 0) for x in m.groups()) < (1, 2, 0)


def halloy_test_write_config(files, settings, cfg_dir=None):
    if not cfg_dir:
        cfg_dir = woggle_config_dir()
    cfg_dir = Path(cfg_dir)
    client = Client("halloy", "Woggle", cfg_dir, "halloy")
    install(client, files, settings)
    cfg = cfg_dir / "config.toml"
    cfg.write_text(halloy_add_scoutlink_section(cfg.read_text(encoding="utf-8"), settings.get("lang") or "en"), encoding="utf-8")


def install_halloy_test(files, settings, log):
    if not halloy_test_available():
        raise HalloyTestError("halloy_test_failed", e="Linux and Windows only")
    if not shutil.which("gh"):
        raise HalloyTestError("halloy_test_nogh_win" if os.name == "nt" else "halloy_test_noaccess")
    if not halloy_test_has_access():
        raise HalloyTestError("halloy_test_noaccess")
    got = halloy_test_from_release(log)
    from_release = got is not None
    if got is None:
        got = halloy_test_from_source(log)
    binary, icon = got
    if not Path(binary).is_file():
        raise HalloyTestError("halloy_test_failed", e="binary not found")
    halloy_test_write_launcher(binary, icon)
    halloy_test_write_config(files, settings)
    # NO: Woggle før v1.2.0 leser fortsatt halloy-mappen, så den får samme oppsett der.
    # EN: Woggle before v1.2.0 still reads the halloy folder, so it gets the same setup there.
    if from_release and woggle_reads_halloy_folder(halloy_test_latest_tag()):
        halloy_test_write_config(files, settings, woggle_config_dir("halloy"))


def fmt_menu(lang, key):
    return SCRIPTS["menu"][lang][key].replace("{minutes}", str(SCRIPTS["kickban"]["minutes"]))


def practice_result(action, item, lang, nick, chan="#scandinavia", minutes=None):
    short = SCRIPTS["languages"][lang]["short"]
    endings = SCRIPTS["endings"][lang]
    mins = SCRIPTS["kickban"]["minutes"] if minutes is None else minutes

    def fill(s):
        return s.replace("{nick}", nick).replace("{chan}", chan)

    if action in ("warn", "kick", "ban", "ban_wide"):
        r = next(x for x in SCRIPTS["reasons"] if x["id"] == item)
        label = r["label"][lang]
        if action == "warn":
            body = fill(r["warn"][lang])
            if r.get("warn_pm"):
                msg = ("pm", "{} ( {} )".format(body, endings["rules"]))
            else:
                msg = ("say", "{} - {} ( {} )".format(nick, body, endings["rules"]))
            return msg, "/w{}{} {}".format(item, short, nick), [fmt_menu(lang, "warn"), label]
        if action == "kick":
            msg = ("kick", "{} ( {} )".format(fill(r["kick"][lang]), endings["rules"]))
            return msg, "/k{}{} {}".format(item, short, nick), [fmt_menu(lang, "kick"), label]
        wide = action == "ban_wide"
        msg = ("ban", "{} ( {} )".format(fill(r["kick"][lang]), endings["ban"]), wide, mins)
        path = [fmt_menu(lang, "ban")] + ([fmt_menu(lang, "ban_wide")] if wide else []) + [label]
        return msg, "/{}{}{} {}".format("kbh" if wide else "kb", item, short, nick), path
    if action.endswith("_other"):
        base = action[:-6]
        if base == "warn":
            return ("say", "{} - {}".format(nick, item)), None, [fmt_menu(lang, "warn"), fmt_menu(lang, "other")]
        if base == "kick":
            return ("kick", item), None, [fmt_menu(lang, "kick"), fmt_menu(lang, "other")]
        wide = base == "ban_wide"
        path = [fmt_menu(lang, "ban")] + ([fmt_menu(lang, "ban_wide")] if wide else []) + [fmt_menu(lang, "other")]
        return ("ban", item, wide, mins), None, path
    if action == "wrong_kick":
        w = next(x for x in SCRIPTS["wrong_channel"] if x["id"] == item)
        return (("kick", fill(w["kick"])), "/kc{} {}".format(item, nick),
                [fmt_menu(lang, "kick"), fmt_menu(lang, "wrong"), w["label"]])
    if action == "wrong":
        w = next(x for x in SCRIPTS["wrong_channel"] if x["id"] == item)
        return (("say", "{} - {}".format(nick, fill(w["say"]))), "/wc{} {}".format(item, nick),
                [fmt_menu(lang, "warn"), fmt_menu(lang, "wrong"), w["label"]])
    keys = list(SCRIPTS["starters"][lang])
    key = keys[int(item)] if int(item) < len(keys) else keys[0]
    return ("say", "{}, {}".format(nick, fill(SCRIPTS["starters"][lang][key]))), None, [fmt_menu(lang, "chat"), key]


def pick_family(root):
    from tkinter import font as tkfont
    have = {f.lower() for f in tkfont.families(root)}
    for name in ("Verdana", "Calibri", "Arial", "DejaVu Sans", "Segoe UI", "Noto Sans"):
        if name.lower() in have:
            return name
    return "TkDefaultFont"


def pick_mono(root):
    from tkinter import font as tkfont
    have = {f.lower(): f for f in tkfont.families(root)}
    for name in ("Fixedsys Excelsior", "Fixedsys", "Consolas", "Courier New", "DejaVu Sans Mono", "Liberation Mono"):
        for low, real in have.items():
            if low.startswith(name.lower()):
                return (real, 10)
    return ("Courier", 10)


def pick_ui(root):
    from tkinter import font as tkfont
    have = {f.lower(): f for f in tkfont.families(root)}
    for name in ("Tahoma", "MS Sans Serif", "Verdana", "DejaVu Sans", "Arial"):
        if name.lower() in have:
            return (have[name.lower()], 9)
    return ("TkDefaultFont", 9)


class Btn(tk.Label):
    def __init__(self, master, app, text, command, kind="primary", **kw):
        self.app = app
        self.kind = kind
        self.command = command
        self.enabled = True
        super().__init__(master, text=text, padx=18, pady=8, font=app.font(11, kind == "primary"), **kw)
        self.bind("<Button-1>", lambda e: self.enabled and self.command and self.command())
        self.bind("<Enter>", lambda e: self.paint(True))
        self.bind("<Leave>", lambda e: self.paint(False))
        self.paint(False)

    def paint(self, hover):
        p = self.app.p
        if not self.enabled:
            self.configure(bg=p["border"], fg=p["muted"], cursor="arrow")
        elif self.kind == "primary":
            self.configure(bg=p["button_hover"] if hover else p["button"], fg=p["button_text"], cursor="hand2")
        elif self.kind == "link":
            self.configure(bg=self.master["bg"], fg=p["link"], cursor="hand2", padx=0, pady=2,
                           font=self.app.font(10, False, underline=hover))
        else:
            self.configure(bg=p["accent_soft"] if hover else p["surface"], fg=p["text"], cursor="hand2",
                           highlightthickness=1, highlightbackground=p["border"])

    def set_enabled(self, on):
        self.enabled = on
        self.paint(False)


class Card(tk.Frame):
    def __init__(self, master, app, title, desc, selected, command, mark="radio"):
        self.app = app
        self.selected = selected
        self.mark = mark
        p = app.p
        super().__init__(master, bg=p["surface"], highlightthickness=2, cursor="hand2", padx=16, pady=12)
        self.icon = tk.Label(self, font=app.font(14, True), bg=p["surface"])
        self.icon.grid(row=0, column=0, rowspan=2, sticky="n", padx=(0, 12))
        self.title = tk.Label(self, text=title, font=app.font(12, True), bg=p["surface"], fg=p["text"], anchor="w", justify="left")
        self.title.grid(row=0, column=1, sticky="w")
        self.desc = tk.Label(self, text=desc, font=app.font(10), bg=p["surface"], fg=p["muted"], anchor="w", justify="left",
                             wraplength=620)
        self.desc.grid(row=1, column=1, sticky="w")
        self.columnconfigure(1, weight=1)
        for w in (self, self.icon, self.title, self.desc):
            w.bind("<Button-1>", lambda e: command())
        self.paint()

    def paint(self):
        p = self.app.p
        on = self.selected()
        symbol = {"radio": ("●", "○"), "check": ("☑", "☐")}[self.mark][0 if on else 1]
        self.configure(highlightbackground=p["accent"] if on else p["border"], highlightcolor=p["accent"])
        self.icon.configure(text=symbol, fg=p["accent"] if on else p["muted"])


class Wizard(tk.Tk):
    def __init__(self):
        super().__init__()
        guess = system_language()
        self.lang = guess if guess in CONFIG["texts"] else next(iter(CONFIG["texts"]))
        self.mode = "dark" if system_dark() else "light"
        self.p = PALETTES[self.mode]
        self.family = pick_family(self)
        self.mirc_mono = pick_mono(self)
        self.mirc_ui = pick_ui(self)
        self.badge = self.load_image("scoutlink-logo-48.png")
        self.logo = self.load_image("woggle-logo-64.png")
        icons = [i for i in (self.load_image("woggle-logo-256.png"), self.load_image("woggle-logo-128.png"),
                             self.load_image("woggle-logo-48.png")) if i]
        if icons:
            self.iconphoto(True, *icons)
        self.title(APP_NAME)
        self.geometry("1080x760")
        self.minsize(960, 660)
        self.files = {n: resource(n).read_bytes() for n in (MRC, PY) + NEW_FILES}
        self.files_version = CONFIG["version"]
        self.clients = detect_clients()
        self.chosen = {str(c.path): True for c in self.clients}
        self.checks = {}
        self.action = "update" if any(c.installed_version() for c in self.clients) else "install"
        existing = next((c.settings() for c in self.clients if c.installed_version()), {})
        lang = existing.get("lang")
        if lang not in SCRIPTS["languages"]:
            lang = self.lang if self.lang in SCRIPTS["languages"] else SCRIPTS["default_language"]
        self.settings = {"ircop": bool(existing.get("ircop", False)), "lang": lang,
                         "autoreply": bool(existing.get("autoreply", True)),
                         "autoreply_lines": existing.get("autoreply_lines") or [], "nick": ""}
        self.offer = halloy_offer()
        self.install_halloy = False
        self.halloy_done = False
        self.halloy_outcome = None
        self.install_test = False
        self.test_log = []
        self.test_outcome = None
        self.test_failed = False
        self.latest = None
        self.notes = None
        self.images = []
        self.step = "welcome"
        self.return_to = "welcome"
        self.guide_index = None
        self.practice_state = {"lang": lang, "nick": "Ola", "win": "#scandinavia", "hint": None, "seed": None}
        self.run_done = False
        self.run_ok = True
        self.last_log = ""
        self.render()
        threading.Thread(target=self.check_latest, daemon=True).start()
        threading.Thread(target=self.run_checks, daemon=True).start()

    def t(self, key, **kw):
        text = CONFIG["texts"][self.lang].get(key, key)
        return text.format(**kw) if kw else text

    def font(self, size, bold=False, underline=False):
        f = [self.family, size]
        if bold:
            f.append("bold")
        if underline:
            f.append("underline")
        return tuple(f)

    def steps(self):
        if self.action == "uninstall":
            return ["welcome", "client", "install"]
        return ["welcome", "client", "role", "settings", "install", "guide"]

    def render(self):
        for w in self.winfo_children():
            w.destroy()
        p = self.p
        self.configure(bg=p["bg"])
        side = tk.Frame(self, bg=p["side"], width=240)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)
        stripe = tk.Frame(side, bg=p["side"], height=6)
        stripe.pack(fill="x")
        for i, c in enumerate(("yellow", "magenta", "lime", "navy")):
            tk.Frame(stripe, bg=BRAND[c] if c != "navy" else "#4a43a8").place(relx=i / 4, rely=0, relwidth=0.25, relheight=1)
        if self.badge:
            tk.Label(side, image=self.badge, bg=p["side"]).pack(anchor="w", padx=24, pady=(20, 0))
        head = tk.Frame(side, bg=p["side"])
        head.pack(anchor="w", fill="x", padx=24, pady=(18, 0))
        if self.logo:
            tk.Label(head, image=self.logo, bg=p["side"]).pack(side="left")
        names = tk.Frame(head, bg=p["side"])
        names.pack(side="left", padx=(12, 0))
        tk.Label(names, text="Woggle", font=self.font(16, True), bg=p["side"], fg=p["side_text"], anchor="w").pack(anchor="w")
        tk.Label(names, text="Scripts", font=self.font(16), bg=p["side"], fg=p["side_now"], anchor="w").pack(anchor="w")
        tk.Label(side, text="v" + self.files_version, font=self.font(9), bg=p["side"], fg=p["side_muted"]).pack(anchor="w", padx=24, pady=(10, 0))
        steps = self.steps()
        shown = self.return_to if self.step == "practice" else self.step
        current = steps.index(shown) if shown in steps else -1
        box = tk.Frame(side, bg=p["side"])
        box.pack(anchor="w", padx=24, pady=(28, 10), fill="x")
        for i, s in enumerate(steps):
            done = i < current or (self.run_done and s == "install")
            now = i == current
            mark = "✓" if done and not now else ("●" if now else "○")
            tk.Label(box, text="{}  {}".format(mark, self.t("step_" + s)), font=self.font(12, now), bg=p["side"],
                     fg=p["side_now"] if now else (p["side_text"] if done else p["side_muted"]), anchor="w").pack(anchor="w", pady=7)
        bottom = tk.Frame(side, bg=p["side"])
        bottom.pack(side="bottom", anchor="w", padx=24, pady=24, fill="x")
        tk.Label(bottom, text=self.t("ui_language"), font=self.font(9), bg=p["side"], fg=p["side_muted"]).pack(anchor="w")
        row = tk.Frame(bottom, bg=p["side"])
        row.pack(anchor="w", pady=(4, 12))
        for code in CONFIG["texts"]:
            on = code == self.lang
            lbl = tk.Label(row, text=code.upper(), font=self.font(10, on), padx=6, pady=2, cursor="hand2",
                           bg=p["side_text"] if on else p["side"], fg=p["side"] if on else p["side_text"])
            lbl.pack(side="left", padx=(0, 4))
            lbl.bind("<Button-1>", lambda e, c=code: self.set_lang(c))
        dark = tk.Label(bottom, text=("☾  " if self.mode == "light" else "☀  ") + self.t("dark"), font=self.font(10),
                        bg=p["side"], fg=p["side_text"], cursor="hand2")
        dark.pack(anchor="w")
        dark.bind("<Button-1>", lambda e: self.toggle_dark())
        main = tk.Frame(self, bg=p["bg"])
        main.pack(side="left", fill="both", expand=True)
        bar = tk.Frame(main, bg=p["bg"])
        bar.pack(side="bottom", fill="x", padx=40, pady=(0, 26))
        self.body = tk.Frame(main, bg=p["bg"])
        self.body.pack(fill="both", expand=True, padx=40, pady=(32, 12))
        self.back_btn = Btn(bar, self, self.t("back"), self.back, kind="secondary")
        self.back_btn.pack(side="left")
        self.next_btn = Btn(bar, self, self.t("next"), self.next)
        self.next_btn.pack(side="right")
        getattr(self, "page_" + self.step)()

    def set_lang(self, code):
        self.save_inputs()
        self.lang = code
        self.render()

    def toggle_dark(self):
        self.save_inputs()
        self.mode = "dark" if self.mode == "light" else "light"
        self.p = PALETTES[self.mode]
        self.render()

    def save_inputs(self):
        if self.step == "settings":
            self.save_autoreply_text()
            if hasattr(self, "nick_entry_var"):
                self.settings["nick"] = irc_nick(self.nick_entry_var.get().strip())
        if self.step == "practice" and hasattr(self, "nick_var"):
            self.practice_state["nick"] = irc_nick(self.nick_var.get().strip()) or "Ola"

    def go(self, step):
        self.save_inputs()
        self.step = step
        self.render()

    def next(self):
        steps = self.steps()
        if self.step == "client" and not self.selected_clients():
            messagebox.showwarning(APP_NAME, self.t("pick_one"))
            return
        i = steps.index(self.step)
        if i + 1 < len(steps):
            self.go(steps[i + 1])

    def back(self):
        if self.step == "practice":
            self.go(self.return_to)
            return
        steps = self.steps()
        i = steps.index(self.step) if self.step in steps else 0
        if i > 0:
            self.go(steps[i - 1])

    def heading(self, title, sub=None):
        p = self.p
        tk.Label(self.body, text=title, font=self.font(21, True), bg=p["bg"], fg=p["text"], anchor="w").pack(anchor="w")
        tk.Frame(self.body, bg=p["rule"], width=48, height=4).pack(anchor="w", pady=(8, 0 if sub else 16))
        if sub:
            tk.Label(self.body, text=sub, font=self.font(11), bg=p["bg"], fg=p["muted"], wraplength=740, justify="left",
                     anchor="w").pack(anchor="w", pady=(10, 18))

    def label(self, parent, text, size=11, bold=False, color="text", wrap=760, **kw):
        bg = kw.pop("bg", parent["bg"])
        return tk.Label(parent, text=text, font=self.font(size, bold), bg=bg, fg=self.p[color], wraplength=wrap,
                        justify="left", anchor="w", **kw)

    def page_welcome(self):
        p = self.p
        self.heading(self.t("welcome_title"), self.t("welcome_text"))
        status = tk.Frame(self.body, bg=p["surface"], highlightthickness=1, highlightbackground=p["border"], padx=16, pady=8)
        status.pack(fill="x")
        self.label(status, self.t("this_version", v=CONFIG["version"]), bold=True, bg=p["surface"]).pack(anchor="w")
        self.latest_frame = tk.Frame(status, bg=p["surface"])
        self.latest_frame.pack(fill="x")
        self.render_latest()
        self.label(self.body, self.t("what_todo"), 13, True).pack(anchor="w", pady=(14, 6))
        installed = [c for c in self.clients if c.installed_version()]
        options = []
        if installed:
            options.append(("update", self.t("act_update"), self.t("act_update_desc", v=installed[0].installed_version())))
        options.append(("install", self.t("act_install"), self.t("act_install_desc")))
        if installed:
            options.append(("uninstall", self.t("act_uninstall"), self.t("act_uninstall_desc")))
        self.action_cards = []
        for value, title, desc in options:
            c = Card(self.body, self, title, desc, lambda v=value: self.action == v, lambda v=value: self.set_action(v))
            c.configure(pady=5)
            c.pack(fill="x", pady=2)
            self.action_cards.append(c)
        links = tk.Frame(self.body, bg=p["bg"])
        links.pack(anchor="w", fill="x", pady=(12, 0))
        Btn(links, self, "▶  " + self.t("practice"), self.open_practice, kind="secondary").pack(side="left")
        mobile = tk.Frame(links, bg=p["bg"])
        mobile.pack(side="left", padx=18)
        self.label(mobile, self.t("mobile"), 10, color="muted", wrap=480).pack(anchor="w")
        Btn(mobile, self, self.t("open_release"), lambda: webbrowser.open(CONFIG["release_url"]), kind="link").pack(anchor="w")
        self.back_btn.set_enabled(False)

    def set_action(self, value):
        self.action = value
        self.render()

    def render_latest(self):
        if not hasattr(self, "latest_frame") or not self.latest_frame.winfo_exists():
            return
        for w in self.latest_frame.winfo_children():
            w.destroy()
        p = self.p
        f = self.latest_frame
        if self.latest is None:
            self.label(f, self.t("checking"), 10, color="muted", bg=p["surface"]).pack(anchor="w")
        elif self.latest == "error":
            self.label(f, self.t("check_failed"), 10, color="warn", bg=p["surface"]).pack(anchor="w")
        elif version_tuple(self.latest) > version_tuple(self.files_version):
            self.label(f, "★ " + self.t("newer", v=self.latest), 11, True, color="accent", bg=p["surface"]).pack(anchor="w", pady=(4, 0))
            if self.notes:
                self.label(f, self.t("whats_new", v=self.latest), 10, True, bg=p["surface"]).pack(anchor="w", pady=(6, 0))
                notes = tk.Text(f, height=2, wrap="word", relief="flat", font=self.font(10), bg=p["chat"], fg=p["text"],
                                highlightthickness=0, padx=8, pady=6)
                notes.insert("1.0", self.notes)
                notes.configure(state="disabled")
                notes.pack(fill="x", pady=4)
            Btn(f, self, self.t("use_latest", v=self.latest), self.use_latest).pack(anchor="w", pady=(6, 0))
        elif version_tuple(self.files_version) > version_tuple(CONFIG["version"]):
            self.label(f, "✓ " + self.t("using_latest", v=self.files_version), 10, color="ok", bg=p["surface"]).pack(anchor="w")
        else:
            self.label(f, "✓ " + self.t("latest"), 10, color="ok", bg=p["surface"]).pack(anchor="w")

    def check_latest(self):
        try:
            latest = fetch(CONFIG["base_url"] + "/version.txt").decode().strip().lstrip("v")
        except Exception:
            latest = "error"
        notes = None
        if latest != "error" and version_tuple(latest) > version_tuple(CONFIG["version"]):
            try:
                info = json.loads(fetch(CONFIG["api_latest"]).decode("utf-8"))
                notes = re.sub(r"\*\*|__|`", "", (info.get("body") or "").strip())[:2000] or None
            except Exception:
                notes = None
        self.latest, self.notes = latest, notes
        self.after(0, self.render_latest)

    def use_latest(self):
        try:
            files = {MRC: fetch(CONFIG["base_url"] + "/" + MRC), PY: fetch(CONFIG["base_url"] + "/" + PY)}
            for n in NEW_FILES:
                try:
                    files[n] = fetch(CONFIG["base_url"] + "/" + n)
                except Exception:
                    # NO: Eldre releaser har ikke disse filene. Da brukes de som følger med installasjonsprogrammet.
                    # EN: Older releases do not have these files. Then the ones bundled with the installer are used.
                    files[n] = self.files[n]
            self.files = files
            self.files_version = self.latest
            self.render()
        except Exception as e:
            messagebox.showerror(APP_NAME, str(e))

    def run_checks(self):
        results = {}
        for c in list(self.clients):
            try:
                results[str(c.path)] = check_client(c)
            except Exception:
                results[str(c.path)] = []
        self.checks.update(results)
        self.after(0, lambda: self.step == "client" and self.render())

    def visible_clients(self):
        if self.action in ("update", "uninstall"):
            installed = [c for c in self.clients if c.installed_version()]
            return installed or self.clients
        return self.clients

    def selected_clients(self):
        return [c for c in self.visible_clients() if self.chosen.get(str(c.path))]

    def page_client(self):
        p = self.p
        self.heading(self.t("client_title"), self.t("client_text"))
        clients = self.visible_clients()
        if not clients:
            self.label(self.body, self.t("none_found"), color="warn").pack(anchor="w", pady=8)
        self.client_cards = []
        for c in clients:
            key = str(c.path)
            ver = c.installed_version()
            title = c.label + ("   ·   " + self.t("has_version", v=ver) if ver else "")

            def toggle(k=key):
                self.chosen[k] = not self.chosen.get(k, False)
                for card in self.client_cards:
                    card.paint()
            card = Card(self.body, self, title, key, lambda k=key: self.chosen.get(k, False), toggle, mark="check")
            card.pack(fill="x", pady=5)
            self.client_cards.append(card)
            for status, msg, kw, fix in self.checks.get(key, []):
                sym = {"ok": "✓", "warn": "!", "err": "✕"}[status]
                self.label(card, "{}  {}".format(sym, self.t(msg, **kw)), 10, color=status, bg=p["surface"], wrap=640).grid(
                    column=1, sticky="w", pady=(4, 0))
                if fix and fix.startswith("$"):
                    cmd = fix[1:]
                    row = tk.Frame(card, bg=p["surface"])
                    row.grid(column=1, sticky="w", pady=(4, 0))
                    tk.Label(row, text=cmd, font=("Courier", 10), bg=p["chat"], fg=p["text"], padx=8, pady=3).pack(side="left")
                    b = Btn(row, self, self.t("copy"), None, kind="secondary")
                    b.command = lambda c=cmd, btn=b: self.copy(c, btn)
                    b.configure(padx=8, pady=2, font=self.font(9))
                    b.pack(side="left", padx=8)
                elif fix:
                    self.label(card, self.t(fix), 10, color="muted", bg=p["surface"], wrap=640).grid(column=1, sticky="w")
        if self.action == "install" and not any(c.kind == "halloy" for c in self.clients) and not halloy_present():
            self.halloy_offer_card()
        if self.action == "install" and halloy_test_available():
            def toggle_test():
                self.install_test = not self.install_test
                test_card.paint()
            test_card = Card(self.body, self, self.t("halloy_test"), self.t("halloy_test_desc"), lambda: self.install_test,
                             toggle_test, mark="check")
            test_card.pack(fill="x", pady=5)
        Btn(self.body, self, "+  " + self.t("add_folder"), self.add_folder, kind="secondary").pack(anchor="w", pady=14)

    def halloy_offer_card(self):
        p = self.p
        mode = self.offer["mode"]
        desc = self.t({"flatpak": "halloy_install_flatpak", "msi": "halloy_install_msi", "cmd": "halloy_install_cmd",
                       "mac": "halloy_install_mac"}[mode])
        if mode in ("flatpak", "msi"):
            def toggle():
                self.install_halloy = not self.install_halloy
                card.paint()
            card = Card(self.body, self, self.t("halloy_install"), desc, lambda: self.install_halloy, toggle, mark="check")
            card.pack(fill="x", pady=5)
            if mode == "flatpak":
                tk.Label(card, text=self.offer["text"], font=("Courier", 10), bg=p["chat"], fg=p["text"], padx=8, pady=3).grid(
                    column=1, sticky="w", pady=(4, 0))
            return
        box = tk.Frame(self.body, bg=p["surface"], highlightthickness=1, highlightbackground=p["border"], padx=14, pady=10)
        box.pack(fill="x", pady=5)
        self.label(box, self.t("halloy_install"), 12, True, bg=p["surface"]).pack(anchor="w")
        self.label(box, desc, 10, color="muted", bg=p["surface"], wrap=640).pack(anchor="w", pady=(2, 4))
        if mode == "cmd":
            row = tk.Frame(box, bg=p["surface"])
            row.pack(anchor="w")
            tk.Label(row, text=self.offer["text"], font=("Courier", 10), bg=p["chat"], fg=p["text"], padx=8, pady=3).pack(side="left")
            b = Btn(row, self, self.t("copy"), None, kind="secondary")
            b.command = lambda c=self.offer["text"], btn=b: self.copy(c, btn)
            b.configure(padx=8, pady=2, font=self.font(9))
            b.pack(side="left", padx=8)
        else:
            Btn(box, self, self.t("halloy_download"), lambda: webbrowser.open(self.offer["url"]), kind="secondary").pack(anchor="w")

    def copy(self, text, btn):
        self.clipboard_clear()
        self.clipboard_append(text)
        btn.configure(text=self.t("copied"))

    def add_folder(self):
        path = filedialog.askdirectory(title=self.t("add_folder_title"))
        if not path:
            return
        c = client_from_folder(path)
        if c is None:
            messagebox.showwarning(APP_NAME, self.t("not_a_client"))
            return
        self.clients.append(c)
        self.chosen[str(c.path)] = True
        try:
            self.checks[str(c.path)] = check_client(c)
        except Exception:
            pass
        self.render()

    def page_role(self):
        self.heading(self.t("role_title"), self.t("role_text"))
        cards = []

        def pick(v):
            self.settings["ircop"] = v
            for c in cards:
                c.paint()
        for value, key in ((False, "chanop"), (True, "ircop")):
            c = Card(self.body, self, self.t(key), self.t(key + "_desc"), lambda v=value: self.settings["ircop"] == v,
                     lambda v=value: pick(v))
            c.pack(fill="x", pady=6)
            cards.append(c)

    def default_autoreply(self):
        return "\n".join(SCRIPTS["autoreply"]["lines"])

    def save_autoreply_text(self):
        if hasattr(self, "ar_text") and self.ar_text.winfo_exists():
            text = self.ar_text.get("1.0", "end").strip()
            lines = [l.strip() for l in text.splitlines() if l.strip()]
            self.settings["autoreply_lines"] = [] if "\n".join(lines) == self.default_autoreply() else lines

    def page_settings(self):
        p = self.p
        self.heading(self.t("settings_title"), self.t("settings_text"))
        self.label(self.body, self.t("default_lang"), 12, True).pack(anchor="w")
        row = tk.Frame(self.body, bg=p["bg"])
        row.pack(anchor="w", pady=(6, 18))
        lang_cards = []

        def pick(l):
            self.settings["lang"] = l
            for c in lang_cards:
                c.paint()
        for l, info in SCRIPTS["languages"].items():
            c = Card(row, self, info["label"], "", lambda l=l: self.settings["lang"] == l, lambda l=l: pick(l))
            c.desc.grid_remove()
            c.configure(padx=12, pady=8)
            c.pack(side="left", padx=(0, 8))
            lang_cards.append(c)

        def toggle_ar():
            self.settings["autoreply"] = not self.settings["autoreply"]
            ar_card.paint()
            self.ar_text.configure(state="normal" if self.settings["autoreply"] else "disabled")
        ar_card = Card(self.body, self, self.t("autoreply"), self.t("autoreply_desc"), lambda: self.settings["autoreply"],
                       toggle_ar, mark="check")
        ar_card.pack(fill="x")
        self.label(self.body, self.t("autoreply_text"), 10, color="muted").pack(anchor="w", pady=(14, 4))
        self.ar_text = tk.Text(self.body, height=5, wrap="word", font=self.font(10), bg=p["surface"], fg=p["text"],
                               insertbackground=p["text"], relief="flat", highlightthickness=1, highlightbackground=p["border"],
                               padx=10, pady=8)
        self.ar_text.insert("1.0", "\n".join(self.settings["autoreply_lines"]) or self.default_autoreply())
        self.ar_text.pack(fill="x")
        if not self.settings["autoreply"]:
            self.ar_text.configure(state="disabled")

        def reset():
            self.ar_text.configure(state="normal")
            self.ar_text.delete("1.0", "end")
            self.ar_text.insert("1.0", self.default_autoreply())
        Btn(self.body, self, self.t("reset"), reset, kind="link").pack(anchor="w", pady=6)
        if self.install_halloy or self.install_test or any(c.kind == "halloy" for c in self.selected_clients()):
            self.label(self.body, self.t("halloy_nick"), 12, True).pack(anchor="w", pady=(14, 0))
            self.label(self.body, self.t("halloy_nick_desc"), 10, color="muted").pack(anchor="w", pady=(0, 4))
            self.nick_entry_var = tk.StringVar(value=self.settings.get("nick", ""))
            tk.Entry(self.body, textvariable=self.nick_entry_var, width=28, font=self.font(11), bg=p["surface"], fg=p["text"],
                     insertbackground=p["text"], relief="flat", highlightthickness=1, highlightbackground=p["border"]).pack(anchor="w", ipady=4)
        self.next_btn.configure(text=self.t("install"))

    def page_install(self):
        p = self.p
        self.heading(self.t("run_uninstall" if self.action == "uninstall" else "run_install"))
        bar_bg = tk.Frame(self.body, bg=p["border"], height=8)
        bar_bg.pack(fill="x", pady=(0, 14))
        self.bar_fg = tk.Frame(bar_bg, bg=p["button"], height=8)
        self.bar_fg.place(x=0, y=0, relheight=1, relwidth=0)
        self.log = tk.Text(self.body, height=10, wrap="word", font=self.font(10), bg=p["surface"], fg=p["text"], relief="flat",
                           highlightthickness=1, highlightbackground=p["border"], padx=10, pady=8)
        self.log.pack(fill="both", expand=True)
        self.start_row = tk.Frame(self.body, bg=p["bg"])
        self.start_row.pack(anchor="w", pady=10)
        self.back_btn.set_enabled(False)
        self.next_btn.set_enabled(False)
        if self.run_done:
            self.log.insert("end", self.last_log)
            self.bar_fg.place(relwidth=1)
            self.finish_install()
        else:
            self.after(150, self.run_tasks)

    def say(self, text):
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.update_idletasks()

    # NO: Installasjonen av Halloy kan ta lang tid, så den kjører i en egen tråd mens vinduet venter.
    # EN: Installing Halloy can take long, so it runs in its own thread while the window keeps responding.
    def run_tasks(self):
        if self.install_test and self.action == "install" and self.test_outcome is None:
            self.say("…  " + self.t("halloy_test_installing"))
            self.test_log.clear()
            settings = dict(self.settings)

            def work():
                try:
                    install_halloy_test(self.files, settings, self.test_log.append)
                    self.test_outcome = (True, "")
                except HalloyTestError as e:
                    self.test_outcome = (False, self.t(e.key, **e.kw), e.key)
                except Exception as e:
                    self.test_outcome = (False, self.t("halloy_test_failed", e=e), "halloy_test_failed")
            threading.Thread(target=work, daemon=True).start()
            self.after(500, self.poll_test)
            return
        self.run_halloy()

    def poll_test(self):
        while self.test_log:
            self.say("   " + self.test_log.pop(0))
        if self.test_outcome is None:
            self.after(500, self.poll_test)
            return
        if self.test_outcome[0]:
            self.say("✓  " + self.t("halloy_test_installed"))
        else:
            self.say("✕  " + self.test_outcome[1])
            self.test_failed = self.test_outcome[2] not in ("halloy_test_noaccess", "halloy_test_nogh_win")
        self.run_halloy()

    def run_halloy(self):
        if self.install_halloy and self.action == "install" and not self.halloy_done:
            self.say("…  " + self.t("halloy_installing"))
            self.halloy_outcome = None

            def work():
                try:
                    install_halloy(self.offer)
                    self.halloy_outcome = (True, "")
                except Exception as e:
                    self.halloy_outcome = (False, str(e))
            threading.Thread(target=work, daemon=True).start()
            self.after(300, self.poll_halloy)
            return
        self.run_clients()

    def poll_halloy(self):
        if self.halloy_outcome is None:
            self.after(300, self.poll_halloy)
            return
        ok, err = self.halloy_outcome
        self.halloy_done = True
        self.halloy_failed = not ok
        if ok:
            self.say("✓  " + self.t("halloy_installed"))
            c = halloy_client_after_install(self.offer)
            if c and not any(str(x.path) == str(c.path) for x in self.clients):
                self.clients.append(c)
            if c:
                self.chosen[str(c.path)] = True
        else:
            self.say("✕  " + self.t("halloy_install_failed", e=err))
        self.run_clients()

    def run_clients(self):
        uninstalling = self.action == "uninstall"
        chosen = self.selected_clients()
        self.run_ok = not getattr(self, "halloy_failed", False) and not self.test_failed
        for i, c in enumerate(chosen, 1):
            skip = False
            while c.kind == "mirc" and mirc_running():
                if not messagebox.askretrycancel(APP_NAME, self.t("mirc_running")):
                    self.say("!  " + self.t("skipped", c=c.label))
                    self.run_ok = False
                    skip = True
                    break
            if not skip:
                try:
                    if uninstalling:
                        uninstall(c)
                        self.say("✓  " + self.t("removed_from", c=c.label))
                    else:
                        notes = install(c, self.files, self.settings) or []
                        self.say("✓  {}  (v{})".format(self.t("installed_in", c=c.label), self.files_version))
                        for key, kw in notes:
                            self.say("✓  " + self.t(key, **kw))
                except OSError as e:
                    self.run_ok = False
                    self.say("✕  " + self.t("error_in", c=c.label, e=e))
            self.bar_fg.place(relwidth=i / max(1, len(chosen)))
        if uninstalling:
            self.say("\n" + self.t("done_uninstall"))
        else:
            self.say("\n" + self.t("done_install" if self.run_ok else "failed"))
        self.run_done = True
        self.last_log = self.log.get("1.0", "end").rstrip("\n")
        self.render()

    def finish_install(self):
        if self.action == "uninstall":
            self.next_btn.configure(text=self.t("close"))
            self.next_btn.command = self.destroy
        else:
            for c in self.selected_clients():
                cmd = start_command(c)
                if cmd:
                    Btn(self.start_row, self, "▶  " + self.t("start_client", c=c.label),
                        lambda cmd=cmd: self.start_client(cmd), kind="secondary").pack(side="left", padx=(0, 8))
            self.next_btn.configure(text=self.t("show_guide"))
            self.next_btn.command = lambda: self.go("guide")
        self.next_btn.set_enabled(True)

    def start_client(self, cmd):
        try:
            subprocess.Popen(cmd, cwd=str(Path(cmd[-1]).parent) if cmd[-1].lower().endswith(".exe") else None)
        except OSError as e:
            messagebox.showerror(APP_NAME, str(e))

    def load_image(self, name):
        try:
            return tk.PhotoImage(master=self, file=str(resource(name)))
        except (tk.TclError, FileNotFoundError):
            return None

    def scaled_image(self, name, width):
        try:
            img = tk.PhotoImage(file=str(resource(name)))
        except (tk.TclError, FileNotFoundError):
            return None
        best = (1, max(1, -(-img.width() // width)))
        for s in range(1, 6):
            for z in range(1, s + 1):
                w = img.width() * z / s
                if w <= width and w > img.width() * best[0] / best[1]:
                    best = (z, s)
        z, s = best
        if z > 1:
            img = img.zoom(z)
        if s > 1:
            img = img.subsample(s)
        self.images.append(img)
        return img

    def page_guide(self):
        p = self.p
        self.images = []
        tasks = CONFIG["guide"]
        if self.guide_index is None:
            self.heading(self.t("guide_title"), self.t("guide_pick"))
            grid = tk.Frame(self.body, bg=p["bg"])
            grid.pack(fill="x")
            for i, task in enumerate(tasks):
                c = Card(grid, self, task["title"][self.lang], task["steps"][self.lang][0], lambda: False,
                         lambda i=i: self.open_task(i))
                c.icon.configure(text=str(i + 1), fg=p["accent"])
                c.desc.configure(wraplength=300)
                c.configure(pady=8)
                c.grid(row=i // 2, column=i % 2, sticky="nsew", padx=(0, 10), pady=4)
            grid.columnconfigure(0, weight=1, uniform="g")
            grid.columnconfigure(1, weight=1, uniform="g")
            links = tk.Frame(self.body, bg=p["bg"])
            links.pack(anchor="w", pady=12)
            Btn(links, self, "▶  " + self.t("practice"), self.open_practice, kind="secondary").pack(side="left")
            Btn(links, self, self.t("open_online"), lambda: webbrowser.open(CONFIG["guide_url"].format(lang=self.lang)),
                kind="link").pack(side="left", padx=16)
            self.back_btn.set_enabled(not self.run_done)
            self.next_btn.configure(text=self.t("finish"))
            self.next_btn.command = self.destroy
            return
        task = tasks[self.guide_index]
        self.heading("{}  ·  {} / {}".format(task["title"][self.lang], self.guide_index + 1, len(tasks)))
        steps = tk.Frame(self.body, bg=p["bg"])
        steps.pack(fill="x", pady=(14, 12))
        count = len(task["steps"][self.lang])
        for i, s in enumerate(task["steps"][self.lang], 1):
            box = tk.Frame(steps, bg=p["surface"], highlightthickness=1, highlightbackground=p["border"], padx=10, pady=8)
            box.grid(row=0, column=i - 1, sticky="nsew", padx=(0, 8))
            steps.columnconfigure(i - 1, weight=1, uniform="s")
            tk.Label(box, text=str(i), font=self.font(12, True), bg=p["badge"], fg=p["badge_text"], width=2).pack(side="left", anchor="n")
            self.label(box, s, 10, wrap=int(760 / max(1, count)) - 90, bg=p["surface"]).pack(side="left", padx=8, anchor="n")
        img = task["image"]
        if not img:
            text = (task.get("placeholder") or {}).get(self.lang, "")
            tk.Label(self.body, text=text, font=self.font(11), bg=p["surface"], fg=p["muted"], width=70, height=8,
                     highlightthickness=1, highlightbackground=p["border"]).pack(anchor="w")
            self.back_btn.set_enabled(True)
            self.back_btn.command = lambda: self.open_task(None)
            return
        if isinstance(img, dict):
            # NO: Bildet viser menyen på språket scriptet bruker, ellers språket i installasjonsprogrammet.
            # EN: The picture shows the menu in the script's language, otherwise the installer's language.
            img = img.get(self.settings["lang"]) or img.get(self.lang) or next(iter(img.values()))
        img = self.scaled_image(img, 760)
        if img:
            tk.Label(self.body, image=img, bg=p["bg"]).pack(anchor="w")
        self.back_btn.set_enabled(True)
        self.back_btn.command = lambda: self.open_task(None)
        last = self.guide_index == len(tasks) - 1
        self.next_btn.configure(text=self.t("next"))
        self.next_btn.command = (lambda: self.open_task(None)) if last else (lambda: self.open_task(self.guide_index + 1))

    def open_task(self, i):
        self.guide_index = i
        self.render()

    def open_practice(self):
        self.save_inputs()
        self.return_to = self.step
        self.step = "practice"
        self.render()

    # NO: Øvelsesvinduet etterligner mIRC 7: gråt Windows-vindu, bytteliste, hvitt chatfelt og nicklist.
    # EN: The practice window imitates mIRC 7: grey Windows chrome, switchbar, white chat area and nicklist.
    def page_practice(self):
        p = self.p
        st = self.practice_state
        lang = st["lang"]
        self.practice_reseed()
        self.heading(self.t("practice_title"), self.t("practice_text"))
        top = tk.Frame(self.body, bg=p["bg"])
        top.pack(fill="x", pady=(0, 12))
        self.label(top, self.t("nick"), 10, True).pack(side="left")
        self.nick_var = tk.StringVar(value=st["nick"])
        entry = tk.Entry(top, textvariable=self.nick_var, font=self.font(11), width=14, bg=p["surface"], fg=p["text"],
                         insertbackground=p["text"], relief="flat", highlightthickness=1, highlightbackground=p["border"],
                         highlightcolor=p["accent"])
        entry.pack(side="left", padx=(8, 24), ipady=4)
        entry.bind("<Return>", lambda e: self.practice_set())
        self.label(top, self.t("language"), 10, True).pack(side="left")
        for l, info in SCRIPTS["languages"].items():
            on = l == lang
            b = tk.Label(top, text=info["label"], font=self.font(10, on), padx=10, pady=4, cursor="hand2",
                         bg=p["accent"] if on else p["surface"], fg=p["accent_text"] if on else p["text"])
            b.pack(side="left", padx=(8, 0))
            b.bind("<Button-1>", lambda e, l=l: self.practice_set(lang=l))
        tk.Label(top, text=self.t("practice_badge"), font=self.font(9, True), padx=10, pady=4, bg=p["pink"],
                 fg=p["pink_text"]).pack(side="right")

        face = MIRC["face"]
        ui = self.mirc_ui
        mono = self.mirc_mono
        win = st["win"]
        frame = tk.Frame(self.body, bg=face, bd=2, relief="raised")
        frame.pack(fill="x")
        title = tk.Canvas(frame, height=22, highlightthickness=0, bd=0, bg=MIRC["title1"])
        title.pack(fill="x", padx=2, pady=(2, 0))
        title.bind("<Configure>", lambda e: self.mirc_draw_title(title, win))
        menubar = tk.Frame(frame, bg=face)
        menubar.pack(fill="x", padx=2)
        for name in ("File", "View", "Favorites", "Tools", "Commands", "Scripts", "Window", "Help"):
            tk.Label(menubar, text=name, font=ui, bg=face, fg="#000000", padx=7, pady=1).pack(side="left")
        tk.Frame(frame, bg=face, bd=1, relief="sunken", height=2).pack(fill="x", padx=2)
        switch = tk.Frame(frame, bg=face)
        switch.pack(fill="x", padx=3, pady=(3, 2))
        for name in PRACTICE_WINDOWS:
            on = name == win
            b = tk.Label(switch, text=name, font=ui, bg=face, fg="#000000", padx=10, pady=2, bd=2,
                         relief="sunken" if on else "raised", cursor="arrow")
            b.pack(side="left", padx=(0, 2))
            b.bind("<Button-1>", lambda e, n=name: self.practice_switch(n))
        mid = tk.Frame(frame, bg=face)
        mid.pack(fill="x", padx=3, pady=(0, 2))
        if win != "Status":
            tk.Label(mid, text=" " + PRACTICE_TOPIC.get(win, ""), font=mono, bg="#ffffff", fg="#000000", anchor="w", bd=2,
                     relief="sunken").pack(fill="x", pady=(0, 2))
        row = tk.Frame(mid, bg=face)
        row.pack(fill="x")
        scroll = tk.Scrollbar(row, orient="vertical")
        scroll.pack(side="right", fill="y")
        self.chat = tk.Text(row, height=13, width=40, wrap="word", font=mono, bg="#ffffff", fg="#000000", bd=2, relief="sunken",
                            highlightthickness=0, padx=3, pady=2, cursor="arrow", yscrollcommand=scroll.set,
                            selectbackground=MIRC["title1"], selectforeground="#ffffff", insertwidth=0)
        scroll.configure(command=self.chat.yview)
        self.chat.pack(side="left", fill="both", expand=True)
        for tag, colour in (("own", "#000000"), ("text", "#000000"), ("join", MIRC["join"]), ("kick", MIRC["kick"]),
                            ("mode", MIRC["kick"]), ("action", MIRC["action"]), ("info", MIRC["info"]), ("sent", MIRC["info"])):
            self.chat.tag_configure(tag, foreground=colour)
        for ts, tag, text in self.practice_logs[win]:
            self.chat.insert("end", "[{}] {}\n".format(ts, text), tag)
        self.chat.configure(state="disabled")
        self.chat.see("end")
        self.nicklist = None
        if win != "Status":
            self.nicklist = tk.Listbox(row, width=16, font=mono, bg="#ffffff", fg="#000000", bd=2, relief="sunken",
                                       highlightthickness=0, activestyle="none", exportselection=False,
                                       selectbackground=MIRC["title1"], selectforeground="#ffffff", cursor="arrow")
            self.nicklist.pack(side="left", fill="y", padx=(2, 0))
            for n in self.practice_nicks(win):
                self.nicklist.insert("end", n)
            for seq in ("<Button-3>", "<Button-2>", "<Control-Button-1>"):
                self.nicklist.bind(seq, self.practice_popup)
        self.edit_var = tk.StringVar()
        edit = tk.Entry(mid, textvariable=self.edit_var, font=mono, bg="#ffffff", fg="#000000", bd=2, relief="sunken",
                        insertbackground="#000000", highlightthickness=0)
        edit.pack(fill="x", pady=(2, 0), ipady=2)
        edit.bind("<Return>", self.practice_enter)
        hint = tk.Frame(self.body, bg=p["bg"])
        hint.pack(fill="x", pady=(12, 0))
        self.hint_path = self.label(hint, "", 10, color="muted", wrap=740)
        self.hint_path.pack(anchor="w")
        self.hint_cmd = self.label(hint, "", 10, True, color="accent", wrap=740)
        self.hint_cmd.pack(anchor="w", pady=(3, 0))
        self.practice_show_hint()
        self.back_btn.set_enabled(True)
        self.next_btn.pack_forget()

    def mirc_draw_title(self, canvas, win):
        canvas.delete("all")
        w = max(canvas.winfo_width(), 200)
        a = [int(MIRC["title1"][i:i + 2], 16) for i in (1, 3, 5)]
        b = [int(MIRC["title2"][i:i + 2], 16) for i in (1, 3, 5)]
        for x in range(0, w, 2):
            t = x / w
            canvas.create_rectangle(x, 0, x + 2, 22, outline="", fill="#{:02x}{:02x}{:02x}".format(*[int(a[i] + (b[i] - a[i]) * t) for i in range(3)]))
        canvas.create_oval(4, 4, 18, 18, fill="#ffd400", outline="#000000")
        canvas.create_text(11, 9, text="‿", fill="#000000", font=("Verdana", 6, "bold"))
        if win == "Status":
            text = "mIRC - [Status: {} on ScoutLink]".format(PRACTICE_ME)
        else:
            text = "mIRC - [{} (+nt)]".format(win)
        canvas.create_text(26, 11, text=text, anchor="w", fill="#ffffff", font=(self.mirc_ui[0], 9, "bold"))
        for i, glyph in enumerate(("_", "□", "×")):
            x1 = w - 3 - (3 - i) * 18 - (4 if i == 2 else 0)
            canvas.create_rectangle(x1, 3, x1 + 16, 19, fill=MIRC["face"], outline="#ffffff")
            canvas.create_rectangle(x1 + 1, 4, x1 + 16, 19, fill="", outline="#404040")
            canvas.create_text(x1 + 8, 11, text=glyph, fill="#000000", font=(self.mirc_ui[0], 8, "bold"))

    def practice_nicks(self, win):
        nick = self.practice_state["nick"]
        ops = {"Nora", PRACTICE_ME}
        voices = {"Sven"}
        names = {"Nora", PRACTICE_ME, "Sven", "Kari", nick}
        if win == "#norge":
            names.discard("Kari")
            names.discard(nick)
        names.add(PRACTICE_ME)
        out = []
        for group, mark in ((ops, "@"), (voices, "+"), (None, "")):
            members = [n for n in names if (n in group if group else n not in ops and n not in voices)]
            out += [mark + n for n in sorted(members, key=str.lower)]
        return out

    def practice_reseed(self):
        st = self.practice_state
        key = (st["nick"], st["lang"])
        if st.get("seed") == key and hasattr(self, "practice_logs"):
            return
        st["seed"] = key
        st["hint"] = None
        tx = CONFIG["texts"][st["lang"]]
        now = datetime.datetime.now()

        def at(minutes):
            return (now - datetime.timedelta(minutes=minutes)).strftime("%H:%M")

        me, nick = PRACTICE_ME, st["nick"]
        self.practice_logs = {
            "Status": [(at(14), "info", "* Connecting to chat.scoutlink.net (6697)"), (at(14), "info", "* Connected OK"),
                       (at(14), "info", "* Looking up your hostname..."), (at(13), "text", "-NickServ- You are now identified"),
                       (at(13), "join", "* Joins: #scandinavia, #norge")],
            "#scandinavia": [(at(12), "info", "* Now talking in #scandinavia"),
                             (at(10), "join", "* Kari (~kari@host) has joined #scandinavia"),
                             (at(9), "text", "<Kari> " + tx["practice_line1"]),
                             (at(8), "text", "<@Nora> " + tx["practice_line2"]),
                             (at(6), "action", "* Sven " + tx["practice_action"]),
                             (at(3), "join", "* {} (~ident@host) has joined #scandinavia".format(nick)),
                             (at(2), "text", "<{}> {}".format(nick, tx["practice_line3"]))],
            "#norge": [(at(12), "info", "* Now talking in #norge"), (at(7), "text", "<Nora> " + tx["practice_line1"]),
                       (at(5), "text", "<@{}> {}".format(me, tx["practice_line2"]))],
        }

    def practice_switch(self, name):
        self.practice_state["win"] = name
        self.render()

    def practice_emit(self, tag, text):
        win = self.practice_state["win"]
        ts = datetime.datetime.now().strftime("%H:%M")
        self.practice_logs[win].append((ts, tag, text))
        if getattr(self, "chat", None) is not None and self.chat.winfo_exists():
            self.chat.configure(state="normal")
            self.chat.insert("end", "[{}] {}\n".format(ts, text), tag)
            self.chat.configure(state="disabled")
            self.chat.see("end")

    def practice_show_hint(self):
        hint = self.practice_state.get("hint")
        if not hint:
            self.hint_path.configure(text=self.t("practice_idle"))
            self.hint_cmd.configure(text="")
            return
        path, cmd = hint
        self.hint_path.configure(text="{}:  {}".format(self.t("menu_path"), path) if path else self.t("practice_unknown"))
        self.hint_cmd.configure(text="{}:  {}".format(self.t("command"), cmd) if cmd else "")

    def practice_do(self, action, item, nick, minutes=None, tier=None, command=None):
        st = self.practice_state
        lang = st["lang"]
        chan = st["win"]
        msg, cmd, path = practice_result(action, item, lang, nick, chan, minutes)
        if tier:
            path = [fmt_menu(lang, "ban_for")] + tier + path[1:]
            cmd = command
        kind = msg[0]
        if kind == "say":
            self.practice_emit("own", "<@{}> {}".format(PRACTICE_ME, msg[1]))
        elif kind == "pm":
            self.practice_emit("sent", "-> *{}* {}".format(nick, msg[1]))
        else:
            if kind == "ban":
                mask = "*!*@host" if msg[2] else "*!ident@host"
                self.practice_emit("mode", "* {} sets mode: +b {}".format(PRACTICE_ME, mask))
            self.practice_emit("sent", "-> *ChanServ* KICK {} {} {}".format(chan, nick, msg[1]))
            self.practice_emit("kick", "* {} was kicked by ChanServ ({})".format(nick, msg[1]))
        st["hint"] = (" › ".join([fmt_menu(lang, "root")] + path), cmd)
        self.practice_show_hint()

    def practice_chanserv(self, verb, nick):
        chan = self.practice_state["win"]
        mode = {"OP": "+o", "DEOP": "-o", "VOICE": "+v", "DEVOICE": "-v"}[verb]
        self.practice_emit("sent", "-> *ChanServ* {} {} {}".format(verb, chan, nick))
        self.practice_emit("mode", "* ChanServ sets mode: {} {}".format(mode, nick))
        lang = self.practice_state["lang"]
        self.practice_state["hint"] = (" › ".join([fmt_menu(lang, "root"), fmt_menu(lang, "chanserv"), verb.capitalize()]),
                                       "/msg ChanServ {} {} {}".format(verb, chan, nick))
        self.practice_show_hint()

    def practice_ban_timed(self, tier_key, minutes, rid, nick):
        lang = self.practice_state["lang"]
        short = "perm" if minutes == 0 else minutes
        tier = [fmt_menu(lang, tier_key)]
        self.practice_do("ban", rid, nick, minutes=minutes, tier=tier, command="/slban {} {} {}".format(nick, short, rid))

    def practice_ban_custom(self, rid, nick):
        minutes = simpledialog.askinteger(APP_NAME, fmt_menu(self.practice_state["lang"], "ban_min_prompt"), parent=self, minvalue=1)
        if minutes:
            self.practice_ban_timed("ban_custom", minutes, rid, nick)

    def practice_own(self, action, nick):
        reason = simpledialog.askstring(APP_NAME, fmt_menu(self.practice_state["lang"], "other_prompt"), parent=self)
        if reason and reason.strip():
            self.practice_do(action, reason.strip(), nick)

    # NO: Samme oppbygging som "menu nicklist" i scoutlink.mrc: Advar, Kast ut, Ban, Ban i tid, Start en prat, ChanServ.
    # EN: Same structure as "menu nicklist" in scoutlink.mrc: Warn, Kick, Ban, Ban for a time, Start a chat, ChanServ.
    def practice_build_menu(self, nick):
        lang = self.practice_state["lang"]
        style = dict(tearoff=0, bg=MIRC["face"], fg="#000000", activebackground=MIRC["title1"], activeforeground="#ffffff",
                     font=self.mirc_ui, bd=2, relief="raised", activeborderwidth=0)

        def sub(menu, label):
            m = tk.Menu(menu, **style)
            menu.add_cascade(label=label, menu=m)
            return m

        def reasons(menu, fn):
            for r in SCRIPTS["reasons"]:
                menu.add_command(label=r["label"][lang], command=lambda r=r: fn(r["id"]))

        def own(menu, action):
            menu.add_command(label=fmt_menu(lang, "other"), command=lambda: self.practice_own(action, nick))

        def wrong(menu, action):
            m = sub(menu, fmt_menu(lang, "wrong"))
            for w in SCRIPTS["wrong_channel"]:
                m.add_command(label=w["label"], command=lambda w=w: self.practice_do(action, w["id"], nick))

        top = tk.Menu(self, **style)
        root = sub(top, fmt_menu(lang, "root"))
        warn = sub(root, fmt_menu(lang, "warn"))
        reasons(warn, lambda i: self.practice_do("warn", i, nick))
        wrong(warn, "wrong")
        warn.add_separator()
        own(warn, "warn_other")
        kick = sub(root, fmt_menu(lang, "kick"))
        reasons(kick, lambda i: self.practice_do("kick", i, nick))
        wrong(kick, "wrong_kick")
        kick.add_separator()
        own(kick, "kick_other")
        ban = sub(root, fmt_menu(lang, "ban"))
        reasons(ban, lambda i: self.practice_do("ban", i, nick))
        ban.add_separator()
        own(ban, "ban_other")
        wide = sub(ban, fmt_menu(lang, "ban_wide"))
        reasons(wide, lambda i: self.practice_do("ban_wide", i, nick))
        wide.add_separator()
        own(wide, "ban_wide_other")
        timed = sub(root, fmt_menu(lang, "ban_for"))
        for key, minutes in (("ban_five", 5), ("ban_thirty", 30), ("ban_hour", 60), ("ban_day", 1440)):
            reasons(sub(timed, fmt_menu(lang, key)), lambda i, k=key, m=minutes: self.practice_ban_timed(k, m, i, nick))
        reasons(sub(timed, fmt_menu(lang, "ban_custom")), lambda i: self.practice_ban_custom(i, nick))
        reasons(sub(timed, fmt_menu(lang, "ban_perm")), lambda i: self.practice_ban_timed("ban_perm", 0, i, nick))
        chat = sub(root, fmt_menu(lang, "chat"))
        for i, key in enumerate(SCRIPTS["starters"][lang]):
            chat.add_command(label=key, command=lambda i=i: self.practice_do("chat", str(i), nick))
        root.add_separator()
        cs = sub(root, fmt_menu(lang, "chanserv"))
        for verb in ("Op", "Deop", "Voice", "Devoice"):
            cs.add_command(label=verb, command=lambda v=verb: self.practice_chanserv(v.upper(), nick))
        return top

    def practice_popup(self, event):
        lb = self.nicklist
        i = lb.nearest(event.y)
        if i < 0 or i >= lb.size():
            return
        lb.selection_clear(0, "end")
        lb.selection_set(i)
        nick = lb.get(i).lstrip("@+")
        menu = self.practice_build_menu(nick)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def practice_enter(self, event=None):
        st = self.practice_state
        text = self.edit_var.get().strip()
        self.edit_var.set("")
        parts = text.split()
        target = st["nick"]
        if parts and parts[0].lower() == "/slban" and len(parts) >= 3:
            rid = parts[3] if len(parts) > 3 and parts[3] in [r["id"] for r in SCRIPTS["reasons"]] else SCRIPTS["reasons"][0]["id"]
            if parts[2] == "perm" or parts[2].isdigit():
                self.practice_ban_timed("ban_perm" if parts[2] == "perm" else "ban_custom", 0 if parts[2] == "perm" else int(parts[2]),
                                        rid, parts[1])
                return
        elif parts:
            short = SCRIPTS["languages"][st["lang"]]["short"]
            known = {}
            for r in SCRIPTS["reasons"]:
                for verb, action in (("w", "warn"), ("k", "kick"), ("kb", "ban"), ("kbh", "ban_wide")):
                    known["/{}{}{}".format(verb, r["id"], short)] = (action, r["id"])
            for w in SCRIPTS["wrong_channel"]:
                known["/wc" + w["id"]] = ("wrong", w["id"])
                known["/kc" + w["id"]] = ("wrong_kick", w["id"])
            hit = known.get(parts[0].lower())
            if hit:
                self.practice_do(hit[0], hit[1], parts[1] if len(parts) > 1 else target)
                return
        st["hint"] = (None, None)
        self.practice_show_hint()

    def practice_set(self, **kw):
        self.practice_state["nick"] = irc_nick(self.nick_var.get().strip()) or "Ola"
        self.practice_state.update(kw)
        self.render()

    # NO: Skjult valg for skjermbilder: --screenshot-step <navn> åpner et gitt steg (kjør bare under Xvfb).
    # EN: Hidden option for screenshots: --screenshot-step <name> opens a given step (only run it under Xvfb).
    def shot_step(self, name):
        if name.startswith("practice"):
            self.open_practice()
            if name == "practice-result":
                self.update_idletasks()
                self.practice_do("warn", SCRIPTS["reasons"][0]["id"], self.practice_state["nick"])
                self.practice_do("kick", SCRIPTS["reasons"][1]["id"], self.practice_state["nick"])
            elif name == "practice-menu":
                self.update()
                lb = self.nicklist
                idx = [lb.get(i).lstrip("@+") for i in range(lb.size())].index(self.practice_state["nick"])
                lb.selection_set(idx)
                x, y, w, h = lb.bbox(idx)
                menu = self.practice_build_menu(self.practice_state["nick"])
                menu.post(lb.winfo_rootx() + w // 2, lb.winfo_rooty() + y + h)
                self.update()
                menu.tk.call(menu._w, "postcascade", 0)
                self.update()
                root_menu = menu.nametowidget(menu.entrycget(0, "menu"))
                root_menu.tk.call(root_menu._w, "postcascade", 1)
                self.update()
                kick_menu = root_menu.nametowidget(root_menu.entrycget(1, "menu"))
                kick_menu.tk.call(kick_menu._w, "postcascade", kick_menu.index("end") - 2)
        elif name in self.steps():
            self.go(name)


def main():
    if os.name == "nt":
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--screenshot-step")
    parser.add_argument("--mode", choices=("light", "dark"))
    parser.add_argument("--lang")
    args, _ = parser.parse_known_args()
    app = Wizard()
    if args.mode and args.mode != app.mode:
        app.toggle_dark()
    if args.lang in CONFIG["texts"]:
        app.set_lang(args.lang)
    if args.screenshot_step:
        app.after(500, lambda: app.shot_step(args.screenshot_step))
    app.mainloop()


if __name__ == "__main__":
    main()
