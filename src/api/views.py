from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404
from rest_framework import status, views
from rest_framework.exceptions import MethodNotAllowed
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from pages.models import ProductModel
from .serializers import ProductSerializer


class ProductAPIView(views.APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    # GET: Consultar productos
    def get(self, request, pk=None):
        if pk is not None:
            product = get_object_or_404(ProductModel, pk=pk)
            serializer = ProductSerializer(product)
        else:
            products = ProductModel.objects.all()
            serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)

    # POST: Crear un producto
    def post(self, request, pk=None):
        if pk is not None:
            raise MethodNotAllowed("POST")

        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    # PUT: Actualizar un producto completo
    def put(self, request, pk=None):
        if pk is None:
            raise MethodNotAllowed("PUT")

        product = get_object_or_404(
            ProductModel, pk=pk, user=request.user
        )

        serializer = ProductSerializer(
            product, data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    # PATCH: Actualizar algunos campos
    def patch(self, request, pk=None):
        if pk is None:
            raise MethodNotAllowed("PATCH")

        product = get_object_or_404(
            ProductModel, pk=pk, user=request.user
        )

        serializer = ProductSerializer(
            product, data=request.data, partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    # DELETE: Eliminar un producto
    def delete(self, request, pk=None):
        if pk is None:
            raise MethodNotAllowed("DELETE")

        product = get_object_or_404(
            ProductModel, pk=pk, user=request.user
        )

        try:
            product.delete()
        except ProtectedError:
            return Response(
                {"error": "El producto está asociado a un pedido."},
                status=status.HTTP_409_CONFLICT
            )

        return Response(status=status.HTTP_204_NO_CONTENT)