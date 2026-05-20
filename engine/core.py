"""
Yeşil-Masa — LangGraph Durum Makinesi
Aşama 5: MCP-Compliant Multi-Agent + Judge + Reflexion
"""

import re
import sys
import os
import operator
from typing import TypedDict, List, Annotated, Literal

from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama

# Proje kökünü path'e ekle
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

# Prompt nesneleri logic.py'den gelir (templates.py'den DEĞİL)
from engine.logic import hukuk_prompt, ska_prompt, yargic_prompt, revizyon_direktifi_olustur

# ---------------------------------------------------------------------------
# Sabitler
# ---------------------------------------------------------------------------
ONAY_ESIGI  = 7
MAX_REVIZYON = 3

# ---------------------------------------------------------------------------
# MCP State Şeması
# ---------------------------------------------------------------------------
class McpState(TypedDict, total=False):
    raw_query:             str
    clean_query:           str
    mevzuat_analizi:       str
    surdurulebilirlik_notu: str
    yargic_skoru:          int
    yargic_kritigi:        str
    revizyon_notu:         str
    revizyon_sayisi:       int
    is_akisi:              Annotated[List[str], operator.add]

# ---------------------------------------------------------------------------
# Yerel Model (Veri Egemenliği)
# ---------------------------------------------------------------------------
llm = ChatOllama(
    model="gemma2:2b", 
    temperature=0.1, 
    timeout=45
)
# ---------------------------------------------------------------------------
# Yardımcı: Skor ayrıştırma
# ---------------------------------------------------------------------------
def _skoru_ayristir(metin: str) -> int:
    eslesme = re.search(r"skor\s*:\s*(\d+)", metin, re.IGNORECASE)
    if eslesme:
        return max(0, min(10, int(eslesme.group(1))))
    # Fallback: ONAY kelimesi varsa 8, yoksa 4
    return 8 if "ONAY" in metin.upper() else 4

# ---------------------------------------------------------------------------
# Düğümler
# ---------------------------------------------------------------------------
def node_hukuk_musaviri(state: McpState) -> dict:
    girdi = state.get("clean_query", "")
    revizyon = state.get("revizyon_notu", "")
    if revizyon:
        girdi += revizyon_direktifi_olustur(revizyon)
    resp = (hukuk_prompt | llm).invoke({"input": girdi})
    return {
        "mevzuat_analizi": resp.content,
        "is_akisi": [" Hukuk Müşaviri: Mevzuat analizi tamamlandı."],
    }

def node_ska_analisti(state: McpState) -> dict:
    resp = (ska_prompt | llm).invoke({"input": state.get("clean_query", "")})
    return {
        "surdurulebilirlik_notu": resp.content,
        "is_akisi": [" SKA Analisti: Sürdürülebilirlik karnesi oluşturuldu."],
    }

def node_yargic_denetimi(state: McpState) -> dict:
    girdi = (
        f"HUKUK ANALİZİ:\n{state.get('mevzuat_analizi', '')}\n\n"
        f"SKA RAPORU:\n{state.get('surdurulebilirlik_notu', '')}"
    )
    resp   = (yargic_prompt | llm).invoke({"input": girdi})
    skor   = _skoru_ayristir(resp.content)
    rev_no = state.get("revizyon_sayisi", 0) + 1
    durum  = "ONAY" if skor >= ONAY_ESIGI else "RED — Reflexion tetiklendi"
    return {
        "yargic_skoru":    skor,
        "yargic_kritigi":  resp.content,
        "revizyon_notu":   resp.content if skor < ONAY_ESIGI else "",
        "revizyon_sayisi": rev_no,
        "is_akisi": [f" Yargıç: Skor {skor}/10 | {durum}"],
    }

# ---------------------------------------------------------------------------
# Reflexion Router
# ---------------------------------------------------------------------------
def router_reflexion(state: McpState) -> Literal["hukuk", "__end__"]:
    if state.get("yargic_skoru", 0) < ONAY_ESIGI and state.get("revizyon_sayisi", 0) < MAX_REVIZYON:
        return "hukuk"
    return END

# ---------------------------------------------------------------------------
# Graph
# ---------------------------------------------------------------------------
workflow = StateGraph(McpState)
workflow.add_node("hukuk",  node_hukuk_musaviri)
workflow.add_node("ska",    node_ska_analisti)
workflow.add_node("yargic", node_yargic_denetimi)
workflow.add_edge(START,    "hukuk")
workflow.add_edge("hukuk",  "ska")
workflow.add_edge("ska",    "yargic")
workflow.add_conditional_edges("yargic", router_reflexion)

engine = workflow.compile()
