from django.core.management.base import BaseCommand
from cafe.models import Category, Product


class Command(BaseCommand):
    help = 'Mevcut ürün ve kategorilere İngilizce çeviriler ekler'
    
    def __init__(self):
        super().__init__()
        # Yaygın Türkçe-İngilizce çeviriler
        self.category_translations = {
            'Nargile': 'Hookah',
            'İçecekler': 'Beverages',
            'Sıcak İçecekler': 'Hot Beverages', 
            'Soğuk İçecekler': 'Cold Beverages',
            'Kahve': 'Coffee',
            'Çay': 'Tea',
            'Tatlılar': 'Desserts',
            'Yemekler': 'Food',
            'Aperatifler': 'Appetizers',
            'Ana Yemekler': 'Main Dishes',
            'Salatalar': 'Salads',
            'Sandviçler': 'Sandwiches',
            'Burger': 'Burgers',
            'Pizza': 'Pizza',
            'Makarna': 'Pasta',
            'Döner': 'Doner',
            'Kebap': 'Kebab',
            'Et Yemekleri': 'Meat Dishes',
            'Tavuk': 'Chicken',
            'Balık': 'Fish',
            'Vejeteryan': 'Vegetarian',
        }
        
        self.product_translations = {
            # İçecekler
            'Türk Kahvesi': 'Turkish Coffee',
            'Espresso': 'Espresso',
            'Cappuccino': 'Cappuccino',
            'Latte': 'Latte',
            'Americano': 'Americano',
            'Macchiato': 'Macchiato',
            'Mocha': 'Mocha',
            'Çay': 'Tea',
            'Yeşil Çay': 'Green Tea',
            'Earl Grey': 'Earl Grey',
            'Bitki Çayı': 'Herbal Tea',
            'Ada Çayı': 'Island Tea',
            'Elma Çayı': 'Apple Tea',
            'Ihlamur': 'Linden Tea',
            'Papatya': 'Chamomile',
            'Nane Limon': 'Mint Lemon',
            'Sıcak Çikolata': 'Hot Chocolate',
            'Sahlep': 'Sahlep',
            'Salep': 'Sahlep',
            
            # Soğuk İçecekler
            'Ayran': 'Ayran',
            'Limonata': 'Lemonade',
            'Portakal Suyu': 'Orange Juice',
            'Elma Suyu': 'Apple Juice',
            'Vişne Suyu': 'Cherry Juice',
            'Şeftali Suyu': 'Peach Juice',
            'Karışık Meyve Suyu': 'Mixed Fruit Juice',
            'Milkshake': 'Milkshake',
            'Smoothie': 'Smoothie',
            'Buzlu Çay': 'Iced Tea',
            'Buzlu Kahve': 'Iced Coffee',
            'Frappuccino': 'Frappuccino',
            'Cola': 'Cola',
            'Fanta': 'Fanta',
            'Sprite': 'Sprite',
            'Su': 'Water',
            'Maden Suyu': 'Mineral Water',
            
            # Tatlılar
            'Baklava': 'Baklava',
            'Künefe': 'Kunefe',
            'Sütlaç': 'Rice Pudding',
            'Kazandibi': 'Kazandibi',
            'Muhallebi': 'Muhallebi',
            'Profiterol': 'Profiterole',
            'Tiramisu': 'Tiramisu',
            'Cheesecake': 'Cheesecake',
            'Brownie': 'Brownie',
            'Cookie': 'Cookie',
            'Kurabiye': 'Cookie',
            'Pasta': 'Cake',
            'Dondurma': 'Ice Cream',
            'Waffle': 'Waffle',
            'Krep': 'Crepe',
            'Pancake': 'Pancake',
            
            # Yemekler
            'Hamburger': 'Hamburger',
            'Cheeseburger': 'Cheeseburger',
            'Chicken Burger': 'Chicken Burger',
            'Fish Burger': 'Fish Burger',
            'Veggie Burger': 'Veggie Burger',
            'Pizza Margherita': 'Pizza Margherita',
            'Karışık Pizza': 'Mixed Pizza',
            'Sucuklu Pizza': 'Sausage Pizza',
            'Mantarlı Pizza': 'Mushroom Pizza',
            'Ton Balıklı Pizza': 'Tuna Pizza',
            'Tavuklu Pizza': 'Chicken Pizza',
            'Vejeteryan Pizza': 'Vegetarian Pizza',
            
            # Sandviçler
            'Tost': 'Toast',
            'Karışık Tost': 'Mixed Toast',
            'Kaşarlı Tost': 'Cheese Toast',
            'Sucuklu Tost': 'Sausage Toast',
            'Tavuklu Sandviç': 'Chicken Sandwich',
            'Ton Balıklı Sandviç': 'Tuna Sandwich',
            'Vejeteryan Sandviç': 'Vegetarian Sandwich',
            'Club Sandwich': 'Club Sandwich',
            
            # Salatalar
            'Yeşil Salata': 'Green Salad',
            'Mevsim Salata': 'Season Salad',
            'Sezar Salata': 'Caesar Salad',
            'Tavuklu Salata': 'Chicken Salad',
            'Ton Balıklı Salata': 'Tuna Salad',
            'Çoban Salata': 'Shepherd Salad',
            'Roka Salata': 'Arugula Salad',
            
            # Et Yemekleri
            'Döner': 'Doner',
            'Tavuk Döner': 'Chicken Doner',
            'Et Döner': 'Meat Doner',
            'İskender': 'Iskender',
            'Kebab': 'Kebab',
            'Adana Kebab': 'Adana Kebab',
            'Urfa Kebab': 'Urfa Kebab',
            'Şiş Kebab': 'Shish Kebab',
            'Tavuk Şiş': 'Chicken Shish',
            'Köfte': 'Meatballs',
            'İnegöl Köfte': 'Inegol Meatballs',
            'Izgara Köfte': 'Grilled Meatballs',
            
            # Aperatifler
            'Patates Kızartması': 'French Fries',
            'Soğan Halkası': 'Onion Rings',
            'Mozzarella Stick': 'Mozzarella Sticks',
            'Chicken Wings': 'Chicken Wings',
            'Nachos': 'Nachos',
            'Hummus': 'Hummus',
            'Çerez Tabağı': 'Mixed Nuts',
            'Peynir Tabağı': 'Cheese Platter',
        }

    def handle(self, *args, **options):
        updated_categories = 0
        updated_products = 0
        
        self.stdout.write('Kategorilere İngilizce çeviriler ekleniyor...')
        
        # Kategorileri güncelle
        for category in Category.objects.all():
            if not category.name_en and category.name in self.category_translations:
                category.name_en = self.category_translations[category.name]
                category.save()
                updated_categories += 1
                self.stdout.write(f'  ✓ {category.name} -> {category.name_en}')
        
        self.stdout.write('\nÜrünlere İngilizce çeviriler ekleniyor...')
        
        # Ürünleri güncelle
        for product in Product.objects.all():
            if not product.name_en and product.name in self.product_translations:
                product.name_en = self.product_translations[product.name]
                product.save()
                updated_products += 1
                self.stdout.write(f'  ✓ {product.name} -> {product.name_en}')
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nTamamlandı! {updated_categories} kategori ve {updated_products} ürün güncellendi.'
            )
        )
        
        # İngilizce çevirisi olmayan ürünleri listele
        categories_without_en = Category.objects.filter(name_en__isnull=True).exclude(name_en='')
        products_without_en = Product.objects.filter(name_en__isnull=True).exclude(name_en='')
        
        if categories_without_en.exists():
            self.stdout.write(self.style.WARNING('\nİngilizce çevirisi olmayan kategoriler:'))
            for category in categories_without_en:
                self.stdout.write(f'  - {category.name}')
        
        if products_without_en.exists():
            self.stdout.write(self.style.WARNING('\nİngilizce çevirisi olmayan ürünler:'))
            for product in products_without_en:
                self.stdout.write(f'  - {product.name} ({product.category.name})')
