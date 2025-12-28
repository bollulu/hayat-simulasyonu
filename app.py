import streamlit as st
import random

# Sayfa Ayarları
st.set_page_config(page_title="Hayat Simülatörü", page_icon="🌱")

# Oyun Durumu Başlatma (Session State)
if 'game_state' not in st.session_state:
    st.session_state.update({
        'yas': 0, 'para': 100, 'saglik': 100, 
        'mutluluk': 100, 'zeka': 50, 'meslek': "Bebek",
        'log': ["Hayata gözlerini açtın!"], 'bitti': False
    })

def yil_atla(aksiyon=None):
    s = st.session_state
    s.yas += 1
    
    # Aksiyon Sonuçları
    if aksiyon == "Ders Çalış":
        s.zeka += 10; s.mutluluk -= 5; s.log.append(f"{s.yas} Yaş: Çok ders çalıştın.")
    elif aksiyon == "Oyun Oyna":
        s.mutluluk += 10; s.para -= 20; s.log.append(f"{s.yas} Yaş: Bütün gün oyun oynadın.")
    elif aksiyon == "Çalış":
        kazanc = 5000 if s.zeka > 70 else 2000
        s.para += kazanc; s.saglik -= 5; s.log.append(f"{s.yas} Yaş: İşte çalıştın, {kazanc}₺ kazandın.")

    # Rastgele Olay
    if random.random() < 0.3:
        olay = random.choice([
            {"m": "Piyango çıktı!", "p": 5000, "mut": 30},
            {"m": "Hasta oldun!", "s": -20, "mut": -10},
            {"m": "Yeni bir kitap okudun.", "z": 10}
        ])
        s.log.append(f"⚠️ OLAY: {olay['m']}")
        s.para += olay.get('p', 0); s.saglik += olay.get('s', 0)
        s.mutluluk += olay.get('mut', 0); s.zeka += olay.get('z', 0)

    # Ölüm Kontrolü
    if s.saglik <= 0 or s.yas >= 100:
        s.bitti = True

# Arayüz
st.title("🌱 Hayat Simülatörü")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Yaş", st.session_state.yas)
col2.metric("Sağlık", st.session_state.saglik)
col3.metric("Mutluluk", st.session_state.mutluluk)
col4.metric("Para", f"{st.session_state.para}₺")

if not st.session_state.bitti:
    st.subheader("Bu yıl ne yapacaksın?")
    c1, c2, c3 = st.columns(3)
    if c1.button("📚 Ders Çalış"): yil_atla("Ders Çalış")
    if c2.button("🎮 Oyun Oyna"): yil_atla("Oyun Oyna")
    if st.session_state.yas >= 18:
        if c3.button("💼 İşe Git"): yil_atla("Çalış")
    else:
        c3.write("Çalışmak için küçüksün.")
else:
    st.error(f"Oyun Bitti! {st.session_state.yas} yaşında veda ettin.")
    if st.button("Yeniden Başla"):
        st.session_state.clear()
        st.rerun()

st.write("### Hayat Hikayen")
for satir in reversed(st.session_state.log):
    st.text(satir)