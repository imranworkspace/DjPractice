from rest_framework.pagination import PageNumberPagination,LimitOffsetPagination

class MyCustomPageNumberPagination(PageNumberPagination):
    page_size=2
    max_page_size=2
    
class MyCustomLimitoffset(LimitOffsetPagination):
    default_limit=1
    limit_query_param='limit'
    offset_query_param='offset'