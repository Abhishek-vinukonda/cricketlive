# 🏏 CricLive

### A Python & Flask Cricket Information Web Application

CricLive is a web-based cricket application built with **Python, Flask, and SQLite**. It provides a simple interface for exploring cricket-related information such as teams, players, standings, and match data.

The project was built to practice **Python web development, backend development, database integration, and deployment** while creating a practical cricket-focused application.

---

## 🚀 Features

* 🏏 Cricket information dashboard
* 📊 Team standings
* 👤 Player information
* 🏆 Match-related data
* 🗄️ SQLite database integration
* 🌐 Flask-based web application
* 📱 Responsive web interface
* 🚀 Deployed web application

---

## 🛠️ Tech Stack

| Technology       | Purpose                |
| ---------------- | ---------------------- |
| **Python**       | Backend programming    |
| **Flask**        | Web framework          |
| **SQLite**       | Database               |
| **HTML5**        | Frontend structure     |
| **CSS3**         | Styling                |
| **Jinja2**       | Dynamic HTML templates |
| **Git & GitHub** | Version control        |
| **Railway**      | Deployment             |

---

## 🏗️ Application Architecture

```text
                    ┌──────────────────┐
                    │      Browser     │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │   Flask Server   │
                    │     (Python)     │
                    └────────┬─────────┘
                             │
                 ┌───────────┴───────────┐
                 │                       │
                 ▼                       ▼
          ┌──────────────┐       ┌──────────────┐
          │   Routes     │       │   Templates  │
          │   /views     │       │    Jinja2    │
          └──────┬───────┘       └──────────────┘
                 │
                 ▼
          ┌──────────────┐
          │    SQLite    │
          │   Database   │
          └──────────────┘
```

---

## 📂 Project Structure

```text
cricketlive/
│
├── app.py
├── database/
│
├── templates/
│   ├── index.html
│   ├── standings.html
│   ├── players.html
│   └── about.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── requirements.txt
├── README.md
└── .gitignore
```

> The exact structure may vary depending on the current version of the project.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Abhishek-vinukonda/cricketlive.git
```

### 2. Open the project

```bash
cd cricketlive
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

#### Windows — PowerShell

```powershell
venv\Scripts\Activate.ps1
```

#### Windows — CMD

```cmd
venv\Scripts\activate
```

#### Git Bash

```bash
source venv/Scripts/activate
```

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Run the Flask application:

```bash
python app.py
```

The application will normally be available at:

```text
http://127.0.0.1:5000
```

Open the address in your browser.

---

## 🌐 Live Demo

🚀 **Live Application:**
[Add your Railway deployment URL here]

---

## 📸 Screenshots

Add screenshots of the main pages here.

### Home Page

![CricLive Home Page](screenshots/home.png)

### Standings

![CricLive Standings](screenshots/standings.png)

### Players

![CricLive Players](screenshots/players.png)

---

## 💡 What I Learned

Building CricLive helped me gain practical experience with:

* Python backend development
* Flask routing
* HTML templates and Jinja2
* SQLite database integration
* CRUD-style data handling
* Web application structure
* Git and GitHub
* Deployment
* Debugging and maintaining a web application

---

## 🔮 Future Improvements

Planned improvements include:

* 🔴 Live match updates
* 📡 Integration with a cricket API
* 📊 Detailed player statistics
* 🏆 Tournament information
* 🔔 Match notifications
* 📈 Advanced statistics and analytics
* 📱 Improved mobile experience
* ⚡ Better performance and caching

---

## 👨‍💻 Author

### Abhishek Vinukonda

Cybersecurity Student | Python Developer

Interested in:

* 🛡️ Cybersecurity
* 🐍 Python
* 🤖 AI & Automation
* 🌐 Web Development
* 🔐 Security Engineering

---

## 📄 License

This project is available for educational and personal use.

---

⭐ If you find this project interesting, consider giving the repository a star.
