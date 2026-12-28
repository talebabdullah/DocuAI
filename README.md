# DocuAI

## Über das Projekt

DocuAI ist ein persönliches Projekt, das ich entwickelt habe,
um mich intensiver mit künstlicher Intelligenz und ihrer
praktischen Anwendung auseinanderzusetzen.

Meine Idee war es, eine Anwendung zu erstellen, mit der man
PDF-Dokumente hochladen, durchsuchen und Fragen zu deren
Inhalten stellen kann, ohne jedes Dokument vollständig
selbst lesen zu müssen.

Dabei war mir wichtig, dass die KI ihre Antworten auf
Grundlage der hochgeladenen Dokumente erstellt und die
verwendeten Quellen anzeigt.

Die Anwendung nutzt ein lokales KI-Modell über Ollama.
Für die Entwicklung habe ich Python verwendet und mich
mit Retrieval-Augmented Generation (RAG) beschäftigt.

## Einblick in die Anwendung

### Startseite

Über die Benutzeroberfläche können mehrere PDF-Dokumente
hochgeladen und die KI-Einstellungen angepasst werden.

![Startseite](screenshots/dashboard.webp)

### KI-Assistent

Der Benutzer kann Fragen zu seinen Dokumenten stellen.
Die KI sucht nach relevanten Informationen und erstellt
eine passende Antwort mit Quellenangaben.

![KI-Assistent](screenshots/chat2.webp)

### Quellenanzeige

Die gefundenen Textabschnitte können direkt eingesehen
werden. Dadurch lassen sich die Antworten nachvollziehen
und überprüfen.

![Quellenanzeige](screenshots/chat.webp)

### Dokumentenzusammenfassung

Die Anwendung kann mehrere Dokumente analysieren und
deren wichtigste Informationen zusammenfassen.

![Dokumentenzusammenfassung](screenshots/summary.webp)

Alle dargestellten Unternehmensdokumente enthalten
ausschließlich fiktive Testdaten.

## Funktionen

- Upload mehrerer PDF-Dateien
- Automatische Textextraktion
- Semantische Dokumentensuche
- Klassische Stichwortsuche
- KI-gestützte Fragen und Antworten
- Nachvollziehbare Quellenangaben
- Automatische Dokumentenzusammenfassung
- Download von Chatverläufen und Zusammenfassungen
- Einstellbare Anzahl relevanter Textabschnitte
- Zwischenspeicherung bereits berechneter Embeddings
- Anzeige der Antwortzeit

## Verwendete Technologien

- Python
- Streamlit
- Ollama
- Qwen 2.5 3B
- Qwen3 Embedding 0.6B
- PyMuPDF
- NumPy
- Requests

## Wie funktioniert die Anwendung?

Zunächst wird der Text aus den hochgeladenen PDF-Dateien
extrahiert und in kleinere Abschnitte aufgeteilt.

Diese Abschnitte werden mithilfe eines Embedding-Modells
in Vektoren umgewandelt.

Wenn der Benutzer eine Frage stellt, sucht die Anwendung
nach den inhaltlich relevantesten Textabschnitten.
Die gefundenen Informationen werden anschließend an das
Sprachmodell übergeben.

Auf dieser Grundlage erstellt die KI eine Antwort.

Bereits berechnete Dokumentvektoren werden innerhalb
der Benutzersitzung zwischengespeichert, um unnötige
Berechnungen zu vermeiden.

## Herausforderungen während der Entwicklung

Eine der größten Herausforderungen war für mich die
Genauigkeit der KI-Antworten.

Bei den ersten Tests kam es vor, dass Informationen falsch
zugeordnet wurden oder die KI vorhandene Informationen
nicht erkannt hat.

Ein konkretes Beispiel war eine Test-Stromrechnung, bei der
die KI den Rechnungsbetrag nicht finden konnte, obwohl
dieser im Dokument vorhanden war.

Bei der Überprüfung der gefundenen Quellen stellte ich fest,
dass teilweise nur die Überschriften der Dokumente an das
Sprachmodell weitergegeben wurden.

Daraufhin habe ich die Aufteilung der Textabschnitte
überarbeitet und kurze Abschnitte zusammengeführt.

Nach dieser Änderung konnte die KI den Rechnungsbetrag
korrekt erkennen.

Dadurch habe ich besser verstanden, wie wichtig die
Aufbereitung von Dokumenten für die Qualität eines
RAG-Systems ist.

## Tests

Für die Überprüfung der Anwendung habe ich drei fiktive
Dokumente aus der Energiebranche erstellt:

- Eine Stromrechnung
- Tarifinformationen
- Ein technisches Handbuch

Damit habe ich getestet, ob die KI Zahlen, Zeiträume und
Informationen aus mehreren Dokumenten erkennen kann.

| Test | Ergebnis |
|---|---|
| Rechnungsbetrag erkennen | Bestanden |
| Zahlungsfrist finden | Bestanden |
| Arbeitspreis ermitteln | Bestanden |
| Wartungstermin erkennen | Bestanden |
| Informationen aus mehreren Dokumenten kombinieren | Bestanden |
| Fehlende Informationen erkennen | Bestanden |
| Stromkosten berechnen | Bestanden |

Nach der Optimierung wurden alle sieben manuellen
Testfälle erfolgreich abgeschlossen.

Das bedeutet allerdings nicht, dass die Anwendung bei
jedem Dokument fehlerfreie Antworten liefert.

## Installation

Python und Ollama müssen bereits installiert sein.

Virtuelle Python-Umgebung erstellen:

```powershell
python -m venv .venv
```

Benötigte Bibliotheken installieren:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

KI-Modelle herunterladen:

```powershell
ollama pull qwen2.5:3b-instruct
ollama pull qwen3-embedding:0.6b
```

Ollama starten und anschließend die Anwendung ausführen:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Die Anwendung ist anschließend unter folgender
Adresse erreichbar:

http://localhost:8501

Die fiktiven Testdokumente können mit folgendem Befehl
erstellt werden:

```powershell
.\.venv\Scripts\python.exe create_test_data.py
```

## Was ich aus dem Projekt gelernt habe

Durch dieses Projekt konnte ich erste praktische
Erfahrungen mit lokalen Sprachmodellen, Embeddings und
Retrieval-Augmented Generation sammeln.

Besonders interessant fand ich, wie stark die Qualität
der Antworten von der Dokumentenverarbeitung und der
Auswahl relevanter Informationen abhängt.

Bei der Umsetzung habe ich KI-gestützte
Programmierunterstützung genutzt, den Code schrittweise
integriert, getestet und anhand der Ergebnisse verbessert.

## Ausblick

DocuAI ist aktuell ein funktionsfähiger Prototyp, den ich
in Zukunft gerne weiterentwickeln möchte.

Mögliche Erweiterungen sind:

- Unterstützung gescannter PDFs durch OCR
- Schnellere Verarbeitung größerer Dokumente
- Automatisierte Qualitätstests
- Verbesserte Antwortgenauigkeit
- Gesprächsgedächtnis für zusammenhängende Fragen
- Umfangreichere Dokumentenzusammenfassungen

Aktuell ist die Zusammenfassung auf 12.000 Zeichen
Dokumentkontext begrenzt.

## Über mich

Mein Name ist Abdullah Taleb und ich studiere Informatik
an der Hochschule Bochum.

Ich interessiere mich besonders für Softwareentwicklung,
künstliche Intelligenz und die Frage, wie moderne
Technologien sinnvoll in Unternehmen eingesetzt werden können.

Mit DocuAI möchte ich mein theoretisches Wissen durch
praktische Erfahrungen erweitern und besser verstehen,
wie KI-Anwendungen im Alltag eingesetzt werden können.