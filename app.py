import streamlit as st
import cv2
import numpy as np
from deepface import DeepFace
import os
import json
from PIL import Image
import tempfile

# Page configuration
st.set_page_config(page_title="Face Recognition App", layout="wide")
st.title("Face Recognition App")

# Initialize session state
if 'database' not in st.session_state:
    st.session_state.database = {}
if 'camera_active' not in st.session_state:
    st.session_state.camera_active = False

# Create database directory
if not os.path.exists('face_database'):
    os.makedirs('face_database')

# Load existing database
def load_database():
    if os.path.exists('face_database/database.json'):
        with open('face_database/database.json', 'r') as f:
            return json.load(f)
    return {}

def save_database(database):
    with open('face_database/database.json', 'w') as f:
        json.dump(database, f)

# Load database on startup
st.session_state.database = load_database()

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Choose a page", ["Register Face", "Recognize Face"])

if page == "Register Face":
    st.header("Register New Face")
    
    # Input for person's name
    person_name = st.text_input("Enter person's name:")
    
    # File uploader for image
    uploaded_file = st.file_uploader("Upload an image", type=['jpg', 'jpeg', 'png'])
    
    if uploaded_file is not None and person_name:
        # Display uploaded image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)
        
        # Register button
        if st.button("Register Face"):
            try:
                # Save image to database
                image_path = f"face_database/{person_name}.jpg"
                image.save(image_path)
                
                # Add to database
                st.session_state.database[person_name] = image_path
                save_database(st.session_state.database)
                
                st.success(f"Successfully registered {person_name}!")
                
            except Exception as e:
                st.error(f"Error registering face: {str(e)}")
    
    # Display registered faces
    if st.session_state.database:
        st.subheader("Registered Faces:")
        for name, path in st.session_state.database.items():
            if os.path.exists(path):
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.image(Image.open(path), width=100)
                with col2:
                    st.write(f"Name: {name}")
                    if st.button(f"Delete {name}", key=f"delete_{name}"):
                        os.remove(path)
                        del st.session_state.database[name]
                        save_database(st.session_state.database)
                        st.rerun()

elif page == "Recognize Face":
    st.header("Face Recognition")
    
    # Camera control
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Start Camera"):
            st.session_state.camera_active = True
    
    with col2:
        if st.button("Stop Camera"):
            st.session_state.camera_active = False
    
    # Camera feed
    if st.session_state.camera_active:
        st.subheader("Camera Feed")
        
        # Create a placeholder for the camera feed
        camera_placeholder = st.empty()
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            st.error("Could not open camera")
        else:
            try:
                while st.session_state.camera_active:
                    ret, frame = cap.read()
                    if not ret:
                        st.error("Failed to grab frame")
                        break
                    
                    # Convert BGR to RGB
                    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    
                    # Try to recognize faces in the frame
                    if st.session_state.database:
                        try:
                            # Save current frame temporarily
                            temp_path = "temp_frame.jpg"
                            cv2.imwrite(temp_path, frame)
                            
                            # Compare with database
                            for name, db_path in st.session_state.database.items():
                                try:
                                    result = DeepFace.verify(img1_path=temp_path, 
                                                           img2_path=db_path, 
                                                           enforce_detection=False)
                                    
                                    if result['verified']:
                                        # Draw rectangle around face and add name
                                        # This is a simplified version - in a real app you'd use face detection
                                        cv2.putText(frame_rgb, f"Recognized: {name}", 
                                                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 
                                                   1, (0, 255, 0), 2)
                                        break
                                    
                                except Exception as e:
                                    continue
                            
                            # Clean up temp file
                            if os.path.exists(temp_path):
                                os.remove(temp_path)
                                
                        except Exception as e:
                            pass
                    
                    # Display the frame
                    camera_placeholder.image(frame_rgb, channels="RGB", use_column_width=True)
                    
                    # Add a small delay
                    import time
                    time.sleep(0.1)
                    
            finally:
                cap.release()
                st.session_state.camera_active = False
                st.rerun()

# Instructions
st.sidebar.markdown("---")
st.sidebar.markdown("### Instructions:")
st.sidebar.markdown("1. **Register Face**: Upload an image and enter a name to register a new person")
st.sidebar.markdown("2. **Recognize Face**: Start the camera to recognize registered faces in real-time")
st.sidebar.markdown("3. Make sure you have good lighting for better recognition accuracy")

# Display database info
if st.session_state.database:
    st.sidebar.markdown(f"**Registered people: {len(st.session_state.database)}**")
else:
    st.sidebar.markdown("**No faces registered yet**")
