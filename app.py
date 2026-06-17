# =========================================
# AUTOLUX FULL FINAL APP.PY
# PSEUDO PAYMENT VERSION
# =========================================

from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import session

import psycopg2
import feedparser
import time

# =========================================
# APP
# =========================================

app = Flask(__name__)

app.secret_key = "AUTOLUX_SECRET"

# =========================================
# DATABASE
# =========================================

def db():

    return psycopg2.connect(

        dbname="autolux",
        user="postgres",
        password="142536",
        host="localhost"

    )

# =========================================
# NEWS CACHE
# =========================================

cached_news = []
last_update = 0

# =========================================
# GET NEWS
# =========================================

def get_news():

    global cached_news
    global last_update

    if time.time() - last_update < 600:
        return cached_news

    feeds = [

        "https://kolesa.kz/content/news/feed/",
        "https://motor.ru/rss",
        "https://www.zr.ru/rss/news/",
        "https://www.autoreview.ru/rss"

    ]

    all_news = []

    import re

    for url in feeds:

        try:

            feed = feedparser.parse(url)

            for entry in feed.entries[:8]:

                image = "/static/default-news.jpg"

                try:

                    # media_content
                    if "media_content" in entry:
                        image = entry.media_content[0]["url"]

                    # картинка из summary
                    elif hasattr(entry, "summary"):

                        match = re.search(
                            r'<img[^>]+src="([^"]+)"',
                            entry.summary
                        )

                        if match:
                            image = match.group(1)

                except:
                    pass

                all_news.append({

                    "title": entry.title,

                    "text": entry.summary[:250]
                    if hasattr(entry, "summary")
                    else "",

                    "link": entry.link,

                    "image": image

                })

        except:
            pass

    cached_news = all_news
    last_update = time.time()

    return cached_news

# =========================================
# HOME
# =========================================

@app.route("/")
def home():

    news = get_news()

    conn = db()
    cur = conn.cursor()

    cur.execute("""

        SELECT *
        FROM car_brands

        ORDER BY name

    """)

    brands = cur.fetchall()

    conn.close()

    return render_template(

        "news.html",

        news=news,
        brands=brands

    )

# =========================================
# REGISTER
# =========================================

@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = db()
        cur = conn.cursor()

        cur.execute("""

            INSERT INTO users(

                username,
                password

            )

            VALUES(%s,%s)

        """,(

            username,
            password

        ))

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

# =========================================
# LOGIN
# =========================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        # ADMIN
        if username == "admin" and password == "admin":

            session.clear()

            session["admin"] = True
            session["username"] = "Administrator"

            return redirect("/admin")

        conn = db()
        cur = conn.cursor()

        cur.execute("""

            SELECT *

            FROM users

            WHERE username=%s
            AND password=%s

        """,(

            username,
            password

        ))

        user = cur.fetchone()

        conn.close()

        if user:

            session["user_id"] = user[0]
            session["username"] = user[1]

            return redirect("/profile")

    return render_template("login.html")
# =========================================
# LOGOUT
# =========================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

# =========================================
# PROFILE
# =========================================

@app.route("/profile")
def profile():

    if "user_id" not in session:

        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""

        SELECT

            orders.id,
            order_statuses.name,
            products.title,
            products.image,
            orders.total_price,
            orders.created_at

        FROM orders

        JOIN order_statuses
        ON order_statuses.id = orders.status_id

        JOIN products
        ON products.id = orders.product_id

        WHERE orders.user_id=%s

        ORDER BY orders.created_at DESC

    """,(

        session["user_id"],

    ))

    orders_data = cur.fetchall()

    conn.close()

    return render_template(

        "profile.html",

        orders_data=orders_data

    )

# =========================================
# ORDER PAGE
# =========================================

@app.route("/order/<int:id>")
def order_view(id):

    if "user_id" not in session:

        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""

        SELECT

            orders.id,
            orders.full_name,
            orders.phone,
            orders.address,
            orders.comment,
            orders.total_price,
            orders.created_at,

            products.title,
            products.image,
            products.description,

            delivery_cities.name,
            delivery_cities.delivery_days,

            payment_methods.name,

            order_statuses.name

        FROM orders

        JOIN products
        ON products.id = orders.product_id

        JOIN delivery_cities
        ON delivery_cities.id = orders.city_id

        JOIN payment_methods
        ON payment_methods.id = orders.payment_method_id

        JOIN order_statuses
        ON order_statuses.id = orders.status_id

        WHERE orders.id=%s
        AND orders.user_id=%s

    """,(

        id,
        session["user_id"]

    ))

    order = cur.fetchone()

    conn.close()

    if not order:

        return redirect("/profile")

    return render_template(

        "order.html",

        order=order

    )

# =========================================
# BRANDS
# =========================================

@app.route("/brand/<int:id>")
def models(id):

    conn = db()
    cur = conn.cursor()

    cur.execute("""

        SELECT *
        FROM car_brands

        WHERE id=%s

    """,(id,))

    brand = cur.fetchone()

    cur.execute("""

        SELECT *
        FROM car_models

        WHERE brand_id=%s

        ORDER BY name

    """,(id,))

    models = cur.fetchall()

    conn.close()

    return render_template(

        "models.html",

        brand=brand,
        models=models

    )

# =========================================
# CATALOG
# =========================================

@app.route("/model/<int:id>")
def catalog(id):

    tab = request.args.get("tab","to")

    conn = db()
    cur = conn.cursor()

    cur.execute("""

        SELECT *
        FROM car_models

        WHERE id=%s

    """,(id,))

    model = cur.fetchone()

    search = request.args.get("search")
    brand = request.args.get("brand")

    if tab == "to":

        query = """

            SELECT *
            FROM products

            WHERE model_id=%s
            AND category_id=1

        """

    else:

        query = """

            SELECT *
            FROM products

            WHERE model_id=%s
            AND category_id=2

        """

    params = [id]

    if search:

        query += " AND title ILIKE %s "
        params.append(f"%{search}%")

    if brand:

        query += " AND brand=%s "
        params.append(brand)

    query += " ORDER BY price ASC "

    cur.execute(query, tuple(params))

    products = cur.fetchall()

    cur.execute("""

        SELECT DISTINCT brand
        FROM products

        WHERE model_id=%s

    """,(id,))

    brands = cur.fetchall()

    conn.close()

    return render_template(

        "catalog.html",

        products=products,
        tab=tab,
        model=model,
        brands=brands

    )

# =========================================
# BUY
# =========================================

@app.route("/buy/<int:id>", methods=["GET","POST"])
def buy(id):

    if "user_id" not in session:

        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""

        SELECT *
        FROM products

        WHERE id=%s

    """,(id,))

    product = cur.fetchone()

    cur.execute("""

        SELECT *
        FROM delivery_cities

    """)

    cities = cur.fetchall()

    cur.execute("""

        SELECT *
        FROM payment_methods

    """)

    payments = cur.fetchall()

    if request.method == "POST":

        full_name = request.form["full_name"]
        phone = request.form["phone"]
        city_id = request.form["city_id"]
        address = request.form["address"]
        payment_method_id = request.form["payment_method_id"]
        comment = request.form["comment"]

        cur.execute("""

            SELECT delivery_price
            FROM delivery_cities

            WHERE id=%s

        """,(city_id,))

        delivery_price = cur.fetchone()[0]

        total_price = product[3] + delivery_price

        cur.execute("""

            INSERT INTO orders(

                user_id,
                product_id,
                full_name,
                phone,
                city_id,
                address,
                payment_method_id,
                status_id,
                comment,
                total_price

            )

            VALUES(

                %s,%s,%s,%s,%s,
                %s,%s,%s,%s,%s

            )

        """,(

            session["user_id"],
            id,
            full_name,
            phone,
            city_id,
            address,
            payment_method_id,
            1,
            comment,
            total_price

        ))

        conn.commit()
        conn.close()

        return redirect("/profile")

    conn.close()

    return render_template(

        "buy.html",

        product=product,
        cities=cities,
        payments=payments

    )

# =========================================
# PSEUDO PAYMENT
# =========================================

@app.route("/create-payment-order/<int:id>", methods=["POST"])
def create_payment_order(id):

    if "user_id" not in session:

        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""

        UPDATE orders

        SET status_id=2

        WHERE id=%s
        AND user_id=%s

    """,(

        id,
        session["user_id"]

    ))

    conn.commit()
    conn.close()

    return redirect("/payment-success")

# =========================================
# PAYMENT SUCCESS
# =========================================

@app.route("/payment-success")
def payment_success():

    return render_template(

        "payment_success.html"

    )

# =========================================
# PAYMENT CANCEL
# =========================================

@app.route("/payment-cancel")
def payment_cancel():

    return render_template(

        "payment_cancel.html"

    )

# =========================================
# RUN
# =========================================
@app.route("/admin")
def admin():

    if not session.get("admin"):
        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    try:

        cur.execute("SELECT COUNT(*) FROM users")
        users_count = cur.fetchone()[0]

    except:
        users_count = 0

    try:

        cur.execute("SELECT COUNT(*) FROM orders")
        orders_count = cur.fetchone()[0]

    except:
        orders_count = 0

    try:

        cur.execute("""
            SELECT COALESCE(SUM(price),0)
            FROM orders
        """)
        revenue = cur.fetchone()[0]

    except:
        revenue = 0

    try:

        cur.execute("""
            SELECT product_name, COUNT(*)
            FROM orders
            GROUP BY product_name
            ORDER BY COUNT(*) DESC
            LIMIT 1
        """)
        top_product = cur.fetchone()

    except:
        top_product = None

    try:

        cur.execute("""
            SELECT
                id,
                product_name,
                price,
                created_at
            FROM orders
            ORDER BY id DESC
            LIMIT 10
        """)
        last_orders = cur.fetchall()

    except:
        last_orders = []

    conn.close()

    return render_template(
        "admin.html",
        users_count=users_count,
        orders_count=orders_count,
        revenue=revenue,
        top_product=top_product,
        last_orders=last_orders
    )   
@app.route("/admin/orders")
def admin_orders():

    if not session.get("admin"):
        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT

            orders.id,

            users.username,

            products.title,

            orders.total_price,

            order_statuses.name,

            orders.created_at

        FROM orders

        JOIN users
        ON users.id = orders.user_id

        JOIN products
        ON products.id = orders.product_id

        JOIN order_statuses
        ON order_statuses.id = orders.status_id

        ORDER BY orders.id DESC
    """)

    orders = cur.fetchall()

    conn.close()

    return render_template(
        "admin_orders.html",
        orders=orders
    )


@app.route("/admin/customers")
def admin_customers():

    if not session.get("admin"):
        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT

            users.id,

            users.username,

            COALESCE(customer_stats.total_orders,0),

            COALESCE(customer_stats.total_spent,0)

        FROM users

        LEFT JOIN customer_stats
        ON customer_stats.user_id = users.id

        ORDER BY users.id
    """)

    customers = cur.fetchall()

    conn.close()

    return render_template(
        "admin_customers.html",
        customers=customers
    )


@app.route("/admin/products")
def admin_products():

    if not session.get("admin"):
        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT

            id,
            title,
            price,
            stock,
            sold,
            brand

        FROM products

        ORDER BY id DESC
    """)

    products = cur.fetchall()

    conn.close()

    return render_template(
        "admin_products.html",
        products=products
    )


@app.route("/admin/statistics")
def admin_statistics():

    if not session.get("admin"):
        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT
        COALESCE(SUM(total_price),0)
        FROM orders
    """)

    revenue = cur.fetchone()[0]

    cur.execute("""
        SELECT

            products.brand,
            COUNT(*)

        FROM orders

        JOIN products
        ON products.id = orders.product_id

        GROUP BY products.brand

        ORDER BY COUNT(*) DESC

        LIMIT 10
    """)

    brands = cur.fetchall()

    cur.execute("""
        SELECT

            car_models.name,
            COUNT(*)

        FROM orders

        JOIN products
        ON products.id = orders.product_id

        JOIN car_models
        ON car_models.id = products.model_id

        GROUP BY car_models.name

        ORDER BY COUNT(*) DESC

        LIMIT 10
    """)

    models = cur.fetchall()

    cur.execute("""
        SELECT

            products.title,
            COUNT(*)

        FROM orders

        JOIN products
        ON products.id = orders.product_id

        GROUP BY products.title

        ORDER BY COUNT(*) DESC

        LIMIT 10
    """)

    top_products = cur.fetchall()

    conn.close()

    return render_template(
        "admin_statistics.html",
        revenue=revenue,
        brands=brands,
        models=models,
        top_products=top_products
  )


@app.route("/admin/add-product", methods=["GET", "POST"])
def admin_add_product():

    if not session.get("admin"):
        return redirect("/login")

    conn = db()
    cur = conn.cursor()

    if request.method == "POST":

        title = request.form["title"]
        description = request.form["description"]
        price = request.form["price"]
        brand = request.form["brand"]
        image = request.form["image"]
        model_id = request.form["model_id"]
        category_id = request.form["category_id"]

        cur.execute("""
    INSERT INTO products(
        title,
        description,
        price,
        image,
        brand,
        model_id,
        category_id
    )
    VALUES(
        %s,%s,%s,%s,%s,%s,%s
    )
""", (
    title,
    description,
    price,
    image,
    brand,
    model_id,
    category_id
))

        conn.commit()
        conn.close()

        return redirect("/admin/products")

    cur.execute("""
        SELECT
            id,
            name
        FROM car_models
        ORDER BY name
    """)

    models = cur.fetchall()

    conn.close()

    return render_template(
        "admin_add_product.html",
        models=models
    )
    
    
    
@app.route("/vin", methods=["GET", "POST"])
def vin_request():

    if request.method == "POST":

        conn = db()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO vin_requests(
                user_id,
                vin,
                phone,
                comment
            )
            VALUES(%s,%s,%s,%s)
        """,(
            session.get("user_id"),
            request.form["vin"],
            request.form["phone"],
            request.form["comment"]
        ))

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("vin.html")
    
    
    
@app.route("/admin/change-status/<int:order_id>", methods=["POST"])
def admin_change_status(order_id):

    if not session.get("admin"):
        return redirect("/login")

    status_id = request.form["status"]

    conn = db()
    cur = conn.cursor()

    cur.execute("""
        UPDATE orders
        SET status_id=%s
        WHERE id=%s
    """, (
        status_id,
        order_id
    ))

    conn.commit()
    conn.close()

    return redirect("/admin/orders")

@app.route("/vin")
def vin():

    cur.execute("""
    INSERT INTO vin_requests(
        user_id,
        vin,
        phone,
        comment
    )
    VALUES(%s,%s,%s,%s)
""",(
    session.get("user_id"),
    request.form["vin"],
    request.form["phone"],
    request.form["comment"]
))
    
@app.route("/promotions")
def promotions():

    conn = db()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            id,
            title,
            description,
            discount_percent,
            image
        FROM promotions
        WHERE active = TRUE
        ORDER BY id DESC
    """)

    promotions = cur.fetchall()

    conn.close()

    return render_template(
        "promotions.html",
        promotions=promotions
    )
    
if __name__ == "__main__":
    app.run(debug=True)