from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('pricing/', views.pricing, name='pricing'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),
    path('gallery/', views.gallery, name='gallery'),
    path('portfolio_details/', views.portfolio_details, name='portfolio_details'),
    path('appointment/', views.appointment, name='appointment'),
    # path('blog_details/', views.portfolio, name='blog_details'),
    path('blog/<slug:slug>/', views.blog_details, name='blog_details'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

      # Placeholder view

