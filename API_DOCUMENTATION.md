# 📡 API Documentation

## Base URL
```
http://localhost:5000
```

## Endpoints

### 🏠 Frontend

#### GET `/`
Renders the main application page.

**Response**: HTML page

---

### 📋 Booking Management

#### POST `/api/booking/create`
Creates a new booking reservation.

**Request**: No body required

**Response**:
```json
{
  "id": "Xfon27tJMnHqyb6Iz4s6",
  "status": "created",
  "timestamp": "2025-11-22T10:30:00Z"
}
```

**Status Codes**:
- `200`: Success
- `500`: Server error

---

#### GET `/api/booking/<booking_id>`
Retrieves booking details.

**Parameters**:
- `booking_id` (path): The booking ID

**Response**:
```json
{
  "id": "Xfon27tJMnHqyb6Iz4s6",
  "status": "active",
  "vehicle": {...},
  "protection": {...},
  "addons": [...]
}
```

---

#### GET `/api/booking/<booking_id>/vehicles`
Gets available vehicles for a booking.

**Parameters**:
- `booking_id` (path): The booking ID

**Response**:
```json
{
  "reservationId": "Xfon27tJMnHqyb6Iz4s6",
  "deals": [
    {
      "vehicle": {
        "id": "1a1257a0-e495-43ff-b213-9786338e159b",
        "brand": "VOLKSWAGEN",
        "model": "GOLF",
        "acrissCode": "CDAR",
        "images": ["https://..."],
        "groupType": "SEDAN",
        "fuelType": "Petrol",
        "transmissionType": "Automatic",
        "passengersCount": 5,
        "isNewCar": true,
        "isRecommended": false,
        "attributes": [...]
      },
      "pricing": {
        "displayPrice": {
          "currency": "EUR",
          "amount": 36400
        }
      }
    }
  ],
  "totalVehicles": 16
}
```

---

#### GET `/api/booking/<booking_id>/protections`
Gets available protection packages.

**Parameters**:
- `booking_id` (path): The booking ID

**Response**:
```json
{
  "protectionPackages": [
    {
      "id": "1002182",
      "name": "Peace of Mind",
      "ratingStars": 3,
      "deductibleAmount": {
        "currency": "USD",
        "value": 0
      },
      "includes": [
        {
          "id": "LD",
          "title": "LDW - Loss Damage Waiver",
          "description": "..."
        }
      ],
      "price": {
        "displayPrice": {
          "currency": "USD",
          "amount": 69.32,
          "suffix": "/day"
        }
      }
    }
  ]
}
```

---

#### GET `/api/booking/<booking_id>/addons`
Gets available add-ons.

**Parameters**:
- `booking_id` (path): The booking ID

**Response**:
```json
{
  "addons": [
    {
      "id": 0,
      "name": "",
      "options": [
        {
          "chargeDetail": {
            "id": "T4",
            "title": "General Toll Service",
            "description": "...",
            "iconUrl": "https://..."
          },
          "additionalInfo": {
            "price": {
              "displayPrice": {
                "currency": "USD",
                "amount": 5.99,
                "suffix": "/day"
              }
            }
          }
        }
      ]
    }
  ]
}
```

---

#### POST `/api/booking/<booking_id>/vehicles/<vehicle_id>`
Assigns a vehicle to the booking.

**Parameters**:
- `booking_id` (path): The booking ID
- `vehicle_id` (path): The vehicle ID

**Response**:
```json
{
  "success": true,
  "message": "Vehicle assigned successfully"
}
```

---

#### POST `/api/booking/<booking_id>/protections/<package_id>`
Assigns a protection package to the booking.

**Parameters**:
- `booking_id` (path): The booking ID
- `package_id` (path): The protection package ID

**Response**:
```json
{
  "success": true,
  "message": "Protection assigned successfully"
}
```

---

#### POST `/api/booking/<booking_id>/complete`
Completes the booking.

**Parameters**:
- `booking_id` (path): The booking ID

**Response**:
```json
{
  "success": true,
  "bookingId": "Xfon27tJMnHqyb6Iz4s6",
  "status": "completed",
  "confirmationNumber": "..."
}
```

---

### 💬 Chat

#### POST `/api/chat`
Sends a message to the AI chatbot.

**Request Body**:
```json
{
  "message": "I need a family car for a trip to Munich",
  "booking_id": "Xfon27tJMnHqyb6Iz4s6",
  "destination": "Munich",
  "conversation_history": [
    {
      "role": "user",
      "content": "Hello"
    },
    {
      "role": "assistant",
      "content": "Hi! How can I help you?"
    }
  ]
}
```

**Response**:
```json
{
  "success": true,
  "message": "I'd recommend our spacious SUVs for family travel...",
  "function_calls": [
    {
      "name": "_get_vehicle_data",
      "args": {
        "booking_id": "Xfon27tJMnHqyb6Iz4s6"
      }
    }
  ]
}
```

**Status Codes**:
- `200`: Success
- `400`: Bad request
- `500`: Server error

---

### 🚗 Car Control (Campus Vehicle)

#### POST `/api/car/lock`
Locks the car.

**Response**:
```json
{
  "success": true,
  "status": "locked"
}
```

---

#### POST `/api/car/unlock`
Unlocks the car.

**Response**:
```json
{
  "success": true,
  "status": "unlocked"
}
```

---

#### POST `/api/car/blink`
Makes the car blink its lights.

**Response**:
```json
{
  "success": true,
  "status": "blinking"
}
```

---

## Error Responses

All endpoints may return error responses in the following format:

```json
{
  "error": "Error message description",
  "code": "ERROR_CODE",
  "details": {...}
}
```

### Common Error Codes
- `400`: Bad Request - Invalid parameters
- `404`: Not Found - Resource doesn't exist
- `500`: Internal Server Error - Server-side issue
- `503`: Service Unavailable - External API unavailable

---

## Chatbot Tools

The AI chatbot has access to these internal tools:

### `_get_destination_news(destination_city: str)`
Fetches latest news about the destination.

**Parameters**:
- `destination_city`: City name (e.g., "Munich")

**Returns**: JSON with news articles

---

### `_get_vehicle_data(booking_id: str)`
Retrieves available vehicles for the booking.

**Parameters**:
- `booking_id`: The booking ID

**Returns**: Simplified vehicle data

---

### `_get_protection_data(booking_id: str)`
Retrieves protection packages.

**Parameters**:
- `booking_id`: The booking ID

**Returns**: Simplified protection data

---

### `_get_addon_data(booking_id: str)`
Retrieves available add-ons.

**Parameters**:
- `booking_id`: The booking ID

**Returns**: Simplified addon data

---

## Rate Limits

- **SIXT API**: No specific limits mentioned
- **GNews API**: 
  - Free tier: 100 requests/day
  - Consider upgrading for production
- **Gemini API**: 
  - Free tier: 60 requests/minute
  - Check [quotas](https://ai.google.dev/pricing)

---

## Best Practices

### 1. Error Handling
Always check response status and handle errors gracefully:

```javascript
try {
  const response = await fetch('/api/booking/create', {
    method: 'POST'
  });
  
  if (!response.ok) {
    throw new Error('Failed to create booking');
  }
  
  const data = await response.json();
  // Handle success
} catch (error) {
  console.error('Error:', error);
  // Show user-friendly message
}
```

### 2. Conversation History
Maintain conversation context for better AI responses:

```javascript
let conversationHistory = [];

// After each message
conversationHistory.push({
  role: 'user',
  content: userMessage
});

conversationHistory.push({
  role: 'assistant',
  content: botResponse
});
```

### 3. Loading States
Show loading indicators during API calls:

```javascript
showLoader();
try {
  const data = await apiCall();
  updateUI(data);
} finally {
  hideLoader();
}
```

---

## Testing with cURL

### Create Booking
```bash
curl -X POST http://localhost:5000/api/booking/create
```

### Get Vehicles
```bash
curl http://localhost:5000/api/booking/YOUR_BOOKING_ID/vehicles
```

### Chat
```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "I need a car",
    "booking_id": "YOUR_BOOKING_ID",
    "destination": "Munich"
  }'
```

---

## WebSocket Support (Future Enhancement)

Consider adding WebSocket support for:
- Real-time chat updates
- Live booking status changes
- Push notifications

---

## Versioning

Current API version: `v1` (implicit)

Future versions should use URL versioning:
```
/api/v2/booking/create
```

---

## Authentication (Production Recommendation)

For production, implement:
- JWT tokens
- OAuth 2.0
- API keys for external access

Example flow:
```
POST /api/auth/login
  → Returns JWT token
  
GET /api/booking/123
  Authorization: Bearer <token>
```

---

## Monitoring & Analytics

Recommended metrics to track:
- Response times per endpoint
- Error rates
- Chat conversation lengths
- Conversion rates (booking completion)
- Most requested vehicle types
- Popular protection packages

---

For more information, see [README.md](README.md)
