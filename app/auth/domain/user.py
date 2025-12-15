from datetime import datetime


class User:
    """Доменна модель користувача"""

    def __init__(self, user_id=None, full_name=None, email=None,
                 phone=None, created_at=None, roles=None):
        self.user_id = user_id
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.created_at = created_at or datetime.now()
        self.roles = roles or []

    def to_dict(self):
        """Перетворення об'єкта в словник (DTO)"""
        return {
            'user_id': self.user_id,
            'full_name': self.full_name,
            'email': self.email,
            'phone': self.phone,
            'created_at': self.created_at.isoformat() if isinstance(self.created_at, datetime) else self.created_at,
            'roles': self.roles
        }

    @staticmethod
    def from_dict(data):
        """Створення об'єкта з словника"""
        return User(
            user_id=data.get('user_id'),
            full_name=data.get('full_name'),
            email=data.get('email'),
            phone=data.get('phone'),
            created_at=data.get('created_at'),
            roles=data.get('roles', [])
        )

    def __repr__(self):
        return f"<User {self.user_id}: {self.full_name} ({self.email})>"