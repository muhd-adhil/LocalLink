from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Service, ServiceFeature, SubService, Booking, Review


# ===== USER =====
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'category', 'is_active')
    list_filter = ('role', 'is_active', 'category')
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Local Link', {'fields': ('role', 'phone', 'category')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Local Link', {'fields': ('role', 'phone', 'category')}),
    )


# ===== SERVICE =====
class ServiceFeatureInline(admin.TabularInline):
    model = ServiceFeature
    extra = 1


class SubServiceInline(admin.TabularInline):
    model = SubService
    extra = 1


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('icon', 'title', 'slug', 'starting_price', 'rating', 'pro_count')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ServiceFeatureInline, SubServiceInline]


# ===== BOOKING =====
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_id', 'customer', 'service', 'sub_service', 'date', 'status', 'price', 'assigned_pro')
    list_filter = ('status', 'service', 'date')
    readonly_fields = ('booking_id', 'created_at', 'confirmed_at')
    search_fields = ('booking_id', 'customer__username', 'customer__email')


# ===== REVIEW =====
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'service', 'rating', 'verified', 'created_at')
    list_filter = ('service', 'rating', 'verified')
    search_fields = ('title', 'text', 'user__username')
