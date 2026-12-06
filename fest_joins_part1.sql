-- Task 2: INNER JOIN
SELECT r.reg_id,s.student_name,e.event_name,e.fee_inr,r.reg_date
FROM registrations r
INNER JOIN students s
ON r.student_id = s.student_id
INNER JOIN events e
ON r.event_id = e.event_id;

-- Task 3: LEFT JOIN
SELECT s.student_id,s.student_name,r.reg_id
FROM students s
LEFT JOIN registrations r
ON s.student_id = r.student_id
WHERE r.reg_id IS NULL;

-- Task 4: RIGHT JOIN
SELECT e.event_id,e.event_name,r.reg_id
FROM registrations r
RIGHT JOIN events e
ON r.event_id = e.event_id
WHERE r.reg_id IS NULL;