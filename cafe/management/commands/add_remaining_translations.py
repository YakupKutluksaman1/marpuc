from django.core.management.base import BaseCommand
from cafe.models import Category, Product


class Command(BaseCommand):
    help = 'Kalan ürün ve kategorilere İngilizce çeviriler ekler'
    
    def __init__(self):
        super().__init__()
        # Kalan çeviriler
        self.remaining_category_translations = {
            'Aperatifler / Snack': 'Aperitifs / Snacks',
            'Yiyecekler / Foods': 'Foods',
            'Bitki Çayları / Herbal Tea': 'Herbal Teas',
            'Kahveler / Coffees': 'Coffees',
            'Alkollü İçecekler / Alcohol Drinks': 'Alcoholic Beverages',
            'Çerez Tabağı / Snacks': 'Snacks',
            'Aperitifler / Aperitifs': 'Aperitifs',
            'Soğuk İçecekler / Cold Drinks': 'Cold Beverages',
            'Sıcak İçecekler / Hot Drinks': 'Hot Beverages',
            'Şişe Biralar / Bottle Beers': 'Bottled Beers',
        }
        
        self.remaining_product_translations = {
            # Aperatifler
            'Atıştırma Tabağı': 'Snack Platter',
            'Sosis Tabağı': 'Sausage Platter',
            
            # Yiyecekler
            'Çıtır Tavuk': 'Crispy Chicken',
            
            # Bitki Çayları
            'Kış Çayı': 'Winter Tea',
            
            # Kahveler
            'Cortado': 'Cortado',
            'Double Espresso': 'Double Espresso',
            'Flat White': 'Flat White',
            'Nescafe': 'Instant Coffee',
            'Sütlü Nescafe': 'Milky Instant Coffee',
            
            # Nargile ürünleri - Nakhla
            'Nakhla - Cappuccino': 'Nakhla - Cappuccino',
            'Nakhla - Elma': 'Nakhla - Apple',
            'Nakhla - Şeftali': 'Nakhla - Peach',
            'Nakhla - Vişne': 'Nakhla - Cherry',
            
            # Nargile ürünleri - El Fakher
            'El Fakher - Elma': 'El Fakher - Apple',
            'El Fakher - Üzüm': 'El Fakher - Grape',
            
            # Nargile ürünleri - Dark
            'Dark - Havana Pro': 'Dark - Havana Pro',
            'Dark - Cookie': 'Dark - Cookie',
            'Dark - Brownie': 'Dark - Brownie',
            'Dark - Nutella': 'Dark - Nutella',
            
            # Nargile ürünleri - Meyveler
            'Portakal': 'Orange',
            'Limon': 'Lemon',
            'Çilek': 'Strawberry',
            'Yaban Mersini': 'Blueberry',
            'Böğürtlen': 'Blackberry',
            'Karpuz': 'Watermelon',
            'Nane': 'Mint',
            'Vivident': 'Vivident',
            'Moskow': 'Moscow',
            'Gül': 'Rose',
            'Love 66': 'Love 66',
            'Lady Killer': 'Lady Killer',
            'Fındık': 'Hazelnut',
            'Tatlı Cadı': 'Sweet Witch',
            'Sütlü Muz': 'Milky Banana',
            'Muz': 'Banana',
            'Osmanlı': 'Ottoman',
            
            # Nargile ürünleri - Karışımlar
            'Sütlü Bisküvi': 'Milky Biscuit',
            'Portakal Limon Nane': 'Orange Lemon Mint',
            'Çilek Nane': 'Strawberry Mint',
            'Yaban Mersini Çilek Nane': 'Blueberry Strawberry Mint',
            'Karpuz Çilek': 'Watermelon Strawberry',
            'Sakız Nane': 'Gum Mint',
            'Üzüm Vişne': 'Grape Cherry',
            'Dejavu': 'Dejavu',
            'Love 66 / Lady Killer': 'Love 66 / Lady Killer',
            'İzmir Romantik': 'Izmir Romantic',
            'Merly': 'Merly',
            'Çilek Vivident': 'Strawberry Vivident',
            'Gül Karpuz Nane': 'Rose Watermelon Mint',
            'Böğürtlen Üzüm Çilek Nane': 'Blackberry Grape Strawberry Mint',
            
            # Alkollü İçecekler
            '20cl Yeni Rakı': '20cl Turkish Raki',
            '35cl Yeni Rakı': '35cl Turkish Raki',
            '50cl Yeni Rakı': '50cl Turkish Raki',
            '70cl Yeni Rakı': '70cl Turkish Raki',
            'Duble Votka': 'Double Vodka',
            'Duble Yeni Rakı': 'Double Turkish Raki',
            'Kadeh Şarap': 'Glass of Wine',
            'Shot Tekila': 'Tequila Shot',
            'Tek Yeni Rakı': 'Single Turkish Raki',
            
            # Çerezler
            'Fıstık': 'Peanuts',
            'Karışık Çerez Tabağı': 'Mixed Nuts Platter',
            
            # Aperitifler
            'Aperol Spritz': 'Aperol Spritz',
            'Campari Americano': 'Campari Americano',
            'Campari Negroni': 'Campari Negroni',
            'Campari Spritz': 'Campari Spritz',
            'Campari Tonic': 'Campari Tonic',
            
            # Soğuk İçecekler
            'Churchill': 'Churchill',
            'Coca Cola': 'Coca Cola',
            'Gazoz': 'Soda',
            'Ice Tea': 'Ice Tea',
            'Meyveli Soda': 'Fruit Soda',
            'Red Bull': 'Red Bull',
            'Soda': 'Soda Water',
            
            # Sıcak İçecekler
            'Chai Tea Latte': 'Chai Tea Latte',
            
            # Şişe Biralar
            'Blanc 33cl': 'Blanc 33cl',
            'Carlsberg 33cl': 'Carlsberg 33cl',
            'Carlsberg 50cl': 'Carlsberg 50cl',
            'Carlsberg Luna 50cl': 'Carlsberg Luna 50cl',
            'Corona 33cl': 'Corona 33cl',
            'Corona Blonde 33cl': 'Corona Blonde 33cl',
            'Desperados 33cl': 'Desperados 33cl',
            'Frederik Blonde 35cl': 'Frederik Blonde 35cl',
            'Frederik India Pale Ale 35cl': 'Frederik India Pale Ale 35cl',
            'Frederik Marzen Lager 35cl': 'Frederik Marzen Lager 35cl',
            'Frederik Yakima IPA 35cl': 'Frederik Yakima IPA 35cl',
            'Guinness 44cl': 'Guinness 44cl',
            'Sol 33cl': 'Sol 33cl',
            'Tuborg 33cl': 'Tuborg 33cl',
            'Tuborg 50cl': 'Tuborg 50cl',
            'Tuborg Fıçı 50cl': 'Tuborg Draft 50cl',
            'Weihenstephan Hefeweissbier 33cl': 'Weihenstephan Hefeweissbier 33cl',
            'Weihenstephan Vitus 33cl': 'Weihenstephan Vitus 33cl',
        }

    def handle(self, *args, **options):
        updated_categories = 0
        updated_products = 0
        
        self.stdout.write('Kalan kategorilere İngilizce çeviriler ekleniyor...')
        
        # Kategorileri güncelle
        for category in Category.objects.all():
            if not category.name_en and category.name in self.remaining_category_translations:
                category.name_en = self.remaining_category_translations[category.name]
                category.save()
                updated_categories += 1
                self.stdout.write(f'  ✓ {category.name} -> {category.name_en}')
        
        self.stdout.write('\nKalan ürünlere İngilizce çeviriler ekleniyor...')
        
        # Ürünleri güncelle
        for product in Product.objects.all():
            if not product.name_en and product.name in self.remaining_product_translations:
                product.name_en = self.remaining_product_translations[product.name]
                product.save()
                updated_products += 1
                self.stdout.write(f'  ✓ {product.name} -> {product.name_en}')
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nTamamlandı! {updated_categories} kategori ve {updated_products} ürün daha güncellendi.'
            )
        )
        
        # Hala İngilizce çevirisi olmayan ürünleri listele
        categories_without_en = Category.objects.filter(name_en__isnull=True).exclude(name_en='')
        products_without_en = Product.objects.filter(name_en__isnull=True).exclude(name_en='')
        
        if categories_without_en.exists():
            self.stdout.write(self.style.WARNING('\nHala İngilizce çevirisi olmayan kategoriler:'))
            for category in categories_without_en:
                self.stdout.write(f'  - {category.name}')
        
        if products_without_en.exists():
            self.stdout.write(self.style.WARNING('\nHala İngilizce çevirisi olmayan ürünler:'))
            for product in products_without_en:
                self.stdout.write(f'  - {product.name} ({product.category.name})')
        else:
            self.stdout.write(self.style.SUCCESS('\n🎉 Tüm ürünlerin İngilizce çevirileri tamamlandı!'))
