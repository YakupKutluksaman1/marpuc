from django.core.management.base import BaseCommand
from cafe.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Nargile çeşitlerini ekler'

    def handle(self, *args, **options):
        try:
            # Nargile kategorisini bul
            category = Category.objects.get(name='Nargile', is_active=True)
            
            # Önce Nargile kategorisindeki mevcut ürünleri sil
            Product.objects.filter(category=category).delete()
            
            hookah_products = [
                # Nakhla çeşitleri
                ('Nakhla - Cappuccino', 'Nakhla marka cappuccino aromalı nargile'),
                ('Nakhla - Elma', 'Nakhla marka elma aromalı nargile'),
                ('Nakhla - Şeftali', 'Nakhla marka şeftali aromalı nargile'),
                ('Nakhla - Vişne', 'Nakhla marka vişne aromalı nargile'),
                
                # El Fakher çeşitleri
                ('El Fakher - Elma', 'El Fakher marka elma aromalı nargile'),
                ('El Fakher - Üzüm', 'El Fakher marka üzüm aromalı nargile'),
                
                # Dark çeşitleri
                ('Dark - Havana Pro', 'Dark marka Havana Pro aromalı nargile'),
                ('Dark - Cookie', 'Dark marka cookie aromalı nargile'),
                ('Dark - Brownie', 'Dark marka brownie aromalı nargile'),
                ('Dark - Nutella', 'Dark marka nutella aromalı nargile'),
                
                # Meyve çeşitleri
                ('Portakal', 'Taze portakal aromalı nargile'),
                ('Limon', 'Ferahlatıcı limon aromalı nargile'),
                ('Çilek', 'Tatlı çilek aromalı nargile'),
                ('Yaban Mersini', 'Yaban mersini aromalı nargile'),
                ('Böğürtlen', 'Böğürtlen aromalı nargile'),
                ('Karpuz', 'Serinletici karpuz aromalı nargile'),
                ('Kavun', 'Tatlı kavun aromalı nargile'),
                ('Sakız', 'Sakız aromalı nargile'),
                ('Bisküvi', 'Bisküvi aromalı nargile'),
                ('Nane', 'Ferahlatıcı nane aromalı nargile'),
                ('Vivident', 'Vivident aromalı nargile'),
                ('Moskow', 'Moskow aromalı nargile'),
                ('Gül', 'Romantik gül aromalı nargile'),
                ('Love 66', 'Love 66 özel karışım'),
                ('Lady Killer', 'Lady Killer özel karışım'),
                ('Fındık', 'Fındık aromalı nargile'),
                ('Tatlı Cadı', 'Tatlı Cadı özel karışım'),
                ('Sütlü Muz', 'Sütlü muz aromalı nargile'),
                ('Muz', 'Muz aromalı nargile'),
                ('Osmanlı', 'Osmanlı özel karışım'),
                
                # Karışım çeşitleri
                ('Sütlü Bisküvi Karışımı', 'Sütlü bisküvi özel karışım'),
                ('Portakal Limon Nane Karışımı', 'Portakal, limon ve nane karışımı'),
                ('Çilek Nane Karışımı', 'Çilek ve nane karışımı'),
                ('Yaban Mersini Çilek Nane Karışımı', 'Yaban mersini, çilek ve nane karışımı'),
                ('Karpuz Çilek Karışımı', 'Karpuz ve çilek karışımı'),
                ('Sakız Nane Karışımı', 'Sakız ve nane karışımı'),
                ('Üzüm Vişne Karışımı', 'Üzüm ve vişne karışımı'),
                ('Dejavu Karışımı', 'Dejavu özel karışım'),
                ('Love 66 / Lady Killer Karışımı', 'Love 66 ve Lady Killer karışımı'),
                ('İzmir Romantik Karışımı', 'İzmir Romantik özel karışım'),
                ('Merly Karışımı', 'Merly özel karışım'),
                ('Lee Bom Bom Karışımı', 'Lee Bom Bom özel karışım'),
                ('Gül Nane Karışımı', 'Gül ve nane karışımı'),
                ('Fındık Vanilya Karışımı', 'Fındık ve vanilya karışımı'),
                ('Çilek Vivident Karışımı', 'Çilek ve vivident karışımı'),
                ('Gül Karpuz Nane Karışımı', 'Gül, karpuz ve nane karışımı'),
                ('Böğürtlen Üzüm Çilek Nane Karışımı', 'Böğürtlen, üzüm, çilek ve nane karışımı'),
            ]
            
            created_count = 0
            
            self.stdout.write(f'🚬 Nargile kategorisinde ürünler ekleniyor...')
            
            for product_name, description in hookah_products:
                product, created = Product.objects.get_or_create(
                    name=product_name,
                    category=category,
                    defaults={
                        'description': description,
                        'price': Decimal('400'),
                        'is_available': True,
                        'is_featured': False,
                        'order': 0
                    }
                )
                
                if created:
                    created_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(f'  ✅ {product_name} - 400₺')
                    )
                else:
                    self.stdout.write(
                        self.style.WARNING(f'  ⚠️ {product_name} zaten mevcut')
                    )
            
            self.stdout.write(
                self.style.SUCCESS(f'\n🎉 Toplam {created_count} nargile çeşidi eklendi!')
            )
            self.stdout.write(
                self.style.SUCCESS('💨 Tüm nargile çeşitleri 400₺ olarak ayarlandı.')
            )
                        
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Nargile kategorisi bulunamadı!')
            )
