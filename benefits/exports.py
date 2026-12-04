import csv
from django.http import HttpResponse


def export_concessions_to_csv(concessions, filename='concessoes.csv'):
    """Export a queryset of Concession records to an Excel-friendly UTF-8 CSV response."""
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    response.write('\ufeff')

    writer = csv.writer(response, delimiter=';')
    writer.writerow([
        'Beneficiário',
        'Benefício',
        'Centro de Custo',
        'Fonte de Recurso',
        'Data',
        'Valor',
    ])

    for concession in concessions:
        writer.writerow([
            concession.beneficiary.name,
            concession.benefit.type_benefit,
            concession.cost_center.name,
            concession.source.name,
            concession.date_concession.strftime('%d/%m/%Y'),
            f'{concession.value:.2f}'.replace('.', ','),
        ])

    return response
