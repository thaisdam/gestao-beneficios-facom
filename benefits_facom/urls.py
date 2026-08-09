from django.contrib import admin
from django.urls import path
from benefits.views import concession_list_public

#from django.urls import include

urlpatterns = [
    path('concessoes/', concession_list_public, name='concession_public_list'),
    path('sistema/', admin.site.urls),
    
]
