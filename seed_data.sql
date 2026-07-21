-- Seed Nurseries
INSERT INTO nursery (name, email, is_active, created_at) VALUES
('Green Valley Nursery', 'contact@greenvalley.com', true, NOW()),
('Bloom Garden Center', 'info@bloomgarden.com', true, NOW()),
('Tropical Paradise Plants', 'hello@tropicalparadise.com', true, NOW()),
('Urban Jungle Co.', 'support@urbanjungle.co', true, NOW()),
('Sunshine Succulents', 'orders@sunshinesucculents.com', true, NOW())
ON CONFLICT DO NOTHING;

-- Seed Users (all passwords are "Password@123" - hashed via argon2id)
INSERT INTO "user" (name, email, hashed_password, role, nursery_id, is_active, created_at) VALUES
('Admin User', 'admin@leafledger.com', '$argon2id$v=19$m=65536,t=3,p=4$qHL7RHAQZCfT7Q2OyEMmAw$puftAWU3cXJim71bZZuyAmlkQLs8Ypw/YHB7OILpb94', 'ADMIN', 1, true, NOW()),
('Jane Smith', 'jane@greenvalley.com', '$argon2id$v=19$m=65536,t=3,p=4$qHL7RHAQZCfT7Q2OyEMmAw$puftAWU3cXJim71bZZuyAmlkQLs8Ypw/YHB7OILpb94', 'USER', 1, true, NOW()),
('Bob Wilson', 'bob@bloomgarden.com', '$argon2id$v=19$m=65536,t=3,p=4$qHL7RHAQZCfT7Q2OyEMmAw$puftAWU3cXJim71bZZuyAmlkQLs8Ypw/YHB7OILpb94', 'USER', 2, true, NOW()),
('Alice Green', 'alice@tropicalparadise.com', '$argon2id$v=19$m=65536,t=3,p=4$qHL7RHAQZCfT7Q2OyEMmAw$puftAWU3cXJim71bZZuyAmlkQLs8Ypw/YHB7OILpb94', 'ADMIN', 3, true, NOW()),
('Charlie Brown', 'charlie@urbanjungle.co', '$argon2id$v=19$m=65536,t=3,p=4$qHL7RHAQZCfT7Q2OyEMmAw$puftAWU3cXJim71bZZuyAmlkQLs8Ypw/YHB7OILpb94', 'USER', 4, true, NOW())
ON CONFLICT DO NOTHING;

-- Seed Categories
INSERT INTO category (name, description, is_active, created_at) VALUES
('Succulents', 'Low-maintenance drought-resistant plants', true, NOW()),
('Tropical', 'Lush tropical plants for warm environments', true, NOW()),
('Flowering', 'Plants known for their beautiful blooms', true, NOW()),
('Herbs', 'Edible herbs for cooking and wellness', true, NOW()),
('Ferns', 'Shade-loving leafy green plants', true, NOW()),
('Cacti', 'Desert plants with spines and unique shapes', true, NOW())
ON CONFLICT DO NOTHING;

-- Seed Plants
INSERT INTO plant (name, description, scientific_name, category_id, price, stock_quantity, low_stock_threshold, difficulty_level, is_indoor, is_available, image_url, created_at) VALUES
('Aloe Vera', 'A versatile succulent known for its healing gel', 'Aloe barbadensis', 1, 12.99, 50, 5, 'EASY', true, true, NULL, NOW()),
('Snake Plant', 'Hardy indoor plant that purifies air', 'Sansevieria trifasciata', 1, 18.50, 35, 5, 'EASY', true, true, NULL, NOW()),
('Monstera Deliciosa', 'Iconic tropical plant with split leaves', 'Monstera deliciosa', 2, 45.00, 15, 3, 'MEDIUM', true, true, NULL, NOW()),
('Bird of Paradise', 'Stunning tropical plant with orange blooms', 'Strelitzia reginae', 2, 65.00, 8, 3, 'HARD', false, true, NULL, NOW()),
('Peace Lily', 'Elegant white flowering indoor plant', 'Spathiphyllum wallisii', 3, 22.00, 40, 5, 'EASY', true, true, NULL, NOW()),
('Orchid Phalaenopsis', 'Popular flowering orchid in various colors', 'Phalaenopsis spp.', 3, 35.00, 20, 5, 'MEDIUM', true, true, NULL, NOW()),
('Basil', 'Aromatic herb essential for Italian cooking', 'Ocimum basilicum', 4, 5.99, 100, 10, 'EASY', false, true, NULL, NOW()),
('Rosemary', 'Fragrant evergreen herb for cooking', 'Salvia rosmarinus', 4, 7.50, 80, 10, 'EASY', false, true, NULL, NOW()),
('Boston Fern', 'Classic hanging fern with arching fronds', 'Nephrolepis exaltata', 5, 19.99, 25, 5, 'MEDIUM', true, true, NULL, NOW()),
('Maidenhair Fern', 'Delicate fern with tiny fan-shaped leaves', 'Adiantum raddianum', 5, 16.00, 12, 3, 'HARD', true, true, NULL, NOW()),
('Golden Barrel Cactus', 'Round cactus with golden spines', 'Echinocactus grusonii', 6, 28.00, 18, 5, 'EASY', false, true, NULL, NOW()),
('Prickly Pear', 'Flat-padded cactus with edible fruit', 'Opuntia ficus-indica', 6, 22.50, 10, 3, 'EASY', false, true, NULL, NOW()),
('Fiddle Leaf Fig', 'Trendy indoor tree with large violin-shaped leaves', 'Ficus lyrata', 2, 55.00, 0, 3, 'HARD', true, false, NULL, NOW()),
('Lavender', 'Fragrant purple flowering herb', 'Lavandula angustifolia', 3, 9.99, 60, 10, 'EASY', false, true, NULL, NOW()),
('Pothos', 'Easy trailing vine perfect for beginners', 'Epipremnum aureum', 2, 14.00, 45, 5, 'EASY', true, true, NULL, NOW())
ON CONFLICT DO NOTHING;
