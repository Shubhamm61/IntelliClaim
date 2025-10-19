
# 🤖 AI-Powered Intelliclaim Assistant: Claim Prediction & RAG Policy Q&A

## 🌟 Overview
This project delivers an integrated AI system designed to **streamline health insurance claim processing** by combining **predictive analytics** with **intelligent document retrieval**.  

The application allows users to:  
- Estimate potential claim costs based on demographic data  
- Get **real-time, verifiable answers** to complex policy questions using a **Retrieval-Augmented Generation (RAG)** pipeline  

---

## ✨ Key Features

- **Dual Functionality** – Claim Prediction Dashboard (Random Forest ML) & Interactive Policy Q&A Chat (RAG)  
- **Predictive Modeling** – Random Forest Regressor estimates claim amounts and classifies high-risk policies  
- **Grounded Answers (RAG)** – Retrieves context from custom policy documents indexed in a **FAISS vector database**  
- **Quality Assurance** – Integrates Perplexity Scoring to evaluate fluency and coherence of LLM-generated responses  
- **User Interface** – Built entirely with **Streamlit** for a fast, interactive, Python-native web experience  

---

## ⚙️ Tech Stack

| Component        | Technology               | Role |
|-----------------|--------------------------|------|
| Frontend        | Streamlit               | Interactive UI |
| Prediction Model | RandomForestRegressor   | Predicts claim amount |
| LLM             | OpenAI GPT-3.5-turbo    | Generates final answer |
| Embeddings      | SentenceTransformers    | Converts text to vectors |
| Vector Database | FAISS                   | High-speed similarity search |
| ML/Data Science | Scikit-learn, Pandas, NumPy | Data preprocessing and evaluation |

---

## 📁 Project Structure

```

Intelliclaim_LTIM/
├── scripts/
│   ├── streamlit_ui.py           # Main Streamlit application and UI logic
│   ├── rag_service.py            # Functions for RAG (FAISS, Embeddings, OpenAI)
│   ├── perplexity_evaluator.py   # Logic for calculating Perplexity Score
│   └── model.pkl                 # Trained Random Forest Model (Claim Prediction)
├── data/
│   └── raw_pdfs/                 # (Empty, for source policy docs)
├── vector_db/
│   ├── index.faiss               # FAISS vector index file
│   └── metadata.json             # Metadata for document chunks
└── config.yaml                   # Configuration for API keys and paths

````

---

## 🚀 Getting Started

### 1️⃣ Prerequisites
- Python 3.8+  
- Git  
- Valid **OpenAI API Key**

---

### 2️⃣ Setup & Installation

#### A. Clone the Repository
```bash
git clone https://github.com/YourUsername/Intelliclaim-RAG.git
cd Intelliclaim-RAG
````

#### B. Create Virtual Environment (Recommended)

```bash
python -m venv .venv
# On Windows:
.\.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

#### C. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Configuration (API Key)

Edit the `config.yaml` file in the root directory:

```yaml
openai_api_key: "YOUR_OPENAI_API_KEY"  # Replace securely
vector_db_path: "./vector_db/"
# ... other settings
```

**Security Note:**
Do **not** hardcode your API key for production. Use **Streamlit Secrets** or environment variables.

---

### 4️⃣ Run the Application

```bash
streamlit run scripts/streamlit_ui.py
```

* This opens the application in your browser (default: [http://localhost:8501](http://localhost:8501))
* You can interact with both the **claim prediction form** and the **RAG policy query interface**

---

## 🧩 Future Enhancements

* Add multi-model support (Claude, Gemini, etc.)
* Integrate policy summarization using LLM
* Expand to multilingual document Q&A
* Deploy via **Docker** & **Streamlit Cloud**

---

## 🧑‍💻 Author

**Shubham Panchal**
Data Science & AI | M.Tech | NMIMS
🔗 • [GitHub](https://github.com/Shubhamm61)

---

## 📜 License

MIT License – free to use and modify for educational or research purposes

````

---

✅ **Next steps:**  
1. Save this as `README.md` in your project root.  
2. Run:

```bash
git add README.md
git commit -m "Add project README"
git push origin main
````



