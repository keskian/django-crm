from django.shortcuts import render, get_object_or_404
from django.db.models import Sum, Count
from .models import Contact, Lead, Activity

STAGE_ORDER = ['new', 'contacted', 'qualified', 'proposal', 'negotiation', 'won', 'lost']

def pipeline(request):
    leads = Lead.objects.select_related('contact').all()
    active = leads.exclude(stage__in=['won', 'lost'])

    pipeline_cols = []
    for stage_val, stage_label in Lead.STAGE_CHOICES[:-2]:  # exclude won/lost
        col_leads = leads.filter(stage=stage_val)
        pipeline_cols.append({
            'stage': stage_val,
            'label': stage_label,
            'leads': col_leads,
            'total': sum(l.weighted_value for l in col_leads),
        })

    total_pipeline = sum(l.weighted_value for l in active)
    won_revenue = leads.filter(stage='won').aggregate(s=Sum('estimated_value_eur'))['s'] or 0
    overdue = active.filter(next_action_date__lt=__import__('datetime').date.today())

    context = {
        'pipeline_cols': pipeline_cols,
        'total_pipeline': total_pipeline,
        'won_revenue': won_revenue,
        'total_leads': leads.count(),
        'overdue_count': overdue.count(),
        'recent_activities': Activity.objects.select_related('lead').order_by('-date')[:5],
    }
    return render(request, 'crm/pipeline.html', context)


def contact_list(request):
    contacts = Contact.objects.annotate(lead_count=Count('leads')).all()
    return render(request, 'crm/contact_list.html', {'contacts': contacts})


def lead_detail(request, pk):
    lead = get_object_or_404(Lead, pk=pk)
    activities = lead.activities.all()
    context = {'lead': lead, 'activities': activities}
    return render(request, 'crm/lead_detail.html', context)
