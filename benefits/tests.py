from django.test import TestCase
from .models import Benefit, Beneficiary, CostCenter, Source, Concession
from django.urls import reverse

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
    def test_concession_public_list_status_code(self):
        response = self.client.get(reverse('concession_public_list'))
        self.assertEqual(response.status_code, 200)
