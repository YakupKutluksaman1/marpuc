from django.core.management.base import BaseCommand
from cafe.models import Category, Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Nargile ürünlerini alt kategorilere göre organize eder'

    def handle(self, *args, **options):
        try:
            # Nargile kategorisini bul
            category = Category.objects.get(name='Nargile', is_active=True)
            
            # Önce Nargile kategorisindeki mevcut ürünleri sil
            Product.objects.filter(category=category).delete()
            
            # Alt kategorilere göre organize edilmiş ürünler
            hookah_groups = {
                'Nakhla': [
                    ('Nakhla - Cappuccino', 'Nakhla marka cappuccino aromalı nargile'),
                    ('Nakhla - Elma', 'Nakhla marka elma aromalı nargile'),
                    ('Nakhla - Şeftali', 'Nakhla marka şeftali aromalı nargile'),
                    ('Nakhla - Vişne', 'Nakhla marka vişne aromalı nargile'),
                ],
                
                'El Fakher': [
                    ('El Fakher - Elma', 'El Fakher marka elma aromalı nargile'),
                    ('El Fakher - Üzüm', 'El Fakher marka üzüm aromalı nargile'),
                ],
                
                'Dark': [
                    ('Dark - Havana Pro', 'Dark marka Havana Pro aromalı nargile'),
                    ('Dark - Cookie', 'Dark marka cookie aromalı nargile'),
                    ('Dark - Brownie', 'Dark marka brownie aromalı nargile'),
                    ('Dark - Nutella', 'Dark marka nutella aromalı nargile'),
                ],
                
                'Meyveler': [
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
                ],
                
                'Karışımlar': [
                    ('Sütlü Bisküvi', 'Sütlü bisküvi özel karışım'),
                    ('Portakal Limon Nane', 'Portakal, limon ve nane karışımı'),
                    ('Çilek Nane', 'Çilek ve nane karışımı'),
                    ('Yaban Mersini Çilek Nane', 'Yaban mersini, çilek ve nane karışımı'),
                    ('Karpuz Çilek', 'Karpuz ve çilek karışımı'),
                    ('Sakız Nane', 'Sakız ve nane karışımı'),
                    ('Üzüm Vişne', 'Üzüm ve vişne karışımı'),
                    ('Dejavu', 'Dejavu özel karışım'),
                    ('Tatlı Cadı', 'Tatlı Cadı özel karışım'),
                    ('Love 66 / Lady Killer', 'Love 66 ve Lady Killer karışımı'),
                    ('İzmir Romantik', 'İzmir Romantik özel karışım'),
                    ('Merly', 'Merly özel karışım'),
                    ('Lee Bom Bom', 'Lee Bom Bom özel karışım'),
                    ('Gül Nane', 'Gül ve nane karışımı'),
                    ('Fındık Vanilya', 'Fındık ve vanilya karışımı'),
                    ('Çilek Vivident', 'Çilek ve vivident karışımı'),
                    ('Gül Karpuz Nane', 'Gül, karpuz ve nane karışımı'),
                    ('Böğürtlen Üzüm Çilek Nane', 'Böğürtlen, üzüm, çilek ve nane karışımı'),
                ]
            }
            
            created_count = 0
            order = 0
            
            for group_name, products in hookah_groups.items():
                self.stdout.write(f'🚬 {group_name} kategorisinde ürünler ekleniyor...')
                
                for product_name, description in products:
                    # Ürün adına grup bilgisini ekle (description alanında grup bilgisi saklayacağız)
                    full_description = f"[{group_name}] {description}"
                    
                    product, created = Product.objects.get_or_create(
                        name=product_name,
                        category=category,
                        defaults={
                            'description': full_description,
                            'price': Decimal('400'),
                            'is_available': True,
                            'is_featured': False,
                            'order': order
                        }
                    )
                    
                    if created:
                        created_count += 1
                        order += 1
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
                self.style.SUCCESS('🏷️ Alt kategoriler: Nakhla, El Fakher, Dark, Meyveler, Karışımlar')
            )
                        
        except Category.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('❌ Nargile kategorisi bulunamadı!')
            )
