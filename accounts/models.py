from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils.translation import gettext_lazy as _
from .validators import UsernameValidator
from django.utils import timezone
from django.contrib.auth.models import UserManager

class UserProfile(AbstractBaseUser, PermissionsMixin):
    username_validator = UsernameValidator()
    username = models.CharField(
        _("username"),
        max_length=50,
        unique=True,
        help_text = _(
            "Required: 4-50 characters. Only letters, digits,underscore and dot allowed"
        ),
        validators=[username_validator],
        error_messages=  {
            "unique" : _("User already exists")
        },
    )
    first_name = models.CharField(_("first name"),
                                  max_length=150,
                                  
                                  )
    last_name = models.CharField(_("Last name"),
                                 max_length=150)
    email = models.CharField(_("email"), max_length=150)
    is_staff = models.BooleanField(
        _("staff status"),
        default=False,
        help_text = _("Tells if a user is the member of our staff")
    )
    is_active = models.BooleanField(
        _("active"),
        default=True,
        help_text = _("Tells if the user is an active user")
    )
    date_joined = models.DateTimeField(_("date joined"), default=timezone.now)
    objects = UserManager()
    EMAIL_FIELD = "email"
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ["password", "email"]
    isFirstTime = models.BooleanField(default=True)
    def clean(self):
        super().clean()
        self.email = self.__class__.objects.normalize_email(self.email)
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    class Meta:
        swappable ='AUTH_USER_MODEL'
        verbose_name = _("User")
        verbose_name_plural = _("users")
        
