import streamlit as st
from hugchat import hugchat
from hugchat.login import Login

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot")

# --- Sidebar: Login HuggingFace ---
with st.sidebar:
    st.header("🔐 Login HuggingFace")
    st.markdown("Daftar gratis di [huggingface.co](https://huggingface.co/join)")
    hf_email = st.text_input("Email", type="default")
    hf_pass = st.text_input("Password", type="password")
    login_btn = st.button("Login & Mulai Chat")

# --- Session State ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chatbot" not in st.session_state:
    st.session_state.chatbot = None

# --- Login Logic ---
if login_btn:
    if hf_email and hf_pass:
        try:
            with st.spinner("Logging in..."):
                sign = Login(hf_email, hf_pass)
                cookies = sign.login()
                chatbot = hugchat.ChatBot(cookies=cookies.get_dict())
                chatbot.new_conversation(switch_to=True)
                st.session_state.chatbot = chatbot
                st.session_state.messages = []
            st.sidebar.success("✅ Login berhasil!")
        except Exception as e:
            st.sidebar.error(f"❌ Login gagal: {e}")
    else:
        st.sidebar.warning("Masukkan email dan password.")

# --- Tampilkan Riwayat Chat ---
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- Input Chat ---
if prompt := st.chat_input("Ketik pesan..."):
    if st.session_state.chatbot is None:
        st.warning("⚠️ Silakan login terlebih dahulu di sidebar.")
    else:
        # Tampilkan pesan user
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Dapatkan respons dari AI
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = str(st.session_state.chatbot.chat(prompt))
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    err = f"❌ Error: {e}"
                    st.error(err)
                    st.session_state.messages.append({"role": "assistant", "content": err})
