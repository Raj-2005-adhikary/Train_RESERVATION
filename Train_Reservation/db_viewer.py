import sqlite3
import sys
from datetime import datetime
from simple_db import SimpleTrainDB

def view_table(db_name, table_name):
    """View all records in a table"""
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Get table info
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = [col[1] for col in cursor.fetchall()]
    
    # Get all records
    cursor.execute(f"SELECT * FROM {table_name}")
    records = cursor.fetchall()
    
    conn.close()
    
    print(f"\n📋 Table: {table_name.upper()}")
    print("=" * 80)
    
    if not records:
        print("No records found.")
        return
    
    # Print header
    header = " | ".join(f"{col:15}" for col in columns)
    print(header)
    print("-" * len(header))
    
    # Print records
    for record in records:
        row = " | ".join(f"{str(item):15}" for item in record)
        print(row)

def search_by_pnr(db_name, pnr):
    """Search for a reservation by PNR"""
    db = SimpleTrainDB(db_name)
    reservation = db.get_reservation(pnr)
    
    if reservation:
        print(f"\n🎫 Reservation Found:")
        print("=" * 50)
        for key, value in reservation.items():
            print(f"{key.replace('_', ' ').title():20}: {value}")
    else:
        print(f"❌ No reservation found for PNR: {pnr}")

def interactive_menu():
    """Interactive menu for database operations"""
    db_name = "train_reservations.db"
    db = SimpleTrainDB(db_name)
    
    while True:
        print("\n" + "=" * 50)
        print("🚂 TRAIN RESERVATION DATABASE VIEWER")
        print("=" * 50)
        print("1. View All Reservations")
        print("2. View All Trains")
        print("3. View All Stations")
        print("4. Search by PNR")
        print("5. Generate Sample Data")
        print("6. Database Statistics")
        print("7. Cancel Reservation")
        print("0. Exit")
        print("-" * 50)
        
        choice = input("Enter your choice (0-7): ").strip()
        
        if choice == "1":
            view_table(db_name, "reservations")
            
        elif choice == "2":
            view_table(db_name, "trains")
            
        elif choice == "3":
            view_table(db_name, "stations")
            
        elif choice == "4":
            pnr = input("Enter PNR number: ").strip()
            if pnr:
                search_by_pnr(db_name, pnr)
            
        elif choice == "5":
            count = input("Enter number of sample bookings to generate (default 5): ").strip()
            count = int(count) if count.isdigit() else 5
            db.generate_sample_bookings(count)
            print(f"✅ Generated {count} sample bookings")
            
        elif choice == "6":
            db.print_database_stats()
            
        elif choice == "7":
            pnr = input("Enter PNR to cancel: ").strip()
            if pnr:
                db.cancel_reservation(pnr)
                
        elif choice == "0":
            print("👋 Goodbye! Thanks for using Train Reservation DB Viewer")
            break
            
        else:
            print("❌ Invalid choice! Please try again.")
        
        input("\nPress Enter to continue...")

def main():
    """Main function"""
    if len(sys.argv) > 1:
        if sys.argv[1] == "--setup":
            # Just setup database
            db = SimpleTrainDB()
            print("✅ Database setup complete!")
        elif sys.argv[1] == "--stats":
            # Show stats only
            db = SimpleTrainDB()
            db.print_database_stats()
        elif sys.argv[1] == "--sample":
            # Generate sample data
            db = SimpleTrainDB()
            count = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 10
            db.generate_sample_bookings(count)
            print(f"✅ Generated {count} sample bookings")
        else:
            print("Usage:")
            print("  python db_viewer.py                 # Interactive mode")
            print("  python db_viewer.py --setup         # Setup database only")
            print("  python db_viewer.py --stats         # Show statistics only")
            print("  python db_viewer.py --sample [count] # Generate sample data")
    else:
        # Interactive mode
        interactive_menu()

if __name__ == "__main__":
    main()