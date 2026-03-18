from django.contrib import admin
from .models import Contact, Lead, Activity


class ActivityInline(admin.TabularInline):
    model = Activity
    extra = 1
    fields = ['activity_type', 'date', 'description']


class LeadInline(admin.TabularInline):
    model = Lead
    extra = 0
    fields = ['title', 'service_type', 'stage', 'estimated_value_eur', 'probability_pct']
    show_change_link = True


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'company', 'title', 'role', 'email', 'phone']
    search_fields = ['first_name', 'last_name', 'company', 'email']
    list_filter = ['role']
    inlines = [LeadInline]


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ['title', 'contact', 'service_type', 'stage', 'estimated_value_eur', 'probability_pct', 'next_action_date']
    list_filter = ['stage', 'service_type', 'source']
    search_fields = ['title', 'contact__first_name', 'contact__last_name', 'contact__company']
    inlines = [ActivityInline]
    fieldsets = (
        ('Perustiedot', {'fields': ('contact', 'title', 'service_type', 'source')}),
        ('Myyntiputki', {'fields': ('stage', 'estimated_value_eur', 'probability_pct')}),
        ('Seuraava askel', {'fields': ('next_action', 'next_action_date')}),
        ('Muistiinpanot', {'fields': ('notes',), 'classes': ('collapse',)}),
    )


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['get_activity_type_display', 'lead', 'date', 'description']
    list_filter = ['activity_type', 'date']
