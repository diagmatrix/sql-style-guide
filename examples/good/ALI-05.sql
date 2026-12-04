SELECT
    guests.full_name,
    guests.email,
    bookings.room_id,
    bookings.checked_in_at
FROM guests
INNER JOIN bookings
    ON guests.id = bookings.guest_id;
