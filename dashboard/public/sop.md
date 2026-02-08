# Directiva de Búsqueda de Empleo y Configuración de Carrera

**ID:** JOB-SEARCH-001
**Fecha:** 2026-02-06
**Objetivo:** Establecer la estrategia centralizada para la búsqueda y gestión de oportunidades laborales para Cristian David Lozano.

## 1. Perfil del Candidato

*   **Nombre:** Cristian David Lozano
*   **Titulo:** Licenciado en Lenguas Modernas
*   **Especialidades Técnicas:**
    *   Soporte Técnico Avanzado (Stack Microsoft)
    *   Desarrollo Web (Full Stack incipiente)
    *   Mentoría y Gestión de Agentes
*   **Idiomas (Filtros Estrictos):**
    *   Inglés: B2 (Avanzado)
    *   Español: Nativo
    *   Francés: B1 (Intermedio)
    *   Portugués: B1 (Intermedio)

## 2. Estrategia de Búsqueda

### 2.1 Criterios de Selección (Filtros)
La búsqueda debe priorizar vacantes que cumplan con la siguiente intersección de criterios:

1.  **Roles Objetivo:**
    *   `Technical Support Tier 2` (Prioridad Alta)
    *   `Junior Web Developer` (Prioridad Alta)
    *   `IT Support Specialist`
    *   `Customer Success Specialist` (Solo si es técnico/bilingüe)
2.  **Modalidad:**
    *   `Remoto` (Prioridad Absoluta)
    *   `Híbrido` (Solo si es local y de alto valor)
3.  **Requisito Lingüístico:**
    *   Debe requerir explícitamente bilingüismo (Inglés/Español) o multilingüismo.

### 2.2 Fuentes de Datos
*   LinkedIn Jobs
*   Portales especializados (e.g., WeWorkRemotely, Torre, etc. - *A definir en futuras iteraciones*)

## 3. Lógica de Ejecución (Para Scripts)

### 3.1 Entradas
*   Este archivo SOP (`directivas/job_search_SOP.md`).
*   Variables de entorno (Credenciales, si aplica - *Nota: Gestionar vía .env*).

### 3.2 Proceso
1.  **Leer Configuración:** Cargar perfil e idiomas desde este SOP.
2.  **Ejecutar Búsqueda:** Consultar fuentes (Simulado en fase inicial).
3.  **Filtrar:** Descartar ofertas que no coincidan con *Roles Objetivo* o *Idiomas*.
4.  **Registrar:** Guardar hallazgos en `/outputs` con formato JSON/CSV.

### 3.3 Salidas
*   Archivo en `/outputs/vacantes_[FECHA].json`: Lista de vacantes encontradas.
*   Log en `/logs/execution_[FECHA].log`: Registro de éxito/fallo.

## 4. Restricciones y Advertencias (Casos Borde)

*   **Validación de Rutas:** Antes de escribir, verificar que existan `/outputs` y `/logs`. Si no, crearlos o reportar error.
*   **Manejo de Errores:** Si la fuente de datos falla (API caída, bloqueo de scraping), reintentar 3 veces con backoff exponencial.
*   **Privacidad:** NO subir credenciales ni datos personales sensibles (PII) al repositorio público.
*   **Formato:** Mantener los archivos de salida estrictamente estructurados para consumo posterior por otros agentes (ej. n8n).
