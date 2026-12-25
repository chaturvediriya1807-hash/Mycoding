SELECT Students.name, Courses.course_name, Marks.marks
FROM Students
INNER JOIN Courses
ON Students.course_id = Courses.course_id
INNER JOIN Marks
ON Students.student_id = Marks.student_id
WHERE Marks.marks >= 80
ORDER BY Marks.marks DESC;