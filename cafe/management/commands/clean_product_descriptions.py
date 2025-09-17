from django.core.management.base import BaseCommand
from cafe.models import Product


class Command(BaseCommand):
    help = 'Nargile dışındaki kategorilerde ürün açıklamalarını temizler'

    def handle(self, *args, **options):
        try:
            # Nargile kategorisi dışındaki tüm ürünleri al
            products = Product.objects.exclude(category__name='Nargile')
            
            updated_count = 0
            
            for product in products:
                if product.description and '[' in product.description:
                    # Kategori etiketli açıklamaları temizle
                    old_description = product.description
                    product.description = ''
                    product.save()
                    updated_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(f'✅ {product.name} - Açıklama temizlendi')
                    )
                elif product.description and len(product.description) > 100:
                    # Çok uzun açıklamaları kısalt veya temizle
                    old_description = product.description
                    product.description = ''
                    product.save()
                    updated_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(f'✅ {product.name} - Uzun açıklama temizlendi')
                    )
            
            self.stdout.write(
                self.style.SUCCESS(f'\n🎉 Toplam {updated_count} ürün açıklaması temizlendi!')
            )
            
            # Nargile ürünlerinin durumunu kontrol et
            hookah_products = Product.objects.filter(category__name='Nargile')
            self.stdout.write(
                self.style.WARNING(f'📊 Nargile kategorisinde {hookah_products.count()} ürün var (bunlar değiştirilmedi)')
            )
                        
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Hata oluştu: {str(e)}')
            )
