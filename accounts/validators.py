from django.core import validators
from django.core.exceptions import ValidationError
import re
from django.utils.translation import gettext_lazy as _
class UsernameValidator(validators.RegexValidator):
    regex = r"^[a-zA-z0-9\._]{4,}"
    message = _("Enter a valid username only letters and underscore permitted")
    flags = re.ASCII

# future task
# class AllInOneValidator:
#     def __init__(self) -> None:
#         self.re = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*[!@#$%^&*()_+])(?=.*[0-9])[A-Za-z\d!@#$%^&*()_+]{8,}$'
#     def validate(self, password, user=None):
#         if not re.match(password):
#             raise ValidationError(_("The password should contain atleast 8 charcters including atleast one lowercase, uppercase, symbol and number")),
#             code="password is too weak",
#             params={"min_length": 8}
#     def get_help_text(self):
#         return _(
#             "The password should contain atleast 8 charcters including atleast one lowercase, uppercase, symbol and number"
#         )