from user import User


class AdminUser(User):

    def __init__(self, username, email, age, password, role):

        super().__init__(username, email, age, password)

        self.role = role

    def delete_comment(self, post, comment):

        if comment in post.comments:
            post.comments.remove(comment)
            print("Comment deleted")

    def ban_user(self, user):

        print(f"{user.username} has been banned")

    def dashboard(self):

        return "Admin Dashboard"