# Pruebas Selenium — n8n (Equipo 03, Grupo B)

Cubre los módulos **Autenticación** y **Editor visual de workflows**
(renombrar + agregar nodo) con Page Object Model. Selectores
confirmados contra una instancia real de n8n.

## 1. Preparar el entorno

```bash
cd selenium-tests
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Necesitas Google Chrome instalado; `webdriver-manager` descarga el
chromedriver correcto automáticamente.

## 2. Configurar credenciales con archivo .env

Copia `.env.example` a `.env` (en la misma carpeta `selenium-tests`) y
edita los valores:

```
N8N_BASE_URL=http://localhost:5678
N8N_VALID_EMAIL=tu_owner@correo.com
N8N_VALID_PASSWORD=tu_password_real
```

`conftest.py` carga este archivo automáticamente al iniciar pytest
(no hace falta `set` en cada terminal nueva). El `.env` está en
`.gitignore`, así que nunca se sube al repositorio.

## 3. Pre-requisito manual antes de correr las pruebas del editor

Con n8n corriendo y logueado, crea a mano (una sola vez) un workflow
vacío o con un nodo *Manual Trigger*, y **guárdalo con el nombre
exacto**:

```
Workflow de prueba QA
```

Las pruebas de `test_workflow_editor.py` lo abren, le agregan nodos y
lo renombran temporalmente (lo regresan a su nombre original al
final).

## 4. Selectores

Los selectores en `pages/login_page.py` y `pages/workflow_editor_page.py`
ya están confirmados contra una instancia real de n8n (no son
suposición). Si tu versión de n8n difiere (cambia el idioma de la UI,
o es una versión muy distinta), verifica con F12 → Inspeccionar.

## 5. Correr las pruebas con reporte HTML + cobertura

```bash
pytest --html=reports/report.html --self-contained-html --cov=. --cov-report=xml:coverage.xml
```

- `reports/report.html` → evidencia para la Parte A (35 pts).
- `coverage.xml` → se conecta después a SonarQube para la Parte B
  (sección de Coverage).

## 6. Correr solo un módulo

```bash
pytest -m auth        # solo autenticación
pytest -m workflow     # solo ejecución de workflows
```
