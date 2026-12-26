SELECT name, marks
FROM Students
WHERE marks > (
    SELECT MAX(marks)
    FROM Students
    WHERE marks < 80
);

SELECT name, marks
FROM Students
WHERE marks > (
    SELECT AVG(marks)
    FROM Students
);

SELECT name, marks
FROM Students
WHERE marks < (
    SELECT MAX(marks)
    FROM Students
);