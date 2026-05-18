# backend/app/utils/decorators.py
from functools import wraps
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import jsonify
from app.models.user import User

def jwt_required_with_user(fn):
    """Decorator che verifica JWT e carica l'utente"""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'Utente non trovato'}), 404
        if user.is_banned:
            return jsonify({'error': 'Account bannato'}), 403
        return fn(user, *args, **kwargs)
    return wrapper

def role_required(*roles):
    """Decorator per verificare i ruoli"""
    def decorator(fn):
        @wraps(fn)
        @jwt_required_with_user
        def wrapper(user, *args, **kwargs):
            if user.role not in roles:
                return jsonify({'error': 'Permessi insufficienti'}), 403
            return fn(user, *args, **kwargs)
        return wrapper
    return decorator

def organizer_required(fn):
    """Decorator specifico per organizzatori"""
    return role_required('organizer', 'admin')(fn)

def admin_required(fn):
    """Decorator specifico per admin"""
    return role_required('admin')(fn)