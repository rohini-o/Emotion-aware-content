// DOM Elements
const videoFeed = document.getElementById('video-feed');
const detectedIcon = document.getElementById('detected-icon');
const detectedEmotion = document.getElementById('detected-emotion');
const quoteEl = document.getElementById('emotion-quote');
const boostBtn = document.getElementById('boost-btn');

const landingPage = document.getElementById('landing-page');
const contentPage = document.getElementById('content-page');
const backBtn = document.getElementById('back-btn');
const currentMoodText = document.getElementById('current-mood-text');
const quizContainer = document.getElementById('quiz-container');
const videoContainer = document.getElementById('video-container');
let cameraAllowed = false;

// New Elements
const nameOverlay = document.getElementById('name-overlay');
const userNameInput = document.getElementById('user-name-input');
const startBtn = document.getElementById('start-btn');
const transitionOverlay = document.getElementById('transition-overlay');
const transitionQuote = document.getElementById('transition-quote');
const downloadBtn = document.getElementById('download-btn');

// Language Elements
const languageNav = document.getElementById('language-nav');
const languageSelect = document.getElementById('language-select');

let isYTReady = false;
let ytQueue = [];
let musicPlayer = null; // Global music player instance

console.log("🚀 BOOTING ULTRA-SYNC V4...");

// This function is automatically called by the YT API script
window.onYouTubeIframeAPIReady = function () {
    isYTReady = true;
    console.log("🎬 YouTube IFrame API Ready (via Event)");
    processYTQueue();
};

// --- DEEP RECOVERY LOGGING ---
function logToOverlay(msg, type = 'info') {
    const logContent = document.getElementById('log-content');
    if (!logContent) return;
    const time = new Date().toLocaleTimeString().split(' ')[0];
    const color = type === 'error' ? 'text-danger' : (type === 'warn' ? 'text-warning' : 'text-info');
    const entry = `<div class="mb-1"><span class="text-muted">[${time}]</span> <span class="${color}">${msg}</span></div>`;
    logContent.insertAdjacentHTML('afterbegin', entry);
    console.log(`[SYS] ${msg}`);
}
// Hook window errors
window.onerror = function (msg, url, line) {
    logToOverlay(`ERR: ${msg} line ${line}`, 'error');
    return false;
};

function processYTQueue() {
    logToOverlay(`Processing Queue (${ytQueue.length} items)`);
    updateYTStatus(true);
    const rescueBtn = document.getElementById('yt-rescue-btn');
    if (rescueBtn) rescueBtn.remove();

    while (ytQueue.length > 0) {
        const nextCall = ytQueue.shift();
        nextCall();
    }
}

// Initial status
setTimeout(() => { if (!isYTReady) updateYTStatus(false); }, 1000);

// Safety check for cached or pre-loaded YT object
const ytCheckInterval = setInterval(() => {
    if (window.YT && window.YT.Player) {
        if (!isYTReady) {
            console.log("🎬 YouTube IFrame API Ready (via Sync Check)");
            isYTReady = true;
            processYTQueue();
        }
        clearInterval(ytCheckInterval);
    }
}, 500);

// Official Dynamic Loading Method
const tag = document.createElement('script');
tag.src = "https://www.youtube.com/iframe_api";
const firstScriptTag = document.getElementsByTagName('script')[0];
if (firstScriptTag) {
    firstScriptTag.parentNode.insertBefore(tag, firstScriptTag);
} else {
    document.head.appendChild(tag);
}

function safeYTCall(fn) {
    // If API ready flag is set OR YT object already exists
    if (isYTReady || (window.YT && window.YT.Player)) {
        isYTReady = true;
        fn();
    } else {
        console.log("🕒 YouTube API not yet connected, queuing call...");
        ytQueue.push(fn);
    }
}

let userName = "Friend";
let lastEmotion = 'Neutral';
let currentCategory = 'tech';
let currentLanguage = 'english';
let emotionCheckInterval;
let isDashboardActive = false;
let chatTurnCount = 0; // TRACKS DEPTH OF CONVERSATION
let featuresUsed = new Set();
let currentPlanTitle = "None";

// --- PROGRESS TRACKING ---
async function saveProgressToServer() {
    try {
        await fetch('/api/save-progress', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username: userName,
                features_used: Array.from(featuresUsed).join(','),
                current_plan: currentPlanTitle
            })
        });
        console.log("📊 Progress Sync Complete");
    } catch (e) {
        console.error("Progress Sync Failed:", e);
    }
}

// --------------------------

// --- LANGUAGE SELECTION ---
if (languageSelect) {
    languageSelect.addEventListener('change', () => {
        currentLanguage = languageSelect.value;
        console.log("Language changed to:", currentLanguage);
        updateLanguageNav(); // REFRESH INDICATOR
        loadContent(lastEmotion);
    });
}

function updateLanguageNav() {
    if (!languageNav) return;
    const viewIndicator = document.getElementById('active-view-indicator');

    if (currentCategory === 'movies') {
        languageNav.classList.remove('d-none');
        languageNav.classList.add('d-flex');
        if (viewIndicator) viewIndicator.textContent = `Industry: ${currentLanguage.toUpperCase()}`;
    } else {
        languageNav.classList.add('d-none');
        languageNav.classList.remove('d-flex');
        if (viewIndicator) viewIndicator.textContent = `Category: ${currentCategory.toUpperCase()}`;
    }
}

function updateYTStatus(ready) {
    const pill = document.getElementById('yt-status-pill');
    if (!pill) return;
    if (ready) {
        pill.className = 'badge rounded-pill bg-success bg-opacity-10 text-success border border-success border-opacity-25';
        pill.innerHTML = '<i class="bi bi-check-circle-fill me-1"></i>Media Engine: Ready';
    } else {
        pill.className = 'badge rounded-pill bg-danger bg-opacity-10 text-danger border border-danger border-opacity-25 animate-pulse';
        pill.innerHTML = '<i class="bi bi-youtube me-1"></i>Media Engine: Loading...';
        // Add Rescue Button if taking too long
        if (!document.getElementById('yt-rescue-btn')) {
            const rescueBtn = document.createElement('button');
            rescueBtn.id = 'yt-rescue-btn';
            rescueBtn.className = 'btn btn-sm btn-outline-danger ms-2 py-0 px-2';
            rescueBtn.style.fontSize = '0.6rem';
            rescueBtn.textContent = 'Fix Lag';
            rescueBtn.onclick = () => {
                isYTReady = true;
                updateYTStatus(true);
                processYTQueue();
                rescueBtn.remove();
            };
            pill.parentNode.appendChild(rescueBtn);
        }
    }
}
// --------------------------

// --- PDF DOWNLOAD LOGIC ---
// ... (rest of the file)
if (downloadBtn) {
    downloadBtn.addEventListener('click', () => {
        const element = document.getElementById('printable-lesson');
        const opt = {
            margin: 0.5,
            filename: `${userName}_Lesson_Plan.pdf`,
            image: { type: 'jpeg', quality: 0.98 },
            html2canvas: { scale: 2 },
            jsPDF: { unit: 'in', format: 'letter', orientation: 'portrait' }
        };

        // Visual Feedback
        const originalText = downloadBtn.innerHTML;
        downloadBtn.innerHTML = '<div class="spinner-border spinner-border-sm" role="status"></div> Generating...';

        html2pdf().set(opt).from(element).save().then(() => {
            setTimeout(() => { downloadBtn.innerHTML = originalText; }, 1000);
        });
    });
}
// --------------------------

// --- AUTHENTICATION LOGIC ---
const authOverlay = document.getElementById('auth-overlay');
const loginBtn = document.getElementById('login-btn');
const signupBtn = document.getElementById('signup-btn');
const authFeedback = document.getElementById('auth-feedback');

if (loginBtn) {
    loginBtn.addEventListener('click', () => handleAuth('login'));
}

if (signupBtn) {
    signupBtn.addEventListener('click', () => handleAuth('signup'));
}

async function handleAuth(type) {
    const user = document.getElementById(`${type}-user`).value.trim();
    const pass = document.getElementById(`${type}-pass`).value.trim();
    const email = type === 'signup' ? document.getElementById('signup-email').value.trim() : null;

    if (!user || !pass) {
        showAuthFeedback("Please fill in all fields! ⚠️", "text-danger");
        return;
    }

    const endpoint = type === 'login' ? '/api/login' : '/api/signup';
    const payload = { username: user, password: pass };
    if (email) payload.email = email;

    // UI Feedback
    const originalBtnText = document.getElementById(`${type}-btn`).innerHTML;
    document.getElementById(`${type}-btn`).innerHTML = '<span class="spinner-border spinner-border-sm"></span> Syncing...';

    try {
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const data = await response.json();

        if (data.success) {
            if (type === 'signup') {
                showAuthFeedback("Account Created! You can now login. ✨", "text-success");
                // Switch to login tab automatically?
                document.getElementById(`${type}-btn`).innerHTML = originalBtnText;
            } else {
                userName = data.username;
                enterNexus();
            }
        } else {
            showAuthFeedback(data.error || "Authentication failed.", "text-danger");
            document.getElementById(`${type}-btn`).innerHTML = originalBtnText;
        }
    } catch (e) {
        showAuthFeedback("Connection Error. Please try again.", "text-danger");
        document.getElementById(`${type}-btn`).innerHTML = originalBtnText;
    }
}

function showAuthFeedback(msg, className) {
    if (!authFeedback) return;
    authFeedback.textContent = msg;
    authFeedback.className = `mt-3 small fw-bold ${className}`;
    authFeedback.classList.remove('d-none');
}

function enterNexus() {
    authOverlay.classList.remove('d-flex');
    authOverlay.classList.add('d-none');

    // Go to Mode Selection
    const modeSelectionPage = document.getElementById('mode-selection-page');
    modeSelectionPage.classList.remove('d-none');
    modeSelectionPage.classList.add('d-flex');

    // Personalize Headers
    const welcomeHeader = document.getElementById('welcome-header');
    if (welcomeHeader) {
        welcomeHeader.textContent = `Welcome, ${userName}`;
        welcomeHeader.classList.remove('d-none');
    }
    boostBtn.innerHTML = `Generate Lesson Plan for ${userName} 🚀`;
    saveProgressToServer(); // Initial trace
}

// --- LOGOUT LOGIC ---
const logoutBtn = document.getElementById('logout-btn');
if (logoutBtn) {
    logoutBtn.addEventListener('click', () => {
        userName = "Guest";
        // Reset UI
        contentPage.classList.add('d-none');
        modeSelectionPage.classList.add('d-none');
        landingPage.classList.add('d-none');

        authOverlay.classList.remove('d-none');
        authOverlay.classList.add('d-flex');

        // Reset state
        isDashboardActive = false;
        featuresUsed = new Set();
        console.log("Logged out successfully");
    });
}


// --- NAME INPUT LOGIC (LEGACY REMOVED) ---

// --- MODE SELECTION LOGIC ---
document.querySelectorAll('.selection-card').forEach(card => {
    card.addEventListener('click', () => {
        const mode = card.getAttribute('data-mode');
        console.log("Selected Mode:", mode);

        // Hide Selection Page
        const modeSelectionPage = document.getElementById('mode-selection-page');
        modeSelectionPage.classList.remove('d-flex');
        modeSelectionPage.classList.add('d-none');

        if (mode === 'camera') {
            landingPage.classList.remove('d-none');
            landingPage.classList.add('d-flex');
            cameraAllowed = true; // HARD ENABLING PRIVACY GATE
            featuresUsed.add('Camera Mode');
            saveProgressToServer();
            initCamera();
        } else if (mode === 'chat') {
            const chatPage = document.getElementById('chat-page');
            chatPage.classList.remove('d-none');
            chatPage.classList.add('d-flex');
            cameraAllowed = false; // HARD DISABLING PRIVACY GATE
            featuresUsed.add('AI Chat');
            saveProgressToServer();
            stopCamera();
            const jumpBtn = document.getElementById('jump-to-content-btn');
            const btnText = document.getElementById('btn-text');
            if (jumpBtn) {
                jumpBtn.disabled = true;
                jumpBtn.style.background = '#e9ecef';
                jumpBtn.style.color = '#6c757d';
                jumpBtn.classList.remove('animate-pulse-subtle', 'btn-warning');
                if (btnText) btnText.innerHTML = '<i class="bi bi-chat-heart me-2"></i>Waiting for your thoughts...';
            }

            // Clear prior messages and show AI greeting correctly
            if (chatMessages) chatMessages.innerHTML = '';
            setTimeout(() => appendMessage('AI Mentor', `Hello ${userName}! I'm your AI Mentor. How are you feeling today?`, 'ai'), 500);
        } else if (mode === 'voice') {
            const voicePage = document.getElementById('voice-page');
            voicePage.classList.remove('d-none');
            voicePage.classList.add('d-flex');
            cameraAllowed = false;
            featuresUsed.add('Voice Discovery');
            saveProgressToServer();
            stopCamera();

            // Reset Voice Button
            const vJumpBtn = document.getElementById('voice-jump-to-content-btn');
            const vBtnText = document.getElementById('voice-btn-text');
            if (vJumpBtn) {
                vJumpBtn.disabled = true;
                vJumpBtn.style.background = '#e9ecef';
                vJumpBtn.style.color = '#6c757d';
                vJumpBtn.classList.remove('animate-pulse-subtle', 'btn-warning');
                if (vBtnText) vBtnText.innerHTML = '<i class="bi bi-chat-heart me-2"></i>Listening for your mood...';
            }

            startVoiceDiscovery();
            setTimeout(() => speak(`Hello ${userName}! I'm your AI Mentor. I'm here for you. Just tell me what's on your mind—how has your day been so far?`), 1000);
        }
    });
});

// Back to modes functionality
document.querySelectorAll('.back-to-modes').forEach(btn => {
    btn.addEventListener('click', () => {
        // Hide all major pages
        landingPage.classList.add('d-none');
        document.getElementById('chat-page').classList.add('d-none');
        document.getElementById('voice-page').classList.add('d-none');

        // Show Selection Page
        const modeSelectionPage = document.getElementById('mode-selection-page');
        modeSelectionPage.classList.remove('d-none');
        modeSelectionPage.classList.add('d-flex');
    });
});

// Category Navigation Listener
document.addEventListener('click', e => {
    if (e.target.closest('#category-nav button')) {
        const btn = e.target.closest('#category-nav button');
        document.querySelectorAll('#category-nav button').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const cat = btn.getAttribute('data-category');
        currentCategory = cat; // GLOBAL STATE SYNC

        updateLanguageNav();
        loadContent(lastEmotion);

        // AUTO-SCROLL TO MEDIA HUB
        setTimeout(() => {
            const videoHub = document.getElementById('video-hub');
            if (videoHub) videoHub.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }, 800);
    }
});

// ------------------------

const emotionContext = {
    'Happy': "High engagement detected. Optimal state for advanced challenges.",
    'Surprised': "Curiosity detected. Recommended: Deep dive into new concepts.",
    'Neutral': "Balanced state detected. Ready for standard curriculum.",
    'Bored': "Low engagement detected. Initiating interactive gamification.",
    'Sad': "Low energy detected. Switching to inspirational content.",
    'Frustrated': "Cognitive load high. Creating a simplified breakdown.",
    'Confused': "Complexity threshold reached. Generating step-by-step guide."
};

const transitionQuotes = {
    'Happy': "Channeling your energy into greatness, ",
    'Sad': "Taking a deep breath with you, ",
    'Frustrated': "Slowing down to speed up, ",
    'Neutral': "Steady and focused. Let's begin, ",
    'Bored': "Igniting the spark of curiosity, ",
    'Surprised': "Let's explore this new discovery, ",
    'Confused': "Clarity is coming your way, "
};

const emotionIcons = {
    'Happy': 'bi-emoji-smile-fill', 'Neutral': 'bi-emoji-neutral-fill',
    'Surprised': 'bi-stars', 'Bored': 'bi-hourglass-split',
    'Sad': 'bi-cloud-rain-fill', 'Frustrated': 'bi-lightning-charge-fill',
    'Confused': 'bi-question-circle-fill'
};

async function initCamera() {
    if (!cameraAllowed) {
        console.log("Privacy Shield: Camera blocked by system.");
        return;
    }
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        videoFeed.srcObject = stream;
        videoFeed.onloadedmetadata = () => videoFeed.play();

        // Attach to all potential video elements
        const feeds = [
            document.getElementById('video-feed'),
            document.getElementById('chat-video-feed'),
            document.getElementById('voice-video-feed')
        ];

        feeds.forEach(f => {
            if (f) {
                f.srcObject = stream;
                f.onloadedmetadata = () => f.play();
            }
        });

        console.log("Camera System Initialized");
        startEmotionMonitoring();
    } catch (err) { console.error("Camera Access Denied:", err); }
}

function startEmotionMonitoring() {
    emotionCheckInterval = setInterval(async () => {
        if (!isDashboardActive) { await detectEmotion(); }
    }, 800);
}

if (boostBtn) {
    boostBtn.addEventListener('click', () => {
        // 1. Show Transition Quote
        landingPage.classList.add('d-none');
        transitionOverlay.classList.remove('d-none'); // Show overlay, flex handled in CSS
        transitionOverlay.classList.add('d-flex');

        const baseQuote = transitionQuotes[lastEmotion] || "Loading content for ";
        transitionQuote.textContent = `"${baseQuote} ${userName}..."`;

        // 2. Wait 2 seconds then show Dashboard
        setTimeout(() => {
            transitionOverlay.classList.remove('d-flex');
            transitionOverlay.classList.add('d-none');

            contentPage.classList.remove('d-none');
            isDashboardActive = true;

            // Personalize Header
            currentMoodText.innerHTML = `${lastEmotion} Mood <span class="fs-6 text-muted ms-2">(${userName}'s Session)</span>`;

            updateLanguageNav();
            loadContent(lastEmotion);
        }, 2500);
    });
}

if (backBtn) {
    backBtn.addEventListener('click', () => {
        contentPage.classList.add('d-none');
        landingPage.classList.remove('d-none');
        isDashboardActive = false;
        // Reset Quiz Container to Spinner
        quizContainer.innerHTML = `
            <div class="text-center py-5">
                <div class="spinner-border text-primary" role="status"></div>
                <p class="mt-3 text-muted">Analyzing...</p>
            </div>
        `;
    });
}

async function detectEmotion() {
    if (!videoFeed.videoWidth) return;
    const canvas = document.createElement('canvas');
    canvas.width = videoFeed.videoWidth;
    canvas.height = videoFeed.videoHeight;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(videoFeed, 0, 0, canvas.width, canvas.height);
    const imageData = canvas.toDataURL('image/jpeg', 0.85);

    try {
        const response = await fetch('/api/detect-emotion', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ image: imageData })
        });
        const data = await response.json();
        if (data.success && data.face_detected) {
            lastEmotion = data.emotion;
            updateUI(data.emotion);

            // Update Micro Dot
            const dot = document.getElementById('chat-emotion-dot');
            if (dot) {
                const colors = { 'Happy': '#ffc107', 'Sad': '#0d6efd', 'Frustrated': '#dc3545', 'Neutral': '#198754' };
                dot.style.background = colors[data.emotion] || '#ccc';
            }
        }
    } catch (error) { console.error(error); }
}

function updateUI(emotion) {
    if (detectedIcon) detectedIcon.className = `bi emotion-icon ${emotionIcons[emotion] || 'bi-emoji-neutral'}`;
    if (detectedEmotion) detectedEmotion.textContent = emotion;
    if (quoteEl) quoteEl.textContent = emotionContext[emotion] || emotionContext['Neutral'];

    // Aura
    const frame = document.querySelector('.video-container');
    if (frame) {
        frame.classList.remove('shadow-lg', 'shadow-danger', 'shadow-success', 'shadow-warning');
        // Simple glow logic
        if (emotion === 'Happy') frame.style.boxShadow = "0 0 30px gold";
        else if (emotion === 'Sad') frame.style.boxShadow = "0 0 30px blue";
        else frame.style.boxShadow = "0 0 20px rgba(0,0,0,0.5)";
    }
}

// DYNAMIC MOOD-BASED LESSON GENERATION
async function generateMoodBasedLesson(emotion, category, language) {
    console.log(`Generating mood-based lesson: Emotion=${emotion}, Category=${category}, Language=${language}`);

    // Show loading state
    const lessonTitle = document.getElementById('lesson-title');
    const lessonText = document.getElementById('lesson-text');
    const lessonExampleType = document.getElementById('lesson-example-type');
    const lessonExampleContent = document.getElementById('lesson-example-content');

    if (lessonTitle) lessonTitle.textContent = "Generating personalized lesson...";
    if (lessonText) lessonText.innerHTML = '<div class="spinner-border spinner-border-sm text-warning me-2" role="status"></div>Loading...';

    try {
        const response = await fetch('/api/generate-lesson', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                emotion: emotion,
                category: category,
                language: language
            })
        });

        const data = await response.json();
        console.log("Lesson Generation Response:", data);

        if (data.success && data.lesson) {
            const lesson = data.lesson;

            // Update lesson title
            if (lessonTitle) {
                lessonTitle.textContent = lesson.title || "Adaptive Lesson";
                currentPlanTitle = lesson.title;
                saveProgressToServer();
            }

            // Update lesson description
            if (lessonText) {
                let descriptionHTML = lesson.description || "";

                // Add learning objectives if available
                if (lesson.learning_objectives && lesson.learning_objectives.length > 0) {
                    descriptionHTML += `
                        <div class="mt-3">
                            <h6 class="text-warning fw-bold"><i class="bi bi-bullseye me-2"></i>Learning Objectives:</h6>
                            <ul class="small">
                                ${lesson.learning_objectives.map(obj => `<li>${obj}</li>`).join('')}
                            </ul>
                        </div>
                    `;
                }

                // Add mood note if available
                if (lesson.mood_note) {
                    descriptionHTML += `
                        <div class="alert alert-warning mt-3 py-2 px-3 border-0" style="background: rgba(255, 193, 7, 0.1);">
                            <small><i class="bi bi-lightbulb-fill me-2"></i>${lesson.mood_note}</small>
                        </div>
                    `;
                }

                lessonText.innerHTML = descriptionHTML;
            }

            // Update example type and content
            if (lessonExampleType) {
                lessonExampleType.textContent = lesson.example_type || "Example";
            }

            if (lessonExampleContent) {
                lessonExampleContent.textContent = lesson.example_content || "";
            }

            console.log("✅ Lesson content updated successfully");

        } else {
            console.error("Lesson generation failed:", data.error);
            if (lessonTitle) lessonTitle.textContent = "Lesson Generation Error";
            if (lessonText) lessonText.innerHTML = `<span class="text-danger">Failed to generate lesson: ${data.error || 'Unknown error'}</span>`;
        }

    } catch (error) {
        console.error("Error generating lesson:", error);
        if (lessonTitle) lessonTitle.textContent = "Connection Error";
        if (lessonText) lessonText.innerHTML = `<span class="text-danger">Unable to connect to lesson generation service. Please try again.</span>`;
    }
}

async function loadContent(emotion) {
    if (!emotion) return;
    console.log("Loading content for:", emotion, "Category:", currentCategory, "Language:", currentLanguage);

    // GENERATE DYNAMIC MOOD-BASED LESSON FIRST
    generateMoodBasedLesson(emotion, currentCategory, currentLanguage);

    // Show loading state for other content
    document.getElementById('lesson-title').textContent = "Generated Lesson Plan for " + userName + "...";

    try {
        const response = await fetch('/api/get-content', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                emotion: emotion,
                type: 'all',
                category: currentCategory,
                language: currentLanguage
            })
        });
        const data = await response.json();
        console.log("RECOVERY API Response for", currentCategory, currentLanguage, ":", data);

        if (data.success) {
            const c = data.content;

            // 1. Strategy
            const stratEl = document.getElementById('learning-strategy');
            if (stratEl && c.learning_strategy) stratEl.innerHTML = c.learning_strategy;

            // 1.5 Syllabus (Safe Parsing)
            const syllabus = c.syllabus || {};
            if (syllabus) {
                const objList = document.getElementById('syllabus-objectives');
                if (objList) {
                    const objectives = syllabus.objectives || ["Explore the topic"];
                    objList.innerHTML = objectives.map(o => `<li class="mb-1"><i class="bi bi-check2-circle text-warning me-1"></i>${o}</li>`).join('');
                }

                const contextEl = document.getElementById('syllabus-context');
                if (contextEl) contextEl.innerHTML = syllabus.industry_context || "General Application";

                const prereqEl = document.getElementById('syllabus-prereq');
                if (prereqEl) prereqEl.innerHTML = syllabus.prerequisites || "Open to all";
            }

            // NOTE: Lesson content (concept) is now handled by generateMoodBasedLesson()
            // We skip updating lesson-title, lesson-text, lesson-example-type, lesson-example-content here

            // 0. Story Mission
            if (c.story_mission) {
                document.getElementById('story-title').textContent = c.story_mission.title;
                document.getElementById('story-task').textContent = c.story_mission.task;
                document.getElementById('story-reward').innerHTML = `<i class="bi bi-trophy-fill me-2"></i>${c.story_mission.reward}`;
            }

            renderQuiz(c.quiz);
            renderVideo(c.video);
            renderMusic(c.music, emotion);
        } else {
            console.error("Backend returned success:false", data);
            document.getElementById('learning-strategy').innerHTML = `<span class="text-danger">Error: ${data.error || 'Unknown backend error'}</span>`;
        }
    } catch (e) {
        console.error("Content Load Error:", e);
        document.getElementById('learning-strategy').innerHTML = `<span class="text-danger">Critical Error: ${e.message}</span>`;
    }
}

// QUIZ LOGIC
let currentQuizData = [];
let currentQuestionIndex = 0;
let userScore = 0;
let currentQuizExplanation = "";

function renderQuiz(quizData) {
    if (!quizData || !quizContainer) return;
    currentQuizData = Array.isArray(quizData) ? quizData : [quizData];
    currentQuestionIndex = 0;
    userScore = 0;
    showQuestion(0);
}

function showQuestion(index) {
    if (index >= currentQuizData.length) {
        showResults();
        return;
    }
    const quiz = currentQuizData[index];
    currentQuizExplanation = quiz.explanation || "Great!";
    let optionsHtml = '';
    quiz.options.forEach((opt, idx) => {
        optionsHtml += `
            <button class="btn btn-outline-light w-100 mb-3 text-start p-3 quiz-option" 
                    onclick="checkAnswer(${idx}, ${quiz.correct})" id="opt-${idx}">
                <span class="badge bg-secondary me-2">${String.fromCharCode(65 + idx)}</span> ${opt}
            </button>
        `;
    });
    const progress = ((index + 1) / currentQuizData.length) * 100;
    quizContainer.innerHTML = `
        <div class="d-flex justify-content-between mb-2">
            <span class="badge bg-primary rounded-pill px-3 py-2">DIFFICULTY: ${quiz.difficulty ? quiz.difficulty.toUpperCase() : 'General'}</span>
            <small class="text-muted fw-bold">Question ${index + 1} / ${currentQuizData.length}</small>
        </div>
        <div class="progress mb-4" style="height: 4px;">
            <div class="progress-bar bg-info" role="progressbar" style="width: ${progress}%"></div>
        </div>
        <h4 class="mb-4 fw-bold">${quiz.question}</h4>
        <div>${optionsHtml}</div>
        <div id="quiz-feedback" class="mt-4 p-3 rounded d-none fade-in"></div>
        <button id="next-btn" class="btn btn-primary w-100 mt-3 d-none" onclick="nextQuestion()">Next Question <i class="bi bi-arrow-right"></i></button>
    `;
}

window.checkAnswer = function (selected, correct) {
    document.querySelectorAll('.quiz-option').forEach(b => b.disabled = true);
    const feedback = document.getElementById('quiz-feedback');
    const nextBtn = document.getElementById('next-btn');
    const isCorrect = selected === correct;
    const btn = document.getElementById(`opt-${selected}`);
    feedback.classList.remove('d-none');
    nextBtn.classList.remove('d-none');
    if (isCorrect) {
        userScore++;
        btn.classList.add('border-success', 'text-success');
        feedback.classList.add('bg-success', 'bg-opacity-10', 'text-success');
        feedback.innerHTML = `<strong>Correct!</strong><br><span class="small">${currentQuizExplanation}</span>`;
    } else {
        btn.classList.add('border-danger', 'text-danger');
        document.getElementById(`opt-${correct}`).classList.add('border-success', 'text-success');
        feedback.classList.add('bg-danger', 'bg-opacity-10', 'text-danger');
        feedback.innerHTML = `<strong>Incorrect.</strong><br><span class="small">${currentQuizExplanation}</span>`;
    }
}

window.nextQuestion = function () {
    currentQuestionIndex++;
    showQuestion(currentQuestionIndex);
}

function showResults() {
    const total = currentQuizData.length;
    const percent = Math.round((userScore / total) * 100);
    quizContainer.innerHTML = `
        <div class="text-center py-5 fade-in">
            <h2 class="mb-3">Quiz Complete!</h2>
            <div class="display-1 fw-bold text-primary mb-3">${userScore}/${total}</div>
            <button class="btn btn-outline-light rounded-pill px-4" onclick="location.reload()">Start New Session</button>
        </div>
    `;
}

// --- CONTENT RECOMMENDATION SEARCH ---
const searchBtn = document.getElementById('content-search-btn');
const searchInput = document.getElementById('content-search-input');
const resultsTable = document.getElementById('recommendation-results');
const resultsBody = document.getElementById('recommendation-table-body');
const embedContainer = document.getElementById('video-embed-container');

if (searchBtn) {
    searchBtn.addEventListener('click', () => {
        const query = searchInput.value.trim();
        if (query) searchContent(query);
    });
}

// Allow Enter key
if (searchInput) {
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            const query = searchInput.value.trim();
            if (query) searchContent(query);
        }
    });
}

async function searchContent(query) {
    try {
        // UI Feedback
        const originalText = searchBtn.innerHTML;
        searchBtn.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Finding...';
        searchBtn.disabled = true;

        const response = await fetch('/api/recommend-content', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                topic: query,
                emotion: lastEmotion,
                category: currentCategory
            })
        });
        const data = await response.json();

        if (data.success) {
            renderRecommendations(data.recommendations);
        } else {
            console.error("Search Failed:", data.error);
        }
    } catch (e) {
        console.error("Search Error:", e);
    } finally {
        searchBtn.innerHTML = '<i class="bi bi-search me-2"></i>Find';
        searchBtn.disabled = false;
    }
}

function renderRecommendations(items) {
    // Hide embeds, show table
    if (embedContainer) embedContainer.classList.add('d-none');
    if (resultsTable) {
        resultsTable.classList.remove('d-none');
        resultsBody.innerHTML = items.map(item => `
            <tr>
                <td class="ps-4 fw-bold">${item.title}</td>
                <td><span class="badge bg-secondary">${item.platform}</span></td>
                <td class="small text-muted">${item.reason}</td>
                <td class="pe-4 text-end">
                    <a href="${item.link}" target="_blank" class="btn btn-sm btn-outline-primary rounded-pill">
                        Watch <i class="bi bi-box-arrow-up-right ms-1"></i>
                    </a>
                </td>
            </tr>
        `).join('');
    }
}

function renderVideo(videos) {
    if (!embedContainer) return;

    // Logic: If Movies/Arts, prioritize Search UI
    if (currentCategory === 'movies' || currentCategory === 'arts') {
        embedContainer.classList.add('d-none');
        // Ensure table is hidden until search
        if (resultsTable) resultsTable.classList.add('d-none');
        return;
    }

    // Default Tech/Motivation behavior (Embeds)
    embedContainer.classList.remove('d-none');
    if (resultsTable) resultsTable.classList.add('d-none');

    // Clear search input for clarity
    if (searchInput) searchInput.value = '';

    logToOverlay(`Rendering ${Array.isArray(videos) ? videos.length : 1} videos...`);
    let videoList = Array.isArray(videos) ? videos : [videos];

    embedContainer.innerHTML = videoList.map(video => {
        // Extract ID
        let id = video.url.split('embed/')[1] || video.url.split('v=')[1];
        if (id && id.includes('?')) id = id.split('?')[0];

        return `
            <div class="col-md-4 fade-in">
                <div class="card h-100 border-0 shadow-sm overflow-hidden content-card">
                    <div class="ratio ratio-16x9">
                        <iframe src="https://www.youtube.com/embed/${id}?rel=0&modestbranding=1" 
                                title="${video.title}" allowfullscreen class="rounded-top"></iframe>
                    </div>
                    <div class="card-body p-3">
                        <h6 class="card-title fw-bold mb-1 text-truncate" title="${video.title}">${video.title}</h6>
                        <p class="card-text small text-muted mb-0">${video.description || 'Watch now.'}</p>
                    </div>
                </div>
            </div>
        `;
    }).join('');
}


function renderMusic(music, emotion) {
    const section = document.getElementById('music-section');
    const container = document.getElementById('music-player-container');
    const badge = document.getElementById('music-mood-badge');
    const placeholder = document.getElementById('music-player-placeholder');

    if (!section || !container || !music) {
        logToOverlay("Music skipped - data missing", 'warn');
        return;
    }
    logToOverlay(`Setting up music: ${music.title}`);

    // Extract Audio ID
    let audioId = music.url.split('embed/')[1] || music.url.split('v=')[1];
    if (audioId && audioId.includes('?')) audioId = audioId.split('?')[0];

    const directUrl = `https://www.youtube.com/watch?v=${audioId}`;

    // Hide Placeholder
    if (placeholder) placeholder.classList.add('d-none');

    // UI with Manual Controls
    container.innerHTML = `
        <div class="d-flex align-items-center p-3 bg-dark text-white gap-3 flex-wrap" 
             style="background: linear-gradient(90deg, #121212 0%, #282828 100%) !important; border-top: 1px solid #444;">
            <div class="music-icon-wrapper" id="music-disc">
                <i class="bi bi-disc-fill fs-2 text-warning animate-spin-slow"></i>
            </div>
            <div class="music-info flex-grow-1 min-w-0">
                <h6 class="fw-bold mb-0 text-warning text-truncate">${music.title}</h6>
                <small class="text-muted italic">Vibe: ${emotion}</small>
            </div>

            <!-- MANUAL CONTROLS -->
            <div class="d-flex gap-2">
                <button class="btn btn-warning rounded-pill btn-sm px-3 d-flex align-items-center gap-2 shadow-sm" onclick="toggleMusic()">
                    <i class="bi bi-play-fill" id="music-toggle-icon"></i>
                    <span id="music-toggle-text">Play</span>
                </button>
                <a href="${directUrl}" target="_blank" class="btn btn-outline-warning btn-sm rounded-pill px-3 fw-bold" style="font-size: 0.7rem; border: 1px solid var(--gold-primary) !important;">
                    <i class="bi bi-youtube me-1"></i>YouTube Fallback
                </a>
            </div>
        </div>
    `;

    if (badge) badge.textContent = `Vibe: ${emotion}`;

    // Initialize player
    if (audioId) {
        safeYTCall(() => {
            logToOverlay("Connecting Audio Engine...");
            if (musicPlayer) { try { musicPlayer.destroy(); } catch (e) { } }
            musicPlayer = new YT.Player('hidden-music-player', {
                height: '0', width: '0',
                videoId: audioId,
                playerVars: { 'autoplay': 0, 'controls': 0 },
                events: {
                    'onReady': () => logToOverlay("Audio Ready", 'success'),
                    'onStateChange': (event) => {
                        const icon = document.getElementById('music-toggle-icon');
                        const text = document.getElementById('music-toggle-text');
                        const disc = document.getElementById('music-disc');
                        if (event.data === YT.PlayerState.PLAYING) {
                            if (icon) icon.className = 'bi bi-pause-fill';
                            if (text) text.textContent = 'Pause';
                            if (disc) disc.classList.add('pulse-animation');
                            logToOverlay("Audio: Playing");
                        } else {
                            if (icon) icon.className = 'bi bi-play-fill';
                            if (text) text.textContent = 'Play';
                            if (disc) disc.classList.remove('pulse-animation');
                            logToOverlay("Audio: Stopped");
                        }
                    },
                    'onError': (e) => {
                        let msg = `Audio Error: Code ${e.data}`;
                        if (e.data == 150 || e.data == 101) {
                            msg = "Licensing Block (Domain Restricted)";
                            logToOverlay("PREMIUM BLOCK: This track restricts playing on 'localhost'.", "warn");
                        } else {
                            logToOverlay(msg, 'error');
                        }
                        const text = document.getElementById('music-toggle-text');
                        if (text) text.textContent = "Restricted (Use Fallback)";
                    }
                }
            });
        });
    }
}

window.toggleMusic = function () {
    if (!musicPlayer || typeof musicPlayer.getPlayerState !== 'function') return;
    const state = musicPlayer.getPlayerState();
    if (state === YT.PlayerState.PLAYING) {
        musicPlayer.pauseVideo();
    } else {
        musicPlayer.playVideo();
    }
};

// --- CHAT LOGIC ---
const chatInput = document.getElementById('chat-input');
const sendChatBtn = document.getElementById('send-chat-btn');
const chatMessages = document.getElementById('chat-messages');

if (sendChatBtn) {
    sendChatBtn.addEventListener('click', () => sendChatMessage());
    chatInput.addEventListener('keypress', (e) => { if (e.key === 'Enter') sendChatMessage(); });
}

async function stopCamera() {
    if (videoFeed.srcObject) {
        const tracks = videoFeed.srcObject.getTracks();
        tracks.forEach(track => track.stop());
        videoFeed.srcObject = null;
    }
    clearInterval(emotionCheckInterval);
}

async function sendChatMessage(overrideText = null) {
    const text = overrideText || (chatInput ? chatInput.value.trim() : "");
    if (!text) return;

    if (!overrideText && chatInput) chatInput.value = '';
    appendMessage(userName, text, 'user');

    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text, emotion: lastEmotion })
        });
        const data = await response.json();
        if (data.success) {
            appendMessage('AI Mentor', data.message, 'ai');

            // Update Emotion from Language Analysis
            if (data.detected_emotion) {
                lastEmotion = data.detected_emotion;
                updateUI(data.detected_emotion);

                // Update Micro Dot (if exists)
                const dot = document.getElementById('chat-emotion-dot');
                if (dot) {
                    const colors = { 'Happy': '#ffc107', 'Sad': '#0d6efd', 'Frustrated': '#dc3545', 'Neutral': '#198754' };
                    dot.style.background = colors[data.detected_emotion] || '#ccc';
                }

                // DYNAMIC ANALYSIS: UPDATE BUTTON STATE (FOR CHAT AND VOICE)
                const jumpBtns = [
                    { btn: document.getElementById('jump-to-content-btn'), text: document.getElementById('btn-text') },
                    { btn: document.getElementById('voice-jump-to-content-btn'), text: document.getElementById('voice-btn-text') }
                ];

                // IMMEDIATELY ACTIVATE IF EMOTION IS DETECTED (NON-NEUTRAL) OR ANALYSIS COMPLETE
                const isClearMood = data.detected_emotion && data.detected_emotion !== 'Neutral';

                if (data.analysis_complete || isClearMood || (data.analysis_progress >= 100)) {
                    jumpBtns.forEach(item => {
                        const { btn, text } = item;
                        if (btn && btn.disabled) {
                            btn.disabled = false;
                            btn.style.background = 'var(--gold-accent)';
                            btn.style.color = 'var(--gold-dark)';
                            btn.classList.add('animate-pulse-subtle', 'btn-warning');

                            // Custom Encouraging Text based on mood
                            let encouragement = 'Check content for my mood ✨';
                            if (data.detected_emotion === 'Sad') encouragement = 'Click to make your mood even better 💙';
                            else if (data.detected_emotion === 'Frustrated') encouragement = 'Click for a calm coding break 🌿';
                            else if (data.detected_emotion === 'Happy') encouragement = 'Click to keep the great energy! 🚀';
                            else if (data.detected_emotion === 'Surprised') encouragement = 'Click to explore your discovery 😲';
                            else if (isClearMood) encouragement = `Explore content for your ${data.detected_emotion} mood ✨`;

                            if (text) text.innerHTML = `<i class="bi bi-stars me-2"></i>${encouragement}`;

                            // Add interactive alert in chat (only for chat mode visually)
                            if (btn.id === 'jump-to-content-btn') {
                                setTimeout(() => {
                                    appendMessage('System', `✨ I feel you! I've prepared something special for your <strong>${data.detected_emotion}</strong> mood. Please <strong>click the button below</strong>.`, 'ai');
                                }, 1000);
                            }
                        }
                    });
                }
            }

            if (data.content) loadContent(lastEmotion);
            if (isVoiceActive) speak(data.message);
        }
    } catch (e) { console.error("Chat Error:", e); }
}

const jumpBtns = [
    document.getElementById('jump-to-content-btn'),
    document.getElementById('voice-jump-to-content-btn')
];

jumpBtns.forEach(btn => {
    if (btn) {
        btn.addEventListener('click', () => {
            // Stop voice if active
            if (isVoiceActive && recognition) {
                isVoiceActive = false;
                recognition.stop();
            }

            // Go to Dashboard
            document.getElementById('chat-page').classList.add('d-none');
            document.getElementById('voice-page').classList.add('d-none');
            contentPage.classList.remove('d-none');
            isDashboardActive = true;
            currentMoodText.innerHTML = `${lastEmotion} Mood <span class="fs-6 text-muted ms-2">(${userName}'s Session)</span>`;
            updateLanguageNav();
            loadContent(lastEmotion);
        });
    }
});

function appendMessage(sender, text, type) {
    if (!chatMessages) return;
    const msgDiv = document.createElement('div');
    msgDiv.className = `${type}-msg fade-in`;
    msgDiv.innerHTML = `<strong>${sender}:</strong> ${text}`;
    chatMessages.appendChild(msgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// --- VOICE LOGIC ---
let recognition;
let isVoiceActive = false;
let isAISpeaking = false;

function startVoiceDiscovery() {
    window.SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!window.SpeechRecognition) {
        alert("Voice recognition not supported.");
        return;
    }
    recognition = new SpeechRecognition();
    recognition.interimResults = true;
    isVoiceActive = true;

    recognition.addEventListener('result', e => {
        if (isAISpeaking) return; // Ignore if AI is speaking
        const transcript = Array.from(e.results).map(r => r[0].transcript).join('');
        const status = document.getElementById('voice-status');
        if (status) status.textContent = `"${transcript}"`;
        if (e.results[0].isFinal) sendChatMessage(transcript);
    });

    recognition.addEventListener('end', () => {
        if (isVoiceActive && !isAISpeaking) {
            try { recognition.start(); } catch (e) { }
        }
    });

    recognition.start();
}

function speak(text) {
    if (!text) return;

    // Stop listening while AI speaks to avoid feedback loop
    isAISpeaking = true;
    if (recognition) {
        try { recognition.stop(); } catch (e) { }
    }

    const utterance = new SpeechSynthesisUtterance(text);

    utterance.onend = () => {
        isAISpeaking = false;
        if (isVoiceActive && recognition) {
            try { recognition.start(); } catch (e) { }
        }
    };

    utterance.onerror = () => {
        isAISpeaking = false;
        if (isVoiceActive && recognition) {
            try { recognition.start(); } catch (e) { }
        }
    };

    window.speechSynthesis.speak(utterance);
}

// initCamera(); // REMOVED GLOBAL INIT TO PROTECT PRIVACY
