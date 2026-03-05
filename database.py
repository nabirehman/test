"""
Database initialization and helper functions
Author: Nabi Rahman (SU-23-01-002-050)
"""

import sqlite3
import hashlib

def init_database():
    """Initialize database with all tables and sample data"""
    conn = sqlite3.connect('portfolio.db')
    cursor = conn.cursor()
    
    print("🗄️  Creating database tables...")
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("   ✅ users table created")
    
    # Create contacts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("   ✅ contacts table created")
    
    # Create projects table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            technologies TEXT,
            image_url TEXT,
            project_link TEXT,
            is_special BOOLEAN DEFAULT 0
        )
    ''')
    print("   ✅ projects table created")
    
    # Create school_contacts table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS school_contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            message TEXT NOT NULL,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("   ✅ school_contacts table created")
    
    # Create school_enquiries table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS school_enquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parent_name TEXT NOT NULL,
            student_name TEXT NOT NULL,
            class_applying_for TEXT,
            phone TEXT,
            email TEXT,
            message TEXT,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("   ✅ school_enquiries table created")
    
    # Insert sample projects
    cursor.execute("SELECT COUNT(*) FROM projects")
    if cursor.fetchone()[0] == 0:
        sample_projects = [
            ('Portfolio Website', 'My personal portfolio website built with Flask', 'Flask, SQLite, HTML, CSS', 'portfolio.jpg', '#', 0),
            ('School Management System', 'Complete school management system', 'Flask, SQLite, HTML, CSS, JS', 'school-project.jpg', '/school', 1),
            ('Calculator App', 'Simple calculator using JavaScript', 'HTML, CSS, JavaScript', 'calculator.jpg', '#', 0),
            ('Weather App', 'Weather application using API', 'JavaScript, API, CSS', 'weather.jpg', '#', 0),
            ('To-Do List App', 'Task management application', 'HTML, CSS, JavaScript', 'todo.jpg', '#', 0),
        ]
        cursor.executemany('''
            INSERT INTO projects (title, description, technologies, image_url, project_link, is_special) 
            VALUES (?,?,?,?,?,?)
        ''', sample_projects)
        print("   ✅ Sample projects inserted")
    
    # Insert sample user
    cursor.execute("SELECT COUNT(*) FROM users WHERE email='test@example.com'")
    if cursor.fetchone()[0] == 0:
        hashed_password = hashlib.sha256('password123'.encode()).hexdigest()
        cursor.execute('''
            INSERT INTO users (name, email, password, role) 
            VALUES (?, ?, ?, ?)
        ''', ('Test User', 'test@example.com', hashed_password, 'user'))
        print("   ✅ Sample user created (test@example.com / password123)")
    
    conn.commit()
    conn.close()
    print("\n" + "="*50)
    print("✅ Database initialization complete!")
    print("="*50)

def get_db_connection():
    """Get database connection with row factory"""
    conn = sqlite3.connect('portfolio.db')
    conn.row_factory = sqlite3.Row
    return conn

def add_sample_contacts():
    """Add sample contact form submissions (for testing)"""
    conn = get_db_connection()
    
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM contacts")
    if cursor.fetchone()[0] == 0:
        sample_contacts = [
            ('John Doe', 'john@example.com', 'I would like to know more about your projects'),
            ('Jane Smith', 'jane@example.com', 'Great portfolio! Would love to collaborate'),
        ]
        cursor.executemany('INSERT INTO contacts (name, email, message) VALUES (?,?,?)', sample_contacts)
        conn.commit()
        print("✅ Sample contacts added")
    
    conn.close()

if __name__ == '__main__':
    init_database()
    add_sample_contacts()