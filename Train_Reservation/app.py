from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import sqlite3
import datetime
from datetime import datetime
import json
from simple_db import SimpleTrainDB

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize database instance
db = SimpleTrainDB()

# Database initialization (deprecated - now using SimpleTrainDB)
def init_db_old():
    conn = sqlite3.connect('train_reservations.db')
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS reservations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pnr TEXT UNIQUE NOT NULL,
        train_no INTEGER NOT NULL,
        passenger_name TEXT NOT NULL,
        age INTEGER NOT NULL,
        gender TEXT NOT NULL,
        source_station TEXT NOT NULL,
        destination_station TEXT NOT NULL,
        coach_type TEXT NOT NULL,
        coach_number TEXT NOT NULL,
        berth_number TEXT NOT NULL,
        fare REAL NOT NULL,
        booking_date TEXT NOT NULL,
        status TEXT DEFAULT 'CONFIRMED'
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS trains (
        train_no INTEGER PRIMARY KEY,
        train_name TEXT NOT NULL,
        source TEXT NOT NULL,
        destination TEXT NOT NULL,
        departure_time TEXT NOT NULL,
        arrival_time TEXT NOT NULL,
        distance INTEGER NOT NULL
    )
    ''')
    
    # Insert sample train data
    sample_trains = [
        (12001, 'Shatabdi Express', 'New Delhi', 'Mumbai', '06:00', '14:30', 1384),
        (12002, 'Shatabdi Express', 'Mumbai', 'New Delhi', '17:35', '09:15', 1384),
        (12951, 'Mumbai Rajdhani', 'New Delhi', 'Mumbai', '16:55', '08:35', 1384),
        (12952, 'New Delhi Rajdhani', 'Mumbai', 'New Delhi', '17:25', '09:40', 1384),
        (12627, 'Karnataka Express', 'New Delhi', 'Bangalore', '22:20', '04:30', 2444),
        (12628, 'Karnataka Express', 'Bangalore', 'New Delhi', '21:40', '05:45', 2444),
        (22691, 'Rajdhani Express', 'New Delhi', 'Bangalore', '20:30', '06:00', 2444),
        (22692, 'Rajdhani Express', 'Bangalore', 'New Delhi', '20:00', '05:30', 2444)
    ]
    
    cursor.executemany('''
    INSERT OR IGNORE INTO trains 
    (train_no, train_name, source, destination, departure_time, arrival_time, distance)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', sample_trains)
    
    conn.commit()
    conn.close()

class TrainReservation:
    def __init__(self, train_no, name, age, gender, coach_type, source, destination):
        self.train_no = train_no
        self.name = name.title()
        self.age = age
        self.gender = gender.upper()
        self.coach_type = coach_type.upper()
        self.source = source.title()
        self.destination = destination.title()

    def generate_pnr(self):
        """Generate a unique 10-digit PNR number"""
        return str(random.randint(1000000000, 9999999999))

    def generate_berth_and_fare(self):
        """Generate berth number, coach number, and calculate fare"""
        berth_no = random.randint(1, 72)
        
        if self.coach_type == 'AC':
            coach_options = ['A', 'B']
            coach = random.choice(coach_options) + str(random.randint(1, 12))
            base_fare = random.randint(1000, 3000)
            berth = str(berth_no)
        elif self.coach_type == 'SL':
            coach = 'S' + str(random.randint(1, 15))
            base_fare = random.randint(400, 800)
            berth = str(berth_no)
        elif self.coach_type == 'UR':
            coach = 'General'
            base_fare = random.randint(125, 350)
            berth = 'No berth (Unreserved)'
        else:
            coach = 'Unknown'
            base_fare = 0
            berth = 'Unknown'

        return berth, coach, base_fare

    def get_coach_type_name(self):
        """Get full coach type name"""
        coach_types = {
            'AC': 'Air Conditioned',
            'SL': 'Sleeper',
            'UR': 'Unreserved'
        }
        return coach_types.get(self.coach_type, 'Unknown')

    def book_ticket(self):
        """Book a train ticket and save to database"""
        pnr = self.generate_pnr()
        berth, coach, fare = self.generate_berth_and_fare()
        booking_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        # Save to database
        conn = sqlite3.connect('train_reservations.db')
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
            INSERT INTO reservations 
            (pnr, train_no, passenger_name, age, gender, source_station, 
             destination_station, coach_type, coach_number, berth_number, 
             fare, booking_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (pnr, self.train_no, self.name, self.age, self.gender,
                  self.source, self.destination, self.coach_type, 
                  coach, berth, fare, booking_date))
            
            conn.commit()
            
            return {
                'success': True,
                'pnr': pnr,
                'passenger_name': self.name,
                'age': self.age,
                'gender': self.gender,
                'train_no': self.train_no,
                'source': self.source,
                'destination': self.destination,
                'coach_type': self.get_coach_type_name(),
                'coach_number': coach,
                'berth_number': berth,
                'fare': fare,
                'booking_date': booking_date,
                'status': 'CONFIRMED'
            }
            
        except sqlite3.IntegrityError:
            # PNR already exists, generate new one
            return self.book_ticket()
        except Exception as e:
            return {
                'success': False,
                'error': f'Booking failed: {str(e)}'
            }
        finally:
            conn.close()

@app.route('/api/book-ticket', methods=['POST'])
def book_ticket():
    """API endpoint to book a train ticket"""
    try:
        data = request.json
        
        # Validate required fields
        required_fields = ['trainNo', 'passengerName', 'age', 'gender', 'source', 'destination', 'coachType']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({
                    'success': False,
                    'error': f'Missing required field: {field}'
                }), 400

        # Create reservation using simple method
        reservation = TrainReservation(
            train_no=int(data['trainNo']),
            name=data['passengerName'],
            age=int(data['age']),
            gender=data['gender'],
            coach_type=data['coachType'],
            source=data['source'],
            destination=data['destination']
        )
        
        # Book the ticket
        result = reservation.book_ticket()
        
        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/api/get-booking/<pnr>', methods=['GET'])
def get_booking(pnr):
    """API endpoint to retrieve booking details by PNR"""
    try:
        booking = db.get_reservation(pnr)
        
        if booking:
            return jsonify({
                'success': True,
                'booking': booking
            })
        else:
            return jsonify({
                'success': False,
                'error': 'PNR not found'
            }), 404
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/api/trains', methods=['GET'])
def get_trains():
    """API endpoint to get all available trains"""
    try:
        trains = db.get_all_trains()
        
        return jsonify({
            'success': True,
            'trains': trains
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/api/cancel-booking/<pnr>', methods=['POST'])
def cancel_booking(pnr):
    """API endpoint to cancel a booking"""
    try:
        success = db.cancel_reservation(pnr)
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Booking cancelled successfully'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'PNR not found'
            }), 404
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'success': True,
        'message': 'Train Reservation API is running',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/')
def index():
    """Serve the HTML page"""
    try:
        with open('train_reservation.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return jsonify({
            'error': 'Frontend file not found. Please ensure train_reservation.html is in the same directory as app.py'
        }), 404

if __name__ == '__main__':
    # Database is already initialized in SimpleTrainDB()
    print("🚂 Train Reservation Backend Starting...")
    print("📊 Database initialized successfully!")
    print("🌐 Server running on http://localhost:5000")
    print("🔍 Database viewer: python db_viewer.py")
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)