from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

from domain.values.messages import Text, Title
from .base import BaseEntity


@dataclass
class Message(BaseEntity):
    text: Text


@dataclass(BaseEntity)
class Chat:
    title = Title
    messages: set[Message] = field(
        default_factory=set,
        kw_only=True,
    )
