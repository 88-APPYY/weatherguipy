import tkinter as tk
from tkinter import messagebox
from ui_components import (
    TitleBarComponent,
    InputComponent,
    ResultDisplayComponent,
    StatusBarComponent
)
from api_service import WeatherService


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("天气查询应用")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        self.root.configure(bg="#f0f0f0")
        
        self.weather_service = WeatherService()
        
        self._setup_ui()
    
    def _setup_ui(self):
        self.title_bar = TitleBarComponent(self.root)
        
        content_frame = tk.Frame(self.root, bg="#f0f0f0")
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        self.input_component = InputComponent(
            content_frame,
            on_query_callback=self.query_weather,
            default_city="大连"
        )
        
        self.result_display = ResultDisplayComponent(content_frame)
        
        self.status_bar = StatusBarComponent(self.root)
    
    def query_weather(self, city):
        if not city:
            messagebox.showerror("错误", "请输入城市名称")
            return
        
        self.result_display.clear()
        
        self.status_bar.set_status(f"正在查询 {city} 的天气...")
        self.root.update()
        
        try:
            response_data = self.weather_service.query_weather(city)
            weather_info = self.weather_service.parse_weather_data(response_data, city)
            self.result_display.display_weather(weather_info)
            
        except ValueError as e:
            self.result_display.insert(f"配置错误: {str(e)}")
            messagebox.showerror("配置错误", str(e))
            
        except Exception as e:
            self.result_display.insert(f"发生错误: {str(e)}")
            messagebox.showerror("错误", f"发生错误: {str(e)}")
            
        finally:
            self.status_bar.set_status("查询完成")


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
