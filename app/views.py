from django.shortcuts import render
from django.http import HttpResponse

# def silk(request):
#     return HttpResponse('we are not talking about diarymilk silk')

# def silk1(request):
#     return HttpResponse('we are talkinh about diarymilk silk')
def index(request):
    peoples=[
        {'Name':'Mamali','age':21},
        {'Name':'Virat','age':22},
        {'Name':'Anushka','age':23},
        {'Name':'katrina','age':24},
        {'Name':'vicky','age':25}
    ]
    for people in peoples:
        print(people)
    text='lorem ipsum'
    vegetables=['bringle','onion','potato']
    return render(request, 'index.html',context={'peoples':peoples,'text':text,'vegetables':vegetables})

def contact(request):
    return render(request,'contact.html')
def about(request):
    return render(request,'about.html')
# Create your views here.
