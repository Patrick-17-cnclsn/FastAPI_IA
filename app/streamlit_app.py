import streamlit as st
import httpx

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Assistant IA", page_icon="🤖")
st.title("Assistant IA")
st.caption("Posez n'importe quelle question, l'IA vous répond !")

# Initialise l'historique dans la session Streamlit
if "messages" not in st.session_state:
    st.session_state.messages = []

# Bouton pour vider l'historique
if st.button("Effacer la conversation"):
    httpx.delete(f"{API_URL}/history")
    st.session_state.messages = []
    st.rerun()

# Affiche les messages existants
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Zone de saisie du message
if user_input := st.chat_input("Écrivez votre message..."):

    # Affiche le message de l'utilisateur
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Appelle l'API FastAPI
    with st.chat_message("assistant"):
        with st.spinner("L'IA réfléchit..."):
            try:
                response = httpx.post(
                    f"{API_URL}/chat",
                    json={"message": user_input},
                    timeout=60.0
                )
                reply = response.json()["bot_reply"]
            except Exception as e:
                reply = f"Erreur de connexion à l'API : {e}"

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

