import pymupdf
from pathlib import Path


# Ordner für Testdokumente
folder = Path("test_data")
folder.mkdir(exist_ok=True)


# Funktion zum Erstellen einer PDF
def create_pdf(filename, title, content):

    with pymupdf.open() as pdf:

        page = pdf.new_page()

        page.insert_text(
            (50, 60),
            title,
            fontsize=20,
            fontname="hebo",
            color=(0.1, 0.3, 0.7)
        )

        page.insert_text(
            (50, 100),
            content,
            fontsize=12
        )

        pdf.save(str(folder / filename))

        print(f"PDF erstellt: {filename}")


# Testdokument 1: Stromrechnung
create_pdf(
    "Stromrechnung.pdf",
    "Stromrechnung - Testdokument",
    """
FIKTIVE TESTDATEN

Kunde: Max Mustermann
Kundennummer: 100245
Tarif: EnergieFlex
Abrechnungsmonat: November 2026

Stromverbrauch: 240 kWh
Verbrauchskosten: 72,00 EUR
Grundpreis: 12,00 EUR
Gesamtbetrag: 84,00 EUR

Zahlungsfrist: 15.01.2027
"""
)


# Testdokument 2: Tarifinformationen
create_pdf(
    "Tarifinformationen.pdf",
    "Tarifinformationen - EnergieFlex",
    """
FIKTIVE TESTDATEN

Tarifname: EnergieFlex

Arbeitspreis: 0,30 EUR pro kWh
Monatlicher Grundpreis: 12,00 EUR
Mindestvertragslaufzeit: 12 Monate
Kündigungsfrist: 1 Monat

Der Tarif enthält 100 Prozent Ökostrom.

Vertragsbeginn ist jeweils zum Monatsanfang möglich.
"""
)


# Testdokument 3: Technische Informationen
create_pdf(
    "Technisches_Handbuch.pdf",
    "Technisches Handbuch",
    """
FIKTIVE TESTDATEN

Anlage: Stromverteiler ST-204
Standort: Technikraum B

Letzte Wartung: 10.11.2026
Nächste geplante Wartung: 10.02.2027

Wartungsintervall: 3 Monate
Verantwortliche Abteilung: Netztechnik

Detaillierte Wartungsarbeiten dürfen ausschließlich
durch autorisiertes Fachpersonal durchgeführt werden.

Bei einer Störung ist die Netztechnik zu informieren.
"""
)


print("\nAlle Testdokumente wurden erstellt!")