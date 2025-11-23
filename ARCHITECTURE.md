# 🏗️ SIXT AI Sales Assistant - Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│                         SIXT AI SALES ASSISTANT                             │
│                         Full-Stack Flask Application                        │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                              FRONTEND LAYER                                 │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                         index.html (149 lines)                       │  │
│  │  • 5-Step Booking Wizard                                             │  │
│  │  • Chat Widget Interface                                             │  │
│  │  • Responsive Layout                                                 │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                    ↕                                        │
│  ┌──────────────────────┐                         ┌──────────────────────┐ │
│  │  style.css           │                         │  app.js              │ │
│  │  (558 lines)         │                         │  (436 lines)         │ │
│  │  • Modern Design     │ ←────────────────────→  │  • State Management  │ │
│  │  • Animations        │                         │  • API Calls         │ │
│  │  • Responsive        │                         │  • Chat Logic        │ │
│  └──────────────────────┘                         └──────────────────────┘ │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
                                     ↕
                              HTTP/REST API
                                     ↕
┌─────────────────────────────────────────────────────────────────────────────┐
│                              BACKEND LAYER                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │                         app.py (149 lines)                           │  │
│  │  Flask Application with 14 Routes:                                   │  │
│  │  • GET  /                          → Main page                       │  │
│  │  • POST /api/booking/create        → Create booking                  │  │
│  │  • GET  /api/booking/<id>          → Get booking                     │  │
│  │  • GET  /api/booking/<id>/vehicles → List vehicles                   │  │
│  │  • POST /api/chat                  → Chat with AI                    │  │
│  │  • POST /api/car/lock              → Lock car                        │  │
│  │  • ... and more                                                       │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                    ↕                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                        SERVICES LAYER                               │   │
│  ├─────────────────────────────────────────────────────────────────────┤   │
│  │                                                                      │   │
│  │  ┌────────────────────────┐        ┌────────────────────────────┐  │   │
│  │  │  sixt_api.py          │        │  chatbot.py                │  │   │
│  │  │  (90 lines)            │        │  (293 lines)               │  │   │
│  │  │                        │        │                            │  │   │
│  │  │  Methods:              │        │  Gemini 2.0 Flash          │  │   │
│  │  │  • create_booking()    │        │  • Conversational AI       │  │   │
│  │  │  • get_vehicles()      │        │  • Customer Profiling      │  │   │
│  │  │  • get_protections()   │        │  • 4 Function Tools        │  │   │
│  │  │  • assign_vehicle()    │        │  • WTP Detection           │  │   │
│  │  │  • complete_booking()  │        │  • Context Awareness       │  │   │
│  │  │  • lock_car()          │        │                            │  │   │
│  │  │  • unlock_car()        │        │  Tools:                    │  │   │
│  │  │  • blink_car()         │        │  • get_destination_news()  │  │   │
│  │  │                        │        │  • get_vehicle_data()      │  │   │
│  │  └────────────────────────┘        │  • get_protection_data()   │  │   │
│  │             ↕                      │  • get_addon_data()        │  │   │
│  │             │                      └────────────────────────────┘  │   │
│  │             │                                  ↕                    │   │
│  └─────────────┼──────────────────────────────────┼──────────────────┘   │
│                │                                  │                        │
└────────────────┼──────────────────────────────────┼────────────────────────┘
                 ↓                                  ↓
┌─────────────────────────────────────────────────────────────────────────────┐
│                          EXTERNAL SERVICES                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────────────┐  ┌──────────────────────┐  ┌─────────────────┐  │
│  │  SIXT HackaTUM API   │  │  Google Gemini API   │  │  GNews API      │  │
│  │                      │  │                      │  │                 │  │
│  │  • Vehicles          │  │  • gemini-2.0-flash  │  │  • News Search  │  │
│  │  • Protections       │  │  • Function Calling  │  │  • Destination  │  │
│  │  • Add-ons           │  │  • Chat History      │  │    Intelligence │  │
│  │  • Bookings          │  │  • Tool Integration  │  │                 │  │
│  │  • Car Control       │  │                      │  │                 │  │
│  └──────────────────────┘  └──────────────────────┘  └─────────────────┘  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## 📊 Code Statistics

```
╔════════════════════════════════════════════════════════════════════════╗
║                        LINES OF CODE BREAKDOWN                         ║
╠════════════════════════════════════════════════════════════════════════╣
║                                                                        ║
║  Backend (Python)                                                      ║
║    • app.py                    149 lines  │ Main Flask app            ║
║    • services/chatbot.py       293 lines  │ AI chatbot logic          ║
║    • services/sixt_api.py       90 lines  │ SIXT API integration      ║
║    • demo.py                   ...        │ Testing script            ║
║                                           │                           ║
║  Frontend (JavaScript)                    │                           ║
║    • static/js/app.js          436 lines  │ UI logic & API calls      ║
║                                           │                           ║
║  Styling (CSS)                            │                           ║
║    • static/css/style.css      558 lines  │ Modern responsive design  ║
║                                           │                           ║
║  Templates (HTML)                         │                           ║
║    • templates/index.html      149 lines  │ Main application page     ║
║                                           │                           ║
║  ──────────────────────────────────────── │ ────────────────────────  ║
║  TOTAL SOURCE CODE:           ~1,676 lines│                           ║
║                                           │                           ║
╚════════════════════════════════════════════════════════════════════════╝
```

## 🔄 Data Flow

```
┌────────────┐
│    USER    │
└─────┬──────┘
      │
      │ 1. Enter Destination
      ↓
┌──────────────────┐
│  Create Booking  │ ────→ SIXT API: POST /api/booking
└─────┬────────────┘
      │
      │ 2. Start Conversation
      ↓
┌──────────────────┐
│  Chat with AI    │ ────→ Gemini API: Generate Response
└─────┬────────────┘        ↓
      │              Tool Call: get_vehicle_data()
      │                      ↓
      │              SIXT API: GET /vehicles
      │                      ↓
      ↓              Tool Call: get_destination_news()
┌──────────────────┐        ↓
│  View Vehicles   │  GNews API: Search destination
└─────┬────────────┘        ↓
      │              Return context to AI
      │                      ↓
      │ 3. Select Vehicle    │
      ↓                      ↓
┌──────────────────┐  AI provides recommendation
│ Assign Vehicle   │ ────→ SIXT API: POST /vehicles/{id}
└─────┬────────────┘
      │
      │ 4. Continue Chat (Protection)
      ↓
┌──────────────────┐
│ Select Protection│ ────→ SIXT API: POST /protections/{id}
└─────┬────────────┘
      │
      │ 5. Add Extras
      ↓
┌──────────────────┐
│  Select Add-ons  │
└─────┬────────────┘
      │
      │ 6. Complete
      ↓
┌──────────────────┐
│ Complete Booking │ ────→ SIXT API: POST /complete
└─────┬────────────┘
      │
      ↓
┌────────────┐
│CONFIRMATION│
└────────────┘
```

## 🧠 AI Chatbot Intelligence

```
┌─────────────────────────────────────────────────────────────────┐
│                  CONVERSATION INTELLIGENCE                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Customer Profiling Dimensions:                                │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  STATUS SENSITIVITY                                      │ │
│  │  ═══════════════════                                     │ │
│  │  Low   ├───────────┼───────────┤   High                 │ │
│  │                    ↑                                     │ │
│  │              Detected via:                               │ │
│  │              • Brand preferences                         │ │
│  │              • Statement importance                      │ │
│  │              • Prestige keywords                         │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  FEATURE PRIORITY                                        │ │
│  │  ════════════════                                        │ │
│  │  Safety > Luxury > Tech > Eco                           │ │
│  │                                                          │ │
│  │  Detected via:                                          │ │
│  │  • Question patterns                                    │ │
│  │  • Feature inquiries                                    │ │
│  │  • Use case descriptions                                │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  LIFESTYLE & USAGE                                       │ │
│  │  ═════════════════                                       │ │
│  │  City │ Family │ Business │ Adventure                   │ │
│  │                                                          │ │
│  │  Detected via:                                          │ │
│  │  • Trip description                                     │ │
│  │  • Passenger count                                      │ │
│  │  • Duration mentions                                    │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  UPSELLING STRATEGY                                            │
│  ═══════════════════                                           │
│                                                                 │
│  High WTP (€786-€1,479 premium)                               │
│  ↓                                                              │
│  Premium Vehicles + Top Protection + All Add-ons              │
│                                                                 │
│  Medium WTP                                                     │
│  ↓                                                              │
│  Mid-Range Vehicles + Standard Protection + Select Add-ons    │
│                                                                 │
│  Low WTP                                                        │
│  ↓                                                              │
│  Economy Vehicles + Basic/No Protection + Minimal Add-ons     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## 🛠️ Technology Integration

```
┌──────────────────────────────────────────────────────────────┐
│                    TECH STACK LAYERS                         │
└──────────────────────────────────────────────────────────────┘

Layer 1: Infrastructure
━━━━━━━━━━━━━━━━━━━━━━━━
├─ Python 3.9+ Virtual Environment
├─ Flask 3.0.0 Web Framework
├─ Gunicorn 21.2.0 WSGI Server
└─ Environment Variable Management

Layer 2: Backend Services
━━━━━━━━━━━━━━━━━━━━━━━━
├─ Flask Routes (14 endpoints)
├─ Session Management
├─ CORS Middleware
└─ Error Handling

Layer 3: AI Integration
━━━━━━━━━━━━━━━━━━━━━━━━
├─ Google Generative AI SDK
├─ Gemini 2.0 Flash Model
├─ Function Calling (4 tools)
└─ Conversation History Management

Layer 4: API Integrations
━━━━━━━━━━━━━━━━━━━━━━━━
├─ SIXT HackaTUM API (requests)
├─ GNews API (requests)
└─ Error Handling & Retries

Layer 5: Frontend
━━━━━━━━━━━━━━━━━━━━━━━━
├─ HTML5 Semantic Markup
├─ CSS3 with Variables & Animations
├─ Vanilla JavaScript (ES6+)
└─ Fetch API for HTTP Requests

Layer 6: UI/UX
━━━━━━━━━━━━━━━━━━━━━━━━
├─ Responsive Design (Mobile-First)
├─ Interactive Chat Widget
├─ 5-Step Wizard Interface
└─ Real-Time Updates
```

## 📦 Deliverables

✅ **Source Code**: 1,676+ lines across 8 files
✅ **Documentation**: 5 comprehensive markdown files
✅ **Setup Scripts**: Quick start and demo scripts
✅ **Configuration**: Environment templates and examples
✅ **Testing**: Demo script with multiple scenarios

---

**Total Project Size**: ~1,676 lines of code + extensive documentation
**Development Time**: Built for HackaTUM 2025
**Status**: ✅ Production Ready (with API keys)
