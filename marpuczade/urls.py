"""marpuczade URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('cafe.urls')),
    path('robots.txt', lambda r: HttpResponse('User-agent: *\nAllow: /\nSitemap: /sitemap.xml', content_type='text/plain')),
    path('sitemap.xml', lambda r: HttpResponse('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>'+r.build_absolute_uri('/')+'</loc></url>\n  <url><loc>'+r.build_absolute_uri('/menu/')+'</loc></url>\n  <url><loc>'+r.build_absolute_uri('/konum/')+'</loc></url>\n</urlset>', content_type='application/xml')),
]

# Media files için URL pattern
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
