# Global Rescue Mod-Loader

<img src="docs/assets/einsatzstaffel-v2.png" alt="Einsatzstaffel – Global Rescue" align="right" width="270">

**Einsatzstaffel 2.0.0** · Windows x64 · Steam-Build 27320811

Installiere und verwalte die **RTH-Mod 1.9.5** direkt im Hauptmenü von Global Rescue. Das Modul ergänzt Flugsteuerung, Landeplätze und Forschung für vier Hubschrauber. Die Fahrzeugmodelle bekommst du separat im Steam Workshop.

**[Mod-Loader herunterladen](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/download/loader-v2.0.0/Einsatzstaffel-Ingame-ModLoader-2.0.0.zip)** · [SHA-256](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/download/loader-v2.0.0/SHA256.txt) · [English](#english)

Inoffizielles Community-Projekt für Global Rescue.

<br clear="right">

## Installation

1. **Spiel schließen und sichern.** Kopiere den Ordner `%USERPROFILE%\AppData\LocalLow\PeDePe GbR\Global Rescue\Saves` an einen sicheren Ort.
2. **ZIP entpacken.** Öffne in Steam die lokalen Spieldateien. Bei einer Erstinstallation entpackst du das Paket neben `GR.exe`. Bei vorhandenem BepInEx 5 behältst du deine Konfiguration und folgst der Anleitung für bestehende Installationen.
3. **RTH aktivieren.** Öffne im Hauptmenü oben rechts **Mod-Loader**. Wähle **RTH – Helikopter** und bestätige **Installieren**. Wenn bereits „Aktiv“ angezeigt wird, ist das Modul geladen.
4. **Spiel neu starten.** Aktiviere die gewünschten Modelle unter **Modding**. Teste in einem neuen Spielstand, ob der Landeplatz im Baukatalog erscheint.

[Ausführliche Anleitung](Anleitung.txt) · [Alle Versionen](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases)

Über der RTH-Mod zeigt der Loader die BepInEx-Version und den Status an. Bei „Korrekt installiert und aktiv“ ist BepInEx einsatzbereit. Fehlt der Menüknopf, öffne `Einsatzstaffel-BepInEx-Check.exe` im Spielordner.

## Steam Workshop

Installiere jedes Modell nur einmal. Die vier Modelle nutzen dasselbe Gameplay-Modul.

| Hubschrauber / Aircraft | Lackierung / Livery |
|---|---|
| [Rettungshelikopter · Air rescue](https://steamcommunity.com/sharedfiles/filedetails/?id=3854991572) | [DRF Luftrettung](https://steamcommunity.com/sharedfiles/filedetails/?id=3855014498) |
| [Polizeihelikopter · Police](https://steamcommunity.com/sharedfiles/filedetails/?id=3855003404) | Original |
| [SEK-Helikopter · SWAT](https://steamcommunity.com/sharedfiles/filedetails/?id=3855003503) | [Bundespolizei](https://steamcommunity.com/sharedfiles/filedetails/?id=3855014716) |
| [SEK-Transporthelikopter · SWAT transport](https://steamcommunity.com/sharedfiles/filedetails/?id=3855003585) | Original |

## Updates und Sicherungen

Der Loader prüft beim Start den GitHub-Katalog. Du bestätigst jedes Update selbst. Das mitgelieferte RTH-Modul funktioniert auch offline. Der Loader prüft die Downloads mit SHA-256 gegen den Katalog im selben Repository. Die Dateien sind nicht digital signiert.

Spielstandsicherungen findest du unter `%LOCALAPPDATA%\Einsatzstaffel\Spielstandsicherungen`. Behalte zusätzlich eine eigene Kopie. Fehlt der Menüknopf, starte `Einsatzstaffel-BepInEx-Check.exe` im Spielordner.

## English

**[Download the Windows x64 ZIP](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/download/loader-v2.0.0/Einsatzstaffel-Ingame-ModLoader-2.0.0.zip)** · [Full instructions](Anleitung.txt)

The only bundled gameplay plugin is **RTH 1.9.5**. It adds flight controls, helipads and research. The four aircraft are available separately in the [Steam Workshop](#steam-workshop).

1. Quit Global Rescue and keep an independent copy of your Saves folder.
2. For a clean installation, extract the package beside `GR.exe`. If you already use BepInEx 5, keep your configuration and follow the existing-installation instructions.
3. In the main menu open **Mod-Loader**, select **RTH – Helicopters** and confirm **Install**. Restart the game.
4. Enable your aircraft under **Modding**. Test the helipad in a new save first.

Update checks run at launch. You choose which updates to install. The bundled plugin works offline. Downloads are checked against SHA-256 hashes from the same repository. Files are unsigned.
