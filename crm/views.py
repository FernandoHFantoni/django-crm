from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from .models import Customer, Contact, Lead, Deal, Activity, Note


def dashboard(request):
    """Main dashboard view showing CRM statistics"""
    context = {
        'total_customers': Customer.objects.count(),
        'total_leads': Lead.objects.count(),
        'total_deals': Deal.objects.count(),
        'active_customers': Customer.objects.filter(status='active').count(),
        'new_leads': Lead.objects.filter(status='new').count(),
        'recent_activities': Activity.objects.all()[:5],
        'recent_customers': Customer.objects.all()[:5],
        'recent_leads': Lead.objects.all()[:5],
    }

    # Calculate total deal value
    total_deal_value = Deal.objects.aggregate(total=Sum('value'))['total'] or 0
    context['total_deal_value'] = total_deal_value

    return render(request, 'crm/dashboard.html', context)


def customer_list(request):
    """List all customers"""
    customers = Customer.objects.all()
    return render(request, 'crm/customer_list.html', {'customers': customers})


def customer_detail(request, pk):
    """Display detailed view of a customer"""
    customer = get_object_or_404(Customer, pk=pk)
    contacts = customer.contacts.all()
    deals = customer.deals.all()
    activities = customer.activities.all()
    notes = customer.notes.all()

    context = {
        'customer': customer,
        'contacts': contacts,
        'deals': deals,
        'activities': activities,
        'notes': notes,
    }
    return render(request, 'crm/customer_detail.html', context)


def lead_list(request):
    """List all leads"""
    leads = Lead.objects.all()
    return render(request, 'crm/lead_list.html', {'leads': leads})


def lead_detail(request, pk):
    """Display detailed view of a lead"""
    lead = get_object_or_404(Lead, pk=pk)
    activities = lead.activities.all()
    notes = lead.notes.all()

    context = {
        'lead': lead,
        'activities': activities,
        'notes': notes,
    }
    return render(request, 'crm/lead_detail.html', context)


def deal_list(request):
    """List all deals"""
    deals = Deal.objects.all()
    return render(request, 'crm/deal_list.html', {'deals': deals})


def deal_detail(request, pk):
    """Display detailed view of a deal"""
    deal = get_object_or_404(Deal, pk=pk)
    activities = deal.activities.all()
    notes = deal.notes.all()

    context = {
        'deal': deal,
        'activities': activities,
        'notes': notes,
    }
    return render(request, 'crm/deal_detail.html', context)


def activity_list(request):
    """List all activities"""
    activities = Activity.objects.all()
    return render(request, 'crm/activity_list.html', {'activities': activities})
