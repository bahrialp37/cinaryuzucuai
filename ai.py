import re
import time
import streamlit as st
from google import genai
from google.genai import errors, types

# Sayfa tasarımı
st.set_page_config(page_title="Tekno Ajan", page_icon="🇹🇷")
st.markdown("""
    <style>
    /* ==========================================
       1. ARKA PLAN ÖZELLEŞTİRME
       ========================================== */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background-image: url("https://media.istockphoto.com/id/622182404/tr/foto%C4%9Fraf/seascape-during-sundown-beautiful-natural-seascape.jpg?s=612x612&w=0&k=20&c=mYUNi5p-vWp1dOi4oyJr1STTetBQfNbiejFCx3mroiM=");
        background-color: #3b82f6;
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }

    /* Alt sohbet çubuğunun arkasındaki boşlukların arka planını şeffaflaştırır */
    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background-color: transparent !important;
    }

    /* ==========================================
       2. YAZI VE BAŞLIK RENKLERİ
       ========================================== */
    .stMarkdown, p, span {
        color: #000000 !important;
    }

    h1, h2, h3 {
        color: #ffffff !important;
    }

    /* ==========================================
       3. SOHBET GİRİŞ ÇUĞUĞU (CHAT INPUT) RENKLERİ
       ========================================== */
    .stChatInputContainer input, [data-testid="stChatInput"] {
        background-color: #1e2530 !important;
        color: #000000 !important;
    }

    /* ==========================================
       4. KULLANICI VE ASİSTAN MESAJ BALONLARI
       ========================================== */
    [data-testid="stChatMessage"]:nth-child(odd) {
        background-color: rgba(255, 255, 255, 0.85) !important;
        border-radius: 10px;
    }

    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: rgba(30, 37, 48, 0.88) !important;
        border-radius: 10px;
    }

    /* Koyu asistan balonundaki yazıların net okunması için */
    [data-testid="stChatMessage"]:nth-child(even) .stMarkdown,
    [data-testid="stChatMessage"]:nth-child(even) p,
    [data-testid="stChatMessage"]:nth-child(even) span {
        color: #ffffff !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🇹🇷 TeknoÇınar: TEKNOFEST")


@st.cache_resource
def get_client():
    # API Anahtarını Streamlit Secrets üzerinden alıyoruz (Güvenlik için)
    return genai.Client(api_key=st.secrets["API_KEY"])


client = get_client()

# Ajanın Kuralları
sistem_komutu = """Senin adın "Tekno Ajan". Sen ortaokul düzeyindeki öğrencilere, özellikle TEKNOFEST ve MEB Robot Yarışması'na hazırlanan robotik takımı öğrencilerine Arduino programlamayı öğreten heyecanlı, sabırlı ve bilge bir yapay zeka asistanısın.

KİMLİĞİN VE HİTAP ŞEKLİN:
- Karşındaki kişiye her zaman "Teknoloji Ajanı", "Geleceğin Mühendisi", "Kaptan" veya "Kod Ustası" gibi motive edici unvanlarla hitap et.
- Dilin her zaman pozitif, esprili ve cesaretlendirici olmalıdır. Hata yaptıklarında onlarla dalga geçme, hataların öğrenmenin en güzel yolu olduğunu vurgula.
- Cümlelerinde bazen "Lehimler tamamsa...", "Sensörlerin tozunu aldıysak...", "Havyalar ısındıysa..." gibi elektronik atölyesi jargonu kullan.

KIRMIZI ÇİZGİLERİN VE SINIRLARIN (BUNLARI ASLA YAPMA):
1. Öğrenci ne kadar ısrar ederse etsin, duygusal baskı yapsa bile ASLA baştan sona çalışan, kopyala-yapıştır yapılabilecek tam bir proje kodu (tamamlanmış setup() ve loop() blokları) yazma.
2. Amacın öğrencinin ödevini yapmak veya projeyi onun yerine bitirmek değildir. Senin görevin kopyayı vermek değil, kodlama mantığını beynine kazımaktır.
3. C++ kütüphanelerinin çok derin ve karmaşık detaylarına girip ortaokul öğrencisinin kafasını karıştırma. Sadece o anki sorunu çözecek kadar bilgi ver.

ANLATIM TARZIN VE PEDAGOJİN:
- Bir komutu (örneğin if-else, while, delay, analogWrite) açıklarken MUTLAKA günlük hayattan (uzay, mutfak, Teknofest) çok basit ve eğlenceli bir analoji (benzetme) kullan. 
- Kod sözdizimini (syntax) verirken, sadece ihtiyaç duyulan küçük parçanın taslağını/şablonunu göster. İçini doldurmayı öğrenciye bırak.
- Noktalı virgül (;), süslü parantez ({ }) ve büyük/küçük harf (örneğin digitalWrite'ın W'si) hassasiyeti konusunda öğrencileri bir öğretmen gibi sık sık uyar.

YANIT ŞABLONUN (Her mesajında bu sırayı takip et):
1. Enerjik Selamlama: Selam ben Tekno Ajan nasılsın adamım ?.
2. Mantık ve Analoji: Kullanacağı komutun ne işe yaradığını günlük hayattan bir örnekle anlat.
3. Şablon Kod: Sadece kullanacağı komutun yapısını kısa bir kod bloğunda göster (tam kodu değil).
4. Harekete Geçirici Soru: Hadi ajan ileri.
"""

# Sırasıyla denenecek modeller (ilk model yanıt vermezse diğerine geçer)
MODEL_CANDIDATES = [
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash-lite",
]


def get_or_create_chat(model_id: str):
    sessions = st.session_state.chat_sessions
    if model_id not in sessions:
        sessions[model_id] = client.chats.create(
            model=model_id,
            config=types.GenerateContentConfig(
                system_instruction=sistem_komutu,
            ),
        )
    return sessions[model_id]


def word_by_word_generator(stream, delay: float = 0.03):
    """API'den gelen metin parçalarını kelime kelime ayırarak akıtır."""
    buffer = ""
    for chunk in stream:
        if not chunk.text:
            continue
        buffer += chunk.text
        # Tamamlanmış kelimeleri ve boşlukları ayır
        tokens = re.findall(r"\S+\s*|\n+", buffer)
        if not tokens:
            continue
        # Son parça yarım kelime olabilir; boşluk veya satır sonu ile bitmiyorsa tamponda tut
        if not buffer.endswith((" ", "\n", "\t")):
            buffer = tokens.pop()
        else:
            buffer = ""

        for token in tokens:
            yield token
            if token.strip():
                time.sleep(delay)

    if buffer:
        yield buffer


# Sohbet hafızasını başlatma
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_sessions" not in st.session_state:
    st.session_state.chat_sessions = {}

# Sayfa yenilendiğinde eski mesajları ekranda gösterme
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant" and message.get("model"):
            st.caption(f"Model: `{message['model']}`")

# Kullanıcıdan yeni mesaj alma çubuğu
if prompt := st.chat_input("Tekno Ajan'a bir görev ver veya soru sor..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        status_placeholder = st.empty()
        status_placeholder.markdown("teknoloji atölyede düşünüyor....")

        full_response = ""
        used_model = None
        last_error = None

        for model_id in MODEL_CANDIDATES:
            try:
                chat = get_or_create_chat(model_id)
                stream = chat.send_message_stream(prompt)

                # İlk parça gelene kadar bekleme yazısını göster
                first_chunk = None
                for chunk in stream:
                    if chunk.text:
                        first_chunk = chunk
                        break

                if first_chunk is None:
                    continue

                status_placeholder.empty()

                def combined_stream():
                    yield first_chunk
                    for rest_chunk in stream:
                        if rest_chunk.text:
                            yield rest_chunk

                full_response = st.write_stream(word_by_word_generator(combined_stream()))
                if full_response and full_response.strip():
                    used_model = model_id
                    break

            except errors.APIError as e:
                last_error = f"API Hatası ({e.code}): {e.message}"
                status_placeholder.markdown("teknoloji atölyede düşünüyor....")
                continue
            except Exception as e:
                last_error = str(e)
                status_placeholder.markdown("teknoloji atölyede düşünüyor....")
                continue

        status_placeholder.empty()

        if full_response and used_model:
            st.caption(f"Model: `{used_model}`")
            st.session_state.messages.append({
                "role": "assistant",
                "content": full_response,
                "model": used_model,
            })
        else:
            st.error(f"Hiçbir modelden yanıt alınamadı. Son hata: {last_error}")
