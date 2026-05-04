# 📄 AI Resume Screener

> Instantly analyze how well a resume matches a job description — powered by **Groq** + **LLaMA 3.3 70B**.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit)
![Groq](https://img.shields.io/badge/Groq-LLaMA%203.3%2070B-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 🔍 **AI-Powered Match Analysis** — Get a 0–100 match score between any resume and job description
- 📂 **PDF Resume Upload** — Drag and drop a PDF or paste plain text
- ✅ **Skill Gap Breakdown** — See matched skills, missing skills, and candidate strengths at a glance
- 📝 **AI Summary** — A concise 2–3 sentence narrative of candidate fit
- 📋 **History Tracking** — Last 5 analyses logged in the sidebar
- ⬇️ **Download Report** — Export results as a plain-text `.txt` file
- 🔑 **Secure API Key Gate** — Key lives only in the browser session; never stored

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/your-username/ai-resume-screener.git
cd ai-resume-screener
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. (Optional) Set your Groq API key in `.env`

```env
GROQ_API_KEY=gsk_...
```

> You can also enter it directly in the app at runtime — no `.env` file required.

### 4. Run the app

```bash
streamlit run app.py
```

---

## 🔑 Getting a Groq API Key

1. Visit [console.groq.com](https://console.groq.com)
2. Sign up for a free account
3. Generate an API key (starts with `gsk_`)
4. Paste it into the app's key screen on first launch

---

## 🧠 How It Works

1. You upload or paste a **resume** (PDF or plain text)
2. You paste a **job description**
3. The app sends both to **LLaMA 3.3 70B** via the Groq API with a structured prompt
4. The model returns a JSON object with score, verdict, skill lists, and summary
5. Results are displayed instantly and optionally saved to history

---

## 📁 Project Structure

```
ai-resume-screener/
├── app.py              # Streamlit UI and app logic
├── groq_client.py      # Groq API wrapper and prompt logic
├── requirements.txt    # Python dependencies
├── history.csv         # Auto-generated analysis history (gitignored)
└── .env                # Optional: GROQ_API_KEY (gitignored)
```

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `streamlit` | Web UI framework |
| `groq` | Groq Python SDK |
| `pdfplumber` | PDF text extraction |
| `python-dotenv` | `.env` file support |

---

## 🛡️ Privacy

- Your API key is **never stored** on disk or sent anywhere except directly to Groq
- It exists only in your Streamlit session state and is cleared when you close the tab
- Resume content and job descriptions are sent only to the Groq API for analysis

---


---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](LICENSE)
