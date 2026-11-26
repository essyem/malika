from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Lead


def index(request):
    """Render the Al Malika Trading Centre landing page."""
    return render(request, 'website/index.html', {
        'service_choices': Lead.SERVICE_CHOICES,
    })


@require_POST
def submit_lead(request):
    """Capture a direct message from the website and save it as a Lead."""
    name = request.POST.get('name', '').strip()
    phone = request.POST.get('phone', '').strip()
    email = request.POST.get('email', '').strip()
    service_interest = request.POST.get('service_interest', 'sales').strip()
    message = request.POST.get('message', '').strip()

    if not name or not phone or not message:
        return HttpResponse(
            '<div class="p-4 rounded-xl bg-red-50 border border-red-200 text-red-700 text-sm font-medium">'
            '<i class="fa-solid fa-circle-exclamation mr-2"></i>'
            'Please fill in your name, phone/WhatsApp number, and message.'
            '</div>',
            status=400,
        )

    valid_services = dict(Lead.SERVICE_CHOICES)
    if service_interest not in valid_services:
        service_interest = 'other'

    lead = Lead.objects.create(
        name=name,
        phone=phone,
        email=email,
        service_interest=service_interest,
        message=message,
    )

    response = render(request, 'website/partials/lead_success.html', {'lead': lead})
    response['HX-Trigger'] = 'leadSubmitted'
    return response


@staff_member_required
def leads_dashboard(request):
    """Lightweight staff dashboard for managing incoming website leads."""
    status_filter = request.GET.get('status', '')
    leads = Lead.objects.all()
    if status_filter in dict(Lead.STATUS_CHOICES):
        leads = leads.filter(status=status_filter)

    counts = {
        'total': Lead.objects.count(),
        'new': Lead.objects.filter(status='new').count(),
        'contacted': Lead.objects.filter(status='contacted').count(),
        'qualified': Lead.objects.filter(status='qualified').count(),
        'closed': Lead.objects.filter(status='closed').count(),
    }

    return render(request, 'website/leads_dashboard.html', {
        'leads': leads,
        'counts': counts,
        'status_filter': status_filter,
        'status_choices': Lead.STATUS_CHOICES,
    })


@staff_member_required
@require_POST
def update_lead_status(request, lead_id):
    """Update a lead's status and optional notes from the dashboard."""
    lead = get_object_or_404(Lead, id=lead_id)
    new_status = request.POST.get('status', lead.status)
    if new_status in dict(Lead.STATUS_CHOICES):
        lead.status = new_status
    if 'notes' in request.POST:
        lead.notes = request.POST.get('notes', '').strip()
    lead.save()
    return redirect('leads_dashboard')
