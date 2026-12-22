from django.shortcuts import render
from .models import YoutubeUser
from django.core.cache import cache

def users_list(request):
    users = cache.get('users_data') # Try to get data from cache
    
    if not users:
        print("Cache miss: Fetching data from database")
        users = YoutubeUser.objects.all()
        cache.set('users_data', users, timeout=60) # Cache data for 60sec
    else:
        print("Cache hit: Fetching data from cache")

        
    return render(request, 'user_list.html', {'users': users})
    
