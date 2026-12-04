from datetime import date
from decimal import Decimal
from django.contrib.admin.sites import AdminSite
from django.core.exceptions import ValidationError
from django.test import RequestFactory, TestCase
from django.urls import reverse
from .admin import ConcessionAdmin
from .models import Benefit, Beneficiary, CostCenter, Source, Concession

class BenefitModelTest(TestCase):
    def test_benefit_creation(self):
        benefit = Benefit.objects.create(
            type_benefit='Diária',
            description_benefit='Diária nacional'
        )
        self.assertEqual(benefit.type_benefit, 'Diária')
        self.assertEqual(str(benefit), 'Diária')

class BeneficiaryModelTest(TestCase):
    def test_beneficiary_creation(self):
        beneficiary = Beneficiary.objects.create(
            name='João Silva',
            type_beneficiary=Beneficiary.STUDENT
        )
        self.assertEqual(beneficiary.name, 'João Silva')
        self.assertEqual(beneficiary.type_beneficiary, 'Estudante')

class PublicViewTest(TestCase):
    def setUp(self):
        self.benefit = Benefit.objects.create(type_benefit='Auxílio')
        self.beneficiary = Beneficiary.objects.create(
            name='Maria Souza',
            type_beneficiary=Beneficiary.STUDENT,
        )
        self.cost_center = CostCenter.objects.create(name='FACOM')
        self.source = Source.objects.create(name='PROAE')
        self.concession = Concession.objects.create(
            beneficiary=self.beneficiary,
            benefit=self.benefit,
            cost_center=self.cost_center,
            source=self.source,
            date_concession=date(2026, 5, 10),
            value=Decimal('150.00'),
        )

    def test_concession_public_list_status_code(self):
        response = self.client.get(reverse('concession_public_list'))
        self.assertEqual(response.status_code, 200)

    def test_concession_public_list_valid_filters(self):
        response = self.client.get(
            reverse('concession_public_list'),
            {
                'data_inicio': '2026-05-01',
                'data_fim': '2026-05-31',
                'beneficio': str(self.benefit.id),
                'centro_custo': str(self.cost_center.id),
                'fonte_recurso': str(self.source.id),
                'nome_beneficiario': 'Maria',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Maria Souza')

    def test_concession_public_list_ignores_invalid_filters(self):
        response = self.client.get(
            reverse('concession_public_list'),
            {
                'data_inicio': 'invalida',
                'data_fim': '2026-99-99',
                'beneficio': 'abc',
                'centro_custo': '-5',
                'fonte_recurso': 'xyz',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Maria Souza')

    def test_concession_public_csv_export(self):
        response = self.client.get(
            reverse('concession_public_list'),
            {'export': 'csv'},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'text/csv; charset=utf-8')
        body = response.content.decode('utf-8-sig')
        self.assertIn('Beneficiário;Benefício;Centro de Custo;Fonte de Recurso;Data;Valor', body)
        self.assertIn('Maria Souza;Auxílio;FACOM;PROAE;10/05/2026;150,00', body)

    def test_concession_rejects_non_positive_value(self):
        for invalid_value in (Decimal('0.00'), Decimal('-10.00')):
            concession = Concession(
                beneficiary=self.beneficiary,
                benefit=self.benefit,
                cost_center=self.cost_center,
                source=self.source,
                date_concession=date(2026, 5, 10),
                value=invalid_value,
            )
            with self.assertRaises(ValidationError):
                concession.full_clean()

    def test_admin_export_to_csv_matches_public_format(self):
        model_admin = ConcessionAdmin(Concession, AdminSite())
        request = RequestFactory().get('/sistema/benefits/concession/')
        response = model_admin.export_to_csv(request, Concession.objects.all())
        body = response.content.decode('utf-8-sig')
        self.assertIn('Beneficiário;Benefício;Centro de Custo;Fonte de Recurso;Data;Valor', body)
        self.assertIn('Maria Souza;Auxílio;FACOM;PROAE;10/05/2026;150,00', body)

    def test_admin_requires_authentication(self):
        response = self.client.get('/sistema/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/sistema/login/', response.url)
