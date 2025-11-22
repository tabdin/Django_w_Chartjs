from django.shortcuts import render
import random
from django.http import HttpResponse, JsonResponse
from .models import PITAirportTrainFact
from django.shortcuts import get_object_or_404

# Create your views here.
from django.http import HttpResponse, JsonResponse
from .models import PITAirportTrainFact
import json

def hello(request):
   return HttpResponse("Hello World from PIT Airport Train App!!!")

def facts_json(request):
   data = list(PITAirportTrainFact.objects.values())
   return JsonResponse(data, safe=False)

def random_fact_page(request):
   facts = PITAirportTrainFact.objects.all()
   if not facts.exists():
       return HttpResponse("No fun facts yet!", status=404)

   fact = random.choice(facts)
   return render(request, "random_fact_page.html", {"fact": fact})

def random_fact_json(request):
   facts = PITAirportTrainFact.objects.all()
   if not facts.exists():
       return JsonResponse({"error": "No fun facts found"}, status=404)
  
   fact = random.choice(facts)
   return JsonResponse({
       "id": fact.id,
       "fun_fact": fact.funFact,
       "date_added": fact.dateAdded,
   })

def facts_chart(request):
   facts = PITAirportTrainFact.objects.order_by("dateAdded")

   # Unique dates
   unique_dates = []
   for f in facts:
      if f.dateAdded not in unique_dates:
         unique_dates.append(f.dateAdded)

   labels = []
   data = []

   for d in unique_dates:
      labels.append(str(d))
      count = 0
      
      for f in facts:
         if (f.dateAdded == d):
               count = count + 1
      data.append(count)

   return render(request, "facts_chart.html", {
      "labels": json.dumps(labels),
      "data": json.dumps(data),
   })