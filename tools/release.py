# NO: Avgjør om en push til main skal bli en release, og skriver release-notater.
# SV: Avgör om en push till main ska bli en release, och skriver release-anteckningar.
# DA: Afgør om et push til main skal blive en release, og skriver release-noter.
# EN: Decides whether a push to main should become a release, and writes release notes.
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / "installer.yml"
BOT_SUBJECTS = ("Rebuild generated files", "Release v")


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def version_tuple(v):
    return tuple(int(x) for x in v.split("."))


def plan():
    inst = yaml.safe_load(INSTALLER.read_text(encoding="utf-8"))
    version = str(inst["version"])
    release_cfg = inst.get("release", {})
    watch = release_cfg.get("watch", [])
    tags = [t for t in git("tag", "-l", "v*").split() if re.fullmatch(r"v\d+\.\d+\.\d+", t)]
    if f"v{version}" not in tags:
        newest = max((version_tuple(t[1:]) for t in tags), default=(0, 0, 0))
        if version_tuple(version) <= newest:
            print(f"error: installer.yml version {version} is not newer than v{'.'.join(map(str, newest))}", file=sys.stderr)
            sys.exit(1)
        print("release=true")
        print(f"version={version}")
        return
    newest = max(tags, key=lambda t: version_tuple(t[1:]))
    changed = git("diff", "--name-only", newest, "HEAD", "--", *watch)
    if not changed or not release_cfg.get("auto", False):
        print("release=false")
        print(f"version={version}")
        return
    # NO: Øk fra nyeste tag, så en gammel versjon i installer.yml aldri gjenbruker en gammel tag
    # SV: Höj från senaste taggen, så att en gammal version i installer.yml aldrig återanvänder en gammal tagg
    # DA: Hæv fra nyeste tag, så en gammel version i installer.yml aldrig genbruger et gammelt tag
    # EN: Bump from the newest tag, so a stale version in installer.yml never reuses an old tag
    major, minor, patch = max(version_tuple(version), version_tuple(newest[1:]))
    new = f"{major}.{minor}.{patch + 1}"
    text = INSTALLER.read_text(encoding="utf-8")
    text = re.sub(r"^version:\s*\S+", f"version: {new}", text, count=1, flags=re.M)
    INSTALLER.write_text(text, encoding="utf-8")
    print("release=true")
    print(f"version={new}")


def notes(tag):
    inst = yaml.safe_load(INSTALLER.read_text(encoding="utf-8"))
    repo = inst["repository"]
    tags = [t for t in git("tag", "-l", "v*", "--sort=-v:refname").split() if t != tag]
    rng = f"{tags[0]}..HEAD" if tags else "HEAD"
    subjects = [s for s in git("log", "--no-merges", "--pretty=%s", rng).splitlines() if not s.startswith(BOT_SUBJECTS)]
    base = f"https://github.com/{repo}/releases/latest/download"
    stage = (inst.get("release") or {}).get("stage")
    out = []
    if stage:
        out += [f"> **{stage}**: tidlig versjon for testing / early version for testing", ""]
    out += ["## Endringer", ""]
    out += [f"- {s}" for s in subjects] or ["- Vedlikehold"]
    line_file = ROOT / "dist" / "mirc-install.txt"
    if line_file.exists():
        out += ["", "## mIRC uten program / mIRC without a program", "",
                "Lim inn i mIRC og trykk Enter. Ingen .exe, ingen advarsel fra Windows.",
                "Paste into mIRC and press Enter. No .exe, no Windows warning.", "",
                "```", line_file.read_text(encoding="utf-8").strip(), "```"]
    out += ["", "## Last ned", "",
            f"- Windows: [{inst['installer']['exe_name']}-Windows.exe]({base}/{inst['installer']['exe_name']}-Windows.exe)",
            f"- Linux: [{inst['installer']['exe_name']}-Linux]({base}/{inst['installer']['exe_name']}-Linux)",
            f"- Mobil (HexDroid): [scoutlink.hex]({base}/scoutlink.hex)",
            f"- WeeChat: [scoutlink-weechat.py]({base}/scoutlink-weechat.py) · irssi: [scoutlink.pl]({base}/scoutlink.pl)"
            f" · Halloy: [scoutlink-halloy.toml]({base}/scoutlink-halloy.toml)",
            "", f"[Rask installasjon / Quick install](https://github.com/{repo}/blob/main/docs/install/no.md)"
            f" · [Guide](https://github.com/{repo}/blob/main/docs/GUIDE.md)", ""]
    print("\n".join(out))


def title(tag):
    inst = yaml.safe_load(INSTALLER.read_text(encoding="utf-8"))
    stage = (inst.get("release") or {}).get("stage")
    print(f"{tag} ({stage})" if stage else tag)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "plan":
        plan()
    elif len(sys.argv) >= 3 and sys.argv[1] == "notes":
        notes(sys.argv[2])
    elif len(sys.argv) >= 3 and sys.argv[1] == "title":
        title(sys.argv[2])
    else:
        print("usage: release.py plan | notes vX.Y.Z | title vX.Y.Z", file=sys.stderr)
        sys.exit(2)
