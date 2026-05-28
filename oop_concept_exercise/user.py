# Create a class called User.

# app/user.py

class User:

    platform = "LinkedIn"
    total_users = 0

    def __init__(self, username, email, age, password):
        self.username = username
        self.email = email
        self.age = age
        self._password = password
        self.posts = []

        User.total_users += 1

    def create_post(self, post):
        self.posts.append(post)

    def display_profile(self):
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")
        print(f"Age: {self.age}")

    @classmethod
    def show_total_users(cls):
        print(f"Total Users: {cls.total_users}")

    @staticmethod
    def validate_email(email):
        return "@" in email

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, value):

        if len(value) < 8:
            raise ValueError("Password must be at least 8 characters")

        self._password = value

    def dashboard(self):
        return "User Dashboard"

    def __str__(self):
        return f"User({self.username})"

    def __repr__(self):
        return f"User(username={self.username}, email={self.email})"

    def __eq__(self, other):
        return self.email == other.email

    def __hash__(self):
        return hash(self.email)