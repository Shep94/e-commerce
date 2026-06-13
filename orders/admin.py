from django.contrib import admin
from .models import Order, OrderItem
from users.models import User, Profile

class OrderItemInLine(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'email', 'paid', 'status', 'created')
    list_filter = ('paid', 'status', 'created')
    inlines = [OrderItemInLine]

admin.site.register(Profile)