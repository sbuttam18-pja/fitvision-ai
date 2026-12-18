import streamlit as st
import time
import os
import pandas as pd
from groq import Groq
from services.state.session_defaults import initial_session_defaults
from services.config.workout_config import EXERCISE_OPTIONS
from services.camera.video_processor import video_frame_callback
from services.ui.style_loader import inject_webrtc_styles
from services.persistence.exercise_repository import get_users_exercises
from services.coaching.llm import LLMCoach
from services.coaching.tts import TextToSpeech
from services.coaching.voice_pipeline import VoicePipeline, autoplay_audio
from services.ui.style_loader import load_css, inject_local_font, inject_webrtc_styles
from services.persistence.exercise_repository import init_db



def home_dashboard():
    st.set_page_config(
        page_icon="🏋️‍♀️",
        page_title="AI Real-time GYM Coach",
        initial_sidebar_state="expanded",
        layout="centered"
    )

    load_css(os.path.join(os.getcwd(), "static", "style.css"))
    inject_local_font(os.path.join(os.getcwd(), "static", "AdobeClean.otf"), "AdobeClean")

    init_db()
    initial_session_defaults()

    if "voice_pipeline" not in st.session_state:
        try:
            api_key = os.environ.get("GROQ_API_KEY", "")

            if not api_key and hasattr(st, "secrets") and "GROQ_API_KEY" in st.secrets:
                api_key = st.secrets["GROQ_API_KEY"]
            
            groq_client = Groq(api_key=api_key)
            llm_coach = LLMCoach(groq_client)
            tts = TextToSpeech()
            st.session_state.voice_pipeline = VoicePipeline(llm_coach, tts)
        except Exception as e:
            st.error(f"Voice pipeline init failed: {e}")
            st.session_state.voice_pipeline = None

    workout_started = st.session_state.get("workout_started", False)

    with st.sidebar:
        st.title("🏋️‍♀️ Fit-vision")

        if st.session_state.user:
            st.caption(f"👤 Login as {st.session_state.logged_in_username}")

        st.divider()

        st.subheader("Work-out Plan")

        if not workout_started:
            plan_exercise = st.selectbox("Exercise", options=EXERCISE_OPTIONS, key="plan_exercise")

            plan_sets = st.number_input("Sets", min_value=0, max_value=100, key="plan_sets", step=1)

            plan_reps = st.number_input("Reps per set", min_value=0, max_value=100, key="plan_reps", step=1)

            st.markdown("")

            start_training_button = st.button("Start Training 💪", width="stretch", key="Start_training_button")

            if start_training_button:
                st.session_state.exercise_type = plan_exercise
                st.session_state.target_sets = int(plan_sets)
                st.session_state.reps_per_set = int(plan_reps)
                st.session_state.reps = 0
                st.session_state.workout_started = True
                st.session_state.set_cycle_started_at = time.time()
                st.session_state.last_saved_sets_completed = 0

                if st.session_state.voice_pipeline:
                    result = st.session_state.voice_pipeline.process_event(
                        event="workout_started",
                        exercise=plan_exercise,
                        metrics={}
                    )
                    
                    if result:
                        st.session_state.audio_to_play, st.session_state.coach_feedback = result

                st.session_state.last_notified_sets_completed = 0
                st.session_state.last_notified_workout_complete = False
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

            exercise = st.session_state.get("exercise_type")
            total_reps = st.session_state.get("reps")
            current_set_reps = st.session_state.get("current_set_reps")
            reps_per_set = st.session_state.get("reps_per_set")
            sets_completed = st.session_state.get("sets_completed")
            target_sets = st.session_state.get("target_sets")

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

            elif exercise == "Biceps Curls (Dumbell)":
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

    if st.session_state.get("audio_to_play"):
        autoplay_audio(st.session_state.audio_to_play)

    if st.session_state.get("coach_feedback"):
        st.markdown("")
        st.success(f"🤖 **Coach:** {st.session_state.coach_feedback}")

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
        st.divider()

        st.subheader("📹 Live AI Workout Camera")
        video_frame_callback()

    st.divider()

    st.markdown("#### Workout History")

    user_id = st.session_state.get("user_id", 0)

    if isinstance(user_id, int):
        history_rows = get_users_exercises(user_id)

        arr = [
            {
                "Exercise": row['exercise_name'],
                "Reps": row['reps'],
                "Sets": row['sets'],
                "Time (sec)": row['time'],
                "Date": row['created_at']
            }
            for row in history_rows
        ]

        df = pd.DataFrame(arr)

        if not df.empty:
            df["Date"] = (
                pd.to_datetime(df["Date"], utc=True)
                .dt.tz_convert("Asia/Kolkata")
                .dt.strftime("%Y-%m-%d %H:%M:%S")
            )

        if not df.empty:
            agg_df = df.groupby(["Exercise", "Date"]).agg({
                "Reps": "sum",
                "Sets": "sum",
                "Time (sec)": "sum"
            }).reset_index()

            agg_df["Time (sec)"] = agg_df["Time (sec)"].apply(
                lambda x: f"{int(x // 60):02d}:{int(x % 60):02d}"
            )

            agg_df.index += 1
            st.table(agg_df, border="horizontal")
        else:
            st.info("No workout history found.")