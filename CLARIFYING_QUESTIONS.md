# Clarifying Questions - Implementation Guide

## How It Works

When a user provides incomplete booking information, the AI chatbot will automatically ask clarifying questions to gather the missing details.

## Scenario Examples

### Scenario 1: Location Only
**User:** "I'm going to Berlin"

**AI Extracts:**
- dropoff_location: "Berlin"
- pickup_location: ❌ Missing
- pickup_date: ❌ Missing
- dropoff_date: ❌ Missing

**Bot Asks:** "That sounds great! Where will you be picking up the car?"

**User:** "Munich"

**AI Extracts:**
- pickup_location: "Munich"

**Bot Asks:** "Perfect! When would you like to pick up the car?"

---

### Scenario 2: Route but No Dates
**User:** "I need a car from Paris to Lyon"

**AI Extracts:**
- pickup_location: "Paris"
- dropoff_location: "Lyon"
- pickup_date: ❌ Missing
- dropoff_date: ❌ Missing

**Bot Asks:** "Great choice! When would you like to pick up the car?"

**User:** "Tomorrow"

**AI Extracts:**
- pickup_date: "tomorrow"

**Bot Asks:** "Excellent! And when will you be returning?"

---

### Scenario 3: Dates but No Locations
**User:** "I need a car from tomorrow until next Friday"

**AI Extracts:**
- pickup_date: "tomorrow"
- dropoff_date: "next Friday"
- pickup_location: ❌ Missing
- dropoff_location: ❌ Missing

**Bot Asks:** "Perfect timing! Where will you be picking up the car?"

**User:** "Amsterdam"

**AI Extracts:**
- pickup_location: "Amsterdam"

**Bot Asks:** "And where will you be dropping it off?"

---

### Scenario 4: Only One Location (Same Location Rental)
**User:** "I need a car in Rome next Monday"

**AI Extracts:**
- pickup_location: "Rome"
- dropoff_location: "" (can assume same as pickup)
- pickup_date: "next Monday"
- dropoff_date: ❌ Missing

**Bot Suggests:** "Great! I've set pickup in Rome for next Monday. Will you be returning it to Rome as well?"

**User:** "Yes"

**AI Extracts:**
- dropoff_location: "Rome"

**Bot Asks:** "Perfect! When will you be returning the car?"

---

## Missing Information Decision Tree

```
User provides some information
        ↓
AI extracts available details
        ↓
Missing pickup_location? → Ask: "Where will you pick up the car?"
        ↓
Missing dropoff_location? → Ask: "Where will you drop off the car?"
        ↓
Missing pickup_date? → Ask: "When would you like to pick up?"
        ↓
Missing dropoff_date? → Ask: "When will you return the car?"
        ↓
All details present? → Say: "Perfect! Ready to start your journey!"
```

## Important AI Behaviors

### 1. Ask ONE Question at a Time
❌ Bad: "Where are you picking up, dropping off, and when?"
✅ Good: "Where will you be picking up the car?"

### 2. Natural Language
❌ Bad: "Please provide pickup location"
✅ Good: "Where will you be starting your journey?"

### 3. Conversational Flow
❌ Bad: "Data missing. Provide pickup date."
✅ Good: "That sounds great! When would you like to pick up the car?"

### 4. Acknowledge Previous Input
❌ Bad: Just asking next question
✅ Good: "Perfect, Munich to Berlin! When would you like to travel?"

## Technical Implementation

The AI model (Gemini 2.0) is instructed to:

1. **Detect mentions** of locations and dates in user messages
2. **Call the tool** `extract_booking_details` with available information
3. **Check what's missing** from: pickup_location, dropoff_location, pickup_date, dropoff_date
4. **Ask naturally** for ONE piece of missing information
5. **Wait for response** before asking for the next piece

## Frontend Behavior

When the bot extracts details:

1. **Autofill** corresponding form fields
2. **Highlight** fields in yellow for 2 seconds
3. **Update** global variables (pickupLocation, dropoffLocation, etc.)
4. **Enable** "Start Your Journey" button when all fields are filled

## Complete Flow Example

```
User: "Hey, I'm planning a trip"
Bot: "Exciting! Where are you planning to go?"

User: "From London to Edinburgh"
Bot: "Lovely! When would you like to pick up the car?"
[Form shows: Pickup: London, Dropoff: Edinburgh]

User: "This Friday"
Bot: "Perfect! And when will you be returning?"
[Form shows: Pickup: London, Dropoff: Edinburgh, Pickup Date: This Friday]

User: "Sunday evening"
Bot: "Excellent! You're all set. Ready to choose your vehicle?"
[Form shows: All fields filled, button becomes active]
```

## Key Benefits

✅ **Natural conversation** - feels like talking to a human agent
✅ **No pressure** - user can provide info at their own pace
✅ **Forgiving** - handles any order of information
✅ **Visual feedback** - form updates as you chat
✅ **Complete** - ensures all required info is gathered
