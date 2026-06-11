from watchlist_app.models import WhatchList,StreamPlatform,Review
from .serializers import WatchListSerializer,StreamPlatformSerializer ,ReviewSerializer
from rest_framework.throttling import ScopedRateThrottle, UserRateThrottle, AnonRateThrottle,ScopedRateThrottle
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import mixins
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdminORReadOnly,IsReviewUserOrReadOnly
from watchlist_app.api.throttling import ReviewCreateThrottle, ReviewListThrottle
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from watchlist_app.api.pagination import WatchListPagination, WatchListLimitOffsetPagination, WatchListCursorPagination


#for viewsets
from rest_framework import viewsets
from django.shortcuts import get_object_or_404



######## views***************
# @api_view(['GET', 'POST'])
# def movie_list(request):

#     if request.method == "GET":
#         movies = Movie.objects.all()
#         serializer = MovieSerializers(movies,many=True)  # Use many=True for multiple objects
#         return Response(serializer.data)
    
#     if request.method == "POST":
#         serializer = MovieSerializers(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         else:
#             return Response(serializer.errors)


# @api_view(['GET','PUT','DELETE'])
# def movie_detail(request,pk):

#     if request.method == "GET":

#         try:
#             movie = Movie.objects.get(pk=pk)
#         except Movie.DoesNotExist:
#             return Response({"Error":"Movie doesnt exixt"},status=status.HTTP_404_NOT_FOUND)    
#         serializer = MovieSerializers(movie)
#         return Response(serializer.data)
    
#     if request.method == 'PUT':
#         movie = Movie.objects.get(pk=pk)
#         serializer = MovieSerializers(movie,data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         else:
#             return Response(serializer.errors)


#     if request.method == 'DELETE':
#         movie = Movie.objects.get(pk=pk)
#         movie.delete()
#         return Response(status=status.HTTP_404_NOT_FOUND)

##############################################################
#Class based views


# class ReviewDetail(mixins.RetrieveModelMixin,generics.GenericAPIView):
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializer


#     def get(self, request, *args, **kwargs):
#         return  self.retrieve(request, *args, **kwargs)


# class ReviewList(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#     queryset = Review.objects.all()
#     serializer_class = ReviewSerializer

#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)

#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)



###########################################################
#concrete view classes

class UserReview(generics.ListAPIView):

    serializer_class = ReviewSerializer
    
    #for search by username, we can use this method.
    # def get_queryset(self):
        
    #     username = self.kwargs['username']
    #     # username = self.request.user
    #     return Review.objects.filter(review_user__username=username)

    #for search by parameter, we can use this method.
    def get_queryset(self):
        username = self.request.query_params.get('username',None)
        return Review.objects.filter(review_user__username=username)
        
      


class ReviewList(generics.ListAPIView):
    # queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    # permission_classes = [IsAuthenticated]
    throttle_classes = [ReviewListThrottle, ReviewCreateThrottle]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['review_user__username','is_active']

    def get_queryset(self):
        pk = self.kwargs['pk']
        return Review.objects.filter(watchlist=pk)
    
#ustde olan kodun basqa versiyasi
class ReviewCreate(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]
    throttle_classes = [ReviewCreateThrottle, ReviewListThrottle]
    

    def get_queryset(self):
        return Review.objects.all()

    def perform_create(self,serializer):
        pk = self.kwargs.get('pk')
        movie = WhatchList.objects.filter(pk=pk).first()

        review_user = self.request.user
        review_queryset = Review.objects.filter(watchlist=movie,review_user=review_user)

        if review_queryset.exists():
            raise ValidationError("You have already reviewed this movie!")
        
        if movie.number_rating == 0:
            movie.avg_rating = serializer.validated_data['rating']
        else:
            movie.avg_rating = (movie.avg_rating + serializer.validated_data['rating']) / 2 

        movie.number_rating = movie.number_rating + 1 
        movie.save()       

        serializer.save(watchlist=movie,review_user=review_user)



#this class is also for PUT reqest.  
class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer  
    permission_classes = [IsReviewUserOrReadOnly] 
    # throttle_classes = [ReviewCreateThrottle, ReviewListThrottle] 
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'review-detail'
 




#viewsets for stream platform and stream detail
class StreamPlatformVS(viewsets.ModelViewSet):
    queryset = StreamPlatform.objects.all()
    serializer_class = StreamPlatformSerializer
    permission_classes = [IsAdminORReadOnly]
    



# class StreamPlatformVS(viewsets.ViewSet):

#     def list(self,request):
#         queryset = StreamPlatform.objects.all()
#         serializer = StreamPlatformSerializer(queryset,many=True,context={'request': request})
#         return Response(serializer.data)
    
#     def retrieve(self,request,pk=None):
#         queryset = StreamPlatform.objects.all()
#         watchlist = get_object_or_404(queryset,pk=pk)
#         serializer = StreamPlatformSerializer(watchlist,context={'request': request})
#         return Response(serializer.data)
    
#     def  create(self,request):
#         serializer = StreamPlatformSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




class StreamPlatformAV(APIView):

    # permission_classes = [IsAdminORReadOnly] 

    def get(self,request):

        streamplatforms = StreamPlatform.objects.all()
        serializer = StreamPlatformSerializer(streamplatforms,many=True,context={'request': request})

        return Response(serializer.data)
    
    def post(self,request):
        serializer = StreamPlatformSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        



class StreamPlatformDetailAV(APIView):

    # permission_classes = [IsAdminORReadOnly]

    def get(self,request,pk):

        try:
            stream_platform = StreamPlatform.objects.get(pk=pk)
        except StreamPlatform.DoesNotExist:
            return Response({'error message' : "this is not found(does not exixt)"}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = StreamPlatformSerializer(stream_platform,context={'request': request})
        return Response(serializer.data)




    def put(self,request,pk):

        stream_platform = StreamPlatform.objects.get(pk=pk)
        serializer = StreamPlatformSerializer(stream_platform,data=request.data) 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)   
        
    def delete(self,request,pk):
        stream_platform = StreamPlatform.objects.get(pk=pk)
        stream_platform.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)    

    
##################################################
#watchlist and watchlistAV are the same, but watchlist is for filter and watchlistAV is for APIView.
class WatchListGV(generics.ListAPIView):

    queryset = WhatchList.objects.all()
    serializer_class = WatchListSerializer
    #############################################
    #pagination for watchlist
    # pagination_class = WatchListPagination
    # pagination_class = WatchListLimitOffsetPagination
    pagination_class = WatchListCursorPagination
    


    #*********************on below the filter section of code***************************************
    filter_backends = [DjangoFilterBackend]  #this line for filter
    filterset_fields = ['title','platform__name']
    #************************************************************
    filter_backends = [filters.SearchFilter]  #this line for search
    search_fields = ['title','platform__name']
    #************************************************************
    filter_backends = [filters.OrderingFilter]  #this line for ordering
    ordering_fields = ['title','platform__name','avg_rating']  




class WatchListAV(APIView):

    # permission_classes = [IsReviewUserOrReadOnly]
    permission_classes = [IsAdminORReadOnly]

    def get(self,request):
        movies = WhatchList.objects.all()
        serializer = WatchListSerializer(movies,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = WatchListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors)
        

###########################################################3
class MovieDetailAV(APIView):

    permission_classes = [IsAdminORReadOnly]

    def get(self,request,pk):
        try:
            movie = WhatchList.objects.get(pk=pk)
        except WhatchList.DoesNotExist:
            return Response({'error message' : "this is not found(does not exixt)"}, status=status.HTTP_400_BAD_REQUEST)

        serializer = WatchListSerializer(movie) 

        return Response(serializer.data)   
    


    def put(self,request,pk):

        movie = WhatchList.objects.get(pk=pk)
        serializer = WatchListSerializer(movie,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)  
        else:
            return Response(serializer.errors)



    def delete(self,request,pk):
        movie = WhatchList.objects.get(pk=pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)  
    
        

