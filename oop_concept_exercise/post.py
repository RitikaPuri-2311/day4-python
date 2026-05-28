
from comment import Comment

class Post:

    def __init__(self, title, content, author):

        self.title = title
        self.content = content
        self.author = author
        self.comments = []
        self.likes = 0

    def add_comment(self, comment):

        if isinstance(comment, Comment):
            self.comments.append(comment)

    def add_like(self):
        self.likes += 1

    def count_likes(self):
        return self.likes

    def __str__(self):
        return f"Post({self.title})"