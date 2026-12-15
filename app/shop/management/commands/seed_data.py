import os
import requests
import random
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from app.shop.models import Category, Product, Size
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Seeds 30 high-quality products across multiple categories with size options'

    def handle(self, *args, **kwargs):
        # Clear existing data
        self.stdout.write("Cleaning database...")
        Product.objects.all().delete()
        Category.objects.all().delete()
        Size.objects.all().delete()

        # Create Sizes
        size_names = ['S', 'M', 'L', 'XL', 'XXL']
        sizes = [Size.objects.get_or_create(name=name)[0] for name in size_names]
        self.stdout.write(f"Created {len(sizes)} sizes.")

        # Categories mapping
        structure = {
            "Men's Clothes": ["Shirts", "Jeans", "Lowers", "Ethnic Wear"],
            "Women's Clothes": ["Sarees", "Dresses", "Kurtis & Ethnic", "Modern Tops"]
        }

        categories = {}
        for parent_name, children in structure.items():
            parent = Category.objects.create(
                name=parent_name,
                slug=slugify(parent_name),
                description=f"Collection of premium {parent_name.lower()}"
            )
            categories[parent_name] = parent
            for child_name in children:
                child = Category.objects.create(
                    parent=parent,
                    name=child_name,
                    slug=slugify(child_name),
                    description=f"Quality {child_name.lower()} for any occasion"
                )
                categories[child_name] = child

        # Products Data (30 Products)
        products_to_seed = [
            # Men's Shirts
            ("Shirts", "Slim Fit Navy Blue Shirt", 1299, "Classic navy blue shirt for a sharp look.", "photo-1596755094514-f87e34085b2c"),
            ("Shirts", "Pure White Formal Shirt", 1499, "Essential white shirt for every wardrobe.", "photo-1621072156002-e2fcced0b170"),
            ("Shirts", "Linen Sky Blue Casual Shirt", 1799, "Breezy linen shirt for casual elegance.", "photo-1593032465175-481ac7f402a1"),
            ("Shirts", "Grey Striped Formal Shirt", 1399, "Professional striped shirt for office wear.", "photo-1594932224010-6bc7185cc6f3"),
            
            # Men's Jeans
            ("Jeans", "Ocean Blue Slim Fit Jeans", 2499, "High-quality denim with a perfect stretch.", "photo-1542272604-787c3835535d"),
            ("Jeans", "Charcoal Grey Denim", 2299, "Tough and stylish anthracite jeans.", "photo-1624373666563-744040a8a614"),
            ("Jeans", "Vintage Distressed Jeans", 1999, "Classic rock vibe with modern comfort.", "photo-1541099649105-f69ad21f3246"),
            ("Jeans", "Black Straight Fit Jeans", 2100, "Timeless black denim for all occasions.", "photo-1582533081022-69c44480582d"),

            # Men's Lowers
            ("Lowers", "Black Comfort Joggers", 1199, "Perfect for lounging or light workouts.", "photo-1552346154-21d32810aba3"),
            ("Lowers", "Olive Cargo Pants", 1899, "Functional and trendy utility wear.", "photo-1624266373739-1b5e32087612"),
            ("Lowers", "Grey Training Shorts", 899, "Lightweight breathable shorts for gym.", "photo-1591195853828-11db59a44f6b"),

            # Men's Ethnic Wear
            ("Ethnic Wear", "Royal Maroon Silk Kurta", 3499, "Traditional ethnic wear with silver embroidery.", "photo-1563223552-30d01fda3ea6"),
            ("Ethnic Wear", "Golden Nehru Jacket", 2599, "Elevate your ethnic look with this jacket.", "photo-1594931221786-820876123ea6"),

            # Women's Sarees
            ("Sarees", "Red Silk Embroidered Saree", 8999, "A masterpiece of Indian craftsmanship.", "photo-1610030482717-36e2f694e1e0"),
            ("Sarees", "Floral Chiffon Saree", 2999, "Lightweight elegance for day events.", "photo-1617627143750-d86bc21e42bb"),
            ("Sarees", "Banarasi Golden Weave Saree", 12499, "Traditional Banarasi silk with pure gold zari.", "photo-1609170353410-b27d1d3df767"),
            ("Sarees", "Pastel Green Organza Saree", 4599, "Modern organza fabric with subtle floral prints.", "photo-1628413993904-94ec04043217"),

            # Women's Dresses
            ("Dresses", "Bohemian Summer Maxi", 2499, "Vibrant prints and breathable fabric.", "photo-1595777457583-95e059d581b8"),
            ("Dresses", "Little Black Party Dress", 3999, "Essential garment for evening glamour.", "photo-1539008835657-9e8e9680c956"),
            ("Dresses", "Floral A-Line Dress", 1899, "Spring collection floral dress for casual outings.", "photo-1572804013309-59a88b7e92f1"),
            ("Dresses", "Emerald Velvet Gown", 5999, "Luxurious velvet gown for winter weddings.", "photo-1618932260643-eee4a2f652a6"),

            # Women's Kurtis & Ethnic
            ("Kurtis & Ethnic", "Handloom Cotton Kurta", 1499, "Eco-friendly and stylish daily wear.", "photo-1583391733956-3750e0ff4e8b"),
            ("Kurtis & Ethnic", "Designer Anarkali Suit", 4599, "Full-flow festive wear with intricate work.", "photo-1615212003786-90f70fa05b56"),
            ("Kurtis & Ethnic", "Chikankari White Kurti", 2299, "Authentic Lucknowi hand embroidery.", "photo-1612459284970-e8f027596582"),
            ("Kurtis & Ethnic", "Jaipuri Block Print Set", 3299, "Cotton kurti and pant set with block prints.", "photo-1581655353564-df123a1eb820"),

            # Women's Modern Tops
            ("Modern Tops", "Pastel Pink Silk Top", 1299, "Soft colors and premium silk feel.", "photo-1564252261158-4dd0c7041ca7"),
            ("Modern Tops", "Off-Shoulder Floral Blouse", 1499, "Trendy and perfect for summer outings.", "photo-1585487000160-6ebcfceb0d03"),
            ("Modern Tops", "White Lace Camisole", 1199, "Delicate lace detailing for a feminine touch.", "photo-1591047139829-d91aecb6caea"),
            ("Modern Tops", "Denim Oversized Shirt", 1999, "Cool and casual denim shirt for everyday style.", "photo-1584273143981-43c26a081be8"),
            ("Modern Tops", "Striped Linen Top", 1699, "Breathable linen top for hot summer days.", "photo-1520591799316-6b30425b29aa")
        ]

        self.stdout.write(f"Seeding {len(products_to_seed)} products...")

        for cat_name, prod_name, price, desc, img_id in products_to_seed:
            prod = Product.objects.create(
                category=categories[cat_name],
                name=prod_name,
                slug=slugify(prod_name),
                price=price,
                description=desc,
                stock=50,
                available=True
            )
            # Assign random sizes (at least 3)
            prod.sizes.set(random.sample(sizes, k=random.randint(3, 5)))
            
            # Download Image
            img_url = f"https://images.unsplash.com/{img_id}?q=80&w=1200"
            try:
                response = requests.get(img_url, timeout=20)
                if response.status_code == 200:
                    filename = f"{prod.slug}.jpg"
                    prod.image.save(filename, ContentFile(response.content), save=True)
                    self.stdout.write(f"OK {prod_name}")
                else:
                    # Fallback to keyword search if ID fails
                    kw = f"{cat_name.lower().replace('clothes', '').strip()} clothing fashion"
                    # Using a more reliable unsplash search URL
                    fallback_url = f"https://images.unsplash.com/photo-1523381235312-3c18838b93f1?q=80&w=1200" # General clothing fallback
                    if "Shirt" in prod_name: fallback_url = "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?q=80&w=1200"
                    elif "Saree" in prod_name: fallback_url = "https://images.unsplash.com/photo-1610030482717-36e2f694e1e0?q=80&w=1200"
                    
                    self.stdout.write(f"  Attempting fallback for {prod_name}...")
                    resp = requests.get(fallback_url, timeout=20)
                    if resp.status_code == 200:
                        prod.image.save(f"{prod.slug}.jpg", ContentFile(resp.content), save=True)
                        self.stdout.write(f"OK {prod_name} (Fallback)")
                    else:
                        # Final ultimate fallback (Guaranteed to work)
                        ultimate_url = f"https://picsum.photos/seed/{prod.slug}/1200/800"
                        res_ult = requests.get(ultimate_url, timeout=20)
                        if res_ult.status_code == 200:
                            prod.image.save(f"{prod.slug}-final.jpg", ContentFile(res_ult.content), save=True)
                            self.stdout.write(f"OK {prod_name} (PlaceHolder)")
            except Exception as e:
                self.stdout.write(f"Error {prod_name}: {str(e)}")

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded SparkCart with {Product.objects.count()} products!'))
