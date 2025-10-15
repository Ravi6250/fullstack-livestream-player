import os
import subprocess
from flask import Flask, jsonify, request, send_from_directory
from flask_pymongo import PyMongo
from flask_cors import CORS
from bson.objectid import ObjectId
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder='hls')
app.config["MONGO_URI"] = os.getenv("MONGO_URI")
CORS(app)
mongo = PyMongo(app)

# Global variable to hold the FFmpeg process
ffmpeg_process = None

# Serve HLS playlist and segment files
@app.route('/stream/<path:filename>')
def stream(filename):
    return send_from_directory('hls', filename)

# Endpoint to start the streaming process
@app.route('/start-stream', methods=['POST'])
def start_stream():
    global ffmpeg_process
    # Stop any existing FFmpeg process
    if ffmpeg_process:
        ffmpeg_process.terminate()
        ffmpeg_process.wait()

    rtsp_url = request.json.get('rtsp_url')
    if not rtsp_url:
        return jsonify({"error": "RTSP URL is required"}), 400

    # HLS output directory
    hls_output_dir = os.path.join(os.path.dirname(__file__), 'hls')
    if not os.path.exists(hls_output_dir):
        os.makedirs(hls_output_dir)

    # FFmpeg command to convert RTSP to HLS
    command = [
    "ffmpeg",
    "-y",
    "-i", rtsp_url,
    "-c:v", "libx264",
    "-preset", "ultrafast",
    "-tune", "zerolatency",
    "-c:a", "aac",
    "-b:a", "128k",
    "-hls_time", "4",
    "-hls_list_size", "5",
    "-hls_flags", "delete_segments",
    "D:/fullstack-livestream-app/backend/hls/playlist.m3u8"
]


    # --- THIS BLOCK IS NOW CORRECTLY INDENTED ---
    try:
        # Start FFmpeg as a background process and print its output
        print("Starting FFmpeg with command:")
        print(' '.join(command)) # This will print the exact command being run
        
        ffmpeg_process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        
        print("FFmpeg process started.")
        return jsonify({"message": "Streaming started successfully", "stream_url": "/stream/playlist.m3u8"}), 200
    except Exception as e:
        print(f"Error starting FFmpeg process: {e}")
        return jsonify({"error": f"Failed to start FFmpeg: {str(e)}"}), 500

# === CRUD API for Overlays ===

# Create Overlay
@app.route('/api/overlays', methods=['POST'])
def add_overlay():
    overlay_data = request.json
    mongo.db.overlays.insert_one(overlay_data)
    return jsonify({"message": "Overlay added successfully"}), 201

# Read All Overlays
@app.route('/api/overlays', methods=['GET'])
def get_overlays():
    overlays = []
    for overlay in mongo.db.overlays.find():
        overlay['_id'] = str(overlay['_id'])
        overlays.append(overlay)
    return jsonify(overlays), 200

# Update Overlay
@app.route('/api/overlays/<id>', methods=['PUT'])
def update_overlay(id):
    update_data = request.json
    # The 'position' and 'size' might be nested, so we update them carefully
    mongo.db.overlays.update_one(
        {'_id': ObjectId(id)},
        {'$set': update_data}
    )
    return jsonify({"message": "Overlay updated successfully"}), 200

# Delete Overlay
@app.route('/api/overlays/<id>', methods=['DELETE'])
def delete_overlay(id):
    mongo.db.overlays.delete_one({'_id': ObjectId(id)})
    return jsonify({"message": "Overlay deleted successfully"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)