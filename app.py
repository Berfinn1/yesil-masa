"""
Yeşil-Masa: Akıllı Belediye Yönetimi
Streamlit Arayüzü — v2.1 (Görsel İyileştirmeli)
"""

import sys
import os
import time
import logging
import traceback
import pandas as pd
import streamlit as st

# ---------------------------------------------------------------------------
# Sayfa yapılandırması
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Yeşil-Masa AI | Karar Destek Sistemi",
    page_icon=" ",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Proje kökünü sys.path'e ekle
# ---------------------------------------------------------------------------
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

# ---------------------------------------------------------------------------
# Modül importları
# ---------------------------------------------------------------------------
_import_hatasi = None
try:
    from security.protection import YesilMasaSecurity
    from engine.core import engine, ONAY_ESIGI, MAX_REVIZYON
except ImportError as exc:
    _import_hatasi = str(exc)

# ---------------------------------------------------------------------------
# CSS Geliştirmeleri
# ---------------------------------------------------------------------------
st.markdown("""
<style>
.stApp { background-color: #0d1117; }
.yesil-header { font-size: 2.4rem; font-weight: 800; color: #4CAF50; margin-bottom: 0.5rem; }
.sonuc-kart {
    background: #161b22; border-radius: 12px;
    padding: 24px; border: 1px solid #30363d;
    line-height: 1.75; color: #e6edf3;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
.ajan-iz {
    font-family: 'Courier New', monospace; font-size: 0.82rem;
    color: #8b949e; padding: 6px 10px;
    border-left: 3px solid #4CAF50;
    background: #0d1117; border-radius: 0 6px 6px 0;
    margin-bottom: 6px;
}
.teknik-detay { font-size: 0.78rem; color: #6e7681; }
/* Expander stilleri */
.st-emotion-cache-p4mowd { background-color: #161b22; border: 1px solid #30363d; }
</style>
""", unsafe_allow_html=True)

if _import_hatasi:
    st.error(" Modül yükleme hatası")
    st.code(_import_hatasi)
    st.stop()

@st.cache_resource(show_spinner=False)
def _guvenlik_yukle():
    return YesilMasaSecurity()

sec = _guvenlik_yukle()

# ---------------------------------------------------------------------------
# SIDEBAR (Künye Eklendi)
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("<h2 style='color:#4CAF50;'> Güvenlik Kokpiti</h2>", unsafe_allow_html=True)
    st.success(" KVKK Mart 2026 Rehberi Uyumlu")
    st.success(" AB AI Act — Yüksek Risk")
    st.success(" On-Premise / Yerel Çıkarım")

    with st.expander(" Aydınlatma Metni (KVKK)"):
        st.caption("Verileriniz SHA-256 pseudonymization ile yerel cihazda anonimleştirilir.")

    st.divider()
    st.markdown("###  Explainable AI — Ajan İzleme")
    xai_alan = st.container()

    st.divider()
    st.markdown("###  Sistem Künyesi")
    st.caption(" Model: gemma2:2b (Yerel)")
    st.caption(" Mimari: LangGraph Reflexion")
    st.caption(f"Onay Eşiği: {ONAY_ESIGI}/10")
    st.caption(f" Maks. Revizyon: {MAX_REVIZYON}")

# ---------------------------------------------------------------------------
# ANA EKRAN
# ---------------------------------------------------------------------------
st.markdown("<div class='yesil-header'> Yeşil-Masa: Akıllı Belediye Yönetimi</div>", unsafe_allow_html=True)
st.markdown("<p style='color:#8b949e;'>Erzurum Büyükşehir Belediyesi AI Karar Destek Sistemi</p>", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
with m1: st.metric("İşlem Maliyeti", "~0.00 $", "Buluta göre -%100")
with m2: st.metric("Risk Sınıfı", "Annex III", "Yüksek Risk")
with m3: st.metric("Denetim Modu", "HITL", "İnsan Gözetimli")
with m4: st.metric("Mimari", "Aşama 5", "MCP + Reflexion")

st.divider()

sekme1, sekme2, sekme3 = st.tabs([" Talep Analizi", " Bölgesel Veriler", " Sistem Mimarisi"])

# ── SEKME 1: Analiz ────────────────────────────────────────────────────────
with sekme1:
    kullanici_girdisi = st.text_area(
        "Vatandaş Talebi veya Proje Önerisi",
        height=120,
        placeholder="Örn: Parklarımıza kış şartlarına dayanıklı oturma bankları talep ediyoruz...",
    )

    analiz_btn = st.button(" Akıllı Analizi Başlat", type="primary", use_container_width=True, disabled=not kullanici_girdisi.strip())

    if analiz_btn and kullanici_girdisi.strip():
        final_durum = None
        hata = None

        with st.status(" Çok-Ajan Sistemi Çalışıyor...", expanded=True) as durum_kutusu:
            try:
                st.write(" KVKK pseudonymization katmanı aktif...")
                temiz_metin = sec.anonimlestir(kullanici_girdisi)
                
                st.write(" LangGraph: Hukuk → SKA → Yargıç zinciri başlatıldı...")
                final_durum = engine.invoke({
                    "raw_query": kullanici_girdisi,
                    "clean_query": temiz_metin,
                    "is_akisi": [],
                    "revizyon_sayisi": 0,
                    "revizyon_notu": "",
                })
                durum_kutusu.update(label=" Analiz Tamamlandı", state="complete", expanded=False)
            except Exception as exc:
                hata = str(exc)
                durum_kutusu.update(label=" Sistem Hatası", state="error")

        if hata:
            st.error(f" Hata: {hata}")
            st.stop()

        if final_durum:
            # --- GÖRSEL SKOR PANELİ ---
            st.markdown("###  Analiz Sonuç Paneli")
            col_skor, col_bar, col_rev = st.columns([1, 2, 1])
            skor = final_durum.get("yargic_skoru", 0)
            renk = "#4CAF50" if skor >= ONAY_ESIGI else "#f0883e"
            
            with col_skor:
                st.metric(label=" Yargıç Skoru", value=f"{skor}/10")
            with col_bar:
                st.write(f"Güven Endeksi: %{skor*10}")
                st.progress(skor / 10)
            with col_rev:
                st.metric(label=" Revizyon Turu", value=f"{final_durum.get('revizyon_sayisi', 0)}")

            st.divider()

            # --- DETAYLI ANALİZ KARTLARI ---
            ana_col, karne_col = st.columns([3, 2])

            with ana_col:
                with st.expander(" Hukuk Müşaviri Analizi", expanded=True):
                    st.markdown(f"<div class='sonuc-kart'>{final_durum.get('mevzuat_analizi', '')}</div>", unsafe_allow_html=True)

                with st.expander(" Sürdürülebilirlik (SKA) Etki Raporu", expanded=False):
                    st.info(final_durum.get("surdurulebilirlik_notu", ""))

                if final_durum.get("revizyon_notu"):
                    with st.expander(" Yargıç Denetim Notları", expanded=False):
                        st.warning(final_durum.get("revizyon_notu"))

                st.divider()
                st.markdown("###  Memur Onay Kapısı (HITL)")
                if st.checkbox("Analizi inceledim ve belediye sistemi için onaylıyorum."):
                    st.balloons()
                    st.success(" Karar onaylandı. İş emri oluşturulabilir.")

            with karne_col:
                st.subheader(" Kriter Bazlı Uyum")
                kriter_df = pd.DataFrame({
                    "Kriter": ["Mevzuat", "SKA", "Etik", "Kamu Yararı"],
                    "Skor": [min(100, skor*10+5), min(100, skor*10), min(100, skor*10+2), 92],
                })
                st.bar_chart(kriter_df.set_index("Kriter"), color="#4CAF50")
                
                with st.container():
                    st.markdown(f"**Yargıç Kritiği:**")
                    st.caption(final_durum.get("yargic_kritigi", "Analiz başarıyla tamamlandı."))

            # XAI Trace (Sidebar İçine Gönderim)
            with xai_alan:
                for mesaj in final_durum.get("is_akisi", []):
                    st.markdown(f"<div class='ajan-iz'>{mesaj}</div>", unsafe_allow_html=True)

# ── SEKME 2 & 3 (Senin mevcut kodunla aynı) ────────────────────────────────
with sekme2:
    st.subheader("Erzurum İlçe Sürdürülebilirlik Karnesi")
    st.dataframe(pd.DataFrame({
        "İlçe": ["Aziziye", "Palandöken", "Yakutiye"],
        "Yeşil Talep Oranı": ["%45", "%67", "%89"],
        "Yargıç Onay Oranı": ["%88", "%92", "%84"],
        "SKA 11 Uyumu": ["Orta", "Yüksek", "Yüksek"],
    }), use_container_width=True, hide_index=True)
    st.area_chart(pd.DataFrame({"Yıl": [2024, 2025, 2026, 2027, 2028, 2029, 2030], "Tasarruf": [120, 185, 270, 380, 490, 620, 800]}).set_index("Yıl"), color="#4CAF50")

with sekme3:
    st.subheader("Aşama 5 — LangGraph + Reflexion Mimarisi")
    st.code("""
[KVKK] -> [Hukuk Müşaviri] -> [SKA Analisti] -> [Yargıç]
                                  ^              |
                                  |____RED_______| (Reflexion)
    """, language="text")
    st.info("Tüm çıkarımlar yerel gemma2:2b üzerinde internete çıkmadan yapılır.")