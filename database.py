"""
Database operations for VendorEase application
Handles all Supabase database interactions
"""

import os
from supabase import create_client, Client
import pandas as pd
from datetime import datetime
import streamlit as st


class VendorDatabase:
    """Manages all database operations for vendor management using Supabase"""

    def __init__(self):
        """Initialize Supabase connection"""
        self.supabase_url = os.getenv("SUPABASE_URL")
        self.supabase_key = os.getenv("SUPABASE_ANON_KEY")

        if not self.supabase_url or not self.supabase_key:
            raise ValueError("SUPABASE_URL and SUPABASE_ANON_KEY must be set in environment variables")

        self.client: Client = create_client(self.supabase_url, self.supabase_key)

    def add_vendor(self, name, email, phone, category, address):
        """Add a new vendor to the database"""
        try:
            data = {
                "name": name,
                "email": email,
                "phone": phone,
                "category": category,
                "address": address or ""
            }

            response = self.client.table("vendors").insert(data).execute()

            if response.data:
                return True, "Vendor added successfully!"
            else:
                return False, "Failed to add vendor"
        except Exception as e:
            return False, f"Error adding vendor: {str(e)}"

    def get_all_vendors(self):
        """Retrieve all vendors from database"""
        try:
            response = self.client.table("vendors").select("*").order("created_at", desc=True).execute()

            if response.data:
                df = pd.DataFrame(response.data)
                return df
            else:
                return pd.DataFrame()
        except Exception as e:
            st.error(f"Error retrieving vendors: {str(e)}")
            return pd.DataFrame()

    def delete_vendor(self, vendor_id):
        """Delete a vendor by ID"""
        try:
            response = self.client.table("vendors").delete().eq("id", vendor_id).execute()

            if response:
                return True, "Vendor deleted successfully!"
            else:
                return False, "Failed to delete vendor"
        except Exception as e:
            return False, f"Error deleting vendor: {str(e)}"

    def search_vendors(self, search_term):
        """Search vendors by name, email, or category"""
        try:
            # Get all vendors and filter in Python for flexibility
            response = self.client.table("vendors").select("*").execute()

            if response.data:
                df = pd.DataFrame(response.data)
                # Filter by search term
                search_lower = search_term.lower()
                mask = (
                    df['name'].str.lower().str.contains(search_lower, na=False) |
                    df['email'].str.lower().str.contains(search_lower, na=False) |
                    df['category'].str.lower().str.contains(search_lower, na=False)
                )
                return df[mask].sort_values('created_at', ascending=False)
            else:
                return pd.DataFrame()
        except Exception as e:
            st.error(f"Error searching vendors: {str(e)}")
            return pd.DataFrame()

    def get_vendor_count(self):
        """Get total number of vendors"""
        try:
            response = self.client.table("vendors").select("id", count="exact").execute()
            return len(response.data) if response.data else 0
        except Exception as e:
            st.error(f"Error getting vendor count: {str(e)}")
            return 0

    def get_vendors_by_category(self):
        """Get vendor count grouped by category"""
        try:
            response = self.client.table("vendors").select("category").execute()

            if response.data:
                df = pd.DataFrame(response.data)
                category_counts = df['category'].value_counts().reset_index()
                category_counts.columns = ['category', 'count']
                return category_counts
            else:
                return pd.DataFrame()
        except Exception as e:
            st.error(f"Error getting vendors by category: {str(e)}")
            return pd.DataFrame()

    def get_recent_vendors(self, limit=5):
        """Get recently added vendors"""
        try:
            response = self.client.table("vendors").select("name, category, created_at").order(
                "created_at", desc=True
            ).limit(limit).execute()

            if response.data:
                return pd.DataFrame(response.data)
            else:
                return pd.DataFrame()
        except Exception as e:
            st.error(f"Error getting recent vendors: {str(e)}")
            return pd.DataFrame()

    def get_vendor_trends(self):
        """Get vendor registration trends by date"""
        try:
            response = self.client.table("vendors").select("created_at").order("created_at", desc=False).execute()

            if response.data:
                df = pd.DataFrame(response.data)
                # Convert created_at to datetime and extract date
                df['created_at'] = pd.to_datetime(df['created_at'])
                df['date'] = df['created_at'].dt.date

                # Count vendors per date
                trends = df.groupby('date').size().reset_index(name='count')
                return trends
            else:
                return pd.DataFrame()
        except Exception as e:
            st.error(f"Error getting vendor trends: {str(e)}")
            return pd.DataFrame()
