from django.shortcuts import render
from django.http import JsonResponse
from .models import Payment
import matplotlib.pyplot as plt
import io
import base64


def chart_view(request):
    return render(request, 'chart.html')

def get_line_chart(request):
    payments = Payment.objects.all().order_by('pay_date')

    dates = []
    amounts = []
    for p in payments:
        dates.append(p.pay_date.strftime('%Y-%m-%d %H:%M'))
        amounts.append(float(p.amount))

    plt.plot(dates, amounts, 'o-')
    plt.xticks(rotation=45)
    plt.tight_layout()

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image = base64.b64encode(buffer.read()).decode()
    plt.close()

    return JsonResponse({'image': image})


def get_bar_chart(request):
    payments = Payment.objects.all()

    names = []
    amounts = []
    for p in payments:
        names.append(f"{p.payer.first_name} {p.payer.last_name}")
        amounts.append(float(p.amount))

    plt.bar(names, amounts)
    plt.xticks(rotation=45)
    plt.tight_layout()

    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    image = base64.b64encode(buffer.read()).decode()
    plt.close()

    return JsonResponse({'image': image})