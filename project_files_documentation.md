# SIET Student LMS Portal - Project Documentation

This document provides a comprehensive map and explanation of all files and data structures in the **SIET Student LMS Portal** project.

---

## 📂 Project Directory Structure

The project is structured as a light-weight, high-performance static web application consisting of three main client-side files, plus local configuration:

```text
Hackathon/
├── index.html                   # HTML structure, views, and modal layouts
├── style.css                    # UI styles, animations, responsive rules, and theme systems
├── app.js                       # Logic controller, course databases, and API client integration
└── project_files_documentation.md # [This File] Complete architecture documentation
```

---

## 🎨 Frontend Structural Layer (`index.html`)

The structural layer contains the single-page application (SPA) views, navbar, user profile status cards, modals, and templates.

### Key Sections:
1. **Global Header & Navigation (`.navbar`):** Holds the SIET logo crest, active view buttons (`Home`, `Courses`, `Dashboard`, `Assistant`), and the current user profile status.
2. **Contextual Breadcrumb Bar (`.breadcrumb-bar`):** Dynamic breadcrumb path updates depending on the course selection or current question index.
3. **SPA View Router Containers:**
   - `#view-home`: Landing hero panel with curriculum features and quick action links.
   - `#view-courses`: Grid of available programming languages (Python, Data Structures, DBMS, JavaScript) with real-time course progress bars.
   - `#view-course-detail`: Interactive workspace containing the curriculum index accordion (Sidebar) and the study panel (Question panel, MCQ card, code editor, and console terminal logs).
   - `#view-dashboard`: Consolidated metrics showing overall completion progress (circular indicator), unlockable achievements (Badges card), and a detailed student performance grid matrix.
   - `#view-assistant`: Dual-pane interface housing the dynamic Study Planner sidebar on the left and the **AI Study Assistant** chat workspace on the right.
4. **Modals & Overlays:**
   - `#auth-overlay`: Signup/Login screen enforcing user profile registration.
5. **AI Chatbot Float (`#chatbot-container`):** Floating widget that opens the **Helping Partner** chat window.

---

## 💄 Presentation & Theme Layer (`style.css`)

Responsible for the visual aesthetics, transition effects, grid layouts, custom terminal scrollbars, and the color token system.

### Color Design System Tokens:
- `--primary`: `#008542` (SIET Deep Green)
- `--success`: `#10b981` (Emerald Green)
- `--pending`: `#f59e0b` (Amber Orange)
- `--locked`: `#94a3b8` (Muted Gray)
- `--bg-dark`: `#1e293b` (Sleek Slate Dark)
- `--font-sans`: `'Inter'`, sans-serif
- `--font-header`: `'Outfit'`, sans-serif

### Core Visual Components:
- **Circular Progress Chart:** SVG dash-offset animations showing progress values dynamically.
- **Code Workspace Console:** Styled like an IDE terminal emulator with monospace fonts (`Fira Code`).
- **Timetable Attachment Buttons:** Customized overlay upload inputs.
- **API Key Settings Overlay:** Glassmorphism overlay positioned over active chat sessions for credential management.

---

## 🧠 Application Logic & Integration Layer (`app.js`)

Manages the core state machine, interactive playgrounds, mock code compiler, and coordinates requests to **Pollinations AI**.

### 1. Active State Model
```javascript
let currentUser = null;
let currentView = "courses";
let activeCourseId = null;
let activeLevelId = null;
let activeQuestionId = null;
let currentLearningProfile = null;
```

### 2. Courses Database Schema (`coursesDatabase`)
The project includes a mock database of courses structured into logical completion levels.
```typescript
interface Question {
    id: string;
    title: string;
    type: "mcq" | "fillup" | "coding";
    desc: string;
    options?: string[]; // for mcq
    answer: string; // verify token or code target
    codeTemplate?: string; // starter code template
}

interface Level {
    id: string;
    title: string;
    questions: Question[];
}

interface Course {
    id: string;
    title: string;
    tech: string;
    desc: string;
    levels: Level[];
}
```

### 3. AI Integrations (Pollinations AI v1 API)
All queries route through `https://gen.pollinations.ai/v1/chat/completions` using authorization bearer tokens.

- **AI Chatbot (Helping Partner):** 
  - *Context:* Renders programming logic hints or general concepts.
  - *Restriction:* Detects if the student is on the problem-solving workspace; if so, system prompts strictly forbid giving out direct solutions, keeping explanations conceptual.
- **AI Assistant:** 
  - *Context:* Free-form learning dialogues, streak trackers, and timetable uploads.
  - *Adaptability:* Adapts teaching methodology based on the student's **Learning Style Profile**:
    - *Visual Analogical Learner:* Rich analogies and comparison tables.
    - *Pseudocode & Logic Explorer:* Step-by-step logic algorithms and edge-case analysis.
    - *Step-by-Step Builder:* High positive reinforcement with line-by-line code breakdowns.

---

## 💾 Local Storage Schema

The portal persists state across browser reloads using the following keys:

| Key | Format | Description |
|---|---|---|
| `siet_logged_user` | JSON String | Current user's credentials and profile settings |
| `siet_progress_matrix` | JSON String | Maps completed questions to verify level achievements |
| `siet_streak_count` | String | Number of consecutive active days |
| `siet_last_active_date` | Date String | Last day user completed a question |
| `siet_user_learning_profile` | String | Chosen cognitive profile name (Visual, Logic, etc.) |
| `siet_user_schedule` | JSON Array | Timetable slots generated by the exam scheduler |
| `pollinations_api_key` | String | Configured API key for chat requests |
