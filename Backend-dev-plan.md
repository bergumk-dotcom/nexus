# Backend Development Plan

## 1️⃣ Executive Summary
- **Goal:** Build a robust, scalable backend for the Market Intelligence & Social Monitoring Dashboard.
- **Tech Stack:** FastAPI (Python 3.13), MongoDB Atlas (Motor/Pydantic v2).
- **Constraints:** No Docker, single-branch Git flow (`main`), manual verification per task.
- **Strategy:** We will execute 7 dynamic sprints to implement authentication, data ingestion, and all reporting modules visible in the frontend.

---

## 2️⃣ In-Scope & Success Criteria

### In-Scope Features
- **Authentication:** Signup, Login (JWT), Logout, Get Current User.
- **Dashboard Overview:** Aggregated metrics, recent activity, and high-level trends.
- **Market Insights:** Trend data, category performance.
- **Partner Alignment:** Partner scoring, engagement tracking.
- **Social Monitoring:** Social mentions, platform filtering, sentiment analysis.
- **Risk & Compliance:** Risk logging, severity classification, status updates.
- **AI Investments:** Investment tracking, ROI analysis.
- **Notifications:** Real-time alerts (via polling/endpoints).

### Success Criteria
- All frontend pages render with live data from MongoDB.
- `POST /auth/login` returns a valid JWT; protected routes reject invalid tokens.
- All manual test steps pass via the Frontend UI.
- Code is pushed to `main` only after sprint verification.

---

## 3️⃣ API Design

**Base Path:** `/api/v1`  
**Error Format:** `{ "detail": "Error message" }`

### Authentication
- `POST /auth/signup` - Register new user (Argon2 hashing).
- `POST /auth/login` - Authenticate & return JWT (OAuth2PasswordRequestForm).
- `POST /auth/logout` - (Client-side token removal).
- `GET /auth/me` - Validate token & return user profile.

### Dashboard & Summary
- `GET /summary` - Aggregate counts (mentions, risks, partners) & top keywords.
- `GET /trends` - Daily sentiment/volume data for charts.

### Domain Features
- `GET /market-trends` - List market trends.
- `GET /partners` - List partner alignment scores.
- `GET /social-mentions` - List social mentions with filtering.
- `GET /competitors` - List competitor activities.
- `GET /risks` - List risks.
- `POST /risks` - Create/Report a new risk.
- `PATCH /risks/{id}` - Update risk status.
- `GET /investments` - List AI investments.
- `GET /notifications` - List user notifications.

---

## 4️⃣ Data Model (MongoDB Atlas)

### `users`
- `email` (string, unique)
- `hashed_password` (string)
- `full_name` (string)
- `role` (string, default: "user")
- *Example:* `{ "email": "admin@example.com", "role": "admin" }`

### `market_trends`
- `category` (string)
- `value` (float)
- `change` (float)
- `timestamp` (datetime)
- *Example:* `{ "category": "AI/ML", "value": 85.5, "change": 12.0 }`

### `partner_alignments`
- `partner_name` (string)
- `satisfaction_score` (int)
- `alignment_score` (int)
- `engagement_level` (enum: high, medium, low)
- *Example:* `{ "partner_name": "TechCorp", "satisfaction_score": 88 }`

### `social_mentions`
- `platform` (enum: twitter, linkedin, etc.)
- `content` (string)
- `author` (string)
- `sentiment` (enum: positive, negative, neutral)
- `is_influencer` (bool)
- `timestamp` (datetime)

### `risks`
- `title` (string)
- `description` (string)
- `severity` (enum: critical, high, medium, low)
- `category` (string)
- `status` (enum: open, in-progress, resolved)
- `timestamp` (datetime)

### `ai_investments`
- `technology` (string)
- `investment_amount` (float)
- `roi` (float)
- `maturity_level` (string)

---

## 5️⃣ Frontend Audit & Feature Map

| Page / Component | Route | Endpoint Needed | Model |
| :--- | :--- | :--- | :--- |
| **Login** | `/login` | `POST /auth/login` | User |
| **Register** | `/register` | `POST /auth/signup` | User |
| **Overview** | `/` | `GET /summary`, `GET /trends`, `GET /risks` | Mixed |
| **Market Insights** | `/market-insights` | `GET /market-trends` | MarketTrend |
| **Partner Alignment** | `/partner-alignment` | `GET /partners` | PartnerAlignment |
| **Social Monitoring** | `/social-monitoring` | `GET /social-mentions` | SocialMention |
| **Risk & Compliance** | `/risk-compliance` | `GET /risks`, `POST /risks` | Risk |
| **AI Investments** | `/ai-investments` | `GET /investments` | AIInvestment |
| **Notifications** | (Topbar) | `GET /notifications` | Notification |

---

## 6️⃣ Configuration & ENV Vars
- `APP_ENV`: `development`
- `PORT`: `8000`
- `MONGODB_URI`: `mongodb+srv://...`
- `JWT_SECRET`: `[generated-secret]`
- `JWT_EXPIRES_IN`: `86400` (1 day)
- `CORS_ORIGINS`: `http://localhost:5173,http://localhost:3000`

---

## 7️⃣ Testing Strategy (Manual via Frontend)
- **Validation:** All features must be verified by clicking through the running Frontend connected to the local Backend.
- **Process:**
  1. Implement task backend logic.
  2. Perform "Manual Test Step" in browser.
  3. If pass, mark done. If fail, fix & retry.
- **Merge Rule:** Commit to `main` only when all tasks in a sprint are verified.

---

## 🔟 Dynamic Sprint Plan & Backlog

## 🧱 S0 – Environment Setup (Always)
**Objectives:**
- Initialize FastAPI project with `uv` or `pip`.
- Configure MongoDB Atlas connection.
- Setup CORS and `/healthz`.

**Tasks:**
- Create `main.py` with FastAPI app and CORS.
  - *Test Step:* Run app, check `http://localhost:8000/docs`.
  - *User Test Prompt:* "Verify Swagger UI loads."
- Connect to MongoDB using Motor.
  - *Test Step:* `/healthz` endpoint returns `{"status": "ok", "db": "connected"}`.
  - *User Test Prompt:* "Check health endpoint response."
- Initialize Git & `.gitignore`.

**Definition of Done:**
- Backend running on port 8000.
- Frontend connected (update `vite.config` or `.env` if needed).

---

## 🧩 S1 – Basic Auth
**Objectives:**
- Secure the app with JWT Authentication.

**Tasks:**
- Implement User Model & Pydantic Schemas.
- Create `POST /auth/signup` endpoint.
  - *Test Step:* Use Frontend Register page to create an account.
  - *User Test Prompt:* "Register a new user 'test@example.com' and ensure success message."
- Create `POST /auth/login` endpoint (OAuth2 form data).
  - *Test Step:* Use Frontend Login page.
  - *User Test Prompt:* "Login with new account. Verify redirection to Overview."
- Create `GET /auth/me` endpoint.
  - *Test Step:* Check Network tab on Overview page load.
  - *User Test Prompt:* "Ensure /me call succeeds after login."

**Definition of Done:**
- User can signup, login, and stay authenticated.

---

## 📊 S2 – Dashboard Overview Data
**Objectives:**
- Populate the main dashboard with aggregated data.

**Tasks:**
- Create `GET /summary` endpoint (returns counts for mentions, risks, partners).
  - *Test Step:* Load Overview page, verify top cards show numbers (not skeletons).
  - *User Test Prompt:* "Verify Summary Cards display real numbers."
- Create `GET /trends` endpoint (sentiment history).
  - *Test Step:* Verify 'Sentiment Trends' chart renders.
  - *User Test Prompt:* "Check if the Sentiment Line Chart is populated."

**Definition of Done:**
- Overview page loads without errors or skeletons.

---

## 📈 S3 – Market & Partner Insights
**Objectives:**
- Enable specific analytic views.

**Tasks:**
- Create `GET /market-trends` with seeding script.
  - *Test Step:* Visit 'Market Insights' page.
  - *User Test Prompt:* "Verify market trend list/charts are visible."
- Create `GET /partners` endpoint.
  - *Test Step:* Visit 'Partner Alignment' page.
  - *User Test Prompt:* "Verify partner list and alignment scores."

**Definition of Done:**
- Market and Partner pages fully functional.

---

## 💬 S4 – Social Monitoring
**Objectives:**
- Social media data feed.

**Tasks:**
- Create `SocialMention` model.
- Create `GET /social-mentions` with filtering (platform, sentiment).
  - *Test Step:* Visit 'Social Monitoring' page.
  - *User Test Prompt:* "Verify feed loads. Test filters (e.g., filter by 'twitter')."

**Definition of Done:**
- Social monitoring feed works with filters.

---

## ⚠️ S5 – Risks & Compliance
**Objectives:**
- Risk management module.

**Tasks:**
- Create `Risk` model.
- Create `GET /risks` and `POST /risks`.
  - *Test Step:* Visit 'Risk & Compliance'.
  - *User Test Prompt:* "Verify risk list. (If UI allows) Create a new risk and verify it appears."

**Definition of Done:**
- Risk board is active.

---

## 🤖 S6 – AI Investment & Notifications
**Objectives:**
- Finalize remaining modules.

**Tasks:**
- Create `GET /investments`.
  - *Test Step:* Visit 'AI Investments' page.
  - *User Test Prompt:* "Verify Investment table/cards."
- Create `GET /notifications`.
  - *Test Step:* Click Notification Bell in top bar.
  - *User Test Prompt:* "Verify notification list drops down."

**Definition of Done:**
- All pages verified. Project complete.