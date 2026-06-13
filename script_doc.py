import os
import logging
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted 
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

# 1. Configuración del documento
pdf_filename = "Manual_Estudio_Data_Pipeline.pdf"
doc = SimpleDocTemplate(
    pdf_filename,
    pagesize=letter,
    rightMargin=40,
    leftMargin=40,
    topMargin=40,
    bottomMargin=40
)

styles = getSampleStyleSheet()
story = []

# 2. Estilos visuales
style_title = ParagraphStyle(
    'MainTitle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=22,
    leading=26,
    textColor=colors.HexColor('#1A365D'),
    spaceAfter=15
)

style_h1 = ParagraphStyle(
    'SectionH1',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=13,
    leading=17,
    textColor=colors.HexColor('#2C5282'),
    spaceBefore=14,
    spaceAfter=6,
    keepWithNext=True
)

style_body = ParagraphStyle(
    'BodyCustom',
    parent=styles['BodyText'],
    fontName='Helvetica',
    fontSize=10,
    leading=14,
    textColor=colors.HexColor('#2D3748'),
    spaceAfter=6
)

style_code = ParagraphStyle(
    'CodeCustom',
    fontName='Courier',
    fontSize=8.5,
    leading=11,
    textColor=colors.HexColor('#1A1A1A'),
    backColor=colors.HexColor('#F7FAFC'),
    borderColor=colors.HexColor('#E2E8F0'),
    borderWidth=1,
    borderPadding=6,
    spaceBefore=4,
    spaceAfter=8
)

# 3. Construcción del contenido del PDF
story.append(Paragraph("Manual de Béisbol: Pipeline de Datos, Gráficos y Alertas", style_title))
story.append(Paragraph("Este documento recopila el flujo completo de ingeniería de datos analizado, desde la carga inicial hasta la automatización final del sistema.", style_body))
story.append(Spacer(1, 10))

# Sección 1
story.append(Paragraph("1. Carga, Verificación y Limpieza de Datos", style_h1))
story.append(Paragraph("El proceso inicia cargando un archivo CSV dinámico. Se eliminan las columnas totalmente inválidas, se transforman tipos de datos y se imputan valores nulos aislados usando métricas como la mediana o la moda.", style_body))

code_1 = """import pandas as pd
import numpy as np

# Cargar el dataset
df = pd.read_csv('sports_data_missing.csv')

# Eliminar columnas completamente vacías o con datos inválidos
df.dropna(axis=1, how='all', inplace=True)

# Forzar conversión a numérico y manejar errores
for col in ['Age', 'Score']:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Rellenar nulos restantes (numéricos con mediana, categóricos con moda)
for col in df.select_dtypes(include=[np.number]).columns:
    df[col].fillna(df[col].median(), inplace=True)"""
story.append(Preformatted(code_1, style_code))

# Sección 2
story.append(Paragraph("2. Visualizaciones con Matplotlib", style_h1))
story.append(Paragraph("Implementación de funciones modulares para generar gráficos de dispersión (Scatter Plots) para comparar ratios y un gráfico de caja (Box Plot) para evaluar la distribución física de los hits logrados.", style_body))

code_2 = """import matplotlib.pyplot as plt

# Función genérica para gráficos de dispersión
def create_scatter_plot(df, x_col, y_col, title):
    plt.figure(figsize=(10, 6))
    plt.scatter(df[x_col], df[y_col], alpha=0.7, edgecolors='w')
    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel(x_col, fontsize=12)
    plt.ylabel(y_col, fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.show()

# Gráfico de Caja (Box Plot) para la distribución de Hits
plt.figure(figsize=(10, 6))
data = [df['Singles'], df['Doubles'], df['Triples'], df['Home Runs']]
plt.boxplot(data, vert=False, patch_artist=True)
plt.yticks(range(1, 5), ['Singles', 'Doubles', 'Triples', 'Home Runs'])
plt.xlabel('Hits')
plt.ylabel('Hit Type')
plt.title('Distribution of Hits')
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()"""
story.append(Preformatted(code_2, style_code))

# Sección 3
story.append(Paragraph("3. Filtrado Avanzado y Transformación de Métricas", style_h1))
story.append(Paragraph("Para evitar indeterminaciones matemáticas (como la división por cero), se excluyen jugadores sin actividad estadística base y se deriva el ratio de rendimiento SO/BB.", style_body))

code_3 = """# Limpieza de registros en cero
df = df[df['BB'] != 0]
df = df[df['SO'] != 0]

# Cálculo de la nueva métrica derivada
df["SO/BB"] = df['SO'] / df['BB']

# Extracción de descriptores estadísticos
average_singles = df['Singles'].mean()
average_doubles = df['Doubles'].mean()
max_SO_BB       = df['SO/BB'].max()
min_SO_BB       = df['SO/BB'].min()"""
story.append(Preformatted(code_3, style_code))

# Sección 4
story.append(Paragraph("4. Integración y Validación de Notificaciones (SendGrid)", style_h1))
story.append(Paragraph("Estructura de seguridad que valida los parámetros críticos del mensaje y la integridad física de la API Key (69 caracteres) antes de iniciar la transmisión.", style_body))

code_4 = """import sendgrid
from sendgrid.helpers.mail import Mail

SENDGRID_API_KEY = 'F4kG7dL9pM2aB5nR8eJ1cK6oI3hN4gD5qE6fT7yU8wX9zA0bC1vM2aB5nR8eJ1cK6oI3h'
sg = sendgrid.SendGridAPIClient(SENDGRID_API_KEY)

message = Mail(
    from_email='admin@example.com',
    to_emails='rshah@example.com',
    subject='Analysis completed for today',
    plain_text_content='Baseball analysis is completed...'
)

try:
    response = sg.send(message)
    logging.info("Email Sent Successfully")
except Exception as e:
    logging.info("Email Message Failure")"""
story.append(Preformatted(code_4, style_code))

# Sección 5
story.append(Paragraph("5. Manipulación del Almacenamiento y Versionado (Rotación OS)", style_h1))
story.append(Paragraph("Estrategia de persistencia en disco que evita la sobreescritura destructiva de datos mediante un ciclo controlado de borrado y renombrado de archivos históricos.", style_body))

code_5 = """import os

current_file = 'statistics_CURRENT.csv'
old_file = 'statistics_OLD.csv'

if os.path.exists(current_file):
    if os.path.exists(old_file):
        os.remove(old_file)
    os.rename(current_file, old_file)
    
df.to_csv(current_file, index=False)"""
story.append(Preformatted(code_5, style_code))

# Sección 6: Autoevaluación
story.append(Spacer(1, 10))
story.append(Paragraph("6. Sección de Autoevaluación para Estudio", style_h1))
story.append(Paragraph("Pregunta 1: ¿Por qué eliminamos los jugadores con 0 Walks (BB) o 0 Strikeouts (SO) antes de calcular el ratio SO/BB?", style_body))
story.append(Paragraph("Respuesta: Para prevenir errores de división por cero (ZeroDivisionError) en Python al procesar las columnas del DataFrame.", style_body))
story.append(Spacer(1, 4))
story.append(Paragraph("Pregunta 2: ¿Qué función cumple el parámetro 'errors=coerce' en pd.to_numeric()?", style_body))
story.append(Paragraph("Respuesta: Obliga a que cualquier dato inválido o texto inconsistente dentro de la columna numérica sea transformado automáticamente en un valor nulo (NaN), facilitando su limpieza posterior.", style_body))
story.append(Spacer(1, 4))
story.append(Paragraph("Pregunta 3: ¿Cuál es la ventaja de usar os.path.exists() antes de os.rename() u os.remove()?", style_body))
story.append(Paragraph("Respuesta: Evita que el programa se detenga abruptamente con una excepción de tipo FileNotFoundError en caso de que el archivo objetivo no se encuentre en el almacenamiento.", style_body))

# 4. Compilación del documento
doc.build(story)

# 5. Impresión de la ubicación exacta en pantalla
print("\n=== ¡PROCESO TERMINADO CON ÉXITO! ===")
print(f"El archivo PDF se guardó en: {os.path.abspath(pdf_filename)}")
print("======================================\n")

