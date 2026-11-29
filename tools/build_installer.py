import os
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def main():
    inst = yaml.safe_load((ROOT / "installer.yml").read_text(encoding="utf-8"))
    name = "{}-{}".format(inst["installer"]["exe_name"], "Windows" if os.name == "nt" else "Linux")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build.py")], check=True)
    data = [ROOT / "dist" / "installer-config.json", ROOT / "dist" / "mirc" / "scoutlink.mrc", ROOT / "dist" / "hexchat" / "scoutlink.py",
            ROOT / "dist" / "weechat" / "scoutlink-weechat.py", ROOT / "dist" / "irssi" / "scoutlink.pl",
            ROOT / "dist" / "halloy" / "scoutlink-halloy.toml"]
    data += sorted((ROOT / "dist" / "halloy" / "themes").glob("*.toml"))
    data += sorted((ROOT / "docs" / "guide" / "images").glob("*.png"))
    data += sorted((ROOT / "installer" / "assets").glob("*.png"))
    args = [sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onefile", "--windowed", "--name", name,
            "--distpath", str(ROOT / "build" / "out"), "--workpath", str(ROOT / "build" / "work"),
            "--specpath", str(ROOT / "build")]
    for f in data:
        args += ["--add-data", "{}{}payload".format(f, os.pathsep)]
    args.append(str(ROOT / "installer" / "setup.py"))
    subprocess.run(args, check=True)
    print("built", ROOT / "build" / "out" / (name + (".exe" if os.name == "nt" else "")))


if __name__ == "__main__":
    main()
