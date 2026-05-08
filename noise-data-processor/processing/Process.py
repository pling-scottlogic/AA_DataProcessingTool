from abc import ABC, abstractmethod
from pandas import DataFrame


class Process(ABC):

    @abstractmethod
    def execute(self, data: DataFrame) -> DataFrame:
        pass
