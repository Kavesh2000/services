# Onit Microfinance Bank - Support Ticket Management System
## Implementation Complete ✓

---

## 📋 Project Overview

A professional, modern REST API and web application for managing customer support tickets at Onit Microfinance Bank. Built with Python Flask, SQLite, and a responsive HTML/CSS/JavaScript interface.

**Live URL:** `http://localhost:5000`

---

## 🎯 All Requirements Implemented

### 1. ✅ Unique Ticket ID Generation
- **Format:** `TCK-YYYYMMDD-XXXX`
- **Example:** `TCK-20260129-A3X2`
- **Implementation:** `generate_ticket_id()` function in `app.py`
- **Method:** Combines current date (YYYYMMDD) with first 4 characters of UUID

### 2. ✅ Auto-Status Assignment
- **Default Status:** `New`
- **Applied on:** Ticket creation
- **Database:** Stored in `Ticket.status` field
- **Implementation:** Line 133 in `app.py`

### 3. ✅ Creation Timestamp
- **Field:** `created_at`
- **Type:** DateTime (UTC)
- **Auto-added:** Yes, automatically set to current time
- **Database:** SQLAlchemy with `default=datetime.utcnow`
- **Format:** ISO 8601 (e.g., `2026-01-29T10:30:45.123456`)

### 4. ✅ Smart Priority Assignment
- **Logic:** Based on **issue type** + **customer category**
- **Base Priorities by Issue Type:**
  - Fraud → Critical
  - Urgent → Critical
  - Technical → High
  - Complaint → High
  - Billing → Medium
  - Account → Medium
  - General → Low
  - Other → Low

- **Premium Customer Escalation:**
  - Escalates priority one level up
  - Example: Standard billing (Medium) → Premium billing (High)

- **Implementation:** `get_priority_by_issue_type_and_customer()` function

### 5. ✅ Audit Logging
**Logged Information:**
- Ticket ID
- User ID (who performed action)
- Action (Created, Updated, etc.)
- Timestamp (UTC)
- Additional details

**Database Table:** `AuditLog`
**Automatic Entry:** Created when ticket is created
**Retrieval Endpoint:** `GET /api/audit-logs/<ticket_id>`
**Implementation:** `write_audit_log()` function

### 6. ✅ Auto-Response Messages
**Features:**
- Professional message template
- Onit Microfinance Bank branding
- Includes ticket ID
- Includes creation timestamp
- Customer email support
- Tracking information

**Database Table:** `CustomerNotification`
**Automatic Sending:** When ticket is created
**Retrieval Endpoint:** `GET /api/notifications/<ticket_id>`
**Implementation:** `send_auto_response()` function

**Sample Message:**
```
Dear Valued Customer,

Thank you for contacting Onit Microfinance Bank support.

TICKET INFORMATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Ticket ID: TCK-20260129-A3X2
Created At: 2026-01-29T10:30:45.123456
Status: New
Customer ID: CUST-001
```

---

## 📁 Complete File Structure

```
c:\Users\Admin\Desktop\BANK\
│
├── 📄 app.py                           (Main Flask application)
│   ├── Database models (Ticket, AuditLog, CustomerNotification)
│   ├── API routes (POST, GET, PUT endpoints)
│   ├── Core functions (ID generation, priority assignment, logging)
│   └── Database initialization
│
├── 📄 requirements.txt                 (Python dependencies)
│   ├── Flask==2.3.2
│   ├── Flask-CORS==4.0.0
│   ├── Flask-SQLAlchemy==3.0.5
│   └── python-dotenv==1.0.0
│
├── 📁 templates/
│   └── 📄 index.html                   (Modern web interface)
│       ├── Professional Onit branding
│       ├── Create Ticket form
│       ├── View All Tickets dashboard
│       ├── Ticket detail modal
│       └── Full audit log viewer
│
├── 📄 README.md                        (Complete documentation)
├── 📄 setup_info.py                    (Quick start guide)
├── 📄 .gitignore                       (Git ignore rules)
└── 📄 bank_tickets.db                  (SQLite database - auto-created)
```

---

## 🚀 Getting Started

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run Application
```bash
python app.py
```

### Step 3: Access Web Interface
Open browser and navigate to: **http://localhost:5000**

---

## 📡 API Endpoints

### Create Ticket
```
POST /api/tickets
Content-Type: application/json

{
    "title": "Account Access Issue",
    "description": "Unable to login to my account",
    "customer_id": "CUST-001",
    "user_id": "AGENT-001",
    "issue_type": "account",
    "customer_email": "customer@example.com",
    "customer_category": "premium",
    "attachments": ["screenshot.png"]
}

Response: 201 Created
{
    "ticket_id": "TCK-20260129-A3X2",
    "status": "New",
    "priority": "High",
    "created_at": "2026-01-29T10:30:45.123456",
    ...
}
```

### Get All Tickets
```
GET /api/tickets
Response: 200 OK
[
    { ticket data... },
    { ticket data... }
]
```

### Get Specific Ticket
```
GET /api/tickets/TCK-20260129-A3X2
Response: 200 OK
{ complete ticket data }
```

### Update Ticket
```
PUT /api/tickets/TCK-20260129-A3X2
{
    "status": "Open",
    "priority": "Critical",
    "user_id": "AGENT-002"
}
Response: 200 OK
```

### Get Audit Logs
```
GET /api/audit-logs/TCK-20260129-A3X2
Response: 200 OK
[
    {
        "ticket_id": "TCK-20260129-A3X2",
        "user_id": "AGENT-001",
        "action": "Created",
        "timestamp": "2026-01-29T10:30:45"
    }
]
```

### Get Customer Notifications
```
GET /api/notifications/TCK-20260129-A3X2
Response: 200 OK
[
    {
        "ticket_id": "TCK-20260129-A3X2",
        "customer_email": "customer@example.com",
        "sent_at": "2026-01-29T10:30:45"
    }
]
```

### Health Check
```
GET /api/health
Response: 200 OK
{
    "status": "API is running",
    "service": "Onit Microfinance Bank - Ticket Management System",
    "version": "1.0.0",
    "timestamp": "2026-01-29T10:30:45"
}
```

---

## 💾 Database Schema

### Tickets Table
```sql
CREATE TABLE tickets (
    id INTEGER PRIMARY KEY,
    ticket_id VARCHAR(50) UNIQUE NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    customer_id VARCHAR(100),
    user_id VARCHAR(100),
    issue_type VARCHAR(50) NOT NULL,
    status VARCHAR(20) DEFAULT 'New',
    priority VARCHAR(20),
    attachments TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

### Audit Logs Table
```sql
CREATE TABLE audit_logs (
    id INTEGER PRIMARY KEY,
    ticket_id VARCHAR(50) NOT NULL,
    user_id VARCHAR(100),
    action VARCHAR(50) NOT NULL,
    details TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

### Customer Notifications Table
```sql
CREATE TABLE customer_notifications (
    id INTEGER PRIMARY KEY,
    ticket_id VARCHAR(50) NOT NULL,
    customer_id VARCHAR(100) NOT NULL,
    customer_email VARCHAR(255),
    message TEXT,
    sent_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

---

## 🎨 Web Interface Features

### Navigation Bar
- Onit Microfinance branding with logo
- Support ticketing system indicator
- Professional header

### Create Ticket Tab
**Form Fields:**
- Ticket Title (required)
- Issue Type dropdown (required)
- Description (required)
- Customer ID
- Customer Email
- Assigned Agent
- Customer Category (Standard/Premium)
- Attachments (comma-separated)

**Features:**
- Form validation
- Real-time feedback
- Success/error messages
- Auto-redirect to View Tickets after creation

### View All Tickets Tab
**Display:**
- Grid of ticket cards
- Responsive layout
- Ticket summary information
- Color-coded badges for status and priority
- Click to view full details

**Ticket Card Shows:**
- Ticket ID (clickable)
- Title
- Issue Type
- Creation Date
- Status Badge
- Priority Badge

### Ticket Details Modal
**Complete Information:**
- Full title and description
- Status and priority with badges
- Issue type
- Customer and agent information
- Creation and modification timestamps
- All attachments listed
- Complete audit log
- All customer notifications

**Features:**
- Professional formatting
- Color-coded sections
- Easy close button
- Responsive design

---

## 🛠️ Technology Stack

**Backend:**
- Python 3.8+
- Flask 2.3.2
- Flask-CORS 4.0.0
- Flask-SQLAlchemy 3.0.5
- SQLAlchemy ORM

**Database:**
- SQLite (lightweight, serverless)
- Automatic file creation (bank_tickets.db)

**Frontend:**
- HTML5 (semantic markup)
- CSS3 (modern styling, animations, gradients)
- Vanilla JavaScript (no dependencies)
- Font Awesome 6.4.0 (icons)

**Design:**
- Responsive (works on desktop, tablet, mobile)
- Modern gradients and shadows
- Professional color scheme
- Smooth animations and transitions

---

## 📊 Priority Assignment Examples

| Issue Type | Standard Customer | Premium Customer |
|-----------|------------------|-----------------|
| Fraud     | **Critical**      | **Critical**     |
| Urgent    | **Critical**      | **Critical**     |
| Technical | **High**          | **Critical**     |
| Complaint | **High**          | **Critical**     |
| Billing   | **Medium**        | **High**         |
| Account   | **Medium**        | **High**         |
| General   | **Low**           | **Medium**       |
| Other     | **Low**           | **Medium**       |

---

## 🔄 Ticket Lifecycle Example

```
1. CREATE TICKET
   ↓
   User fills form and submits
   
2. TICKET GENERATED
   ↓
   - Unique ID created: TCK-20260129-A3X2
   - Status set to: New
   - Priority calculated: High (account + premium)
   - Timestamp recorded: 2026-01-29T10:30:45.123456
   
3. AUDIT LOG CREATED
   ↓
   - Action: "Created"
   - User: AGENT-001
   - Timestamp: 2026-01-29T10:30:45.123456
   
4. AUTO-RESPONSE SENT
   ↓
   - Email address: customer@example.com
   - Message includes: Ticket ID, timestamp, status
   - Notification stored in database
   
5. DASHBOARD UPDATE
   ↓
   - Ticket appears in "View All Tickets"
   - Available for agents to click and view details
   
6. AGENT UPDATES TICKET
   ↓
   - Status changed to: Open
   - New audit log entry created
   - Timestamp recorded
   
7. CUSTOMER NOTIFIED
   ↓
   - Another notification can be sent
   - All notifications logged
```

---

## 📝 Sample Workflow

### Creating a Support Ticket
1. Customer goes to http://localhost:5000
2. Clicks "Create Ticket" tab
3. Enters details:
   - Title: "Account Access Issue"
   - Issue Type: "Account"
   - Description: "Cannot access my account after password reset"
   - Customer ID: "CUST-001"
   - Email: "customer@example.com"
   - Category: "Premium"
4. Clicks "Create Support Ticket"
5. System automatically:
   - Generates ID: `TCK-20260129-A3X2`
   - Sets status: `New`
   - Calculates priority: `High` (account + premium = escalated)
   - Records timestamp: `2026-01-29T10:30:45.123456`
   - Creates audit log entry
   - Sends auto-response email
6. Customer sees confirmation: "Ticket TCK-20260129-A3X2 created successfully!"

### Viewing All Tickets
1. Customer/Agent clicks "View All Tickets" tab
2. Sees grid of all tickets
3. Each card shows:
   - Ticket ID
   - Title
   - Issue Type
   - Creation Date
   - Status (New)
   - Priority (High)
4. Clicks ticket to see full details
5. Modal shows:
   - Complete description
   - Status and Priority
   - Customer info
   - All timestamps
   - Attachments
   - Audit trail
   - Sent notifications

---

## ✨ Key Features Highlighted

✅ **Professional Design** - Modern UI matching Onit Microfinance branding
✅ **Automatic Operations** - ID generation, status, timestamps, notifications
✅ **Smart Priority** - Context-aware based on issue type and customer category
✅ **Complete Audit Trail** - Every action logged with user and timestamp
✅ **Customer Experience** - Instant auto-response with ticket information
✅ **Data Persistence** - SQLite database for reliable storage
✅ **RESTful API** - Complete endpoints for programmatic access
✅ **Responsive Design** - Works on all screen sizes
✅ **Production Ready** - Error handling, validation, security considerations

---

## 🎓 Code Quality

- Clean, well-commented code
- Proper error handling
- Database transaction management
- RESTful design patterns
- Separation of concerns
- DRY (Don't Repeat Yourself) principles
- Professional documentation

---

## 🚀 Next Steps

1. ✅ **Install dependencies:** `pip install -r requirements.txt`
2. ✅ **Start the server:** `python app.py`
3. ✅ **Open browser:** `http://localhost:5000`
4. ✅ **Create test tickets** using the web interface
5. ✅ **View tickets** in the dashboard
6. ✅ **Check database** - `bank_tickets.db` auto-created

---

**Project Status:** ✅ **COMPLETE & READY FOR USE**

**Version:** 1.0.0
**Date:** January 29, 2026
**Built for:** Onit Microfinance Bank

---
