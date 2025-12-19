# LearnMate AI  
### Smart Chatbot for Recommending YouTube Tutorials, Images, and Learning Resources

LearnMate AI is a Flask-based educational chatbot that helps users discover
relevant learning content based on their queries. It recommends top YouTube
tutorials, optional visual aids, and additional learning resources, along with
a short and clear topic summary.

This project is developed as part of an **AI/ML Internship Assignment** and
focuses on clean architecture, API integration, and a professional user
experience.

---

## 🎯 Features

- 🔍 Accepts any study-related query  
- 🎥 Recommends top YouTube tutorial links  
- 🖼 Shows optional visual aids (images / diagrams)  
- 📚 Provides additional learning resources (blogs, documentation, GitHub)  
- 🧠 Generates a short and easy-to-understand topic summary  
- 🔁 Works with fallback data if APIs are unavailable  
- 🎨 Clean, responsive, and professional UI  

---

## 🗂 Project Structure

```
learnmate-ai_chatbot/
│
├── Frontend/
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
│
├── Backend/
│   ├── app.py
│   ├── recommender.py
│   ├── requirements.txt
│   ├── .env.example
│   │
│   ├── utils/
│   │   ├── topic_analyzer.py
│   │   ├── youtube_api.py
│   │   └── image_provider.py
│   │
│   └── data/
│       └── fallback_data.py
│
├── ARCHITECTURE.md
├── README.md
└── .gitignore
```

---

## ⚙️ Tech Stack

- **Backend**: Python, Flask  
- **Frontend**: HTML, CSS, JavaScript  
- **APIs Used**:
  - YouTube Data API v3
  - Unsplash API
- **Environment Management**: python-dotenv  

---

## 🚀 Quick Start

### Clone Repository
```bash
git clone <your-github-repo-link>
cd learnmate-ai_chatbot
```

### Create & Activate Virtual Environment
```bash
python -m venv venv
```

```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Install Dependencies
```bash
pip install -r Backend/requirements.txt
```

### Run Application
```bash
python Backend/app.py
```

Open browser at:
```
http://localhost:5000
```

---

## 📥 Example Queries

- Explain data science  
- Learn Python for beginners  
- What is CNN?  
- Decision Tree tutorial  

---

## 🗃 Database

❌ No database is used in this version.
The chatbot is designed to be stateless and lightweight.

Chat history persistence and user profiles can be added as future enhancements.

---

## 📜 License

Educational & internship evaluation purpose only.

---

## 👨‍💻 Author

**Prajwal Kindre**  
AI/ML Developer
