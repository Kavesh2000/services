# Onit Microfinance Bank - Support Ticket Management System

A modern, professional REST API and web application for managing customer support tickets at Onit Microfinance Bank. Features automatic priority assignment based on issue type and customer category, comprehensive audit logging, and instant customer notifications.

## 🎯 Features

✅ **Professional Ticket Creation** - Comprehensive form with title, description, customer ID, issue type, and attachments
✅ **Auto-Generated Ticket IDs** - Unique format: `TCK-YYYYMMDD-XXXX`
✅ **Automatic Status Assignment** - All new tickets start with 'New' status
✅ **Creation Timestamp** - Automatically added to each ticket for audit trail
✅ **Smart Priority Assignment** - Intelligently assigned based on issue type and customer category (Standard/Premium)
✅ **Complete Audit Logging** - Detailed record of all ticket operations with timestamps
✅ **Auto-Response Notifications** - Professional auto-response messages sent to customers immediately
✅ **Attachments Support** - Store and reference multiple document attachments per ticket
✅ **RESTful API** - Full CRUD operations for complete ticket lifecycle management
✅ **Modern Web Interface** - Beautiful, responsive dashboard for ticket management
✅ **SQLite Database** - Lightweight, serverless data persistence
✅ **Onit Branding** - Professional UI reflecting Onit Microfinance Bank identity

## 📁 Project Structure

```
BANK/
├── app.py                  # Flask application with all routes and database models
├── requirements.txt        # Python dependencies
├── bank_tickets.db        # SQLite database (auto-created on first run)
├── templates/
│   └── index.html         # Modern, responsive web interface
├── static/                # Static assets (CSS, JavaScript)
└── README.md              # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Setup

1. Navigate to the project directory:
```bash
cd c:\Users\Admin\Desktop\BANK
```

2. Install required Python packages:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

The application will start on `http://localhost:5000`

## 📡 API Endpoints

### Create New Ticket
**POST** `/api/tickets`

Request body:
```json
{
    "title": "Account Login Issue",
    "description": "Unable to access my account after password reset",
    "customer_id": "CUST-001",
    "user_id": "AGENT-001",
    "issue_type": "account",
    "customer_email": "customer@example.com",
    "customer_category": "premium",
    "attachments": ["error_screenshot.png", "recovery_email.pdf"]
}
```

Response (201 Created):
```json
{
    "id": 1,
    "ticket_id": "TCK-20260129-A3X2",
    "title": "Account Login Issue",
    "description": "Unable to access my account after password reset",
    "customer_id": "CUST-001",
    "user_id": "AGENT-001",
    "issue_type": "account",
    "status": "New",
    "priority": "High",
    "attachments": ["error_screenshot.png", "recovery_email.pdf"],
    "created_at": "2026-01-29T10:30:45.123456",
    "updated_at": "2026-01-29T10:30:45.123456",
    "message": "Ticket created successfully"
}
```

### Get All Tickets
**GET** `/api/tickets`

Returns an array of all tickets with their full details.

### Get Specific Ticket
**GET** `/api/tickets/<ticket_id>`

Get complete details for a specific ticket by its ID.

Example: `GET /api/tickets/TCK-20260129-A3X2`

### Update Ticket
**PUT** `/api/tickets/<ticket_id>`

Request body:
```json
{
    "status": "Open",
    "priority": "Critical",
    "user_id": "AGENT-002"
}
```

### Get Audit Logs
**GET** `/api/audit-logs/<ticket_id>`

Returns all audit log entries for a ticket showing who did what and when.

### Get Customer Notifications
**GET** `/api/notifications/<ticket_id>`

Returns all auto-response notifications sent to the customer.

### System Health Check
**GET** `/api/health`

Verify API is running and get system information.

## 💾 Database Schema

### Tickets Table
- `id` - Primary key
- `ticket_id` - Unique identifier (TCK-YYYYMMDD-XXXX format)
- `title` - Ticket title/subject
- `description` - Full description of the issue
- `customer_id` - Customer identifier
- `user_id` - Assigned agent/user identifier
- `issue_type` - Category of the issue
- `status` - Current status (New, Open, Closed, etc.)
- `priority` - Priority level (Low, Medium, High, Critical)
- `attachments` - JSON array of attached file names
- `created_at` - Creation timestamp
- `updated_at` - Last modification timestamp

### Audit Logs Table
- `id` - Primary key
- `ticket_id` - Associated ticket ID
- `user_id` - User who performed the action
- `action` - Description of action taken
- `details` - Additional context/details
- `timestamp` - When the action occurred

### Customer Notifications Table
- `id` - Primary key
- `ticket_id` - Associated ticket ID
- `customer_id` - Customer who received notification
- `customer_email` - Email address
- `message` - Notification message text
- `sent_at` - When notification was sent

## 🎯 Priority Assignment Logic

Priority is automatically assigned based on issue type and customer category:

**Base Priority by Issue Type:**
- `fraud` → **Critical** (highest priority)
- `urgent` → **Critical**
- `technical` → **High**
- `complaint` → **High**
- `billing` → **Medium**
- `account` → **Medium**
- `general` → **Low**
- `other` → **Low**

**Premium Customer Escalation:**
If customer category is "premium", priority is escalated one level:
- Low → Medium
- Medium → High
- High → Critical
- Critical → Critical (remains highest)

**Example:**
- Standard customer with "billing" issue → Medium priority
- Premium customer with "billing" issue → High priority (escalated)
- Premium customer with "fraud" issue → Critical priority

## 🖥️ Web Interface Usage

### Create a Ticket
1. Open `http://localhost:5000` in your browser
2. Click the "Create Ticket" tab
3. Fill in all required fields (*):
   - Ticket Title
   - Issue Type (select from dropdown)
   - Description
4. Optionally fill in:
   - Customer ID
   - Customer Email
   - Agent ID
   - Customer Category (Standard/Premium affects priority)
   - Attachments (comma-separated file names)
5. Click "Create Support Ticket"
6. Receive confirmation with the generated Ticket ID

### View All Tickets
1. Click the "View All Tickets" tab
2. Browse all support tickets in a card-based grid layout
3. Click any ticket to see full details
4. View ticket information, audit logs, and customer notifications
5. Click "Refresh" to update the ticket list

### Ticket Card Information
Each ticket card displays:
- **Ticket ID** - Unique identifier (TCK-YYYYMMDD-XXXX)
- **Title** - Ticket subject
- **Issue Type** - Category badge
- **Created Date** - When ticket was created
- **Status Badge** - Current status (New, Open, Closed)
- **Priority Badge** - Priority level with color coding

### Ticket Details Modal
When you click a ticket, see comprehensive information:
- Complete ticket metadata
- Full description of the issue
- Status and priority
- Customer and agent information
- Creation and modification timestamps
- All attached files/documents
- Complete audit trail of all actions
- All customer notifications sent

## 🔐 API Authentication Note

This implementation includes basic endpoints. For production deployment, consider adding:
- JWT token authentication
- Role-based access control (RBAC)
- Rate limiting
- HTTPS/TLS encryption
- Request logging and monitoring

## 📧 Email Integration

Currently, notifications are stored in the database. For production use, integrate with an email service provider:
- SendGrid
- AWS SES
- Gmail API
- Nodemailer

## 🔄 Workflow Example

1. **Customer creates ticket** via web interface
2. **System generates** unique ticket ID (TCK-20260129-A3X2)
3. **Priority is assigned** based on issue type + customer category
4. **Audit log created** recording the creation
5. **Auto-response sent** to customer email with ticket ID and timestamp
6. **Status set** to 'New'
7. **Agent views** ticket in the dashboard
8. **Agent updates** ticket status and/or priority
9. **Audit log** tracks each update with timestamp and agent ID
10. **Customer notified** of any significant status changes

## 🛠️ Development

### Run in development mode with hot-reload:
```bash
pip install flask-reload
python -m flask run --reload
```

### Reset database:
```python
# Delete bank_tickets.db and run app.py again
import os
os.remove('bank_tickets.db')
```

## 📈 Future Enhancements

- Real email sending integration
- User authentication and authorization
- Advanced search and filtering
- SLA tracking and deadline alerts
- Ticket assignment workflow
- Customer portal for self-service
- Knowledge base integration
- Chat/messaging within tickets
- Performance analytics and reporting
- Mobile application
- Integration with accounting systems

## 🏦 Onit Microfinance Bank

Built specifically for Onit Microfinance Bank's support operations.

**Support Contact:**
- Email: support@onitmicrofinance.com
- Phone: +1-800-ONIT-BANK

## 📄 License

MIT License - See LICENSE file for details

---

**Version:** 1.0.0  
**Last Updated:** January 29, 2026  
**Status:** Production Ready

