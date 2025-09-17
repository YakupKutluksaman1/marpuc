from django.core.management.base import BaseCommand
from cafe.models import Category, HookahSubcategory, HookahFlavor


DATA = {
    'Nakhla': ['Cappuccino', 'Elma', 'Şeftali', 'Vişne'],
    'El Fakher': ['Elma', 'Üzüm'],
    'Dark': ['Havana Pro', 'Cookki', 'Browni', 'Nutela'],
    'Meyveler': [
        'Portakal', 'Limon', 'Çilek', 'Yaban Mersini', 'Böğürtlen', 'Karpuz', 'Kavun',
        'Sakız', 'Bisküvi', 'Nane', 'Vivident', 'Moskow', 'Gül', 'Love 66', 'Lady Killer',
        'Fındık', 'Tatlı Cadı', 'Sütlü Muz', 'Muz', 'Osmanlı'
    ],
    'Karışımlar': [
        'Sütlü Bisküvi', 'Portokala Limon Nane', 'Çilek Nane', 'Yaban Mersini Çilek Nane',
        'Karpuz Çilek', 'Sakız Nane', 'Üzüm Vişne', 'Dejavu', 'Tatlı Cadı',
        'Love 66 / Lady Killer', 'İzmir Romantik', 'Merly', 'Lee Bom Bom', 'Gül Nane',
        'Fındık Vanilya', 'Çilek Vivident', 'Gül Karpuz Nane', 'Böğürtlen Üzüm Çilek Nane'
    ],
}

EN_SUBS = {
    'Nakhla': 'NAKHLA',
    'El Fakher': 'EL FAKHER',
    'Dark': 'DARK',
    'Meyveler': 'FRUITS',
    'Karışımlar': 'MIXES',
}

EN_FLAVORS = {
    # Basics
    'Cappuccino': 'Cappuccino',
    'Elma': 'Apple',
    'Şeftali': 'Peach',
    'Vişne': 'Cherry',
    'Üzüm': 'Grape',
    'Havana Pro': 'Havana Pro',
    'Cookie': 'Cookie',
    'Brownie': 'Brownie',
    'Nutella': 'Nutella',
    'Portakal': 'Orange',
    'Limon': 'Lemon',
    'Çilek': 'Strawberry',
    'Yaban Mersini': 'Blueberry',
    'Böğürtlen': 'Blackberry',
    'Karpuz': 'Watermelon',
    'Kavun': 'Melon',
    'Sakız': 'Gum',
    'Bisküvi': 'Biscuit',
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
    # Mixes
    'Sütlü Bisküvi': 'Milky Biscuit',
    'Portokala Limon Nane': 'Orange, Lemon, Mint',
    'Çilek Nane': 'Strawberry, Mint',
    'Yaban Mersini Çilek Nane': 'Blueberry, Strawberry, Mint',
    'Karpuz Çilek': 'Watermelon, Strawberry',
    'Sakız Nane': 'Gum, Mint',
    'Üzüm Vişne': 'Grape, Cherry',
    'Dejavu': 'Dejavu',
    'Love 66 / Lady Killer': 'Love 66 / Lady Killer',
    'İzmir Romantik': 'Izmir Romantic',
    'Merly': 'Merly',
    'Lee Bom Bom': 'Lee Bom Bom',
    'Gül Nane': 'Rose, Mint',
    'Fındık Vanilya': 'Hazelnut, Vanilla',
    'Çilek Vivident': 'Strawberry, Vivident',
    'Gül Karpuz Nane': 'Rose, Watermelon, Mint',
    'Böğürtlen Üzüm Çilek Nane': 'Blackberry, Grape, Strawberry, Mint',
}


class Command(BaseCommand):
    help = "Seeds Nargile (Hookah) subcategories and flavors under the 'Nargile' category"

    def handle(self, *args, **options):
        hookah_category, _ = Category.objects.get_or_create(name='Nargile', defaults={'is_active': True})
        hookah_category.is_active = True
        hookah_category.save()

        self.stdout.write(self.style.NOTICE("Seeding Nargile subcategories and flavors..."))

        sub_created = 0
        flav_created = 0

        for s_order, (sub_name, flavors) in enumerate(DATA.items(), start=1):
            sub, created = HookahSubcategory.objects.get_or_create(
                category=hookah_category,
                name=sub_name,
                defaults={
                    'order': s_order,
                    'is_active': True,
                },
            )
            if not created:
                # ensure order/active are consistent
                sub.order = s_order
                sub.is_active = True
                # set English name if missing
                if (not sub.name_en or '{' in str(sub.name_en) or '}' in str(sub.name_en)) and sub_name in EN_SUBS:
                    sub.name_en = EN_SUBS[sub_name]
                sub.save()
            else:
                sub_created += 1
                # set English name on first create
                if sub_name in EN_SUBS:
                    sub.name_en = EN_SUBS[sub_name]
                    sub.save()

            for f_order, flavor_name in enumerate(flavors, start=1):
                # normalize some misspellings to match EN map
                norm = flavor_name
                if norm == 'Cookki':
                    norm = 'Cookie'
                if norm == 'Browni':
                    norm = 'Brownie'
                if norm == 'Nutela':
                    norm = 'Nutella'

                flavor, f_created = HookahFlavor.objects.get_or_create(
                    subcategory=sub,
                    name=flavor_name,
                    defaults={
                        'order': f_order,
                        'is_active': True,
                    },
                )
                if f_created:
                    flav_created += 1
                    # set English name
                    flavor.name_en = EN_FLAVORS.get(norm)
                    flavor.save()
                else:
                    # fix placeholders or empties
                    if (not flavor.name_en) or ('{' in str(flavor.name_en) or '}' in str(flavor.name_en)):
                        flavor.name_en = EN_FLAVORS.get(norm)
                        flavor.save()

        self.stdout.write(self.style.SUCCESS(f"Alt kategoriler: +{sub_created}, Aromalar: +{flav_created}"))
        self.stdout.write(self.style.SUCCESS("Done."))


