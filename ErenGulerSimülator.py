import streamlit as st

# Sayfa Ayarları
st.set_page_config(page_title=Jaluzi Arıza Simülatörü, layout=centered)

# Başlık ve Üst Panel
st.title(Arıza Teşhis Simülatörü)
st.markdown(---)

# Oturum Durumu (State) Yönetimi
if 'test_aktif' not in st.session_state
    st.session_state.test_aktif = False

def testi_baslat()
    st.session_state.test_aktif = True

def sifirla()
    st.session_state.test_aktif = False

# Sistem Durumu Göstergeleri
col_durum1, col_durum2 = st.columns(2)
with col_durum1
    sistem_durumu = Hata Tespit Edildi! if st.session_state.test_aktif and st.session_state.ariza_secimi != Normal else Stabil
    st.metric(Sistem Durumu, sistem_durumu)
with col_durum2
    gerilim_durumu = Kontrol Gerekli if st.session_state.test_aktif and st.session_state.ariza_secimi != Normal else Normal
    st.metric(Gerilim, gerilim_durumu)

st.markdown(---)

# Kontrol Paneli (Görseldeki alt kısım)
ariza_secenekleri = [
    Normal, 
    Motor Hiç Çalışmıyor, 
    Sigorta Sürekli Atıyor, 
    Motor Sadece Tek Yöne Dönüyor, 
    Motor Ses Çıkarıyor Ama Dönmüyor
]

col1, col2, col3 = st.columns([2, 1, 1])

with col1
    ariza = st.selectbox(Arıza Belirtisi, ariza_secenekleri, key=ariza_secimi)
with col2
    st.button(Sistemi Test Et, on_click=testi_baslat, use_container_width=True)
with col3
    st.button(Sıfırla, on_click=sifirla, use_container_width=True)

# Test Sonuçları  Teşhis Paneli
if st.session_state.test_aktif
    if ariza == Normal
        st.success(Sistemde herhangi bir arıza tespit edilmedi. Tüm bağlantılar normal.)
    
    elif ariza == Motor Hiç Çalışmıyor
        st.error(Görsel Teşhis Güç Hatları veya Ana Besleme)
        st.write(Olası Teknik Neden Güç kaynağı arızası, faznötr kopukluğu veya sigorta atmış olabilir.)
        st.write(Ölçülmesi Gereken Multimetre (ACDC Voltaj Kademesi) ile modül girişindeki gerilimi ölçün.)
        st.info(Çözüm Bağlantı klemenslerini sıkın, güç kaynağının (24V110V) çıkış verdiğinden emin olun.)

    elif ariza == Sigorta Sürekli Atıyor
        st.warning(⚠️ GÜVENLİK UYARISI Kısa Devre Tespiti)
        st.error(Görsel Teşhis Sigorta Modülü ve Kablo Hattı)
        st.write(Olası Teknik Neden Faz ve nötr hatları arasında kısa devre veya motor sargılarında yanma.)
        st.write(Ölçülmesi Gereken Enerjiyi KESİN. Ohmmetre ile motor uçları ve besleme hatları arasında süreklilik (kısa devre) testi yapın.)
        st.info(Çözüm Hasarlı kabloları yenileyin. Jaluzi motorunun aşırı akım çekip çekmediğini kontrol edin.)

    elif ariza == Motor Sadece Tek Yöne Dönüyor
        st.warning(Görsel Teşhis Jaluzi Kontrol Modülü Çıkışları)
        st.write(Olası Teknik Neden Kontrol modülündeki yön rölelerinden birinin yapışık kalması veya yön kablolarından birinin kopması.)
        st.write(Ölçülmesi Gereken Butona basıldığında modülün 'UP' veya 'DOWN' çıkışında gerilim olup olmadığını kontrol edin.)
        st.info(Çözüm Modül çıkışlarını test edin, arızalıysa modülü değiştirin. Yön kablosunu kontrol edin.)

    elif ariza == Motor Ses Çıkarıyor Ama Dönmüyor
        st.warning(Görsel Teşhis Jaluzi Motoru ve Mekanik Aksam)
        st.write(Olası Teknik Neden Mekanik sıkışma, jaluzinin raydan çıkması veya 110V AC motorlar için kalkış kondansatörü arızası.)
        st.write(Ölçülmesi Gereken Motorun çektiği akımı ampermetre ile ölçün (Normalden çok yüksek olacaktır).)
        st.info(Çözüm Perdenin mekanik yollarını temizleyin. AC motor kullanılıyorsa kondansatörü değiştirin.)