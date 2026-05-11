# 🏥 MedAI - AI-Powered Healthcare Platform

An intelligent healthcare platform that leverages artificial intelligence and medical image analysis to provide comprehensive diagnostic support, health monitoring, medicine management, and AI-powered consultations.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Setup & Configuration](#setup--configuration)
- [Running the Application](#running-the-application)
- [Disease Classification](#disease-classification)
- [API Endpoints](#api-endpoints)
- [Development](#development)
- [Database Models](#database-models)
- [License](#license)

---

## 🎯 Overview

MedAI is a comprehensive healthcare platform that combines modern web technologies with cutting-edge AI capabilities. The platform provides:

- **Medical Image Diagnosis**: AI-powered analysis of medical images across 4 different modalities
- **Symptom-based Diagnosis**: Intelligent diagnosis based on symptoms and medical history
- **Health Tracking**: Monitor vital signs, lab tests, and health metrics
- **Medicine Management**: Track prescriptions and medicines with automated reminders
- **AI Chat Assistant**: Real-time health consultations powered by LLMs
- **Doctor Consultations**: Connect with verified healthcare professionals
- **Pharmacy Integration**: Browse and order medicines and medical products

**Total Disease Classes Supported**: 36 across 4 medical imaging modalities

---

## ✨ Features

### 🔐 Authentication & Security
- User registration and login with email verification
- Google OAuth integration for seamless sign-up
- Role-based access control (User, Doctor, Admin)
- JWT-based authentication
- Encrypted password storage with bcrypt
- Rate limiting and API security

### 🩺 Medical Image Diagnosis
- **Skin Lesion Detection** (7 classes) - Dermatology analysis
- **Chest X-Ray Analysis** (14 classes) - Respiratory & cardiac conditions
- **Eye Disease Detection** (4 classes) - OCT scan analysis
- **Organ Classification** (11 classes) - CT scan organ identification
- Multi-label classification for chest X-rays (detect multiple conditions)
- Real-time modality detection and image preprocessing

### 💬 AI Chat & Consultation
- Real-time health consultations with AI assistant
- Powered by OpenAI GPT and Google Generative AI
- RAG (Retrieval-Augmented Generation) for medical knowledge
- Document upload support (PDF, DOCX, images)
- Chat history persistence

### 📊 Health Analytics
- Vital signs tracking (temperature, blood pressure, heart rate, etc.)
- Lab test management and result analysis
- Health analytics and trend visualization
- Personalized health recommendations

### 💊 Medicine & Prescription Management
- Browse comprehensive medicine database
- Track active prescriptions
- Automated medicine reminder system
- Dosage tracking and adherence monitoring
- Prescription generation and management

### 🛒 Pharmacy Integration
- Medical products catalog
- Shopping cart functionality
- Order management system
- Prescription-based order fulfillment

### 🏥 Doctor Services
- Doctor profile management and verification
- Appointment scheduling
- Consultation history
- Medical credentials verification

---

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI 0.109.0
- **Server**: Uvicorn
- **Language**: Python 3.x

### Databases & Cache
- **Primary Database**: MongoDB
- **Cache & Sessions**: Redis
- **Async Support**: Motor (MongoDB async driver)

### AI & Machine Learning
- **LLMs**: OpenAI, Google Generative AI
- **RAG Framework**: LangChain with FAISS
- **Medical Imaging**: MedMNIST, TorchVision, Timm
- **Deep Learning**: PyTorch
- **Embeddings**: Sentence Transformers
- **Vector DB**: ChromaDB, FAISS

### Authentication & Security
- **JWT**: python-jose with cryptography
- **OAuth**: Google Auth integration
- **Hashing**: bcrypt

### Frontend
- **Framework**: React 18.3.1
- **Build Tool**: Vite 5.1.4
- **Styling**: Tailwind CSS 3.4.1
- **Routing**: React Router 6.22.0
- **Animations**: Framer Motion 11.0.5
- **Charts**: Recharts 2.12.0
- **Icons**: Lucide React 0.344.0
- **HTTP Client**: Axios

### Document Processing
- **PDF**: PyPDF, PyMuPDF
- **Documents**: python-docx

### Notifications & Communication
- **SMS**: Twilio
- **Email**: SendGrid

---

## 📁 Project Structure

```
MedAi/
├── backend/                          # FastAPI backend
│   ├── main.py                       # Application entry point
│   ├── requirements.txt              # Python dependencies
│   ├── config/                       # Configuration modules
│   │   ├── database.py              # MongoDB connection
│   │   ├── redis.py                 # Redis configuration
│   │   └── settings.py              # App settings
│   ├── models/                       # Database models
│   │   ├── user.py                  # User model
│   │   ├── health.py                # Health records
│   │   ├── medicine.py              # Medicine catalog
│   │   ├── prescription.py          # Prescriptions
│   │   ├── disease_mappings.py      # Disease classifications
│   │   └── ...                      # Other models
│   ├── routes/                       # API endpoints
│   │   ├── auth.py                  # Authentication routes
│   │   ├── chat.py                  # Chat/consultation routes
│   │   ├── diagnosis.py             # Diagnosis routes
│   │   ├── health.py                # Health tracking routes
│   │   ├── medicine.py              # Medicine routes
│   │   ├── doctor.py                # Doctor routes
│   │   └── ...                      # Other routes
│   ├── services/                     # Business logic
│   │   ├── ai_service.py            # AI interactions
│   │   ├── image_diagnosis_service.py # Medical image analysis
│   │   ├── modality_detector.py     # Image modality detection
│   │   ├── diagnosis_orchestrator.py # Diagnosis coordination
│   │   ├── rag_service.py           # RAG implementation
│   │   ├── health_analytics.py      # Health data analysis
│   │   └── ...                      # Other services
│   ├── middleware/                   # Middleware
│   │   ├── auth.py                  # Auth middleware
│   │   ├── error_handler.py         # Error handling
│   │   └── rate_limiter.py          # Rate limiting
│   ├── scripts/                      # Utility scripts
│   │   ├── setup_models_simple.py   # Model setup
│   │   ├── seed_demo_doctors.py     # Demo data seeding
│   │   └── ...                      # Other scripts
│   └── medical_docs/                 # Medical knowledge base
│       ├── common_conditions.txt
│       ├── medication_guidelines.txt
│       └── ...
├── frontend/                         # React frontend
│   ├── src/
│   │   ├── App.jsx                  # Root component
│   │   ├── main.jsx                 # Entry point
│   │   ├── components/              # Reusable components
│   │   ├── context/                 # React context
│   │   ├── pages/                   # Page components
│   │   └── services/                # API services
│   ├── index.html                   # HTML entry point
│   ├── tailwind.config.js           # Tailwind config
│   ├── vite.config.js               # Vite config
│   └── package.json                 # Node dependencies
├── BTech_SRMAP_Project_report/       # Project documentation
│   ├── BTechProjectTemplate.tex
│   ├── chapters/                    # Report chapters
│   └── ...
├── DISEASE_CLASSES.md               # Detailed disease classification
├── main.tex                         # Additional documentation
├── setup_models.sh                  # Linux setup script
├── setup_models.bat                 # Windows setup script
└── README.md                        # This file
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8+ (for backend)
- Node.js 16+ (for frontend)
- MongoDB (local or Atlas)
- Redis (optional, for rate limiting and caching)

### Backend Setup

1. **Clone and navigate to the project:**
   ```bash
   cd d:\MedAi\backend
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file in the backend directory:
   ```env
   # Database
   MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/
   
   # Redis
   REDIS_URL=redis://localhost:6379
   
   # AI/LLM
   OPENAI_API_KEY=your_openai_key
   GOOGLE_API_KEY=your_google_api_key
   
   # Authentication
   SECRET_KEY=your_jwt_secret_key
   ALGORITHM=HS256
   
   # Email/SMS
   SENDGRID_API_KEY=your_sendgrid_key
   TWILIO_ACCOUNT_SID=your_twilio_sid
   TWILIO_AUTH_TOKEN=your_twilio_token
   
   # Google OAuth
   GOOGLE_CLIENT_ID=your_google_client_id
   GOOGLE_CLIENT_SECRET=your_google_client_secret
   ```

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd d:\MedAi\frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Create `.env` file (if needed):**
   ```env
   VITE_API_URL=http://localhost:8000
   VITE_GOOGLE_CLIENT_ID=your_google_client_id
   ```

---

## ⚙️ Setup & Configuration

### Download Pre-trained Models

The platform uses pre-trained medical image models from MedMNIST. Download them:

**Windows:**
```bash
cd backend
python scripts/setup_models_simple.py
```

**Linux/Mac:**
```bash
cd backend
python scripts/setup_models_simple.py
```

Or use the batch scripts:
```bash
setup_models.bat  # Windows
./setup_models.sh # Linux/Mac
```

### Database Setup

1. **MongoDB**: Ensure MongoDB is running and configured in `.env`
2. **Redis** (Optional): Start Redis for rate limiting and caching
   ```bash
   redis-server
   ```

### Seed Demo Data (Optional)

```bash
cd backend
python scripts/seed_demo_doctors.py
python scripts/seed_demo_patient.py
python scripts/seed_products.py
```

---

## 🏃 Running the Application

### Start Backend Server

```bash
cd backend
uvicorn main:app --reload --port 8000
```

API Documentation will be available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Start Frontend Development Server

```bash
cd frontend
npm run dev
```

Frontend will run at: http://localhost:5173

### Build Frontend for Production

```bash
cd frontend
npm run build
npm run preview
```

---

## 🩺 Disease Classification

MedAI supports **36 disease classes** across 4 medical imaging modalities:

### 1. 🩺 Skin (Dermatology) - 7 Classes
- Actinic keratoses and intraepithelial carcinoma
- Basal cell carcinoma
- Benign keratosis-like lesions
- Dermatofibroma
- Melanoma
- Melanocytic nevi
- Vascular lesions

### 2. 🫁 Chest (X-Ray) - 14 Classes
- Atelectasis, Cardiomegaly, Effusion
- Infiltration, Mass, Nodule
- Pneumonia, Pneumothorax
- Consolidation, Edema, Emphysema
- Fibrosis, Pleural Thickening, Hernia

### 3. 👁️ Eye (OCT Scan) - 4 Classes
- Choroidal neovascularization
- Diabetic macular edema
- Drusen
- Normal

### 4. 🧠 Brain/Organs (CT Scan) - 11 Classes
- Bladder, Femur (left/right), Heart
- Kidney (left/right), Liver
- Lung (left/right), Pancreas, Spleen

For detailed information, see [DISEASE_CLASSES.md](DISEASE_CLASSES.md)

---

## 📡 API Endpoints

### Authentication (`/api/auth`)
- `POST /register` - Register new user
- `POST /login` - User login
- `POST /logout` - User logout
- `POST /refresh-token` - Refresh JWT token
- `POST /google-login` - Google OAuth login

### Health Tracking (`/api/health`)
- `GET /vitals` - Get user vital signs
- `POST /vitals` - Log vital signs
- `GET /analytics` - Get health analytics

### Medical Diagnosis (`/api/diagnosis`)
- `POST /image-diagnosis` - Diagnose from medical image
- `POST /symptom-diagnosis` - Diagnose from symptoms
- `POST /multimodal-diagnosis` - Combined diagnosis

### AI Chat (`/api/chat`)
- `POST /message` - Send chat message
- `GET /history` - Get chat history
- `POST /upload-document` - Upload medical documents

### Medicine Management (`/api/medicine`)
- `GET /catalog` - Browse medicine catalog
- `GET /search` - Search medicines
- `POST /reminders` - Set medicine reminders

### Prescriptions (`/api/prescriptions`)
- `GET /` - Get user prescriptions
- `POST /` - Create prescription
- `GET /{id}` - Get prescription details

### Products & Pharmacy (`/api/products`)
- `GET /` - Get product catalog
- `GET /search` - Search products
- `POST /cart` - Add to cart

### Doctor Services (`/api/doctor`)
- `GET /` - Get available doctors
- `POST /consultations` - Request consultation
- `GET /appointments` - Get appointments

### Orders (`/api/orders`)
- `POST /` - Create order
- `GET /` - Get user orders
- `GET /{id}` - Get order details

For complete API documentation with request/response schemas:
- Visit Swagger UI: http://localhost:8000/docs
- Visit ReDoc: http://localhost:8000/redoc

---

## 👨‍💻 Development

### Linting & Formatting (Frontend)

```bash
cd frontend

# Check linting
npm run lint

# Fix linting issues
npm run lint:fix

# Format code
npm run format
```

### Testing

Run test scripts:
```bash
cd backend

# Test all modalities
python test_all_modalities.py

# Test specific functionality
python test_models.py
python test_modality_detection.py
python test_bone_detection.py
```

### Project Structure Notes

- **Services**: Contain business logic and AI/ML operations
- **Routes**: Define API endpoints
- **Models**: MongoDB document schemas
- **Middleware**: Request/response processing
- **Config**: Configuration and connection setup

---

## 🗄️ Database Models

### Core Models
- **User** - User profiles, authentication
- **Health** - Vital signs and health records
- **Medicine** - Medicine catalog and information
- **Prescription** - User prescriptions
- **LabTest** - Lab test results
- **Order** - Medicine orders
- **Product** - Pharmacy products
- **Doctor** - Doctor profiles and credentials
- **Chat** - Chat message history
- **Consultation** - Doctor consultations

See `backend/models/` for detailed model definitions.

---

## 🔄 Workflow Examples

### Image-Based Diagnosis
1. User uploads medical image
2. System detects modality (Skin/Chest/Eye/Brain)
3. AI model analyzes image
4. System returns predictions with confidence scores
5. Results saved to health records

### Symptom-Based Diagnosis
1. User inputs symptoms and medical history
2. AI processes information using RAG
3. System returns possible conditions with severity
4. Doctor consultation recommended for confirmation

### Health Tracking
1. User logs vital signs
2. System stores in MongoDB
3. Analytics engine processes trends
4. User receives health recommendations

### AI Consultation
1. User sends message to AI assistant
2. RAG retrieves relevant medical knowledge
3. LLM generates personalized response
4. System handles document uploads for analysis

---

## 📝 Environment Variables Reference

```env
# MongoDB
MONGODB_URL=                    # MongoDB connection string

# Redis
REDIS_URL=                      # Redis connection URL

# OpenAI
OPENAI_API_KEY=                 # API key for GPT models

# Google
GOOGLE_API_KEY=                 # API key for Generative AI
GOOGLE_CLIENT_ID=               # OAuth client ID
GOOGLE_CLIENT_SECRET=           # OAuth client secret

# JWT
SECRET_KEY=                     # Secret key for JWT signing
ALGORITHM=HS256                 # JWT algorithm

# Email/SMS
SENDGRID_API_KEY=               # SendGrid API key
TWILIO_ACCOUNT_SID=             # Twilio account SID
TWILIO_AUTH_TOKEN=              # Twilio auth token

# Server
HOST=localhost
PORT=8000
FRONTEND_URL=http://localhost:5173
```

---

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Commit changes: `git commit -m 'Add your feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Open a Pull Request

---

## 📄 License

This project is part of a BTech SRMAP project. See [BTech_SRMAP_Project_report/](BTech_SRMAP_Project_report/) for additional information.

---

## 📞 Support & Contact

For issues, questions, or contributions, please refer to the project documentation and the detailed comments within the codebase.

### Key Documentation Files
- [DISEASE_CLASSES.md](DISEASE_CLASSES.md) - Complete disease classification reference
- [BTech_SRMAP_Project_report/](BTech_SRMAP_Project_report/) - Detailed project documentation
- [backend/medical_docs/](backend/medical_docs/) - Medical knowledge base

---

**Last Updated**: May 2026
**Version**: 2.0.0
