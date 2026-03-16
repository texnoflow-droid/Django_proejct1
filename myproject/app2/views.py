from django.shortcuts import render
from .models import SearchHistory

def wikipedia_search(request):
    # Bu yerda modelni ham ishlatib ko'rishimiz mumkin (oxirgi qidiruvlar)
    recent_searches = SearchHistory.objects.all().order_by('-timestamp')[:5]
    return render(request, 'app2/category_list.html', {'recent_searches': recent_searches})
