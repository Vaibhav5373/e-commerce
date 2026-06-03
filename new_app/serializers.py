from rest_framework import serializers
from .models import Product, CustomUser, Cart, Wishlist, Order, OrderItem


#-------------ProductSerializer-----------#
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','name','price','description']
        

#----------UserSerializer-----------#
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id','username', 'name','gmail','phonenumber']


#----------CartSerializer-----------#
class CartSerializer(serializers.ModelSerializer):
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = Cart
        fields = ['id', 'user', 'product', 'quantity', 'total_price']


#----------WishlistSerializer-----------#
class WishlistSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wishlist
        fields = ['id', 'user', 'product']


#----------OrderItemSerializer-----------#
class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'price']


#----------OrderSerializer-----------#
class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'user', 'total_amount', 'payment_method',
                  'shipping_address', 'phone_number', 'status',
                  'tracking_id', 'tracking_details', 'order_date', 'order_items']

