from Process import Process
from pandas import DataFrame


class RegulariseNoise(Process):

    __resolution: int
    __drop_ends: bool

    def execute(self, data: DataFrame) -> DataFrame:
        return data
