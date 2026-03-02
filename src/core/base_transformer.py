from abc import ABC, abstractmethod
from typing import Any


class BaseTransformer(ABC):
    def __init__(self, config: dict, logger):
        self.config = config
        self.logger = logger

    @abstractmethod
    def transform(self, data: Any) -> Any:
        pass
