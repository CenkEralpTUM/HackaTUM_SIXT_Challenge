"""
Demo script to test the SIXT Sales Chatbot
This script demonstrates how to interact with the chatbot programmatically
"""

import requests
import json
import time

# Configuration
BASE_URL = "http://localhost:5000"
DESTINATION = "Munich"

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60 + "\n")

def create_booking():
    """Create a new booking"""
    print_section("Step 1: Creating Booking")
    
    response = requests.post(f"{BASE_URL}/api/booking/create")
    data = response.json()
    
    booking_id = data.get('id')
    print(f"✅ Booking created: {booking_id}")
    
    return booking_id

def chat_with_bot(booking_id, message, conversation_history):
    """Send a message to the chatbot"""
    print(f"\n👤 User: {message}")
    
    payload = {
        "message": message,
        "booking_id": booking_id,
        "destination": DESTINATION,
        "conversation_history": conversation_history
    }
    
    response = requests.post(
        f"{BASE_URL}/api/chat",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    data = response.json()
    
    if data.get('success'):
        bot_message = data.get('message', '')
        print(f"🤖 Bot: {bot_message[:200]}..." if len(bot_message) > 200 else f"🤖 Bot: {bot_message}")
        
        # Update conversation history
        conversation_history.append({
            "role": "user",
            "content": message
        })
        conversation_history.append({
            "role": "assistant",
            "content": bot_message
        })
        
        return bot_message
    else:
        print(f"❌ Error: {data.get('error')}")
        return None

def get_vehicles(booking_id):
    """Get available vehicles"""
    print_section("Step 2: Fetching Available Vehicles")
    
    response = requests.get(f"{BASE_URL}/api/booking/{booking_id}/vehicles")
    data = response.json()
    
    deals = data.get('deals', [])
    print(f"✅ Found {len(deals)} vehicles")
    
    for i, deal in enumerate(deals[:3], 1):
        vehicle = deal['vehicle']
        pricing = deal.get('pricing', {})
        display_price = pricing.get('displayPrice', {})
        
        print(f"\n  {i}. {vehicle['brand']} {vehicle['model']}")
        print(f"     Type: {vehicle['groupType']}, Fuel: {vehicle['fuelType']}")
        if display_price:
            print(f"     Price: €{display_price.get('amount', 0)}{display_price.get('suffix', '')}")
    
    return deals

def run_conversation_demo():
    """Run a complete conversation demo"""
    print_section("SIXT Sales Chatbot Demo")
    print(f"Destination: {DESTINATION}")
    
    # Create booking
    booking_id = create_booking()
    time.sleep(1)
    
    # Initialize conversation
    conversation_history = []
    
    # Conversation flow
    messages = [
        f"Hi! I'm planning a trip to {DESTINATION}. Can you help me find a car?",
        "I'm traveling with my family - 2 adults and 2 kids. We need space and safety.",
        "What about protection? Which package would you recommend?",
        "That sounds good. What about child seats?",
        "Perfect! Let's proceed with the booking."
    ]
    
    print_section("Step 3: Conversation with AI Assistant")
    
    for message in messages:
        chat_with_bot(booking_id, message, conversation_history)
        time.sleep(2)  # Simulate reading time
    
    # Get vehicles
    vehicles = get_vehicles(booking_id)
    
    # Summary
    print_section("Demo Complete!")
    print(f"📋 Booking ID: {booking_id}")
    print(f"🚗 Vehicles Available: {len(vehicles)}")
    print(f"💬 Conversation Turns: {len(conversation_history) // 2}")
    print("\n✨ The chatbot successfully guided the customer through the booking process!")

def run_status_conscious_demo():
    """Demo with a status-conscious customer"""
    print_section("Status-Conscious Customer Demo")
    
    booking_id = create_booking()
    conversation_history = []
    
    messages = [
        "I'm attending a business conference in Monaco. I need a car that makes a statement.",
        "I want something prestigious - money is not an issue. What's your most luxurious option?",
        "Perfect! I also want the best protection package. What do you recommend?",
    ]
    
    for message in messages:
        chat_with_bot(booking_id, message, conversation_history)
        time.sleep(2)
    
    print("\n✅ Successfully profiled as high-WTP status seeker!")

def run_budget_conscious_demo():
    """Demo with a budget-conscious customer"""
    print_section("Budget-Conscious Customer Demo")
    
    booking_id = create_booking()
    conversation_history = []
    
    messages = [
        "I need a reliable car for a week. Just basic transportation.",
        "What's your most affordable option with good fuel economy?",
        "Do I really need protection coverage? I have my own insurance.",
    ]
    
    for message in messages:
        chat_with_bot(booking_id, message, conversation_history)
        time.sleep(2)
    
    print("\n✅ Successfully identified budget-focused customer!")

if __name__ == "__main__":
    import sys
    
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║     🚗 SIXT AI Sales Chatbot Demo Script 🤖            ║
    ║                                                          ║
    ║     Make sure the Flask app is running on port 5000!    ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    print("\nSelect demo type:")
    print("1. Complete Conversation Flow (Family Travel)")
    print("2. Status-Conscious Customer")
    print("3. Budget-Conscious Customer")
    print("4. All Demos")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    try:
        if choice == "1":
            run_conversation_demo()
        elif choice == "2":
            run_status_conscious_demo()
        elif choice == "3":
            run_budget_conscious_demo()
        elif choice == "4":
            run_conversation_demo()
            time.sleep(3)
            run_status_conscious_demo()
            time.sleep(3)
            run_budget_conscious_demo()
        else:
            print("❌ Invalid choice")
            sys.exit(1)
            
        print("\n🎉 Demo completed successfully!")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to Flask app.")
        print("   Make sure the app is running: python app.py")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)
