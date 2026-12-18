from streamlit_webrtc import webrtc_streamer, WebRtcMode
from services.tracking.metrics import sync_metrics_update
from services.vision.exercise_video_processor import VideoProcessorClass
import time
import streamlit as st
from services.ui.style_loader import inject_webrtc_styles

def video_frame_callback():
    context = webrtc_streamer(
            key="exercise-analysis",
            mode=WebRtcMode.SENDRECV,
            video_processor_factory=VideoProcessorClass,
            rtc_configuration={"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]},
            media_stream_constraints={
                "video": True,
                "audio": False
            },
            async_processing=True
        )

    sync_metrics_update(context)

    if context.state.playing:
        time.sleep(0.25)
        st.rerun()

    inject_webrtc_styles()