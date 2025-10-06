from django.urls import path
from .views import (
HomeListView, ItemDetailView, ItemCreateView,
ItemUpdateView, ItemDeleteView, signup_view
)


urlpatterns = [
path('', HomeListView.as_view(), name='home'),
path('item/<int:pk>/', ItemDetailView.as_view(), name='item_detail'),
path('item/create/', ItemCreateView.as_view(), name='item_create'),
path('item/<int:pk>/edit/', ItemUpdateView.as_view(), name='item_edit'),
path('item/<int:pk>/delete/', ItemDeleteView.as_view(), name='item_delete'),
path('accounts/signup/', signup_view, name='signup'),
]