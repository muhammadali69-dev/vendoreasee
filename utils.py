"""
Utility functions for VendorEase application
Contains helper functions for UI and validation
"""

import re
import streamlit as st


def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone(phone):
    """Validate phone number format"""
    # Remove spaces and dashes
    phone = phone.replace(" ", "").replace("-", "")
    # Check if it contains only digits and has reasonable length
    return phone.isdigit() and 10 <= len(phone) <= 15


def show_metric_card(title, value, icon="📊"):
    """Display a metric card with custom styling"""
    st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin: 10px 0;
        ">
            <h3 style="color: white; margin: 0; font-size: 16px;">{icon} {title}</h3>
            <p style="color: white; font-size: 32px; font-weight: bold; margin: 10px 0 0 0;">{value}</p>
        </div>
    """, unsafe_allow_html=True)


def apply_custom_css():
    """Apply custom CSS styling to the application"""
    st.markdown("""
        <style>
        /* Main container styling */
        .main {
            padding: 0rem 1rem;
        }

        /* Header styling */
        h1 {
            color: #667eea;
            font-weight: 700;
        }

        h2, h3 {
            color: #764ba2;
        }

        /* Button styling */
        .stButton>button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 5px;
            padding: 0.5rem 2rem;
            font-weight: 600;
            transition: all 0.3s;
        }

        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        }

        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
            color: white;
        }

        /* Input fields */
        .stTextInput>div>div>input {
            border-radius: 5px;
        }

        .stSelectbox>div>div>select {
            border-radius: 5px;
        }

        /* Success/Error messages */
        .stSuccess {
            background-color: #d4edda;
            border-color: #c3e6cb;
            color: #155724;
            border-radius: 5px;
            padding: 10px;
        }

        .stError {
            background-color: #f8d7da;
            border-color: #f5c6cb;
            color: #721c24;
            border-radius: 5px;
            padding: 10px;
        }

        /* Table styling */
        .dataframe {
            border-radius: 10px;
            overflow: hidden;
        }

        /* Card container */
        .card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            margin: 10px 0;
        }
        </style>
    """, unsafe_allow_html=True)


def check_login(username, password):
    """Verify login credentials"""
    # Simple authentication (can be enhanced with database)
    return username == "admin" and password == "admin123"


def display_header(title, subtitle=""):
    """Display a formatted page header"""
    st.markdown(f"""
        <div style="margin-bottom: 2rem;">
            <h1 style="margin-bottom: 0.5rem;">{title}</h1>
            {f'<p style="color: #666; font-size: 1.1rem;">{subtitle}</p>' if subtitle else ''}
        </div>
    """, unsafe_allow_html=True)


def get_category_icon(category):
    """Get icon for vendor category"""
    icons = {
        "Electronics": "💻",
        "Food": "🍽️",
        "Services": "🛠️",
        "Others": "📦"
    }
    return icons.get(category, "📦")


def format_date(date_str):
    """Format date string for display"""
    from datetime import datetime
    try:
        dt = datetime.strptime(str(date_str), "%Y-%m-%d %H:%M:%S")
        return dt.strftime("%b %d, %Y")
    except:
        return date_str
