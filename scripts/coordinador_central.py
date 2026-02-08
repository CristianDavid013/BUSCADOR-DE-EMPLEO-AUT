import os
import json
import logging
import datetime
import time
import web_scraper
import email_sender

# Configuración de Rutas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRECTIVAS_DIR = os.path.join(BASE_DIR, 'directivas')
OUTPUTS_DIR = os.path.join(BASE_DIR, 'outputs')
LOGS_DIR = os.path.join(BASE_DIR, 'logs')
DASHBOARD_DATA_DIR = os.path.join(BASE_DIR, 'dashboard', 'public')
SOP_FILE = os.path.join(DIRECTIVAS_DIR, 'job_search_SOP.md')

# Configuración de Logging
log_filename = f"execution_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
logging.basicConfig(
    filename=os.path.join(LOGS_DIR, log_filename),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

console = logging.StreamHandler()
console.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
console.setFormatter(formatter)
logging.getLogger('').addHandler(console)

def validar_infraestructura():
    """Valida que las carpetas necesarias existan."""
    logging.info("Validando infraestructura...")
    carpetas = [DIRECTIVAS_DIR, OUTPUTS_DIR, LOGS_DIR]
    for carpeta in carpetas:
        if not os.path.exists(carpeta):
            logging.error(f"Carpeta faltante: {carpeta}")
            print(f"ERROR CRÍTICO: No existe {carpeta}. Ejecuta la inicialización primero.")
            return False
    
    if not os.path.exists(SOP_FILE):
        logging.error(f"Archivo SOP faltante: {SOP_FILE}")
        return False
        
    logging.info("Infraestructura validada correctamente.")
    return True

def leer_sop():
    """Lee el archivo SOP para 'cargar' la configuración."""
    logging.info(f"Leyendo directiva desde: {SOP_FILE}")
    try:
        with open(SOP_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
            # En una implementación real, aquí se parsearían los filtros.
            # Por ahora, simulamos que leemos claves importantes.
            if "Cristian David Lozano" in content and "Inglés: B2" in content:
                logging.info("Perfil y requisitos lingüísticos detectados en SOP.")
            else:
                logging.warning("El SOP no parece contener la información esperada.")
            return content
    except Exception as e:
        logging.error(f"Error leyendo SOP: {e}")
        return None

def filtrar_vacantes(vacantes_raw):
    """Filtra y etiqueta las vacantes según criterios del SOP."""
    logging.info(f"Procesando y etiquetando {len(vacantes_raw)} vacantes...")
    
    # Palabras clave para categorización
    KEYWORDS_DEV = ["Developer", "Engineer", "Programmer", "React", "Python", "Java", "Node", "Frontend", "Backend", "Full Stack"]
    KEYWORDS_SUPPORT = ["Support", "Customer Service", "Help Desk", "Technical Support", "Success"]
    
    # Palabras clave para región
    KEYWORDS_LATAM = ["Latin America", "LATAM", "South America", "Colombia", "Argentina", "Mexico", "Chile", "Brazil", "Peru"]
    KEYWORDS_GLOBAL = ["Anywhere in the World", "Global", "Cualquier lugar", "Remoto Global", "Worldwide"]
    
    # Exclusiones geográficas estrictas (para marcar como 'excluded' si se desea)
    KEYWORDS_EXCLUDE_REGION = ["US Only", "United States Only", "USA Only", "North America Only", "Europe Only", "EU Only", "Canada Only", "UK Only"]
    
    vacantes_procesadas = []
    
    for v in vacantes_raw:
        texto_completo = f"{v['titulo']} {v['descripcion']}".lower()
        
        # --- 1. Determinar Categoría ---
        category = "Other"
        if any(k.lower() in texto_completo for k in KEYWORDS_DEV):
            category = "Development"
        elif any(k.lower() in texto_completo for k in KEYWORDS_SUPPORT):
            category = "Support"
        
        v['category'] = category

        # --- 2. Determinar Región ---
        region = "Other" # Default
        if any(k.lower() in texto_completo for k in KEYWORDS_LATAM):
            region = "LATAM"
        elif any(k.lower() in texto_completo for k in KEYWORDS_GLOBAL):
            region = "Global"
        elif any(k.lower() in texto_completo for k in KEYWORDS_EXCLUDE_REGION):
            region = "Restricted" # USA/EU only
        
        v['region'] = region

        # --- 3. Lógica de Match original (SOP Priority) ---
        # Mantenemos la lógica de "Match" para las notificaciones por correo (lo mejor de lo mejor)
        # Pero para el dashboard guardaremos TODO (menos lo restringido quizas, o todo y que el usuario filtre)
        
        es_rol_objetivo = (category in ["Development", "Support"])
        es_region_valida = (region in ["LATAM", "Global"])
        
        # Match estricto para email/notificación
        if es_rol_objetivo and es_region_valida:
            v['match'] = True
        else:
            v['match'] = False
            
        vacantes_procesadas.append(v)
        
    logging.info(f"Procesamiento completado.")
    return vacantes_procesadas

def ejecutar_busqueda_real():
    """Ejecuta el scraper real y procesa los resultados."""
    logging.info("Iniciando búsqueda REAL en fuentes de datos...")
    
    # 1. Scraping
    vacantes_wwr = web_scraper.scrape_weworkremotely()
    logging.info(f"Scraper WWR devolvió {len(vacantes_wwr)} items.")
    
    # 2. Filtrado y Etiquetado
    vacantes_procesadas = filtrar_vacantes(vacantes_wwr)
    
    # 3. Selección de datos para Dashboard
    # A diferencia de antes, ahora queremos enviar TODO al dashboard (excepto quizás lo muy irrelevante)
    # para que el usuario pueda filtrar dinámicamente.
    # Excluimos "Restricted" para no hacer ruido con ofertas que no aplican.
    resultados_dashboard = [v for v in vacantes_procesadas if v['region'] != "Restricted"]
    
    logging.info(f"Devolviendo {len(resultados_dashboard)} vacantes para el dashboard (Excluidas restringidas).")
    
    # 4. Guardar Estado del Sistema (Para Tab Scripts)
    estado = {
        "ultima_ejecucion": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "estado": "Online",
        "vacantes_procesadas": len(vacantes_wwr),
        "matches_encontrados": len(resultados_dashboard),
        "scripts": [
            {"name": "web_scraper.py", "status": "Active", "last_run": "Just now"},
            {"name": "coordinador_central.py", "status": "Active", "last_run": "Just now"},
            {"name": "email_sender.py", "status": "Standby", "last_run": "On Match"}
        ]
    }
    try:
        with open("dashboard/public/status.json", "w", encoding="utf-8") as f:
            json.dump(estado, f, indent=4)
        logging.info("Estado del sistema actualizado en dashboard/public/status.json")
    except Exception as e:
        logging.error(f"Error guardando status.json: {e}")

    return resultados_dashboard

def guardar_resultados(vacantes):
    """Guarda los resultados en un archivo JSON en /outputs."""
    filename = f"vacantes_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filepath = os.path.join(OUTPUTS_DIR, filename)
    
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(vacantes, f, indent=4, ensure_ascii=False)
        logging.info(f"Resultados guardados exitosamente en: {filepath}")
    except Exception as e:
        logging.error(f"Error guardando resultados: {e}")

    try:
        # Save to dashboard public folder (latest data)
        if not os.path.exists(DASHBOARD_DATA_DIR):
            os.makedirs(DASHBOARD_DATA_DIR)
            
        dashboard_filepath = os.path.join(DASHBOARD_DATA_DIR, 'data.json')
        with open(dashboard_filepath, 'w', encoding='utf-8') as f:
            json.dump(vacantes, f, indent=4, ensure_ascii=False)
        logging.info(f"Datos actualizados para el dashboard en: {dashboard_filepath}")
    except Exception as e:
        logging.error(f"Error actualizando dashboard: {e}")

import email_sender

# ... existing imports ...

# ... existing code ...

def notificar_matches(vacantes):
    """Envía un correo si hay vacantes de alta prioridad."""
    if not vacantes:
        logging.info("No hay vacantes para notificar.")
        return

    logging.info(f"Iniciando notificación para {len(vacantes)} vacantes...")
    
    subject = f"ALERTA DE EMPLEO: {len(vacantes)} Nuevas Oportunidades Encontradas"
    
    body = "Se han encontrado las siguientes oportunidades que coinciden con tu perfil:\n\n"
    for v in vacantes:
        body += f"- {v['titulo']} en {v['empresa']} ({v['modalidad']})\n"
        body += f"  Idiomas: {', '.join(v['idiomas'])}\n"
        body += f"  ID: {v['id']}\n\n"
    
    body += "Revisa el Dashboard para más detalles: http://localhost:5173/"
    
    # Enviar correo (usando mock por defecto si no hay credenciales)
    # En producción, obtener esto de variables de entorno
    recipient = "cristian@example.com" 
    
    email_sender.send_email(recipient, subject, body)
    logging.info("Notificación enviada.")

def main():
    logging.info("--- INICIO DE PROCESO DE COORDINACIÓN ---")
    
    if not validar_infraestructura():
        logging.critical("Fallo en validación de infraestructura. Abortando.")
        return

    sop_content = leer_sop()
    if not sop_content:
        logging.critical("No se pudo leer la directiva. Abortando.")
        return

    resultados = ejecutar_busqueda_real()
    
    guardar_resultados(resultados)
    
    notificar_matches(resultados)
    
    logging.info("--- FIN DE PROCESO DE COORDINACIÓN ---")

if __name__ == "__main__":
    main()
