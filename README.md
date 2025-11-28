# 🎓 Distinctive Analytics - Learning Management System

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://python.org)
[![Django](https://img.shields.io/badge/Django-4.2+-green.svg)](https://djangoproject.com)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)](https://getbootstrap.com)
[![License](https://img.shields.io/badge/License-MIT-red.svg)](LICENSE)

## 🌟 Overview

**Distinctive Analytics** is a comprehensive Learning Management System (LMS) built with Django, featuring advanced coding challenges, quiz management, and multi-role user support. Perfect for educational institutions, coding bootcamps, and corporate training programs.

### ✨ Key Features

- 🏫 **Complete LMS**: User roles, course management, assessments
- 💻 **9 Coding Quizzes**: Python, SQL, JavaScript challenges  
- 🧩 **39 Code Challenges**: From beginner to advanced levels
- 🚀 **Monaco Editor**: Professional code editing experience
- 🔒 **Secure Code Execution**: SafeCodeExecutor for safe code evaluation
- 🌍 **Multi-language Support**: English, Spanish, French, Russian
- 📱 **Responsive Design**: Bootstrap 5 with mobile-first approach
- 🎨 **Clean UI**: Professional interface with simplified light theme

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Django 4.2+
- SQLite (default) or PostgreSQL/MySQL

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/distinctive-analytics-lms.git
cd distinctive-analytics-lms

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up database
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load demo quizzes (optional)
python create_advanced_quizzes.py

# Run development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to access your LMS!

## 📚 User Roles

### 👨‍💼 **Admin (Superuser)**
- Full system management
- User account creation
- Course and quiz management
- System monitoring and reports

### 👨‍🏫 **Lecturer**
- Course creation and management
- Student enrollment
- Quiz creation and grading
- Progress monitoring

### 👨‍🎓 **Student**  
- Course enrollment
- Quiz participation
- Progress tracking
- Result viewing

## 💻 Coding Challenges

### Available Quizzes:

#### 🐍 Python Quizzes (5 Quizzes, 21 Challenges)
- **Python Programming Fundamentals** (Easy) - 5 challenges
- **Advanced Python Programming** (Medium) - 3 challenges  
- **Advanced Python Programming Challenges** (Hard) - 4 challenges
- **Python Data Structures & Algorithms** (Medium) - 5 challenges
- **Practical Python Programming** (Medium) - 4 challenges

#### 🗃️ SQL Quizzes (3 Quizzes, 14 Challenges)
- **SQL Query Fundamentals** (Easy) - 6 challenges
- **Advanced SQL Database Queries** (Hard) - 5 challenges
- **SQL Reporting & Analytics** (Medium) - 3 challenges

#### 🌐 JavaScript Quiz (1 Quiz, 4 Challenges)
- **JavaScript Programming Basics** (Easy) - 4 challenges

## 🔧 Technical Stack

- **Backend**: Django 4.2+, Python 3.11
- **Database**: SQLite (default), PostgreSQL/MySQL support
- **Frontend**: Bootstrap 5.3, jQuery, FontAwesome 6.5
- **Code Editor**: Monaco Editor (VS Code editor in browser)
- **Code Execution**: Custom SafeCodeExecutor with sandboxing
- **Internationalization**: Django i18n with 4 language support

## 🌐 Deployment

### Heroku Deployment
```bash
# Install Heroku CLI, then:
heroku create your-app-name
heroku config:set DEBUG=False
heroku config:set SECRET_KEY=your-secret-key
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py collectstatic --noinput
```

### Other Platforms
- **PythonAnywhere**: Upload via Git, configure WSGI
- **DigitalOcean**: App Platform with GitHub integration
- **Railway**: One-command deployment with `railway up`

See [GITHUB_DEPLOYMENT_GUIDE.md](GITHUB_DEPLOYMENT_GUIDE.md) for detailed instructions.

## 🛡️ Security Features

- CSRF protection enabled
- SQL injection prevention  
- Secure code execution sandboxing
- User input validation
- Session security
- Email verification system

## 🌍 Internationalization

Supported languages:
- 🇺🇸 English (default)
- 🇪🇸 Spanish  
- 🇫🇷 French
- 🇷🇺 Russian

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎯 Roadmap

- [ ] Mobile app development
- [ ] Advanced analytics dashboard
- [ ] Integration with popular LTI tools
- [ ] Video conferencing integration
- [ ] Advanced plagiarism detection
- [ ] Automated code review system

## 📞 Support

- **Email**: support@distinctiveanalytics.com
- **Documentation**: [Wiki](../../wiki)
- **Issues**: [GitHub Issues](../../issues)

## 🙏 Acknowledgments

- Django community for the excellent framework
- Bootstrap team for the responsive UI framework  
- Monaco Editor team for the code editing experience
- All contributors and testers

---

**🎓 Distinctive Analytics - Empowering Education Through Technology**

*Built with ❤️ for educators and learners worldwide*
