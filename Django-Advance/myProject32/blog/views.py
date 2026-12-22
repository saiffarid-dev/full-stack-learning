from django.core.mail import EmailMultiAlternatives
from django.http import HttpResponse
from django.template.loader import render_to_string

# def send_bulk_email(request):
#     messages1 = ('Welcome User 1', 'Hello User 1, welcome to our platform.','saif.farid09@gmail.com', ['saif.faridi20@gmail.com'])
#     messages2 = ('Welcome User 2', 'Hello User 2, welcome to our platform.','saif.farid09@gmail.com', ['saif.faridi20@gmail.com'])
#     messages3 = ('Welcome User 3', 'Hello User 3, welcome to our platform.','saif.farid09@gmail.com', ['saif.faridi20@gmail.com'])
    
#     send_mass_mail((messages1, messages2, messages3), fail_silently=False)
    
#     return HttpResponse("Bulk emails send successfully!")

def send_bulk_email(request):
    subject = "Welcome to Our Platform"
    from_email = "saif.farid09@gmail.com"
    recipient_list = ["saif.faridi20@gmail.com", "saif.faridi022@gmail.com"]

    html_content = render_to_string('welcome_email.html', {'username': 'Saif'})

    
    msg = EmailMultiAlternatives(subject, "Welcome to my Platform", from_email, recipient_list)
    msg.attach_alternative(html_content, "text/html")
    msg.send()
    
    return HttpResponse("Bulk emails sent successfully!")
