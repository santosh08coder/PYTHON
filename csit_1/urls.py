# <<<<<<< HEAD
# """
# URL configuration for csit_1 project.

# The `urlpatterns` list routes URLs to views. For more information please see:
#     https://docs.djangoproject.com/en/6.1/topics/http/urls/
# Examples:
# Function views
#     1. Add an import:  from my_app import views
#     2. Add a URL to urlpatterns:  path('', views.home, name='home')
# Class-based views
#     1. Add an import:  from other_app.views import Home
#     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
# Including another URLconf
#     1. Import the include() function: from django.urls import include, path
#     2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
# """
# from django.contrib import admin
# from django.urls import path

# urlpatterns = [
#     path('admin/', admin.site.urls),
# ]
# =======
# # """
# # URL configuration for csit_1 project.

# # The `urlpatterns` list routes URLs to views. For more information please see:
# #     https://docs.djangoproject.com/en/6.1/topics/http/urls/
# # Examples:
# # Function views
# #     1. Add an import:  from my_app import views
# #     2. Add a URL to urlpatterns:  path('', views.home, name='home')
# # Class-based views
# #     1. Add an import:  from other_app.views import Home
# #     2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
# # Including another URLconf
# #     1. Import the include() function: from django.urls import include, path
# #     2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
# # """
# # # from django.contrib import admin
# # # from django.urls import path

# # # urlpatterns = [
# # #     path('admin/', admin.site.urls),
# # # ]
# # from django.contrib import admin
# # from django.urls import path
# # from django.urls import include, path
# # import home_app.views import home,about,services,contact

# # urlpatterns = [
# #     path("admin/", admin.site.urls),
# #     path("", home,name='home'),
# #     path('about/',about,name='about'),
# #      path('gallery/',services,name='services'),
# #       path('/',contact,name='contact'),
# # ]
# from django.contrib import admin
# from django.urls import path
# from home_app.views import home, about, services, contact

# urlpatterns = [
#     path("admin/", admin.site.urls),
#     path("", home, name="home"),
#     path("about/", about, name="about"),
#     path("gallery/", services, name="services"),
#     path("contact/", contact, name="contact"),
# ]
# >>>>>>> 0b8e68709c04c25a875a1c91b36f54e029a9bd3a

from django.contrib import admin
from django.urls import path
from home_app.views import home  

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  
]
