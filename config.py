import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_URL = 'http://apis.juhe.cn/simpleWeather/query'
    API_KEY = os.getenv('WEATHER_API_KEY', '')
    
    @staticmethod
    def validate():
        if not Config.API_KEY:
            raise ValueError("API密钥未配置，请在.env文件中设置WEATHER_API_KEY")
