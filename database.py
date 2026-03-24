import sqlite3
import json

DB_FILE = "mini_sephora.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # Create Products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            image_url TEXT NOT NULL,
            description TEXT
        )
    ''')

    # Create Orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            customer_email TEXT NOT NULL,
            total_price REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Create Order Items table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_id INTEGER,
            quantity INTEGER,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')
    
    # Check if products exist, otherwise seed
    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]
    
    if count == 0:
        sample_products = [
            ("Base Luminous Silk", "Maquillaje", 64.00, "https://picsum.photos/seed/foundation1/400", "Base de maquillaje ligera para un acabado natural y luminoso."),
            ("Paleta de Sombras Naked", "Maquillaje", 54.00, "https://picsum.photos/seed/palette1/400", "Paleta con 12 tonos neutros altamente pigmentados."),
            ("Sérum Ácido Hialurónico", "Skincare", 35.00, "https://picsum.photos/seed/serum1/400", "Sérum hidratante profundo con vitamina B5."),
            ("Perfume Black Opium", "Fragancias", 105.00, "https://picsum.photos/seed/perfume1/400", "Fragancia adictiva con notas de café y flores blancas."),
            ("Labial Matte Velvet", "Maquillaje", 28.00, "https://picsum.photos/seed/lipstick1/400", "Labial mate de larga duración, tono rojo clásico."),
            ("Crema Hidratante Water Cream", "Skincare", 68.00, "https://picsum.photos/seed/cream1/400", "Crema ligera que proporciona hidratación profunda y reduce poros."),
            ("Dior Backstage Rosy Glow", "Blush", 40.00, "https://picsum.photos/seed/diorblush/400", "Rubor icónico de Dior con tecnología color reviver."),
            ("Rare Beauty Soft Pinch", "Blush", 23.00, "https://picsum.photos/seed/rareblush/400", "Rubor líquido ligero de larga duración con mucha pigmentación (Rare Beauty)."),
            ("Fenty Cheeks Out Cream", "Blush", 24.00, "https://picsum.photos/seed/fentyblush/400", "Rubor en crema fácil de difuminar de Fenty Beauty."),
            ("Patrick Ta Double-Take", "Blush", 36.00, "https://picsum.photos/seed/ptblush/400", "Dúo de rubor en crema y polvo de Patrick Ta."),
            ("YSL Make Me Blush Liquid", "Blush", 39.00, "https://picsum.photos/seed/yslblush/400", "Rubor líquido de YSL de alta costura y acabado natural."),
            ("Tom Ford Shade & Illuminate", "Blush", 90.00, "https://picsum.photos/seed/tfblush/400", "Rubor lujoso y luminoso de Tom Ford."),
            ("One/Size Cheek Clapper", "Blush", 38.00, "https://picsum.photos/seed/osblush/400", "Trío de rubores en polvo y crema de ONE/SIZE."),
            ("Chanel Joues Contraste", "Blush", 47.00, "https://picsum.photos/seed/chanelblush/400", "Rubor en polvo clásico de Chanel con acabado sedoso."),
            ("Too Faced Cloud Crush", "Blush", 29.00, "https://picsum.photos/seed/tfacedblush/400", "Rubor difuminador aterciopelado de Too Faced."),
            ("NARS Radiant Creamy Concealer", "Maquillaje", 32.00, "https://picsum.photos/seed/nars/400", "Corrector cremoso de cobertura media a total que ilumina la piel."),
            ("Charlotte Tilbury Flawless Filter", "Maquillaje", 49.00, "https://picsum.photos/seed/charlotte/400", "Filtro perfeccionador e iluminador para el rostro."),
            ("Laura Mercier Translucent Powder", "Maquillaje", 43.00, "https://picsum.photos/seed/laura/400", "Polvo suelto fijador translúcido de acabado mate natural."),
            ("Laneige Lip Sleeping Mask", "Skincare", 24.00, "https://picsum.photos/seed/laneige/400", "Mascarilla nocturna intensiva para labios con vitamina C."),
            ("Olaplex No. 7 Bonding Oil", "Cuidado Capilar", 30.00, "https://picsum.photos/seed/olaplex/400", "Aceite capilar reparador altamente concentrado y ultraligero."),
            ("MAC Lipstick Ruby Woo", "Maquillaje", 23.00, "https://picsum.photos/seed/macruby/400", "El clásico labial rojo mate retro de MAC Cosmetics."),
            ("Anastasia Brow Wiz", "Maquillaje", 25.00, "https://picsum.photos/seed/anastasia/400", "Lápiz de cejas retráctil ultrafino para detalles precisos."),
            ("Tarte Shape Tape Contour", "Maquillaje", 31.00, "https://picsum.photos/seed/tarte/400", "Corrector de cobertura total y acabado mate duradero."),
            ("Paula's Choice 2% BHA Liquid", "Skincare", 34.00, "https://picsum.photos/seed/paula/400", "Exfoliante líquido con ácido salicílico (BHA) para destapar poros."),
            ("Natasha Denona Glam Palette", "Maquillaje", 69.00, "https://picsum.photos/seed/natasha/400", "Paleta de sombras con todos los tonos glamurosos y neutros básicos."),
            ("Huda Beauty Easy Bake Powder", "Maquillaje", 38.00, "https://picsum.photos/seed/huda/400", "Polvo fijador suelto fácil de aplicar para sellar tu base."),
            ("Rare Beauty Positive Light", "Maquillaje", 25.00, "https://picsum.photos/seed/rarehl/400", "Iluminador líquido y sedoso que deja un brillo instantáneo."),
            ("Milk Makeup Hydro Grip Primer", "Maquillaje", 38.00, "https://picsum.photos/seed/milk/400", "Prebase hidratante que adhiere el maquillaje por 12 horas."),
            ("Glossier Cloud Paint", "Blush", 20.00, "https://picsum.photos/seed/glossier/400", "Rubor en crema/gel sin costuras, construible e hidratante."),
            ("KVD Beauty Tattoo Liner", "Maquillaje", 25.00, "https://picsum.photos/seed/kvd/400", "Delineador líquido a prueba de agua con punta de pincel de alta precisión.")
        ]
        cursor.executemany("INSERT INTO products (name, category, price, image_url, description) VALUES (?, ?, ?, ?, ?)", sample_products)
        conn.commit()
    
    conn.close()

def get_products():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    conn.close()
    return [dict(ix) for ix in rows]

def create_order(customer_name, customer_email, total_price, items):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO orders (customer_name, customer_email, total_price) VALUES (?, ?, ?)", 
                   (customer_name, customer_email, total_price))
    order_id = cursor.lastrowid
    
    # items should be a list of {'product_id': id, 'quantity': q}
    order_items_data = [(order_id, item['product_id'], item['quantity']) for item in items]
    cursor.executemany("INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)", order_items_data)
    
    conn.commit()
    conn.close()
    return order_id

if __name__ == "__main__":
    print("Inicializando base de datos relacional de Mini Sephora...")
    init_db()
    print("Base de datos lista con productos iniciales.")
