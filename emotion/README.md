# 🎓 EduSense AI - Emotion-Aware Learning Platform

A personalized e-learning system that adapts its curriculum, teaching style, and content based on the user's real-time emotional state.

## 🚀 Current Features

### 1. 🧠 Real-Time Emotion Recognition
- Uses **OpenCV** and **DeepFace/HaarCascades** to detect 7 core emotions:
  - Happy, Neutral, Surprised (Positive/Active)
  - Sad, Frustrated, Confused, Bored (Need Support)
- **Privacy First:** All processing happens locally; no images are stored.

### 2. 📚 Adaptive Curriculum Engine
The system modifies the lesson plan based on the detected mood:
- **Happy/Surprised:** Unlock "Challenge Mode" & Advanced Technical details (Reference counting, memory allocation).
- **Frustrated/Confused:** Switch to "Simplification Mode" with Visual Analogies (Variables as Boxes) and easier quizzes.
- **Bored:** Engages "Gamification Mode" with fun facts and quick puzzles.

### 3. 🎨 Premium UI Experience
- **"Rich Cream & Gold" Theme:** A luxury aesthetic using glassmorphism and soft gold gradients.
- **Personalized Welcome:** Greets users by name and remembers them for the session.
- **Formal Syllabus:** Displays Learning Objectives, Industry Context, and Prerequisites dynamically.

### 4. 📺 Curated Multimedia
- **Smart Video Recommendations:**
  - *Tech Talks* for high energy.
  - *Calm Lofi/Mozart* for stress relief (Sad/Frustrated).
  - *Inspirational Content* for low motivation.
- **Interactive Quizzes:** 15+ Python questions that adjust in difficulty (Easy/Medium/Hard) automatically.

---

## 🔮 Future Roadmap (What You Can Add Next)

Here are the professional features you can implement to take this project to the next level:

### 🛠️ Phase 1: Robustness & Data (Backend)
1.  **User Authentication & Profiles:**
    - Add Login/Signup (SQLite/Firebase) to save progress.
    - Track "Mood History" over time (e.g., "You are often frustrated on Mondays").
2.  **Persistent Database:**
    - Move Quizzes/Videos from `content_manager.py` to a real Database (SQLite/PostgreSQL).
    - Allow admins to add new questions without changing code.

### ⚡ Phase 2: Advanced AI (Intelligence)
3.  **Generative AI Integration (LLM):**
    - Replace the hardcoded templates with **OpenAI API / Gemini API**.
    - *Example:* "Explain Recursion to a frustrated 10-year-old" (Generated on the fly).
4.  **Voice Interaction:**
    - Add **Speech-to-Text** (Whisper) so users can *ask* questions verbally.
    - Add **Text-to-Speech** (ElevenLabs) so the AI teacher talks back.

### 📊 Phase 3: Analytics & Export (Value Add)
5.  **PDF Lesson Export:**
    - Button to "Download Today's Plan" as a PDF notes sheet.
6.  **Teacher Dashboard:**
    - A view for teachers to see the classroom's aggregate mood ("80% of class is Confused -> Slow down").

### 🌐 Phase 4: Expansion
7.  **Multi-Subject Support:**
    - Add a dropdown to switch between Python, Math, History, and Biology.
8.  **Proctoring Mode:**
    - Detect if the user looks away or leaves the screen during a quiz.

---

## �️ Installation & Run

1.  **Install Dependencies:**
    ```bash
    pip install flask opencv-python numpy pillow
    ```
2.  **Run the App:**
    ```bash
    python app.py
    ```
3.  **Access:**
    Open `http://localhost:5000` in your browser.
