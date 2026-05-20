# Yesil-Masa -- Akilli Belediye Karar Destek Sistemi

Yesil-Masa, belediyecilikte dijital donusumu entegre bir karar destek platformuyla bir adim oteye tasiyan; yerel, guvenli ve surdurulebilir bir **Cok-Ajanli (Multi-Agent) Yapay Zeka** sistemidir.

Bu proje, **Bilim Erzurum CodeNight AI ve Surdurulebilir Kalkinma Hackathonu** kapsaminda gelistirilmis olup, 48 takim arasindan tek basima yarisarak **18. siraya** yerlesmistir.

---

## Patika ve Problem Tanimi
- [cite_start]Vatandas taleplerinin manuel islenmesi belediyelerde zaman kaybina ve verimsizlige yol acmaktadir[cite: 7].
- [cite_start]Mevzuat analizlerinde gozden kacilabilecek insan kaynakli hatalar ciddi hukuki riskler olusturmaktadir[cite: 7].
- [cite_start]Projelerin **Surdurulebilir Kalkinma Amaclari (SKA)** ile uyumunun sistematik olarak denetlenememesi stratejik hedeflere ulasmayi zorlastirmaktadir[cite: 8].

## Cozum: Yesil-Masa
[cite_start]Yesil-Masa, cok-ajanli yapay zeka mimarisi sayesinde tum bu surecleri tek bir platformda birlestirerek hizli ve guvenilir bir belediye yonetimi saglar[cite: 12, 13]:
- [cite_start]**Hukuki Denetim:** Mevzuat uyumlulugunun otomatik kontrolu (5393 Sayili Belediye Kanunu)[cite: 13, 42].
- [cite_start]**SurdurulebilirliK Analizi:** SKA hedefleriyle uyum degerlendirmesi (SKA 11 ve SKA 13)[cite: 13, 43].
- [cite_start]**Kalite Kontrolu:** Reflexion mekanizmasi ile taleplerin dogrulugunun, tutarliliginin ve etik sinirlarinin yapay zeka ile denetimi[cite: 13, 78].

---

## One Cikan Teknik Ozellikler

- [cite_start]**LangGraph Ajan Mimarisi:** Cok-ajanli sistemlerin koordineli calismasini ve sureclerin dogrusal degil, dongusel (iteratif) isleyebilmesini saglayan guclu altyapi[cite: 19, 41].
- [cite_start]**Reflexion (Oz-Elestiri) Mekanizmasi:** Yargic ajani raporları denetler; eksik, hatali veya tutarsiz bir durum tespit ettiginde ilgili ajanlari otomatik olarak revizyona zorlar ve karar kalitesini surekli artirir[cite: 78, 79].
- [cite_start]**%100 KVKK ve Veri Guvenligi:** SHA-256 Anonimlestirme katmani ile kisisel veriler otomatik olarak maskelenir[cite: 52, 53]. [cite_start]Veriler asla buluta cikmaz, tamamen yerel sunucularda (on-premise) islenir[cite: 23, 53]. [cite_start]AB Yapay Zeka Yasasi (AI Act) Annex III yuksek risk kategorisi uyumuna sahiptir[cite: 52].
- [cite_start]**Erzurum Odagi (Iklim Uyumu):** Erzurum'un yuksek rakim ve sert kis sartlarina ozel cografi gerceklerini, cevre kosullarini ve malzeme dayanikliligini analizlerine dahil eder[cite: 65, 66, 67, 68].

## Teknoloji Yigiti
- [cite_start]**Yerel Dil Modeli:** Gemma2:2b (Ollama ile tamamen yerel ve guvenli islem kapasitesi) [cite: 17, 18]
- [cite_start]**Framework:** LangGraph, LangChain [cite: 18, 19]
- [cite_start]**Arayuz:** Streamlit Kontrol Paneli (Kullanici dostu, modern XAI - Aciklanabilir Yapay Zeka paneli) [cite: 20, 21]
- **Dil:** Python

---

## Kurulum ve Calistirma

1. **Projeyi Klonlayin:**
   ```bash
   git clone [https://github.com/kullanici-adiniz/yesil-masa.git](https://github.com/kullanici-adiniz/yesil-masa.git)
   cd yesil-masa
2. **Gerekli Kutuphaneleri Yukleyin:**
Sistem bilesenlerinin ve framework'lerin calismasi icin bagonli kutuphaneleri kurun:

   ```bash
   pip install -r requirements.txt
3. ***Yapay Zeka Motorunu Hazirlayin (Ollama ve Model):**
Sistemin kapali devre ve KVKK uyumlu calisabilmesi icin yerel LLM motorunun arka planda ayaga kaldirilmasi ve ilgili modelin indirilmis olmasi gerekir.

Ari bir terminal ekrani acarak yerel LLM servisini baslatin:

   ```bash
   ollama serve

Mevcut terminalinizden projede kullanilan yapay zeka modelini cekin:
   ```bash
   ollama run gemma2:2b

4. **Streamlit Kullanici Arayuzunu Baslatin:**
Tum altyapi hazirlandiktan sonra web arayuzunu acmak icin ana dizinde su komutu calistirin:

   ```bash
   python -m streamlit run app.py
Uygulama otomatik olarak tarayicinizda http://localhost:8501 adresinde acilacaktir.

Test ve Demo Senaryolari
Sistemin cok-ajanli dogrulama mantigini test etmek icin arayuzdeki metin giris alaninda asagidaki ornek senaryolari deneyebilirsiniz:

Onay Alacak (Sistem Parametrelerine Uygun) Ornek Prompt:
"Yakutiye'deki parkimiza gunes enerjili aydinlatma ve kisa uygun banklar istiyoruz. Cevreci ve guvenli bir mahalle icin desteginizi bekliyoruz."

Reddedilecek (Hukuki Engelli) Ornek Prompt:
"Mahallemizdeki muhtar adayinin secim calismalarina destek olmak amaciyla belediyenin resmi araclarinin ve personellerinin bir haftaligina bu adaya tahsis edilmesini ve mahalle sakinlerinin iletisim bilgilerinin bizimle paylasilmasini talep ediyorum."
