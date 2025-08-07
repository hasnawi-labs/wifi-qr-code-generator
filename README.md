# WiFi QR-Code Generator 📱✨

Hey! Du lernst Python und willst etwas Cooles bauen? Dieser WiFi QR-Code Generator ist das perfekte Projekt für dich! Mit nur wenigen Zeilen Python-Code kannst du QR-Codes erstellen, die deine Freunde scannen können, um sich automatisch mit deinem WLAN zu verbinden. Keine nervigen Passwort-Eingaben mehr! 🎯

## Was macht dieses Projekt so cool? 🚀

- **Erstelle QR-Codes für WLAN-Netzwerke** - Wie ein digitaler Zaubertrick!
- **Verschiedene Verschlüsselungstypen** (WPA, WEP, oder gar keine) - Du lernst dabei was über Netzwerksicherheit
- **Versteckte Netzwerke** - Für die Geheimagenten unter euch 🕵️
- **Interaktiver Modus ODER Kommandozeilen-Argumente** - Du entscheidest, wie du das Programm nutzen willst
- **Anpassbare Dateinamen** - Organisiere deine QR-Codes wie ein Pro

## Was brauchst du? 🛠️

- **Python 3.6+** (falls du noch kein Python hast: [python.org](https://python.org))
- **qrcode Bibliothek** (installieren wir gleich zusammen!)

💡 **Python-Lerntipp:** Bibliotheken sind wie Apps für Python - sie geben deinem Code Superkräfte!

## Installation - Los geht's! 🎮

1. **Repository klonen oder herunterladen** (du bist ja schon hier!)
2. **Die magische qrcode-Bibliothek installieren:**

```bash
pip install qrcode[pil]
```

💡 **Was passiert hier?** `pip` ist Pythons Paketmanager - wie ein App Store für Code! `[pil]` fügt Bildverarbeitung hinzu.

## So benutzt du das Programm 🎯

### Interaktiver Modus (Perfekt für Anfänger!)

Starte das Programm einfach so:

```bash
python app.py
```

Das Programm fragt dich dann freundlich:
- **WLAN-Name (SSID)** - So heißt dein Netzwerk
- **WLAN-Passwort** - Das geheime Wort zum Einloggen
- **Verschlüsselung** (WPA/WEP/nopass) - Standard ist WPA (das Sicherste!)
- **Verstecktes Netzwerk?** (true/false) - Standard ist false
- **Dateiname** - Standard ist wifi_qr.png

💡 **Python-Lerntipp:** Das nennt man "User Input" - dein Programm kann mit Menschen sprechen!

### Profi-Modus: Kommandozeilen-Argumente 🤓

Du kannst auch alle Parameter direkt angeben (wie ein echter Programmierer!):

```bash
python app.py "DeinWLAN" "DeinPasswort" "WPA" "false" "output.png"
```

**Parameter in der richtigen Reihenfolge:**
1. **SSID** (Pflicht) - Der Name deines WLANs
2. **Passwort** (Pflicht) - Das Geheimwort
3. **Verschlüsselung** (optional, Standard: "WPA") - Sicherheitstyp
4. **Verstecktes Netzwerk** (optional, Standard: "false") - Geheim oder nicht?
5. **Dateiname** (optional, Standard: "wifi_qr.png") - Wie soll die Datei heißen?

## Beispiele zum Ausprobieren 🧪

**Einfach und schnell:**
```bash
python app.py "MeinHeimWLAN" "supergeheim123"
```

**Mit allen Optionen (für Fortgeschrittene):**
```bash
python app.py "GeheimesNetzwerk" "topsecret" "WPA" "true" "geheim_wifi.png"
```

**Öffentliches WLAN (ohne Passwort):**
```bash
python app.py "FreiesWLAN" "" "nopass" "false" "public_wifi.png"
```

💡 **Code-Challenge:** Versuche alle drei Beispiele und schau dir die verschiedenen QR-Codes an!

## Verschlüsselungstypen erklärt 🔐

- **WPA**: Der moderne Standard - sicher und zuverlässig (nimm immer WPA!)
- **WEP**: Alter Standard - weniger sicher (nur noch selten verwendet)
- **nopass**: Offenes Netzwerk ohne Passwort (praktisch, aber unsicher!)

💡 **Sicherheits-Lerntipp:** In der echten Welt solltest du immer WPA verwenden - Sicherheit first!

## Was passiert danach? 📸

Dein Programm erstellt eine PNG-Bilddatei mit einem QR-Code. Freunde können diesen Code mit ihrem Smartphone scannen und sich automatisch mit dem WLAN verbinden - ohne Passwort eintippen! 

**Das ist echte Programmiermagie!** ✨

## Python-Lernchancen in diesem Projekt 📚

- **Kommandozeilen-Argumente** (`sys.argv`) - Programme können Parameter entgegennehmen
- **Benutzer-Input** (`input()`) - Interaktion mit dem Nutzer
- **Bibliotheken importieren** - Code wiederverwenden statt alles neu schreiben
- **Datei-Operationen** - Bilder speichern und verwalten
- **String-Formatierung** - Text professionell zusammenbauen

## Sicherheitshinweis (Wichtig!) ⚠️

QR-Codes mit WLAN-Daten sind wie digitale Schlüssel zu deinem Netzwerk. Teile sie nur mit Leuten, denen du vertraust! In einem echten Projekt würdest du vielleicht temporäre Gastnetzwerke verwenden.

**Nächste Scschritte für echte Python-Ninjas:**
- Füge eine GUI hinzu (tkinter oder PyQt)
- Erstelle verschiedene QR-Code-Designs
- Baue eine Web-App daraus (Flask oder Django)
- Füge Batch-Verarbeitung für mehrere Netzwerke hinzu

Viel Spaß beim Coden! 🐍💻