from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator

from .models import HeroSlider
from .models import Service
from .models import Category
from .models import AboutSection
from .models import TeamMember
from .models import CallToAction
from .models import Testimonial
from .models import ServiceOption
from .models import PricingPlan
from .models import Blog, BlogCategory
from .forms import ContactForm, AppointmentForm
from .models import ContactInfo, Appointment


# from .models import PortfolioCategory,PortfolioItem




def index(request):
   
   services = Service.objects.filter(is_active=True)
   sliders = HeroSlider.objects.filter(is_active=True)
   categories = Category.objects.filter(is_active=True)
   return render(request, 'website/index.html', {'sliders': sliders, 'services':services, 'categories': categories})

def about(request):
      cta = CallToAction.objects.filter(is_active=True).first()
      about = AboutSection.objects.first()
      team_members = TeamMember.objects.all()
      testimonials = Testimonial.objects.filter(is_active=True)
      return render(request, 'website/about.html', {'about': about,'team_members': team_members,'cta': cta, 'testimonials': testimonials})



def services(request):
    service_options = ServiceOption.objects.filter(is_active=True)
    services = Service.objects.filter(is_active=True)
   
    return render(request, 'website/services.html',{ 'services': services,'service_options': service_options})

def pricing(request):

    faqs = ServiceOption.objects.filter(is_active=True)
    pricing_plans = PricingPlan.objects.filter(is_active=True)
    return render(request, 'website/pricing.html',{'pricing_plans': pricing_plans, 'faqs': faqs})

def portfolio(request):
    
   
    return render(request, 'website/portfolio.html')

def blog(request):
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    
    blogs = Blog.objects.filter(is_active=True)
    categories = BlogCategory.objects.all()
    
    # Search functionality
    if search_query:
        blogs = blogs.filter(title__icontains=search_query) | blogs.filter(content__icontains=search_query)
    
    # Category filter
    if category_filter:
        blogs = blogs.filter(category__slug=category_filter)
    
    # Order by latest
    blogs = blogs.order_by('-published_at')
    
    # Pagination
    paginator = Paginator(blogs, 6)  # 6 blogs per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    featured_blogs = Blog.objects.filter(is_active=True).order_by('-published_at')[:5]
    
    context = {
        'page_obj': page_obj,
        'blogs': page_obj.object_list,
        'featured_blogs': featured_blogs,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter
    }
    return render(request, 'website/blog.html', context)

def contact(request):
    contact_info = ContactInfo.objects.first()
    form = ContactForm()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')

    context = {
        'form': form,
        'location': ' shedubhar amreli',
           'contact_info': contact_info  # 🔴 change to your location
    }
    

    return render(request, 'website/contact.html',context)

def gallery(request):
    return render(request, 'website/gallery.html')

def portfolio_details(request):
    return render(request, 'website/portfolio-details.html')


def blog_details(request, slug):
    blog = get_object_or_404(Blog, slug=slug)
    recent_posts = Blog.objects.filter(is_active=True).order_by('-published_at')[:5]
    all_categories = BlogCategory.objects.all()
    
    # Get previous and next posts
    all_posts = Blog.objects.filter(is_active=True).order_by('-published_at')
    posts_list = list(all_posts)
    current_index = posts_list.index(blog)
    
    prev_post = posts_list[current_index + 1] if current_index + 1 < len(posts_list) else None
    next_post = posts_list[current_index - 1] if current_index > 0 else None
    
    # Build absolute URL for social sharing
    absolute_url = request.build_absolute_uri()
    
    context = {
        'blog': blog,
        'recent_posts': recent_posts,
        'all_categories': all_categories,
        'prev_post': prev_post,
        'next_post': next_post,
        'absolute_url': absolute_url,
    }
    return render(request, 'website/blog-details.html', context)
    

def appointment(request):
    form = AppointmentForm()
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your appointment has been successfully submitted! We will contact you soon.')
            return redirect('appointment')
    
    context = {
        'form': form
    }
    return render(request, 'website/appointment.html', context)


