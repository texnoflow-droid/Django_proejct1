from django.shortcuts import render
from .models import Phone, Category

def phone_list(request):
    category_id = request.GET.get('category')
    categories = Category.objects.all()
    
    if category_id:
        phones = Phone.objects.filter(category_id=category_id)
    else:
        phones = Phone.objects.all()
        
    return render(request, 'app1/phone_list.html', {
        'phones': phones,
        'categories': categories,
        'selected_category': category_id
    })
