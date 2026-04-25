import requests
from config import Config

class WeatherService:
    def __init__(self):
        self.api_url = Config.API_URL
        self.api_key = Config.API_KEY
    
    def query_weather(self, city):
        Config.validate()
        
        request_params = {
            'key': self.api_key,
            'city': city,
        }
        
        response = requests.get(self.api_url, params=request_params)
        response.raise_for_status()
        
        return response.json()
    
    def parse_weather_data(self, data, city):
        if data.get('error_code') == 0:
            result = data.get('result', {})
            
            weather_info = {
                'city': city,
                'realtime': result.get('realtime', {}),
                'future': result.get('future', []),
                'life': result.get('life', {})
            }
            
            return weather_info
        else:
            return {
                'error': True,
                'error_code': data.get('error_code', '未知'),
                'reason': data.get('reason', '未知原因')
            }
