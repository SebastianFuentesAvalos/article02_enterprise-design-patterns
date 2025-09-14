from repository import UserRepository
from service import UserService

if __name__ == "__main__":
    repo = UserRepository()
    service = UserService(repo)

    service.register_user(1, "Alice", "alice@example.com")
    service.register_user(2, "Bob", "bob@example.com")

    print("All users:")
    for user in service.list_users():
        print(user)