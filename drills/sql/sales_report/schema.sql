BEGIN;

CREATE TABLE stores (
    store_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    plan_rub INTEGER NOT NULL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    store_id INTEGER NOT NULL REFERENCES stores(store_id),
    buyer_id INTEGER NOT NULL,
    day TEXT NOT NULL,
    status TEXT NOT NULL,
    amount_rub INTEGER
);

INSERT INTO stores (store_id, name, plan_rub) VALUES
    (1, 'North', 500),
    (2, 'East', 0),
    (3, 'North', 200),
    (4, 'West', 50),
    (5, 'South', 400),
    (6, 'Park', 100),
    (7, 'Hill', 0);

INSERT INTO orders (order_id, store_id, buyer_id, day, status, amount_rub) VALUES
    (1, 1, 7, '2026-12-23', 'paid', 250),
    (2, 1, 7, '2026-12-29', 'paid', 250),
    (3, 1, 8, '2026-12-25', 'paid', NULL),
    (4, 3, 7, '2026-12-24', 'paid', NULL),
    (5, 4, 9, '2026-12-22', 'paid', 90),
    (6, 4, 9, '2026-12-30', 'paid', 100),
    (7, 4, 8, '2026-12-26', 'cancelled', 60),
    (8, 5, 9, '2026-12-26', 'paid', 500),
    (9, 6, 6, '2026-12-28', 'paid', 80),
    (10, 7, 3, '2026-12-26', 'paid', 0);

COMMIT;
