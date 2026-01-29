# 🏦 Onit Microfinance Bank - Ticketing System
## Quick Reference Card

---

## ⚡ Get Started in 3 Steps

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Start the Server
```bash
python app.py
```

### 3️⃣ Open in Browser
```
http://localhost:5000
```

---

## 📁 Files Created

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application with all API routes and database models |
| `requirements.txt` | Python package dependencies |
| `templates/index.html` | Modern, responsive web interface |
| `README.md` | Complete documentation |
| `IMPLEMENTATION_COMPLETE.md` | Detailed implementation guide |
| `API_TESTING.md` | API testing guide with curl/Python/Postman examples |
| `.gitignore` | Git ignore rules |
| `setup_info.py` | Quick start information script |

---

## 🎯 What Was Built

### ✅ All Requirements Implemented

1. **Auto-generate Ticket ID** - Format: `TCK-YYYYMMDD-XXXX`
   - Example: `TCK-20260129-A3X2`
   
2. **Auto-set Status to 'New'** - When ticket is created
   
3. **Add Creation Timestamp** - ISO 8601 format in UTC
   - Example: `2026-01-29T10:30:45.123456`
   
4. **Auto-assign Priority** - Based on issue type + customer category
   - Issue types: fraud, urgent, technical, complaint, billing, account, general, other
   - Categories: standard, premium (escalates priority one level)
   
5. **Audit Logging** - Records ticket ID, user ID, action, timestamp
   - Automatically created when ticket is created
   - New entry for each update
   - Retrievable via API endpoint
   
6. **Auto-response Message** - Sent to customer with:
   - Ticket ID
   - Creation timestamp
   - Status (New)
   - Professional Onit Microfinance branding

---

## 📡 API Quick Reference

### Endpoints
```
POST   /api/tickets              → Create ticket
GET    /api/tickets              → Get all tickets
GET    /api/tickets/<id>         → Get specific ticket
PUT    /api/tickets/<id>         → Update ticket
GET    /api/audit-logs/<id>      → Get audit logs
GET    /api/notifications/<id>   → Get customer notifications
GET    /api/health               → Health check
```

### Create Ticket Example
```bash
curl -X POST http://localhost:5000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Account Login Issue",
    "description": "Cannot access my account",
    "customer_id": "CUST-001",
    "user_id": "AGENT-001",
    "issue_type": "account",
    "customer_email": "customer@example.com",
    "customer_category": "premium",
    "attachments": ["screenshot.png"]
  }'
```

---

## 💾 Database

**Type:** SQLite (bank_tickets.db)

**Auto-created with 3 tables:**
- `tickets` - All support tickets
- `audit_logs` - Ticket operation history
- `customer_notifications` - Sent auto-responses

---

## 🎨 Web Interface

**Two Main Tabs:**

1. **Create Ticket**
   - Form with all required fields
   - Real-time validation
   - Success/error messages
   - Auto-redirect to View Tickets after creation

2. **View All Tickets**
   - Grid of ticket cards
   - Click to see full details
   - Modal with complete information
   - Audit logs and notifications visible

---

## 🔐 Priority Assignment Table

| Issue Type | Standard | Premium |
|-----------|----------|---------|
| Fraud | 🔴 Critical | 🔴 Critical |
| Urgent | 🔴 Critical | 🔴 Critical |
| Technical | 🟠 High | 🔴 Critical |
| Complaint | 🟠 High | 🔴 Critical |
| Billing | 🟡 Medium | 🟠 High |
| Account | 🟡 Medium | 🟠 High |
| General | 🟢 Low | 🟡 Medium |
| Other | 🟢 Low | 🟡 Medium |

---

## 📊 Ticket Lifecycle

```
User Creates Ticket
         ↓
     ID Generated (TCK-YYYYMMDD-XXXX)
         ↓
     Status = 'New'
         ↓
     Priority Assigned (based on type + category)
         ↓
     Timestamp Recorded
         ↓
     Audit Log Created ("Created" action)
         ↓
     Auto-Response Sent to Customer
         ↓
     Ticket Appears in Dashboard
         ↓
     Agent Updates Ticket (Optional)
         ↓
     New Audit Log Entry (for update)
```

---

## 🧪 Test Your Setup

### Test 1: Create Ticket
```bash
curl -X POST http://localhost:5000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{"title":"Test","description":"Test ticket","issue_type":"general","customer_email":"test@test.com"}'
```

### Test 2: View All Tickets
```bash
curl http://localhost:5000/api/tickets
```

### Test 3: Health Check
```bash
curl http://localhost:5000/api/health
```

---

## 🛠️ Troubleshooting

**Port 5000 already in use?**
```bash
# Find process using port
netstat -ano | findstr :5000
# Kill process (Windows)
taskkill /PID <PID> /F
```

**Dependencies not installing?**
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

**Database corrupted?**
```bash
# Delete database and restart
del bank_tickets.db
python app.py
```

---

## 📚 Documentation Files

- **README.md** - Complete feature documentation and API reference
- **IMPLEMENTATION_COMPLETE.md** - Detailed implementation details
- **API_TESTING.md** - Complete testing guide with examples
- **setup_info.py** - Quick start script

---

## 🚀 Production Ready

This implementation includes:
- ✅ Error handling and validation
- ✅ Database transactions
- ✅ RESTful API design
- ✅ CORS support
- ✅ Response formatting
- ✅ Timestamp management
- ✅ Professional documentation

---

## 📞 Support

For detailed help:
- See **README.md** for feature overview
- See **API_TESTING.md** for testing guide
- See **IMPLEMENTATION_COMPLETE.md** for technical details

---

**Status:** ✅ READY FOR USE

**Version:** 1.0.0

**Built for:** Onit Microfinance Bank

---

*Last Updated: January 29, 2026*
