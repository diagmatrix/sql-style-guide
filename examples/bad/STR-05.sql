SELECT
    doctors.full_name,
    appointments.scheduled_at
FROM doctors
INNER JOIN appointments
    ON appointments.doctor_id = doctors.id;
