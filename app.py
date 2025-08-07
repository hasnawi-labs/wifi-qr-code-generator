import qrcode
import sys

def generate_wifi_qr(ssid, password, encryption="WPA", hidden=False, filename="wifi_qr.png"):
    """
    Erstellt einen QR-Code für ein WLAN-Netzwerk.

    Parameter:
        ssid (str): WLAN-Netzwerkname (SSID).
        password (str): WLAN-Passwort.
        encryption (str): WPA, WEP, oder nopass. Standard: "WPA"
        hidden (bool): Ob die SSID versteckt ist. Standard: False
        filename (str): Name der Ausgabe-PNG-Datei.
    """

    # WLAN QR-Code Format: WIFI:T:<verschlüsselung>;S:<SSID>;P:<passwort>;H:<versteckt>;;
    qr_data = f"WIFI:T:{encryption};S:{ssid};P:{password};H:{'true' if hidden else 'false'};;"

    # QR-Code generieren
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )
    qr.add_data(qr_data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)

    print(f"✅ WLAN QR-Code gespeichert unter {filename}")

def main():
    """Hauptfunktion zur Verarbeitung von Kommandozeilen-Argumenten oder interaktiver Eingabe."""
    if len(sys.argv) >= 3:
        ssid = sys.argv[1]
        password = sys.argv[2]
        encryption = sys.argv[3] if len(sys.argv) > 3 else "WPA"
        hidden = sys.argv[4].lower() == "true" if len(sys.argv) > 4 else False
        filename = sys.argv[5] if len(sys.argv) > 5 else "wifi_qr.png"
    else:
        ssid = input("WLAN-Name (SSID) eingeben: ")
        password = input("WLAN-Passwort eingeben: ")
        encryption = input("Verschlüsselungstyp eingeben (WPA/WEP/nopass) [Standard: WPA]: ").strip() or "WPA"
        hidden_input = input("Ist das Netzwerk versteckt? (true/false) [Standard: false]: ").strip()
        hidden = hidden_input.lower() == "true"
        filename = input("Dateiname eingeben [Standard: wifi_qr.png]: ").strip() or "wifi_qr.png"

    generate_wifi_qr(ssid, password, encryption, hidden, filename)

if __name__ == "__main__":
    main()
