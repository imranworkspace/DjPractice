from django.shortcuts import render
from django.http import HttpResponse

'''FUNCTION BASED VIEWS'''
# simple middleware 
'''def my_middlewareview(get_response):
    print('one time initilizatio')
    def myview(request):
        print('before view called wait for 5 sec')
        response = get_response(request)
        print('after view called')
        return response
    return myview'''

# call middleware not going to view - then we can render another page like side underconstruction
'''def my_middlewareview(get_response):
    print('one time initilizatio')
    def myview(request):
        print('before view called')
        response = render(request,'site_under_contstruction.html') # return html page 
        print('after view called')
        return response
    return myview
'''


'''CLASS BASED VIEWS'''
# simple middleware 
'''class MyClassBasedMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
        print('one time initilization')
    
    def __call__(self, request):
        print('before view called')
        respone = self.get_response(request)
        print('after view called')
        return respone'''
    
# call middleware not going to view - then we can render another page like side underconstruction
'''class MyClassBasedMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
        print('one time initilization')
    
    def __call__(self, request):
        print('before view called')
        respone = render(request,'site_under_contstruction.html') # return html page 
        print('after view called')
        return respone'''
        
# exption middleware occured anywhere in django app
'''class MyExceptionMiddleware:
    def __init__(self,get_response):
        self.get_response = get_response
        print('exception view called')
    
    def __call__(self, request):
        response = self.get_response(request)
        return response
    
    def process_exception(self,request,exception):
        print('Exception occured')
        msg = exception
        class_name = exception.__class__.__name__
        print(class_name)
        print(msg)
        return HttpResponse(msg)
'''

# exption middleware occured anywhere in django app
from django.template.response import TemplateResponse

class MyTemplateMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        print("Middleware: Request is being processed")
        response = self.get_response(request)
        return response
    
    def process_template_response(self, request, response):
        print("Middleware: Processing template response")
        if isinstance(response, TemplateResponse):
            response.context_data['name'] = 'zunaisha'
        print('response - ',response)
        return response
