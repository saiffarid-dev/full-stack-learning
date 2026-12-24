from django.shortcuts import render
from .models import UserList
from django.views.decorators.cache import cache_page
from django.core.cache import cache
from django.http import HttpResponse


def users_list(request):
    users = UserList.objects.all()
    return render(request, 'users.html', {'users': users})
    

def clear_catch(request):
    cache.clear()
    return HttpResponse("All Cache Cleared")