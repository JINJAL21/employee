"""
URL configuration for faculty project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from faculty_app.views import CreateWorkView,ReadWorkView,UpdateWorkView,DeleteWorkView,RetreiveWorkView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('create/',CreateWorkView.as_view(),name="create"),
    path('read/',ReadWorkView.as_view(),name="read"),
    path('update/<int:pk>/',UpdateWorkView.as_view(),name="update"),
    path('delete/<int:pk>/',DeleteWorkView.as_view(),name="delete"),
    path('retreive/<int:pk>/',RetreiveWorkView.as_view(),name="retreive")
]
