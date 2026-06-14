"""
URL configuration for web project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("admin/", admin.site.urls),
    path('',views.web_page,name='web'),
    path('heroes',views.heroes_page,name='heroes'),
    path('comic',views.comic_page,name='comic'),
    path('detail/<int:id>',views.comic_detail,name='detail'),
    path('signup',views.sign_up,name='signup'),
    path('login',views.log_in,name='login'),
    path('logout',views.log_out,name='logout'),
    path('game',views.game_page,name='game'),
    path('games/<int:id>',views.game_detail,name='games'),
    path('success/<int:id>',views.success_page,name='success'),
    path('comic_success/<int:id>',views.comic_success,name='comic_success'),


]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
