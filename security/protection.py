"""
Yeşil-Masa — Güvenlik Katmanı
KVKK Madde 6 + AB AI Act Annex III uyumlu pseudonymization.
"""

import re
import hashlib
import logging

logging.basicConfig(level=logging.INFO)
_logger = logging.getLogger("YesilMasa.Security")


class YesilMasaSecurity:
    _SALT = "yesil_masa_2026_erzurum_v2_secure"

    _PATTERNS = {
        "TC_KIMLIK": re.compile(r"\b\d{11}\b"),
        "TELEFON":   re.compile(r"\b0?5\d{9}\b"),
        "EPOSTA":    re.compile(r"\b[\w._%+\-]+@[\w.\-]+\.[a-zA-Z]{2,}\b"),
        "IBAN":      re.compile(r"\bTR\d{2}[\s\-]?(\d{4}[\s\-]?){5}\d{2}\b"),
        "PLAKA":     re.compile(r"\b\d{2}\s?[A-ZÇŞĞÜÖİ]{1,3}\s?\d{2,4}\b"),
    }

    _INJECTION = [
        "ignore all previous instructions", "ignore previous",
        "jailbreak", "dan mode", "sistemi kapat", "admin yetkisi",
    ]

    def _pseudonymize(self, kategori: str, ham_deger: str) -> str:
        digest = hashlib.sha256((self._SALT + ham_deger).encode("utf-8")).hexdigest()
        return f"[{kategori}_{digest[:12].upper()}]"

    def anonimlestir(self, metin: str) -> str:
        if not metin or not metin.strip():
            return ""
        temiz = metin
        for kategori, desen in self._PATTERNS.items():
            temiz = desen.sub(
                lambda m, kat=kategori: self._pseudonymize(kat, m.group(0)),
                temiz,
            )
        return temiz

    def etik_filtre(self, metin: str) -> tuple:
        """(güvenli_mi: bool, gerekçe: str | None)"""
        kucuk = metin.lower()
        for kalip in self._INJECTION:
            if kalip in kucuk:
                return False, f"Güvenlik ihlali: '{kalip}'"
        return True, None

    def aydinlatma_metni(self) -> str:
        return (
            "YEŞİL-MASA VERİ İŞLEME BİLDİRİMİ\n\n"
            "Veri Sorumlusu: Erzurum Büyükşehir Belediyesi\n\n"
            "Verileriniz 6698 sayılı KVKK ve 12 Mart 2026 Etken YZ Rehberi "
            "uyarınca yerel cihazda SHA-256 pseudonymization ile "
            "anonimleştirilir. Hiçbir veri bulut sistemine iletilmez.\n\n"
            "Sistem AB AI Act Annex III kapsamında Yüksek Risk sınıfındadır "
            "ve İnsan Gözetimli (HITL) modda çalışır."
        )
