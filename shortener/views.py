from django.shortcuts import render, redirect
from .forms import URLForm
from .models import URL

def home(request):
    short_url = None
    if request.method == 'POST':
        form = URLForm(request.POST)
        if form.is_valid():
            url_obj = form.save()
            short_url = request.build_absolute_uri('/') + url_obj.short_code
    else:
        form = URLForm()

    return render(request, 'shortener/home.html', {'form': form, 'short_url': short_url})

from django.http import HttpResponseRedirect, Http404

def redirect_to_original(request, short_code):
    try:
        url = URL.objects.get(short_code=short_code)
        url.click_count += 1
        url.save()
        return HttpResponseRedirect(url.original_url)
    except URL.DoesNotExist:
        raise Http404("Short URL not found")


