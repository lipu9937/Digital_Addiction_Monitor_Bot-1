# Digital Addiction Monitor Bot

A full stack chatbot project that analyzes digital habits and provides a digital addiction risk score with useful recommendations.

## Project Structure

- `backend/` contains the FastAPI server
- `frontend/` contains the React and Vite frontend

## Features

- Chat style digital wellness assistant
- Calculates addiction risk score from user inputs
- Gives personalized recommendations
- Modern frontend dashboard
- Backend and frontend are fully integrated through API

## Tech Stack

- Backend: FastAPI
- Frontend: React + Vite
- API communication: Fetch API

## Setup Instructions

### 1. Clone or extract the project

If you received a zip file, extract it first.

### 2. Start the backend

Open terminal 1 and run:

```bash
cd digital_addiction_monitor_bot/backend
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### Linux or macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the backend server:

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Backend will run on:

```bash
http://127.0.0.1:8000
```

### 3. Start the frontend

Open terminal 2 and run:

```bash
cd digital_addiction_monitor_bot/frontend
npm install
npm run dev
```

Frontend will run on:

```bash
http://127.0.0.1:5173
```

## How the Integration Works

- Frontend sends a POST request to `http://127.0.0.1:8000/chat`
- Backend calculates score, risk level, and recommendations
- Frontend displays the result in a dashboard style interface

## Example API Request

```json
{
  "message": "Help me improve my digital habits",
  "screen_time_hours": 6,
  "unlock_count": 95,
  "social_media_hours": 3.5,
  "sleep_hours": 6.5,
  "age_group": "adult"
}
```

## Example API Test with cURL

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Check my risk","screen_time_hours":6,"unlock_count":95,"social_media_hours":3.5,"sleep_hours":6.5,"age_group":"adult"}'
```

## Build Frontend for Production

```bash
cd digital_addiction_monitor_bot/frontend
npm run build
```

## Notes

- Make sure backend is running before using frontend
- You can change the API URL inside `frontend/src/App.jsx` if needed
- CORS is enabled in backend for local development

## Future Improvements

- Add authentication
- Store user history in a database
- Add real charts and trend tracking
- Add chatbot memory and AI integration
