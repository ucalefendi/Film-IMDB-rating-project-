from django.urls import path,include
# from watchlist_app.api.views import movie_list,movie_detail 
from watchlist_app.api.views import (MovieDetailAV,WatchListAV, StreamPlatformAV,StreamPlatformDetailAV,ReviewList,ReviewDetail,ReviewCreate,StreamPlatformVS,UserReview,WatchListGV)
from rest_framework.routers import DefaultRouter



router = DefaultRouter()
router.register('stream',StreamPlatformVS,basename='streamplatform')


urlpatterns = [
    path('list/', WatchListAV.as_view(), name='movie-list'),  # URL for movie list view
    #path for django filters
    path('new-list/', WatchListGV.as_view(), name='new-movielist'),
    path('<int:pk>/',MovieDetailAV.as_view(), name='movie-detail'),  # URL for movie list view
    path('stream/',StreamPlatformAV.as_view(), name='stream'),  # URL for stream platform view
    path('stream/<int:pk>/',StreamPlatformDetailAV.as_view(), name='stream-detail'),  # URL for stream platform view
    #paths with viewsets
    # path('',include(router.urls)),

    # path('review/',ReviewList.as_view(),name='review-list'),  # URL for review list view
    # path('review/<int:pk>/',ReviewDetail.as_view(),name='review-detail'),  # URL for review detail view

    path('<int:pk>/review-create',ReviewCreate.as_view(),name='review-create'), 
    path('<int:pk>/reviews',ReviewList.as_view(),name='review-list'),  # URL for stream platform view
    path("review/<int:pk>/",ReviewDetail.as_view(),name="review-detail"),  # URL for review list view
    path("reviews/<str:username>/",UserReview.as_view(),name="user-review-detail"),  # URL for review detail view
    #path for params
    path("reviews/",UserReview.as_view(),name="user-review-detail")

    
]
