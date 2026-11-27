from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Author, Category, Book
from .serializers import AuthorSerializer, CategorySerializer, BookSerializer

class BookListAPIView(APIView):

    def get(self, request):
        books = Book.objects.all()

        

        serializer = BookSerializer(books,many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = BookSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,
                            status=status.HTTP_201_CREATED)

        return Response(serializer.errors,
                        status=status.HTTP_400_BAD_REQUEST)
    

    def put(self,request, pk):

        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(book, data=self.request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)
        
        return Response(serializer.errors)


    def delete(self, request, pk):

        book = Book.objects.get(pk=pk)
        book.delete()

        return Response({"message": "Book deleted successfully"})
        

class BookDetailAPIView(APIView):

    def get(self, request, pk):

        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(book)

        return Response(serializer.data)

    def put(self,request, pk):

        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(book, data=self.request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)
        
        return Response(serializer.errors)

    def patch(self, request, pk):

        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(book, data=self.request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)
        
        return Response(serializer.errors)