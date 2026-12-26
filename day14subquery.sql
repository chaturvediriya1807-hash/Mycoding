SELECT name, marks
FROM Students
WHERE marks > (
    SELECT MIN(marks)
    FROM Students
)
AND marks < (
    SELECT MAX(marks)
    FROM Students
);