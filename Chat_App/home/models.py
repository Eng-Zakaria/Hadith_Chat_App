from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Login(models.Model):

    # post = models.ForeignKey(Post, related_name='comments', on_delete=models.CASCADE)
    name = models.CharField(max_length=55)
    email = models.CharField(max_length=55)
    # email=models.EmailField(_(""), max_length=254)
    password = models.CharField(max_length=55)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
    

    class Meta:
        ordering = ['date_added'] 


# class Answer(models.Model):

#     # user = models.ForeignKey(Login, on_delete=models.CASCADE) 
#     question_text = models.CharField(max_length=255,null=True)
#     answer_text = models.TextField()
#     # username=models.ForeignKey(Login,on_delete=models.CASCADE)
#     user_email = models.ForeignKey(Login, on_delete=models.CASCADE) 


#     def __str__(self):
#         return self.question_text





class Answer(models.Model):
    login = models.ForeignKey(Login,related_name='question' ,on_delete=models.CASCADE , null=False,default=1)
    question_text = models.CharField(max_length=255,null=True)
    answer_text = models.CharField(max_length=255)


    def __str__(self):
        return f"Answer by {self.login.name}"  # Use login.name instead of user.username

    class Meta:
        ordering = ['question_text']
    #

    # def __str__(self):
    #     return f"Answer by {self.user.username}"
