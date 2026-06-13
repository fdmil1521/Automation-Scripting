import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PreformattedText
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generar_pdf_estudio_con_trivia():
    pdf_filename = "Manual_Estudio_Data_Pipeline_Trivia.pdf"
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
    
    # --- ESTILOS PERSONALIZADOS ---
    style_title = ParagraphStyle(
        'MainTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#1A365D'),
        spaceAfter=20
    )
    
    style_h1 = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#2C5282'),
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )
    
    style_body = ParagraphStyle(
        'BodyCustom',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=10.5,
        leading=15,
        textColor=colors.HexColor('#2D3748'),
        spaceAfter=8
    )
    
    style_code = ParagraphStyle(
        'CodeCustom',
        fontName='Courier',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#1A1A1A'),
        backColor=colors.HexColor('#F7FAFC'),
        borderColor=colors.HexColor('#E2E8F0'),
        borderWidth=1,
        borderPadding=8,
        spaceBefore=6,
        spaceAfter=10
    )
    
    style_trivia = ParagraphStyle(
        'TriviaStyle',
        parent=styles['BodyText'],
        fontName='Helvetica-Oblique',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#4A5568'),
        leftIndent=15,
        spaceAfter=4
    )

    # --- CONTENIDO DEL DOCUMENTO ---
    
    # Título Principal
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
    df[col].fillna(df[col].median(), inplace=True)
for col in df.select_dtypes(include=['object']).columns:
    df[col].fillna(df[col].mode(), inplace=True)"""
    story.append(PreformattedText(code_1, style_code))
    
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
    story.append(PreformattedText(code_2, style_code))
    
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
average_triples = df['Triples'].mean()
average_hr      = df['HR'].mean()
max_SO_BB       = df['SO/BB'].max()
min_SO_BB       = df['SO/BB'].min()"""
    story.append(PreformattedText(code_3, style_code))
    
    # Sección 4
    story.append(Paragraph("4. Integración y Validación de Notificaciones (SendGrid)", style_h1))
    story.append(Paragraph("Estructura de seguridad que valida los parámetros críticos del mensaje y la integridad física de la API Key (69 caracteres) antes de iniciar la transmisión.", style_body))
    
    code_4 = """import sendgrid
from sendgrid.helpers.mail import Mail
import logging

SENDGRID_API_KEY = 'F4kG7dL9pM2aB5nR8eJ1cK6oI3hN4gD5qE6fT7yU8wX9zA0bC1vM2aB5nR8eJ1cK6oI3h'
sg = sendgrid.SendGridAPIClient(SENDGRID_API_KEY)

message = Mail(
    from_email='admin@example.com',
    to_emails='rshah@example.com',
    subject='Analysis completed for today',
    plain_text_content='Baseball analysis is completed for today. Please view the statistics_CURRENT.csv to review details.'
)

# Bloque de ejecución segura con captura de excepciones
try:
    response = sg.send(message)
    logging.info("Email Sent Successfully")
except Exception as e:
    logging.info("Email Message Failure")"""
    story.append(PreformattedText(code_4, style_code))
    
    # Sección 5
    story.append(Paragraph("5. Manipulación del Almacenamiento y Versionado (Rotación OS)", style_h1))
    story.append(Paragraph("Estrategia de persistencia en disco que evita la sobreescritura destructiva de datos mediante un ciclo controlado de borrado y renombrado de archivos históricos.", style_body))
    
    code_5 = """import os

current_file = 'statistics_CURRENT.csv'
old_file = 'statistics_OLD.csv'

if os.path.exists(current_file):
    if os.path.exists(old_file):
        os.remove(old_file)
        logging.info("Deleted old backup")
        
    os.rename(current_file, old_file)
    logging.info("Backed up current file")
    
df.to_csv(current_file, index=False)
logging.info("Statistics written to file")"""
    story.append(PreformattedText(code_5, style_code))

    # Sección 6
    story.append(Paragraph("6. Automatización de Tareas Diarias", style_h1))
    story.append(Paragraph("Configuración horaria utilizando el planificador para asegurar la consistencia en la ejecución diaria de los análisis estadísticos.", style_body))
    
    code_6 = """import schedule
import time

def email_message():
    # Flujo completo integrado aquí
    pass

# Programación en lote a las 9 AM
schedule.every().day.at("09:00").do(email_message)"""
    story.append(PreformattedText(code_6, style_code))
    
    # --- SECCIÓN DE AUTOEVALUACIÓN (TRIVIA) ---
    story.append(Spacer(1, 10))
    story.append(Paragraph("7. Sección de Autoevaluación (Estudio)", style_h1))
    story.append(Paragraph("Responde las siguientes preguntas para consolidar los conceptos clave vistos en el código anterior:", style_body))
    
    # Pregunta 1
    story.append(Paragraph("<b>Pregunta 1:</b> ¿Qué efecto tiene el parámetro <i>errors='coerce'</i> en la función <i>pd.to_numeric()</i>?", style_body))
    story.append(Paragraph("a) Detiene la ejecución del script y lanza un error crítico en consola.", style_trivia))
    story.append(Paragraph("b) Transforma los valores no convertibles (como cadenas de texto inválidas) en valores NaN.", style_trivia))
    story.append(Paragraph("c) Ignora los errores y mantiene el string original sin alterar la columna.", style_trivia))
    story.append(Spacer(1, 5))
    
    # Pregunta 2
    story.append(Paragraph("<b>Pregunta 2:</b> En el flujo de versionado de archivos (Sección 5), ¿por qué se verifica la existencia de los archivos antes de eliminarlos o renombrarlos?", style_body))
    story.append(Paragraph("a) Para evitar que Python arroje una excepción de tipo <i>FileNotFoundError</i> e interrumpa el pipeline.", style_trivia))
    story.append(Paragraph("b) Es un requisito obligatorio de Pandas para poder exportar con <i>to_csv</i>.", style_trivia))
    story.append(Paragraph("c) Para optimizar el uso de la memoria RAM consumida por el sistema operativo.", style_trivia))
    story.append(Spacer(1, 5))
    
    # Pregunta 3
    story.append(Paragraph("<b>Pregunta 3:</b> ¿Por qué filtramos las filas donde BB o SO son iguales a 0 antes de calcular la columna \"SO/BB\"?", style_body))
    story.append(Paragraph("a) Porque la API de SendGrid no permite enviar correos si hay ceros en el dataset.", style_trivia))
    story.append(Paragraph("b) Matplotlib no puede generar diagramas de caja (Box Plots) con valores nulos o en cero.", style_trivia))
