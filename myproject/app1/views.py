from django.shortcuts import render
from .models import AIInfo

def ai_dashboard(request):
    ai_infos = AIInfo.objects.all()
    return render(request, 'app1/product_list.html', {'ai_infos': ai_infos})
