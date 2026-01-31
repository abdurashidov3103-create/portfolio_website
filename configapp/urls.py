from django.urls import path
from . import views

urlpatterns = [
    path('folio/', views.folio_home, name='folio_home'),
    path('folio/about/', views.folio_about, name='folio_about'),
    path('folio/portfolio/', views.folio_portfolio, name='folio_portfolio'),
    path('folio/contact/', views.folio_contact, name='folio_contact'),
]
