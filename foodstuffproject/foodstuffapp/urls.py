from django.urls import path, include

from .import views


urlpatterns = [
    path('', views.home, name="home"),
    path("product/<int:id>", views.product, name="product"),
    path('allproducts', views.allproducts, name='allproducts'),
    path("cart/<int:id>", views.cart, name="cart"),
    path("carts", views.carts, name="carts"),
    path("addcart/<int:id>", views.addcart, name="addcart"),
    path("removecart/<int:id>", views.removecart, name="removecart"),
    path("deletecart/<int:id>", views.deletecart, name="deletecart"),
    path("purchase", views.purchase, name="purchase"),
    path("cat/<int:id>", views.searchproduct, name="cat"),
    path('createincomingorder', views.createincomingorder, name='createincomingorder'),
    path('allincomingorders', views.allincomingorders, name='allincomingorders'),
    path('alloutgoingorders', views.alloutgoingorders, name='alloutgoingorders'),
]
