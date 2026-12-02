import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "Réponds en français, de façon concise.")

st.title("Mon assistant IA")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)
    # le prompt système est ajouté seulement pour l'appel, il ne fait pas partie de l'historique affiché
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.msgs
    try:
        with st.spinner("Réflexion..."):
            r = requests.post(
                f"{OLLAMA}/api/chat",
                json={"model": MODEL, "messages": messages, "stream": False},
                timeout=300,
            )
        data = r.json()
    except requests.exceptions.RequestException:
        data = {"error": "serveur injoignable"}
        aide = "Le serveur Ollama ne répond pas. Relancez-le avec : docker compose start ollama"
    else:
        aide = f"Ollama a répondu : {data.get('error')}. Si le modèle est absent, lancez : docker compose exec ollama ollama pull {MODEL}"

    if "error" in data:
        # la question n'a pas eu de réponse : on la retire de l'historique pour ne pas la renvoyer au modèle
        st.session_state.msgs.pop()
        st.chat_message("assistant").error(aide)
    else:
        answer = data["message"]["content"]
        st.session_state.msgs.append({"role": "assistant", "content": answer})
        st.chat_message("assistant").write(answer)
