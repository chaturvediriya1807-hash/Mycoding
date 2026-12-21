CREATE TABLE Employees(
emp_id INTEGER PRIMARY KEY,
name TEXT NOT NULL ,
email TEXT UNIQUE,
salary INTEGER CHECK( salary >0 ) );