from auth_app.domain.models import Ingesoft1User

class UserRepository:

    @staticmethod
    def find_by_correo(correo):
        try:
            return Ingesoft1User.objects.get(correo=correo)
        except Ingesoft1User.DoesNotExist:
            return None