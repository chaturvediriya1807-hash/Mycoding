SELECT name 
FROM Students
WHERE marks IN(80,95
);


SELECT name
FROM Students
WHERE marks NOT IN(70,90);



SELECT s.name
FROM Students s
WHERE EXISTS (
    SELECT 1
    FROM Marks m
    WHERE m.student_id = s.student_id
);