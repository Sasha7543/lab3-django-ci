from django.urls import path

from .views import (
    CaseListView,
    HomeView,
    ServiceDetailView,
    ServiceListView,
    contact_view,
    crm_dashboard,
)


urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("services/", ServiceListView.as_view(), name="services"),
    path("services/<slug:slug>/", ServiceDetailView.as_view(), name="service_detail"),
    path("cases/", CaseListView.as_view(), name="cases"),
    path("contact/", contact_view, name="contact"),
    path("crm/", crm_dashboard, name="crm_dashboard"),
]
