# SIXT Car Rental - Full Stack Application with AI Sales Assistant

A modern full-stack Flask application for SIXT car rentals featuring an AI-powered sales assistant chatbot using Google's Gemini 2.0 Flash model.

## 🌟 Features

### AI Sales Assistant
- **Conversational Profiling**: Learns about customers without intrusive direct questions
- **Status-Based Recommendations**: Identifies prestige-seeking customers (€786-€1,479 premium WTP)
- **Destination Intelligence**: Fetches real-time news about travel destinations
- **Feature-First Selling**: Emphasizes value over price
- **Multi-Tool Access**: 
  - Vehicle data retrieval
  - Protection package information
  - Add-on options
  - GNews API for destination insights

### Booking Flow
1. **Destination Entry**: Personalized journey start
2. **Vehicle Selection**: AI-assisted vehicle recommendations
3. **Protection Packages**: Tiered protection with conversational upselling
4. **Add-ons**: Child seats, toll services, additional drivers
5. **Confirmation**: Booking completion

### Technical Stack
- **Backend**: Flask (Python 3.9+)
- **AI Model**: Google Gemini 2.0 Flash Experimental
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **APIs**: 
  - SIXT HackaTUM API
  - GNews API
  - Google Generative AI

## 🚀 Setup Instructions

### Prerequisites
- Python 3.9 or higher
- pip package manager
- API Keys:
  - Google Gemini API key
  - GNews API key (optional but recommended)

### Installation

1. **Clone or navigate to the project directory**
```bash
cd /Users/cenk.eralp/Desktop/HackaTUM_SIXT_V02
```

2. **Activate virtual environment**
```bash
source venv/bin/activate
```

3. **Install dependencies** (already done)
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
```
GEMINI_API_KEY=your_actual_gemini_api_key
GNEWS_API_KEY=your_actual_gnews_api_key
FLASK_SECRET_KEY=your-random-secret-key
```

### Running the Application

1. **Start the Flask server**
```bash
python app.py
```

2. **Access the application**
Open your browser and navigate to:
```
http://localhost:5000
```

## 📋 API Endpoints

### Booking Management
- `POST /api/booking/create` - Create new booking
- `GET /api/booking/<booking_id>` - Get booking details
- `GET /api/booking/<booking_id>/vehicles` - Get available vehicles
- `GET /api/booking/<booking_id>/protections` - Get protection packages
- `GET /api/booking/<booking_id>/addons` - Get add-ons
- `POST /api/booking/<booking_id>/vehicles/<vehicle_id>` - Assign vehicle
- `POST /api/booking/<booking_id>/protections/<package_id>` - Assign protection
- `POST /api/booking/<booking_id>/complete` - Complete booking

### Chat
- `POST /api/chat` - Send message to AI assistant

### Vehicle Control (Campus Car)
- `POST /api/car/lock` - Lock the car
- `POST /api/car/unlock` - Unlock the car
- `POST /api/car/blink` - Make car blink

## 🤖 Chatbot Behavior

The AI sales assistant follows research-backed principles:

### Customer Profiling
The chatbot assesses customers across multiple dimensions:
- **Status Sensitivity**: Prestige, exclusivity, social signaling
- **Feature Priority**: Safety > Luxury > Technology > Eco-friendly
- **Lifestyle**: City driving, long trips, family needs
- **Brand Affinity**: Premium brands vs. practical choices

### Conversation Strategy
1. Never asks directly about budget
2. Uses lifestyle questions to infer willingness to pay
3. Leverages destination news for rapport building
4. Frames upsells around features and value
5. Adapts tone based on customer profile

### Example Questions
- "What excites you most about your trip to [destination]?"
- "Do you prefer a car that makes a statement, or something understated?"
- "Which matters more: cutting-edge safety tech, luxurious comfort, or bold style?"

## 🏗️ Project Structure

```
HackaTUM_SIXT_V02/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── services/
│   ├── __init__.py
│   ├── sixt_api.py           # SIXT API integration
│   └── chatbot.py            # Gemini AI chatbot service
├── templates/
│   └── index.html            # Main application page
└── static/
    ├── css/
    │   └── style.css         # Application styles
    └── js/
        └── app.js            # Frontend JavaScript
```

## 🔬 Research Foundation

Based on academic research about Willingness to Pay (WTP):
- Mean WTP for status: €786-€1,479
- Safety features highly valued (collision avoidance, surround monitoring)
- Status-conscious customers respond to prestige messaging
- Psychological factors: trust, ease of use, reliability

## 🎨 UI Features

- **Responsive Design**: Works on desktop and mobile
- **Step-by-Step Wizard**: Clear booking progression
- **Interactive Chat Widget**: Minimizable AI assistant
- **Real-time Updates**: Dynamic content loading
- **Visual Feedback**: Hover effects, selection states
- **Modern Aesthetics**: Clean, professional SIXT branding

## 🛠️ Development

### Adding New Features
1. Backend routes go in `app.py`
2. API integrations in `services/sixt_api.py`
3. Chatbot logic in `services/chatbot.py`
4. Frontend in `static/js/app.js`

### Chatbot Tools
To add new tools for the chatbot, define functions in `services/chatbot.py` and add to the model's tools array.

## 📝 License

This project was created for HackaTUM 2025.

## 🤝 Contributing

This is a hackathon project. Feel free to fork and modify!

## ⚠️ Notes

- The SIXT API endpoint is: `https://hackatum25.sixt.io`
- GNews API has rate limits on free tier
- Gemini API key required for chatbot functionality
- Session management uses Flask sessions (in-memory by default)

## 🎯 Next Steps

Potential enhancements:
- [ ] Database integration for persistent bookings
- [ ] User authentication
- [ ] Payment processing
- [ ] Email confirmations
- [ ] Advanced chatbot memory
- [ ] A/B testing for upsell strategies
- [ ] Analytics dashboard

---

Built with ❤️ for HackaTUM 2025
