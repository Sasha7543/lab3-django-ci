from django.contrib import admin

from .models import Client, LeadRequest, ProjectCase, Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "price_from", "is_featured", "order")
    list_editable = ("is_featured", "order")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "short_description", "description")


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("company", "name", "email", "phone", "created_at")
    search_fields = ("company", "name", "email")
    readonly_fields = ("created_at",)


@admin.register(ProjectCase)
class ProjectCaseAdmin(admin.ModelAdmin):
    list_display = ("title", "client_name", "industry", "service", "published")
    list_filter = ("industry", "published", "service")
    search_fields = ("title", "client_name", "industry", "result")


@admin.register(LeadRequest)
class LeadRequestAdmin(admin.ModelAdmin):
    list_display = ("company", "full_name", "email", "service", "status", "created_at")
    list_filter = ("status", "service", "created_at")
    search_fields = ("company", "full_name", "email", "message")
    list_editable = ("status",)
    readonly_fields = ("created_at",)
