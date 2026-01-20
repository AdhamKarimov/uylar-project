from django.db import models

# Create your models here.
class Uylar(models.Model):
    holat=[
        ('yangi','yangi qurilgan'),
        ('evro','Yevro remont'),
        ('ortacha','o\'rtacha remont'),
        ('tamirtalab','Tamirtalab')

    ]
    turi=[
        ('sotuv','Sotiladi'),
        ('ijara','ijaraga beriladi')
    ]
    elonnomi= models.CharField(max_length=200)
    narxi=models.DecimalField(max_digits=100,decimal_places=2)
    manzil=models.CharField(max_length=200)
    xonalar_soni=models.IntegerField()
    maydoni=models.FloatField()
    qavat=models.IntegerField()
    umumiyqavat=models.IntegerField()
    holati=models.CharField(choices=holat)
    savdo_turi=models.CharField(choices=turi)
    discription=models.TextField()
    rasmi=models.ImageField(upload_to='rasmi/',null=True,blank=True)
    telefon=models.IntegerField(max_length=20)
    bazagaqoshvaqti=models.DateTimeField(auto_now_add=True)
    yangilanganvaqt=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.elonnomi
