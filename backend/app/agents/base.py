from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from app.core.mimo_client import MiMoClient


InputT = TypeVar("InputT")
OutputT = TypeVar("OutputT")


class Agent(ABC, Generic[InputT, OutputT]):
    name: str

    def __init__(self, mimo: MiMoClient | None = None) -> None:
        self.mimo = mimo or MiMoClient()

    @abstractmethod
    def run(self, payload: InputT) -> OutputT:
        raise NotImplementedError
