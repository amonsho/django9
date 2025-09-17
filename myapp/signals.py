from django.db.models.signals import pre_save,pre_delete,post_delete
from django.dispatch import receiver
from .models import User

@receiver(pre_save, sender=User)
def capitalize_article_title(sender, instance, **kwargs):
    instance.username = instance.username.capitalize()




# from django.core.mail import send_mail
# from .models import User

# @receiver(post_save, sender=User)
# def send_welcome_email(sender, instance, created, **kwargs):
#     if created:
#         send_mail(
#             'Welcome!',
#             f'Hello, {instance.username}! Welcome to our site.',
#             'admin@mysite.com',
#             [instance.email],
#             fail_silently=False,
#         )




from .models import User

@receiver(pre_delete, sender=User)
def backup_user_data(sender, instance, **kwargs):
    with open('backup_users.txt', 'a') as f:
        f.write(f"Backup: {instance.username}, {instance.email}\n")

from .models import Profil

@receiver(pre_delete, sender=Profil)
def backup_profil_data(sender, instance, **kwargs):
    with open('backup_profil.txt', 'a') as f:
        f.write(f"Backup: {instance.user}, {instance.bio}\n")


from .models import Profil
import os

@receiver(post_delete, sender=Profil)
def delete_profile_picture(sender, instance, **kwargs):
    if instance.photo and os.path.isfile(instance.photo.path):
        os.remove(instance.photo.path)


from django.core.signals import request_started, request_finished
import time

@receiver(request_started)
def log_request_start(sender, **kwargs):
    print(f"Request started at {time.ctime()}.")

@receiver(request_finished)
def log_request_finish(sender, **kwargs):
    print(f"Request finished at {time.ctime()}.")