## **EXTRA CREDIT — LIVE GOOGLE CLOUD DEPLOYMENT**

**Both the Flask application and PostgreSQL database are fully deployed on Google Cloud Platform (GCP).**

### **[CLICK HERE TO ACCESS THE LIVE JOB APPLICATION TRACKER](https://cs348-job-tracker-180138621067.us-central1.run.app/applications)**

### How to Use the Live Application

The default homepage displays a simple Hello World message from Stage 1. To access the actual Job Application Tracker, navigate to `/applications` using the link above.

From the Applications page, graders can:

- View all existing job applications.
- Add new job applications.
- Edit and delete existing applications.
- Generate reports filtered by company, status, and date range.
- Verify that changes to applications are reflected in the reports.

All changes are stored persistently in the cloud-hosted PostgreSQL database.

### Quick Access Links

- [Job Application Tracker](https://cs348-job-tracker-180138621067.us-central1.run.app/applications)
- [Add New Application](https://cs348-job-tracker-180138621067.us-central1.run.app/applications/new)
- [Database Connection Test](https://cs348-job-tracker-180138621067.us-central1.run.app/db-test)
- [Default Homepage](https://cs348-job-tracker-180138621067.us-central1.run.app/)

### Deployment Details

- **Application Hosting:** Google Cloud Run
- **Database Hosting:** Google Cloud SQL (PostgreSQL 17)
- **Region:** us-central1
- **Access:** Publicly accessible without authentication
- **Availability:** Through December 23, 2026, at 11:59 PM

---

# CS348 Semester Project - Job Application Tracker

Andrew Xiao

## Project Overview

This project is a web application that allows users to keep track of their job applications. Users can add, edit, and delete applications and generate reports based on company, application status, and date range.

## Technologies Used

- Python
- Flask
- PostgreSQL
- Psycopg
- HTML and CSS

## Database Design

The database consists of three tables:

- companies: Stores company IDs and company names.
- statuses: Stores status IDs and application status names.
- applications: Stores application IDs, company IDs, status IDs, roles, application dates, and notes.

Each table has its own primary key. The applications table uses company_id and status_id as foreign keys referencing the companies and statuses tables.

## Application Features

- Add, edit, and delete job applications.
- View all existing applications.
- Generate reports filtered by company, status, and date range.
- Display the total number of matching applications.
- Dynamically populate dropdown menus using data from the database.

## Setup and Running Instructions

Make sure Python and PostgreSQL are installed and PostgreSQL is running.

Create a virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create and initialize the database:

```bash
createdb cs348_project
psql -d cs348_project -f database/schema.sql
psql -d cs348_project -f database/seed.sql
psql -d cs348_project -f database/indexes.sql
```

Set the database connection and run the application:

```bash
export DATABASE_URL="postgresql:///cs348_project"
python app.py
```

Open http://127.0.0.1:5000 in a web browser.

## SQL Injection Protection

The application uses parameterized SQL queries through Psycopg. User inputs are passed separately from the SQL query using %s placeholders instead of directly inserting user inputs into SQL strings.

This is used when adding, editing, deleting, and filtering applications.

## Database Indexes

Three indexes were added to the applications table:

- idx_applications_company: Supports filtering reports by company_id.
- idx_applications_status: Supports filtering reports by status_id.
- idx_applications_date: Supports filtering reports by date_applied, including date ranges.

These indexes were selected because company, status, and application date are the main filtering options used in the report interface.

I tested the indexes using EXPLAIN ANALYZE. Since the current database contains very few records, PostgreSQL normally prefers sequential scans. I also disabled sequential scans temporarily to verify that PostgreSQL could use each index for its corresponding query.

## Transactions and Isolation Level

The application uses Psycopg connection context managers to manage transactions. Successful transactions are automatically committed, while transactions that encounter an exception are automatically rolled back.

So overall the  application uses PostgreSQL's default Read Committed isolation level. This prevents users from reading uncommitted changes made by other transactions.

So even though  the application is primarily designed for a single user, this isolation level also allows multiple users to access committed data concurrently. Consecutive queries within a transaction may see newly committed changes from another transaction.

I tested transactions using two separate PostgreSQL sessions and verified that committed changes became visible to the other session. I also tested automatic commits and rollbacks using test_transactions.py.

So then in general to  run the transaction test:

```bash
python test_transactions.py
```

## AI Usage

I used ChatGPT for guidance on project structure and development, including assistance with code, SQL queries, debugging, and understanding database concepts.

I verified the implementation by running the application locally, testing the application features, inspecting SQL query execution plans, and testing transaction commits, rollbacks, and isolation behavior.

## References

- Flask Documentation: https://flask.palletsprojects.com/
- PostgreSQL Documentation: https://www.postgresql.org/docs/
- Psycopg Documentation: https://www.psycopg.org/psycopg3/docs/

