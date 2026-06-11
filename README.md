# BizLaunch AI

A professional web-based AI wrapper application that helps students and entrepreneurs generate professional business proposals using OpenAI API.

## 📋 Project Overview

BizLaunch AI is a full-stack web application built with Flask, Bootstrap 5, and MySQL that leverages OpenAI's GPT API to generate comprehensive startup business proposals.

## 🎯 Features

- **User Authentication**: Secure registration and login with password hashing
- **AI-Powered Proposal Generator**: Generate professional business proposals in seconds
- **Proposal Management**: View, delete, and download proposal history
- **PDF Export**: Download proposals as professional PDF documents
- **Responsive Design**: Mobile-friendly modern UI with Bootstrap 5
- **Security**: CSRF protection, input validation, SQL injection prevention

## 🛠️ Technical Stack

**Backend:**
- Python 3.8+
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Werkzeug (password hashing)

**Frontend:**
- HTML5
- CSS3
- Bootstrap 5
- JavaScript (Vanilla)

**Database:**
- MySQL 8.0+

**AI Integration:**
- OpenAI API (GPT-3.5/GPT-4)

**PDF Generation:**
- ReportLab

## 📁 Project Structure

```
bizlaunch-ai/
├── app.py                    # Main Flask application
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (create locally)
├── .env.example              # Example environment variables
├── database.sql              # Database schema
├── README.md                 # This file
│
├── static/
│   ├── css/
│   │   └── style.css         # Custom styles
│   └── js/
│       └── app.js            # Frontend JavaScript
│
├── templates/
│   ├── base.html             # Base template
│   ├── index.html            # Landing page
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── dashboard.html        # User dashboard
│   ├── proposal_generator.html # Proposal generator
│   ├── proposal_history.html  # Proposal history
│   ├── proposal_view.html    # View single proposal
│   ├── profile.html          # User profile
│   ├── 404.html              # 404 error page
│   ├── 500.html              # 500 error page
│   └── 403.html              # 403 error page
│
├── models/
│   ├── __init__.py
│   ├── user.py              # User model
│   └── proposal.py          # Proposal model
│
└── routes/
    ├── __init__.py
    ├── auth.py              # Authentication routes
    ├── dashboard.py         # Dashboard routes
    └── proposal.py          # Proposal routes
```

## 🚀 Installation Guide

### Prerequisites

- Python 3.8 or higher
- MySQL Server 8.0 or higher
- pip (Python package manager)
- OpenAI API Key
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/Ghostthiam23/bizlaunch-ai.git
cd bizlaunch-ai
```

### Step 2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Setup MySQL Database

1. Open MySQL CLI or MySQL Workbench
2. Execute the database schema:

```bash
mysql -u root -p < database.sql
```

Or manually create the database:

```sql
CREATE DATABASE bizlaunch_ai;
USE bizlaunch_ai;

-- Users table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fullname VARCHAR(120) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Proposals table
CREATE TABLE proposals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    business_name VARCHAR(255) NOT NULL,
    product_description TEXT NOT NULL,
    target_market VARCHAR(255) NOT NULL,
    problem_solved TEXT NOT NULL,
    revenue_model VARCHAR(255) NOT NULL,
    budget DECIMAL(10, 2) NOT NULL,
    generated_proposal LONGTEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Create indexes
CREATE INDEX idx_user_proposals ON proposals(user_id);
CREATE INDEX idx_user_email ON users(email);
```

### Step 5: Configure Environment Variables

Create a `.env` file in the root directory (copy from `.env.example`):

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_APP=app.py

# Database Configuration
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=bizlaunch_ai

# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here

# Flask Secret Key (generate a new one)
SECRET_KEY=your_secret_key_here
```

**Generate a Secret Key:**

```python
import secrets
print(secrets.token_hex(16))
```

### Step 6: Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## 🔐 Security Considerations

1. **CSRF Protection**: All forms use Flask-WTF CSRF tokens
2. **Password Security**: Passwords are hashed using Werkzeug
3. **SQL Injection Prevention**: Using SQLAlchemy ORM with parameterized queries
4. **Input Validation**: All user inputs are validated on client and server side
5. **Environment Variables**: Sensitive data stored in `.env` file (never commit to Git)
6. **Session Management**: Secure session handling with Flask-Login

## 📝 Usage Guide

### 1. Register Account
- Navigate to `/register`
- Fill in fullname, email, and password
- Click "Register"

### 2. Login
- Navigate to `/login`
- Enter email and password
- Click "Login"

### 3. Generate Proposal
- Go to Dashboard
- Click "Generate New Proposal"
- Fill in business details:
  - Business Name
  - Product Description
  - Target Market
  - Problem Solved
  - Revenue Model
  - Budget
- Click "Generate Proposal with AI"
- Wait for AI to generate comprehensive proposal

### 4. Manage Proposals
- Go to "Proposal History"
- View all your generated proposals
- Click "View" to see full proposal
- Click "PDF" to download as PDF document
- Click "Delete" to remove proposal

## 🤖 AI Prompt Structure

The application generates proposals with these sections:

1. **Executive Summary**: Brief overview of the business idea
2. **Problem Statement**: The problem being addressed
3. **Proposed Solution**: How the business solves the problem
4. **Target Market**: Description of target customers
5. **Revenue Model**: How the business generates income
6. **Competitive Advantage**: What makes the business unique
7. **Risk Analysis**: Potential challenges and mitigation strategies
8. **Conclusion**: Summary and next steps

## 🎨 UI/UX Design

- **Color Scheme**:
  - Primary: Dark Blue (#1e3a8a)
  - Secondary: White (#ffffff)
  - Accent: Light Gray (#f3f4f6)

- **Typography**: Modern, clean fonts
- **Responsive**: Mobile, tablet, and desktop friendly
- **Framework**: Bootstrap 5
- **Accessibility**: WCAG 2.1 AA compliant

## 🐛 Troubleshooting

### Database Connection Error
```
Error: Can't connect to MySQL server
Solution: Check MySQL is running and credentials in .env are correct
```

### OpenAI API Error
```
Error: Invalid OpenAI API key
Solution: Verify API key is valid at https://platform.openai.com/account/api-keys
```

### ModuleNotFoundError
```
Error: No module named 'flask'
Solution: Run 'pip install -r requirements.txt' again
```

### Port 5000 Already in Use
```
Error: OSError: [Errno 48] Address already in use
Solution: Kill process or use different port
```

## 📚 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Landing page |
| POST | `/register` | User registration |
| GET | `/register` | Registration form |
| POST | `/login` | User login |
| GET | `/login` | Login form |
| GET | `/logout` | Logout user |
| GET | `/dashboard` | User dashboard |
| GET | `/dashboard/stats` | Dashboard statistics (JSON) |
| GET | `/dashboard/profile` | User profile |
| GET | `/proposal/new` | New proposal form |
| POST | `/proposal/generate` | Generate proposal |
| GET | `/proposal/history` | Proposal history |
| GET | `/proposal/<id>` | View proposal |
| POST | `/proposal/<id>/delete` | Delete proposal |
| GET | `/proposal/<id>/pdf` | Download PDF |
| GET | `/proposal/<id>/api` | Get proposal JSON |

## 🚢 Deployment

### Production Setup

1. Set `FLASK_ENV=production`
2. Use a production WSGI server (Gunicorn)
3. Setup SSL/TLS certificates
4. Use strong secret keys
5. Setup database backups
6. Configure logging

**Deployment with Gunicorn:**

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:create_app()
```

### Deploy to Heroku

```bash
heroku login
heroku create bizlaunch-ai
git push heroku main
heroku config:set FLASK_ENV=production
heroku run python
# In Python shell: from app import create_app, db
# db.create_all()
```

## 📦 Dependencies

See `requirements.txt` for complete list. Main packages:

- Flask 2.3.0+
- Flask-SQLAlchemy 3.0+
- Flask-Login 0.6+
- python-dotenv 1.0+
- openai 0.27+
- reportlab 4.0+
- mysql-connector-python 8.0+
- gunicorn 21.2+

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

MIT License - See LICENSE file for details

## 👨‍💻 Author

**Ghostthiam23**

## 🆘 Support

For issues, questions, or suggestions:
1. Open an issue on GitHub
2. Check existing documentation
3. Review troubleshooting section

## 🙏 Acknowledgments

- OpenAI for the GPT API
- Flask community for excellent framework
- Bootstrap team for CSS framework
- ReportLab for PDF generation

---

**Last Updated**: June 2026

**Status**: Production Ready ✅

**Repository**: https://github.com/Ghostthiam23/bizlaunch-ai
