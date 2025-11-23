# 🚀 Quick Start Guide - SIXT AI Sales Assistant

## Step 1: Get Your API Keys

### Gemini API Key (Required)
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Get API Key"
3. Create a new API key or use an existing one
4. Copy the key

### GNews API Key (Optional but Recommended)
1. Go to [GNews.io](https://gnews.io/)
2. Sign up for a free account
3. Get your API key from the dashboard
4. Copy the key

## Step 2: Configure Environment

1. Open the `.env` file in the project root
2. Replace the placeholder values:

```env
GEMINI_API_KEY=YOUR_ACTUAL_GEMINI_KEY_HERE
GNEWS_API_KEY=YOUR_ACTUAL_GNEWS_KEY_HERE
```

## Step 3: Run the Application

### Option A: Using the run script (Recommended)
```bash
./run.sh
```

### Option B: Manual start
```bash
source venv/bin/activate
python app.py
```

## Step 4: Access the Application

Open your browser and navigate to:
```
http://localhost:5000
```

## 🎯 How to Use

### 1. Start Your Journey
- Enter your destination city (e.g., "Munich", "Berlin", "Hamburg")
- Click "Start Your Journey"
- A booking will be created automatically

### 2. Chat with AI Assistant
- The chat widget appears in the bottom right
- Ask questions like:
  - "I need a car for a family trip"
  - "What's the safest vehicle option?"
  - "I want something that makes a statement"
  - "Tell me about protection packages"

### 3. Select Your Vehicle
- Browse available vehicles
- Click on a vehicle card to select it
- AI assistant provides personalized recommendations

### 4. Choose Protection
- View protection packages
- Select based on your needs
- AI explains benefits without being pushy

### 5. Add Extras
- Add child seats, additional drivers, toll service
- Click on add-ons to select/deselect
- Complete your booking

### 6. Confirmation
- Review your booking summary
- Booking ID is displayed
- Ready to go!

## 💡 AI Assistant Features

### Conversational Intelligence
The AI learns about you through natural questions:
- **Never** asks for your budget directly
- Infers spending willingness from preferences
- Builds rapport with destination knowledge

### Smart Recommendations
Based on research about customer preferences:
- **Status seekers**: Premium brands, luxury features
- **Safety-first**: Advanced driver assistance systems
- **Eco-conscious**: Electric and hybrid options
- **Value hunters**: Best deals and discounts

### Context-Aware
- Knows your destination
- Fetches local news and events
- Suggests vehicles based on trip type
- Understands your previous answers

## 🧪 Testing the Chatbot

Try these conversation starters:

### Status-Conscious Customer
```
"I'm traveling to Monaco for a business meeting. 
I want to make a good impression."
```

### Family Traveler
```
"We're taking the kids to Disneyland Paris. 
Safety and space are important."
```

### Budget-Conscious
```
"I need reliable transportation for a week. 
What's your best value option?"
```

### Luxury Seeker
```
"Looking for the ultimate driving experience. 
What's your most exciting vehicle?"
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9
```

### Import Errors
```bash
# Reinstall dependencies
source venv/bin/activate
pip install -r requirements.txt
```

### API Key Errors
- Check `.env` file has correct keys
- Ensure no extra spaces or quotes
- Verify keys are active on respective platforms

### Chat Not Responding
- Check Gemini API key is valid
- Check browser console for errors (F12)
- Verify internet connection

## 📊 Understanding the Flow

```
User Input (Destination)
    ↓
Create Booking (API)
    ↓
AI Assistant Starts Conversation
    ↓
Fetch Available Vehicles
    ↓
User Selects Vehicle (with AI guidance)
    ↓
Fetch Protection Packages
    ↓
User Selects Protection (with AI upselling)
    ↓
Fetch Add-ons
    ↓
User Selects Add-ons (optional)
    ↓
Complete Booking
    ↓
Confirmation & Summary
```

## 🎨 Customization

### Changing Colors
Edit `static/css/style.css`:
```css
:root {
    --primary-color: #FF5F00;  /* SIXT Orange */
    --primary-dark: #E55500;
}
```

### Modifying Chatbot Personality
Edit `services/chatbot.py`:
- Update `system_instruction` variable
- Adjust conversation prompts
- Add new tools/functions

### Adding New API Endpoints
1. Add route in `app.py`
2. Add service method in `services/sixt_api.py`
3. Update frontend in `static/js/app.js`

## 🔒 Security Notes

- Never commit `.env` file to git
- Use strong `FLASK_SECRET_KEY` in production
- Keep API keys private
- Enable HTTPS in production

## 📈 Performance Tips

- Use production WSGI server (gunicorn included)
- Enable caching for API responses
- Optimize images and assets
- Consider CDN for static files

## 🆘 Need Help?

Common issues and solutions:
1. **No vehicles showing**: Check SIXT API is accessible
2. **Chat not working**: Verify Gemini API key
3. **News not loading**: GNews API key or rate limit
4. **Slow responses**: Check internet speed

## 🎓 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Gemini API Guide](https://ai.google.dev/docs)
- [GNews API Docs](https://gnews.io/docs/v4)

---

Enjoy building with SIXT! 🚗✨
