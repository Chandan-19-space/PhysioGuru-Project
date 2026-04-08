# 🧘‍♂️ PhysioGuru: A Virtual Rehab Assistant using Pose Detection with CNN-LSTM

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-3.4-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)

**PhysioGuru** is a comprehensive full-stack tele-rehabilitation platform designed to bridge the gap between clinical physical therapy and home recovery. It acts as a "Magic Mirror," using Computer Vision to analyze user movements in real-time, correct posture via audio/visual feedback, and track long-term recovery progress.

---

## 🚀 Key Features

### 1. 📹 Real-Time Live Rehabilitation
*   **Computer Vision Engine:** Uses **MediaPipe** to extract 33 skeletal landmarks.
*   **Action Recognition:** A custom-trained **CNN-LSTM** hybrid model classifies 19 orthopedic exercises (Squats, Lunges, Leg Raises, etc.).
*   **Form Correction:** Calculates geometric angles in real-time to detect errors (e.g., "Knees caving in") and provides instant Text-to-Speech feedback.
*   **Smart Counters:** Finite State Machine (FSM) logic to count repetitions and sets accurately.

### 2. 📊 Patient Dashboard & Analytics
*   **Visualization:** Interactive Recharts (Wave, Pie, Bar charts) showing accuracy trends, muscle focus, and calorie burn.
*   **PDF Reporting:** Generates medical-grade progress reports using **ReportLab**, including bio-data and session history.

### 3. 🤖 AI Assistant (GenAI)
*   **Context-Aware Chatbot:** Powered by **Mistral AI**, it provides advice tailored to the user's specific injury (e.g., ACL Tear) and diet (e.g., Vegan).
*   **Adaptive Planning:** Generates personalized weekly exercise and nutrition plans saved directly to the user's profile.

### 4. 🔐 Security & User Management
*   **Authentication:** JWT-based stateless authentication.
*   **Profile Management:** Tracks BMI, Pain Levels (1-10 scale), and Rehabilitation Goals.

---

## 🛠️ System Architecture

The project follows a **Monorepo** structure with a decoupled Client-Server architecture.

### **Backend (Python)**
*   **Framework:** FastAPI (High-performance Async API).
*   **Database:** PostgreSQL (with SQLAlchemy ORM).
*   **ML Engine:** TensorFlow (Keras) + MediaPipe + OpenCV.
*   **Real-time Communication:** WebSockets for video frame streaming.

### **Frontend (JavaScript)**
*   **Framework:** React (Vite).
*   **Styling:** Tailwind CSS (Dark Mode / Glassmorphism design).
*   **State Management:** Context API.
*   **Charts:** Recharts.

---

## ⚙️ Installation Guide

### Prerequisites
*   Python 3.11+
*   Node.js (LTS Version)
*   PostgreSQL (Running locally on port 5432)
*   Git

## 1. Clone the Repository

~~~bash
git clone https://github.com/YourUsername/PhysioGuru.git
cd PhysioGuru
~~~

---

## 2. Backend Setup

Navigate to the backend folder and set up the Python environment.

~~~bash
cd backend

# Create Virtual Environment
python -m venv venv

# Activate Environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install Dependencies (includes TensorFlow, FastAPI, MediaPipe)
pip install -r requirements.txt
~~~

### Configuration (.env)

Create a `.env` file inside the `backend/` directory and add your credentials:

~~~env
# --- API CONFIG ---
PROJECT_NAME="PhysioGuru"
API_V1_STR="/api/v1"

# --- SECURITY ---
SECRET_KEY="your_generated_secret_key_here"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=11520

# --- DATABASE ---
POSTGRES_SERVER=localhost
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_db_password
POSTGRES_DB=physioguru

# --- AI ASSISTANT ---
MISTRAL_API_KEY=your_mistral_api_key_here

# --- CORS ---
BACKEND_CORS_ORIGINS=["http://localhost:5173", "http://127.0.0.1:5173"]
~~~

### Train the Model

Before running the application, generate the AI model (`.h5` file) from the datasets.

~~~bash
# Ensure venv is active
python train_model.py
~~~

### Run Backend Server

~~~bash
uvicorn app.main:app --reload
~~~

---

## 3. Frontend Setup

Open a new terminal and install frontend dependencies.

~~~bash
cd frontend
npm install
~~~

### Run Frontend Server

~~~bash
npm run dev
~~~
## ⚠️ Local Configuration (Files Not on GitHub)

For security and performance reasons, specific backend components (Virtual Environment, Secrets, and Datasets) are **excluded** from this repository.

When setting up the project locally, your `backend` folder should look like the reference image below:

![Backend Local Structure](backend_setup.png)

### 📋 How to Restore Missing Files

| Missing Folder/File | Reason for Exclusion | How to Setup Locally |
| :--- | :--- | :--- |
| **`backend/.env`** | **Security:** Contains sensitive API Keys (Mistral) and Database Passwords. | Create a new file named `.env` inside `backend/` and fill in your credentials as shown in the "Configuration" section above. |
| **`backend/venv/`** | **Compatibility:** Python environments are specific to your operating system. | Run `python -m venv venv` inside the `backend/` folder, then install dependencies using `pip install -r requirements.txt`. |
| **`backend/Datasets/`** | **Size Limit:** Contains raw video data (GBs) which exceeds GitHub's limits. | Create a folder named `Datasets` inside `backend/` and place your exercise video subfolders there **only if** you intend to re-train the AI model. |
