# 🔧 Troubleshooting Guide

## Common Issues and Solutions

### 1. Application Won't Start

#### Error: "Port 5000 is already in use"

**Solution A**: Kill the process using port 5000
```bash
# Find and kill the process
lsof -ti:5000 | xargs kill -9

# Then restart the app
./run.sh
```

**Solution B**: Change the port
```python
# In app.py, change the last line to:
app.run(debug=True, host='0.0.0.0', port=5001)

# Access at: http://localhost:5001
```

---

#### Error: "ModuleNotFoundError: No module named 'flask'"

**Problem**: Virtual environment not activated or packages not installed

**Solution**:
```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
pip list | grep flask
```

---

### 2. Chatbot Issues

#### Error: "API key not configured"

**Problem**: Gemini API key missing or incorrect

**Solution**:
```bash
# 1. Get API key from https://makersuite.google.com/app/apikey

# 2. Edit .env file
nano .env

# 3. Add your key (no quotes needed)
GEMINI_API_KEY=AIzaSyD...your_actual_key_here

# 4. Restart the app
```

---

#### Error: "Chat not responding" or "Timeout"

**Possible Causes**:
1. Invalid API key
2. Rate limit exceeded
3. Network issues
4. API service down

**Solutions**:

**Check API Key**:
```bash
# Test if key is loaded
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('GEMINI_API_KEY'))"
```

**Check Network**:
```bash
# Test connection to Gemini API
curl https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash-exp
```

**Check Rate Limits**:
- Free tier: 60 requests/minute
- Wait 60 seconds and try again
- Consider upgrading for production

---

#### Chatbot gives generic responses

**Problem**: Conversation context not maintained

**Solution**:
Check `conversation_history` in browser console:
```javascript
// In browser console (F12)
console.log(conversationHistory);

// Should show array of messages
// If empty, check app.js for history management
```

---

### 3. Booking Flow Issues

#### Vehicles not loading

**Problem**: SIXT API connection issue or invalid booking ID

**Check Console**:
```javascript
// Open browser console (F12)
// Look for errors in Network tab
```

**Test API Directly**:
```bash
# Test SIXT API
curl https://hackatum25.sixt.io/api/booking

# Should return a booking ID
```

**Solution**:
```javascript
// Check currentBookingId in browser console
console.log(currentBookingId);

// If null, create booking wasn't successful
// Check network tab for error details
```

---

#### Vehicle selection not working

**Problem**: JavaScript error or click handler not attached

**Solution**:
1. Open browser console (F12)
2. Look for JavaScript errors
3. Check if `selectVehicle` function is defined:
```javascript
console.log(typeof selectVehicle);
// Should print: "function"
```

4. Hard refresh the page: `Cmd+Shift+R` (Mac) or `Ctrl+Shift+R` (Windows)

---

### 4. Display Issues

#### Chat widget not visible

**Problem**: CSS not loaded or z-index issue

**Solution**:
```javascript
// In browser console
document.getElementById('chatWidget').style.display = 'flex';
document.getElementById('chatWidget').style.zIndex = '1000';
```

If that works, clear browser cache and hard refresh.

---

#### Layout broken / Missing styles

**Problem**: CSS file not found

**Check**:
```bash
# Verify CSS file exists
ls static/css/style.css

# Check file permissions
ls -l static/css/style.css
```

**Solution**:
1. Hard refresh: `Cmd+Shift+R` / `Ctrl+Shift+R`
2. Check browser console for 404 errors
3. Clear browser cache

---

### 5. News Integration Issues

#### News not loading

**Problem**: GNews API key missing or rate limit

**Check API Key**:
```bash
# Verify GNews API key in .env
cat .env | grep GNEWS_API_KEY
```

**Test API**:
```bash
# Replace with your key
curl "https://gnews.io/api/v4/search?q=Munich&lang=en&apikey=YOUR_KEY"
```

**Rate Limits**:
- Free tier: 100 requests/day
- Track usage at https://gnews.io/dashboard

**Solution if rate limited**:
```python
# In services/chatbot.py, the chatbot handles missing news gracefully
# News is optional - chatbot will work without it
```

---

### 6. Environment Issues

#### .env file not found

**Solution**:
```bash
# Copy from example
cp .env.example .env

# Edit with your keys
nano .env
```

---

#### Changes to .env not taking effect

**Problem**: App needs restart to reload environment

**Solution**:
```bash
# Stop the app (Ctrl+C)
# Restart
./run.sh
```

---

### 7. Python Issues

#### ImportError or Import warnings

**Problem**: Package version mismatch

**Solution**:
```bash
# Upgrade pip
pip install --upgrade pip

# Reinstall all packages
pip install -r requirements.txt --force-reinstall

# Or install individually
pip install flask==3.0.0
pip install google-generativeai==0.3.2
```

---

#### SSL Certificate Error

**Problem**: Network security settings

**Solution**:
```bash
# macOS: Install certificates
/Applications/Python\ 3.x/Install\ Certificates.command

# Or upgrade certifi
pip install --upgrade certifi
```

---

### 8. Debugging Tips

#### Enable Detailed Logging

Add to `app.py`:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

#### Check Flask Logs

Watch the terminal where Flask is running for errors.

#### Browser DevTools

**Console Tab**: JavaScript errors
**Network Tab**: API calls and responses
**Application Tab**: Session storage

**Useful commands**:
```javascript
// Check state
console.log({
  currentBookingId,
  selectedVehicle,
  selectedProtection,
  destination,
  conversationHistory
});

// Test API
fetch('/api/booking/create', {method: 'POST'})
  .then(r => r.json())
  .then(console.log);
```

---

### 9. Performance Issues

#### Slow API Responses

**Possible Causes**:
1. Network latency
2. SIXT API server load
3. Gemini API processing time

**Solutions**:
- Add loading indicators (already implemented)
- Increase timeout values
- Cache responses (for development)

---

#### Memory Issues

**Problem**: Long conversations consuming memory

**Solution**:
Limit conversation history:
```javascript
// In app.js
if (conversationHistory.length > 20) {
  conversationHistory = conversationHistory.slice(-20);
}
```

---

### 10. Production Deployment

#### Running with Gunicorn

```bash
# Activate venv
source venv/bin/activate

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# With more workers
gunicorn -w 8 -b 0.0.0.0:5000 --timeout 120 app:app
```

---

#### Environment Variables in Production

**Never commit .env to git!**

Set environment variables on your server:
```bash
export GEMINI_API_KEY="your-key"
export GNEWS_API_KEY="your-key"
export FLASK_SECRET_KEY="strong-random-key"
```

---

### 11. API Response Errors

#### "Failed to fetch vehicles"

**Check**:
1. Booking ID is valid
2. SIXT API is accessible
3. Network connection

**Debug**:
```python
# In services/sixt_api.py, add logging
def get_vehicles(self, booking_id: str) -> Dict:
    url = f"{self.base_url}/api/booking/{booking_id}/vehicles"
    print(f"Fetching: {url}")  # Debug line
    response = requests.get(url, headers=self.headers)
    print(f"Status: {response.status_code}")  # Debug line
    response.raise_for_status()
    return response.json()
```

---

### 12. Still Having Issues?

#### Diagnostic Script

Create `diagnose.py`:
```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()

print("=== Environment Check ===")
print(f"GEMINI_API_KEY: {'Set' if os.getenv('GEMINI_API_KEY') else 'Missing'}")
print(f"GNEWS_API_KEY: {'Set' if os.getenv('GNEWS_API_KEY') else 'Missing'}")

print("\n=== API Connectivity ===")
try:
    r = requests.get("https://hackatum25.sixt.io/api/booking", timeout=5)
    print(f"SIXT API: ✅ {r.status_code}")
except Exception as e:
    print(f"SIXT API: ❌ {e}")

print("\n=== Python Packages ===")
try:
    import flask
    print(f"Flask: ✅ {flask.__version__}")
except:
    print("Flask: ❌")

try:
    import google.generativeai as genai
    print("Google AI: ✅")
except:
    print("Google AI: ❌")
```

Run it:
```bash
python diagnose.py
```

---

### 13. Getting Help

If you're still stuck:

1. **Check the logs**: Look at Flask output in terminal
2. **Browser console**: Check for JavaScript errors
3. **Test APIs individually**: Use curl or Postman
4. **Verify .env**: Double-check API keys
5. **Fresh start**: Delete venv, recreate, reinstall

```bash
# Nuclear option: Fresh start
rm -rf venv __pycache__ services/__pycache__
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
./run.sh
```

---

### 14. Known Limitations

✅ **Working**: All core features functional
⚠️ **Limitation**: In-memory sessions (resets on restart)
⚠️ **Limitation**: No persistent database
⚠️ **Limitation**: Single-user (no authentication)
⚠️ **Limitation**: Rate limits on free API tiers

These are **expected** for a hackathon/demo project!

---

## Quick Reference

```bash
# Start app
./run.sh

# Check if running
curl http://localhost:5000

# View logs
# (Check terminal where app is running)

# Test chat
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello"}'

# Kill port 5000
lsof -ti:5000 | xargs kill -9
```

---

**Pro Tip**: Most issues are solved by:
1. Checking API keys in .env
2. Restarting the app
3. Hard refreshing the browser
4. Checking browser console for errors

Good luck! 🚀
