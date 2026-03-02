from abc import ABC, abstractmethod
from typing import Any


class BaseSink(ABC):
    def __init__(self, config: dict, logger, db):
        self.config = config
        self.logger = logger
        self.db = db

    @abstractmethod
    def sink(self, data: Any) -> None:
        pass
