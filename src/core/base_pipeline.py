from abc import ABC, abstractmethod


class BasePipeline(ABC):
    @abstractmethod
    def run(self) -> None:
        pass
