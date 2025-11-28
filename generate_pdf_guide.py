#!/usr/bin/env python3
"""
PDF Documentation Generator for Distinctive Analytics Safety System
=====================================================

Generates a comprehensive PDF guide for the safety system.
"""

import os
import sys
from datetime import datetime
from pathlib import Path

def generate_pdf_content():
    """Generate PDF content in HTML format for conversion"""
    
    content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Distinctive Analytics Safety System - User Guide</title>
    <style>
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            line-height: 1.6;
            margin: 40px;
            color: #333;
        }}
        
        .header {{
            text-align: center;
            border-bottom: 3px solid #007acc;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }}
        
        .header h1 {{
            color: #007acc;
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header .subtitle {{
            color: #666;
            font-size: 1.2em;
            font-style: italic;
        }}
        
        .confidential {{
            background: #ffe6e6;
            border: 2px solid #ff4444;
            padding: 15px;
            margin: 20px 0;
            border-radius: 8px;
            text-align: center;
            font-weight: bold;
            color: #cc0000;
        }}
        
        .section {{
            margin: 30px 0;
        }}
        
        .section h2 {{
            color: #007acc;
            border-bottom: 2px solid #007acc;
            padding-bottom: 5px;
            font-size: 1.8em;
        }}
        
        .section h3 {{
            color: #0066aa;
            font-size: 1.4em;
            margin-top: 25px;
        }}
        
        .step {{
            background: #f8f9fa;
            border-left: 4px solid #007acc;
            padding: 15px;
            margin: 15px 0;
            border-radius: 0 8px 8px 0;
        }}
        
        .step-number {{
            background: #007acc;
            color: white;
            width: 30px;
            height: 30px;
            border-radius: 50%;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            margin-right: 15px;
        }}
        
        .command {{
            background: #2d3748;
            color: #e2e8f0;
            padding: 12px;
            border-radius: 6px;
            font-family: 'Courier New', monospace;
            margin: 10px 0;
            overflow-x: auto;
        }}
        
        .warning {{
            background: #fff3cd;
            border: 1px solid #ffeaa7;
            color: #856404;
            padding: 12px;
            border-radius: 6px;
            margin: 10px 0;
        }}
        
        .success {{
            background: #d4edda;
            border: 1px solid #c3e6cb;
            color: #155724;
            padding: 12px;
            border-radius: 6px;
            margin: 10px 0;
        }}
        
        .info {{
            background: #d1ecf1;
            border: 1px solid #bee5eb;
            color: #0c5460;
            padding: 12px;
            border-radius: 6px;
            margin: 10px 0;
        }}
        
        .feature-list {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            margin: 15px 0;
        }}
        
        .feature-list ul {{
            margin: 0;
            padding-left: 20px;
        }}
        
        .feature-list li {{
            margin: 8px 0;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
            background: white;
        }}
        
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        
        th {{
            background: #007acc;
            color: white;
            font-weight: bold;
        }}
        
        .footer {{
            margin-top: 50px;
            border-top: 2px solid #007acc;
            padding-top: 20px;
            text-align: center;
            color: #666;
            font-size: 0.9em;
        }}
        
        @media print {{
            body {{ margin: 20px; }}
            .header {{ page-break-after: avoid; }}
            .section {{ page-break-inside: avoid; }}
            .step {{ page-break-inside: avoid; }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🛡️ Distinctive Analytics Safety System</h1>
        <div class="subtitle">Comprehensive User Guide & Reference Manual</div>
        <div style="margin-top: 15px; color: #666;">
            Version 1.0 | Generated: {datetime.now().strftime('%B %d, %Y')}
        </div>
    </div>

    <div class="confidential">
        🔒 CONFIDENTIAL DOCUMENT - AUTHORIZED PERSONNEL ONLY
        <br>This document contains sensitive security information. Do not distribute.
    </div>

    <div class="section">
        <h2>📋 Table of Contents</h2>
        <ol>
            <li><a href="#overview">System Overview</a></li>
            <li><a href="#setup">Initial Setup Process</a></li>
            <li><a href="#authentication">Authentication Procedures</a></li>
            <li><a href="#maintenance">Maintenance Operations</a></li>
            <li><a href="#emergency">Emergency Procedures</a></li>
            <li><a href="#monitoring">System Monitoring</a></li>
            <li><a href="#security">Security Features</a></li>
            <li><a href="#troubleshooting">Troubleshooting Guide</a></li>
            <li><a href="#reference">Command Reference</a></li>
        </ol>
    </div>

    <div class="section" id="overview">
        <h2>🛡️ System Overview</h2>
        
        <p>The Distinctive Analytics Safety System provides enterprise-grade security and maintenance controls for your Learning Management System. This system enables authorized administrators to:</p>
        
        <div class="feature-list">
            <ul>
                <li><strong>Control System Access:</strong> Enable/disable the entire LMS when needed</li>
                <li><strong>Scheduled Maintenance:</strong> Professional maintenance mode with user notifications</li>
                <li><strong>Emergency Shutdown:</strong> Immediate system lockdown for security incidents</li>
                <li><strong>Secure Authentication:</strong> Password-protected access with session management</li>
                <li><strong>Comprehensive Logging:</strong> Full audit trail of all system operations</li>
                <li><strong>Stealth Operation:</strong> Hidden from regular users to maintain operational security</li>
            </ul>
        </div>

        <div class="warning">
            <strong>⚠️ Important:</strong> This system can completely disable your LMS. Only trained administrators should have access to these procedures.
        </div>
    </div>

    <div class="section" id="setup">
        <h2>🚀 Initial Setup Process</h2>
        
        <h3>Step-by-Step Setup</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Navigate to LMS Directory</strong>
            <div class="command">cd C:\\Users\\user\\Desktop\\Distinctive Analyticsmain\\Distinctive Analytics-main</div>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Activate Python Environment</strong>
            <div class="command">.venv\\Scripts\\activate</div>
        </div>

        <div class="step">
            <span class="step-number">3</span>
            <strong>Test System Components</strong>
            <div class="command">python test_safety_setup.py</div>
            <div class="info">This verifies all system components are properly installed.</div>
        </div>

        <div class="step">
            <span class="step-number">4</span>
            <strong>Configure Password Protection</strong>
            <div class="command">python safety_cli.py setup</div>
            <div class="warning">
                <strong>Password Requirements:</strong>
                <ul>
                    <li>Minimum 8 characters</li>
                    <li>Must include special characters: !@#$%^&*()_+-=[]{{}}|;:,.<>?</li>
                    <li>Case sensitive</li>
                    <li>No dictionary words recommended</li>
                </ul>
            </div>
        </div>

        <div class="step">
            <span class="step-number">5</span>
            <strong>Verify Setup</strong>
            <div class="command">python safety_cli.py status</div>
            <div class="success">You should see "✅ STATUS: OPERATIONAL" and "🔐 AUTH: READY"</div>
        </div>
    </div>

    <div class="section" id="authentication">
        <h2>🔐 Authentication Procedures</h2>
        
        <h3>Login Process</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Initiate Authentication</strong>
            <div class="command">python safety_cli.py login</div>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Enter Password</strong>
            <p>Enter your configured password when prompted. The password input will be hidden.</p>
        </div>

        <div class="step">
            <span class="step-number">3</span>
            <strong>Save Session Token</strong>
            <p>Upon successful authentication, you'll receive a session token. <strong>Save this token</strong> - you'll need it for all operations.</p>
            <div class="info">Session tokens are valid for 30 minutes and extend automatically with activity.</div>
        </div>

        <h3>Security Features</h3>
        
        <table>
            <tr>
                <th>Feature</th>
                <th>Setting</th>
                <th>Description</th>
            </tr>
            <tr>
                <td>Failed Attempts</td>
                <td>3 maximum</td>
                <td>Account locks after 3 failed attempts</td>
            </tr>
            <tr>
                <td>Lockout Duration</td>
                <td>15 minutes</td>
                <td>Automatic unlock after timeout</td>
            </tr>
            <tr>
                <td>Session Timeout</td>
                <td>30 minutes</td>
                <td>Extends with activity</td>
            </tr>
            <tr>
                <td>Max Sessions</td>
                <td>3 per user</td>
                <td>Multiple concurrent sessions allowed</td>
            </tr>
            <tr>
                <td>Password Expiry</td>
                <td>90 days</td>
                <td>Regular rotation required</td>
            </tr>
        </table>
    </div>

    <div class="section" id="maintenance">
        <h2>🔧 Maintenance Operations</h2>
        
        <h3>Enabling Maintenance Mode</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Authenticate First</strong>
            <div class="command">python safety_cli.py login</div>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Enable Maintenance Mode</strong>
            <div class="command">python safety_cli.py maintenance "Database upgrade - 2 hours estimated"</div>
            <div class="info">Always provide a clear reason for maintenance. This is shown to users.</div>
        </div>

        <div class="step">
            <span class="step-number">3</span>
            <strong>Verify Maintenance Active</strong>
            <div class="command">python safety_cli.py status</div>
            <div class="success">You should see "🔧 STATUS: MAINTENANCE MODE"</div>
        </div>

        <h3>What Happens During Maintenance</h3>
        
        <div class="feature-list">
            <ul>
                <li><strong>User Access:</strong> All regular users are blocked</li>
                <li><strong>Admin Access:</strong> Superusers can still access the system</li>
                <li><strong>Professional Page:</strong> Users see a styled maintenance page with your reason</li>
                <li><strong>Static Files:</strong> CSS, JS, and images continue to work</li>
                <li><strong>Logging:</strong> All access attempts are logged</li>
            </ul>
        </div>

        <h3>Restoring Normal Operation</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Complete Maintenance Tasks</strong>
            <p>Finish all maintenance work while system is in maintenance mode.</p>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Restore System</strong>
            <div class="command">python safety_cli.py restore</div>
        </div>

        <div class="step">
            <span class="step-number">3</span>
            <strong>Verify Restoration</strong>
            <div class="command">python safety_cli.py status</div>
            <div class="success">You should see "✅ STATUS: OPERATIONAL"</div>
        </div>
    </div>

    <div class="section" id="emergency">
        <h2>🚨 Emergency Procedures</h2>
        
        <h3>When to Use Emergency Shutdown</h3>
        
        <div class="warning">
            <strong>Use emergency shutdown for:</strong>
            <ul>
                <li>Security breaches or unauthorized access</li>
                <li>Critical system vulnerabilities discovered</li>
                <li>Data integrity issues</li>
                <li>Legal compliance requirements</li>
                <li>Infrastructure failures</li>
            </ul>
        </div>

        <h3>Emergency Shutdown Process</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Immediate Authentication</strong>
            <div class="command">python safety_cli.py login</div>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Activate Emergency Shutdown</strong>
            <div class="command">python safety_cli.py emergency "Security breach - unauthorized access detected"</div>
            <div class="warning">You must type 'CONFIRM' when prompted to proceed.</div>
        </div>

        <div class="step">
            <span class="step-number">3</span>
            <strong>System Locked Down</strong>
            <p>The system is now completely locked. <strong>NO ONE</strong> can access it, including admins.</p>
        </div>

        <h3>Emergency Recovery</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Resolve the Issue</strong>
            <p>Address the security incident or emergency situation completely.</p>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Authenticate and Restore</strong>
            <div class="command">python safety_cli.py login</div>
            <div class="command">python safety_cli.py restore</div>
        </div>

        <div class="step">
            <span class="step-number">3</span>
            <strong>Post-Incident Review</strong>
            <div class="command">python safety_cli.py dashboard</div>
            <p>Review logs and event timeline for incident analysis.</p>
        </div>
    </div>

    <div class="section" id="monitoring">
        <h2>📊 System Monitoring</h2>
        
        <h3>Status Monitoring</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Quick Status Check</strong>
            <div class="command">python safety_cli.py status</div>
            <p><em>No authentication required for status checks</em></p>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Comprehensive Dashboard</strong>
            <div class="command">python safety_cli.py dashboard</div>
            <p><em>Authentication required - shows detailed system information</em></p>
        </div>

        <h3>Dashboard Information</h3>
        
        <div class="feature-list">
            <ul>
                <li><strong>System Status:</strong> Current operational state</li>
                <li><strong>Event Summary:</strong> Last 24 hours of activity</li>
                <li><strong>Authentication Status:</strong> Login attempts and sessions</li>
                <li><strong>Configuration:</strong> Current system settings</li>
                <li><strong>File Locations:</strong> Log files and system files</li>
            </ul>
        </div>

        <h3>Log Files</h3>
        
        <table>
            <tr>
                <th>File</th>
                <th>Purpose</th>
                <th>Location</th>
            </tr>
            <tr>
                <td>safety.log</td>
                <td>General system log</td>
                <td>safety_system/safety.log</td>
            </tr>
            <tr>
                <td>events.jsonl</td>
                <td>Structured event data</td>
                <td>safety_system/events.jsonl</td>
            </tr>
            <tr>
                <td>status.json</td>
                <td>Current system status</td>
                <td>safety_system/status.json</td>
            </tr>
            <tr>
                <td>config.json</td>
                <td>System configuration</td>
                <td>safety_system/config.json</td>
            </tr>
        </table>
    </div>

    <div class="section" id="security">
        <h2>🔒 Security Features</h2>
        
        <h3>Password Security</h3>
        <div class="feature-list">
            <ul>
                <li><strong>Hashing:</strong> SHA-256 with 10,000 iterations</li>
                <li><strong>Salt:</strong> 32-byte cryptographically secure salt</li>
                <li><strong>Storage:</strong> Secure file with restricted permissions</li>
                <li><strong>Expiry:</strong> 90-day automatic expiration</li>
            </ul>
        </div>

        <h3>Session Security</h3>
        <div class="feature-list">
            <ul>
                <li><strong>Tokens:</strong> 32-byte URL-safe random tokens</li>
                <li><strong>Timeout:</strong> 30-minute inactivity timeout</li>
                <li><strong>Extension:</strong> Automatic extension on activity</li>
                <li><strong>Limits:</strong> Maximum 3 concurrent sessions</li>
            </ul>
        </div>

        <h3>System Security</h3>
        <div class="feature-list">
            <ul>
                <li><strong>File Protection:</strong> System files hidden from web access</li>
                <li><strong>Middleware Integration:</strong> Automatic Django enforcement</li>
                <li><strong>Stealth Operation:</strong> No visible interface in LMS</li>
                <li><strong>Audit Trail:</strong> Comprehensive logging of all actions</li>
            </ul>
        </div>
    </div>

    <div class="section" id="troubleshooting">
        <h2>🔧 Troubleshooting Guide</h2>
        
        <h3>Common Issues and Solutions</h3>
        
        <table>
            <tr>
                <th>Issue</th>
                <th>Cause</th>
                <th>Solution</th>
            </tr>
            <tr>
                <td>"Authentication not configured"</td>
                <td>No password set</td>
                <td><code>python safety_cli.py setup</code></td>
            </tr>
            <tr>
                <td>"Session expired"</td>
                <td>30-minute timeout reached</td>
                <td><code>python safety_cli.py login</code></td>
            </tr>
            <tr>
                <td>"Account locked"</td>
                <td>3 failed login attempts</td>
                <td>Wait 15 minutes or reset</td>
            </tr>
            <tr>
                <td>"Password expired"</td>
                <td>90-day expiry reached</td>
                <td><code>python safety_cli.py reset</code></td>
            </tr>
            <tr>
                <td>System stuck in maintenance</td>
                <td>Process interrupted</td>
                <td><code>python safety_cli.py restore</code></td>
            </tr>
        </table>

        <h3>Emergency Recovery</h3>
        
        <div class="warning">
            <strong>Manual File Removal (Emergency Only):</strong>
            <div class="command">
            del MAINTENANCE_MODE<br>
            del EMERGENCY_LOCK
            </div>
            <p>Use only if CLI commands fail completely.</p>
        </div>

        <h3>Password Management</h3>
        
        <div class="step">
            <span class="step-number">1</span>
            <strong>Change Password</strong>
            <div class="command">python safety_cli.py change-password</div>
        </div>

        <div class="step">
            <span class="step-number">2</span>
            <strong>Reset Authentication</strong>
            <div class="command">python safety_cli.py reset</div>
            <div class="warning">This removes ALL password protection!</div>
        </div>
    </div>

    <div class="section" id="reference">
        <h2>📖 Command Reference</h2>
        
        <h3>All Available Commands</h3>
        
        <table>
            <tr>
                <th>Command</th>
                <th>Authentication</th>
                <th>Description</th>
            </tr>
            <tr>
                <td><code>setup</code></td>
                <td>None</td>
                <td>Initial password configuration</td>
            </tr>
            <tr>
                <td><code>login</code></td>
                <td>Password</td>
                <td>Authenticate and get session token</td>
            </tr>
            <tr>
                <td><code>status</code></td>
                <td>None</td>
                <td>Check system operational status</td>
            </tr>
            <tr>
                <td><code>maintenance [reason]</code></td>
                <td>Session</td>
                <td>Enable maintenance mode</td>
            </tr>
            <tr>
                <td><code>emergency [reason]</code></td>
                <td>Session</td>
                <td>Emergency system shutdown</td>
            </tr>
            <tr>
                <td><code>restore</code></td>
                <td>Session</td>
                <td>Restore normal operation</td>
            </tr>
            <tr>
                <td><code>dashboard</code></td>
                <td>Session</td>
                <td>Comprehensive system dashboard</td>
            </tr>
            <tr>
                <td><code>change-password</code></td>
                <td>Session</td>
                <td>Change current password</td>
            </tr>
            <tr>
                <td><code>reset</code></td>
                <td>None</td>
                <td>Reset authentication system</td>
            </tr>
            <tr>
                <td><code>help</code></td>
                <td>None</td>
                <td>Show command help</td>
            </tr>
        </table>

        <h3>Example Command Sequences</h3>
        
        <div class="step">
            <strong>Scheduled Maintenance Workflow:</strong>
            <div class="command">
            python safety_cli.py login<br>
            python safety_cli.py maintenance "Server updates - 30 minutes"<br>
            # ... perform maintenance ...<br>
            python safety_cli.py restore
            </div>
        </div>

        <div class="step">
            <strong>Emergency Response Workflow:</strong>
            <div class="command">
            python safety_cli.py login<br>
            python safety_cli.py emergency "Security incident"<br>
            # ... resolve issue ...<br>
            python safety_cli.py restore<br>
            python safety_cli.py dashboard
            </div>
        </div>

        <div class="step">
            <strong>Password Management:</strong>
            <div class="command">
            python safety_cli.py change-password<br>
            # or for complete reset:<br>
            python safety_cli.py reset<br>
            python safety_cli.py setup
            </div>
        </div>
    </div>

    <div class="footer">
        <p><strong>Distinctive Analytics Safety System v1.0</strong></p>
        <p>Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
        <p>🔒 <strong>CONFIDENTIAL:</strong> This document contains sensitive security information.</p>
        <p>For support: admin@distinctiveanalytics.com | Emergency Contact: System Administrator</p>
    </div>
</body>
</html>
"""
    
    return content

def create_pdf_guide():
    """Create the PDF guide"""
    
    print("📄 Generating Distinctive Analytics Safety System PDF Guide...")
    
    # Generate HTML content
    html_content = generate_pdf_content()
    
    # Save HTML file
    html_file = Path("Distinctive Analytics_Safety_System_Guide.html")
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ HTML guide created: {{html_file}}")
    
    # Try to convert to PDF using available tools
    pdf_file = "Distinctive Analytics_Safety_System_Guide.pdf"
    
    try:
        # Try weasyprint first
        import weasyprint
        weasyprint.HTML(filename=str(html_file)).write_pdf(pdf_file)
        print(f"✅ PDF generated using WeasyPrint: {{pdf_file}}")
        return True
    except ImportError:
        pass
    
    try:
        # Try pdfkit (requires wkhtmltopdf)
        import pdfkit
        pdfkit.from_file(str(html_file), pdf_file)
        print(f"✅ PDF generated using pdfkit: {{pdf_file}}")
        return True
    except ImportError:
        pass
    
    # If no PDF tools available, provide instructions
    print("⚠️  PDF conversion tools not available.")
    print("📄 HTML guide created successfully!")
    print()
    print("🔧 To convert to PDF:")
    print("   Option 1: Install WeasyPrint:")
    print("            pip install weasyprint")
    print("            python generate_pdf_guide.py")
    print()
    print("   Option 2: Open Distinctive Analytics_Safety_System_Guide.html in browser")
    print("            Use 'Print' -> 'Save as PDF'")
    print()
    print("   Option 3: Use online HTML to PDF converter")
    
    return False

if __name__ == "__main__":
    create_pdf_guide()