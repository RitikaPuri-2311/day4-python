from dataclasses import dataclass

@dataclass(frozen=True)
class Comment:
    author: str
    message: str

    def __post_init__(self):

        if len(self.message.strip()) == 0:
            raise ValueError("Comment cannot be empty")