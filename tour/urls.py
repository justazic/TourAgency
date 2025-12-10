from django.urls import path
from .views import TourList,TourDetail,TourCreate,TourUpdate,TourDelete

app_name = 'tour'

urlpatterns = [
    path('', TourList.as_view(), name='tour_list'),
    path('home/', TourCreate.as_view(), name='tour_create'),
    path('<int:pk>/', TourDetail.as_view(), name='tour_detail'),
    path('<int:pk>/edit/', TourUpdate.as_view(), name='tour_update'),
    path('<int:pk>/delete/', TourDelete.as_view(), name='tour_delete'),
    
]