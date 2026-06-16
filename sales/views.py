from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Product,Sale
from . serializers import (ProductSerializer,SaleSerializer)

from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
# Create your views here.
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]


class SaleViewSet(ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated]

class DashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        total_sales = Sale.objects.count()
        total_amount = (Sale.objects.aggregate(Sum('amount'))['amount__sum'] or 0)
        cash_sales = (Sale.objects.filter(payment_method = 'cash').aggregate(Sum('amount'))['amount__sum'] or 0)
        gpay_sales = (Sale.objects.filter(payment_method = 'gpay').aggregate(Sum('amount'))['amount__sum'] or 0)
        card_sales = (Sale.objects.filter(payment_method = 'card').aggregate(Sum('amount'))['amount__sum'] or 0)


        return Response({"total_sales": total_sales,"total_amount": total_amount,"cash_sales": cash_sales,"gpay_sales": gpay_sales,"card_sales": card_sales})
    