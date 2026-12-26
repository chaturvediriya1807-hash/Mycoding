CREATE TABLE Departments (
    dept_id INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL
);
CREATE TABLE Employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT,
    dept_id INTEGER,
    FOREIGN KEY (dept_id)
    REFERENCES Departments(dept_id)
    ON DELETE CASCADE
);
