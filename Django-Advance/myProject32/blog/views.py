from django.core.mail import send_mass_mail
from django.http import HttpResponse

def send_bulk_email(request):
    messages1 = ('Welcome User 1', 'Hello User 1, welcome to our platform.','saif.farid09@gmail.com', ['saif.faridi20@gmail.com'])
    messages2 = ('Welcome User 2', 'Hello User 2, welcome to our platform.','saif.farid09@gmail.com', ['saif.faridi20@gmail.com'])
    messages3 = ('Welcome User 3', 'Hello User 3, welcome to our platform.','saif.farid09@gmail.com', ['saif.faridi20@gmail.com'])
    
    send_mass_mail((messages1, messages2, messages3), fail_silently=False)
    
    return HttpResponse("Bulk emails send successfully!")