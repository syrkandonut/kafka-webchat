from dataclasses import dataclass

from domain.exceptions.base import ApplicationException


@dataclass(eq=False)
class TitleTooLongException(ApplicationException):
    title: str

    @property
    def message(self):
        return f'Title message too long "{self.title[:255]}"...'


@dataclass(eq=False)
class EmptyTextException(ApplicationException):
    @property
    def message(self):
        return f'Text cannot be empty'
