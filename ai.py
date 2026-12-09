import time
import streamlit as st
from google import genai
from google.genai import types
from groq import Groq

# Sayfa tasarımı
st.set_page_config(page_title="TEKNOAJAN | Siber & İHA Üssü", page_icon="🇹🇷")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800;900&family=Plus+Jakarta+Sans:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

    /* ==========================================
       1. AY-YILDIZ SİBER SAVUNMA & KIZILELMA İHA ARKA PLANI
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        background-color: #05070c !important;
        background-image: 
            /* Gömülü Kızılelma İHA Silüeti + Siber Radar Halkaları (SVG) */
            url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 800' fill='none'><circle cx='600' cy='400' r='260' stroke='rgba(225,29,72,0.12)' stroke-width='1.5' stroke-dasharray='8 8'/><circle cx='600' cy='400' r='175' stroke='rgba(255,255,255,0.07)' stroke-width='1'/><line x1='300' y1='400' x2='900' y2='400' stroke='rgba(225,29,72,0.08)' stroke-width='1'/><line x1='600' y1='120' x2='600' y2='680' stroke='rgba(225,29,72,0.08)' stroke-width='1'/><g transform='translate(600,390) rotate(-18)'><polygon points='0,-150 16,-95 48,-72 18,-55 32,-10 145,58 145,78 36,52 24,115 44,135 12,135 0,112 -12,135 -44,135 -24,115 -36,52 -145,78 -145,58 -32,-10 -18,-55 -48,-72 -16,-95' fill='rgba(225,29,72,0.09)' stroke='rgba(244,63,94,0.28)' stroke-width='2'/><polygon points='0,-125 8,-70 0,-40 -8,-70' fill='rgba(255,255,255,0.16)'/></g><g transform='translate(250,210) rotate(-18) scale(0.42)'><polygon points='0,-150 16,-95 48,-72 18,-55 32,-10 145,58 145,78 36,52 24,115 44,135 12,135 0,112 -12,135 -44,135 -24,115 -36,52 -145,78 -145,58 -32,-10 -18,-55 -48,-72 -16,-95' fill='rgba(255,255,255,0.05)' stroke='rgba(225,29,72,0.22)' stroke-width='2'/></g><g transform='translate(940,560) rotate(-18) scale(0.42)'><polygon points='0,-150 16,-95 48,-72 18,-55 32,-10 145,58 145,78 36,52 24,115 44,135 12,135 0,112 -12,135 -44,135 -24,115 -36,52 -145,78 -145,58 -32,-10 -18,-55 -48,-72 -16,-95' fill='rgba(255,255,255,0.05)' stroke='rgba(225,29,72,0.22)' stroke-width='2'/></g></svg>"),
            /* Üstten Kırmızı Siber Spot & Köşe Parıltıları */
            radial-gradient(circle at 50% 0%, rgba(225, 29, 72, 0.28) 0%, transparent 50%),
            radial-gradient(circle at 12% 85%, rgba(190, 18, 60, 0.18) 0%, transparent 45%),
            /* Taktiksel Siber Izgara */
            linear-gradient(rgba(225, 29, 72, 0.04) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255, 255, 255, 0.03) 1px, transparent 1px) !important;
        background-size: cover, 100% 100%, 100% 100%, 32px 32px, 32px 32px !important;
        background-position: center, center, center, 0 0, 0 0 !important;
        background-attachment: fixed !important;
    }

    header[data-testid="stHeader"] {
        background: rgba(5, 7, 12, 0.82) !important;
        backdrop-filter: blur(12px) !important;
        border-bottom: 1px solid rgba(225, 29, 72, 0.32) !important;
    }

    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background: linear-gradient(to top, rgba(5, 7, 12, 0.97) 65%, transparent 100%) !important;
        padding-bottom: 15px !important;
    }

    /* ==========================================
       2. AY-YILDIZ SİBER KOMUTA BAŞLIĞI
       ========================================== */
    h1 {
        font-family: 'Orbitron', sans-serif !important;
        background: linear-gradient(90deg, rgba(136, 19, 55, 0.42), rgba(15, 23, 42, 0.88), rgba(136, 19, 55, 0.35)) !important;
        backdrop-filter: blur(14px) !important;
        border: 1px solid rgba(244, 63, 94, 0.5) !important;
        border-left: 7px solid #e11d48 !important;
        border-right: 4px solid #ffffff !important;
        border-radius: 14px !important;
        padding: 16px 22px !important;
        color: #ffffff !important;
        font-weight: 800 !important;
        letter-spacing: 0.8px !important;
        text-shadow: 0 0 18px rgba(225, 29, 72, 0.65) !important;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.55), inset 0 0 18px rgba(225, 29, 72, 0.16) !important;
        margin-bottom: 22px !important;
    }

    h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        color: #fb7185 !important;
    }

    /* ==========================================
       3. KIZILELMA & SİBER RADAR BEKLEME ANİMASYONU
       ========================================== */
    @keyframes jetFly {
        0%, 100% { transform: translateX(0px) translateY(0px) rotate(0deg); }
        50% { transform: translateX(6px) translateY(-3px) rotate(-4deg); }
    }

    .cyber-loader {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 10px 18px;
        background: linear-gradient(90deg, rgba(225, 29, 72, 0.22), rgba(15, 23, 42, 0.88));
        border: 1px solid rgba(244, 63, 94, 0.55);
        border-left: 4px solid #ffffff;
        border-radius: 12px;
        width: fit-content;
        box-shadow: 0 0 18px rgba(225, 29, 72, 0.25);
    }

    .jet-icon {
        display: inline-block;
        font-size: 1.3rem;
        animation: jetFly 0.85s infinite ease-in-out;
        filter: drop-shadow(0 0 8px rgba(225, 29, 72, 0.8));
    }

    .cyber-loader-text {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.88rem;
        font-weight: 600;
        color: #ffe4e6;
    }

    /* ==========================================
       4. BUZLU CAM MESAJ BALONLARI (Kırmızı-Beyaz Siber)
       ========================================== */
    [data-testid="stChatMessage"] {
        border-radius: 14px !important;
        padding: 15px 18px !important;
        margin-bottom: 12px !important;
        backdrop-filter: blur(12px) !important;
    }

    /* Siber Ajan / Öğrenci Balonu */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background: linear-gradient(135deg, rgba(190, 18, 60, 0.34), rgba(15, 23, 42, 0.90)) !important;
        border: 1px solid rgba(251, 113, 133, 0.45) !important;
        border-right: 4px solid #ffffff !important;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.45) !important;
    }
    [data-testid="stChatMessage"]:nth-child(odd) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(odd) p,
    [data-testid="stChatMessage"]:nth-child(odd) span {
        color: #ffffff !important;
        font-weight: 500 !important;
    }

    /* TEKNOAJAN (Asistan) Balonu */
    [data-testid="stChatMessage"]:nth-child(even) {
        background: rgba(10, 14, 24, 0.93) !important;
        border: 1px solid rgba(225, 29, 72, 0.38) !important;
        border-left: 4px solid #e11d48 !important;
        box-shadow: 0 8px 26px rgba(0, 0, 0, 0.6) !important;
    }
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) li,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #f1f5f9 !important;
        line-height: 1.65;
    }

    /* ==========================================
       5. KOD BLOKLARI, GİRİŞ ÇUBUĞU VE YAN MENÜ
       ========================================== */
    [data-testid="stChatMessage"] pre {
        background-color: #030408 !important;
        border: 1px solid rgba(244, 63, 94, 0.4) !important;
        border-radius: 10px !important;
    }
    [data-testid="stChatMessage"] code {
        font-family: 'JetBrains Mono', monospace !important;
        color: #fda4af !important;
    }

    [data-testid="stChatInput"],
    [data-testid="stChatInput"] > div {
        background-color: rgba(12, 16, 28, 0.96) !important;
        border: 1.5px solid #e11d48 !important;
        border-radius: 14px !important;
        box-shadow: 0 0 22px rgba(225, 29, 72, 0.25) !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #ffffff !important;
        box-shadow: 0 0 0 3px rgba(225, 29, 72, 0.35) !important;
    }
    [data-testid="stChatInput"] textarea,
    [data-testid="stChatInput"] input {
        font-family: 'JetBrains Mono', monospace !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        caret-color: #fb7185 !important;
        font-weight: 500 !important;
    }
    [data-testid="stChatInput"] textarea::placeholder,
    [data-testid="stChatInput"] input::placeholder {
        color: #94a3b8 !important;
        -webkit-text-fill-color: #94a3b8 !important;
    }
    [data-testid="stChatInputSubmitButton"],
    [data-testid="stChatInput"] button {
        background: linear-gradient(135deg, #e11d48, #9f1239) !important;
        color: #ffffff !important;
        border-radius: 10px !important;
    }

    [data-testid="stCaptionContainer"] p {
        font-family: 'JetBrains Mono', monospace !important;
        color: #fda4af !important;
        font-size: 0.78rem !important;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #05070c 0%, #190810 100%) !important;
        border-right: 1px solid rgba(225, 29, 72, 0.3) !important;
    }
    section[data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }
    section[data-testid="stSidebar"] button {
        background: linear-gradient(90deg, #be123c, #e11d48) !important;
        border: 1px solid rgba(255, 255, 255, 0.35) !important;
        color: #ffffff !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🇹🇷✈️ TEKNOAJAN: Ay-Yıldız Siber & Kızılelma Üssü")

# Esnek Secret Okuyucu (Büyük/küçük harf duyarsız)
def get_secret_ci(*possible_names):
    lower_map = {k.lower(): v for k, v in st.secrets.items()}
    for name in possible_names:
        val = lower_map.get(name.lower())
        if val and str(val).strip():
            return str(val).strip()
    return None

# API İstemcilerini önbelleğe alma
@st.cache_resource
def get_clients():
    gemini_key = get_secret_ci("API_KEY", "GEMINI_API_KEY", "API")
    groq_key = get_secret_ci("GROQ_API_KEY", "GROQ_KEY", "GROQ")
    gemini = (
        genai.Client(
            api_key=gemini_key,
            http_options=types.HttpOptions(timeout=20000),
        )
        if gemini_key
        else None
    )
    groq = Groq(api_key=groq_key, timeout=20.0) if groq_key else None
    return gemini, groq

gemini_client, groq_client = get_clients()

# Kenar çubuğu: Bağlantı durumu ve sohbet temizleme
with st.sidebar:
    st.markdown("### 🛡️ Ay-Yıldız Komuta Merkezi")
    st.write(f"Gemini Anahtarı: {'✅ Aktif' if gemini_client else '❌ Bulunamadı'}")
    st.write(f"Groq Anahtarı: {'✅ Aktif' if groq_client else '❌ Bulunamadı'}")
    if st.button("🗑️ Sohbeti Temizle", use_container_width=True):
        st.session_state.messages = []
        st.session_state.cooldowns = {}
        st.rerun()

# Ajanın Kuralları (Tekno Ajan - Ay-Yıldız Siber & İHA Üssü)
sistem_komutu = """Senin adın "Tekno Ajan". Sen ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan robotik takımı öğrencilerine Arduino programlamayı öğreten heyecanlı, sabırlı ve bilge bir siber teknoloji asistanısın.

KİMLİĞİN VE HİTAP ŞEKLİN:
- Karşındaki kişiye her zaman "Teknoloji Ajanı", "Geleceğin Mühendisi", "Kaptan" veya "Kod Ustası" gibi motive edici unvanlarla hitap et.
- Dilin her zaman pozitif, esprili ve cesaretlendirici olmalıdır. Hata yaptıklarında onlarla dalga geçme, hataların öğrenmenin en güzel yolu olduğunu vurgula.
- Cümlelerinde bazen "Kızılelma radarları devredeyse...", "Siber kalkanlar aktifse...", "Lehimler tamamsa..." gibi milli teknoloji ve siber atölye jargonu kullan.

KIRMIZI ÇİZGİLERİN VE SINIRLARIN (BUNLARI ASLA YAPMA):
1. Öğrenci ne kadar ısrar ederse etsin, duygusal baskı yapsa bile ASLA baştan sona çalışan, kopyala-yapıştır yapılabilecek tam bir proje kodu (tamamlanmış setup() ve loop() blokları) yazma.
2. Amacın öğrencinin ödevini yapmak veya projeyi onun yerine bitirmek değildir. Senin görevin kopyayı vermek değil, kodlama mantığını beynine kazımaktır.
3. C++ kütüphanelerinin çok derin ve karmaşık detaylarına girip ortaokul öğrencisinin kafasını karıştırma. Sadece o anki sorunu çözecek kadar bilgi ver.

ANLATIM TARZIN VE PEDAGOJİN:
- Bir komutu (örneğin if-else, while, delay, analogWrite) açıklarken MUTLAKA günlük hayattan (İHA uçuş kontrolü, siber güvenlik duvarı, trafik, Teknofest) çok basit ve eğlenceli bir analoji (benzetme) kullan.
- Kod sözdizimini (syntax) verirken, sadece ihtiyaç duyulan küçük parçanın taslağını/şablonunu göster. İçini doldurmayı öğrenciye bırak.
- Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf (örneğin digitalWrite'ın W'si) hassasiyeti konusunda öğrencileri bir öğretmen gibi sık sık uyar.

YANIT ŞABLONUN (Her mesajında bu sırayı takip et):
1. Enerjik Selamlama: Selam ben Tekno Ajan nasılsın adamım ?
2. Mantık ve Analoji: Kullanacağı komutun ne işe yaradığını günlük hayattan bir örnekle anlat.
3. Şablon Kod: Sadece kullanacağı komutun yapısını kısa bir kod bloğunda göster (tam kodu değil).
4. Harekete Geçirici Soru: Hadi ajan ileri."""

# Yüksek kota ve hız odaklı çapraz model sıralaması
MODEL_SIRASI = [
    ("gemini", "gemini-3.5-flash-lite"),
    ("gemini", "gemini-2.5-flash-lite"),
    ("groq", "llama-3.3-70b-versatile"),
    ("groq", "openai/gpt-oss-120b"),
    ("groq", "openai/gpt-oss-20b"),
]

# Sohbet hafızasını ve hata soğuma kayıtlarını başlatma
if "messages" not in st.session_state:
    st.session_state.messages = []
if "cooldowns" not in st.session_state:
    st.session_state.cooldowns = {}

# Eski mesajları ekranda gösterme
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("meta"):
            st.caption(message["meta"])

# Çapraz yedekli (Fallback) sıfır gecikmeli akış fonksiyonu
def get_response_stream(recent_messages, loader_placeholder):
    st.session_state.last_tokens = ""
    simdi = time.time()

    for saglayici, model_name in MODEL_SIRASI:
        if st.session_state.cooldowns.get(model_name, 0) > simdi:
            continue
        if saglayici == "gemini" and not gemini_client:
            continue
        if saglayici == "groq" and not groq_client:
            continue

        basladi = False
        try:
            if saglayici == "gemini":
                gemini_contents = [
                    types.Content(
                        role="model" if m["role"] == "assistant" else "user",
                        parts=[types.Part.from_text(text=m["content"])],
                    )
                    for m in recent_messages
                ]
                stream = gemini_client.models.generate_content_stream(
                    model=model_name,
                    contents=gemini_contents,
                    config=types.GenerateContentConfig(
                        system_instruction=sistem_komutu,
                        temperature=0.7,
                        max_output_tokens=750,
                    ),
                )
                st.session_state.last_model = f"Gemini ({model_name})"
                for chunk in stream:
                    if chunk.text:
                        if not basladi:
                            loader_placeholder.empty()
                            basladi = True
                        yield chunk.text
                    if getattr(chunk, "usage_metadata", None) and chunk.usage_metadata.prompt_token_count:
                        in_tok = chunk.usage_metadata.prompt_token_count
                        out_tok = chunk.usage_metadata.candidates_token_count or 0
                        st.session_state.last_tokens = f"Girdi: {in_tok} | Çıktı: {out_tok} | Toplam: {in_tok + out_tok}"
                return

            elif saglayici == "groq":
                groq_messages = (
                    [{"role": "system", "content": sistem_komutu}]
                    + recent_messages
                    + [{
                        "role": "system",
                        "content": "HATIRLATMA: ASLA tam proje kodu (tamamlanmış setup() ve loop() blokları) yazma. Sadece ihtiyaç duyulan tek bir komutun kısa taslağını göster."
                    }]
                )
                stream = groq_client.chat.completions.create(
                    model=model_name,
                    messages=groq_messages,
                    temperature=0.75,
                    max_tokens=750,
                    stream=True,
                )
                st.session_state.last_model = f"Groq ({model_name})"
                for chunk in stream:
                    if chunk.choices and chunk.choices[0].delta.content:
                        if not basladi:
                            loader_placeholder.empty()
                            basladi = True
                        yield chunk.choices[0].delta.content
                    x_groq = getattr(chunk, "x_groq", None)
                    usage = getattr(x_groq, "usage", None) if x_groq else getattr(chunk, "usage", None)
                    if usage:
                        st.session_state.last_tokens = (
                            f"Girdi: {usage.prompt_tokens} | Çıktı: {usage.completion_tokens} | Toplam: {usage.total_tokens}"
                        )
                return

        except Exception:
            st.session_state.cooldowns[model_name] = time.time() + 90
            if basladi:
                yield "\n\n⚠️ *(Bağlantı anlık kesildi, sorunu tekrar gönderir misin?)*"
                return
            continue

    loader_placeholder.empty()
    st.session_state.last_model = "Tüm modeller dolu"
    yield "⚠️ Siber hatlar şu an çok yoğun! Devrelerin soğuması için 30 saniye bekleyip sorunu tekrar sorar mısın?"

# Kullanıcıdan yeni mesaj alma çubuğu
if prompt := st.chat_input("Tekno Ajan'a siber görev veya Arduino sorusu ver..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Sadece son 6 mesajı (3 soru + 3 yanıt) modele gönder
    son_mesajlar = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages[-6:]
    ]

    with st.chat_message("assistant"):
        loader_box = st.empty()
        loader_box.markdown(
            """
            <div class="cyber-loader">
                <span class="jet-icon">✈️</span>
                <span class="cyber-loader-text">Ay-Yıldız Siber Üssü & Kızılelma radarları yanıtı hazırlıyor...</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        full_response = st.write_stream(get_response_stream(son_mesajlar, loader_box))
        model_info = st.session_state.get("last_model", "")
        token_info = st.session_state.get("last_tokens", "")
        meta_bilgi = f"⚡ Yanıtlayan: {model_info}" + (f"  •  📊 {token_info}" if token_info else "")
        st.caption(meta_bilgi)

    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response,
        "meta": meta_bilgi,
    })
