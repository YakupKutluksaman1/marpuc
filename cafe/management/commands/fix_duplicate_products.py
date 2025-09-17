from django.core.management.base import BaseCommand
from cafe.models import Product, Category


class Command(BaseCommand):
    help = 'Aynı isimde olan ürünleri düzeltir'

    def handle(self, *args, **options):
        try:
            # Aperatifler kategorisindeki Patates
            aperatif_patates = Product.objects.get(
                name='Patates / Potatoes',
                category__name='Aperatifler / Snack'
            )
            aperatif_patates.name = 'Patates Kızartması'
            aperatif_patates.save()
            self.stdout.write(
                self.style.SUCCESS(f'✅ Aperatifler - Patates → "Patates Kızartması"')
            )
            
            # Yiyecekler kategorisindeki Patates
            yiyecek_patates = Product.objects.get(
                name='Patates / Potatoes',
                category__name='Yiyecekler / Foods'
            )
            yiyecek_patates.name = 'Garnitür Patates'
            yiyecek_patates.save()
            self.stdout.write(
                self.style.SUCCESS(f'✅ Yiyecekler - Patates → "Garnitür Patates"')
            )
            
            # Şimdi diğer ürünleri güncelle
            product_updates = {
                'Tost / Toast': 'Karışık Tost',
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
            
            updated_count = 2  # Patates ürünleri zaten güncellendi
            
            for old_name, new_name in product_updates.items():
                try:
                    products = Product.objects.filter(name=old_name)
                    for product in products:
                        product.name = new_name
                        product.save()
                        updated_count += 1
                        self.stdout.write(
                            self.style.SUCCESS(f'✅ "{old_name}" → "{new_name}" ({product.category.name})')
                        )
                except Exception as e:
                    self.stdout.write(
                        self.style.WARNING(f'⚠️ "{old_name}" güncellenirken hata: {str(e)}')
                    )
            
            self.stdout.write(
                self.style.SUCCESS(f'\n🎉 Toplam {updated_count} ürün ismi güncellendi!')
            )
                        
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Hata oluştu: {str(e)}')
            )
