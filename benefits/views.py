import csv
from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import render
from django.utils.dateparse import parse_date
from .models import Concession, Benefit, CostCenter, Source
from django.db.models import Q # Keep Q just in case you decide to add a general search later


def _parse_date(value):
    """Return a date parsed from YYYY-MM-DD, or None if missing or invalid."""
    if not value:
        return None
    try:
        return parse_date(value)
    except ValueError:
        return None


def _parse_positive_int(value):
    """Return a positive integer from a query parameter, or None if invalid."""
    if not value:
        return None
    try:
        parsed = int(value)
    except (TypeError, ValueError):
        return None
    return parsed if parsed > 0 else None


def concession_list_public(request):
    # Capture parameters
    start_date = _parse_date(request.GET.get('data_inicio'))
    end_date = _parse_date(request.GET.get('data_fim'))
    beneficiary_name = request.GET.get('nome_beneficiario')

    # Base QuerySet
    concessions = Concession.objects.select_related('beneficiary', 'benefit', 'cost_center', 'source').order_by('-date_concession') # Added ordering for better display

    # Filtra de uma data inicial em diante (se preenchida e válida)
    if start_date:
        concessions = concessions.filter(date_concession__gte=start_date)

    # Filtra até uma data final (se preenchida e válida)
    if end_date:
        concessions = concessions.filter(date_concession__lte=end_date)

    for param_name, field_name in (
        ('beneficio', 'benefit_id'),
        ('centro_custo', 'cost_center_id'),
        ('fonte_recurso', 'source_id'),
    ):
        parsed_id = _parse_positive_int(request.GET.get(param_name))
        if parsed_id is not None:
            concessions = concessions.filter(**{field_name: parsed_id})

    if beneficiary_name:
        concessions = concessions.filter(beneficiary__name__icontains=beneficiary_name)

    # Handle CSV export
    if request.GET.get('export') == 'csv':
        return export_concessions_to_csv(concessions)

    # Pagination
    paginator = Paginator(concessions, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Clean query string for pagination links
    query_dict = request.GET.copy()
    if 'page' in query_dict:
        del query_dict['page']
    query_string = query_dict.urlencode()

    return render(request, 'concessions/public_list.html', {
        'page_obj': page_obj,
        'query_string': query_string,
        'beneficios': Benefit.objects.all(),
        'centros_custo': CostCenter.objects.all(),
        'fontes_recurso': Source.objects.all(),
        'request': request,
    })

def export_concessions_to_csv(concessions):
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="concessoes.csv"'

    response.write('\ufeff')

    writer = csv.writer(response, delimiter=';')
    
    
    writer.writerow([
        'Beneficiário',
        'Benefício',
        'Centro de Custo',
        'Fonte de Recurso',
        'Data',
        'Valor'
    ])

    for c in concessions:
        writer.writerow([
            c.beneficiary.name,
            c.benefit.type_benefit,
            c.cost_center.name,
            c.source.name,
            c.date_concession.strftime('%d/%m/%Y'),
            f'{c.value:.2f}'.replace('.', ','), # Format for Brazilian currency with comma
        ])

    return response




