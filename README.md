# Dies ist das Repository der Forschungsstudie "Identifikation, Extraktion und Weiterverarbeitung gattungsspezifischer Metadaten des bibl. Gesamtbestandes der DNB am Fallbeispiel ›kurzer Erzählformen‹" 

# Worum geht es? 
Die im Rahmen des HERMES-Forschungsstudienprogramms geförderte Studie untersucht inwiefern sich der bibliografische Gesamtbestand der Deutschen Nationalbibliothek (DNB) als Ausgangspunkt eines Prozesses zur Identifikation, Extraktion und Weiterverarbeitung gattungsspezifischer Metadaten eignet. Unter Einbezug des Fallbeispiels der ›kurzen Erzählformen‹ wurde die Maßgabe formuliert, möglichst alle genuin deutschsprachigen Titel, die kurze narrative Prosagattungen enthalten und in einem bestimmten Beobachtungszeitraum (2008-2023) publiziert wurden zu identifizieren, die dazugehörigen Metadaten in einer festgelegten Form zu exportieren und in ein differentes Zielsystem (postgreSQL-Datenbank) zu integrieren. 
Der herausgearbeitete, technisch dokumentierte Arbeitsprozess umfasst im Wesentlichen drei Schritte: die Identifikation und Extraktion, die Bereinigung sowie die Anreicherung mit anschließendem Import der relevanten Datensätze. Im Zuge der Identifikation und Extraktion geraten verschiedene Online-Schnittstellen und Exportformate in den Fokus, wobei der Bezug gattungsspezifischer Metadaten im Exportformat MARC21-xml über die SRU-Schnittstelle als besonders nutzbringen erkannt wurde. Die Bereinigung widmet sich notwendigen formalen und inhaltlichen Anpassungen der exportierten Metadaten. Über die Kodierung und Ausführung mehrerer Python-Skripte werden die einzelnen Bereinigungsschritte umgesetzt und die dabei entfernten Datensätze zur weiteren Reflexion technisch in Exporttabellen dokumentiert. Wie sich zeigt, haben die von der DNB genutzten Gattungsbegriffe einen hohen Mehrwert als Instrument zur gattungsbezogenen Filterung, auch wenn aufgrund der abweichenden Konkretheit zwischen bibliografischer Klassifizierung und dem literaturwissenschaftlichen Gattungsverständnis manuelle Nacharbeiten erforderlich sein können. Im letzten Prozessschritt werden die in den bereinigten Metadaten enthaltenen Personen- und Körperschaftsnamen mit den Normdaten der GND abgeglichen, mit weiteren Daten angereichert und in das Zielsystem importiert. Abschließend erfolgt eine Generalisierung der im Zuge der Prozessreflexion erarbeiteten Erkenntnisse.  


# Die hier veröffentlichten Skripte umfassen folgende Arbeitsschritte im beschriebenen Prozess:
- **Skript 01:** Identifikation und Extraktion relevanter Datensätze über die SRU-Schnittstelle. Konvertierung der MARC21-xml-Repräsentationen in CSV. 
- **Skript 02:** Formale und inhaltliche Bereinigungen der exportierten Datensätze.
- **Skript 03:** Extraktion der Namen von Personen und Körperschaften.
- **Skript 04:** Konsolidierung der Namen auf Basis eines manuell erstellten Mappings.


# Die im Prozess erzeugten Dateien finden sich im Verzeichnis "Outputs": 
- **DNB_KE_2008_2023.csv:** Über Skript 01 bezogene Datensätze aus dem bibl. Gesamtbestand der DNB.
- **DNB_KE_2008_2023_bereinigt.csv:** Datensätze aus dem bibl. Gesamtbestand der DNB nach den Bereinigungen aus Skript 02.
- **Entfernte_*.csv:** Outputdateien zur technischen Dokumentation der inhaltlichen Bereinigungsschritte aus Skript 02.
- **Person.csv:** Extrahierte Namen von beteiligten Personen nach Extraktion über Skript 03. 
- **Koerperschaft.csv:** Extrahierte Namen von beteiligten Körperschaften nach Extraktion über Skript 03. 
- **Person_konsolidiert.csv:** Extrahierte Namen von beteiligten Personen nach Konsolidierung über Skript 04. 
- **Koerperschaft_konsolidiert.csv:** Extrahierte Namen von beteiligten Körperschaften nach Konsolidierung über Skript 04. 

## Kontakt
- Email: [maximilian.wuerz@fau.de](mailto:maximilian.wuerz@fau.de)
