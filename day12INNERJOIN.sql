SELECT Students.name, Marks.marks
FROM Students
INNER JOIN Marks
ON Students.student_id = Marks.student_id
WHERE Marks.marks >= 80;