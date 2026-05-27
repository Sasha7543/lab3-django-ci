from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import redirect, render
from django.views.generic import DetailView, ListView, TemplateView

from .forms import LeadRequestForm
from .models import LeadRequest, ProjectCase, Service


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["featured_services"] = Service.objects.filter(is_featured=True)[:3]
        context["cases_count"] = ProjectCase.objects.filter(published=True).count()
        context["requests_count"] = LeadRequest.objects.count()
        return context


class ServiceListView(ListView):
    model = Service
    template_name = "core/services.html"
    context_object_name = "services"


class ServiceDetailView(DetailView):
    model = Service
    template_name = "core/service_detail.html"
    context_object_name = "service"


class CaseListView(ListView):
    queryset = ProjectCase.objects.filter(published=True).select_related("service")
    template_name = "core/cases.html"
    context_object_name = "cases"


def contact_view(request):
    if request.method == "POST":
        form = LeadRequestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Заявку отримано. Менеджер зв'яжеться з вами найближчим часом.")
            return redirect("contact")
    else:
        form = LeadRequestForm()

    return render(request, "core/contact.html", {"form": form})


@login_required
def crm_dashboard(request):
    status_counts = {
        item["status"]: item["total"]
        for item in LeadRequest.objects.values("status").annotate(total=Count("id"))
    }
    context = {
        "new_requests": status_counts.get(LeadRequest.Status.NEW, 0),
        "in_progress_requests": status_counts.get(LeadRequest.Status.IN_PROGRESS, 0),
        "won_requests": status_counts.get(LeadRequest.Status.WON, 0),
        "recent_requests": LeadRequest.objects.select_related("service")[:8],
    }
    return render(request, "core/crm.html", context)
