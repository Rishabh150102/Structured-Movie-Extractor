# Structured Movie Extractor 🎬

An AI-powered application that extracts structured movie information from unstructured text using LangChain, Pydantic, and Mistral AI.

This project demonstrates how Large Language Models (LLMs) can generate structured outputs from unstructured paragraphs using schema validation and prompt engineering.

---

## 📸 Application Preview

![Application Preview 1](assests/2.png)

![Application Preview 1](assests/3.png)
---

## 🚀 Features

- Extracts movie details from plain text paragraphs
- Generates structured JSON-like output
- Uses Pydantic for schema validation
- Prompt engineering using LangChain
- Streamlit-based interactive UI
- Terminal-based execution support

---

## 🛠️ Tech Stack

- Python
- LangChain
- Mistral AI
- Streamlit
- Pydantic
- dotenv

---

## 📂 Project Structure

```text
Structured-Movie-Extractor/
│
├── core_structured_output.py          # Terminal-based implementation
├── UIcore_structured_output.py        # Streamlit UI application
├── requirements.txt
├── README.md
├── .gitignore
├── .env
├── assets/
│   └── screenshot.png
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Rishabh150102/Structured-Movie-Extractor.git
```

---

### 2️⃣ Navigate to the project folder

```bash
cd Structured-Movie-Extractor
```

---

### 3️⃣ Create virtual environment

```bash
python -m venv .venv
```

---

### 4️⃣ Activate virtual environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Mac/Linux

```bash
source .venv/bin/activate
```

---

### 5️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 6️⃣ Create `.env` file

Create a `.env` file in the root directory and add your API key:

```env
MISTRAL_API_KEY=your_key_here
```

---

## ▶️ Running the Project

### Run terminal version

```bash
python core_structured_output.py
```

---

### Run Streamlit UI

```bash
streamlit run UIcore_structured_output.py
```

---

## 🧠 Example Input

```text
Inception is a science fiction movie directed by Christopher Nolan and released in 2010. The movie stars Leonardo DiCaprio, Joseph Gordon-Levitt, and Elliot Page. It follows a thief who enters people's dreams to steal secrets.
```

---

## 📦 Example Structured Output

```json
{
  "title": "Inception",
  "release_year": 2010,
  "genre": ["Science Fiction"],
  "director": "Christopher Nolan",
  "cast": [
    "Leonardo DiCaprio",
    "Joseph Gordon-Levitt",
    "Elliot Page"
  ],
  "rating": null,
  "summary": "A thief enters people's dreams to steal secrets."
}
```

---

## 🧠 Concepts Learned

This project helped me understand:

- Structured Outputs using Pydantic
- Output Parsing in LangChain
- Prompt Engineering
- Schema Validation
- LLM-based Information Extraction
- Streamlit UI development
- Environment variable management using dotenv
