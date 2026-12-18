"""Build the public files from an explicit list. Never execute files from the package."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import time
import subprocess
import tempfile
import zipfile
import xml.etree.ElementTree as ET

REPO = "StevenDonovan98/Global-Rescue-ModLoader"
ROOT = "https://github.com/" + REPO + "/releases/"
SETUP = "GR-ModLoader-Inoffiziell-Setup.exe"
CAT = "updates/v2/catalog.xml"
VERSION = r"[0-9]{1,5}\.[0-9]{1,5}\.[0-9]{1,5}"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest().upper()


def version(v):
    check(re.fullmatch(VERSION, v), "Invalid version")
    return tuple(map(int, v.split(".")))


def prepare(base, bundle, output):
    with zipfile.ZipFile(bundle) as z:
        check(len(z.namelist()) == len(set(z.namelist())), "Duplicate entry")
        check(sum(x.file_size for x in z.infolist()) < 128 * 1024**2, "Package too large")
        raw = z.read("catalog.xml")
        cat = ET.fromstring(raw)
        prior = (base / CAT).read_bytes()
        last = ET.fromstring(prior)
        check(cat.tag == "catalog" and cat.get("schema") == "2" and len(cat.findall("loader")) == 1, "Schema")
        loader = cat.find("loader")
        v = loader.attrib["version"]
        check(version(v) >= version(last.find("loader").attrib["version"]), "Loader downgrade")
        check(raw == prior or int(cat.attrib["sequence"]) > int(last.attrib["sequence"]), "Reused catalog sequence")
        mods = {m.attrib["id"]: m for m in cat.findall("mod")}
        check(len(mods) == len(cat.findall("mod")), "Duplicate mod")
        for old in last.findall("mod"):
            new = mods[old.attrib["id"]]
            check(new.get("file") == old.get("file") and version(new.get("version")) >= version(old.get("version")), "Mod downgrade")
            history = {(x.get("hash"), x.get("version")) for x in [new, *new.findall("old")]}
            check(all((x.get("hash"), x.get("version")) in history for x in [old, *old.findall("old")]), "Lost mod history")
        helis = mods["local.globalrescue.luftrettung"].attrib["version"]
        version(helis)
        manual = "GR-ModLoader-Inoffiziell-" + v + ".zip"
        assets = {name: z.read(name) for name in (SETUP, manual, "SHA256.txt")}
        bins = {}
        for element in [loader, *mods.values()]:
            digest = element.attrib["hash"]
            check(re.fullmatch("[0-9A-F]{64}", digest), "Invalid hash")
            name = digest + ".bin"
            data = z.read(name)
            check(sha(data) == digest, "Bad hash " + name)
            bins[name] = data
        check(set(z.namelist()) == {*assets, *bins, "catalog.xml"}, "Unexpected file in package")
    expected = [sha(assets[f]) + "  " + f for f in (manual, SETUP)]
    check(assets["SHA256.txt"].decode("ascii").splitlines() == expected, "Bad checksums")
    check(assets[SETUP].startswith(b"MZ") and assets[manual] in assets[SETUP], "Setup does not embed the matching ZIP")
    with zipfile.ZipFile(io.BytesIO(assets[manual])) as player, zipfile.ZipFile(io.BytesIO(bins[loader.get("hash") + ".bin"])) as patch:
        paths = ["BepInEx/plugins/Einsatzstaffel.ModLoader.dll", "BepInEx/patchers/Einsatzstaffel.Startup.dll", "Einsatzstaffel-BepInEx-Check.exe"]
        check(len(patch.namelist()) == 3 and player.testzip() is None, "Invalid archive")
        for name in paths:
            check(player.read(name) == patch.read(Path(name).name), "Installer and launcher differ")
        guide = player.read("Anleitung.txt")
        check(("Rescue " + v + " |") in guide.decode("utf-8-sig"), "Wrong guide version")
    files = {CAT: raw, "Anleitung.txt": guide, "docs/assets/Anleitung.txt": guide}
    files.update({"updates/v2/" + name: blob for name, blob in bins.items()})
    builds = cat.attrib["build"].split(",")
    check(all(re.fullmatch(r"[0-9]+", num) for num in builds), "Invalid Steam build")
    build_label = ", ".join(builds)
    for name in ("README.md", "docs/index.html"):
        text = (base / name).read_bytes().decode("utf-8")
        text = re.sub(r"(Steam(?:-Builds?| builds?)? )\d+(?:, *\d+)*",
                      lambda match: ("Steam " if match[1] == "Steam " else
                                     ("Steam-Builds " if "-" in match[1] else "Steam builds ")) + build_label, text)
        check(build_label in text, "Missing Steam build label")
        text = re.sub(r"(?<=Version )" + VERSION + r"\b|(?<=Mod-Loader )" + VERSION + r"\b|(?<=&nbsp; v)" + VERSION, v, text)
        text = re.sub(r"(?<=Helikopter )" + VERSION + r"|(?<=Helikopter\*\* \()" + VERSION + r"|(?<=Helikopter“ )" + VERSION + r"|(?<=Helikopter</strong> <small>)" + VERSION, helis, text)
        text = re.sub(re.escape(ROOT) + r"download/loader-v" + VERSION + r"/", ROOT + "download/loader-v" + v + "/", text)
        text = re.sub(r"GR-ModLoader-Inoffiziell-" + VERSION + r"\.zip", manual, text)
        for stable in (SETUP, "SHA256.txt"):
            text = text.replace(ROOT + "download/loader-v" + v + "/" + stable, ROOT + "latest/download/" + stable)
        text = text.replace("Wähle **Einsatzstaffel - Helikopter**, bestätige und starte das Spiel neu.", "Klicke bei **Einsatzstaffel - Helikopter** einmal auf **Installieren**. Warte auf **Vorgemerkt** und starte das Spiel neu.")
        text = text.replace("Select **Einsatzstaffel - Helikopter**, confirm installation and restart.", "Click **Install** once for **Einsatzstaffel - Helikopter**. Wait for **Pending**, then restart the game.")
        text = text.replace("Installiere „Einsatzstaffel - Helikopter“. Starte das Spiel danach neu.", "Klicke bei „Einsatzstaffel - Helikopter“ einmal auf „Installieren“. Warte auf „Vorgemerkt“ und starte das Spiel neu.")
        text = text.replace("and install Einsatzstaffel - Helikopter. Restart the game.", "and click Install once for Einsatzstaffel - Helikopter. Wait for Pending, then restart the game.")
        check(ROOT + "latest/download/" + SETUP in text and ROOT + "latest/download/SHA256.txt" in text, "Missing latest link")
        check(ROOT + "download/loader-v" + v + "/" + manual in text, "Missing ZIP")
        check(("Version " + v if name == "README.md" else "&nbsp; v" + v) in text, "Version label")
        files[name] = text.encode("utf-8")
    notes = ("## Inoffizieller Mod-Loader für Global Rescue " + v + "\n\n" + loader.attrib["notes"] +
             "\n\n**Neuinstallation** · Lade " + chr(96) + SETUP + chr(96) + " für Windows x64. BepInEx 5 ist enthalten. Die ZIP ist die manuelle Alternative.\n\n"
             "**Bereits installiert** · Wähle im Spiel **Mod-Loader → Updates prüfen → Jetzt aktualisieren**. Warte auf die Vormerkung, beende das Spiel und starte es nach Abschluss des Updates neu.\n\n"
             "Enthalten ist **Einsatzstaffel - Helikopter " + helis + "**. [Anleitung und Workshop-Modelle](https://stevendonovan98.github.io/Global-Rescue-ModLoader/#install) · Dateien ohne digitale Signatur.\n\n"
             "---\n\n## Unofficial Mod Loader for Global Rescue " + v + "\n\n" + loader.attrib["enNotes"] +
             "\n\n**New players** · Download the Windows x64 setup. BepInEx 5 is included. The ZIP is for manual installation.\n\n"
             "**Existing users** · In the game, choose **Mod-Loader → Check for updates → Update now**. Wait until scheduled, quit the game and restart once the update finishes.\n\n"
             "Includes **Einsatzstaffel - Helikopter " + helis + "**. [Guide and Workshop models](https://stevendonovan98.github.io/Global-Rescue-ModLoader/#install) · Unsigned files.\n")
    for path, data in files.items():
        dest = output / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    return v, assets, files, notes


def command(*args):
    return subprocess.check_output(args, encoding="utf-8").strip()


def publish():
    check(os.environ["GITHUB_REPOSITORY"] == REPO and os.environ["GITHUB_REF"] == "refs/heads/main", "Wrong target")
    def current():
        return command("git", "ls-remote", "origin", "refs/heads/main").split()[0]
    start = os.environ["GITHUB_SHA"]
    check(current() == start, "A newer commit exists")
    v, assets, files, notes = prepare(Path("."), Path(".github/Loader-Release.zip"), Path("."))
    tag = "loader-v" + v
    latest = json.loads(command("gh", "api", "repos/" + REPO + "/releases/latest"))
    check(latest["tag_name"].startswith("loader-v") and version(latest["tag_name"][8:]) <= version(v), "Release downgrade")
    def verify(release):
        check(release["tag_name"] == tag, "Unexpected release")
        digests = {a["name"]: a["digest"].lower() for a in release["assets"]}
        check(digests == {n: "sha256:" + sha(data).lower() for n, data in assets.items()}, "Release assets differ")
    if latest["tag_name"] != tag:
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            for name, data in assets.items():
                (folder / name).write_bytes(data)
            (folder / "release.md").write_text(notes, encoding="utf-8")
            check(current() == start, "Branch changed during build")
            api = "repos/" + REPO + "/releases"
            def find_draft():
                candidates = [r for r in json.loads(command("gh", "api", api + "?per_page=100")) if r["tag_name"] == tag]
                check(len(candidates) < 2, "Duplicate release")
                return candidates[0] if candidates else None
            draft = find_draft()
            if draft is None:
                command("gh", "release", "create", tag, "--target", start, "--draft", "--title",
                        "Inoffizieller Mod-Loader für Global Rescue " + v, "--notes-file", str(folder / "release.md"),
                        *[str(folder / n) for n in assets])
                draft = find_draft()
            check(draft and draft["draft"] and draft["target_commitish"] == start and draft["author"]["login"] == "github-actions[bot]", "Unexpected draft")
            verify(draft)
            check(current() == start, "Branch changed during upload")
            release = json.loads(command("gh","api","--method","PATCH",api + "/" + str(draft["id"]),"-F","draft=false","-f","make_latest=true"))
            verify(release)
    else:
        verify(latest)
    command("git", "add", "--", *files)
    if command("git", "diff", "--cached", "--name-only"):
        command("git", "-c", "user.name=github-actions[bot]", "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                "commit", "-m", "Mod-Loader " + v + " – Website, Anleitung und Update-Katalog")
        command("git", "push", "origin", "HEAD:main")
    for attempt in range(4):
        try:
            command("gh", "api", "-X", "POST", "repos/" + REPO + "/pages/builds")
            break
        except subprocess.CalledProcessError:
            if attempt == 3:
                raise
            time.sleep(15)
    print("Published " + tag)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", nargs=3, metavar=("REPO", "BUNDLE", "DEST"))
    args = parser.parse_args()
    if args.preview:
        base, bundle, dest = map(Path, args.preview)
        v, assets, files, notes = prepare(base, bundle, dest / "Repository")
        (dest / "Release").mkdir(exist_ok=True, parents=True)
        (dest / "Release/Release-DE-EN.md").write_text(notes, encoding="utf-8")
        print("Verified", v, len(assets), "assets")
    else:
        publish()
