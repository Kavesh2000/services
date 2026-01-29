# Testing the Onit Microfinance Bank Ticketing System

## 🧪 API Testing Guide

This guide shows you how to test the ticketing API using cURL, Python, or Postman.

---

## 1. Test with cURL (Command Line)

### Create a Ticket
```bash
curl -X POST http://localhost:5000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Account Login Problem",
    "description": "I am unable to login to my microfinance account. It shows an invalid credentials error even though I am using the correct password.",
    "customer_id": "CUST-001",
    "user_id": "AGENT-001",
    "issue_type": "account",
    "customer_email": "john.doe@example.com",
    "customer_category": "premium",
    "attachments": ["error_screenshot.png"]
  }'
```

### Get All Tickets
```bash
curl http://localhost:5000/api/tickets
```

### Get Specific Ticket
```bash
curl http://localhost:5000/api/tickets/TCK-20260129-A3X2
```

### Update Ticket Status
```bash
curl -X PUT http://localhost:5000/api/tickets/TCK-20260129-A3X2 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "Open",
    "user_id": "AGENT-002"
  }'
```

### Get Audit Logs
```bash
curl http://localhost:5000/api/audit-logs/TCK-20260129-A3X2
```

### Get Customer Notifications
```bash
curl http://localhost:5000/api/notifications/TCK-20260129-A3X2
```

### Health Check
```bash
curl http://localhost:5000/api/health
```

---

## 2. Test with Python

### Install Required Package
```bash
pip install requests
```

### Create Python Test Script
Create a file named `test_api.py`:

```python
import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_create_ticket():
    """Test creating a new ticket"""
    payload = {
        "title": "Billing Query",
        "description": "I was charged twice for my loan payment. Please investigate.",
        "customer_id": "CUST-002",
        "user_id": "AGENT-001",
        "issue_type": "billing",
        "customer_email": "jane.smith@example.com",
        "customer_category": "standard",
        "attachments": ["bank_statement.pdf", "receipt.jpg"]
    }
    
    response = requests.post(f"{BASE_URL}/tickets", json=payload)
    print("CREATE TICKET RESPONSE:")
    print(json.dumps(response.json(), indent=2))
    return response.json().get('ticket_id')

def test_get_all_tickets():
    """Test getting all tickets"""
    response = requests.get(f"{BASE_URL}/tickets")
    print("\nGET ALL TICKETS RESPONSE:")
    print(json.dumps(response.json(), indent=2))

def test_get_specific_ticket(ticket_id):
    """Test getting a specific ticket"""
    response = requests.get(f"{BASE_URL}/tickets/{ticket_id}")
    print(f"\nGET TICKET {ticket_id} RESPONSE:")
    print(json.dumps(response.json(), indent=2))

def test_update_ticket(ticket_id):
    """Test updating a ticket"""
    payload = {
        "status": "Open",
        "priority": "High",
        "user_id": "AGENT-002"
    }
    
    response = requests.put(f"{BASE_URL}/tickets/{ticket_id}", json=payload)
    print(f"\nUPDATE TICKET {ticket_id} RESPONSE:")
    print(json.dumps(response.json(), indent=2))

def test_get_audit_logs(ticket_id):
    """Test getting audit logs"""
    response = requests.get(f"{BASE_URL}/audit-logs/{ticket_id}")
    print(f"\nAUDIT LOGS FOR {ticket_id}:")
    print(json.dumps(response.json(), indent=2))

def test_get_notifications(ticket_id):
    """Test getting notifications"""
    response = requests.get(f"{BASE_URL}/notifications/{ticket_id}")
    print(f"\nNOTIFICATIONS FOR {ticket_id}:")
    print(json.dumps(response.json(), indent=2))

def test_health_check():
    """Test health check endpoint"""
    response = requests.get(f"{BASE_URL}/health")
    print("\nHEALTH CHECK RESPONSE:")
    print(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    print("=" * 60)
    print("ONIT MICROFINANCE - TICKETING SYSTEM API TEST")
    print("=" * 60)
    
    # Test health check first
    test_health_check()
    
    # Test create ticket
    ticket_id = test_create_ticket()
    
    # Test get all tickets
    test_get_all_tickets()
    
    # Test get specific ticket
    if ticket_id:
        test_get_specific_ticket(ticket_id)
        
        # Test get audit logs
        test_get_audit_logs(ticket_id)
        
        # Test get notifications
        test_get_notifications(ticket_id)
        
        # Test update ticket
        test_update_ticket(ticket_id)
        
        # Test get updated audit logs
        test_get_audit_logs(ticket_id)
    
    print("\n" + "=" * 60)
    print("✅ ALL TESTS COMPLETED")
    print("=" * 60)
```

### Run the Test Script
```bash
python test_api.py
```

---

## 3. Test with Postman

### Step 1: Create a New Collection
1. Open Postman
2. Click "New" → "Collection"
3. Name it "Onit Microfinance Ticketing"

### Step 2: Create Requests

**Request 1: Create Ticket**
- **Method:** POST
- **URL:** `http://localhost:5000/api/tickets`
- **Headers:** 
  ```
  Content-Type: application/json
  ```
- **Body (Raw JSON):**
  ```json
  {
      "title": "Fraud Alert",
      "description": "Suspicious transaction detected on my account. Please freeze the account.",
      "customer_id": "CUST-003",
      "user_id": "AGENT-001",
      "issue_type": "fraud",
      "customer_email": "alice@example.com",
      "customer_category": "premium",
      "attachments": ["transaction_details.pdf"]
  }
  ```

**Request 2: Get All Tickets**
- **Method:** GET
- **URL:** `http://localhost:5000/api/tickets`

**Request 3: Get Specific Ticket**
- **Method:** GET
- **URL:** `http://localhost:5000/api/tickets/{{ticket_id}}`
- Note: Replace `{{ticket_id}}` with actual ticket ID

**Request 4: Update Ticket**
- **Method:** PUT
- **URL:** `http://localhost:5000/api/tickets/{{ticket_id}}`
- **Body (Raw JSON):**
  ```json
  {
      "status": "Closed",
      "priority": "Critical",
      "user_id": "AGENT-002"
  }
  ```

**Request 5: Get Audit Logs**
- **Method:** GET
- **URL:** `http://localhost:5000/api/audit-logs/{{ticket_id}}`

**Request 6: Get Notifications**
- **Method:** GET
- **URL:** `http://localhost:5000/api/notifications/{{ticket_id}}`

**Request 7: Health Check**
- **Method:** GET
- **URL:** `http://localhost:5000/api/health`

---

## 4. Expected API Responses

### Create Ticket Response (201)
```json
{
    "id": 1,
    "ticket_id": "TCK-20260129-A3X2",
    "title": "Account Login Problem",
    "description": "I am unable to login...",
    "customer_id": "CUST-001",
    "user_id": "AGENT-001",
    "issue_type": "account",
    "status": "New",
    "priority": "High",
    "attachments": ["error_screenshot.png"],
    "created_at": "2026-01-29T10:30:45.123456",
    "updated_at": "2026-01-29T10:30:45.123456",
    "message": "Ticket created successfully"
}
```

### Get All Tickets Response (200)
```json
[
    {
        "id": 1,
        "ticket_id": "TCK-20260129-A3X2",
        "title": "Account Login Problem",
        ...
    },
    {
        "id": 2,
        "ticket_id": "TCK-20260129-B5K7",
        "title": "Billing Query",
        ...
    }
]
```

### Audit Log Response (200)
```json
[
    {
        "id": 1,
        "ticket_id": "TCK-20260129-A3X2",
        "user_id": "AGENT-001",
        "action": "Created",
        "details": "Ticket created by user AGENT-001 for customer CUST-001",
        "timestamp": "2026-01-29T10:30:45.123456"
    },
    {
        "id": 2,
        "ticket_id": "TCK-20260129-A3X2",
        "user_id": "AGENT-002",
        "action": "Updated status",
        "details": null,
        "timestamp": "2026-01-29T10:35:20.654321"
    }
]
```

### Customer Notification Response (200)
```json
[
    {
        "id": 1,
        "ticket_id": "TCK-20260129-A3X2",
        "customer_id": "CUST-001",
        "customer_email": "john.doe@example.com",
        "message": "Dear Valued Customer,\n\nThank you for contacting Onit...",
        "sent_at": "2026-01-29T10:30:45.123456"
    }
]
```

### Health Check Response (200)
```json
{
    "status": "API is running",
    "service": "Onit Microfinance Bank - Ticket Management System",
    "version": "1.0.0",
    "timestamp": "2026-01-29T10:35:20.654321"
}
```

---

## 5. Test Scenarios

### Scenario 1: Priority Assignment Testing

**Standard Customer - General Issue:**
```bash
curl -X POST http://localhost:5000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{
    "title": "How to apply for a loan?",
    "description": "I want to know the requirements for a personal loan.",
    "customer_id": "CUST-004",
    "user_id": "AGENT-001",
    "issue_type": "general",
    "customer_email": "test@example.com",
    "customer_category": "standard",
    "attachments": []
  }'
```
**Expected Priority:** LOW

**Premium Customer - Fraud Issue:**
```bash
curl -X POST http://localhost:5000/api/tickets \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Unauthorized transactions",
    "description": "I see $5000 in fraudulent transactions on my account!",
    "customer_id": "CUST-005",
    "user_id": "AGENT-001",
    "issue_type": "fraud",
    "customer_email": "premium@example.com",
    "customer_category": "premium",
    "attachments": []
  }'
```
**Expected Priority:** CRITICAL

### Scenario 2: Audit Trail Testing
1. Create a ticket
2. Update the ticket status
3. Update again
4. Call `/api/audit-logs/<ticket_id>`
5. Verify all actions are logged with timestamps

### Scenario 3: Multiple Attachments Testing
```json
"attachments": [
    "document1.pdf",
    "screenshot1.png",
    "screenshot2.png",
    "receipt.jpg"
]
```

---

## 6. Performance Testing (Optional)

### Create Multiple Tickets (Python)
```python
import requests
import time

BASE_URL = "http://localhost:5000/api"

def load_test():
    """Create 100 tickets and measure time"""
    start = time.time()
    
    for i in range(100):
        payload = {
            "title": f"Test Ticket {i+1}",
            "description": f"This is test ticket number {i+1}",
            "customer_id": f"CUST-{i+1:03d}",
            "user_id": "AGENT-001",
            "issue_type": "general",
            "customer_email": f"customer{i+1}@test.com",
            "customer_category": "standard",
            "attachments": []
        }
        response = requests.post(f"{BASE_URL}/tickets", json=payload)
        if response.status_code == 201:
            print(f"✓ Ticket {i+1} created: {response.json()['ticket_id']}")
        else:
            print(f"✗ Ticket {i+1} failed")
    
    end = time.time()
    print(f"\n✅ Created 100 tickets in {end-start:.2f} seconds")

if __name__ == "__main__":
    load_test()
```

---

## ✅ Checklist for Manual Testing

- [ ] Health check endpoint returns 200
- [ ] Can create ticket and receive ticket ID
- [ ] Ticket ID has correct format (TCK-YYYYMMDD-XXXX)
- [ ] New tickets have "New" status
- [ ] Priority is correctly assigned based on issue type
- [ ] Premium customers get escalated priority
- [ ] Audit log is created for new tickets
- [ ] Audit log shows correct user and action
- [ ] Customer notification is created
- [ ] Customer notification includes ticket ID and timestamp
- [ ] Can retrieve all tickets
- [ ] Can retrieve specific ticket by ID
- [ ] Can update ticket status
- [ ] New audit log entry created when ticket updated
- [ ] Can retrieve audit logs for a ticket
- [ ] Can retrieve notifications for a ticket
- [ ] Web UI creates tickets correctly
- [ ] Web UI displays tickets in dashboard
- [ ] Web UI shows ticket details in modal
- [ ] Responsive design works on mobile/tablet

---

**Testing Complete!** 🎉

For any issues, check:
1. Server is running: `python app.py`
2. Database exists: `bank_tickets.db`
3. Port 5000 is available
4. All dependencies installed: `pip install -r requirements.txt`
