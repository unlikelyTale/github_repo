# Flask + PostgreSQL Full-Stack Application Setup

## Prerequisites

1. **Python 3.7+** installed
2. **PostgreSQL** installed and running
3. **Git** (optional, for version control)

## Setup Instructions

### 1. Create Project Directory
```bash
mkdir flask-postgres-app
cd flask-postgres-app
```

### 2. Create Python Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Required Packages
Create a `requirements.txt` file:
```txt
Flask==2.3.3
psycopg2-binary==2.9.7
python-dotenv==1.0.0
```

Install packages:
```bash
pip install -r requirements.txt
```

### 4. Set Up PostgreSQL Database

#### Start PostgreSQL service:
```bash
# On Windows (if using PostgreSQL installer):
# PostgreSQL should start automatically

# On macOS (using Homebrew):
brew services start postgresql

# On Linux:
sudo systemctl start postgresql
```

#### Create Database:
```sql
-- Connect to PostgreSQL as superuser
psql -U postgres

-- Create database
CREATE DATABASE employee_db;

-- Create user (optional, or use existing postgres user)
CREATE USER flask_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE employee_db TO flask_user;

-- Exit psql
\q
```

### 5. Project Structure
Create the following directory structure:
```
flask-postgres-app/
├── app.py                 # Flask backend (main file)
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Frontend template
└── README.md             # This file
```

### 6. Configuration
Update the database configuration in `app.py`:
```python
DATABASE_CONFIG = {
    'host': 'localhost',
    'database': 'employee_db',
    'user': 'postgres',          # or 'flask_user'
    'password': 'your_password', # Your PostgreSQL password
    'port': '5432'
}
```

### 7. Run the Application
```bash
# Make sure virtual environment is activated
python app.py
```

The application will be available at: `http://localhost:5000`

## Features

### 🎯 Core Features
- **Employee Management**: View all employees with details
- **Department Filtering**: Filter employees by department
- **Statistics Dashboard**: View employee statistics and department breakdowns
- **Add New Employees**: Form to add new employee records
- **Responsive UI**: Modern, mobile-friendly interface

### 📊 API Endpoints
- `GET /` - Main application page
- `GET /api/employees` - Get all employees
- `GET /api/employees/department/<dept>` - Get employees by department
- `GET /api/stats` - Get employee statistics
- `POST /api/employees` - Add new employee

### 🎨 Frontend Features
- Modern gradient design with animations
- Interactive buttons and hover effects
- Real-time data loading with error handling
-