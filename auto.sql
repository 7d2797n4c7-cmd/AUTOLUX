-- =========================================
-- AUTOLUX FULL DATABASE FINAL
-- FULLY FILLED DATABASE
-- NO EMPTY MODELS
-- =========================================

-- =========================================
-- RESET
-- =========================================

DROP TABLE IF EXISTS favorites CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS payment_methods CASCADE;
DROP TABLE IF EXISTS order_statuses CASCADE;
DROP TABLE IF EXISTS delivery_cities CASCADE;
DROP TABLE IF EXISTS users CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS service_categories CASCADE;
DROP TABLE IF EXISTS car_models CASCADE;
DROP TABLE IF EXISTS car_brands CASCADE;

-- =========================================
-- BRANDS
-- =========================================

CREATE TABLE car_brands(

    id SERIAL PRIMARY KEY,

    name TEXT,

    image TEXT

);

-- =========================================
-- MODELS
-- =========================================

CREATE TABLE car_models(

    id SERIAL PRIMARY KEY,

    name TEXT,

    brand_id INTEGER REFERENCES car_brands(id)

);

-- =========================================
-- CATEGORIES
-- =========================================

CREATE TABLE service_categories(

    id SERIAL PRIMARY KEY,

    name TEXT

);

-- =========================================
-- PRODUCTS
-- =========================================

CREATE TABLE products(

    id SERIAL PRIMARY KEY,

    title TEXT,

    description TEXT,

    price INTEGER,

    image TEXT,

    brand TEXT,

    model_id INTEGER REFERENCES car_models(id),

    category_id INTEGER REFERENCES service_categories(id)

);

-- =========================================
-- USERS
-- =========================================

CREATE TABLE users(

    id SERIAL PRIMARY KEY,

    username TEXT,

    password TEXT

);

-- =========================================
-- DELIVERY
-- =========================================

CREATE TABLE delivery_cities(

    id SERIAL PRIMARY KEY,

    name TEXT,

    delivery_days TEXT,

    delivery_price INTEGER

);

-- =========================================
-- PAYMENTS
-- =========================================

CREATE TABLE payment_methods(

    id SERIAL PRIMARY KEY,

    name TEXT

);

-- =========================================
-- ORDER STATUS
-- =========================================

CREATE TABLE order_statuses(

    id SERIAL PRIMARY KEY,

    name TEXT

);

-- =========================================
-- ORDERS
-- =========================================

CREATE TABLE orders(

    id SERIAL PRIMARY KEY,

    user_id INTEGER REFERENCES users(id),

    product_id INTEGER REFERENCES products(id),

    full_name TEXT,

    phone TEXT,

    city_id INTEGER REFERENCES delivery_cities(id),

    address TEXT,

    payment_method_id INTEGER REFERENCES payment_methods(id),

    status_id INTEGER REFERENCES order_statuses(id),

    comment TEXT,

    total_price INTEGER,

    created_at TIMESTAMP DEFAULT NOW()

);

-- =========================================
-- CATEGORIES
-- =========================================

INSERT INTO service_categories(name)

VALUES

('ТО'),
('Запчасти');

-- =========================================
-- BRANDS
-- =========================================

INSERT INTO car_brands(name,image)

VALUES

('BMW','/static/brands/bmw.png'),
('Mercedes','/static/brands/mercedes.png'),
('Audi','/static/brands/audi.png'),
('Toyota','/static/brands/toyota.png'),
('Lexus','/static/brands/lexus.png'),
('Porsche','/static/brands/porsche.png'),
('Volkswagen','/static/brands/volkswagen.png'),
('Hyundai','/static/brands/hyundai.png'),
('Kia','/static/brands/kia.png'),
('Nissan','/static/brands/nissan.png'),
('Lada','/static/brands/lada.png'),
('Saab','/static/brands/saab.png');

-- =========================================
-- MODELS
-- =========================================

INSERT INTO car_models(name,brand_id)

VALUES

-- BMW

('E34',1),
('E39',1),
('E46',1),
('E60',1),
('F10',1),
('G30',1),
('M5 F90',1),

-- MERCEDES

('W124',2),
('W140',2),
('W210',2),
('W211',2),
('W222',2),
('C63 AMG',2),

-- AUDI

('A6 C5',3),
('A6 C6',3),
('A7',3),
('RS6',3),
('RS7',3),
('Q8',3),

-- TOYOTA

('Camry 40',4),
('Camry 70',4),
('Corolla',4),
('Prado 150',4),
('Land Cruiser 200',4),

-- LEXUS

('IS250',5),
('GS300',5),
('LS460',5),
('RX350',5),
('LX570',5),

-- PORSCHE

('911 Carrera',6),
('911 Turbo S',6),
('Panamera',6),
('Cayenne',6),
('Taycan',6),

-- VOLKSWAGEN

('Passat B5',7),
('Passat B6',7),
('Golf 4',7),
('Golf 7',7),
('Touareg',7),

-- HYUNDAI

('Elantra',8),
('Sonata',8),
('Santa Fe',8),
('Tucson',8),
('Accent',8),

-- KIA

('Rio',9),
('K5',9),
('Sportage',9),
('Sorento',9),
('Cerato',9),

-- NISSAN

('Teana',10),
('Skyline',10),
('Patrol',10),
('X-Trail',10),
('Almera',10),

-- LADA

('Vesta',11),
('Granta',11),
('Priora',11),
('Niva',11),
('2114',11),

-- SAAB

('9-3',12),
('9-5',12),
('900',12),
('9000',12),
('96',12);

-- =========================================
-- DELIVERY CITIES
-- =========================================

INSERT INTO delivery_cities(

    name,
    delivery_days,
    delivery_price

)

VALUES

('Алматы','1-2 дня',3500),
('Астана','1-3 дня',4000),
('Шымкент','2-4 дня',4500),
('Караганда','2-3 дня',3500),
('Кокшетау','2-4 дня',4000),
('Актобе','3-5 дней',5000);

-- =========================================
-- PAYMENTS
-- =========================================

INSERT INTO payment_methods(name)

VALUES

('Kaspi'),
('Halyk'),
('Картой'),
('Наличными');













-- =========================================
-- ADMIN USER
-- =========================================

INSERT INTO users(

    username,
    password

)

VALUES(

    'admin',
    'admin'

)

ON CONFLICT DO NOTHING;

ALTER TABLE products
ADD COLUMN stock INTEGER DEFAULT 50;

ALTER TABLE products
ADD COLUMN sold INTEGER DEFAULT 0;

ALTER TABLE products
ADD COLUMN views INTEGER DEFAULT 0;


CREATE TABLE IF NOT EXISTS customer_stats (

    id SERIAL PRIMARY KEY,

    user_id INTEGER UNIQUE REFERENCES users(id),

    total_orders INTEGER DEFAULT 0,

    total_spent INTEGER DEFAULT 0,

    last_order TIMESTAMP

);




SELECT column_name
FROM information_schema.columns
WHERE table_name = 'products'
ORDER BY ordinal_position;

SELECT column_name
FROM information_schema.columns
WHERE table_name = 'products';
SELECT current_database();

ALTER TABLE products
ADD COLUMN stock INTEGER DEFAULT 50;

ALTER TABLE products
ADD COLUMN sold INTEGER DEFAULT 0;

ALTER TABLE products
ADD COLUMN stock INTEGER DEFAULT 50;

ALTER TABLE products
ADD COLUMN sold INTEGER DEFAULT 0;

CREATE TABLE IF NOT EXISTS customer_stats(

    id SERIAL PRIMARY KEY,

    user_id INTEGER UNIQUE REFERENCES users(id),

    total_orders INTEGER DEFAULT 0,

    total_spent INTEGER DEFAULT 0,

    last_order TIMESTAMP

);

ALTER TABLE products
ADD COLUMN IF NOT EXISTS stock INTEGER DEFAULT 50;

ALTER TABLE products
ADD COLUMN IF NOT EXISTS sold INTEGER DEFAULT 0;


CREATE TABLE admin_logs(

    id SERIAL PRIMARY KEY,

    action TEXT,

    created_at TIMESTAMP DEFAULT NOW()

);

-- =========================================
-- ORDER STATUS
-- =========================================

INSERT INTO order_statuses(name)

VALUES

('Новый'),
('Подтвержден'),
('В сборке'),
('Отправлен'),
('Доставлен');

-- =========================================
-- FULL PRODUCTS FOR EVERY MODEL
-- =========================================

DO $$

DECLARE

    m RECORD;

BEGIN

FOR m IN SELECT * FROM car_models LOOP

    -- =====================================
    -- ТО
    -- =====================================

      INSERT INTO products(

        title,
        description,
        price,
        image,
        brand,
        model_id,
        category_id

    )

    VALUES

    (
        'Motul 8100 5W40',
        'Синтетическое моторное масло',
        38000,
        '/static/products/motul.webp',
        'Motul',
        m.id,
        1
    ),

    (
        'Liqui Moly TopTec',
        'Немецкое премиальное масло',
        42000,
        '/static/products/liquimoly.webp',
        'Liqui Moly',
        m.id,
        1
    ),

    (
        'Mobil 1 ESP',
        'Премиальное масло',
        36000,
        '/static/products/mobil1.webp',
        'Mobil',
        m.id,
        1
    ),

    (
        'Bosch Oil Filter',
        'Масляный фильтр',
        12000,
        '/static/products/BOSCH.webp',
        'Bosch',
        m.id,
        1
    ),

    (
        'Mahle Air Filter',
        'Воздушный фильтр',
        15000,
        '/static/products/MAHNLE.webp',
        'Mahle',
        m.id,
        1
    ),

    (
        'Mann Cabin Filter',
        'Салонный фильтр',
        17000,
        '/static/products/filter.webp',
        'Mann',
        m.id,
        1
    ),

    (
        'ZF Transmission Fluid',
        'Трансмиссионная жидкость',
        54000,
        '/static/products/zf.webp',
        'ZF',
        m.id,
        1
    ),

    (
        'Power Steering Fluid',
        'Жидкость ГУР',
        15000,
        '/static/products/Power Steering Fluid.webp',
        'STP',
        m.id,
        1
    ),

    (
        'ATE Premium Fluid',
        'Тормозная жидкость',
        18000,
        '/static/products/ate.webp',
        'ATE',
        m.id,
        1
    ),

    (
        'NGK Service Kit',
        'Комплект обслуживания',
        28000,
        '/static/products/NGK.webp',
        'NGK',
        m.id,
        1
    );

    -- =====================================
    -- ЗАПЧАСТИ
    -- =====================================

    INSERT INTO products(

        title,
        description,
        price,
        image,
        brand,
        model_id,
        category_id

    )

    VALUES

    (
        'Brembo Brake Kit',
        'Тормозная система',
        260000,
        '/static/products/brembo.webp',
        'Brembo',
        m.id,
        2
    ),

    (
        'ATE Brake Discs',
        'Тормозные диски',
        180000,
        '/static/products/ate.webp',
        'ATE',
        m.id,
        2
    ),

    (
        'TRW Brake Pads',
        'Тормозные колодки',
        85000,
        '/static/products/trw.webp',
        'TRW',
        m.id,
        2
    ),

    (
        'NGK Spark Plugs',
        'Свечи зажигания',
        48000,
        '/static/products/NGK.webp',
        'NGK',
        m.id,
        2
    ),

    (
        'Bosch Ignition Coils',
        'Катушки зажигания',
        110000,
        '/static/products/BOSCH.webp',
        'Bosch',
        m.id,
        2
    ),

    (
        'Bilstein Suspension Kit',
        'Комплект подвески',
        420000,
        '/static/products/bilshtein.webp',
        'Bilstein',
        m.id,
        2
    ),

    (
        'Lemforder Arms',
        'Рычаги подвески',
        160000,
        '/static/products/lemforder.webp',
        'Lemforder',
        m.id,
        2
    ),

    (
        'Передний бампер',
        'Оригинальный бампер',
        180000,
        '/static/products/bumper.webp',
        'OEM',
        m.id,
        2
    ),

    (
        'LED Фара',
        'LED оптика',
        320000,
        '/static/products/LED.webp',
        'Hella',
        m.id,
        2
    ),

    (
        'Кожаный руль',
        'Premium steering wheel',
        145000,
        '/static/products/DRIVER STERING WHEEL.webp',
        'Recaro',
        m.id,
        2
    ),

    (
        'Сиденья Recaro',
        'Спортивные сиденья',
        520000,
        '/static/products/recaro.webp',
        'Recaro',
        m.id,
        2
    ),

    (
        'Android Multimedia',
        'Android мультимедиа',
        280000,
        '/static/products/android.webp',
        'Android',
        m.id,
        2
    ),

    (
        'Performance Steering',
        'Performance steering wheel',
        175000,
        '/static/products/DRIVER STERING WHEEL.webp',
        'BMW M',
        m.id,
        2
    ),

    (
        'Premium LED Kit',
        'LED комплект освещения',
        95000,
        '/static/products/LED.webp',
        'Hella',
        m.id,
        2
    ),

    (
        'Sport Suspension',
        'Спортивная подвеска',
        390000,
        '/static/products/bilshtein.webp',
        'Bilstein',
        m.id,
        2
    );

END LOOP;

END $$;

-- =========================================
-- IMAGES
-- =========================================

/*

CREATE:

static/

├── brands/
├── products/

-----------------------------------------

BRANDS:

bmw.png
mercedes.png
audi.png
toyota.png
lexus.png
porsche.png
volkswagen.png
hyundai.png
kia.png
nissan.png
lada.png
saab.png

-----------------------------------------

PRODUCTS:

motul.webp
liquimoly.webp
mobil1.webp
filter.webp
airfilter.webp
cabin.webp
zf.webp
brakefluid.webp
coolant.webp
psf.webp
brembo.webp
discs.webp
pads.webp
ngk.webp
coils.webp
bilstein.webp
arms.webp
bumper.webp
headlight.webp
steering.webp
seats.webp
display.webp

*/