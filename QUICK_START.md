# 🚀 Quick Start Guide - Autofill Feature

## What's New?

Chat with the AI assistant about your trip, and the booking form will automatically fill in as you talk!

---

## How to Use

### 1. Start the App
```bash
cd /Users/cenk.eralp/Desktop/HackaTUM_SIXT_V02
python3 app.py
```

### 2. Open in Browser
```
http://localhost:5000
```

### 3. Just Chat Naturally!

Instead of filling the form, just tell the chatbot:

**"I need a car from London to Paris, tomorrow until Friday"**

✨ Watch the form fields magically fill themselves!

---

## Example Conversations

### ✅ Example 1: All Details at Once
**You:** "I need a rental from NYC to Boston, picking up tomorrow at 9am and returning Sunday"

**Result:**
- Pickup: NYC ✅
- Dropoff: Boston ✅  
- Pickup Date: Tomorrow 9am ✅
- Dropoff Date: Sunday ✅

**Bot:** "Perfect! Ready to choose your vehicle?"

---

### ✅ Example 2: Step by Step
**You:** "I'm planning a trip to Barcelona"

**Bot:** "That sounds great! When are you planning to go?"

**You:** "Next Monday"

**Bot:** "Perfect! Where will you be picking up the car?"

**You:** "Madrid"

**Bot:** "Great! And when will you be returning?"

**You:** "Next Friday"

**Result:** All fields filled! ✅

---

## What You Can Say

### Locations
- "from Munich to Berlin"
- "in Paris" (same location rental)
- "pick up in London, drop off in Edinburgh"
- "NYC to Boston"

### Dates
- "tomorrow"
- "today"
- "next Monday" 
- "this Friday"
- "November 25th"
- "from Monday to Friday"

---

## Visual Feedback

When fields autofill, they briefly **highlight in yellow** so you can see what changed!

---

## Missing Information?

No problem! The bot will ask you:

- "Where will you be picking up the car?"
- "Where will you be dropping it off?"
- "When would you like to pick up?"
- "When will you be returning?"

---

## Tips

💡 **Just talk naturally** - no special format needed
💡 **Any order works** - mention details however you want
💡 **The bot remembers** - it won't ask for info you already gave
💡 **See the form** - watch it fill as you chat!

---

## Try It Now!

Copy and paste this into the chat:

```
I need a car from San Francisco to Los Angeles, 
picking up this Friday and returning next Monday
```

Then watch the magic happen! ✨

---

## Questions?

Check these docs:
- **AUTOFILL_FEATURE.md** - Complete feature guide
- **CLARIFYING_QUESTIONS.md** - How bot asks questions
- **IMPLEMENTATION_SUMMARY.md** - Technical details

---

**Happy renting! 🚗💨**
