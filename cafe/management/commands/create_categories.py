from django.core.management.base import BaseCommand
from cafe.models import Category


class Command(BaseCommand):
    help = 'Marpuçzade Kafe Bar kategorilerini oluşturur'

    def handle(self, *args, **options):
        categories = [
            {
                'name': 'Aperatifler / Snack',
                'description': 'Hafif atıştırmalıklar ve aperatifler',
                'order': 1
            },
            {
                'name': 'Yiyecekler / Foods', 
                'description': 'Ana yemekler ve ızgara çeşitleri',
                'order': 2
            },
            {
                'name': 'Bitki Çayları / Herbal Tea',
                'description': 'Doğal ve şifalı bitki çayları',
                'order': 3
            },
            {
                'name': 'Kahveler / Coffees',
                'description': 'Türk kahvesi ve dünya kahve çeşitleri',
                'order': 4
            },
            {
                'name': 'Nargile',
                'description': 'Kaliteli nargile çeşitleri ve aromalar',
                'order': 5
            },
            {
                'name': 'Alkollü İçecekler / Alcohol Drinks',
                'description': 'Kaliteli alkollü içecek seçenekleri',
                'order': 6
            },
            {
                'name': 'Çerez Tabağı / Snacks',
                'description': 'Çerez ve peynir tabakları',
                'order': 7
            },
            {
                'name': 'Aperitifler / Aperitifs',
                'description': 'Özel aperitif kokteylleri',
                'order': 8
            },
            {
                'name': 'Soğuk İçecekler / Cold Drinks',
                'description': 'Serinletici soğuk içecekler',
                'order': 9
            },
            {
                'name': 'Sıcak İçecekler / Hot Drinks',
                'description': 'Isıtan sıcak içecek çeşitleri',
                'order': 10
            },
            {
                'name': 'Şişe Biralar / Bottle Beers',
                'description': 'Yerli ve ithal bira çeşitleri',
                'order': 11
            }
        ]

        created_count = 0
        for cat_data in categories:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={
                    'description': cat_data['description'],
                    'order': cat_data['order'],
                    'is_active': True
                }
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✅ "{category.name}" kategorisi oluşturuldu')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'⚠️ "{category.name}" kategorisi zaten mevcut')
                )

        self.stdout.write(
            self.style.SUCCESS(f'\n🎉 Toplam {created_count} kategori oluşturuldu!')
        )
