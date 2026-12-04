SELECT
    full_name,
    CASE grade_band
        WHEN 'A' THEN 'Distinction'
        WHEN 'B' THEN 'Merit'
        WHEN 'C' THEN 'Pass'
        ELSE 'Fail'
    END AS grade_label
FROM assessments;
