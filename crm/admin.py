from django.contrib import admin
from .models import Customer, Contact, Lead, Deal, Activity, Note


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'city', 'status', 'assigned_to', 'created_at']
    list_filter = ['status', 'created_at', 'industry']
    search_fields = ['name', 'email', 'phone', 'city']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'email', 'phone', 'website', 'industry', 'status')
        }),
        ('Address', {
            'fields': ('address', 'city', 'state', 'country', 'postal_code')
        }),
        ('Assignment', {
            'fields': ('assigned_to',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'customer', 'position', 'is_primary', 'created_at']
    list_filter = ['is_primary', 'created_at', 'customer']
    search_fields = ['first_name', 'last_name', 'email', 'customer__name']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email')
        }),
        ('Contact Details', {
            'fields': ('phone', 'mobile')
        }),
        ('Professional Information', {
            'fields': ('customer', 'position', 'department', 'is_primary')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'company_name', 'email', 'status', 'source', 'assigned_to', 'created_at']
    list_filter = ['status', 'source', 'created_at']
    search_fields = ['first_name', 'last_name', 'company_name', 'email']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Lead Information', {
            'fields': ('first_name', 'last_name', 'company_name', 'email', 'phone')
        }),
        ('Status & Source', {
            'fields': ('status', 'source', 'description')
        }),
        ('Assignment & Conversion', {
            'fields': ('assigned_to', 'converted_to_customer')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ['title', 'customer', 'value', 'stage', 'probability', 'expected_close_date', 'assigned_to', 'created_at']
    list_filter = ['stage', 'created_at', 'expected_close_date']
    search_fields = ['title', 'customer__name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Deal Information', {
            'fields': ('title', 'customer', 'value', 'description')
        }),
        ('Sales Stage', {
            'fields': ('stage', 'probability', 'expected_close_date')
        }),
        ('Assignment', {
            'fields': ('assigned_to',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['activity_type', 'subject', 'customer', 'lead', 'assigned_to', 'due_date', 'completed', 'created_at']
    list_filter = ['activity_type', 'completed', 'created_at', 'due_date']
    search_fields = ['subject', 'description', 'customer__name', 'lead__company_name']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Activity Details', {
            'fields': ('activity_type', 'subject', 'description')
        }),
        ('Related To', {
            'fields': ('customer', 'contact', 'lead', 'deal')
        }),
        ('Assignment & Due Date', {
            'fields': ('assigned_to', 'due_date', 'completed')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['get_preview', 'customer', 'contact', 'lead', 'deal', 'created_by', 'created_at']
    list_filter = ['created_at']
    search_fields = ['content', 'customer__name', 'lead__company_name']
    readonly_fields = ['created_at', 'updated_at']

    def get_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    get_preview.short_description = 'Note Preview'

    fieldsets = (
        ('Note Content', {
            'fields': ('content',)
        }),
        ('Related To', {
            'fields': ('customer', 'contact', 'lead', 'deal')
        }),
        ('Creator & Timestamps', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
