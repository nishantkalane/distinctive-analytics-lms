# Security Policy

## Supported Versions

We actively support the following versions of DistinctiveAnalytics:

| Version | Supported          |
| ------- | ------------------ |
| 2.x.x   | :white_check_mark: |
| 1.x.x   | :x:                |

## Reporting a Vulnerability

We take security vulnerabilities seriously. If you discover a security vulnerability in DistinctiveAnalytics, please follow these steps:

### 1. **Do Not** Create a Public Issue

Please do not report security vulnerabilities through public GitHub issues, discussions, or pull requests.

### 2. Report Privately

Send an email to **security@distinctiveanalytics.dev** (or create a private security advisory) with the following information:

- Type of vulnerability
- Full paths of source file(s) related to the vulnerability
- Step-by-step instructions to reproduce the vulnerability
- Proof-of-concept or exploit code (if possible)
- Impact of the vulnerability

### 3. What to Expect

- **Initial Response**: We will acknowledge receipt of your vulnerability report within 48 hours
- **Assessment**: We will assess the vulnerability and determine its severity within 5 business days
- **Updates**: We will keep you informed of our progress towards resolving the vulnerability
- **Resolution**: We aim to resolve critical vulnerabilities within 90 days

### 4. Recognition

We appreciate security researchers who help keep DistinctiveAnalytics secure. With your permission, we will:

- Credit you in our security advisory
- Add you to our security researchers hall of fame (if you'd like)

## Security Best Practices

When deploying DistinctiveAnalytics in production:

1. **Environment Variables**: Always use environment variables for sensitive configuration
2. **HTTPS**: Use HTTPS in production environments
3. **Database Security**: Secure your database with proper authentication and network restrictions
4. **Regular Updates**: Keep Django and all dependencies updated
5. **Secure Headers**: Enable security headers (HSTS, CSP, etc.)
6. **User Input**: Validate and sanitize all user inputs
7. **File Uploads**: Implement proper file upload validation and storage

## Security Features

DistinctiveAnalytics includes several built-in security features:

- **Code Execution Sandboxing**: Isolated execution environment for user code
- **SQL Injection Protection**: Django ORM provides protection against SQL injection
- **CSRF Protection**: Built-in CSRF protection for forms
- **XSS Protection**: Template auto-escaping prevents XSS attacks
- **Authentication**: Secure user authentication and session management
- **Permission System**: Role-based access control

Thank you for helping keep DistinctiveAnalytics and our users safe!
