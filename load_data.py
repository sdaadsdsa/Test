import os
import django
from payments.models import Client, Payment
from datetime import datetime
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'test_task.settings')
django.setup()

c1 = Client.objects.create(first_name='Ivan', last_name='Ivanov', country='Russia')
c2 = Client.objects.create(first_name='Alexey', last_name='Smirnov', country='Russia')
c3 = Client.objects.create(first_name='Sergey', last_name='Sidorov', country='USA')
c4 = Client.objects.create(first_name='Dmitry', last_name='Petrov', country='USA')
c5 = Client.objects.create(first_name='Oleg', last_name='Kolovin', country='Germany')

Payment.objects.create(payer=c5, amount=100.00, percent=13, pay_date=datetime(2018,8,11,10,37,50))
Payment.objects.create(payer=c2, amount=130.53, percent=18, pay_date=datetime(2018,8,15,15,32,43))
Payment.objects.create(payer=c4, amount=55.11, percent=13, pay_date=datetime(2018,9,1,9,30,35))
Payment.objects.create(payer=c1, amount=67.27, percent=13, pay_date=datetime(2018,9,4,19,25,11))
Payment.objects.create(payer=c3, amount=143.74, percent=22, pay_date=datetime(2018,9,11,11,32,59))

print("В БД добавленно")