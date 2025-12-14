from django.db import models

class User(models.Model) :
    first_name = models.CharField(max_length=64)
    last_name  = models.CharField(max_length=64)
    email      = models.CharField(max_length=128)
    phone      = models.CharField(max_length=16)
    birthdate  = models.DateField(null=True)

    def __str__(self):
        return f"{self.first_name}(id={self.id}){self.last_name}"

class Role(models.Model) :
    name = models.CharField(max_length=32)
    create_level = models.IntegerField(default=0)
    read_level   = models.IntegerField(default=0)
    update_level = models.IntegerField(default=0)
    delete_level = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.create_level},{self.read_level},{self.update_level},{self.delete_level})"

class Access(models.Model) :
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    role = models.ForeignKey(Role, on_delete=models.DO_NOTHING)

    login = models.CharField(max_length=32)
    
    salt  = models.CharField(max_length=32)
    dk    = models.CharField(max_length=32)

    token = models.CharField(max_length=64, null=True)
    token_dt = models.DateTimeField(null=True)

    def __str__(self):
        return f"{self.login}"
    
class AccessLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.IntegerField()

    def __str__(self):
        return f"{self.user} — {self.status} — {self.timestamp}"