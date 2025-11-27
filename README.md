# AI-Powered GitHub Issue Assistant

A "Craft" by Seedling Labs. This application helps developers efficiently understand and prioritize GitHub issues using AI. It fetches issue details from GitHub and uses Google's Gemini API to provide a structured summary, classification, and priority score.

## Features
- **AI Analysis**: Summarizes issues, determines priority, and suggests labels.
- **Rich UI**: Premium, responsive interface built with React and Vanilla CSS.
- **Real-time**: Fetches live data from GitHub.
- **Robustness**: Includes caching, input truncation, and error handling.

## Tech Stack
- **Backend**: Python, FastAPI
- **Frontend**: React, Vite
- **AI**: Google Gemini API (gemini-2.0-flash)
- **Integration**: GitHub REST API

## Setup Instructions

### Prerequisites
- Node.js (v18+)
- Python (v3.8+)
- Google Gemini API Key

### 1. Backend Setup (Python)
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   ```
3. Activate the virtual environment:
   - **Mac/Linux**:
     ```bash
     source venv/bin/activate
     ```
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Create a `.env` file in the `backend` directory with your API keys:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   GITHUB_TOKEN=your_github_token  # Optional, but recommended
   ```
6. Start the server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://localhost:8000`.

### 2. Frontend Setup (React)
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
   The application will open at `http://localhost:5173`.

## Setup environment variables
add your API keys to the `.env` file in the `backend` directory.
Gemini API Key: your key
GitHub Token: your token

## Project Structure
```
.
├── backend/
│   ├── main.py           # FastAPI entry point
│   ├── services.py       # GitHub & Gemini integration logic
│   ├── requirements.txt  # Python dependencies
│   └── .env              # API keys (not committed)
├── frontend/
│   ├── src/              # React source code
│   ├── public/           # Static assets
│   └── package.json      # Node.js dependencies
└── README.md             # Documentation
```
