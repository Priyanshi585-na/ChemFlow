# __CHEMFLOW__
A full-stack application with a Web + Desktop application that allows users to upload a CSV file containing a list of chemical equipment. The Django backend parses the data, perform analysis, and provide summary statistics via API. 
Both React (Web) and PyQt5 (Desktop) frontends consumes this API to display data tables, charts, and summaries.

## __Repository Structure__

ChemFlow/

|- backend/

|- frontend-web/

|- frontend-desktop/

|- README.md


## __Prerequisites__

- Node.js (v18+ recommended)
- Python (3.10+ recommended)
- Database: SQLite

## __Backend Setup__

$`cd backend`$

__Create virtual environment__
```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

__Install dependencies__

`pip install -r requirements.txt`

__Environment variables__

Create a .env file:

```
SECRET_KEY=your_secret_key
DEBUG=True
DATABASE_URL=...
```

__Run migrations__

`python manage.py migrate`

__Start backend server__

`python manage.py runserver`

Backend runs at

`http://127.0.0.1:8000/`

## Frontend Web (React)

This folder contains the web-based frontend built with React.

### Prerequisites
- Node.js (v18 or higher)
- npm

### Setup Instructions

```bash
cd frontend-web
```

Install dependencies:

```bash
npm install
```

### Environment Variables

Create a `.env` file in `frontend-web/`:

```
VITE_API_URL=http://127.0.0.1:8000
```

Adjust the URL if your backend runs on a different host or port.

### Run the Development Server

```bash
npm run dev
```

The app will be available at:

```
http://localhost:5173/
```

### Notes
- Ensure the backend server is running before using the web app.
- `node_modules/` is intentionally not committed.
- To create a production build:

```bash
npm run build
```

---

## Frontend Desktop (PyQt5)

This folder contains the desktop application built using PyQt5.

### Prerequisites
- Python 3.10 or higher
- pip
- Virtual environment support

### Setup Instructions

```bash
cd frontend-desktop
```

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Run the Desktop Application

```bash
python main.py
```

(Replace `main.py` with the actual entry file if different.)

### Notes
- The desktop app may communicate with the backend API — ensure the backend is running.
- The virtual environment folder (`venv/`) is not committed.
- Verify Python version if dependency installation fails.

---

## Running the Full System

1. Start the backend server
2. Start the React web frontend
3. Launch the PyQt5 desktop application
