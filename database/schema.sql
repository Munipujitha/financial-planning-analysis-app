-- Financial Planning and Analysis Application SQL Schema

CREATE TABLE IF NOT EXISTS business_units (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE,
    region VARCHAR(50) NOT NULL,
    owner VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS financial_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    external_record_id VARCHAR(100) NOT NULL UNIQUE,
    transaction_date DATE NOT NULL,
    fiscal_month VARCHAR(7) NOT NULL,
    business_unit_id INTEGER NOT NULL,
    category VARCHAR(100) NOT NULL,
    sub_category VARCHAR(100) NOT NULL,
    record_type VARCHAR(30) NOT NULL,
    amount FLOAT NOT NULL,
    source_system VARCHAR(100) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (business_unit_id) REFERENCES business_units(id)
);

CREATE INDEX IF NOT EXISTS idx_financial_records_fiscal_month
ON financial_records(fiscal_month);

CREATE INDEX IF NOT EXISTS idx_financial_records_record_type
ON financial_records(record_type);

CREATE INDEX IF NOT EXISTS idx_financial_records_business_unit
ON financial_records(business_unit_id);
