CREATE OR REPLACE PROCEDURE calc_grades_and_ranks IS
BEGIN
    UPDATE student_results
    SET grade = CASE
        WHEN percentage >= 85 THEN 'A'
        WHEN percentage >= 70 THEN 'B'
        WHEN percentage >= 50 THEN 'C'
        WHEN percentage >= 35 THEN 'D'
        ELSE 'F'
    END;

    MERGE INTO student_results tgt
    USING (
        SELECT student_id, RANK() OVER (ORDER BY total_marks DESC) AS rnk
        FROM student_results
    ) src
    ON (tgt.student_id = src.student_id)
    WHEN MATCHED THEN UPDATE SET tgt.rank_no = src.rnk;

    COMMIT;
END;
/

EXEC calc_grades_and_ranks;

CREATE OR REPLACE VIEW vw_low_attendance AS
SELECT s.student_id, s.name, s.department, a.attendance_pct
FROM students s
JOIN attendance a ON s.student_id = a.student_id
WHERE a.low_attendance_flag = 'YES';

CREATE OR REPLACE VIEW vw_class_results AS
SELECT s.student_id, s.name, r.total_marks, r.absent_subjects, r.percentage, r.grade, r.rank_no, a.attendance_pct
FROM students s
JOIN student_results r ON s.student_id = r.student_id
JOIN attendance a ON s.student_id = a.student_id
ORDER BY r.rank_no, s.student_id;

SELECT * FROM vw_class_results;
SELECT * FROM vw_low_attendance;