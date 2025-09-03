# Me-API Playground 🚀

This project is a full-stack personal portfolio application built as a technical assessment for a Backend & AI Intern role. It features a **FastAPI** backend that serves a RESTful API, a **SQLite** database managed with **SQLAlchemy**, and an interactive frontend built with **Streamlit**.

---
## Live URLs

* **Live Streamlit Frontend:** `[Paste your deployed Streamlit URL here]`
* **Live FastAPI Docs:** `[Paste your deployed FastAPI /docs URL here]`

---
## Tech Stack

* **Backend:** Python, FastAPI
* **Database:** SQLAlchemy, SQLite
* **Frontend:** Streamlit
* **Deployment:** Render (or other service)
* **DevOps:** Git, GitHub

---
## Project Architecture

The application is built with a decoupled architecture:

* **🖥️ Backend (FastAPI):** A robust API server that handles all business logic, including creating, reading, and managing data for profiles, skills, and projects.
* **💾 Database (SQLite):** A relational database for storing all application data.
* **🎨 Frontend (Streamlit):** A user-friendly web interface that communicates with the backend via HTTP requests to create and display portfolio information.

[Image of a simple three-tier web application architecture]

---
## Local Setup and Installation

### Prerequisites
* Python 3.8+
* A package manager like `pip`

### Instructions
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/me-api-playground.git](https://github.com/your-username/me-api-playground.git)
    cd me-api-playground
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    # On Windows, use: venv\Scripts\activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

---
## How to Run

You need two separate terminals to run the full application.

###
