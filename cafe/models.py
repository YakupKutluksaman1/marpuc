from django.db import models


class Category(models.Model):
    """Ürün kategorileri için model"""
    name = models.CharField(max_length=100, verbose_name="Kategori Adı")
    name_en = models.CharField(max_length=100, blank=True, null=True, verbose_name="Kategori Adı (İngilizce)")
    description = models.TextField(blank=True, null=True, verbose_name="Açıklama")
    description_en = models.TextField(blank=True, null=True, verbose_name="Açıklama (İngilizce)")
    image = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="Kategori Resmi")
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Oluşturulma Tarihi")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Güncelleme Tarihi")

    class Meta:
        verbose_name = "Kategori"
        verbose_name_plural = "Kategoriler"
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Product(models.Model):
    """Kafe ürünleri için model"""
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Kategori")
    name = models.CharField(max_length=200, verbose_name="Ürün Adı")
    name_en = models.CharField(max_length=200, blank=True, null=True, verbose_name="Ürün Adı (İngilizce)")
    description = models.TextField(blank=True, null=True, verbose_name="Açıklama")
    description_en = models.TextField(blank=True, null=True, verbose_name="Açıklama (İngilizce)")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Fiyat")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Ürün Resmi")
    is_available = models.BooleanField(default=True, verbose_name="Mevcut")
    is_featured = models.BooleanField(default=False, verbose_name="Öne Çıkan")
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Oluşturulma Tarihi")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Güncelleme Tarihi")

    class Meta:
        verbose_name = "Ürün"
        verbose_name_plural = "Ürünler"
        ordering = ['category__order', 'order', 'name']

    def __str__(self):
        return f"{self.category.name} - {self.name}"


class HookahSubcategory(models.Model):
    """Nargile için yönetilebilir alt kategori (ör. Nakhla, El Fakher)"""
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='hookah_subcategories', verbose_name="Kategori")
    name = models.CharField(max_length=200, verbose_name="Alt Kategori Adı")
    name_en = models.CharField(max_length=200, blank=True, null=True, verbose_name="Alt Kategori Adı (İngilizce)")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=400.00, verbose_name="Fiyat")
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")

    class Meta:
        verbose_name = "Nargile Alt Kategorisi"
        verbose_name_plural = "Nargile Alt Kategorileri"
        ordering = ['order', 'name']

    def __str__(self) -> str:
        return f"{self.category.name} - {self.name}"

    def has_valid_english_name(self) -> bool:
        """Return True when English name exists and is not a placeholder like "{{ ... }}"."""
        if not self.name_en:
            return False
        text = str(self.name_en)
        return ('{' not in text) and ('}' not in text)

    def display_name(self) -> str:
        """Return combined name like "Turkish (English)" when valid English exists."""
        if self.has_valid_english_name():
            return f"{self.name} ({self.name_en})"
        return self.name


class HookahFlavor(models.Model):
    """Nargile alt kategorisi içinde aroma/çeşit"""
    subcategory = models.ForeignKey(HookahSubcategory, on_delete=models.CASCADE, related_name='flavors', verbose_name="Alt Kategori")
    name = models.CharField(max_length=200, verbose_name="Aroma Adı")
    name_en = models.CharField(max_length=200, blank=True, null=True, verbose_name="Aroma Adı (İngilizce)")
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")

    class Meta:
        verbose_name = "Nargile Aroması"
        verbose_name_plural = "Nargile Aromaları"
        ordering = ['subcategory__order', 'order', 'name']

    def __str__(self) -> str:
        return f"{self.subcategory.name} - {self.name}"

    def has_valid_english_name(self) -> bool:
        """Return True when English name exists and is not a placeholder like "{{ ... }}"."""
        if not self.name_en:
            return False
        text = str(self.name_en)
        return ('{' not in text) and ('}' not in text)

    def display_name(self) -> str:
        """Return combined name like "Turkish (English)" when valid English exists."""
        if self.has_valid_english_name():
            return f"{self.name} ({self.name_en})"
        return self.name


class GalleryImage(models.Model):
    """Homepage/gallery images uploaded via admin."""
    title = models.CharField(max_length=200, blank=True, null=True, verbose_name="Başlık")
    image = models.ImageField(upload_to='gallery/', verbose_name="Görsel")
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")
    is_active = models.BooleanField(default=True, verbose_name="Aktif")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Galeri Görseli"
        verbose_name_plural = "Galeri Görselleri"
        ordering = ['order', '-created_at']

    def __str__(self) -> str:
        return self.title or f"Görsel #{self.pk}"