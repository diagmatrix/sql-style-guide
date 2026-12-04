SELECT
    full_name,
    email,
    room_id,
    checked_in_at
FROM guests
INNER JOIN bookings
    ON guests.id = bookings.guest_id;
