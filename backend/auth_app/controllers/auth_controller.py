from rest_framework.decorators import api_view
from rest_framework.response import Response
from auth_app.services.auth_service import AuthService

@api_view(['POST'])
def login(request):
    correo = request.data.get('correo')
    password = request.data.get('password')

    if not correo or not password:
        return Response(
            {"success": False, "message": "Datos incompletos"},
            status=400
        )

    result = AuthService.authenticate(correo, password)

    return Response(
        result,
        status=200 if result["success"] else 401
    )