from django.shortcuts import render


def catalog_view(request):
    return render(request, "shop/catalog.html")


