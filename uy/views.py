from django.shortcuts import render,redirect
from .models import Uylar
from django.views import View
# Create your views here.


class Boshsahifa(View):
    def get(self,request):
        return render(request,'boshsahifa.html')

class ListView(View):
    def get(self,request):
        uylar=Uylar.objects.all()
        return render(request,'index.html',{'uylar':uylar})

class DetailView(View):
    def get(self,request,id):
        uy=Uylar.objects.get(id=id)
        return render(request,'detail.html',{'uy':uy})

class CreateView(View):
    def get(self,request):
        return render(request,'create.html')

    def post(self,request):
        elonnomi=request.POST['elonnomi']
        narxi=request.POST['narxi']
        manzil=request.POST['manzil']
        xonalar_soni=request.POST['xonalar_soni']
        maydoni=request.POST['maydoni']
        qavat=request.POST['qavat']
        umumiyqavat=request.POST['umumiyqavat']
        holati=request.POST['holati']
        savdo_turi=request.POST['savdo_turi']
        discription=request.POST['discription']
        rasmi=request.FILES.get('rasmi')
        telefon=request.POST['telefon']
        uy=Uylar.objects.create(
            elonnomi=elonnomi,
            narxi=narxi,
            manzil=manzil,
            xonalar_soni=xonalar_soni,
            maydoni=maydoni,
            qavat=qavat,
            umumiyqavat=umumiyqavat,
            holati=holati,
            savdo_turi=savdo_turi,
            discription=discription,
            rasmi=rasmi,
            telefon=telefon,
        )
        uy.save()
        return redirect('index')

class DeleteView(View):
    def get(self,request,id):
        uy=Uylar.objects.get(id=id)
        uy.delete()
        return redirect('index')

class UpdateView(View):
    def get(self,request,id):
        uy=Uylar.objects.get(id=id)
        return render(request,'update.html',{'uy':uy})

    def post(self,request,id):
        uy=Uylar.objects.get(id=id)
        uy.elonnomi=request.POST['elonnomi']
        uy.narxi=request.POST['narxi']
        uy.manzil=request.POST['manzil']
        uy.xonalar_soni=request.POST['xonalar_soni']
        uy.maydoni=request.POST['maydoni']
        uy.qavat=request.POST['qavat']
        uy.umumiyqavat=request.POST['umumiyqavat']
        uy.holati=request.POST['holati']
        uy.savdo_turi=request.POST['savdo_turi']
        uy.discription=request.POST['discription']
        uy.rasmi=request.FILES.get('rasmi')
        uy.telefon=request.POST['telefon']
        uy.save()
        return redirect('index')
