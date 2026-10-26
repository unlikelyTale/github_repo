# Flask Backend (app.py)
from flask import Flask, render_template, jsonify, request, redirect, url_for
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from datetime import datetime

app = Flask(__name__)

# Database configuration
DATABASE_CONFIG = {
    'host': 'localhost',
    'database': 'employee_db',
    'user': 'postgres',
    'password': 'your_password',  # Change this to your PostgreSQL password
    'port': '5432'
}

def get_db_connection():
    """Create database connection"""
    try:
        conn = psycopg2.connect(**DATABASE_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def init_database():
    """Initialize database with sample data"""
    conn = get_db_connection()
    if conn:
        try:
            cur = conn.cursor()
            
            # Create employees table
            cur.execute('''
                CREATE TABLE IF NOT EXISTS employees (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    department VARCHAR(50) NOT NULL,
                    salary DECIMAL(10,2) NOT NULL,
                    hire_date DATE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Check if table is empty and insert sample data
            cur.execute('SELECT COUNT(*) FROM employees')
            count = cur.fetchone()[0]
            
            if count == 0:
                sample_data = [
                    ('John Doe', 'john.doe@company.com', 'Engineering', 75000.00, '2022-01-15'),
                    ('Jane Smith', 'jane.smith@company.com', 'Marketing', 65000.00, '2022-03-20'),
                    ('Mike Johnson', 'mike.j@company.com', 'Sales', 55000.00, '2021-11-10'),
                    ('Sarah Wilson', 'sarah.w@company.com', 'HR', 60000.00, '2022-02-05'),
                    ('David Brown', 'david.b@company.com', 'Engineering', 80000.00, '2021-09-12'),
                    ('Lisa Davis', 'lisa.d@company.com', 'Finance', 70000.00, '2022-04-18'),
                    ('Tom Anderson', 'tom.a@company.com', 'Sales', 58000.00, '2022-01-30'),
                    ('Emily Taylor', 'emily.t@company.com', 'Marketing', 62000.00, '2021-12-08')
                ]
                
                cur.executemany('''
                    INSERT INTO employees (name, email, department, salary, hire_date)
                    VALUES (%s, %s, %s, %s, %s)
                ''', sample_data)
            
            conn.commit()
            print("Database initialized successfully!")
            
        except psycopg2.Error as e:
            print(f"Error initializing database: {e}")
            conn.rollback()
        finally:
            cur.close()
            conn.close()

# Routes
@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/employees')
def get_employees():
    """API endpoint to get all employees"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('''
            SELECT id, name, email, department, salary, hire_date, 
                   TO_CHAR(hire_date, 'YYYY-MM-DD') as hire_date_formatted
            FROM employees 
            ORDER BY hire_date DESC
        ''')
        employees = cur.fetchall()
        
        # Convert to list of dicts for JSON serialization
        employees_list = []
        for emp in employees:
            emp_dict = dict(emp)
            # Convert date to string if needed
            if emp_dict['hire_date']:
                emp_dict['hire_date'] = emp_dict['hire_date'].strftime('%Y-%m-%d')
            employees_list.append(emp_dict)
        
        return jsonify(employees_list)
        
    except psycopg2.Error as e:
        return jsonify({'error': f'Database error: {str(e)}'}), 500
    finally:
        cur.close()
        conn.close()

@app.route('/api/employees/department/<department>')
def get_employees_by_department(department):
    """API endpoint to get employees by department"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cur = conn.cursor(cursor_factory=RealDictCursor)
        cur.execute('''
            SELECT id, name, email, department, salary, hire_date
            FROM employees 
            WHERE LOWER(department) = LOWER(%s)
            ORDER BY name
        ''', (department,))
        employees = cur.fetchall()
        
        employees_list = []
        for emp in employees:
            emp_dict = dict(emp)
            if emp_dict['hire_date']:
                emp_dict['hire_date'] = emp_dict['hire_date'].strftime('%Y-%m-%d')
            employees_list.append(emp_dict)
        
        return jsonify(employees_list)
        
    except psycopg2.Error as e:
        return jsonify({'error': f'Database error: {str(e)}'}), 500
    finally:
        cur.close()
        conn.close()

@app.route('/api/stats')
def get_stats():
    """API endpoint to get database statistics"""
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Get department statistics
        cur.execute('''
            SELECT 
                department,
                COUNT(*) as employee_count,
                AVG(salary) as avg_salary,
                MAX(salary) as max_salary,
                MIN(salary) as min_salary
            FROM employees 
            GROUP BY department
            ORDER BY employee_count DESC
        ''')
        dept_stats = cur.fetchall()
        
        # Get total statistics
        cur.execute('''
            SELECT 
                COUNT(*) as total_employees,
                AVG(salary) as overall_avg_salary,
                MAX(salary) as highest_salary,
                MIN(salary) as lowest_salary
            FROM employees
        ''')
        overall_stats = cur.fetchone()
        
        stats = {
            'department_stats': [dict(row) for row in dept_stats],
            'overall_stats': dict(overall_stats)
        }
        
        return jsonify(stats)
        
    except psycopg2.Error as e:
        return jsonify({'error': f'Database error: {str(e)}'}), 500
    finally:
        cur.close()
        conn.close()

@app.route('/api/employees', methods=['POST'])
def add_employee():
    """API endpoint to add new employee"""
    data = request.json
    conn = get_db_connection()
    if not conn:
        return jsonify({'error': 'Database connection failed'}), 500
    
    try:
        cur = conn.cursor()
        cur.execute('''
            INSERT INTO employees (name, email, department, salary, hire_date)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id
        ''', (data['name'], data['email'], data['department'], 
              data['salary'], data['hire_date']))
        
        employee_id = cur.fetchone()[0]
        conn.commit()
        
        return jsonify({'message': 'Employee added successfully', 'id': employee_id}), 201
        
    except psycopg2.Error as e:
        conn.rollback()
        return jsonify({'error': f'Database error: {str(e)}'}), 400
    finally:
        cur.close()
        conn.close()

if __name__ == '__main__':
    # Initialize database on startup
    init_database()
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)