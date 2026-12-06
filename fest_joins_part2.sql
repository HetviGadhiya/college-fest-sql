-- Task 1: SELF JOIN

SELECT s.student_name AS student,ref.student_name AS referred_by_name
FROM students s
INNER JOIN students ref
ON s.referred_by = ref.student_id
WHERE s.referred_by IS NOT NULL;

-- Task 2: Multiple JOIN

SELECT r.reg_id,s.student_name,e.event_name,e.fee_inr,ref.student_name AS referred_by_name
FROM registrations r
INNER JOIN students s
ON r.student_id = s.student_id
INNER JOIN events e
ON r.event_id = e.event_id
LEFT JOIN students ref
ON s.referred_by = ref.student_id;

-- Task 3: Insert 5 duplicate registrations

INSERT INTO registrations (reg_id, student_id, event_id)
VALUES
(201, 10, 4),
(202, 31, 6),
(203, 27, 2),
(204, 21, 3),
(205, 5, 6);

-- Task 3: Find duplicate registrations

SELECT s.student_name,e.event_name,
COUNT(*) AS total_registrations
FROM registrations r
INNER JOIN students s
ON r.student_id = s.student_id
INNER JOIN events e
ON r.event_id = e.event_id
GROUP BY r.student_id,r.event_id,s.student_name,e.event_name
HAVING COUNT(*) > 1;

-- Task 4: FULL JOIN using UNION

SELECT s.student_id,s.student_name,r.reg_id,r.event_id
FROM students s
LEFT JOIN registrations r
ON s.student_id = r.student_id
UNION
SELECT s.student_id,s.student_name,r.reg_id,r.event_id
FROM students s
RIGHT JOIN registrations r
ON s.student_id = r.student_id;
