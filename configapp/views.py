from django.shortcuts import render

def folio_home(request):
    return render(request, 'folioone/index.html')

def folio_about(request):
    return render(request, 'folioone/about.html')

def folio_portfolio(request):
    return render(request, 'folioone/portfolio.html')

def folio_contact(request):
    return render(request, 'folioone/contact.html')