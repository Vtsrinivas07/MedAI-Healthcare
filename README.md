# MedAI

MedAI is a full-stack healthcare web application built with a React frontend and a FastAPI backend.  
It provides AI-assisted health support, prescription handling, medicine reminders, lab bookings, and pharmacy ordering in one platform.

## Project Structure

```
MedAI/
├── backend/                    # FastAPI backend, ML services, and medical data
│   ├── config/                 # Database, Redis, and app settings
│   ├── medical_docs/           # Clinical reference text used by the AI services
│   ├── middleware/             # Auth, error handling, and rate limiting
│   ├── models/                 # Domain models and ML assets
│   │   └── weights/            # Trained model files
│   ├── routes/                 # API route handlers
│   └── services/               # Diagnosis, RAG, analytics, and notification logic
├── frontend/                   # React + Vite frontend
│   ├── public/                 # Static assets
│   └── src/
│       ├── components/         # Shared UI and layout components
│       ├── context/            # Auth and theme state
│       ├── pages/              # Application pages for patient, doctor, and admin flows
│       ├── services/           # Frontend API helpers
│       └── styles/             # Global styling
├── MedMNIST.ipynb              # Notebook for image classification experimentation
└── README.md
```

## Main Features

- AI chat and health analysis
- Symptom, image, and multimodal diagnosis workflows
- User authentication and profile management
- Medicine reminders and prescription support
- Lab test booking and report handling
- Pharmacy product browsing and order flow
- Doctor, patient, and admin dashboards
- Medical document extraction, analytics, and reminder scheduling

## Backend Overview

The backend is organized into the following functional areas:

- `config/` for database, Redis, and environment settings
- `middleware/` for authentication, rate limiting, and error handling
- `models/` for application data models and ML-related label/mapping files
- `routes/` for the API endpoints exposed to the frontend
- `services/` for AI orchestration, diagnosis pipelines, document extraction, analytics, and notifications
- `medical_docs/` for curated clinical text used by retrieval and guidance features

## Frontend Overview

The frontend is split into reusable UI building blocks and feature pages:

- `components/` for shared layouts, navigation, and UI primitives
- `context/` for auth and theme state
- `pages/` for patient, doctor, and admin screens such as chat, consultations, dashboards, lab tests, medicine reminders, and pharmacy
- `services/` for client-side API integration
- `styles/` for global styling

## Local Setup

### Backend

From the `backend` folder, install dependencies once (uses your default `python` / `pip`; no virtual environment is required):

```bash
cd backend
pip install -r requirements.txt
python main.py
```

On Windows you can use `py -m pip install -r requirements.txt` and `py main.py` if `python` is not on your PATH.

If you use a virtual environment (`.venv`) for isolation, the editor is configured not to auto-activate it in the integrated terminal; run `python main.py` the same way.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Notes

- Configure required environment variables in `backend/.env` and `frontend/.env`.
- Keep API keys and secrets out of version control.

## License

This project is for educational and development use.
