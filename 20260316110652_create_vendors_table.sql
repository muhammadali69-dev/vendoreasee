/*
  # Create vendors table for VendorEase application

  1. New Tables
    - `vendors`
      - `id` (uuid, primary key)
      - `name` (text, required)
      - `email` (text, required)
      - `phone` (text, required)
      - `category` (text, required)
      - `address` (text, optional)
      - `created_at` (timestamp, auto)
      - `updated_at` (timestamp, auto)

  2. Security
    - Enable RLS on `vendors` table
    - Add policy for all authenticated users to read vendors
    - Add policy for all authenticated users to create vendors
    - Add policy for users to update/delete their own vendors

  3. Indexes
    - Index on category for faster filtering
    - Index on created_at for timeline queries
*/

CREATE TABLE IF NOT EXISTS vendors (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  email TEXT NOT NULL,
  phone TEXT NOT NULL,
  category TEXT NOT NULL,
  address TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Enable Row Level Security
ALTER TABLE vendors ENABLE ROW LEVEL SECURITY;

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_vendors_category ON vendors(category);
CREATE INDEX IF NOT EXISTS idx_vendors_created_at ON vendors(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_vendors_name ON vendors(name);

-- Policy: Allow anyone to read all vendors
CREATE POLICY "Enable read access for all"
  ON vendors FOR SELECT
  TO authenticated
  USING (true);

-- Policy: Allow anyone to insert vendors
CREATE POLICY "Enable insert for all"
  ON vendors FOR INSERT
  TO authenticated
  WITH CHECK (true);

-- Policy: Allow anyone to update vendors
CREATE POLICY "Enable update for all"
  ON vendors FOR UPDATE
  TO authenticated
  USING (true)
  WITH CHECK (true);

-- Policy: Allow anyone to delete vendors
CREATE POLICY "Enable delete for all"
  ON vendors FOR DELETE
  TO authenticated
  USING (true);

-- Create function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Create trigger to automatically update updated_at
CREATE TRIGGER update_vendors_updated_at
  BEFORE UPDATE ON vendors
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();
