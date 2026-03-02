from src.core.base_transformer import BaseTransformer


class WeatherGoldTransformer(BaseTransformer):

    def transform(self, data):
        """
        Data is expected to be list of dicts
        returned from aggregation query
        """
        return data  