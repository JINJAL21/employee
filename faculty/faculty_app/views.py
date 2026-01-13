from django.shortcuts import render,redirect

# Create your views here.

from django.views.generic import View
from faculty_app.models import WorkLogModel
from faculty_app.forms import WorkLogForm


# create

class CreateWorkView(View):

    def get(self,request):

        form = WorkLogForm()

        return render(request,"create.html",{"form":form})

    def post(self,request):

        form = WorkLogForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("read")

        return render(request,"create.html",{"form":form})


# read

class ReadWorkView(View):

    def get(self,request):

        data = WorkLogModel.objects.all()

        return render(request,"read.html",{"data":data})

# update

class UpdateWorkView(View):

    def get(self,request,**kwargs):

        update_id = kwargs.get("pk")

        data = WorkLogModel.objects.get(id=update_id)

        form = WorkLogForm(instance=data)

        return render(request,"update.html",{"form":form})

    def post(self,request,**kwargs):

        update_id = kwargs.get("pk")

        data = WorkLogModel.objects.get(id=update_id)

        form = WorkLogForm(request.POST ,instance=data)

        if form.is_valid():

            form.save()

            return render(request,"update.html",{"form":form})


# delete

class DeleteWorkView(View):

    def get(self,request,**kwargs):

        update_id = kwargs.get("pk")

        data = WorkLogModel.objects.get(id=update_id)

        data.delete()

        return render(request,"create.html")

        
# retreive

class RetreiveWorkView(View):

    def get(self,request,**kwargs):

        update_id = kwargs.get("pk")

        data = WorkLogModel.objects.get(id=update_id)

        return render(request,"retreive.html",{"data":data})



