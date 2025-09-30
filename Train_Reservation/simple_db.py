import sqlite3
import os
from datetime import datetime
import random

class SimpleTrainDB:
    def __init__(self, db_name="train_reservations.db"):
        self.db_name = db_name
        self.init_database()
    
    def init_database(self):
        """Initialize the database with tables and sample data"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Create reservations table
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
        
        # Create trains table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS trains (
            train_no INTEGER PRIMARY KEY,
            train_name TEXT NOT NULL,
            source TEXT NOT NULL,
            destination TEXT NOT NULL,
            departure_time TEXT NOT NULL,
            arrival_time TEXT NOT NULL,
            distance INTEGER NOT NULL,
            available_seats INTEGER DEFAULT 100
        )
        ''')
        
        # Create stations table
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS stations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            station_code TEXT UNIQUE NOT NULL,
            station_name TEXT NOT NULL,
            city TEXT NOT NULL,
            state TEXT NOT NULL
        )
        ''')
        
        # Insert sample train data
        sample_trains = [
            (12001, 'Shatabdi Express', 'New Delhi', 'Mumbai Central', '06:00', '14:30', 1384, 150),
            (12002, 'Shatabdi Express', 'Mumbai Central', 'New Delhi', '17:35', '09:15', 1384, 150),
            (12951, 'Mumbai Rajdhani', 'New Delhi', 'Mumbai Central', '16:55', '08:35', 1384, 200),
            (12952, 'New Delhi Rajdhani', 'Mumbai Central', 'New Delhi', '17:25', '09:40', 1384, 200),
            (12627, 'Karnataka Express', 'New Delhi', 'Bangalore City', '22:20', '04:30', 2444, 180),
            (12628, 'Karnataka Express', 'Bangalore City', 'New Delhi', '21:40', '05:45', 2444, 180),
            (22691, 'Rajdhani Express', 'New Delhi', 'Bangalore City', '20:30', '06:00', 2444, 120),
            (22692, 'Rajdhani Express', 'Bangalore City', 'New Delhi', '20:00', '05:30', 2444, 120),
            (12903, 'Golden Temple Mail', 'Mumbai Central', 'Amritsar', '22:05', '22:30', 1928, 160),
            (12904, 'Golden Temple Mail', 'Amritsar', 'Mumbai Central', '06:50', '07:15', 1928, 160)
        ]
        
        cursor.executemany('''
        INSERT OR IGNORE INTO trains 
        (train_no, train_name, source, destination, departure_time, arrival_time, distance, available_seats)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', sample_trains)
        
        # Insert sample station data
        sample_stations = [
            ('NDLS', 'New Delhi', 'Delhi', 'Delhi'),
            ('BCT', 'Mumbai Central', 'Mumbai', 'Maharashtra'),
            ('SBC', 'Bangalore City', 'Bangalore', 'Karnataka'),
            ('ASR', 'Amritsar Junction', 'Amritsar', 'Punjab'),
            ('HWH', 'Howrah Junction', 'Kolkata', 'West Bengal'),
            ('MAS', 'Chennai Central', 'Chennai', 'Tamil Nadu'),
            ('PUNE', 'Pune Junction', 'Pune', 'Maharashtra'),
            ('HYB', 'Hyderabad Deccan', 'Hyderabad', 'Telangana'),
            ('ADI', 'Ahmedabad Junction', 'Ahmedabad', 'Gujarat'),
            ('JP', 'Jaipur Junction', 'Jaipur', 'Rajasthan')
        ]
        
        cursor.executemany('''
        INSERT OR IGNORE INTO stations 
        (station_code, station_name, city, state)
        VALUES (?, ?, ?, ?)
        ''', sample_stations)
        
        conn.commit()
        conn.close()
        print("✅ Database initialized successfully!")
    
    def add_reservation(self, pnr, train_no, passenger_name, age, gender, 
                       source, destination, coach_type, coach_number, 
                       berth_number, fare):
        """Add a new reservation to the database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        booking_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        try:
            cursor.execute('''
            INSERT INTO reservations 
            (pnr, train_no, passenger_name, age, gender, source_station, 
             destination_station, coach_type, coach_number, berth_number, 
             fare, booking_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (pnr, train_no, passenger_name, age, gender, source, 
                  destination, coach_type, coach_number, berth_number, 
                  fare, booking_date))
            
            conn.commit()
            print(f"✅ Reservation added with PNR: {pnr}")
            return True
        except sqlite3.IntegrityError:
            print(f"❌ PNR {pnr} already exists!")
            return False
        finally:
            conn.close()
    
    def get_reservation(self, pnr):
        """Get reservation details by PNR"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM reservations WHERE pnr = ?', (pnr,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return {
                'id': result[0],
                'pnr': result[1],
                'train_no': result[2],
                'passenger_name': result[3],
                'age': result[4],
                'gender': result[5],
                'source': result[6],
                'destination': result[7],
                'coach_type': result[8],
                'coach_number': result[9],
                'berth_number': result[10],
                'fare': result[11],
                'booking_date': result[12],
                'status': result[13]
            }
        return None
    
    def get_all_reservations(self):
        """Get all reservations"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM reservations ORDER BY booking_date DESC')
        results = cursor.fetchall()
        conn.close()
        
        reservations = []
        for result in results:
            reservations.append({
                'id': result[0],
                'pnr': result[1],
                'train_no': result[2],
                'passenger_name': result[3],
                'age': result[4],
                'gender': result[5],
                'source': result[6],
                'destination': result[7],
                'coach_type': result[8],
                'coach_number': result[9],
                'berth_number': result[10],
                'fare': result[11],
                'booking_date': result[12],
                'status': result[13]
            })
        return reservations
    
    def get_train_info(self, train_no):
        """Get train information by train number"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM trains WHERE train_no = ?', (train_no,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            return {
                'train_no': result[0],
                'train_name': result[1],
                'source': result[2],
                'destination': result[3],
                'departure_time': result[4],
                'arrival_time': result[5],
                'distance': result[6],
                'available_seats': result[7]
            }
        return None
    
    def get_all_trains(self):
        """Get all trains"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM trains ORDER BY train_no')
        results = cursor.fetchall()
        conn.close()
        
        trains = []
        for result in results:
            trains.append({
                'train_no': result[0],
                'train_name': result[1],
                'source': result[2],
                'destination': result[3],
                'departure_time': result[4],
                'arrival_time': result[5],
                'distance': result[6],
                'available_seats': result[7]
            })
        return trains
    
    def get_all_stations(self):
        """Get all stations"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM stations ORDER BY station_name')
        results = cursor.fetchall()
        conn.close()
        
        stations = []
        for result in results:
            stations.append({
                'id': result[0],
                'station_code': result[1],
                'station_name': result[2],
                'city': result[3],
                'state': result[4]
            })
        return stations
    
    def cancel_reservation(self, pnr):
        """Cancel a reservation"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
        UPDATE reservations SET status = 'CANCELLED' WHERE pnr = ?
        ''', (pnr,))
        
        if cursor.rowcount > 0:
            conn.commit()
            conn.close()
            print(f"✅ Reservation {pnr} cancelled successfully!")
            return True
        else:
            conn.close()
            print(f"❌ PNR {pnr} not found!")
            return False
    
    def generate_sample_bookings(self, count=5):
        """Generate sample bookings for testing"""
        sample_names = [
            "Rajesh Kumar", "Priya Sharma", "Amit Singh", "Sunita Patel", 
            "Vikash Gupta", "Meera Jain", "Rohit Verma", "Kavita Reddy"
        ]
        
        sample_stations = [
            "New Delhi", "Mumbai Central", "Bangalore City", "Chennai Central",
            "Kolkata", "Pune Junction", "Ahmedabad Junction", "Jaipur Junction"
        ]
        
        coach_types = ["AC", "SL", "UR"]
        genders = ["M", "F"]
        
        for i in range(count):
            pnr = str(random.randint(1000000000, 9999999999))
            train_no = random.choice([12001, 12002, 12627, 12628, 12951, 12952])
            name = random.choice(sample_names)
            age = random.randint(18, 65)
            gender = random.choice(genders)
            source = random.choice(sample_stations)
            destination = random.choice([s for s in sample_stations if s != source])
            coach_type = random.choice(coach_types)
            
            # Generate coach and berth based on type
            if coach_type == "AC":
                coach_number = f"A{random.randint(1, 10)}"
                fare = random.randint(1000, 3000)
            elif coach_type == "SL":
                coach_number = f"S{random.randint(1, 15)}"
                fare = random.randint(400, 800)
            else:
                coach_number = "General"
                fare = random.randint(125, 350)
            
            berth_number = str(random.randint(1, 72)) if coach_type != "UR" else "No berth"
            
            self.add_reservation(pnr, train_no, name, age, gender, source, 
                               destination, coach_type, coach_number, 
                               berth_number, fare)
    
    def print_database_stats(self):
        """Print database statistics"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Count reservations
        cursor.execute('SELECT COUNT(*) FROM reservations')
        total_reservations = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM reservations WHERE status = "CONFIRMED"')
        confirmed_reservations = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM reservations WHERE status = "CANCELLED"')
        cancelled_reservations = cursor.fetchone()[0]
        
        # Count trains and stations
        cursor.execute('SELECT COUNT(*) FROM trains')
        total_trains = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM stations')
        total_stations = cursor.fetchone()[0]
        
        conn.close()
        
        print("\n" + "="*50)
        print("📊 DATABASE STATISTICS")
        print("="*50)
        print(f"🎫 Total Reservations: {total_reservations}")
        print(f"✅ Confirmed: {confirmed_reservations}")
        print(f"❌ Cancelled: {cancelled_reservations}")
        print(f"🚂 Total Trains: {total_trains}")
        print(f"🏢 Total Stations: {total_stations}")
        print(f"💾 Database Size: {os.path.getsize(self.db_name) if os.path.exists(self.db_name) else 0} bytes")
        print("="*50)

def main():
    """Main function to demonstrate database operations"""
    print("🚂 Train Reservation Database Manager")
    print("="*40)
    
    # Initialize database
    db = SimpleTrainDB()
    
    # Generate sample bookings
    print("\n📝 Generating sample bookings...")
    db.generate_sample_bookings(3)
    
    # Show statistics
    db.print_database_stats()
    
    # Show all trains
    print("\n🚂 Available Trains:")
    trains = db.get_all_trains()
    for train in trains[:5]:  # Show first 5 trains
        print(f"  {train['train_no']} - {train['train_name']} ({train['source']} → {train['destination']})")
    
    # Show recent reservations
    print("\n🎫 Recent Reservations:")
    reservations = db.get_all_reservations()
    for reservation in reservations[:3]:  # Show first 3 reservations
        print(f"  PNR: {reservation['pnr']} | {reservation['passenger_name']} | {reservation['source']} → {reservation['destination']}")
    
    print(f"\n✅ Database '{db.db_name}' is ready to use!")
    print("💡 You can now run the Flask app with: python app.py")

if __name__ == "__main__":
    main()