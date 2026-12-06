# College Fest SQL Database Project

## About the Project
This project is based on a College Fest Management Database using Python and MySQL.

It contains student details, event details, and event registration records. SQL JOIN queries are used to retrieve and analyze data from multiple tables.

## Technologies Used
- Python
- MySQL
- SQL
- phpMyAdmin
- VS Code

## Database Details

Database Name: `fest_db`

### Tables

**1. students**
- student_id
- student_name
- branch
- year
- referred_by

**2. events**
- event_id
- event_name
- fee_inr
- hall

**3. registrations**
- reg_id
- student_id
- event_id
- reg_date

## Project Files

| File Name | Description |
| make_fest_seed.py | Python script to generate sample data |
| fest_seed.sql | SQL file containing database, tables and records |
| fest_joins_part1.sql | SQL JOIN queries |

## SQL Tasks Completed

1. INNER JOIN – Display registration details with student and event information.
2. LEFT JOIN – Find students who have not registered for any event.
3. RIGHT JOIN – Find events that have no registrations.

## Dataset Summary

- Total Students: 60
- Total Events: 8
- Total Registrations: 200

## Expected Query Results

| Query | Rows |
| INNER JOIN | 200 |
| LEFT JOIN | 10 |
| RIGHT JOIN | 2 |

## How to Run

1. Import `fest_seed.sql` into MySQL/phpMyAdmin.
2. Select the `fest_db` database.
3. Open `fest_joins_part1.sql`.
4. Execute the SQL queries to see the results.