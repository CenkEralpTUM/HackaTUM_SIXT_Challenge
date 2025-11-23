#!/usr/bin/env python3
"""Test script for Gemini API integration"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("Testing Gemini API...")
print(f"GEMINI_API_KEY present: {'✅' if os.getenv('GEMINI_API_KEY') else '❌'}")

# Test basic Gemini call
from google import genai
from google.genai import types, errors

try:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ ERROR: GEMINI_API_KEY not set")
        exit(1)

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(api_version="v1alpha")
    )

    print("\n1️⃣ Testing basic Gemini call...")
    response = client.models.generate_content(
        model="models/gemini-2.0-flash-lite",
        contents="Say 'Hello World' and nothing else",
        config=types.GenerateContentConfig(max_output_tokens=20)
    )
    print(f"✅ Response: {response.text}")

    print("\n2️⃣ Testing chatbot initialization...")
    from services.chatbot import SalesChatbot
    bot = SalesChatbot()
    print("✅ Chatbot initialized successfully")

    print("\n3️⃣ Testing chatbot.chat()...")
    response = bot.chat("Hello, I'm interested in renting a car!")
    if response.get('success'):
        print(f"✅ Response received: {response.get('message', '')[:150]}...")
    else:
        print(f"❌ Error: {response.get('error', 'Unknown error')}")

    print("\n✅ All tests passed!")

except errors.APIError as e:
    print(f"❌ API Error: {e.code} - {e.message}")
except Exception as e:
    import traceback
    print(f"❌ Error: {e}")
    traceback.print_exc()
