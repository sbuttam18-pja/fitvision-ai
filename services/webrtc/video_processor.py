from streamlit_webrtc import webrtc_streamer, WebRtcMode

def video_frame_callback(frame):
    context = webrtc_streamer(
        key="exercise-analysis",
        mode=WebRtcMode.SENDRECV,
        video_processor_factory=None,
        rtc_configuration={
            "iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]
        },
        media_stream_constraints={
            "video":True,
            "audiio": False
        },
        async_processing=True
    )
