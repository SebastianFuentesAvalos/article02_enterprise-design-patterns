class UserRepository:
    def __init__(self):
        self._users = {}

    def add(self, user):
        self._users[user.user_id] = user

    def get(self, user_id):
        return self._users.get(user_id)

    def list_all(self):
        return list(self._users.values())