# Autofill Feature Test Guide

## Implementation Summary

The chatbot now automatically extracts booking details (pickup/dropoff locations and dates) from user messages and autofills the form fields.

## Changes Made

### 1. Backend (`services/chatbot.py`)
- Added `extract_booking_details` tool declaration for Gemini to detect locations and dates
- Updated system instructions to guide the AI to extract booking information
- Modified the chat response to include `extracted_details` in the return value

### 2. Frontend (`static/js/app.js`)
- Added `autofillBookingDetails()` function to populate form fields
- Added `parseDateString()` to handle various date formats (today, tomorrow, specific dates, day names)
- Added `highlightField()` to visually indicate autofilled fields with a yellow highlight
- Updated welcome message to encourage users to share trip details in chat

## Test Scenarios

### Scenario 1: Complete Information in One Message
**User says:** "I need a car from Munich to Berlin, picking up tomorrow at 10am and returning next Friday"
**Expected:** 
- Pickup location: "Munich"
- Dropoff location: "Berlin"  
- Pickup date: Tomorrow's date with 10:00 time
- Dropoff date: Next Friday's date
- All fields highlighted in yellow briefly

### Scenario 2: Partial Information
**User says:** "I'm going from Paris to Lyon"
**Expected:**
- Pickup location: "Paris"
- Dropoff location: "Lyon"
- Bot asks: "When would you like to pick up the car?"

### Scenario 3: Only Dates Mentioned
**User says:** "I need a car from Monday to Wednesday"
**Expected:**
- Pickup date: Next Monday
- Dropoff date: Next Wednesday
- Bot asks: "Where will you be picking up the car?"

### Scenario 4: Progressive Conversation
**User says:** "I'm traveling to Amsterdam"
**Bot asks:** "That sounds great! When are you planning to travel?"
**User says:** "Tomorrow"
**Expected:**
- Dropoff location: "Amsterdam"
- Pickup date: Tomorrow
- Bot asks: "Where will you be picking up the car?" and "When will you return?"

## How to Test

1. Start the Flask app: `python app.py`
2. Open browser to `http://localhost:5000`
3. Type messages in the chat without filling the form
4. Watch as the form fields auto-populate based on what you tell the chatbot
5. Fields that get autofilled will briefly highlight in yellow
6. The bot will ask clarifying questions for any missing information

## Features

✅ Extracts pickup and dropoff locations from natural language
✅ Parses various date formats (ISO dates, "tomorrow", "next Monday", etc.)
✅ Autofills form fields only if they're empty
✅ Visual highlight shows which fields were autofilled
✅ Bot asks clarifying questions for missing information
✅ Works conversationally - users can provide info in any order
