import tkinter as tk
from tkinter import ttk
from datetime import datetime


class TitleBarComponent:
    def __init__(self, parent, title="天气查询应用"):
        self.title = title
        self.frame = tk.Frame(parent, bg="#165DFF", height=60)
        self.frame.pack(fill="x")
        
        self._create_widgets()
    
    def _create_widgets(self):
        title_label = tk.Label(self.frame, text=self.title, font=("Arial", 20, "bold"),
                               bg="#165DFF", fg="white")
        title_label.pack(pady=10)


class InputComponent:
    def __init__(self, parent, on_query_callback, default_city="大连"):
        self.on_query_callback = on_query_callback
        self.default_city = default_city
        
        self.frame = tk.Frame(parent, bg="#f0f0f0")
        self.frame.pack(fill="x", pady=10)
        
        self._create_widgets()
    
    def _create_widgets(self):
        city_label = tk.Label(self.frame, text="请输入城市:", font=("Arial", 12), bg="#f0f0f0")
        city_label.pack(side="left", padx=5)
        
        self.city_entry = ttk.Entry(self.frame, font=("Arial", 12), width=20)
        self.city_entry.pack(side="left", padx=5, fill="x", expand=True)
        self.city_entry.insert(0, self.default_city)
        
        query_button = ttk.Button(self.frame, text="查询天气", command=self._on_query)
        query_button.pack(side="right", padx=5)
    
    def _on_query(self):
        city = self.city_entry.get().strip()
        if self.on_query_callback:
            self.on_query_callback(city)
    
    def get_city(self):
        return self.city_entry.get().strip()


class ResultDisplayComponent:
    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg="white", bd=1, relief="solid")
        self.frame.pack(fill="both", expand=True, pady=10)
        
        self._create_widgets()
    
    def _create_widgets(self):
        scrollbar = ttk.Scrollbar(self.frame)
        scrollbar.pack(side="right", fill="y")
        
        self.result_text = tk.Text(self.frame, wrap="word", font=("Arial", 12),
                                   yscrollcommand=scrollbar.set)
        self.result_text.pack(fill="both", expand=True)
        scrollbar.config(command=self.result_text.yview)
    
    def clear(self):
        self.result_text.delete(1.0, tk.END)
    
    def insert(self, text):
        self.result_text.insert(tk.END, text)
    
    def display_weather(self, weather_info):
        self.clear()
        
        if weather_info.get('error'):
            self.insert(f"查询失败\n错误码: {weather_info['error_code']}\n原因: {weather_info['reason']}")
            return
        
        city = weather_info.get('city', '未知城市')
        self.insert(f"{'=' * 20} {city} 天气信息 {'=' * 20}\n\n")
        
        realtime = weather_info.get('realtime', {})
        weather = realtime.get('weather', realtime.get('info', '未知'))
        self.insert(f"当前天气: {weather}\n")
        self.insert(f"当前温度: {realtime.get('temperature', '未知')}°C\n")
        feelst = realtime.get('feelst', '未知')
        if feelst != '未知':
            self.insert(f"体感温度: {feelst}°C\n")
        self.insert(f"湿度: {realtime.get('humidity', '未知')}%\n")
        self.insert(f"风力: {realtime.get('direct', '未知')} {realtime.get('power', '未知')}\n")
        self.insert(f"空气质量: {realtime.get('aqi', '未知')}\n\n")
        
        future = weather_info.get('future', [])
        if future:
            self.insert("未来预报:\n")
            for forecast in future:
                date = forecast.get('date', '未知日期')
                week = forecast.get('week', '未知')
                weather = forecast.get('weather', '未知')
                temperature = forecast.get('temperature', '未知')
                self.insert(f"{date} ({week}): {weather}, {temperature}\n")
        
        life = weather_info.get('life', {})
        if life:
            self.insert("\n生活指数:\n")
            for category, info in life.items():
                name = info.get('name', '未知')
                desc = info.get('desc', '未知')
                self.insert(f"{name}: {desc}\n")


class StatusBarComponent:
    def __init__(self, parent):
        self.frame = tk.Frame(parent, bg="#e0e0e0", height=30)
        self.frame.pack(fill="x", side="bottom")
        
        self._create_widgets()
        self.update_time()
    
    def _create_widgets(self):
        self.status_label = tk.Label(self.frame, text="准备就绪", font=("Arial", 10),
                                     bg="#e0e0e0", fg="#666666")
        self.status_label.pack(side="left", padx=10, pady=5)
        
        self.time_label = tk.Label(self.frame, text="", font=("Arial", 10),
                                   bg="#e0e0e0", fg="#666666")
        self.time_label.pack(side="right", padx=10, pady=5)
    
    def set_status(self, text):
        self.status_label.config(text=text)
    
    def update_time(self):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.config(text=current_time)
        self.frame.after(1000, self.update_time)
