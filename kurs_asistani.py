import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Sayfa Yapılandırması
st.set_page_config(page_title="Sürücü Kursu Gelişmiş YZ Paneli", page_icon="📊", layout="wide")

# ŞİFRE KORUMASI (Giriş Ekranı)
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

def check_password():
    if st.session_state["password_input"] == "kurs123": # Giriş şifreniz: kurs123
        st.session_state["authenticated"] = True
    else:
        st.error("❌ Hatalı Şifre! Lütfen tekrar deneyin.")

if not st.session_state["authenticated"]:
    st.title("🔒 Sürücü Kursu YZ Paneli Girişi")
    st.text_input("Sistem Giriş Şifresini Yazın:", type="password", key="password_input", on_change=check_password)
    st.stop()

# 1. YAPAY ZEKAYI EĞİTMEK İÇİN GELİŞMİŞ OTOMATİK VERİ ÜRETECİ (Şeffaf Kriterler)
veri_listesi = []
for park in [3, 5, 8, 10]:
    for yokus in [3, 5, 8, 10]:
        for ayna in [3, 5, 8, 10]:
            for stop in [0, 1, 3, 5]:
                for simulator in [40, 70, 90]:
                    for heyecan in [1, 2, 3]: # 1: Rahat, 2: Orta, 3: Aşırı Panik
                        # Detaylı Yapay Zeka Mantığı:
                        if park >= 6 and yokus >= 6 and ayna >= 6 and stop <= 1 and simulator >= 70 and heyecan <= 2:
                            sonuc = 1
                        else:
                            sonuc = 0
                        veri_listesi.append([park, yokus, ayna, stop, simulator, heyecan, sonuc])

df = pd.DataFrame(veri_listesi, columns=['park', 'yokus', 'ayna', 'stop', 'simulator', 'heyecan', 'sinav_sonucu'])
X = df[['park', 'yokus', 'ayna', 'stop', 'simulator', 'heyecan']]
y = df['sinav_sonucu']

@st.cache_resource
def modeli_egit():
    model = RandomForestClassifier(random_state=42)
    model.fit(X, y)
    return model

yapay_zekam = modeli_egit()

# 2. GELİŞMİŞ WEB PANELİ TASARIMI
st.title("📊 Gelişmiş Sürücü Kursu Yapay Zeka Asistanı")
st.write("Aday analizlerini şeffaf kriterlerle yapın, sınav kalma maliyetlerini sıfırlayın.")
st.write("---")

# Yan Panel (Aday Kimlik Bilgileri)
st.sidebar.header("📋 Aday Genel Bilgileri")
aday_isim = st.sidebar.text_input("Aday Adı Soyadı", "Ahmet Yılmaz")
aday_yas = st.sidebar.slider("Adayın Yaşı", 18, 70, 25)
ders_saati = st.sidebar.number_input("Şu Ana Kadar Aldığı Toplam Ders Saati", min_value=0, max_value=50, value=12)

# Ana Panel Girişleri
st.subheader("🚗 Direksiyon Hocası Değerlendirme Kriterleri")
col1, col2 = st.columns(2)

with col1:
    park_puan = st.slider("Paralel Park Puanı (1-10)", 1, 10, 7)
    yokus_puan = st.slider("Yokuş Kalkış Puanı (1-10)", 1, 10, 8)
    ayna_puan = st.slider("Ayna ve Şerit Kontrol Puanı (1-10)", 1, 10, 7)

with col2:
    simulator_skoru = st.slider("Ön Simülatör Başarı Skoru (0-100)", 0, 100, 75)
    stop_sayisi = st.number_input("Son Dersteki Stop Ettirme Sayısı", min_value=0, max_value=20, value=1)
    heyecan_durumu = st.selectbox("Adayın Direksiyon Başındaki Heyecan Seviyesi", 
                                  options=[1, 2, 3], 
                                  format_func=lambda x: "🟢 Rahat / Kendinden Emin" if x==1 else ("🟡 Hafif Heyecanlı" if x==2 else "🔴 Aşırı Panik / Kararsız"))

st.write("---")

# Hesaplama Mekanizması
if st.button("Şeffaf Yapay Zeka Analizini Başlat 🧠"):
    yeni_aday = pd.DataFrame({
        'park': [park_puan], 'yokus': [yokus_puan], 'ayna': [ayna_puan],
        'stop': [stop_sayisi], 'simulator': [simulator_skoru], 'heyecan': [heyecan_durumu]
    })
    
    tahmin = yapay_zekam.predict(yeni_aday)
    ihtimaller = yapay_zekam.predict_proba(yeni_aday)
    gecme_sansı = ihtimaller * 100
    
    # 3. ŞEFFAF VE AYRINTILI SONUÇ EKRANI
    st.subheader(f"🔍 Yapay Zeka Detaylı Analiz Raporu: {aday_isim}")
    
    m1, m2, m3 = st.columns(3)
    m1.metric(label="Sınavı Tek Seferde Geçme İhtimali", value=f"%{gecme_sansı:.1f}")
    m2.metric(label="Aday Yaş Grubu Etkisi", value="Normal Risk" if aday_yas < 45 else "Yüksek Dikkat")
    m3.metric(label="Mevcut Ders Saati Yeterliliği", value="Yeterli" if ders_saati >= 10 else "Yetersiz (Ek Ders Gerekebilir)")
    
    if tahmin == 1:
        st.success("✅ **Yapay Zeka Onayı:** Adayın sınavı geçme ihtimali yüksek. Resmi sınav listesine eklenebilir.")
        st.balloons()
    else:
        st.error("❌ **Yapay Zeka Uyarısı:** Adayın sınavdan kalma riski çok yüksek! Sınava girmesi durumunda kursunuza ek dosya/mesai maliyeti doğacaktır.")
        
        # Şeffaf Risk Analizi Tablosu
        st.subheader("💡 Şeffaf Eksik Analizi & Kurs Maliyeti Optimizasyonu")
        
        if park_puan < 6:
            st.warning("⚠️ **Paralel Park Riski:** Aday dubalara çarpma eğiliminde. Sınava girmeden önce sonraki ders saatinin 45 dakikasını sadece dubaya park etmeye ayırın.")
        if yokus_puan < 6:
            st.warning("⚠️ **Yokuş Kalkış Riski:** Aday aracı geri kaçırıyor. Yakıt tasarrufu için akan trafiğe çıkarmadan önce rampa simülasyonu yaptırın.")
        if stop_sayisi > 1:
            st.warning(f"⚠️ **Debriyaj Sorunu:** Son derste {stop_sayisi} kez stop edilmiş. Sınavda 2 stop doğrudan kalma sebebidir. Kalkış pratiği şart.")
        if simulator_skoru < 70:
            st.info("ℹ️ **Simülatör Desteği:** Gerçek araç yakıtını harcamak yerine, adayı 2 saat ücretsiz olarak ön simülatör cihazına oturtun.")
        if heyecan_durumu == 3:
            st.error("🔴 **Psikolojik Faktör:** Aday kuralları bilse de aşırı panik yapıyor. Sınav günü hoca değişikliği yapmayın, tanıdığı eğitmenle sınava girmesini sağlayın.")

st.sidebar.write("---")
if st.sidebar.button("Güvenli Çıkış Yap"):
    st.session_state["authenticated"] = False
    st.rerun()
