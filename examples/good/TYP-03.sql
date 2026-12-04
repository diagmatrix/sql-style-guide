CREATE TABLE bookings (
    room_id     INTEGER   NOT NULL,
    guest_id    INTEGER   NOT NULL,
    booked_at   TIMESTAMP NOT NULL,
    is_paid     BOOLEAN   NOT NULL DEFAULT false,
    total_price NUMERIC   NOT NULL DEFAULT 0,

    PRIMARY KEY (room_id, booked_at)
);
