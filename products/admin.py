from django.contrib import admin

from .models import Category, Product, ProductImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_field = {'slug':('title',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_dispaly = ('name', 'price', 'stock', 'available')
    list_filter = ('available','category')
    #list_editable = ('price', 'stock', 'available')
    prepopulated_field  = {'slug':('name')}

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    prepopulated_field = {'slug': ('name')}
