SELECT
    doctors.full_name,
    appointments.scheduled_at
FROM doctors
INNER JOIN appointments
    ON doctors.id = appointments.doctor_id;
