# Fast Prompting en Acción: Desentrañando la Magia — POC

**Autor:** Mariano Cejas  
**Curso/Comisión:** Inteligencia Artificial: Generación de Prompts (Diplomatura) — Comisión 86185  
**Proyecto general:** Asistente de Prompts Personalizados  
**Entrega:** Segunda Entrega — POC con Jupyter Notebook  
**Fecha:** 2025-09-09

---

## Introducción
Este repositorio contiene la **Prueba de Concepto (POC)** para la Segunda Entrega. Se aplican técnicas de **Fast Prompting** y se comparan resultados entre un **prompt BASE (zero-shot)** y un **prompt FAST**; además se incluye un **ejemplo de One-shot Prompting**. Los casos cubren **texto→texto** (optimización breve de CV/correo) y **texto→imagen** (banner/ilustración minimalista coherente con el texto).

## Problema
Los usuarios suelen escribir prompts poco claros que generan resultados mediocres, más tiempo de retrabajo y menor calidad, tanto en texto como en imagen.

## Propuesta de solución
Un asistente con **plantillas y variables** (objetivo, audiencia, tono, formato, restricciones) que produzca salidas consistentes en texto e imagen y reduzca costos/latencia aplicando **Fast Prompting**.

## Viabilidad
- **Técnica:** Python + Jupyter Notebook.
- **Económica:** el repo corre por defecto en **MOCK_MODE=True** (sin API), por lo que no genera costos.
- **Temporal:** alcance acotado; se implementa en menos de una semana.

## Objetivos
- Demostrar comprensión de **Fast Prompting** (Zero, One y Few-shot/FAST).
- Experimentar con configuraciones y medir impacto (tokens/latencia/calidad).
- Presentar una demo reproducible en Jupyter.
- Analizar mejoras respecto a la Preentrega 1.

## Metodología
1. Definir una plantilla **BASE** (clara pero más verbosa) y una **FAST** (compacta, con variables y restricciones duras).
2. Probar en dos casos: **texto→texto** y **texto→imagen**.
3. Medir tokens aproximados, latencia y revisar calidad de la salida.

## Herramientas y tecnologías
- **Python 3.10+**, **Jupyter Notebook**.
- (Opcional) SDK de OpenAI / herramienta externa para imágenes (Nightcafe), si se desea salir del modo MOCK.
- **MOCK_MODE=True** por defecto en `src/utils.py` para ejecutar sin clave de API.

## Implementación
Ver `notebooks/fast_prompting_poc.ipynb`:
- Celda de **Setup** que prepara rutas e importa utilidades.
- Cargas de plantillas desde `prompts/`.
- Funciones `call_text_model` y `call_image_model` que devuelven resultados simulados.
- Comparativa **BASE vs FAST** y ejemplo **One-shot**.

## Costos y optimización
- Plantillas compactas, límites de longitud, y posibilidad de cache si se conectara a una API.
- En modo MOCK no hay costo de consultas.

## Cómo ejecutar (WSL2 / Linux / Mac)
```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
pip install ipykernel
python -m ipykernel install --user --name=fast-prompting-poc
jupyter notebook notebooks/fast_prompting_poc.ipynb
# En el navegador: Kernel → Change Kernel → fast-prompting-poc
```

## Estructura
```
.
├─ README.md
├─ requirements.txt
├─ LICENSE
├─ .gitignore
├─ prompts/
│  ├─ base_text_prompt.md
│  ├─ fast_text_prompt.md
│  ├─ base_image_prompt.md
│  └─ fast_image_prompt.md
├─ src/
│  └─ utils.py
└─ notebooks/
   └─ fast_prompting_poc.ipynb
```

## Licencia
MIT
