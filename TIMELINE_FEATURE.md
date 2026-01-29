# 🎯 Ticket Timeline Feature - User Guide

## Overview

The **Ticket Timeline** feature provides a visual horizontal flow representation of all tickets, showing their progression through different statuses with real-time SLA tracking.

---

## ✨ Features

### 1. **Horizontal Ticket Flow**
- Tickets displayed in a horizontal line from oldest to newest
- Color-coded by status
- Easy-to-scan view of ticket progression

### 2. **Status Color-Coding**
```
🔵 New        → Blue (#3b82f6)
🟠 Assigned   → Orange (#f59e0b)
🟡 In Progress → Yellow (#eab308)
🟢 Resolved   → Green (#10b981)
⚫ Closed     → Gray (#9ca3af)
```

### 3. **Priority Icons**
```
🔴 Critical (Red)
🟠 High (Orange)
🟡 Medium (Yellow)
🟢 Low (Green)
⚪ Unknown (Gray)
```

### 4. **SLA Progress Bar**
- Shows percentage of time elapsed vs SLA limit (24 hours)
- **Green (Safe):** 0-70% of SLA used
- **Yellow (Warning):** 70-90% of SLA used
- **Red (Critical):** 90-100% of SLA used
- Animated pulse effect when warning/critical

### 5. **Interactive Cards**
- Click "View" to see full ticket details
- Click "Details" to expand/collapse description
- Hover to see tooltip (SLA % and hours since creation)
- Drag & drop to update ticket status

### 6. **Smart Filtering**
- Filter by status (All, New, Assigned, In Progress, Resolved, Closed)
- Automatically hides tickets not matching filter
- One-click filter buttons

### 7. **Responsive Design**
- **Desktop:** Horizontal scrolling with timeline connector line
- **Tablet:** Same horizontal scroll with optimized card size
- **Mobile:** Full horizontal swipe support with compact cards

---

## 🎮 How to Use

### Accessing the Timeline

1. Click the **"Ticket Timeline"** tab in the navigation
2. System loads all tickets in chronological order

### Filtering Tickets

1. Click any status filter button:
   - 📋 **All** - Show all tickets
   - 🔵 **New** - Show only new tickets
   - 🟠 **Assigned** - Show only assigned tickets
   - 🟡 **In Progress** - Show tickets being worked on
   - 🟢 **Resolved** - Show resolved tickets
   - ⚫ **Closed** - Show closed tickets

2. Timeline automatically updates to show filtered tickets

### Viewing Ticket Details

**Quick View:**
- Click the **"View"** button on any card
- Opens full ticket details in a modal
- See complete information, audit logs, and notifications

**Expand Details:**
- Click the **"Details"** button on any card
- Expands the card to show description preview
- Shows customer ID and creation date

### Understanding SLA Progress

**SLA Bar Components:**
- **Bar Color:** Indicates urgency
  - 🟢 Green: Safe (plenty of time)
  - 🟡 Yellow: Warning (80% time used)
  - 🔴 Red: Critical (90%+ time used)

- **Percentage:** Shows % of 24-hour SLA used
  - 0% = Just created
  - 50% = 12 hours old
  - 100% = 24 hours old (breached)

- **Time Label:** Shows hours since ticket created

### Drag & Drop (Desktop)

**To Change Ticket Status:**

1. Click and hold a ticket card
2. Drag it to another position (visual feedback)
3. Release to trigger status update dialog
4. Select new status from the options:
   - New
   - Assigned
   - In Progress
   - Resolved
   - Closed
5. Status updates immediately and SLA resets

**Note:** This requires drag-enabled desktop browser

### Hover Tooltips

Hover over any ticket card to see:
- Current SLA percentage
- Hours since ticket creation
- Quick reference for ticket age

---

## 📊 Visual Elements Explained

### Card Structure

```
┌─────────────────────────┐
│ TCK-20260129-A3X2   🔴  │  Ticket ID & Priority Icon
├─────────────────────────┤
│ ● New                    │  Status Badge (color-coded)
├─────────────────────────┤
│ Account Login Issue      │  Title (max 2 lines)
│                          │
├─────────────────────────┤
│ 🏷️  account              │  Issue Type
├─────────────────────────┤
│ SLA Progress             │  SLA Label
│ ██████░░░░░░░░░░░░░░    │  Progress Bar (Green/Yellow/Red)
│ 45%         12h          │  Percentage & Hours
├─────────────────────────┤
│ [View]  [Details ▼]      │  Action Buttons
├─────────────────────────┤
│ Description: Unable...   │  Expanded Details (hidden by default)
│ Customer: CUST-001       │
│ Created: 01/29/2026      │
└─────────────────────────┘
```

### Timeline Connector

- Horizontal line connecting all tickets
- Provides visual flow of progression
- Visible in desktop view

### Status Badges

```
┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐
│  New    │  │Assigned │  │  In     │  │ Solved  │  │ Closed  │
│ 🔵 Blue │  │🟠Orange │  │Progress │  │🟢 Green │  │ ⚫ Gray │
│         │  │         │  │🟡Yellow │  │         │  │         │
└─────────┘  └─────────┘  └─────────┘  └─────────┘  └─────────┘
```

---

## 💡 Tips & Tricks

### Best Practices

1. **Regular Filtering**
   - Use "New" filter to see incoming tickets
   - Use "In Progress" to track active work
   - Use "Resolved" to monitor completed items

2. **SLA Management**
   - Check "Critical" (red) SLA bars daily
   - Prioritize "Warning" (yellow) tickets
   - Plan proactive action for "Safe" (green) items

3. **Efficient Status Updates**
   - Use drag & drop (desktop) for quick status changes
   - Click "View" for complex updates requiring notes
   - Batch update similar tickets using filters

4. **Mobile Usage**
   - Swipe horizontally to browse tickets
   - Tap cards to expand details
   - Use filters to reduce visible ticket count

### Keyboard Shortcuts

- **Tab:** Navigate between cards
- **Enter:** Expand card details
- **Esc:** Close any expanded card
- **R:** Refresh timeline

---

## 🎯 Workflow Examples

### Example 1: Daily Status Check

1. Open Timeline tab
2. Click "In Progress" filter
3. Scan all active tickets
4. Note any with red SLA bars (critical)
5. Click "View" to see details and take action

### Example 2: New Ticket Triage

1. Open Timeline tab
2. Click "New" filter (shows incoming tickets)
3. Review priorities and SLAs
4. Drag each to "Assigned" status
5. Assign to appropriate agent

### Example 3: SLA Management

1. Open Timeline tab
2. Look for yellow/red SLA bars
3. Click "View" on cards with critical SLA
4. Take action to resolve
5. Watch SLA bar color change

### Example 4: End-of-Day Reporting

1. Open Timeline tab
2. Click "Closed" filter
3. Count resolved tickets
4. Review customer satisfaction
5. Identify patterns

---

## 📱 Mobile & Responsive Behavior

### Desktop (1200px+)
- Full horizontal scroll
- Timeline connector line visible
- All information visible in cards
- Drag & drop enabled

### Tablet (768px - 1200px)
- Horizontal scroll maintained
- Card width optimized for tablet
- Touch-friendly buttons
- Swipe gestures enabled

### Mobile (< 768px)
- Full horizontal scroll
- Smaller card width (250px)
- Compact metadata display
- Single-tap interactions
- Swipe gestures for navigation

---

## 🔄 Status Workflow

### Typical Ticket Progression

```
Create Ticket
    ↓
   🔵 New (auto-assigned by system)
    ↓
   🟠 Assigned (agent takes ticket)
    ↓
   🟡 In Progress (work begins)
    ↓
   🟢 Resolved (work completed)
    ↓
   ⚫ Closed (customer confirmed)
```

### Non-linear Paths

Tickets can skip statuses or go backward:
- New → Resolved (simple fix)
- In Progress → New (needs reclassification)
- Resolved → In Progress (not actually solved)

---

## 🔧 Customization Options

### Filtering Columns

The timeline displays:
- Ticket ID
- Priority icon
- Status badge
- Title (2 lines max)
- Issue type
- SLA progress bar
- Action buttons

### Color Customization (in code)

Edit `templates/index.html` CSS variables:
```css
:root {
    --primary: #1e40af;      /* Link color */
    --primary-light: #3b82f6; /* Light blue */
    --accent: #f59e0b;       /* Orange */
    --success: #10b981;      /* Green */
    --danger: #ef4444;       /* Red */
}
```

### SLA Time Adjustment

Current SLA: 24 hours
To change, edit line in JavaScript:
```javascript
const slaHours = 24; // Change this number
```

---

## 🐛 Troubleshooting

### Timeline Not Loading

**Problem:** "Loading timeline..." spinner persists
**Solution:**
1. Click "Refresh" button
2. Check browser console for errors
3. Ensure server is running (`python app.py`)

### Cards Not Scrolling

**Problem:** Horizontal scroll not working
**Solution:**
1. Make sure timeline has cards to display
2. Use trackpad/mouse wheel on desktop
3. Use swipe gestures on mobile
4. Check browser zoom level (should be 100%)

### SLA Bar Wrong Color

**Problem:** SLA showing wrong color
**Solution:**
1. Check server time synchronization
2. Verify ticket creation timestamp
3. Clear browser cache and refresh

### Drag & Drop Not Working

**Problem:** Can't drag tickets to change status
**Solution:**
1. Drag & drop requires desktop browser
2. Works with Chrome, Firefox, Safari, Edge
3. Not available on mobile
4. Try refreshing page

---

## 📊 Understanding SLA Metrics

### SLA Calculation

```
SLA Percent = (Hours Elapsed / 24) × 100

Examples:
- Created 2 hours ago: (2/24) × 100 = 8%  🟢 Green
- Created 12 hours ago: (12/24) × 100 = 50% 🟢 Green
- Created 17 hours ago: (17/24) × 100 = 71% 🟡 Yellow
- Created 22 hours ago: (22/24) × 100 = 92% 🔴 Red
- Created 26+ hours ago: (26/24) × 100 = 100% 🔴 Red (Breached)
```

### SLA Zones

```
0% ────────────────────────────────────────── 100%
🟢 Safe        🟡 Warning        🔴 Critical
0-70%          70-90%           90-100%
Comfortable   Take action      URGENT!
```

---

## 🎓 Training Checklist

After reading this guide, you should be able to:

- [ ] Navigate to the Timeline tab
- [ ] Filter tickets by status
- [ ] Understand status colors (5 colors)
- [ ] Interpret priority icons (4 icons)
- [ ] Read SLA progress bars
- [ ] Expand card details
- [ ] View full ticket information
- [ ] Drag & drop to change status (desktop only)
- [ ] Understand SLA percentage calculations
- [ ] Identify critical tickets (red bars)
- [ ] Use timeline for daily workflow
- [ ] Troubleshoot common issues

---

## 📞 Support

For issues or questions:
1. Check **Troubleshooting** section above
2. Review API endpoint documentation
3. Contact system administrator
4. Check server logs: `python app.py`

---

**Happy timeline browsing! 🚀**

*Last Updated: January 29, 2026*
