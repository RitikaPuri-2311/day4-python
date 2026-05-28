# main.py

from user import User
from admin import AdminUser
from post import Post
from comment import Comment
from collection import PlaylistManager
from payment import GooglepayPayment
from config import AppConfig


u1 = User(
    "Ritika",
    "ritika@gmail.com",
    22,
    "password123"
)

admin = AdminUser(
    "Admin",
    "admin@gmail.com",
    30,
    "adminpass123",
    "Moderator"
)

post1 = Post(
    "Python OOP",
    "Learning OOP in Python",
    u1.username
)

comment1 = Comment(
    "Rishi",
    "Great post!"
)

post1.add_comment(comment1)
post1.add_like()

u1.create_post(post1)

playlist1 = PlaylistManager()
playlist1.add_item("Song 1")
playlist1.add_item("Song 2")

payment = GooglepayPayment()
payment.pay(500)

config = AppConfig(
    "SocialApp",
    "1.0"
)

print(u1)
print(admin.dashboard())
print(post1.count_likes())
print(len(playlist1))
for song in playlist1:
    print(song)