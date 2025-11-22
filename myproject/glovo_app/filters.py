from django_filters import filterset
from .models import Store, Product

class StoreFilter(filterset.FilterSet):
    class Meta:
        model = Store
        fields = {
            'category': ['exact'],
        }


class ProductFilter(filterset.FilterSet):
    class Meta:
        model = Product
        fields = {
            'price': ['gt', 'lt']
        }