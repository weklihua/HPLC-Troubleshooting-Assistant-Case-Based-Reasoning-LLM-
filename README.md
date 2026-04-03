# 🔬 HPLC Troubleshooting Assistant (Case-Based Reasoning + LLM)

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![AI](https://img.shields.io/badge/AI-CBR%20%2B%20LLM-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

An AI-powered HPLC troubleshooting assistant that combines **case-based reasoning (CBR)** with **LLM-driven recommendations** to diagnose chromatographic issues.

---

## 🚀 Demo

### 🧠 Homepage
![LLM Recommendation](./screenshots/home.png)

### 🔍 Case Retrieval Interface and LLM Recommendation
![CBR Interface](./screenshots/cbr-interface.png)
![CBR Interface](./screenshots/llm-recommendation.png)

---

## 🧠 Overview

This system:
- Accepts **free-text chromatography problems**
- Retrieves **similar past troubleshooting cases**
- Uses an **LLM to generate tailored recommendations**

---

## ⚙️ How It Works

User Input → Similarity Search → Top-K Cases → LLM Adaptation → Final Answer

---

## 📂 Project Structure

```
.
├── app.py
├── cbr_hplc.py
├── cases_hplc.py
├── requirements.txt
├── .env.example
├── .gitignore
└── screenshots/
```

---

## ⚙️ Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 🔑 Environment Variables

Create `.env`:

```
OPENAI_API_KEY=your_key_here
```

---

## 🧪 Example

Try:

```
Gradual retention time drift toward shorter RTs
```

---

## ✨ Features

- Case-based reasoning (CBR)
- Text similarity retrieval
- LLM-generated troubleshooting
- Streamlit UI
- Domain-specific knowledge (HPLC)

---

## 📌 Author

Lihua He
