# Distinctive Analytics Safety System Documentation

## 🛡️ Overview

The Distinctive Analytics Safety System is a comprehensive security and maintenance control system that provides:

- **Password-protected access** to critical system operations
- **Maintenance mode** for scheduled downtime
- **Emergency shutdown** capabilities for security incidents
- **Session-based authentication** with timeout and lockout protection
- **Comprehensive logging** and audit trails
- **Django middleware integration** for automatic enforcement

## 📁 Structure

```
Distinctive Analytics-main/
├── safety_cli.py              # Main command-line interface
├── safety_system/             # Core safety system package
│   ├── __init__.py            # Package initialization
│   ├── config.py              # Configuration management
│   ├── auth.py                # Authentication system
│   ├── controller.py          # Main operations controller
│   └── logger.py              # Logging and audit system
├── core/middleware.py          # Django middleware integration
├── test_safety_setup.py       # Setup testing script
└── maintenance_mode.py         # Legacy compatibility script
```

## 🚀 Quick Start Guide

### 1. Initial Setup

```bash
# Set up password protection
python safety_cli.py setup

# Password requirements:
# - Minimum 8 characters
# - Must contain special characters (!@#$%^&*()_+-=[]{}|;:,.<>?)
```

### 2. Authentication

```bash
# Login and get session token
python safety_cli.py login

# Session features:
# - 30-minute timeout (configurable)
# - Maximum 3 sessions per user
# - Automatic extension on activity
```

### 3. Basic Operations

```bash
# Check system status (no authentication required)
python safety_cli.py status

# View comprehensive dashboard
python safety_cli.py dashboard
```

## 🛠️ Maintenance Operations

### Enable Maintenance Mode

```bash
# With reason
python safety_cli.py maintenance "Database upgrade"

# Interactive prompt for reason
python safety_cli.py maintenance
```

**Effects:**

- Blocks all user access to LMS
- Shows professional maintenance page
- Allows admin bypass (superusers)
- Logs all access attempts

### Restore Normal Operation

```bash
python safety_cli.py restore
```

## 🚨 Emergency Operations

### Emergency Shutdown

```bash
# Critical security incidents
python safety_cli.py emergency "Security breach detected"

# Requires CONFIRM confirmation
```

**Effects:**

- Complete system lockdown
- Creates emergency lock file
- Blocks ALL access (including admins)
- Requires manual restoration

### Restore from Emergency

```bash
python safety_cli.py restore
```

## 🔐 Security Features

### Password Requirements

- **Minimum length:** 8 characters
- **Special characters:** Required (!@#$%^&\*()\_+-=[]{}|;:,.<>?)
- **Expiry:** 90 days (configurable)
- **Hashing:** SHA-256 with 10,000 iterations + salt

### Failed Attempt Protection

- **Maximum attempts:** 3 (configurable)
- **Lockout duration:** 15 minutes (configurable)
- **Automatic unlock:** After timeout expires

### Session Management

- **Timeout:** 30 minutes (configurable)
- **Maximum sessions:** 3 per user (configurable)
- **Activity extension:** Automatic on valid operations
- **Secure tokens:** 32-byte URL-safe random tokens

## 📊 Monitoring & Logging

### Event Types Logged

- Authentication attempts (success/failure)
- Maintenance mode activation/deactivation
- Emergency shutdown activation/restoration
- Password changes and resets
- Session creation/expiration

### Log Files

- **Main log:** `safety_system/safety.log`
- **Structured events:** `safety_system/events.jsonl`
- **Configuration:** `safety_system/config.json`
- **Status:** `safety_system/status.json`

### Dashboard Information

```bash
python safety_cli.py dashboard
```

Shows:

- Current system status
- Event summary (24 hours)
- Authentication status
- Active sessions
- Configuration details

## 🔧 Configuration

### Default Settings

```json
{
  "settings": {
    "max_failed_attempts": 3,
    "lockout_duration_minutes": 15,
    "session_timeout_minutes": 30,
    "require_reason": true,
    "log_all_attempts": true,
    "admin_bypass_enabled": true,
    "emergency_contact": "admin@distinctiveanalytics.com"
  },
  "security": {
    "password_min_length": 8,
    "require_special_chars": true,
    "password_expiry_days": 90,
    "max_sessions": 3
  }
}
```

### File Locations

- **Config file:** `safety_system/config.json`
- **Password hash:** `safety_system/.auth` (secure permissions)
- **Maintenance flag:** `MAINTENANCE_MODE`
- **Emergency flag:** `EMERGENCY_LOCK`

## 🌐 Django Integration

### Middleware

The system includes Django middleware (`core.middleware.MaintenanceModeMiddleware`) that:

- Automatically checks for maintenance/emergency modes
- Blocks user access when system is disabled
- Shows professional maintenance pages
- Allows admin bypass for superusers
- Logs access attempts during maintenance

### Middleware Features

- **Admin bypass:** Superusers can access during maintenance
- **Static file handling:** CSS/JS/images still served
- **Custom templates:** Professional maintenance pages
- **Automatic logging:** Access attempts logged

## 🔄 Workflow Examples

### Scheduled Maintenance

```bash
# 1. Setup (first time only)
python safety_cli.py setup

# 2. Authenticate
python safety_cli.py login

# 3. Enable maintenance
python safety_cli.py maintenance "Server update - 2 hours downtime"

# 4. Perform maintenance tasks...

# 5. Restore service
python safety_cli.py restore
```

### Security Incident Response

```bash
# 1. Emergency shutdown
python safety_cli.py emergency "Unauthorized access detected"

# 2. Investigate and resolve...

# 3. Restore when safe
python safety_cli.py restore
```

### Password Management

```bash
# Change password
python safety_cli.py change-password

# Reset authentication (removes password)
python safety_cli.py reset
```

## 🛡️ Best Practices

### Security

1. **Strong passwords:** Use complex passwords with special characters
2. **Regular rotation:** Change passwords every 90 days
3. **Secure storage:** Never share session tokens
4. **Monitor logs:** Review authentication attempts regularly
5. **Emergency preparation:** Document emergency procedures

### Operations

1. **Reason documentation:** Always provide clear maintenance reasons
2. **User communication:** Notify users before maintenance
3. **Testing:** Test maintenance mode in development first
4. **Backup sessions:** Keep multiple session tokens for team access
5. **Log monitoring:** Review safety system logs regularly

### Maintenance Planning

1. **Schedule windows:** Plan maintenance during low usage
2. **User notification:** Announce maintenance in advance
3. **Rollback plan:** Have restoration procedures ready
4. **Team coordination:** Ensure multiple team members have access
5. **Testing verification:** Verify system functionality after restoration

## 🔍 Troubleshooting

### Common Issues

**"Authentication not configured"**

- Run `python safety_cli.py setup` first

**"Session expired"**

- Run `python safety_cli.py login` to get new session

**"Account locked"**

- Wait 15 minutes or reset authentication

**"Password expired"**

- Use `python safety_cli.py reset` and reconfigure

### Log Analysis

```bash
# View recent events
python safety_cli.py dashboard

# Check log files
cat safety_system/safety.log
cat safety_system/events.jsonl
```

### Recovery Procedures

**Lost Password:**

```bash
python safety_cli.py reset
python safety_cli.py setup
```

**System Stuck in Maintenance:**

```bash
# Manual file removal (emergency only)
rm MAINTENANCE_MODE
rm EMERGENCY_LOCK
```

**Corrupted Configuration:**

```bash
rm -rf safety_system/
python test_safety_setup.py
python safety_cli.py setup
```

## 📞 Support

For technical support or security incidents:

- **Email:** admin@distinctiveanalytics.com
- **Emergency:** Use emergency shutdown procedures
- **Documentation:** Refer to this guide and log files
- **Recovery:** Follow troubleshooting procedures above

---

**Version:** 1.0.0  
**Author:** Distinctive Analytics Development Team  
**Last Updated:** November 2025
