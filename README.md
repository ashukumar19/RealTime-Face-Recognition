# Face Recognition App

A simple Streamlit application for real-time face recognition using the DeepFace library.

## Features

- **Register Faces**: Upload images and register people in the database
- **Real-time Recognition**: Use webcam to recognize registered faces
- **Simple Interface**: Easy-to-use Streamlit interface
- **Database Management**: View and delete registered faces

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run app.py
```

## Usage

1. **Register a Face**:
   - Go to the "Register Face" page
   - Enter the person's name
   - Upload a clear image of their face
   - Click "Register Face"

2. **Recognize Faces**:
   - Go to the "Recognize Face" page
   - Click "Start Camera" to begin real-time recognition
   - The app will attempt to recognize registered faces in the camera feed
   - Click "Stop Camera" to stop the feed

## Requirements

- Python 3.7+
- Webcam access
- Good lighting for better recognition accuracy

## Notes

- The app uses DeepFace library for all face recognition tasks
- Images are stored locally in the `face_database` folder
- Recognition accuracy depends on image quality and lighting conditions
- Make sure to grant camera permissions when prompted

