"""
VendorEase - Smart Vendor Management System
A professional Streamlit application for managing vendors
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database import VendorDatabase
from utils import (
    validate_email,
    validate_phone,
    show_metric_card,
    apply_custom_css,
    check_login,
    display_header,
    get_category_icon,
    format_date
)

# Page configuration
st.set_page_config(
    page_title="VendorEase - Vendor Management",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database with error handling
@st.cache_resource
def init_db():
    """Initialize database connection (cached for performance)"""
    try:
        return VendorDatabase()
    except ValueError as e:
        st.error(f"Database connection error: {str(e)}")
        st.info("Please ensure SUPABASE_URL and SUPABASE_ANON_KEY are set in your environment.")
        st.stop()

db = init_db()

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = ""


def login_page():
    """Display login page"""
    apply_custom_css()

    # Center the login form
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)

        # Login header with logo
        st.markdown("""
            <div style="text-align: center; margin-bottom: 2rem;">
                <h1 style="font-size: 3rem; margin-bottom: 0;">🏢</h1>
                <h1 style="color: #667eea; margin: 0;">VendorEase</h1>
                <p style="color: #666; font-size: 1.2rem;">Smart Vendor Management System</p>
            </div>
        """, unsafe_allow_html=True)

        # Login form
        with st.container():
            st.markdown("""
                <div style="
                    background: white;
                    padding: 2rem;
                    border-radius: 10px;
                    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                ">
            """, unsafe_allow_html=True)

            st.markdown("### 🔐 Login to Continue")

            username = st.text_input("Username", placeholder="Enter your username", key="login_username")
            password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")

            col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
            with col_btn2:
                if st.button("🚀 Login", use_container_width=True):
                    if check_login(username, password):
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.rerun()
                    else:
                        st.error("❌ Invalid username or password")

            st.markdown("</div>", unsafe_allow_html=True)

            # Login credentials info
            st.info("💡 **Demo Credentials:**\n\nUsername: `admin`\n\nPassword: `admin123`")


def dashboard_page():
    """Display dashboard with metrics and overview"""
    display_header("📊 Dashboard", "Overview of your vendor management system")

    # Get metrics
    total_vendors = db.get_vendor_count()
    vendors_by_category = db.get_vendors_by_category()
    recent_vendors = db.get_recent_vendors()

    # Display metrics in cards
    col1, col2, col3 = st.columns(3)

    with col1:
        show_metric_card("Total Vendors", total_vendors, "👥")

    with col2:
        category_count = len(vendors_by_category)
        show_metric_card("Categories", category_count, "📂")

    with col3:
        recent_count = len(recent_vendors)
        show_metric_card("Recent Additions", recent_count, "🆕")

    # Two column layout for charts and recent vendors
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### 📈 Vendors by Category")
        if not vendors_by_category.empty:
            fig = px.bar(
                vendors_by_category,
                x='category',
                y='count',
                color='count',
                color_continuous_scale='Viridis',
                labels={'category': 'Category', 'count': 'Number of Vendors'}
            )
            fig.update_layout(showlegend=False, height=350)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No vendors added yet. Start by adding your first vendor!")

    with col2:
        st.markdown("### 🕒 Recently Added")
        if not recent_vendors.empty:
            for idx, row in recent_vendors.iterrows():
                icon = get_category_icon(row['category'])
                date = format_date(row['created_at'])
                st.markdown(f"""
                    <div style="
                        background: #f8f9fa;
                        padding: 10px;
                        border-radius: 5px;
                        margin: 5px 0;
                        border-left: 4px solid #667eea;
                    ">
                        <strong>{icon} {row['name']}</strong><br>
                        <small style="color: #666;">{row['category']} • {date}</small>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No recent vendors")


def add_vendor_page():
    """Display form to add new vendor"""
    display_header("➕ Add New Vendor", "Register a new vendor in the system")

    # Create form in a card layout
    col1, col2 = st.columns([2, 1])

    with col1:
        with st.form("add_vendor_form", clear_on_submit=True):
            st.markdown("### Vendor Information")

            # Vendor details
            vendor_name = st.text_input("Vendor Name *", placeholder="Enter vendor name")
            vendor_email = st.text_input("Email Address *", placeholder="vendor@example.com")
            vendor_phone = st.text_input("Phone Number *", placeholder="+1234567890")

            col_cat, col_addr = st.columns(2)
            with col_cat:
                vendor_category = st.selectbox(
                    "Category *",
                    ["Electronics", "Food", "Services", "Others"]
                )

            vendor_address = st.text_area("Address", placeholder="Enter vendor address")

            # Submit button
            submitted = st.form_submit_button("✅ Add Vendor", use_container_width=True)

            if submitted:
                # Validation
                if not vendor_name or not vendor_email or not vendor_phone:
                    st.error("❌ Please fill in all required fields marked with *")
                elif not validate_email(vendor_email):
                    st.error("❌ Please enter a valid email address")
                elif not validate_phone(vendor_phone):
                    st.error("❌ Please enter a valid phone number (10-15 digits)")
                else:
                    # Add vendor to database
                    success, message = db.add_vendor(
                        vendor_name,
                        vendor_email,
                        vendor_phone,
                        vendor_category,
                        vendor_address
                    )

                    if success:
                        st.success(f"✅ {message}")
                        st.balloons()
                    else:
                        st.error(f"❌ {message}")

    with col2:
        st.markdown("### 📋 Quick Guide")
        st.info("""
            **Required Fields:**
            - Vendor Name
            - Email Address
            - Phone Number
            - Category

            **Tips:**
            - Use valid email format
            - Phone should be 10-15 digits
            - Choose appropriate category
            - Address is optional but recommended
        """)


def vendor_list_page():
    """Display list of all vendors with search and delete functionality"""
    display_header("📋 Vendor List", "View and manage all vendors")

    # Search functionality
    col1, col2 = st.columns([3, 1])
    with col1:
        search_term = st.text_input("🔍 Search Vendors", placeholder="Search by name, email, or category...")

    # Get vendors data
    if search_term:
        vendors_df = db.search_vendors(search_term)
    else:
        vendors_df = db.get_all_vendors()

    # Display vendor count
    st.markdown(f"**Total Vendors:** {len(vendors_df)}")

    if not vendors_df.empty:
        # Format the dataframe for display
        display_df = vendors_df.copy()
        display_df['created_at'] = display_df['created_at'].apply(format_date)

        # Display vendors in a table
        st.dataframe(
            display_df,
            column_config={
                "id": st.column_config.NumberColumn("ID", width="small"),
                "name": st.column_config.TextColumn("Vendor Name", width="medium"),
                "email": st.column_config.TextColumn("Email", width="medium"),
                "phone": st.column_config.TextColumn("Phone", width="medium"),
                "category": st.column_config.TextColumn("Category", width="small"),
                "address": st.column_config.TextColumn("Address", width="large"),
                "created_at": st.column_config.TextColumn("Date Added", width="medium")
            },
            hide_index=True,
            use_container_width=True
        )

        # Delete vendor functionality
        st.markdown("### 🗑️ Delete Vendor")
        col1, col2 = st.columns([2, 2])

        with col1:
            vendor_to_delete = st.selectbox(
                "Select vendor to delete",
                options=vendors_df['id'].tolist(),
                format_func=lambda x: f"ID: {x} - {vendors_df[vendors_df['id']==x]['name'].values[0]}"
            )

        with col2:
            if st.button("🗑️ Delete Selected Vendor", type="secondary"):
                success, message = db.delete_vendor(vendor_to_delete)
                if success:
                    st.success(f"✅ {message}")
                    st.rerun()
                else:
                    st.error(f"❌ {message}")

    else:
        st.info("No vendors found. Add your first vendor to get started!")


def analytics_page():
    """Display analytics and visualizations"""
    display_header("📊 Analytics", "Visual insights into your vendor data")

    vendors_df = db.get_all_vendors()

    if vendors_df.empty:
        st.info("No data available for analytics. Please add vendors first.")
        return

    # Row 1: Category Distribution
    st.markdown("### 📂 Vendor Distribution by Category")

    col1, col2 = st.columns(2)

    with col1:
        # Pie chart
        category_data = db.get_vendors_by_category()
        fig_pie = px.pie(
            category_data,
            values='count',
            names='category',
            title='Category Distribution',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        # Bar chart
        fig_bar = px.bar(
            category_data,
            x='category',
            y='count',
            title='Vendors per Category',
            color='category',
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_bar.update_layout(showlegend=False)
        st.plotly_chart(fig_bar, use_container_width=True)

    # Row 2: Registration Trends
    st.markdown("### 📈 Vendor Registration Trends")

    trends_data = db.get_vendor_trends()
    if not trends_data.empty:
        fig_line = px.line(
            trends_data,
            x='date',
            y='count',
            title='Vendors Added Over Time',
            markers=True
        )
        fig_line.update_traces(line_color='#667eea', line_width=3)
        fig_line.update_layout(
            xaxis_title='Date',
            yaxis_title='Number of Vendors Added',
            hovermode='x unified'
        )
        st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.info("Not enough data to show trends yet.")

    # Row 3: Summary Statistics
    st.markdown("### 📊 Summary Statistics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Vendors", len(vendors_df))

    with col2:
        most_common = category_data.loc[category_data['count'].idxmax(), 'category'] if not category_data.empty else "N/A"
        st.metric("Most Common Category", most_common)

    with col3:
        avg_per_category = len(vendors_df) / len(category_data) if len(category_data) > 0 else 0
        st.metric("Avg per Category", f"{avg_per_category:.1f}")

    with col4:
        recent_count = len(db.get_recent_vendors(7))
        st.metric("Added This Week", recent_count)


def settings_page():
    """Display settings and information"""
    display_header("⚙️ Settings", "Application settings and information")

    tab1, tab2, tab3 = st.tabs(["👤 Account", "ℹ️ About", "🎨 Preferences"])

    with tab1:
        st.markdown("### Account Information")
        st.info(f"""
            **Username:** {st.session_state.username}

            **Role:** Administrator

            **Status:** Active
        """)

        if st.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.rerun()

    with tab2:
        st.markdown("### About VendorEase")
        st.markdown("""
            **VendorEase** is a comprehensive vendor management system designed to streamline
            vendor registration, tracking, and analytics.

            **Features:**
            - ✅ Vendor Registration
            - ✅ Search & Filter
            - ✅ Analytics Dashboard
            - ✅ Data Export
            - ✅ Secure Login

            **Version:** 1.0.0

            **Technology Stack:**
            - Python
            - Streamlit
            - SQLite
            - Plotly
            - Pandas

            ---
            **Developed for:** University Project Demonstration

            **License:** MIT License
        """)

    with tab3:
        st.markdown("### Appearance")
        st.info("Theme settings coming soon!")

        st.markdown("### Data Management")
        if st.button("📥 Export All Data to CSV"):
            vendors_df = db.get_all_vendors()
            if not vendors_df.empty:
                csv = vendors_df.to_csv(index=False)
                st.download_button(
                    label="⬇️ Download CSV",
                    data=csv,
                    file_name="vendors_export.csv",
                    mime="text/csv"
                )
            else:
                st.warning("No data to export")


def main():
    """Main application logic"""

    # Check if user is logged in
    if not st.session_state.logged_in:
        login_page()
        return

    # Apply custom CSS
    apply_custom_css()

    # Sidebar navigation
    with st.sidebar:
        st.markdown("""
            <div style="text-align: center; padding: 1rem 0; color: white;">
                <h1 style="color: white; margin: 0;">🏢</h1>
                <h2 style="color: white; margin: 0;">VendorEase</h2>
                <p style="color: rgba(255,255,255,0.8); font-size: 0.9rem;">Smart Vendor Management</p>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Navigation menu
        page = st.radio(
            "Navigation",
            ["📊 Dashboard", "➕ Add Vendor", "📋 Vendor List", "📈 Analytics", "⚙️ Settings"],
            label_visibility="collapsed"
        )

        st.markdown("---")

        # User info in sidebar
        st.markdown(f"""
            <div style="color: white; padding: 1rem; background: rgba(255,255,255,0.1); border-radius: 5px;">
                <p style="margin: 0; font-size: 0.9rem;">👤 Logged in as:</p>
                <p style="margin: 0; font-weight: bold;">{st.session_state.username}</p>
            </div>
        """, unsafe_allow_html=True)

    # Display selected page
    if page == "📊 Dashboard":
        dashboard_page()
    elif page == "➕ Add Vendor":
        add_vendor_page()
    elif page == "📋 Vendor List":
        vendor_list_page()
    elif page == "📈 Analytics":
        analytics_page()
    elif page == "⚙️ Settings":
        settings_page()


if __name__ == "__main__":
    main()
