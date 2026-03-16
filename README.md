# VendorEase - Smart Vendor Management System

A professional, full-featured web application built with Streamlit for managing vendors efficiently. Perfect for university projects and real-world vendor management needs.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## Features

- **Secure Login System** - Protected access with admin authentication
- **Interactive Dashboard** - Real-time metrics and vendor overview
- **Vendor Management** - Add, search, view, and delete vendors
- **Advanced Analytics** - Visual charts and insights using Plotly
- **Modern UI** - Professional SaaS-style dashboard design
- **Data Export** - Export vendor data to CSV
- **SQLite Database** - Lightweight and efficient data storage

## Project Structure

```
VendorEase/
│
├── app.py                 # Main Streamlit application
├── database.py            # Database operations and queries
├── utils.py               # Utility functions and helpers
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
└── data/
    └── vendors.db        # SQLite database (auto-created)
```

## Technology Stack

- **Python** - Programming language
- **Streamlit** - Web application framework
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive data visualizations
- **SQLite** - Lightweight database

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (for cloning the repository)

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/vendorease.git
   cd vendorease
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate

   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Access the application**
   - Open your browser and navigate to `http://localhost:8501`
   - Login with default credentials:
     - Username: `admin`
     - Password: `admin123`

## Deployment on Streamlit Cloud

### Prerequisites
- GitHub account
- Streamlit Cloud account (free at [share.streamlit.io](https://share.streamlit.io))

### Deployment Steps

1. **Push your code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourusername/vendorease.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your GitHub repository
   - Set main file path: `app.py`
   - Click "Deploy"

3. **Your app will be live!**
   - Streamlit Cloud will automatically install dependencies from `requirements.txt`
   - The database will be created automatically on first run
   - Your app will be accessible via a public URL

### Important Notes for Deployment

- The `data/` directory will be created automatically
- SQLite database will persist during the session but may reset on redeploy
- For production use, consider using a persistent database like PostgreSQL

## Usage Guide

### Dashboard
- View total vendor count
- See vendors categorized by type
- Check recently added vendors
- Quick overview of system metrics

### Add Vendor
- Fill in vendor details (name, email, phone, category, address)
- Email and phone validation included
- Instant feedback on successful addition

### Vendor List
- View all vendors in a searchable table
- Search by name, email, or category
- Delete vendors with confirmation
- Export data to CSV

### Analytics
- Visual charts showing vendor distribution
- Registration trends over time
- Category-wise breakdown
- Summary statistics

### Settings
- View account information
- Check application details
- Export data
- Logout functionality

## Database Schema

```sql
CREATE TABLE vendors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    category TEXT NOT NULL,
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## Features in Detail

### 1. Authentication System
- Secure login page
- Session management
- Protected routes
- Easy logout functionality

### 2. Vendor Management
- **Add Vendors**: Form with validation
- **View Vendors**: Sortable, searchable table
- **Delete Vendors**: Safe deletion with selection
- **Search**: Real-time search across multiple fields

### 3. Analytics Dashboard
- Pie chart for category distribution
- Bar chart for vendor counts
- Line chart for registration trends
- Summary statistics and metrics

### 4. Modern UI/UX
- Gradient color scheme
- Responsive layout
- Card-based metrics
- Smooth transitions
- Professional styling

## Configuration

### Default Login Credentials
- Username: `admin`
- Password: `admin123`

**Note**: For production use, implement proper authentication with password hashing and user management.

### Customization

#### Change Color Scheme
Edit the gradient colors in `utils.py`:
```python
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

#### Add Categories
Modify the category list in `app.py`:
```python
vendor_category = st.selectbox(
    "Category *",
    ["Electronics", "Food", "Services", "Others", "Your New Category"]
)
```

## Troubleshooting

### Common Issues

1. **Module not found error**
   ```bash
   pip install -r requirements.txt
   ```

2. **Database locked error**
   - Close any other instances accessing the database
   - Restart the application

3. **Port already in use**
   ```bash
   streamlit run app.py --server.port 8502
   ```

4. **Database file not found**
   - The database is created automatically
   - Ensure write permissions in the project directory

## Development

### Adding New Features

1. **New Database Table**
   - Update `database.py` with new table schema
   - Add corresponding CRUD operations

2. **New Page**
   - Create function in `app.py`
   - Add navigation option in sidebar

3. **New Visualization**
   - Use Plotly in `analytics_page()`
   - Follow existing chart patterns

### Code Structure

- `app.py` - Main application and page routing
- `database.py` - All database operations
- `utils.py` - Helper functions and styling
- `requirements.txt` - Dependencies

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Charts powered by [Plotly](https://plotly.com/)
- Data handling with [Pandas](https://pandas.pydata.org/)

## Contact

For questions or support, please open an issue on GitHub.

---

**Made with ❤️ for University Project Demonstration**
