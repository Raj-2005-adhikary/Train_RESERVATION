# 🗄️ Simple Train Database

A lightweight SQLite database system for the Train Reservation project with easy-to-use Python classes and viewer tools.

## 📋 Quick Start

### 1. Setup Database
```bash
# Method 1: Run setup script (Windows)
setup_db.bat

# Method 2: Run Python script
python simple_db.py

# Method 3: Just setup without sample data
python db_viewer.py --setup
```

### 2. View Database
```bash
# Interactive database viewer
python db_viewer.py

# Quick statistics
python db_viewer.py --stats

# Generate sample data
python db_viewer.py --sample 10
```

## 📊 Database Structure

### Tables Created:

#### 1. **reservations**
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Auto-increment primary key |
| pnr | TEXT | Unique 10-digit PNR number |
| train_no | INTEGER | Train number |
| passenger_name | TEXT | Passenger name |
| age | INTEGER | Passenger age |
| gender | TEXT | Gender (M/F) |
| source_station | TEXT | Departure station |
| destination_station | TEXT | Arrival station |
| coach_type | TEXT | Coach type (AC/SL/UR) |
| coach_number | TEXT | Coach number |
| berth_number | TEXT | Berth number |
| fare | REAL | Ticket fare |
| booking_date | TEXT | Booking timestamp |
| status | TEXT | Status (CONFIRMED/CANCELLED) |

#### 2. **trains**
| Column | Type | Description |
|--------|------|-------------|
| train_no | INTEGER | Primary key train number |
| train_name | TEXT | Train name |
| source | TEXT | Source station |
| destination | TEXT | Destination station |
| departure_time | TEXT | Departure time |
| arrival_time | TEXT | Arrival time |
| distance | INTEGER | Distance in km |
| available_seats | INTEGER | Available seats |

#### 3. **stations**
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Auto-increment primary key |
| station_code | TEXT | Unique station code |
| station_name | TEXT | Station name |
| city | TEXT | City name |
| state | TEXT | State name |

## 🔧 Usage Examples

### Using SimpleTrainDB Class:
```python
from simple_db import SimpleTrainDB

# Initialize database
db = SimpleTrainDB()

# Add a reservation
db.add_reservation(
    pnr="1234567890",
    train_no=12001,
    passenger_name="John Doe",
    age=30,
    gender="M",
    source="New Delhi",
    destination="Mumbai Central",
    coach_type="AC",
    coach_number="A1",
    berth_number="15",
    fare=2500
)

# Get reservation by PNR
booking = db.get_reservation("1234567890")
print(booking)

# Get all trains
trains = db.get_all_trains()
for train in trains:
    print(f"{train['train_no']} - {train['train_name']}")

# Cancel reservation
db.cancel_reservation("1234567890")
```

### Using Database Viewer:
```bash
# Start interactive viewer
python db_viewer.py

# Available options:
# 1. View All Reservations
# 2. View All Trains  
# 3. View All Stations
# 4. Search by PNR
# 5. Generate Sample Data
# 6. Database Statistics
# 7. Cancel Reservation
# 0. Exit
```

## 🚂 Pre-loaded Data

### Sample Trains:
- **12001/12002** - Shatabdi Express (Delhi ↔ Mumbai)
- **12951/12952** - Rajdhani Express (Delhi ↔ Mumbai)
- **12627/12628** - Karnataka Express (Delhi ↔ Bangalore)
- **22691/22692** - Rajdhani Express (Delhi ↔ Bangalore)
- **12903/12904** - Golden Temple Mail (Mumbai ↔ Amritsar)

### Sample Stations:
- New Delhi (NDLS)
- Mumbai Central (BCT)
- Bangalore City (SBC)
- Chennai Central (MAS)
- Kolkata Howrah (HWH)
- And more...

## 🎯 Features

### SimpleTrainDB Class Methods:
- `add_reservation()` - Add new booking
- `get_reservation(pnr)` - Get booking by PNR
- `get_all_reservations()` - Get all bookings
- `get_train_info(train_no)` - Get train details
- `get_all_trains()` - Get all trains
- `get_all_stations()` - Get all stations
- `cancel_reservation(pnr)` - Cancel booking
- `generate_sample_bookings(count)` - Create sample data
- `print_database_stats()` - Show statistics

### Database Viewer Features:
- Interactive menu system
- View all tables
- Search functionality
- Sample data generation
- Statistics dashboard
- Reservation cancellation

## 📁 Files

| File | Description |
|------|-------------|
| `simple_db.py` | Main database class and setup |
| `db_viewer.py` | Interactive database viewer |
| `setup_db.bat` | Windows setup script |
| `train_reservations.db` | SQLite database file (auto-created) |

## 💡 Tips

1. **First Time Setup**: Run `python simple_db.py` to create database with sample data
2. **View Data**: Use `python db_viewer.py` for easy database browsing
3. **Integration**: Import `SimpleTrainDB` class in your Flask app
4. **Backup**: Copy `train_reservations.db` file to backup your data
5. **Reset**: Delete `train_reservations.db` and run setup again for fresh start

## 🔍 Troubleshooting

### Common Issues:

**Database not found:**
```bash
# Solution: Run setup first
python simple_db.py
```

**Permission errors:**
```bash
# Solution: Check file permissions or run as administrator
```

**Import errors:**
```bash
# Solution: Make sure simple_db.py is in the same directory
```

## 📈 Database Statistics

The database automatically tracks:
- Total reservations (confirmed + cancelled)
- Number of trains and stations
- Database file size
- Booking trends

View stats with:
```bash
python db_viewer.py --stats
```

## 🎫 Sample Data Generator

Generate test bookings:
```bash
# Generate 10 sample bookings
python db_viewer.py --sample 10

# Or use the class directly
from simple_db import SimpleTrainDB
db = SimpleTrainDB()
db.generate_sample_bookings(5)
```

This creates realistic test data with:
- Random passenger names
- Various train routes
- Different coach types
- Realistic fare ranges
- Valid PNR numbers