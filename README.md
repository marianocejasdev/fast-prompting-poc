# IA: Entretejiendo Imaginación y Algoritmos — Fast Prompting en Acción

**Autor:** Mariano Cejas  
**Curso/Comisión:** Inteligencia Artificial: Generación de Prompts (Diplomatura) — Comisión 86185  
**Entrega:** Proyecto Final  

---

## 📌 Resumen
Este proyecto aborda la dificultad que tienen muchos usuarios para generar prompts efectivos que produzcan resultados útiles y consistentes.  
La propuesta combina **texto–texto** (optimización de CV y redacción breve) y **texto–imagen** (generación de banners visuales) utilizando técnicas de **Fast Prompting**.  

Se desarrolló una **prueba de concepto (POC)** en Jupyter Notebook que compara prompts BASE vs FAST e incluye un ejemplo adicional de **One-shot Prompting**. El objetivo es demostrar cómo las técnicas de ingeniería de prompts mejoran la eficacia, reducen la latencia y permiten obtener resultados de mayor calidad.

---

## 🎯 Introducción
### Problema
Generar prompts claros y efectivos suele ser un desafío: las salidas de los modelos tienden a ser genéricas, poco concisas y costosas en términos de tokens y tiempo. Esto impacta negativamente en la productividad y en la calidad final, tanto en texto como en imágenes.

### Relevancia
Optimizar los prompts es crucial para reducir costos, aumentar la claridad de las respuestas y lograr resultados listos para usar en contextos profesionales (por ejemplo, un CV o un banner de LinkedIn).

---

## 💡 Propuesta de solución
Diseñar plantillas de prompts optimizadas que incorporen:  
- Variables (objetivo, audiencia, tono, formato, restricciones).  
- Ejemplos (One-shot) para estandarizar estilo.  
- Restricciones duras que guíen al modelo hacia salidas más útiles.  

La solución se implementa en un **notebook Jupyter** donde se comparan resultados BASE vs FAST, mostrando métricas de tokens, latencia y outputs.

---

## ✅ Justificación de viabilidad
- **Técnica:** el proyecto se desarrolla en Python y Jupyter Notebook, con `MOCK_MODE` para simular salidas.  
- **Económica:** no requiere llamadas a la API (0 costo). Si se quisiera usar en un entorno real, basta con desactivar `MOCK_MODE` y configurar la clave de OpenAI o usar una herramienta de imagen gratuita (ej. Nightcafe).  
- **Temporal:** el alcance es acotado y factible de realizar en una semana.

---

## 🎯 Objetivos
- Comprender y aplicar técnicas de **Fast Prompting** (Zero-shot, One-shot, Few-shot).  
- Comparar resultados en texto e imagen, midiendo tokens y latencia.  
- Presentar un prototipo claro y reproducible.  
- Reflexionar sobre ventajas y limitaciones de la técnica.

---

## 🛠️ Metodología
1. Definir prompts BASE (zero-shot) y FAST (optimizados).  
2. Implementar pruebas en dos escenarios: **texto–texto** y **texto–imagen**.  
3. Añadir un ejemplo de **One-shot** para reforzar el formato esperado.  
4. Comparar resultados (outputs + métricas).  
5. Documentar hallazgos en la notebook.  

---

## ⚙️ Herramientas y tecnologías
- **Python 3.10+**  
- **Jupyter Notebook**  
- **Fast Prompting (Zero-shot, One-shot, Few-shot/FAST)**  
- **Nightcafe** (para generar imagen gratuita con el prompt definido, sin necesidad de API)  
- **MOCK_MODE=True** → simula resultados en entorno local sin costo  

---

## 💻 Implementación
La implementación se encuentra en `notebooks/fast_prompting_poc.ipynb`.  
Casos incluidos:  
- **Caso A (Texto→Texto):** comparación de CV base vs fast.  
- **Caso B (Texto→Imagen):** comparación de prompt base vs fast para un banner minimalista.  
- **Caso C (One-shot):** reescritura de CV siguiendo un ejemplo guía.

En cada caso se muestran métricas de tokens, latencia y resultados.

Además, se incluye el prompt utilizado en **Nightcafe** para la generación de la imagen final, junto con la imagen en `outputs/banner_resultado.png`.

---

## 📊 Resultados
- **Texto→Texto:** el prompt FAST produce bullets más concisos, con métricas y formato profesional, mientras que el BASE genera descripciones genéricas.  
- **Texto→Imagen:** el FAST delimita estilo y restricciones visuales, evitando errores comunes como texto incrustado en la imagen.  
- **One-shot:** permite estandarizar el estilo con un solo ejemplo, mejorando consistencia.

En general, **Fast Prompting reduce retrabajo, mejora claridad y baja la latencia**.

---

## 📝 Conclusiones
- Los objetivos se cumplieron: se mostró una POC clara y funcional.  
- Fast Prompting demuestra ser más eficaz y eficiente que los prompts base.  
- El uso de MOCK_MODE permitió probar la lógica sin costo, y se dejó lista la configuración para migrar a un entorno real con APIs.  
- Se comprobó que la técnica es factible y de gran valor en aplicaciones prácticas como CVs y material gráfico.  

---

## 📚 Referencias
- [Documentación de OpenAI](https://platform.openai.com/docs/)  
- [Nightcafe Studio](https://creator.nightcafe.studio/)  
- Material pregrabado del curso: *Diplomatura en IA — Generación de Prompts*.  
