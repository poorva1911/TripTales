from django.db import models


# Create your models here.
class LoginVO(models.Model):
    username_id = models.AutoField(
        db_column="username_id", primary_key=True, null=False
    )
    username = models.CharField(max_length=255, db_column="username", null=False,unique=True)
    password = models.CharField(max_length=255, db_column="password", null=False)

    def __str__(self):
        return "{} {}".format(self.username, self.password)

    def __as_dict__(self):
        return {
            "username_id": self.username_id,
            "username": self.username,
            "password": self.password,
        }
    class Meta:
        db_table = "login_table"

class SigninVO(models.Model):
    username_id = models.AutoField(
        db_column="username_id", primary_key=True, null=False
    )
    
    username = models.CharField(max_length=255, db_column="username", null=False)
    email=models.EmailField(max_length=255, db_column="email", null=False)
    password = models.CharField(max_length=255, db_column="password", null=False)
    signin_username_id=models.ForeignKey(LoginVO,db_column="signin_username_id",on_delete=models.CASCADE,null=False)
    
    def __str__(self):
        return '{} {} {}'.format(self.username, self.email, self.password)
    
    def __as_dict__(self):
        return {
            "username_id": self.username_id,
            "username": self.username,
            "email": self.email,
            "password": self.password,
            
            }
    class Meta:
        db_table="signin_table"