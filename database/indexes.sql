-- Stage 3: Indexes for filtered application reports

-- Supports filtering applications by company
CREATE INDEX IF NOT EXISTS idx_applications_company
ON applications(company_id);

-- Supports filtering applications by status
CREATE INDEX IF NOT EXISTS idx_applications_status
ON applications(status_id);

-- Supports filtering applications by date range
CREATE INDEX IF NOT EXISTS idx_applications_date
ON applications(date_applied);
