# --------------------------------------------
# Análisis de Gacetas del Senado
# --------------------------------------------

import os
import json
import re
import spacy
import pandas as pd
from bs4 import BeautifulSoup
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

!python -m spacy download es_core_news_md

# modelo de spaCy en español
nlp = spacy.load("es_core_news_md")

# Recursos de NLTK
nltk.download("stopwords")
nltk.download('punkt_tab')

# Stopwords y función de limpieza
stopwords_es = set(stopwords.words('spanish'))

from google.colab import drive
drive.mount('/content/drive')

# 2️⃣ Ruta donde están los archivos ya convertidos a markdown con docling desde PDF}
path = "/content/drive/MyDrive/PLN 2025 II/json_docling"

# Leer archivos
texts = []
for filename in os.listdir(path):
    if filename.endswith(".json"): # Changed from .md to .json
        with open(os.path.join(path, filename), "r", encoding="utf-8") as f:
            texts.append(f.read())

print(f"Se cargaron {len(texts)} archivos Markdown.")
if texts: # Added check for empty list
    print(texts[0][:500])  # muestra una parte del primero
else:
    print("No se encontraron archivos para mostrar.")

# Quitar  formato Markdown y dejar solo texto:

def md_to_text(md_text):
    html = markdown.markdown(md_text)
    return BeautifulSoup(html, "html.parser").get_text()

plain_texts = [md_to_text(t) for t in texts]

# Imprimir los tres primeros archivos de texto
if len(texts) >= 2:
    print("Primer archivo de texto:")
    print(texts[0][:10000]) # Imprimir los primeros 50 caracteres del primer texto
    print("\nSegundo archivo de texto:")
    print(texts[1][:10000]) # Imprimir los primeros 50 caracteres del segundo texto
    print("\nTercer archivo de texto:")
    print(texts[2][:10000]) # Imprimir los primeros 50 caracteres del tercer texto
elif texts:
    print("Solo se cargó un archivo de texto:")
    print(texts[0][:500])
else:
    print("No se cargaron archivos de texto.")

import os
import json
import re

def remove_text_before_header_in_json(json_file_path, output_folder):
    """
    Lee un archivo JSON file, remueve el texto adel encabezado en 'texto_completo',
    y guarda el JSON modificado en un nuevo archivo en la carpeta de salida.
    """
    header_pattern = r'LEGISLATIVA\s+DEL\s+PODER\s+PÚBLICO\s*\n\s*##\s+C\s+Á\s+M\s+A\s+R\s+A\s+D\s+E\s+R\s+E\s+P\s+R\s+E\s+S\s+E\s+N\s+T\s+A\s+N\s+T\s+E\s+S'

    with open(json_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    texto_completo = data.get("texto_completo", "")
    match = re.search(header_pattern, texto_completo)

    if match:
        data["texto_completo"] = texto_completo[match.start():].strip()
    else:
        # si no encuentra el encabezado, mantiene el texto original
        pass

    output_filename = os.path.basename(json_file_path).replace(".json", "_header_removed.json")
    output_path = os.path.join(output_folder, output_filename)

    with open(output_path, 'w', encoding='utf-8') as out_f:
        json.dump(data, out_f, ensure_ascii=False, indent=2)

    print(f"Processed {os.path.basename(json_file_path)} -> Saved to {output_filename}")


# 2️⃣ Ruta donde están los archivos JSON originales
path_json = "/content/drive/MyDrive/PLN 2025 II/json_docling" # Use the path from the previous cell

# 3️⃣ Carpeta de salida para los archivos JSON modificados
output_folder_json = "/content/drive/MyDrive/PLN 2025 II/json_header_removed"
os.makedirs(output_folder_json, exist_ok=True)

# Procesar cada archivo JSON
for filename in os.listdir(path_json):
    if filename.endswith(".json"):
        json_file_path = os.path.join(path_json, filename)
        remove_text_before_header_in_json(json_file_path, output_folder_json)

import os
import json

# 3️⃣ Carpeta de salida para los archivos JSON modificados (from previous cell)
output_folder_json = "/content/drive/MyDrive/PLN 2025 II/json_header_removed"

# lista de archivos en la carpeta de salida
modified_files = [f for f in os.listdir(output_folder_json) if f.endswith(".json")]

print(f"Se encontraron {len(modified_files)} archivos JSON con el encabezado removido.")

# Imprime el contenido de los primeros archivos
num_files_to_print = 3
for i, filename in enumerate(modified_files[:num_files_to_print]):
    file_path = os.path.join(output_folder_json, filename)
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(f"\n--- Contenido del archivo: {filename} (primeros 1000 caracteres de texto_completo) ---")
            print(data.get("texto_completo", "")[:1000])
    except Exception as e:
        print(f"Error leyendo el archivo {filename}: {e}")

if not modified_files:
    print("No se encontraron archivos en la carpeta de salida.")

import os
import json
import pandas as pd

# Pasa a un archivo en .csv
cleaned_json_folder = "/content/drive/MyDrive/PLN 2025 II/json_header_removed"
output_csv_path = "/content/drive/MyDrive/PLN 2025 II/processed_texts.csv"

data_list = []

# Procesa cada archivo JSON en la carpeta
for filename in os.listdir(cleaned_json_folder):
    if filename.endswith(".json"):
        file_path = os.path.join(cleaned_json_folder, filename)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Se asume que cada JSON tiene los campos 'filename' y 'texto_completo'
                # Add other relevant fields if needed
                data_list.append({
                    "filename": data.get("archivo", filename), # Usa 'archivo' si está disponible, si no, filename
                    "texto_completo": data.get("texto_completo", "")
                })

            print(f"Successfully processed {filename} for CSV conversion.")

        except Exception as e:
            print(f"Error processing {filename}: {e}")

# Crear un DataFrame en pandas
df = pd.DataFrame(data_list)

# Guarda el DataFrame en un archivo CSV
df.to_csv(output_csv_path, index=False, encoding='utf-8')

print(f"\nFinished converting {len(data_list)} files to CSV.")
print(f"CSV file saved to: {output_csv_path}")

# Muestra las primeras filas del DataFrame
print("\nDisplaying the first 5 rows of the created DataFrame:")
display(df.head())

stopwords_es = set(stopwords.words('spanish')) # Quitar stopwords para visualizar nubes de palabras

def remove_stopwords(text):
    """Remueve stopwords en español."""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    tokens = word_tokenize(text)
    filtered_tokens = [word for word in tokens if word not in stopwords_es]
    return " ".join(filtered_tokens)

df['cleaned_text'] = df['texto_completo'].apply(remove_stopwords) # Adiciona una columna con el texto sin stopwords
display(df.head())

from wordcloud import WordCloud # Muestar nubes de palabras
import matplotlib.pyplot as plt
import markdown

for index, row in df.iterrows():
    cleaned_text = row['cleaned_text']
    filename = row['filename']

    # Create a WordCloud object
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(cleaned_text)

    # Create a figure and axes for the plot
    fig, ax = plt.figure(figsize=(10, 5)), plt.subplot(111)

    # Display the generated word cloud image on the axes
    ax.imshow(wordcloud, interpolation='bilinear')

    # Set the title of the plot to the filename
    ax.set_title(filename)

    # Turn off the axes
    ax.axis('off')

    # Display the plot
    plt.show()

# Assume nlp model is already loaded from a previous cell
# If not, run the cell to load the model: spacy.load("es_core_news_md")

# Assume 'cleaned_text' column exists in df. If not, make sure to run the stopword removal cell first.
if 'cleaned_text' not in df.columns:
    print("Error: 'cleaned_text' column not found in the DataFrame. Please run the stopword removal cell first.")
else:
    pos_tagged_cleaned_texts = []

    # Iterate through the DataFrame
    for index, row in df.iterrows():
        cleaned_text = row['cleaned_text']
        filename = row['filename']

        # Process the text with spaCy
        doc = nlp(cleaned_text)

        # Extract tokens and their POS tags
        pos_tags = [(token.text, token.pos_) for token in doc]

        pos_tagged_cleaned_texts.append({
            "filename": filename,
            "pos_tags": pos_tags
        })

    print(f"Finished POS tagging for {len(pos_tagged_cleaned_texts)} files.")

    # Display POS tags for the first file as a sample
    if pos_tagged_cleaned_texts:
        print("\nSample POS tags for the first file:")
        # Print a few tokens and their tags from the first file
        for token, pos in pos_tagged_cleaned_texts[0]["pos_tags"][:10000]:
            print(f"{token}: {pos}")
    else:
        print("\nNo POS tagged texts to display.")

# Count the frequency of each POS tag per filename
pos_counts_per_file = pos_df_cleaned.groupby('filename')['pos'].value_counts().unstack(fill_value=0)

# Display the POS tag frequencies per file
print("Frequency of each POS tag per filename:")
display(pos_counts_per_file)
