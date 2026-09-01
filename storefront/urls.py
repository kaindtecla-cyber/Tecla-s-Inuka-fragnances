from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("perfumes/", views.category, {"slug": "perfumes"}, name="category-perfumes"),
    path("body-bath/", views.category, {"slug": "body-bath"}, name="category-body-bath"),
    path("hair-care/", views.category, {"slug": "hair-care"}, name="category-hair-care"),
    path("cosmetics/", views.category, {"slug": "cosmetics"}, name="category-cosmetics"),
]
