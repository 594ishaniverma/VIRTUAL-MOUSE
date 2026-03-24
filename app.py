import streamlit as st
import cv2
import mediapipe as mp
import time

# You only need to import the ONE main engine function now!
from src.VIRTUAL_MOUSE import detect_gestures

# --- UI SETUP ---
st.set_page_config(page_title="AI Virtual Mouse", layout="wide")
st.title("🤖 Intelligent HCI Virtual Mouse")
st.markdown("Real-time hand tracking and gesture recognition system.")

# Sidebar controls
st.sidebar.header("⚙️ System Controls")
run_system = st.sidebar.checkbox("Start Camera Feed", value=False)
st.sidebar.markdown("---")
st.sidebar.info(
    "**Gestures Active:**\n"
    "- 🤏 Pinch: Left Click\n"
    "- ✌️ V-Sign: Right Click\n"
    "- ✊ Fist: Screenshot\n"
    "- ☝️ Straight Index: Move\n"
    "- 🤘 Zoom In/Out"
)

# Web page placeholders
col1, col2 = st.columns([3, 1])
with col1:
    frame_placeholder = st.empty()
with col2:
    st.subheader("System Status")
    status_text = st.empty()

# --- AI ENGINE ---
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

if run_system:
    status_text.success("Tracking: ONLINE 🟢")
    cap = cv2.VideoCapture(0)
    
    with mp_hands.Hands(
        min_detection_confidence=0.7, 
        min_tracking_confidence=0.7,
        max_num_hands=1
    ) as hands:
        
        while cap.isOpened() and run_system:
            ret, frame = cap.read()
            if not ret:
                st.error("Failed to capture video.")
                break
                
            # Mirror the frame
            frame = cv2.flip(frame, 1)
            
            # Convert color for Streamlit
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Process hands
            results = hands.process(rgb_frame)
            
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    # Draw the skeleton
                    mp_drawing.draw_landmarks(rgb_frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                    
                    # --- THE MAGIC HAPPENS HERE ---
                    # Pass the frame, the 21 points, and the full results to your logic engine
                    detect_gestures(rgb_frame, hand_landmarks.landmark, results)

            # Display the frame (with your cv2.putText already drawn on it!)
            frame_placeholder.image(rgb_frame, channels="RGB", use_container_width=True)
            
            # Prevent CPU from maxing out
            time.sleep(0.01)

    cap.release()
else:
    status_text.warning("Tracking: OFFLINE 🔴")
    st.info("👈 Turn on the Camera Feed in the sidebar to start.")


