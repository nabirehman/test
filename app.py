"""
Main Flask Application for Portfolio + School Management System
Author: Nabi Rahman (SU-23-01-002-050)
BS Software Engineering - 5th Semester
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3
from datetime import datetime
import hashlib
import os

app = Flask(__name__)
app.secret_key = 'nabi_rahman_secret_key_2024'  # Change this for production

# ============================================
# DATABASE CONNECTION FUNCTION
# ============================================

def get_db_connection():
    """Create a connection to the SQLite database"""
    conn = sqlite3.connect('portfolio.db')
    conn.row_factory = sqlite3.Row  # This allows us to access columns by name
    return conn

# ============================================
# DATABASE INITIALIZATION FUNCTION
# ============================================

def init_database():
    """Create all tables if they don't exist"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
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
    
    # Insert sample project data if table is empty
    cursor.execute("SELECT COUNT(*) FROM projects")
    if cursor.fetchone()[0] == 0:
        sample_projects = [
            ('Portfolio Website', 'My personal portfolio website built with Flask', 'Flask, SQLite, HTML, CSS', 'portfolio.jpg', '#', 0),
            ('School Management System', 'Complete school management system with multiple pages', 'Flask, SQLite, HTML, CSS, JS', 'school-project.jpg', '/school', 1),
            ('Calculator App', 'Simple calculator using JavaScript', 'HTML, CSS, JavaScript', 'calculator.jpg', '#', 0),
            ('Weather App', 'Weather application using API', 'JavaScript, API, CSS', 'weather.jpg', '#', 0),
        ]
        cursor.executemany('''
            INSERT INTO projects (title, description, technologies, image_url, project_link, is_special) 
            VALUES (?,?,?,?,?,?)
        ''', sample_projects)
    
    # Insert sample user for testing
    cursor.execute("SELECT COUNT(*) FROM users WHERE email='test@example.com'")
    if cursor.fetchone()[0] == 0:
        hashed_password = hashlib.sha256('password123'.encode()).hexdigest()
        cursor.execute('''
            INSERT INTO users (name, email, password, role) 
            VALUES (?, ?, ?, ?)
        ''', ('Test User', 'test@example.com', hashed_password, 'user'))
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

# ============================================
# PORTFOLIO WEBSITE ROUTES
# ============================================

@app.route('/')
def home():
    """Home page route"""
    return render_template('portfolio/index.html')

@app.route('/about')
def about():
    """About page route"""
    return render_template('portfolio/about.html')

@app.route('/projects')
def projects():
    """Projects page route"""
    conn = get_db_connection()
    projects_list = conn.execute('SELECT * FROM projects').fetchall()
    conn.close()
    return render_template('portfolio/projects.html', projects=projects_list)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    """Contact page with form handling"""
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        
        # Save to database
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO contacts (name, email, message)
            VALUES (?, ?, ?)
        ''', (name, email, message))
        conn.commit()
        conn.close()
        
        return render_template('portfolio/contact.html', message="✅ Thank you! Your message has been sent.")
    
    return render_template('portfolio/contact.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login route"""
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE email = ? AND password = ?', 
                          (email, hashed_password)).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            session['user_email'] = user['email']
            session['user_role'] = user['role']
            return redirect(url_for('dashboard'))
        else:
            return render_template('portfolio/login.html', error="❌ Invalid email or password!")
    
    return render_template('portfolio/login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration route"""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        conn = get_db_connection()
        try:
            conn.execute('''
                INSERT INTO users (name, email, password, role)
                VALUES (?, ?, ?, ?)
            ''', (name, email, hashed_password, 'user'))
            conn.commit()
            return render_template('portfolio/login.html', message="✅ Registration successful! Please login.")
        except sqlite3.IntegrityError:
            return render_template('portfolio/register.html', error="❌ Email already exists!")
        finally:
            conn.close()
    
    return render_template('portfolio/register.html')

@app.route('/dashboard')
def dashboard():
    """User dashboard - only accessible when logged in"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Get user's contact submissions (if any)
    user_contacts = conn.execute('SELECT * FROM contacts WHERE email = ? ORDER BY submitted_at DESC', 
                                (session['user_email'],)).fetchall()
    
    # Get all contacts (for admin - in this simple version, everyone can see)
    all_contacts = conn.execute('SELECT * FROM contacts ORDER BY submitted_at DESC LIMIT 10').fetchall()
    
    conn.close()
    
    return render_template('portfolio/dashboard.html', 
                         user=session,
                         user_contacts=user_contacts,
                         all_contacts=all_contacts)

@app.route('/logout')
def logout():
    """Logout route"""
    session.clear()
    return redirect(url_for('home'))

# ============================================
# SCHOOL MANAGEMENT SYSTEM ROUTES
# ============================================

@app.route('/school')
def school_home():
    """School home page"""
    return render_template('school/index.html')

@app.route('/school/about')
def school_about():
    """School about page"""
    return render_template('school/about.html')

@app.route('/school/services')
def school_services():
    """School services/academics page"""
    return render_template('school/services.html')

@app.route('/school/facilities')
def school_facilities():
    """School facilities/products page"""
    return render_template('school/facilities.html')

@app.route('/school/gallery')
def school_gallery():
    """School gallery page"""
    return render_template('school/gallery.html')

@app.route('/school/contact', methods=['GET', 'POST'])
def school_contact():
    """School contact page with form"""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form.get('phone', '')
        message = request.form['message']
        
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO school_contacts (name, email, phone, message)
            VALUES (?, ?, ?, ?)
        ''', (name, email, phone, message))
        conn.commit()
        conn.close()
        
        return render_template('school/contact.html', message="✅ Thank you! Your enquiry has been sent.")
    
    return render_template('school/contact.html')

@app.route('/school/login', methods=['GET', 'POST'])
def school_login():
    """School login page (separate from main login)"""
    if request.method == 'POST':
        # Simple school login logic
        email = request.form['email']
        password = request.form['password']
        
        # For demo purposes, accept any credentials
        if email and password:
            session['school_user'] = email
            return redirect(url_for('school_home'))
        else:
            return render_template('school/login.html', error="❌ Invalid credentials!")
    
    return render_template('school/login.html')

@app.route('/school/logout')
def school_logout():
    """School logout"""
    session.pop('school_user', None)
    return redirect(url_for('school_home'))

# ============================================
# API ROUTES (Optional)
# ============================================

@app.route('/api/projects')
def api_projects():
    """API endpoint to get projects as JSON"""
    conn = get_db_connection()
    projects = conn.execute('SELECT * FROM projects').fetchall()
    conn.close()
    
    projects_list = [dict(project) for project in projects]
    return jsonify(projects_list)

# ============================================
# MAIN ENTRY POINT
# ============================================

if __name__ == '__main__':
    init_database()
    print("\n" + "="*50)
    print("🚀 Starting Portfolio + School Management System")
    print("="*50)
    print("📱 Portfolio Website: http://localhost:5000")
    print("🏫 School Website: http://localhost:5000/school")
    print("🔑 Test Login: test@example.com / password123")
    print("="*50 + "\n")
    app.run(debug=True)