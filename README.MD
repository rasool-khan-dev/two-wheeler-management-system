# 🏍️ Two-Wheeler Service Management System

A role-based web application for managing two-wheeler service operations — built with Python Flask and SQLite.

---

## 📌 About

This system streamlines the workflow of a two-wheeler service center by providing separate dashboards for admins and mechanics. Admins can register service requests, assign them to mechanics, and track progress. Mechanics can view their assigned tasks and update service statuses in real time.

---

## ✨ Features

### Admin

- Secure login with role-based access
- Add new service requests (vehicle number, customer info, service type)
- View all services with status and assignment details
- Assign services to mechanics
- Delete service records
- Dashboard stats: total services, pending count, active today
- Frequent vehicle detection (vehicles serviced 3+ times)
- Mechanic workload overview

### Mechanic

- Separate login and dashboard
- View only assigned services
- Update service status: Pending → In Progress → Completed
- Personal task summary (total, pending, in-progress, completed)

---

## 🛠️ Tech Stack

| Layer    | Technology        |
| -------- | ----------------- |
| Backend  | Python, Flask     |
| Database | SQLite            |
| Frontend | HTML, CSS, Jinja2 |
| Server   | Gunicorn          |
| Hosting  | Render            |

---

## 📁 Project Structure

```
Two-Wheeler-Management/
├── app.py                  # App entry point, blueprint registration
├── Procfile                # Gunicorn start command for Render
├── requirements.txt        # Python dependencies
├── database/
│   └── database.db         # SQLite database (auto-created)
├── models/
│   ├── user_model.py       # User table, auth logic, default users
│   └── service_model.py    # Services table, frequent vehicle & load queries
├── routes/
│   ├── auth_routes.py      # Login, logout
│   ├── admin_routes.py     # Admin dashboard, add/view/assign/delete service
│   └── mechanic_routes.py  # Mechanic dashboard, services, status update
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── admin_dashboard.html
│   ├── add_service.html
│   ├── view_services.html
│   ├── mechanic_dashboard.html
│   └── mechanic_services.html
└── static/
    ├── css/
    └── images/
```

---

## 🚀 Run Locally

### Prerequisites

- Python 3.10+
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/maviashariff/Two-Wheeler-Management.git
cd Two-Wheeler-Management

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Visit `http://127.0.0.1:5000` in your browser.

---

## 🔐 Default Login Credentials

| Role     | Username | Password |
| -------- | -------- | -------- |
| Admin    | admin    | admin12  |
| Mechanic | mech1    | mech123  |
| Mechanic | mech2    | mech123  |
| Mechanic | mech3    | mech123  |

---

## 🌐 Deployment (Render)

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → New Web Service
3. Connect your GitHub repo
4. Set the following:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Environment Variable:** `SECRET_KEY` = your secret string
5. Deploy

---

## 👨‍💻 Developed By

**Mavia Shariff**
Full Stack dev
https://maviashariff.github.io/MavsPortfolio/
BCA Final Year — St. Philomena's College, Bannimantap, Mysuru
Roll No: SB230347
