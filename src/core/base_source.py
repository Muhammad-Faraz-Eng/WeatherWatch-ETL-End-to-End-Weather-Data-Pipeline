from abc import ABC, abstractmethod
from typing import Any


class BaseSource(ABC):
    def __init__(self, config: dict, logger):
        self.config = config
        self.logger = logger

    @abstractmethod
    def extract(self) -> Any:
        pass
