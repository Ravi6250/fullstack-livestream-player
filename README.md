Full-Stack Livestream Application with Overlays
This is a full-stack web application that plays a livestream from an RTSP URL and allows users to create, manage, and display custom overlays on top of the video feed. The application is built with a Python (Flask) backend, a React frontend, and uses FFmpeg for real-time video processing.
Features
Live Streaming: Plays any public RTSP video stream directly in the browser by converting it to HLS in real-time.
Custom Overlays: Add, position, and resize custom text and logo overlays on top of the live video.
Persistent Settings: All overlay configurations (content, position, size) are saved to a MongoDB database.
CRUD API: A robust backend API to Create, Read, Update, and Delete overlay settings.
Modern UI: A clean, responsive, and intuitive user interface built with React.
Tech Stack
Backend: Python (Flask), Flask-PyMongo, FFmpeg
Frontend: React, Axios, React-Player, React-Draggable, React-Resizable
Database: MongoDB
Protocol: RTSP to HLS (HTTP Live Streaming)
How to Set Up and Run This Project
Prerequisites
Python 3.8+: Download
Node.js and npm: Download
MongoDB: An active instance (local or on MongoDB Atlas).
FFmpeg: Must be installed and accessible from your system's command line (added to PATH). You can test this with ffmpeg -version.
1. Backend Setup
code
Bash
# 1. Navigate to the backend folder
cd backend

# 2. Create and activate a Python virtual environment
# On Windows
python -m venv venv
venv\Scripts\activate
# On macOS/Linux
# python3 -m venv venv
# source venv/bin/activate

# 3. Install the required dependencies
pip install Flask Flask-PyMongo Flask-Cors ffmpeg-python python-dotenv

# 4. Create a .env file in the 'backend' folder
# Add your MongoDB connection string to it like this:
# MONGO_URI=mongodb+srv://<user>:<password>@<cluster-url>/livestreamApp?retryWrites=true&w=majority

# 5. Run the Flask server
flask run
```The backend will now be running on `http://localhost:5000`.

### 2. Frontend Setup

```bash
# 1. Open a new terminal and navigate to the frontend folder
cd frontend

# 2. Install the required dependencies
npm install

# 3. Start the React application
npm start
The frontend will now be running on http://localhost:3000 and will open automatically in your browser.
API Documentation
The backend provides the following REST API endpoints for managing overlays.
Base URL: http://localhost:5000
Start a Stream
Endpoint: /start-stream
Method: POST
Description: Starts the FFmpeg process to convert a given RTSP stream to HLS.
Request Body:
code
JSON
{
  "rtsp_url": "string"
}
Success Response (200 OK):
code
JSON
{
  "message": "Streaming started successfully",
  "stream_url": "/stream/playlist.m3u8"
}
Overlays (CRUD Endpoints)
Create Overlay
Endpoint: /api/overlays
Method: POST
Description: Creates and saves a new overlay.
Request Body:
code
JSON
{
  "type": "text | logo",
  "content": "string (the text or a direct image URL)",
  "x": "number (initial x-position)",
  "y": "number (initial y-position)",
  "width": "number (initial width)",
  "height": "number (initial height)"
}
Get All Overlays
Endpoint: /api/overlays
Method: GET
Description: Retrieves a list of all saved overlays.
Update Overlay
Endpoint: /api/overlays/<id>
Method: PUT
Description: Updates the position or size of a specific overlay.
Request Body:
code
JSON
{
  "x": "number",
  "y": "number",
  "width": "number",
  "height": "number"
}
Delete Overlay
Endpoint: /api/overlays/<id>
Method: DELETE
Description: Deletes an overlay from the database.
User Guide
Load a Stream: The application opens with a sample RTSP URL. You can use this or enter your own public RTSP stream URL into the input box and click the "Load Stream" button. The video will appear in the player after a few seconds.
Add an Overlay: Use the "Manage Overlays" sidebar on the right.
Select a Type (Text or Logo).
Enter the Content (for a logo, this must be a direct link to an image).
Click the "Add Overlay" button. The new overlay will appear on the video.
Move and Resize Overlays:
To Move: Simply click and drag any overlay to your desired position.
To Resize: Click and drag the small handle in the bottom-right corner of an overlay.
All changes to position and size are saved automatically.
Delete an Overlay: In the "Existing Overlays" list in the sidebar, find the overlay you wish to remove and click the red "Delete" button next to it.