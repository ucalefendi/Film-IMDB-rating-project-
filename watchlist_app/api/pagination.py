from rest_framework.pagination import PageNumberPagination,LimitOffsetPagination,CursorPagination
from rest_framework import serializers


class WatchListPagination(PageNumberPagination):
    page_size = 5
    page_query_param = 'page'
    page_size_query_param = 'page_size'
    max_page_size = 10




class WatchListLimitOffsetPagination(LimitOffsetPagination):   
    default_limit = 2
    max_limit = 8
    limit_query_param = 'limit'
    offset_query_param = 'offset'



class WatchListCursorPagination(CursorPagination):
    page_size = 5
    ordering = '-created'
    cursor_query_param = 'record'



    
        
    

    