import os
from dotenv import load_dotenv

_env_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
load_dotenv(dotenv_path=_env_file)

class Config:
    API_URL = 'http://apis.juhe.cn/simpleWeather/query'
    API_KEY = os.getenv('WEATHER_API_KEY', '')
    
    @staticmethod
    def validate():
        if not Config.API_KEY:
            raise ValueError("API密钥未配置，请在.env文件中设置WEATHER_API_KEY")
