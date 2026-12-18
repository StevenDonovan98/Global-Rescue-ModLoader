# <img src="docs/assets/Community-ModLoader.png" width="38" alt=""> Inoffizieller Mod-Loader für Global Rescue

**Unabhängiges Community-Projekt** · Windows x64 · Steam-Builds 27439696, 27320811 · Version 2.0.2 · [English](#english)

Verwalte die Mod **Einsatzstaffel - Helikopter** (1.9.5) direkt im Hauptmenü. Sie enthält Flugsteuerung, Landeplätze und Forschung für vier Hubschrauber. Die Fahrzeugmodelle bekommst du separat im [Steam Workshop](#steam-workshop).

## Installation

**[Setup für Windows herunterladen](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/latest/download/GR-ModLoader-Inoffiziell-Setup.exe)** · [Manuelle ZIP](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/download/loader-v2.0.2/GR-ModLoader-Inoffiziell-2.0.2.zip) · [SHA-256](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/latest/download/SHA256.txt)

> **BepInEx 5 wird benötigt und ist enthalten.** Der Setup-Assistent bringt BepInEx 5.4.23.6 mit und richtet es für Global Rescue ein. Ein separater Download entfällt.

1. **Spiel schließen und sichern.** Kopiere den Ordner `%USERPROFILE%\AppData\LocalLow\PeDePe GbR\Global Rescue\Saves` an einen sicheren Ort.
2. **Setup starten.** Öffne `GR-ModLoader-Inoffiziell-Setup.exe`. Prüfe den erkannten Steam-Ordner. Falls nötig, wähle über **Durchsuchen** den Ordner mit `GR.exe`.
3. **Installieren oder reparieren.** Prüfe die Dateiübersicht und bestätige. Das Setup sichert ersetzte Dateien, erhält andere Mods und passt die benötigten Starteinstellungen an. Die optionale Desktop-Verknüpfung mit dem Puzzleteil sichert Spielstände und startet das Spiel über Steam. Bei erkannten Konflikten stoppt das Setup. Verwende die ZIP nur als Alternative zur Einrichtung per Setup.
4. **Status prüfen.** Starte das Spiel über Steam. Öffne oben rechts **Mod-Loader**. Zeigt BepInEx „Korrekt installiert und aktiv“, ist es geladen. Fehlt der Menüknopf, starte das Setup erneut und prüfe den Spielordner.
5. **Helikopter-Mod installieren.** Klicke bei **Einsatzstaffel - Helikopter** einmal auf **Installieren**. Warte auf **Vorgemerkt** und starte das Spiel neu. Aktiviere die abonnierten Modelle unter **Modding**.

[Ausführliche Anleitung](Anleitung.txt) · [Alle Versionen](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases)

## Steam Workshop

Die Helikopter gehören zur Kollektion **Einsatzstaffel**. Installiere jedes Modell nur einmal. Die vier Modelle nutzen dasselbe Gameplay-Modul.

| Hubschrauber / Aircraft | Lackierung / Livery |
|---|---|
| [Rettungshelikopter · Air rescue](https://steamcommunity.com/sharedfiles/filedetails/?id=3855177583) | [DRF Luftrettung](https://steamcommunity.com/sharedfiles/filedetails/?id=3855178100) |
| [Polizeihelikopter · Police](https://steamcommunity.com/sharedfiles/filedetails/?id=3855177768) | Original |
| [SEK-Helikopter · SWAT](https://steamcommunity.com/sharedfiles/filedetails/?id=3855177972) | [Bundespolizei](https://steamcommunity.com/sharedfiles/filedetails/?id=3855178542) |
| [SEK-Transporthelikopter · SWAT transport](https://steamcommunity.com/sharedfiles/filedetails/?id=3855177851) | Original |

## Updates und Sicherungen

Das Setup und die Helikopter-Mod funktionieren offline. Der Loader prüft beim Start den GitHub-Katalog. Du bestätigst jedes Update selbst. SHA-256 vergleicht die Dateien mit den Prüfsummen im Projekt. Die Dateien sind nicht digital signiert.

- Ersetzte Installationsdateien liegen unter `%LOCALAPPDATA%\GR-Community-ModLoader\Backups`.
- Die Spielstandsicherungen des Loaders liegen unter `%LOCALAPPDATA%\Einsatzstaffel\Spielstandsicherungen`. Behalte zusätzlich eine eigene Kopie.

## English

**Unofficial community mod loader for Global Rescue** · Windows x64 · Steam builds 27439696, 27320811

**[Windows setup](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/latest/download/GR-ModLoader-Inoffiziell-Setup.exe)** · [Manual ZIP](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/download/loader-v2.0.2/GR-ModLoader-Inoffiziell-2.0.2.zip) · [SHA-256](https://github.com/StevenDonovan98/Global-Rescue-ModLoader/releases/latest/download/SHA256.txt) · [Full instructions](Anleitung.txt)

**BepInEx 5 is required and included.** Setup automatically configures BepInEx 5.4.23.6 and the loader. No separate download is required.

1. Quit Global Rescue and keep an independent backup of your saves.
2. Run `GR-ModLoader-Inoffiziell-Setup.exe`. Check the detected Steam folder or browse to the folder containing `GR.exe`.
3. Review the files and choose **Install** or **Repair**. Setup backs up replaced files, preserves other mods and stops if it detects conflicts. The optional desktop shortcut backs up saves and launches the game via Steam. The ZIP is an alternative manual installation.
4. Launch the game through Steam and open **Mod-Loader** at the top right. Check that BepInEx is active. If the menu is missing, run setup again.
5. Click **Install** once for **Einsatzstaffel - Helikopter**. Wait for **Pending**, then restart the game. Enable your subscribed [Steam Workshop](#steam-workshop) aircraft under **Modding**.

Einsatzstaffel - Helikopter 1.9.5 is the only bundled gameplay plugin. Installation works offline. You choose which updates to install. Files are unsigned.
