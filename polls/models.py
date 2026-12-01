import datetime
import random
from django.db import models
from django.utils import timezone
from django.conf import settings
from django.contrib.auth.hashers import make_password, identify_hasher, check_password
import secrets


def is_already_hashed(value: str):
    if not value:
        return False
    try:
        identify_hasher(value)
        return True
    except ValueError:
        return False

class Question(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')

    # ------------------------------------ Cryptographic Failure FLAW

    secret_token = models.CharField(max_length=255, blank= True, null=True, verbose_name="Secret token")
    
    def save(self, *args, **kwargs):
        if not self.secret_token:  # Cryptographic Failure FLAW
            self.secret_token = "".join(  # Cryptographic Failure FLAW
               random.choices("abcdefghijklmopqrstuvxyz0123456789", k=8))  # Cryptographic Failure FLAW

        # if not self.secret_token:    # Cryptographic Failure FIX
            # raw_token = secrets.token_urlsafe(24)    # Cryptographic Failure FIX
            # self.secret_token = make_password(raw_token)    # Cryptographic Failure FIX
        # elif not is_already_hashed(self.secret_token):     # Cryptographic Failure FIX
            # self.secret_token = make_password(self.secret_token)    # Cryptographic Failure FIX
        super().save(*args, **kwargs)

    def check_secret_token(self, raw_token: str):
        if not self.secret_token or not raw_token:
            return False

        return raw_token == self.secret_token # Cryptographic Failure FLAW

        # if not is_already_hashed(self.secret_token):    # Cryptographic Failure FIX
            # return False    # Cryptographic Failure FIX
        # return check_password(raw_token, self.secret_token) # Cryptographic Failure FIX

    # ------------------------------------ # Cryptographic Failure
    
    def __str__(self):
        return self.question_text

    def was_published_recently(self):
        now = timezone.now()
        return now - datetime.timedelta(days=1) <= self.pub_date <= now
    was_published_recently.admin_order_field = 'pub_date'
    was_published_recently.boolean = True
    was_published_recently.short_description = 'Published recently?'

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
