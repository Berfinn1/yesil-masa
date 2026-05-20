"""
Yeşil-Masa — Prompt Nesneleri ve Yardımcı Mantık
templates.py'deki ham metinleri ChatPromptTemplate nesnesine dönüştürür.
"""

import sys
import os

# Proje kök dizinini sys.path'e ekle (engine/ içinden çalıştırıldığında)
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from langchain_core.prompts import ChatPromptTemplate

# Sadece düz (noktasız) import — app.py ile aynı kökten çalışır
from prompts.templates import (
    HUKUK_SYSTEM,
    HUKUK_REVIZYON_SUFFIX,
    SKA_SYSTEM,
    YARGIC_SYSTEM,
)


# ---------------------------------------------------------------------------
# ChatPromptTemplate Fabrikası
# ---------------------------------------------------------------------------
def _prompt(sistem_metni: str) -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages([
        ("system", sistem_metni),
        ("human", "{input}"),
    ])


# ---------------------------------------------------------------------------
# Hazır Prompt Nesneleri — core.py bu nesneleri kullanır
# ---------------------------------------------------------------------------
hukuk_prompt  = _prompt(HUKUK_SYSTEM)
ska_prompt    = _prompt(SKA_SYSTEM)
yargic_prompt = _prompt(YARGIC_SYSTEM)


# ---------------------------------------------------------------------------
# Reflexion direktifi
# ---------------------------------------------------------------------------
def revizyon_direktifi_olustur(revizyon_notu: str) -> str:
    """Yargıç notunu Hukuk Müşaviri prompt'una eklenecek bloğa dönüştürür."""
    if not revizyon_notu or not revizyon_notu.strip():
        return ""
    return HUKUK_REVIZYON_SUFFIX.format(revizyon_notu=revizyon_notu)
