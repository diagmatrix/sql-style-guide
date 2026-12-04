SELECT
    full_name,
    CASE
        WHEN grade_band = 'A' THEN 'Distinction'
        WHEN grade_band = 'B' THEN 'Merit'
        WHEN grade_band = 'C' THEN 'Pass'
        ELSE 'Fail'
    END AS grade_label
FROM assessments;
