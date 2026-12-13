-- Day 9: SQL Practice

-- 1. Display all students
SELECT * FROM Students;

-- 2. Find unique courses
SELECT DISTINCT course
FROM Students;

-- 3. Display first 2 students
SELECT * FROM Students
LIMIT 2;

-- 4. Display first unique course
SELECT DISTINCT course
FROM Students
LIMIT 1;