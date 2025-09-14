from domain import User

class UserService:
    def __init__(self, repository):
        self.repository = repository

    def register_user(self, user_id, name, email):
        if self.repository.get(user_id):
            raise Exception("User already exists!")
        user = User(user_id, name, email)
        self.repository.add(user)
        return user

    def get_user(self, user_id):
        return self.repository.get(user_id)

    def list_users(self):
        return self.repository.list_all()