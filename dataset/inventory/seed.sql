-- SQL Study Guide: fictional inventory practice dataset, seed v1.0.0.
-- Every name and value is invented. E-mail addresses use the reserved
-- example.com domain. Load schema.sql first, in a disposable database.

INSERT INTO categories (category_id, name) VALUES
  (1, 'Cables'),
  (2, 'Hand Tools'),
  (3, 'Office Supplies'),
  (4, 'Storage');

INSERT INTO suppliers (supplier_id, name, country_code) VALUES
  (1, 'Atlas Parts Co.', 'BR'),
  (2, 'Blue Harbor Supply', 'US'),
  (3, 'Cedar Line Goods', 'ES');

INSERT INTO warehouses (warehouse_id, code, name) VALUES
  (1, 'WH-N', 'North Hub'),
  (2, 'WH-S', 'South Hub');

INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents, active) VALUES
  (1, 'CAB-001', 'USB-C cable 1 m', 1, 2, 1290, 1),
  (2, 'CAB-002', 'USB-C cable 2 m', 1, 2, 1690, 1),
  (3, 'CAB-003', 'HDMI cable 2 m', 1, 1, 2190, 1),
  (4, 'TOL-001', 'Screwdriver set', 2, 1, 3490, 1),
  (5, 'TOL-002', 'Tape measure 5 m', 2, 3, 1150, 1),
  (6, 'TOL-003', 'Utility knife', 2, 3, 890, 0),
  (7, 'OFF-001', 'Sticky notes pack', 3, 2, 450, 1),
  (8, 'OFF-002', 'Ballpoint pens (10)', 3, 1, 790, 1),
  (9, 'OFF-003', 'A4 paper ream', 3, 3, 2490, 1),
  (10, 'STO-001', 'Plastic bin 20 L', 4, 1, 1990, 1),
  (11, 'STO-002', 'Shelf divider', 4, 3, 690, 1),
  (12, 'STO-003', 'Label holder (5)', 4, 2, 540, 1);

INSERT INTO customers (customer_id, name, email) VALUES
  (1, 'Ana Example', 'ana@example.com'),
  (2, 'Bruno Sample', 'bruno@example.com'),
  (3, 'Carla Demo', 'carla@example.com'),
  (4, 'Diego Test', 'diego@example.com'),
  (5, 'Elena Mock', 'elena@example.com');

INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES
  (1, 1, '2026-01-05', 'shipped'),
  (2, 2, '2026-01-07', 'shipped'),
  (3, 1, '2026-01-12', 'pending'),
  (4, 3, '2026-01-15', 'cancelled'),
  (5, 4, '2026-01-20', 'shipped'),
  (6, 2, '2026-01-28', 'pending');

INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) VALUES
  (1, 1, 2, 1290),
  (1, 7, 5, 450),
  (2, 4, 1, 3490),
  (2, 9, 2, 2490),
  (3, 2, 1, 1690),
  (3, 12, 3, 540),
  (4, 10, 4, 1990),
  (5, 3, 1, 2190),
  (5, 5, 2, 1150),
  (5, 8, 3, 790),
  (6, 11, 6, 690),
  (6, 1, 1, 1290);

INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES
  (1, 1, 1, '2026-01-02', 50, 'receipt'),
  (2, 2, 1, '2026-01-02', 30, 'receipt'),
  (3, 3, 2, '2026-01-02', 20, 'receipt'),
  (4, 4, 1, '2026-01-03', 15, 'receipt'),
  (5, 5, 2, '2026-01-03', 25, 'receipt'),
  (6, 7, 1, '2026-01-03', 100, 'receipt'),
  (7, 8, 2, '2026-01-04', 60, 'receipt'),
  (8, 9, 1, '2026-01-04', 40, 'receipt'),
  (9, 10, 2, '2026-01-04', 12, 'receipt'),
  (10, 11, 2, '2026-01-04', 30, 'receipt'),
  (11, 12, 1, '2026-01-04', 45, 'receipt'),
  (12, 1, 1, '2026-01-05', -2, 'sale'),
  (13, 7, 1, '2026-01-05', -5, 'sale'),
  (14, 4, 1, '2026-01-07', -1, 'sale'),
  (15, 9, 1, '2026-01-07', -2, 'sale'),
  (16, 3, 2, '2026-01-20', -1, 'sale'),
  (17, 5, 2, '2026-01-20', -2, 'sale'),
  (18, 8, 2, '2026-01-20', -3, 'sale'),
  (19, 10, 2, '2026-01-22', -1, 'adjustment'),
  (20, 6, 2, '2026-01-25', 8, 'receipt');
