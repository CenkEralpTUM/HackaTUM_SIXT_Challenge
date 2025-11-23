#!/usr/bin/env python3
"""
Quick test to verify the autofill feature works correctly
"""

import json
from datetime import datetime, timedelta

def test_date_parsing():
    """Test various date parsing scenarios"""
    
    print("Testing date parsing scenarios that the frontend should handle:\n")
    
    # Test cases
    test_cases = [
        "tomorrow",
        "today", 
        "next Monday",
        "next Friday",
        "2024-11-25",
        "next Wednesday"
    ]
    
    now = datetime.now()
    
    for test_case in test_cases:
        print(f"Input: '{test_case}'")
        
        # Simulate what JavaScript parseDateString would do
        if test_case == "today":
            result = now.strftime("%Y-%m-%dT%H:%M")
        elif test_case == "tomorrow":
            tomorrow = now + timedelta(days=1)
            result = tomorrow.strftime("%Y-%m-%dT%H:%M")
        elif "next" in test_case.lower() or any(day in test_case.lower() for day in ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]):
            # Get next occurrence of that day
            days = ["sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday"]
            for i, day in enumerate(days):
                if day in test_case.lower():
                    current_day = now.weekday() + 1  # Convert to Sunday=0 format
                    if current_day == 7:
                        current_day = 0
                    distance = (i - current_day) % 7
                    if distance == 0:
                        distance = 7
                    next_day = now + timedelta(days=distance)
                    result = next_day.strftime("%Y-%m-%dT%H:%M")
                    break
        else:
            try:
                parsed = datetime.fromisoformat(test_case)
                result = parsed.strftime("%Y-%m-%dT%H:%M")
            except:
                result = "Could not parse"
        
        print(f"  → {result}\n")

def test_extraction_response():
    """Test the expected API response format"""
    
    print("\nTesting API response format:\n")
    
    sample_response = {
        "success": True,
        "message": "Perfect! I've filled in your details. When would you like to return the car?",
        "extracted_details": {
            "pickup_location": "Munich",
            "dropoff_location": "Berlin",
            "pickup_date": "tomorrow",
            "dropoff_date": ""
        }
    }
    
    print("Sample API Response:")
    print(json.dumps(sample_response, indent=2))
    
    print("\nWhat should happen:")
    print("✓ Pickup location field: 'Munich' (autofilled)")
    print("✓ Dropoff location field: 'Berlin' (autofilled)")
    print("✓ Pickup date field: tomorrow's date (autofilled)")
    print("✓ Dropoff date field: empty (bot asks for it)")
    print("✓ All autofilled fields briefly highlight in yellow")

if __name__ == "__main__":
    print("=" * 60)
    print("AUTOFILL FEATURE TEST")
    print("=" * 60)
    print()
    
    test_date_parsing()
    test_extraction_response()
    
    print("\n" + "=" * 60)
    print("To test in the app:")
    print("1. Run: python app.py")
    print("2. Open: http://localhost:5000")
    print("3. Type in chat: 'I need a car from Munich to Berlin tomorrow'")
    print("4. Watch the form fields auto-populate!")
    print("=" * 60)
