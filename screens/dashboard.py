import streamlit as st
from services.state.session_defaults import initial_session_defaults
from services.config.workout_config import EXERCISE_OPTIONS
from streamlit_webrtc import webrtc_streamer

def home_dashboard():
    initial_session_defaults()

    workout_started = st.session_state.get("workout_started", False)

    with st.sidebar:
        st.title("🏋️‍♀️ Fit-vision")

        if st.session_state.user:
            st.caption(f"👤 Login as {st.session_state.logged_in_username}")

        st.divider()

        st.subheader("Work-out Plan")

        if not workout_started:
            st.selectbox("Exercise", options=EXERCISE_OPTIONS, key="plan_exercise")

            st.number_input("Sets", min_value=0, max_value=100, key="plan_sets", step=1)

            st.number_input("Reps per set", min_value=0, max_value=100, key="plan_reps", step=1)

            st.markdown("")

            start_training_button = st.button("Start Training 💪", width="stretch", key="Start_training_button")

            if start_training_button:
                st.session_state["workout_started"] = True
                st.rerun()
        else:
            exercise = st.session_state.get("plan_exercise")
            sets = st.session_state.get("plan_sets")
            reps = st.session_state.get("plan_reps")

            st.info(f"**{exercise}** -- {sets} Sets / {reps} Reps")

            end_training_button = st.button("End Training", key="end_training_button", width="stretch")

            if end_training_button:
                st.session_state["workout_started"] = False
                st.rerun()

        if workout_started:
            st.divider()

            exercise = st.session_state.get("plan_exercise")
            total_reps = st.session_state.get("reps")
            current_set_reps = st.session_state.get("current_set_reps")
            reps_per_set = st.session_state.get("plan_reps")
            sets_completed = st.session_state.get("sets_completed")
            target_sets = st.session_state.get("plan_sets")

            st.subheader("Progress")

            st.metric("Total Reps ", f"{total_reps}")
            st.metric("Current Set Reps ", f"{current_set_reps}/{reps_per_set}")
            st.metric("Sets Completed ", f"{sets_completed}/{target_sets}")

            st.divider()

            if exercise == "Squats":
                st.subheader("Squat Metrics")
                st.metric("Knee Angle", st.session_state.knee_angle)
                st.metric("Back Angle", f"{st.session_state.back_angle}")
                st.metric("Depth Status", st.session_state.depth_status)    

            elif exercise == "Push-ups":
                st.subheader("Push-up Metrics")
                st.metric("Elbow Angle", f"{st.session_state.elbow_angle}")
                st.metric("Body Alignment", st.session_state.body_alignment)
                st.metric("Hip Position", st.session_state.hip_status)

            elif exercise == "Bicep Curls (Dumbell)":
                st.subheader("Curl Metrics")
                st.metric("Elbow Angle", f"{st.session_state.elbow_angle}")
                st.metric("Shoulder Stability", st.session_state.shoulder_status)
                st.metric("Swing Detection", st.session_state.swing_status)

            elif exercise == "Shoulder Press":
                st.subheader("Shoulder Press Metrics")
                st.metric("Elbow Angle", f"{st.session_state.elbow_angle}")
                st.metric("Arm Extension", st.session_state.extension_status)
                st.metric("Back Arch", st.session_state.back_arch_status)

            elif exercise == "Lunges":
                st.subheader("Lunges Metrics")
                st.metric("Front Knee Angle", f"{st.session_state.front_knee_angle}")
                st.metric("Torso Angle", f"{st.session_state.torso_angle}")
                st.metric("Balance Status", st.session_state.balance_status)
        
    st.title("AI Real-Time Gym Coach")
    st.markdown("#### Train smarter with AI-powered pose detection, real-time rep counting, and instant form correction")

    
    if not workout_started:
        st.html("""
        <style>
        .workout-intro {
            padding: 28px 10px;
            color: white;
            font-family: sans-serif;
        }

        .workout-tag {
            color: #ff5252;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 3px;
            margin-bottom: 12px;
        }

        .workout-intro h2 {
            font-size: 30px;
            font-weight: 800;
            margin-bottom: 12px;
        }

        .workout-intro p {
            color: #a5a5b5;
            font-size: 14px;
            line-height: 1.7;
        }

        .workout-options {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-top: 25px;
        }

        .workout-card {
            background: #17171f;
            border: 1px solid #30303b;
            border-radius: 14px;
            padding: 22px 17px;
            transition: 0.3s ease;
        }

        .workout-card:hover {
            border-color: #ff4545;
            transform: translateY(-4px);
        }

        .workout-card span {
            font-size: 27px;
        }

        .workout-card h3 {
            font-size: 16px;
            margin-top: 14px;
        }

        .workout-card p {
            font-size: 12px;
        }

        .workout-hint {
            margin-top: 22px;
            padding: 14px;
            background: #211719;
            border-left: 3px solid #ff4545;
            border-radius: 7px;
            color: #ff8585;
            font-size: 12px;
        }

        @media (max-width: 650px) {
            .workout-options {
                grid-template-columns: 1fr;
            }
        }
        </style>

        <div class="workout-intro">

            <div class="workout-tag">AI FITNESS COACH</div>

            <h2>👈 Choose Your Workout Plan</h2>

            <p>
                Select your exercise and let your AI coach guide you
                with real-time pose detection, rep counting and
                intelligent form correction.
            </p>

            <div class="workout-options">

                <div class="workout-card">
                    <span>🏋️</span>
                    <h3>Strength Training</h3>
                    <p>Build strength with guided exercises.</p>
                </div>

                <div class="workout-card">
                    <span>🔥</span>
                    <h3>Fat Burning</h3>
                    <p>Improve endurance and stay active.</p>
                </div>

                <div class="workout-card">
                    <span>💪</span>
                    <h3>Muscle Building</h3>
                    <p>Focus on controlled muscle movements.</p>
                </div>

                </div>

                <div class="workout-hint">
                ✦ Select an exercise to start your AI-powered workout.
            </div>

            </div>
            """)

        
    if workout_started:

        from services.webrtc.video_processor import (
            video_frame_callback
        )

        st.divider()

        st.subheader("📹 Live AI Workout Camera")

        webrtc_ctx = webrtc_streamer(
            key="fitvision-camera",

            video_frame_callback=video_frame_callback,

            media_stream_constraints={
                "video": True,
                "audio": False
            },

            async_processing=True
        )

        st.markdown("#### Workout History")
        
