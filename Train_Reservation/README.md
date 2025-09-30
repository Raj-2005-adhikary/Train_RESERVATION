# 🚂 Train Reservation System - Full Stack Web Application

## Overview
A complete full-stack Train Reservation System with a modern web frontend and Python Flask backend. This application allows users to book train tickets through a beautiful web interface with real-time backend processing and database storage.

## ✨ Features

### Frontend (Modern Web UI)
- 🎨 **Modern Glassmorphism Design** with gradient backgrounds
- 📱 **Responsive Design** - Works on all devices
- ⚡ **Real-time Animations** - Smooth transitions and micro-interactions  
- 🎫 **Interactive Ticket Display** - Professional ticket design
- 🔍 **PNR Search** - Look up existing bookings
- 💫 **Particle Effects** - Enhanced visual feedback
- 🌟 **Loading States** - Beautiful loading animations

### Backend (Python Flask API)
- 🗄️ **SQLite Database** - Persistent data storage
- 🛡️ **Data Validation** - Server-side input validation
- 📊 **RESTful API** - Clean API endpoints
- 🔄 **CORS Support** - Cross-origin resource sharing
- 🎯 **Error Handling** - Comprehensive error management
- 📈 **Sample Data** - Pre-loaded train information

## 🚀 Quick Start

### Method 1: Automated Setup (Recommended)

#### Windows Users:
```bash
# Simply double-click or run:
start_server.bat
```

#### Linux/Mac Users:
```bash
chmod +x start_server.sh
./start_server.sh
```

### Method 2: Manual Setup

1. **Clone the repository**:
```bash
git clone https://github.com/Anurag1101/Train_Reservation.git
cd Train_Reservation
```

2. **Create virtual environment**:
```bash
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Start the server**:
```bash
python app.py
```

## 🌐 Access the Application

- **Frontend**: http://localhost:5000
- **API Documentation**: http://localhost:5000/api/health
- **Backend Status**: Check terminal for database initialization

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Serve frontend application |
| `POST` | `/api/book-ticket` | Book a new train ticket |
| `GET` | `/api/get-booking/<pnr>` | Retrieve booking by PNR |
| `GET` | `/api/trains` | Get all available trains |
| `POST` | `/api/cancel-booking/<pnr>` | Cancel a booking |
| `GET` | `/api/health` | Health check endpoint |

## 🎫 How to Use

### Book a New Ticket
1. Fill in passenger details (Name, Age, Gender)
2. Enter train number and stations
3. Select coach type (AC/Sleeper/Unreserved)
4. Click "Book My Ticket"
5. Get instant confirmation with PNR

### Search Existing Booking
1. Enter your 10-digit PNR number
2. Click "Search" or press Enter
3. View your complete booking details

## 🗄️ Database Schema

### Reservations Table
- `id` - Auto-increment primary key
- `pnr` - Unique 10-digit PNR number
- `train_no` - Train number
- `passenger_name` - Passenger name
- `age` - Passenger age
- `gender` - Gender (M/F)
- `source_station` - Departure station
- `destination_station` - Arrival station
- `coach_type` - Coach type (AC/SL/UR)
- `coach_number` - Assigned coach
- `berth_number` - Assigned berth
- `fare` - Calculated fare
- `booking_date` - Timestamp
- `status` - Booking status

### Pre-loaded Trains
- Shatabdi Express (Delhi-Mumbai)
- Rajdhani Express (Delhi-Mumbai/Bangalore)
- Karnataka Express (Delhi-Bangalore)

## 💰 Fare Structure
- **AC Coach**: ₹1,000 - ₹3,000
- **Sleeper**: ₹400 - ₹800  
- **Unreserved**: ₹125 - ₹350

## 🛠️ Tech Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with custom properties
- **JavaScript ES6+** - Interactive functionality
- **Fetch API** - Backend communication

### Backend
- **Python 3.7+** - Core language
- **Flask** - Web framework
- **SQLite** - Database
- **Flask-CORS** - Cross-origin support

## 🎨 Design Features
- **Glassmorphism** - Frosted glass effects
- **Gradient Backgrounds** - Dynamic color schemes
- **Micro-interactions** - Hover and focus states
- **Particle Systems** - Interactive animations
- **Responsive Grid** - Mobile-first design
- **Custom Typography** - Inter font family

## 🔧 Development

### File Structure
```
Train_Reservation/
├── app.py                 # Flask backend server
├── train_reservation.html # Frontend application  
├── requirements.txt       # Python dependencies
├── start_server.bat      # Windows startup script
├── start_server.sh       # Linux/Mac startup script
├── README.md             # Documentation
├── main.py               # Original Python script
└── train_reservations.db # SQLite database (created automatically)
```

### Adding New Features
1. **Backend**: Add new routes in `app.py`
2. **Frontend**: Update HTML/CSS/JS in `train_reservation.html`
3. **Database**: Modify schema in `init_db()` function

## 🚀 Deployment
- Local development server included
- Ready for production deployment on platforms like:
  - Heroku
  - Railway
  - PythonAnywhere
  - DigitalOcean

## 🤝 Contributing
1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

## 📄 License
This project is open source and available under the MIT License.

## 🎯 Future Enhancements
- User authentication system
- Payment gateway integration
- Real-time train tracking
- Email/SMS notifications
- Advanced search filters
- Multi-language support
    
    **greet() & greet1()**: Static methods to display welcome and farewell messages.

**Future Enhancements**:

Implement an actual fare calculator based on distance.

Add more details such as seat preferences (Window, Middle, Aisle).

Include error handling for invalid inputs.

Improve the user interface with a graphical or web-based version.

**Requirements:**

Python 3.x

random module (standard library)

**License**:

This project is licensed under the MIT License. See the LICENSE file for details.

**Author**:

**Anurag Tiwari**
