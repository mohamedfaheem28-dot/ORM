from django.contrib import admin
from .models import Restaurant, MenuItem, Customer, DeliveryPartner, Order, OrderItem


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine', 'phone', 'rating', 'is_open')
    list_filter = ('cuisine', 'is_open')
    search_fields = ('name', 'cuisine')


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'price', 'is_veg', 'is_available')
    list_filter = ('restaurant', 'is_veg', 'is_available')
    search_fields = ('name',)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone')
    search_fields = ('name', 'email')


@admin.register(DeliveryPartner)
class DeliveryPartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'vehicle_number', 'is_available')
    list_filter = ('is_available',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'restaurant', 'delivery_partner', 'status', 'ordered_at', 'total_amount')
    list_filter = ('status', 'restaurant')
    inlines = [OrderItemInline]