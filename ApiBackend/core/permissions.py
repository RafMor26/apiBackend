from rest_framework.permissions import BasePermission, SAFE_METHODS

class EsAdmin(BasePermission):
    def has_permission(self, request, view):
        return hasattr(request.user, 'perfil') and request.user.perfil.rol == "admin"


class EsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        # Métodos seguros = GET, HEAD, OPTIONS
        if request.method in SAFE_METHODS:
            return True
        
        # Solo admin puede crear/editar/eliminar
        return hasattr(request.user, 'perfil') and request.user.perfil.rol == "admin"
