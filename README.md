# Pre-entrega — Automatización QA (saucedemo)

**Propósito:** Proyecto de pre-entrega para demostrar automatización de flujos básicos en saucedemo.com usando Selenium WebDriver + Python + Pytest.

**Tecnologías:**
- Python 3.8+
- Selenium
- pytest
- webdriver-manager
- pytest-html

**Estructura:**
- `tests/` -> casos de prueba
- `utils/` -> funciones auxiliares (páginas, helpers)
- `reports/` -> reportes y capturas

## Instalación

1. Clonar el repo:

```bash
git clone https://github.com/<usuario>/pre-entrega-automation-testing-<nombre-apellido>.git
cd pre-entrega-automation-testing-<nombre-apellido>
```

2. Crear y activar un virtualenv (recomendado):

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

3. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar pruebas

Generar reporte HTML y ejecutar todos los tests:

```bash
pytest -v --html=reports/reporte.html
```

Ejecutar un test específico:

```bash
pytest tests/test_saucedemo.py::test_login -q
```

## Evidencias automáticas
- En `reports/` se guardan capturas si ocurre un fallo y el `reporte.html` generado con `pytest-html`.

## Notas
- El proyecto usa `webdriver-manager` para manejar ChromeDriver automáticamente.
- Los tests están pensados para ser independientes entre sí.
# pre-entrega-automation-testing-malena-ayala
