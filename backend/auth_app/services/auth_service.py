import hashlib
from auth_app.repositories.user_repository import UserRepository

class AuthService:

    @staticmethod
    def hash_password(password):
        return hashlib.sha512(password.encode()).hexdigest()

    @staticmethod
    def authenticate(correo, password):
        user = UserRepository.find_by_correo(correo)

        if not user:
            return {
                "success": False,
                "message": "Usuario no encontrado"
            }

        hashed_input = AuthService.hash_password(password)

        if hashed_input != user.password_hash:
            return {
                "success": False,
                "message": "Contraseña incorrecta"
            }

        return {
            "success": True,
            "secret_phrase": user.secret_phrase
        }