from django.urls import path

from . import views

urlpatterns = [
    path('', views.Boshsahifa.as_view(), name='boshsahifa'),
    path('index/', views.ListView.as_view(), name='index'),
    path('create/', views.CreateView.as_view(), name='create'),
    path('detail/<int:id>',views.DetailView.as_view(),name='detail'),
    path('update/<int:id>',views.UpdateView.as_view(),name='update'),
    path('delete/<int:id>',views.DeleteView.as_view(),name='delete'),
]