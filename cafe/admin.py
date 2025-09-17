from django.contrib import admin
from .models import Category, Product, HookahSubcategory, HookahFlavor, GalleryImage


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_en', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'name_en', 'description', 'description_en']
    list_editable = ['order', 'is_active']
    fieldsets = (
        ('Temel Bilgiler', {
            'fields': ('name', 'name_en', 'description', 'description_en', 'image')
        }),
        ('Ayarlar', {
            'fields': ('order', 'is_active')
        }),
        ('Tarihler', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_en', 'category', 'price', 'is_available', 'is_featured', 'order', 'created_at']
    list_filter = ['category', 'is_available', 'is_featured', 'created_at']
    search_fields = ['name', 'name_en', 'description', 'description_en']
    list_editable = ['price', 'is_available', 'is_featured', 'order']
    fieldsets = (
        ('Temel Bilgiler', {
            'fields': ('category', 'name', 'name_en', 'description', 'description_en', 'image')
        }),
        ('Fiyat ve Ayarlar', {
            'fields': ('price', 'order')
        }),
        ('Durum', {
            'fields': ('is_available', 'is_featured')
        }),
        ('Tarihler', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ['created_at', 'updated_at']


class HookahFlavorInline(admin.TabularInline):
    model = HookahFlavor
    extra = 2
    fields = ('name', 'name_en', 'price', 'order', 'is_active')


@admin.register(HookahSubcategory)
class HookahSubcategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'name_en']
    list_editable = ['price', 'order', 'is_active']
    ordering = ['category__order', 'order', 'name']
    inlines = [HookahFlavorInline]


@admin.register(HookahFlavor)
class HookahFlavorAdmin(admin.ModelAdmin):
    list_display = ['name', 'subcategory', 'order', 'is_active']
    list_filter = ['subcategory', 'is_active']
    search_fields = ['name', 'name_en']
    ordering = ['subcategory__order', 'order', 'name']


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title']
    list_editable = ['order', 'is_active']
