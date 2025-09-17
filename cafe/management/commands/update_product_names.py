from django.core.management.base import BaseCommand
from cafe.models import Product


class Command(BaseCommand):
    help = 'Ürün isimlerini daha açıklayıcı hale getirir'

    def handle(self, *args, **options):
        # Ürün isim güncellemeleri
        product_updates = {
            'Tost / Toast': 'Karışık Tost',
            'Patates / Potatoes': 'Patates Kızartması',
            'Atıştırma Tabağı / Snack Plate': 'Atıştırma Tabağı',
            'Sosis Tabağı / Sausage Plate': 'Sosis Tabağı', 
            'Soğan Halkası / Onion Rings': 'Soğan Halkası',
            'Izgara Köfte / Grilled Meatballs': 'Izgara Köfte',
            'Tavuk Izgara / Grilled Chicken': 'Tavuk Izgara',
            'Dana Bonfile / Beef Tenderloin': 'Dana Bonfile',
            'Çıtır Tavuk / Crispy Chicken': 'Çıtır Tavuk',
            'Bira Tabağı / Beer Plate': 'Bira Tabağı',
            'Ada Çayı / Sage': 'Ada Çayı',
            'Ihlamur / Lime': 'Ihlamur',
            'Kış Çayı / Winter Tea': 'Kış Çayı',
            'Coca Cola / Cola': 'Coca Cola',
            'Fanta / Fanta': 'Fanta',
            'Ice Tea / Ice Tea': 'Ice Tea',
            'Soda / Mineral Water': 'Soda',
            'Meyveli Soda / Fruit Mineral Water': 'Meyveli Soda',
            'Churchill / Churchill': 'Churchill',
            'Gazoz / Pop Soda': 'Gazoz',
            'Limonata / Lemonade': 'Limonata',
            'Redbull / Redbull': 'Red Bull',
            'Ayran / Buttermilk': 'Ayran',
            'Su / Water': 'Su',
            'Çay / Tea': 'Çay',
            'Salep / Sahlep': 'Salep',
            'Sıcak Çikolata / Hot Chocolate': 'Sıcak Çikolata',
            'Fıstık / Peanut': 'Fıstık',
            'Karışık Çerez Tabağı / Mix Cookie Platter': 'Karışık Çerez Tabağı',
            'Peynir Tabağı / Cheese Plate': 'Peynir Tabağı',
        }
        
        updated_count = 0
        
        for old_name, new_name in product_updates.items():
            try:
                product = Product.objects.get(name=old_name)
                product.name = new_name
                product.save()
                updated_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✅ "{old_name}" → "{new_name}"')
                )
            except Product.DoesNotExist:
                self.stdout.write(
                    self.style.WARNING(f'⚠️ "{old_name}" bulunamadı')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'\n🎉 Toplam {updated_count} ürün ismi güncellendi!')
        )
