from django.contrib import admin
from .models import Category
# Register your models here.
from .models import HeroSlider
from .models import Service
from .models import AboutSection, AboutFeature
from .models import TeamMember
from .models import CallToAction
from .models import Testimonial
from .models import ServiceOption
from .models import PricingPlan, PricingFeature
from .models import Blog, BlogCategory
from .models import Contact
from .models import ContactInfo
from .models import Appointment

admin.site.register(HeroSlider)
admin.site.register(Service)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'total_pictures', 'is_active', 'order')
    list_editable = ('is_active', 'order')


# @admin.register(ServiceOption)
# class ServiceOptionAdmin(admin.ModelAdmin):
#     list_display = ('order', 'title', 'is_active')
#     list_editable = ('is_active',)
#     ordering = ('order',)



class PricingFeatureInline(admin.TabularInline):
    model = PricingFeature
    extra = 1

@admin.register(PricingPlan)
class PricingPlanAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'duration', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    inlines = [PricingFeatureInline]







class AboutFeatureInline(admin.TabularInline):
    model = AboutFeature
    extra = 1

@admin.register(AboutSection)
class AboutSectionAdmin(admin.ModelAdmin):
    inlines = [AboutFeatureInline]




@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation')




@admin.register(CallToAction)
class CallToActionAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')



@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'role')



# Register Service model
# @admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    search_fields = ('title', 'description')
    list_filter = ('is_active',)
    ordering = ('title',)

# Register ServiceOption model
@admin.register(ServiceOption)
class ServiceOptionAdmin(admin.ModelAdmin):
    list_display = ('order', 'title', 'is_active')
    search_fields = ('title', 'description')
    list_filter = ('is_active',)
    ordering = ('order',)




# Register BlogCategory
@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {"slug": ("name",)}  # auto-fill slug from name
    ordering = ('name',)

# Register Blog
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'published_at', 'is_active', 'comments_count')
    list_filter = ('category', 'is_active', 'published_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {"slug": ("title",)}  # auto-fill slug from title
    date_hierarchy = 'published_at'
    ordering = ('-published_at',)




admin.site.register(Contact)


admin.site.register(ContactInfo)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'service', 'appointment_date', 'appointment_time', 'status', 'created_at')
    list_filter = ('status', 'appointment_date', 'created_at')
    search_fields = ('name', 'email', 'phone', 'service')
    readonly_fields = ('created_at',)
    list_editable = ('status',)
    date_hierarchy = 'appointment_date'
    ordering = ('-appointment_date', '-appointment_time')
