# Quick test script to check database connection
import sys
sys.path.insert(0, '.')

from app.config import engine, SessionLocal
from app import models

try:
    # Test connection
    with engine.connect() as conn:
        print("✓ Database connection successful")
    
    # Test query
    db = SessionLocal()
    try:
        count = db.query(models.User).count()
        print(f"✓ Database query successful. Users in database: {count}")
    except Exception as e:
        print(f"✗ Database query failed: {e}")
    finally:
        db.close()
        
except Exception as e:
    print(f"✗ Database connection failed: {e}")
    print("\nPlease check:")
    print("1. MySQL server is running")
    print("2. Database 'taskflow_db' exists")
    print("3. Database credentials in config.py are correct")

