from django.contrib import admin
from .exports import export_concessions_to_csv
from .models import Benefit, Beneficiary, CostCenter, Concession, Source


@admin.register(Benefit)
class BenefitAdmin(admin.ModelAdmin):
    list_display = ('type_benefit', 'description_benefit')
    search_fields = ('type_benefit',)
    list_filter = ('type_benefit',)


@admin.register(Beneficiary)
class BeneficiaryAdmin(admin.ModelAdmin):
    list_display = ('name', 'type_beneficiary')
    search_fields = ('name',)
    list_filter = ('type_beneficiary',)


@admin.register(CostCenter)
class CostCenterAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    list_filter = ('name',)

@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    list_filter = ('name',)

@admin.register(Concession)
class ConcessionAdmin(admin.ModelAdmin):
    list_display = ('beneficiary', 'benefit', 'cost_center', 'date_concession', 'value', 'source')
    search_fields = ('beneficiary__name', 'benefit__type_benefit', 'cost_center__name', 'source__name')
    list_filter = ('date_concession', 'beneficiary__type_beneficiary', 'benefit')
    date_hierarchy = 'date_concession'


    def export_to_csv(self, request, queryset):
        return export_concessions_to_csv(
            queryset.select_related('beneficiary', 'benefit', 'cost_center', 'source')
        )

    export_to_csv.short_description = 'Exportar concessões para CSV'
    actions = [export_to_csv]
