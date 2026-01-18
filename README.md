🤖 AI Chatbot using Ollama + LLM

A ChatGPT-style AI chatbot built using a locally running Large Language Model (LLM).  
This project runs completely offline (after model download) and does not require any paid API.

---

🚀 Features
- ChatGPT-like conversation
- Runs locally (offline)
- No paid API required
- Model selector (TinyLLaMA, Phi-3, Gemma)
- Greeting detection (relevant replies)
- Chat history memory
- Save chat to file
- Clear chat option
- Clean Streamlit UI
- Fast & optimized responses

---

🧠 Tech Stack
- **Python**
- **Streamlit** (Frontend)
- **Ollama** (LLM runner)
- **TinyLLaMA / Phi-3 / Gemma** models

---
⚙️ How to Run

1️⃣ Install Ollama
Download from: https://ollama.com

2️⃣ Download model (one time)
```bash
ollama run tinyllama
//install dependencies
pip install -r requirements.txt
// run the app
python -m streamlit run app.py


