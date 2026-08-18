# SmartFulfill - Warehouse Intelligence System

A Flask-based intelligent fulfillment and warehouse management system with a clean separation of frontend and backend concerns.

## Project Structure

```
SmartFulfill/
├── backend/                 # Backend server code
│   ├── app.py              # Flask application and routes
│   ├── database.py         # Database initialization and queries
│   ├── decision_engine.py  # Order prioritization logic
│   ├── inventory_engine.py # Inventory analysis and calculations
│   ├── requirements.txt    # Python dependencies
│   └── smartfulfill.db     # SQLite database file
│
├── frontend/               # Frontend assets and templates
│   ├── templates/          # Jinja2 HTML templates
│   │   ├── base.html       # Base template with layout
│   │   ├── dashboard.html  # Main dashboard page
│   │   ├── inventory.html  # Inventory management page
│   │   ├── orders.html     # Order queue page
│   │   └── exceptions.html # Exception monitoring page
│   │
│   └── static/             # Static assets (CSS, JavaScript)
│       ├── style.css       # Styling
│       └── script.js       # Client-side logic
│
└── README.md               # This file
```

## Setup & Installation

### Prerequisites
- Python 3.7+
- Flask 3.0.3

### Installation Steps

1. **Navigate to the backend folder**
   ```bash
   cd backend
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open your browser and go to: `http://localhost:5000`

## Features

### Dashboard
- Real-time fulfillment metrics (Total SKUs, Low Stock, Orders Ready, At Risk)
- Priority plan with order prioritization scores
- Exception monitoring and alerts
- Fulfillment trends and category mix charts
- Inventory snapshot

### Inventory Management
- Stock health overview
- Complete inventory listing with categories
- Reorder point tracking
- Lead time information

### Order Queue
- Prioritized order list with priority scores
- Order status tracking
- Customer information and SKU details
- Inventory availability status

### Exception Monitor
- Operational alerts and issues
- Severity levels (High, Medium, Low)
- Location and description details
- Real-time updates

## Technology Stack

**Backend:**
- Flask (Python web framework)
- SQLite (Database)

**Frontend:**
- HTML5 (Templates with Jinja2)
- CSS3 (Responsive design)
- Vanilla JavaScript

## API Routes

- `GET /` - Dashboard
- `GET /inventory` - Inventory page
- `GET /orders` - Order queue
- `GET /exceptions` - Exception monitor

## Database Schema

### Tables
- `inventory` - Product SKU data
- `orders` - Order information
- `exceptions` - Operational alerts

## Development

- The backend is configured with Flask debug mode enabled
- Auto-reload watches for file changes
- Database is initialized automatically on first request

## Notes

- Database file (`smartfulfill.db`) is stored in the backend folder
- Frontend templates and assets are served from the frontend folder
- Flask is configured with proper path references to locate frontend files
