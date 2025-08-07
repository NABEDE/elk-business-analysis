import csv
import random
import os
from datetime import datetime, timedelta
from faker import Faker

fake = Faker('fr_FR')

def generate_sales_data(num_records=2000):
    """Génère un fichier CSV unifié avec toutes les données de vente"""

    products = [
        {"id": "PROD-001", "name": "Laptop Dell XPS", "category": "Electronics", "price": 1299.99},
        {"id": "PROD-002", "name": "iPhone 15 Pro", "category": "Electronics", "price": 1199.00},
        {"id": "PROD-003", "name": "Chaise Bureau Ergonomique", "category": "Furniture", "price": 450.00},
        {"id": "PROD-004", "name": "Écran 4K Samsung", "category": "Electronics", "price": 599.99},
        {"id": "PROD-005", "name": "Clavier Mécanique", "category": "Accessories", "price": 129.99},
        {"id": "PROD-006", "name": "Souris Logitech", "category": "Accessories", "price": 79.99},
        {"id": "PROD-007", "name": "Casque Audio Sony", "category": "Electronics", "price": 299.99},
        {"id": "PROD-008", "name": "Bureau Standing Desk", "category": "Furniture", "price": 699.99}
    ]

    sales_reps = ["Jean Dupont", "Marie Martin", "Pierre Durand", "Sophie Leroy", "Alex Bernard"]
    regions = ["Ile-de-France", "Rhône-Alpes", "PACA", "Nouvelle-Aquitaine", "Occitanie"]
    channels = ["Online", "Retail", "Partner", "Direct"]
    payment_methods = ["Credit Card", "Bank Transfer", "PayPal", "Cash"]
    customer_segments = ["SMB", "Business", "Enterprise"]

    customers = [
        {
            "id": f"CUST-{1000+i:04d}",
            "name": fake.company(),
            "email": fake.company_email(),
            "city": fake.city(),
            "age": random.randint(25, 65),
            "segment": random.choice(customer_segments)
        }
        for i in range(200)
    ]

    sales_data = []

    for i in range(num_records):
        customer = random.choice(customers)
        product = random.choice(products)
        quantity = random.randint(1, 5)

        start_date = datetime.now() - timedelta(days=365)
        random_days = random.randint(0, 365)
        order_date = start_date + timedelta(days=random_days)

        # Boost des ventes en décembre
        if order_date.month == 12 and random.random() < 0.3:
            quantity *= 2

        unit_price = product["price"]
        if random.random() < 0.1:
            unit_price *= 0.85  # Remise de 15%

        total_amount = round(quantity * unit_price, 2)

        order = {
            "order_id": f"ORD-{i+1:06d}",
            "order_date": order_date.strftime("%Y-%m-%d"),
            "customer_id": customer["id"],
            "customer_name": customer["name"],
            "customer_email": customer["email"],
            "customer_city": customer["city"],
            "customer_country": "France",
            "product_id": product["id"],
            "product_name": product["name"],
            "product_category": product["category"],
            "quantity": quantity,
            "unit_price": round(unit_price, 2),
            "total_amount": total_amount,
            "sales_rep": random.choice(sales_reps),
            "sales_region": random.choice(regions),
            "channel": random.choice(channels),
            "payment_method": random.choice(payment_methods),
            "customer_age": customer["age"],
            "customer_segment": customer["segment"]
        }

        sales_data.append(order)

    return sales_data

def save_sales_csv(sales_data, filename='sales_data.csv'):
    """Sauvegarde des données dans le dossier ./data/sales/"""
    output_dir = '../data/sales'
    os.makedirs(output_dir, exist_ok=True)

    filepath = os.path.join(output_dir, filename)
    fieldnames = list(sales_data[0].keys())

    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sales_data)

    print(f"✅ Données de vente sauvegardées dans : {filepath}")

def print_stats(sales_data):
    """Affiche des statistiques sur les données générées"""
    total_revenue = sum(float(order['total_amount']) for order in sales_data)
    total_orders = len(sales_data)
    avg_order = total_revenue / total_orders

    print(f"\n📊 STATISTIQUES BUSINESS:")
    print(f"💰 Chiffre d'affaires total: {total_revenue:,.2f} €")
    print(f"📦 Nombre de commandes: {total_orders:,}")
    print(f"🛒 Panier moyen: {avg_order:.2f} €")

    product_sales = {}
    for order in sales_data:
        product = order['product_name']
        product_sales[product] = product_sales.get(product, 0) + float(order['total_amount'])

    print(f"\n🏆 TOP 3 PRODUITS:")
    for i, (product, revenue) in enumerate(sorted(product_sales.items(), key=lambda x: x[1], reverse=True)[:3]):
        print(f"{i+1}. {product}: {revenue:,.2f} €")

if __name__ == "__main__":
    print("=== GÉNÉRATEUR DE DONNÉES BUSINESS ===")

    sales = generate_sales_data(2000)
    save_sales_csv(sales)
    print_stats(sales)

    print("\n🚀 Prêt pour l'analyse BI avec Elasticsearch !")
