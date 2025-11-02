import pandas as pd

# Dateinamen für die CSV-Eingabe und Ausgabe (Pfade anpassen!)
input_filename = r'Pfad\zu\Repository\Outputs\DNB_KE_2008_2023_bereinigt.csv'
person_output_filename = r'Pfad\zu\Repository\Outputs\Person.csv'
koerperschaft_output_filename = r'Pfad\zu\Repository\Outputs\Koerperschaft.csv'

# CSV-Datei lesen
df = pd.read_csv(input_filename, dtype=str)

# Prozess Personennamen
person_columns = ['Verfasser', 'Herausgeber', 'Übersetzer', 'keineRolle', 'sonstigeRolle']
person_set = set()

for column in person_columns:
    if column in df.columns:
        df[column] = df[column].fillna('').str.strip()
        for names in df[column]:
            individuals = [name.strip() for name in names.split(';') if name.strip()]
            person_set.update(individuals)

person_set.discard('')
person_df = pd.DataFrame({
    'Person_ID': range(1, len(person_set) + 1),
    'Person_Name': sorted(person_set)
})
person_df.to_csv(person_output_filename, index=False, sep=',')

print(f'{len(person_df)} Personennamen in {person_output_filename} exportiert.')

# Prozess Körperschaftsnamen
koerperschaft_set = set()

if 'Publisher' in df.columns:
    df['Publisher'] = df['Publisher'].fillna('').str.strip()
    for names in df['Publisher']:
        koerperschaften = [name.strip() for name in names.split(';') if name.strip()]
        koerperschaft_set.update(koerperschaften)

koerperschaft_set.discard('')
koerperschaft_df = pd.DataFrame({
    'Koerperschaft_ID': range(1, len(koerperschaft_set) + 1),
    'Koerperschaft_Name': sorted(koerperschaft_set)
})
koerperschaft_df.to_csv(koerperschaft_output_filename, index=False, sep=',')

print(f'{len(koerperschaft_df)} Körperschaftsnamen in {koerperschaft_output_filename} exportiert.')