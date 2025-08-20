![Group 23](https://github.com/user-attachments/assets/4e84251a-27b0-462b-bd5e-fb0bcadc4694)

### The world’s most high-end designed, lightweight, and feature-rich learning management system.

# DistinctiveAnalytics: Open source learning management system

DistinctiveAnalytics is an open source learning management system using Django web framework. You might want to develop a learning management system (also known as a school/college management system) for a school/college organization, or simply for the purpose of learning the tech stack and enhancing your portfolio. In either case, this project would be a great way to get started. The aim is to create the world's most lightweight yet feature-rich learning management system. However, this is not possible without your support, so please give it a star ⭐️.

_Documentation is under development_

Let's enhance the project by contributing! 👩‍💻👩‍💻

<img width="1440" alt="screenshot" src="https://github.com/user-attachments/assets/08644f49-6ae0-4695-86cc-afe331c6f61a">

## ✨ Latest Updates (August 2025)

### 🚀 **NEW: Interactive Coding Quiz System**

We've completely revamped the coding challenge system with powerful new features:

#### **🔧 Enhanced Code Editor**

- **CodeMirror Integration**: Professional code editor with syntax highlighting
- **Multi-language Support**: Python, SQL, JavaScript with proper syntax highlighting
- **Smart Fallback**: Automatic fallback to textarea if CodeMirror fails to load
- **Auto-save**: Code automatically saved to localStorage every 30 seconds
- **Real-time Execution**: Run code instantly and see results

#### **💾 SQL Database Initialization System**

- **Schema Text Setup**: Define database schema directly in admin interface
- **File Upload Support**: Upload .sql scripts for complex database setups
- **Sample Schemas**: Pre-built database schemas for common scenarios:
  - Student Management System
  - E-commerce Platform
  - Employee Database
  - Blog System
- **Secure Execution**: Isolated SQLite databases for each query execution
- **Database Validation**: Automatic schema validation and error reporting

#### **🎨 Improved User Interface**

- **Modern Design**: Clean, responsive interface with gradient backgrounds
- **Better Spacing**: Fixed CSS layout issues and improved spacing
- **Card-based Layout**: Beautiful quiz cards with hover effects
- **Mobile Responsive**: Optimized for all screen sizes
- **Progress Tracking**: Visual progress indicators and challenge navigation

#### **🔒 Enhanced Security**

- **Sandboxed Execution**: Code runs in isolated environment
- **Timeout Protection**: Automatic termination of long-running code
- **Dangerous Operation Blocking**: Prevents harmful SQL operations
- **Input Validation**: Comprehensive validation of user inputs

## Current features

### 🎓 **Learning Management System**

- **Dashboard**: School demographics and analytics. Restricted to only admins
- **News And Events**: All users can access this page
- **Student Management**: Admin manages students (Add, Update, Delete)
- **Lecturer Management**: Admin manages lecturers (Add, Update, Delete)
- **Course Management**: Students can Add and Drop courses
- **Grade Management**: Lecturers submit students' scores (Attendance, Mid exam, Final exam, assignment)
- **Automatic Calculations**: System calculates students' Total, average, point, and grades automatically
- **Grade Comments**: Grade comment for each student with **pass**, **fail**, or **pass with a warning**
- **Student Results**: Assessment and grade result pages for students
- **Session Management**: Session/year and semester management with assessment grouping
- **Course Materials**: Upload video and documentation for each course
- **PDF Generation**: PDF generator for students' registration slip and grade result
- **Access Control**: Page access restriction and permission management

### 📝 **Quiz System Features**

- **Quiz Results Storage**: Storing of quiz results under each user
- **Question Randomization**: Question order randomization for fair assessment
- **Score Tracking**: Previous quiz scores viewable on category page
- **Answer Reviews**: Correct answers shown after questions or at quiz end
- **Session Persistence**: Users can return to incomplete quizzes
- **Attempt Limitations**: Quiz can be limited to one attempt per user
- **Category Management**: Questions can be categorized for better organization
- **Progress Monitoring**: Success rate tracking for each category
- **Detailed Explanations**: Question explanations for learning enhancement
- **Pass/Fail Thresholds**: Configurable pass marks and custom messages
- **Permission System**: Custom permissions for viewing quiz results
- **Essay Questions**: Essay question support for comprehensive assessment
- **Marking Interface**: Dedicated marking page for essay questions with filtering

### 💻 **Coding Challenge Features**

- **Multi-language Support**: Python, SQL, JavaScript coding challenges
- **Real-time Execution**: Instant code execution with detailed output
- **Database Challenges**: SQL challenges with pre-configured databases
- **Challenge Navigation**: Easy navigation between coding challenges
- **Solution Validation**: Automatic solution checking and scoring
- **Code Persistence**: Auto-save functionality for user code
- **Progress Tracking**: Track completion status across challenges
- **Admin Interface**: Comprehensive admin tools for creating coding quizzes
- **Sample Data**: Pre-built database schemas and sample challenges
- **Secure Environment**: Sandboxed code execution for safety

# Quick note for future contributors

If you would like to contribute, simply begin by implementing one from the list in the `TODO.md` file.

# Requirements

> The following programs are required to run the project

- [Python 3.8+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)

# Installation

## Quick Start

1. **Clone the repository**

   ```bash
   git clone https://github.com/SkyCascade/DistinctiveAnalytics.git
   cd DistinctiveAnalytics
   ```

2. **Create and activate a virtual environment**

   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**

   ```bash
   # Copy the example environment file
   cp .env.example .env

   # Edit .env file with your configurations
   # At minimum, set a secure SECRET_KEY
   ```

5. **Database Setup**

   ```bash
   # Run migrations
   python manage.py migrate

   # Create a superuser account
   python manage.py createsuperuser

   # (Optional) Load sample data
   python manage.py loaddata sample_data.json
   ```

6. **Collect Static Files**

   ```bash
   python manage.py collectstatic --noinput
   ```

7. **Run the Development Server**

   ```bash
   python manage.py runserver
   ```

8. **Access the Application**

   Open your browser and navigate to: http://127.0.0.1:8000

## Production Deployment

For production deployment, please refer to the [Django deployment documentation](https://docs.djangoproject.com/en/4.0/howto/deployment/) and ensure you:

- Set `DEBUG=False` in your environment
- Configure a production database (PostgreSQL recommended)
- Set up proper static file serving
- Configure email settings
- Enable HTTPS
- Set secure headers

## Docker Deployment (Coming Soon)

Docker support is planned for a future release to simplify deployment.

## Security Considerations

⚠️ **IMPORTANT**: Before deploying to production, ensure you:

### Environment Variables

- **Generate a new SECRET_KEY**: Never use the default development key in production
- **Secure Email Credentials**: Use app passwords, not regular passwords
- **Database Security**: Use strong passwords and restrict network access
- **Environment Files**: Never commit `.env` files to version control

### Production Settings

- Set `DEBUG=False` in production
- Configure `ALLOWED_HOSTS` properly
- Enable HTTPS and security headers
- Use a production database (PostgreSQL recommended)
- Set up proper logging and monitoring

### Code Execution Security

- The coding quiz system uses sandboxed execution
- File system access is restricted
- Dangerous operations are blocked
- Code execution has timeout protection

For more details, see our [Security Policy](SECURITY.md).

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details on how to get started.

## Documentation

- [Security Policy](SECURITY.md)
- [Contributing Guidelines](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)

#### _Check [this page](https://adilmohak.github.io/dj-lms-starter/) for more insight and support._

# References

- Quiz part: https://github.com/tomwalker/django_quiz

#### Show your support by ⭐️ this project!
