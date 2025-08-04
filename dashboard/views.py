from django.shortcuts import render

def base(request):
    data = {
        'title': "Landing Page' Dashboard",
    }

    # return HttpResponse("¡Bienvenido a la aplicación Django!")
    # return render(request, 'dashboard/base.html')
    return render(request, 'dashboard/index.html', data)

# Create your views here.
