from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from dotenv import load_dotenv
import os
import uuid

from services.sixt_api import SixtAPIService
from services.chatbot import SalesChatbot

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key-change-in-production')
CORS(app)

# Initialize services
sixt_service = SixtAPIService()
chatbot_service = SalesChatbot()

@app.route('/')
def index():
    """Render the main application page"""
    return render_template('index.html')

@app.route('/api/booking/create', methods=['POST'])
def create_booking():
    """Create a new booking and store in session"""
    try:
        response = sixt_service.create_booking()
        if response and 'id' in response:
            session['booking_id'] = response['id']
            return jsonify(response), 200
        return jsonify({'error': 'Failed to create booking'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/booking/<booking_id>', methods=['GET'])
def get_booking(booking_id):
    """Get booking details"""
    try:
        response = sixt_service.get_booking(booking_id)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/booking/<booking_id>/vehicles', methods=['GET'])
def get_vehicles(booking_id):
    """Get available vehicles for booking"""
    try:
        response = sixt_service.get_vehicles(booking_id)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/booking/<booking_id>/protections', methods=['GET'])
def get_protections(booking_id):
    """Get available protection packages"""
    try:
        response = sixt_service.get_protections(booking_id)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/booking/<booking_id>/addons', methods=['GET'])
def get_addons(booking_id):
    """Get available addons"""
    try:
        response = sixt_service.get_addons(booking_id)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/booking/<booking_id>/vehicles/<vehicle_id>', methods=['POST'])
def assign_vehicle(booking_id, vehicle_id):
    """Assign vehicle to booking"""
    try:
        response = sixt_service.assign_vehicle(booking_id, vehicle_id)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/booking/<booking_id>/protections/<package_id>', methods=['POST'])
def assign_protection(booking_id, package_id):
    """Assign protection package to booking"""
    try:
        response = sixt_service.assign_protection(booking_id, package_id)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/booking/<booking_id>/complete', methods=['POST'])
def complete_booking(booking_id):
    """Complete the booking"""
    try:
        response = sixt_service.complete_booking(booking_id)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chatbot conversations"""
    try:
        data = request.json
        message = data.get('message', '')
        booking_id = data.get('booking_id', session.get('booking_id'))
        conversation_history = data.get('conversation_history', [])
        pickup_location = data.get('pickup_location', '')
        dropoff_location = data.get('dropoff_location', '')
        pickup_time = data.get('pickup_time', '')
        dropoff_time = data.get('dropoff_time', '')
        current_step = data.get('current_step', 1)
        
        response = chatbot_service.chat(
            message=message,
            booking_id=booking_id,
            conversation_history=conversation_history,
            pickup_location=pickup_location,
            dropoff_location=dropoff_location,
            pickup_time=pickup_time,
            dropoff_time=dropoff_time,
            current_step=current_step
        )
        
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/car/lock', methods=['POST'])
def lock_car():
    """Lock the car"""
    try:
        response = sixt_service.lock_car()
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/car/unlock', methods=['POST'])
def unlock_car():
    """Unlock the car"""
    try:
        response = sixt_service.unlock_car()
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/car/blink', methods=['POST'])
def blink_car():
    """Make the car blink"""
    try:
        response = sixt_service.blink_car()
        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
