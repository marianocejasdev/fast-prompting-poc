# -*- coding: utf-8 -*-
"""
Utilidades para la POC de Fast Prompting.
- MOCK_MODE: ejecuta sin APIs externas (ideal demo).
- Conteo de "tokens" muy aproximado por cantidad de palabras.
"""
from __future__ import annotations
import time, hashlib
from dataclasses import dataclass
from typing import Dict

MOCK_MODE: bool = True  # Cambiar a False si conectás una API real

@dataclass
class Result:
    output: str
    tokens_in: int
    tokens_out: int
    latency_s: float
    model: str
    cached: bool = False

_cache: Dict[str, Result] = {}

def _approx_tokens(text: str) -> int:
    # Aproximación naive: tokens ≈ palabras
    return max(1, int(len(text.split()) * 1.0))

def _mock_llm_response(prompt: str, kind: str) -> str:
    # Detección simple de "FAST" vs "BASE"
    is_fast = ("FAST" in prompt) or ("One-shot" in prompt) or ("ONE-SHOT" in prompt)
    if kind == "text":
        if is_fast:
            return (
                "- Implementé una landing SPA con semántica accesible.
"
                "- Mejoré la performance (LCP -30%) usando imágenes WebP y fuentes WOFF2.
"
                "- Documenté componentes (BEM/SCSS) y pruebas básicas."
            )
        else:
            return (
                "- Desarrollé páginas web con HTML, CSS y JavaScript.
"
                "- Realicé optimizaciones ligeras de assets e imágenes.
"
                "- Colaboré con el equipo para cumplir objetivos."
            )
    # kind == "image"
    if is_fast:
        return (
            "Banner minimalista: notebook centrada, UI sutil, fondo claro, "
            "composición pensada para texto superior; sin texto incrustado."
        )
    return (
        "Ilustración profesional con notebook, código visible, fondo claro, "
        "espacio para texto; estilo minimalista."
    )

def call_text_model(prompt: str, model: str = "gpt-4o-mini", use_cache: bool = True) -> Result:
    key = hashlib.sha256((model + prompt).encode("utf-8")).hexdigest()
    if use_cache and key in _cache:
        r = _cache[key]
        return Result(r.output, r.tokens_in, r.tokens_out, r.latency_s, r.model, cached=True)

    t0 = time.time()
    if MOCK_MODE:
        output = _mock_llm_response(prompt, "text")
        time.sleep(0.05)
    else:
        # TODO: llamada real a API si la habilitás
        output = "(Respuesta de API aquí)"
    latency = time.time() - t0
    tokens_in = _approx_tokens(prompt)
    tokens_out = _approx_tokens(output)
    res = Result(output, tokens_in, tokens_out, latency, model)
    _cache[key] = res
    return res

def call_image_model(prompt: str, model: str = "gpt-image-1") -> Result:
    t0 = time.time()
    if MOCK_MODE:
        output = _mock_llm_response(prompt, "image")
        time.sleep(0.04)
    else:
        # TODO: llamada real a API de imágenes si la habilitás
        output = "(URL o base64 de imagen)"
    latency = time.time() - t0
    tokens_in = _approx_tokens(prompt)
    tokens_out = _approx_tokens(output)
    return Result(output, tokens_in, tokens_out, latency, model)
