# 🕉️ Ask The Vedas

> *Ancient Wisdom. Modern Interface.*

A RAG (Retrieval-Augmented Generation) chatbot that lets you ask questions about ancient Indian knowledge — Vedas, Upanishads, Chanakya, Ayurveda, Astronomy, Yoga and more — and get answers instantly.

---

## 🌟 What is this?

This app uses AI to read ancient Indian texts and answer your questions in simple modern English. Ask it anything about:

- 📜 The Vedas and Upanishads
- 🌿 Ayurveda and ancient medicine
- ⭐ Ancient Indian astronomy and mathematics
- 👑 Chanakya's wisdom and Arthashastra
- 🧘 Yoga, Dharma and philosophy
- 🏛️ Ancient universities like Nalanda

---

## 🛠️ Built With

- **Streamlit** — Web interface
- **LangChain** — RAG pipeline
- **HuggingFace Transformers** — AI model (GPT-2)
- **FAISS** — Vector similarity search
- **Sentence Transformers** — Text embeddings (all-MiniLM-L6-v2)
- **Python 3.13**

---

## 🚀 How to Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/YOURUSERNAME/ask-the-vedas.git
cd ask-the-vedas
```

**2. Create virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install streamlit langchain langchain-community sentence-transformers faiss-cpu transformers
```

**4. Run the app**
```bash
streamlit run app.py
```

**5. Index the text**
- Click **"Index the Veda Text"** in the sidebar
- Wait for it to say "Done! Indexed X chunks"
- Start asking questions!

---

## 📁 Project Structure
ask-the-vedas/
├── data/
│   └── rigveda.txt       # Knowledge base
├── app.py                # Streamlit UI
├── ingest.py             # Document loading and chunking
├── vectorstore.py        # FAISS vector store
├── retrieval.py          # Question answering logic
└── README.md

# 💡 How It Works
User Question
↓
Convert to vector (embedding)
↓
Search FAISS index for similar chunks
↓
Feed relevant chunks + question to AI model
↓
Generate answer

---

## 🙏 Acknowledgements

Built as a final year BCA project to preserve and make accessible the ancient wisdom of India through modern AI technology.

---

*"Let noble thoughts come to us from all sides"* — Rigveda