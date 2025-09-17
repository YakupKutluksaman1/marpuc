from django.core.management.base import BaseCommand
from cafe.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Marpuçzade Kafe Bar ürünlerini oluşturur'

    def handle(self, *args, **options):
        # Önce tüm ürünleri sil (tekrar çalıştırılması durumunda)
        Product.objects.all().delete()
        
        products_data = {
            'Aperatifler / Snack': [
                ('Tost / Toast', 200, 'Taze malzemelerle hazırlanmış lezzetli tost'),
                ('Patates / Potatoes', 200, 'Çıtır çıtır patates kızartması'),
                ('Atıştırma Tabağı / Snack Plate', 400, 'Çeşitli atıştırmalıklardan oluşan tabak'),
                ('Sosis Tabağı / Sausage Plate', 200, 'Izgara sosis çeşitleri'),
                ('Soğan Halkası / Onion Rings', 200, 'Çıtır soğan halkaları'),
            ],
            
            'Yiyecekler / Foods': [
                ('Izgara Köfte / Grilled Meatballs', 300, 'Özel baharatlarla marine edilmiş izgara köfte'),
                ('Tavuk Izgara / Grilled Chicken', 300, 'Taze tavuk göğsü ızgara'),
                ('Dana Bonfile / Beef Tenderloin', 300, 'Yumuşacık dana bonfile'),
                ('Çıtır Tavuk / Crispy Chicken', 300, 'Özel soslarla servis edilen çıtır tavuk'),
                ('Bira Tabağı / Beer Plate', 350, 'Bira eşliğinde keyifli atıştırmalıklar'),
                ('Patates / Potatoes', 200, 'Çıtır patates kızartması'),
            ],
            
            'Bitki Çayları / Herbal Tea': [
                ('Ada Çayı / Sage', 120, 'Doğal ada çayı, şifalı ve aromatik'),
                ('Ihlamur / Lime', 120, 'Rahatlatıcı ıhlamur çayı'),
                ('Kış Çayı / Winter Tea', 120, 'Özel karışım kış çayı'),
            ],
            
            'Kahveler / Coffees': [
                ('Türk Kahvesi', 75, 'Geleneksel Türk kahvesi'),
                ('Nescafe', 100, 'Klasik hazır kahve'),
                ('Sütlü Nescafe', 120, 'Sütlü hazır kahve'),
                ('Espresso', 120, 'İtalyan espresso'),
                ('Double Espresso', 150, 'Çift espresso'),
                ('Americano', 130, 'Amerikan usulü kahve'),
                ('Latte', 150, 'Sütlü latte'),
                ('Cortado', 140, 'İspanyol cortado'),
                ('Cappuccino', 150, 'İtalyan cappuccino'),
                ('Flat White', 150, 'Avustralya flat white'),
                ('Mocha', 160, 'Çikolatalı mocha'),
            ],
            
            'Alkollü İçecekler / Alcohol Drinks': [
                ('70cl Yeni Rakı', 2000, 'Türkiye\'nin milli içeceği - 70cl şişe'),
                ('50cl Yeni Rakı', 1850, 'Yeni Rakı 50cl şişe'),
                ('35cl Yeni Rakı', 1650, 'Yeni Rakı 35cl şişe'),
                ('20cl Yeni Rakı', 1100, 'Yeni Rakı 20cl şişe'),
                ('Duble Yeni Rakı', 350, 'Çift rakı'),
                ('Tek Yeni Rakı', 300, 'Tek rakı'),
                ('Kadeh Şarap', 350, 'Kaliteli şarap seçenekleri'),
                ('Duble Votka', 350, 'Çift votka'),
                ('Shot Tekila', 200, 'Tekila shot'),
            ],
            
            'Çerez Tabağı / Snacks': [
                ('Fıstık / Peanut', 100, 'Tuzlu fıstık'),
                ('Karışık Çerez Tabağı / Mix Cookie Platter', 150, 'Çeşitli çerezlerden oluşan tabak'),
                ('Peynir Tabağı / Cheese Plate', 200, 'Çeşitli peynir çeşitleri'),
            ],
            
            'Aperitifler / Aperitifs': [
                ('Aperol Spritz', 400, 'Aperol, Prosecco, Soda ile hazırlanmış'),
                ('Campari Spritz', 400, 'Campari, Prosecco, Soda ile hazırlanmış'),
                ('Campari Americano', 380, 'Campari, Kırmızı Vermut, Soda'),
                ('Campari Negroni', 420, 'Campari, Cin, Kırmızı Vermut'),
                ('Campari Tonic', 350, 'Campari, Tonik'),
            ],
            
            'Soğuk İçecekler / Cold Drinks': [
                ('Coca Cola / Cola', 100, 'Klasik kola'),
                ('Fanta / Fanta', 100, 'Portakal aromalı gazlı içecek'),
                ('Ice Tea / Ice Tea', 100, 'Soğuk çay'),
                ('Soda / Mineral Water', 60, 'Maden suyu'),
                ('Meyveli Soda / Fruit Mineral Water', 60, 'Meyveli maden suyu'),
                ('Churchill / Churchill', 100, 'Churchill gazlı içecek'),
                ('Gazoz / Pop Soda', 100, 'Geleneksel gazoz'),
                ('Limonata / Lemonade', 100, 'Taze limonata'),
                ('Redbull / Redbull', 125, 'Enerji içeceği'),
                ('Ayran / Buttermilk', 50, 'Geleneksel ayran'),
                ('Su / Water', 35, 'İçme suyu'),
            ],
            
            'Sıcak İçecekler / Hot Drinks': [
                ('Çay / Tea', 30, 'Geleneksel Türk çayı'),
                ('Salep / Sahlep', 120, 'Geleneksel salep'),
                ('Sıcak Çikolata / Hot Chocolate', 130, 'Kremsi sıcak çikolata'),
                ('Chai Tea Latte', 140, 'Baharatlı chai latte'),
            ],
            
            'Şişe Biralar / Bottle Beers': [
                ('Tuborg 33cl', 140, 'Tuborg bira 33cl'),
                ('Tuborg 50cl', 150, 'Tuborg bira 50cl'),
                ('Tuborg Fıçı 50cl', 160, 'Tuborg fıçı birası 50cl'),
                ('Carlsberg 33cl', 150, 'Carlsberg bira 33cl'),
                ('Carlsberg 50cl', 160, 'Carlsberg bira 50cl'),
                ('Carlsberg Luna 50cl', 170, 'Carlsberg Luna 50cl'),
                ('Frederik India Pale Ale 35cl', 230, 'Frederik IPA 35cl'),
                ('Frederik Yakima IPA 35cl', 230, 'Frederik Yakima IPA 35cl'),
                ('Frederik Marzen Lager 35cl', 230, 'Frederik Marzen Lager 35cl'),
                ('Frederik Blonde 35cl', 230, 'Frederik Blonde 35cl'),
                ('Sol 33cl', 210, 'Sol bira 33cl'),
                ('Desperados 33cl', 230, 'Desperados bira 33cl'),
                ('Weihenstephan Hefeweissbier 33cl', 210, 'Alman buğday birası 33cl'),
                ('Weihenstephan Vitus 33cl', 230, 'Weihenstephan Vitus 33cl'),
                ('Blanc 33cl', 210, 'Blanc bira 33cl'),
                ('Guinness 44cl', 250, 'İrlanda stout birası 44cl'),
                ('Corona Blonde 33cl', 220, 'Corona Blonde 33cl'),
                ('Corona 33cl', 210, 'Corona bira 33cl'),
            ],
        }
        
        created_count = 0
        
        for category_name, products in products_data.items():
            try:
                category = Category.objects.get(name=category_name, is_active=True)
                self.stdout.write(f'📂 {category_name} kategorisinde ürünler ekleniyor...')
                
                for product_name, price, description in products:
                    product, created = Product.objects.get_or_create(
                        name=product_name,
                        category=category,
                        defaults={
                            'description': description,
                            'price': Decimal(str(price)),
                            'is_available': True,
                            'is_featured': False,
                            'order': 0
                        }
                    )
                    
                    if created:
                        created_count += 1
                        self.stdout.write(
                            self.style.SUCCESS(f'  ✅ {product_name} - {price}₺')
                        )
                    else:
                        self.stdout.write(
                            self.style.WARNING(f'  ⚠️ {product_name} zaten mevcut')
                        )
                        
            except Category.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(f'❌ {category_name} kategorisi bulunamadı!')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n🎉 Toplam {created_count} ürün eklendi!')
        )
        self.stdout.write(
            self.style.SUCCESS('💡 Fiyatı olmayan ürünler için tahmini fiyat eklendi.')
        )
        self.stdout.write(
            self.style.SUCCESS('🔧 Admin panelinden fiyatları düzenleyebilirsiniz.')
        )
