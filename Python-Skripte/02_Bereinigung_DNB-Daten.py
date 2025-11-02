import pandas as pd
import re

# Pfad zur Eingabedatei
input_file = r"Pfad\zu\Repository\Outputs\DNB_KE_2008_2023.csv"

# Output-Pfade (anpassen!)
output_file_clean = r"Pfad\zu\Repository\Outputs\DNB_KE_2008_2023_bereinigt.csv"
output_file_duplikate = r"Pfad\zu\Repository\Outputs\Entfernte_Duplikate.csv"
output_file_ohne_isbn = r"Pfad\zu\Repository\Outputs\Entfernte_ohne_ISBN.csv"
output_file_isbn_duplikat = r"Pfad\zu\Repository\Outputs\Entfernte_ISBN_Duplikate.csv"
output_file_falsche_origsprache = r"Pfad\zu\Repository\Outputs\Entfernte_Originalsprache.csv"
output_file_ohne_creator = r"Pfad\zu\Repository\Outputs\Entfernte_ohne_Creator.csv"
output_file_falsche_gattung = r"Pfad\zu\Repository\Outputs\Entfernte_falsche_Gattung.csv"

# CSV einlesen
df = pd.read_csv(input_file, delimiter=',', dtype=str)

# Funktion zur Entfernung von eckigen Klammern
def remove_brackets(s):
    if pd.isna(s):
        return s
    return s.replace('[', '').replace(']', '')

# Formale Bereinigungen: Entfernen von eckigen Klammern
for column in ['Publikationsort', 'Publisher', 'Auflage']:
    df[column] = df[column].apply(remove_brackets)

# Funktion, um die erste Ziffernfolge aus einem String zu extrahieren
def extract_first_digits(s):
    if pd.isna(s):
        return s
    match = re.search(r'\d+', s)
    if match:
        return match.group(0)
    return ""

# Bereinigung der "Seitenzahl"
df['Seitenzahl'] = df['Seitenzahl'].apply(extract_first_digits)

# Funktion, um nur das vierstellige Jahr zu extrahieren
def extract_year(s):
    if pd.isna(s):
        return s
    s = s.replace('[', '').replace(']', '').replace('(', '').replace(')', '')
    match = re.search(r'(\d{4})', s)
    if match:
        return match.group(1)
    return s

# Bereinigung des "Publikationsjahr"
df['Publikationsjahr'] = df['Publikationsjahr'].apply(extract_year)

# Inhaltliche Bereinigung: Entfernen von Duplikaten
duplicates = df[df.duplicated(keep=False)]
df_cleaned = df.drop_duplicates()
duplicates.to_csv(output_file_duplikate, index=False, sep=',')

# Informationen nach dem Entfernen von Duplikaten
print(f'Ursprüngliche Anzahl an Datensätzen: {len(df)}')
print(f'Anzahl der Duplikatdatensätze in der Datei {output_file_duplikate}: {len(duplicates)}')
print(f'Anzahl der Datensätze nach Entfernung von Duplikaten: {len(df_cleaned)}\n')

# Bereinigung: Entfernen von Datensätzen ohne ISBN
ohne_isbn = df_cleaned[df_cleaned['ISBN'].isna()]
df_cleaned = df_cleaned.dropna(subset=['ISBN'])
ohne_isbn.to_csv(output_file_ohne_isbn, index=False, sep=',')

# Informationen nach dem Entfernen von Datensätzen ohne ISBN
print(f'Anzahl der Datensätze ohne ISBN: {len(ohne_isbn)}')
print(f'Anzahl der Datensätze in der Datei {output_file_ohne_isbn}: {len(ohne_isbn)}')
print(f'Anzahl der Datensätze nach Entfernung von Datensätzen ohne ISBN: {len(df_cleaned)}\n')

# Bereinigung: Entfernen von doppelten ISBNs
isbn_duplikate = df_cleaned[df_cleaned.duplicated(subset=['ISBN'], keep=False)]
df_cleaned_after_isbn = df_cleaned.drop_duplicates(subset=['ISBN'])
isbn_duplikate.to_csv(output_file_isbn_duplikat, index=False, sep=',')

# Informationen nach dem Entfernen von doppelten ISBNs
print(f'Anzahl der ISBN-Duplikatdatensätze in der Datei {output_file_isbn_duplikat}: {len(isbn_duplikate)}')
print(f'Anzahl der entfernten ISBN-Duplikate: {len(df_cleaned) - len(df_cleaned_after_isbn)}')
print(f'Anzahl der Datensätze nach Entfernung von doppelten ISBNs: {len(df_cleaned_after_isbn)}\n')

# Bereinigung: Entfernen von Datensätzen mit falscher Originalsprache
falsche_origsprache = df_cleaned_after_isbn[
    ~(df_cleaned_after_isbn['SpracheOriginal'].isna() | df_cleaned_after_isbn['SpracheOriginal'].eq('ger'))
]
df_cleaned_final = df_cleaned_after_isbn.drop(falsche_origsprache.index)
falsche_origsprache.to_csv(output_file_falsche_origsprache, index=False, sep=',')

# Informationen nach dem Entfernen von Datensätzen mit falscher Originalsprache
print(f'Anzahl der Datensätze mit falscher Originalsprache: {len(falsche_origsprache)}')
print(f'Anzahl der Datensätze in der Datei {output_file_falsche_origsprache}: {len(falsche_origsprache)}')
print(f'Anzahl der Datensätze nach Entfernung von falscher Originalsprache: {len(df_cleaned_final)}\n')

# Bereinigung: Entfernen von Datensätzen ohne Creator
ohne_creator = df_cleaned_final[
    df_cleaned_final[['Verfasser', 'Herausgeber', 'Übersetzer', 'keineRolle', 'sonstigeRolle']].isna().all(axis=1)
]
df_cleaned_final = df_cleaned_final.drop(ohne_creator.index)
ohne_creator.to_csv(output_file_ohne_creator, index=False, sep=',')

# Informationen nach dem Entfernen von Datensätzen ohne Creator
print(f'Anzahl der Datensätze ohne Creator: {len(ohne_creator)}')
print(f'Anzahl der Datensätze in der Datei {output_file_ohne_creator}: {len(ohne_creator)}')
print(f'Abschließende Anzahl der Datensätze nach Entfernung von Datensätzen ohne Creator: {len(df_cleaned_final)}\n')

# Bereinigung: Entfernen von falschen Gattung_Genre-Einträgen
falsche_gattung = df_cleaned_final[
    # Lyrik: Entfernt Einträge, die "Lyrik" enthalten, aber nicht "gemischt" oder irgendeine Form von "erzählender Literatur"
    (df_cleaned_final['Gattung_Genre'].str.contains('Lyrik', na=False) &
     ~(df_cleaned_final['Gattung_Genre'].str.contains('gemischt', case=False, na=False) |
       df_cleaned_final['Gattung_Genre'].str.contains('lende Lit', case=False, na=False)))
    |
    # Dramatik: Entfernt Einträge, die "Dramatik" enthalten, aber nicht "gemischt" oder irgendeine Form von "erzählender Literatur"
    (df_cleaned_final['Gattung_Genre'].str.contains('Dramatik', na=False) &
     ~(df_cleaned_final['Gattung_Genre'].str.contains('gemischt', case=False, na=False) |
       df_cleaned_final['Gattung_Genre'].str.contains('lende Lit', case=False, na=False)))
    |
    # Hauptwerk vor 1945: Immer entfernen
    df_cleaned_final['Gattung_Genre'].str.contains('Hauptwerk vor 1945', na=False)
    |
    # Romanhafte: Immer entfernen
    df_cleaned_final['Gattung_Genre'].str.contains('Romanhafte', na=False)
    |
    # Kriminalromane: Immer entfernen
    df_cleaned_final['Gattung_Genre'].str.contains('Kriminalromane', na=False)
    |
    # Bildband: Entfernt Einträge, die "Bildband" enthalten, aber nicht irgendeine Form von "erzählender Literatur"
    (df_cleaned_final['Gattung_Genre'].str.contains('Bildband', na=False) &
     ~df_cleaned_final['Gattung_Genre'].str.contains('lende Lit', case=False, na=False))
]

# Entfernen der Einträge, die als falsche Gattung erkannt wurden
df_cleaned_final = df_cleaned_final.drop(falsche_gattung.index)

# Speichern der falschen Gattungseinträge in einer separaten CSV
falsche_gattung.to_csv(output_file_falsche_gattung, index=False, sep=',')

# Überprüfung der Ergebnisse
print(f'Anzahl der Datensätze mit falscher Gattung: {len(falsche_gattung)}')
print(f'Anzahl der Datensätze nach Entfernung von falscher Gattung: {len(df_cleaned_final)}')

# Informationen nach dem Entfernen von falschen Gattung_Genre-Einträgen
print(f'Anzahl der Datensätze mit falscher Gattung: {len(falsche_gattung)}')
print(f'Anzahl der Datensätze in der Datei {output_file_falsche_gattung}: {len(falsche_gattung)}')
print(f'Abschließende Anzahl der Datensätze nach Entfernung von falscher Gattung_Genre: {len(df_cleaned_final)}\n')

# Bereinigte CSV speichern
df_cleaned_final.to_csv(output_file_clean, index=False, sep=',')

print(f'Abschließende Anzahl der Datensätze in der bereinigten Datei: {len(df_cleaned_final)}')