import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import requests
from datetime import datetime
import json
import ctypes
from ctypes import wintypes


def set_dpi_awareness():
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


class WeatherApp:
    def __init__(self, root):
        set_dpi_awareness()
        
        self.root = root
        self.root.title("天气查询应用")
        self.root.geometry("750x650")
        self.root.resizable(True, True)
        self.root.minsize(600, 500)
        self.root.configure(bg="#f0f0f0")
        
        self.current_weather_data = None
        self.current_city = None

        self.api_url = 'http://apis.juhe.cn/simpleWeather/query'
        self.api_key = 'xxxxxxxxxxxxxxxxxxxxxxxxxx'

        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self.root, bg="#165DFF", height=80)
        title_frame.pack(fill="x")

        title_label = tk.Label(title_frame, text="天气查询应用", font=("Microsoft YaHei UI", 24, "bold"),
                               bg="#165DFF", fg="white")
        title_label.pack(pady=20)

        content_frame = tk.Frame(self.root, bg="#f0f0f0")
        content_frame.pack(fill="both", expand=True, padx=30, pady=20)

        input_frame = tk.Frame(content_frame, bg="#f0f0f0")
        input_frame.pack(fill="x", pady=10)
        
        input_frame.grid_columnconfigure(0, weight=0)
        input_frame.grid_columnconfigure(1, weight=1)
        input_frame.grid_columnconfigure(2, weight=0)

        city_label = tk.Label(input_frame, text="请输入城市:", font=("Microsoft YaHei UI", 12), bg="#f0f0f0")
        city_label.grid(row=0, column=0, padx=(0, 10), pady=5, sticky="w")

        self.city_entry = ttk.Entry(input_frame, font=("Microsoft YaHei UI", 12), width=25)
        self.city_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        self.city_entry.insert(0, "大连")

        self.query_button = self.create_styled_button(input_frame, "查询天气", self.query_weather, min_width=100)
        self.query_button.grid(row=0, column=2, padx=(10, 0), pady=5, sticky="e")

        button_frame = tk.Frame(content_frame, bg="#f0f0f0")
        button_frame.pack(fill="x", pady=10)
        
        button_frame.grid_columnconfigure(0, weight=0)
        button_frame.grid_columnconfigure(1, weight=0)
        button_frame.grid_columnconfigure(2, weight=1)

        self.share_text_button = self.create_styled_button(button_frame, "分享文本", self.share_as_text, min_width=90)
        self.share_text_button.grid(row=0, column=0, padx=(0, 10), pady=5, sticky="w")
        self.set_button_state(self.share_text_button, "disabled")

        self.share_json_button = self.create_styled_button(button_frame, "导出JSON", self.export_as_json, min_width=90)
        self.share_json_button.grid(row=0, column=1, padx=(0, 10), pady=5, sticky="w")
        self.set_button_state(self.share_json_button, "disabled")

        result_frame = tk.Frame(content_frame, bg="white", bd=1, relief="solid")
        result_frame.pack(fill="both", expand=True, pady=10)

        scrollbar = ttk.Scrollbar(result_frame)
        scrollbar.pack(side="right", fill="y")

        self.result_text = tk.Text(result_frame, wrap="word", font=("Microsoft YaHei UI", 12),
                                   yscrollcommand=scrollbar.set, bg="white", fg="#333333", 
                                   padx=20, pady=20, state="disabled")
        self.result_text.pack(fill="both", expand=True)
        scrollbar.config(command=self.result_text.yview)
        
        self.setup_text_tags()

        status_frame = tk.Frame(self.root, bg="#e0e0e0", height=40)
        status_frame.pack(fill="x", side="bottom")

        self.status_label = tk.Label(status_frame, text="准备就绪", font=("Microsoft YaHei UI", 10),
                                     bg="#e0e0e0", fg="#666666")
        self.status_label.pack(side="left", padx=15, pady=10)

        self.time_label = tk.Label(status_frame, text="", font=("Microsoft YaHei UI", 10),
                                   bg="#e0e0e0", fg="#666666")
        self.time_label.pack(side="right", padx=15, pady=10)
        self.update_time()

    def setup_text_tags(self):
        self.result_text.tag_configure("title", font=("Microsoft YaHei UI", 18, "bold"), foreground="#165DFF", justify="center")
        self.result_text.tag_configure("subtitle", font=("Microsoft YaHei UI", 14, "bold"), foreground="#333333", spacing3=10)
        self.result_text.tag_configure("section_title", font=("Microsoft YaHei UI", 13, "bold"), foreground="#165DFF", spacing1=15, spacing3=5)
        self.result_text.tag_configure("info_label", font=("Microsoft YaHei UI", 12), foreground="#666666")
        self.result_text.tag_configure("info_value", font=("Microsoft YaHei UI", 12, "bold"), foreground="#333333")
        self.result_text.tag_configure("separator", foreground="#CCCCCC")
        self.result_text.tag_configure("forecast_item", font=("Microsoft YaHei UI", 11), foreground="#555555", lmargin1=20)
        self.result_text.tag_configure("life_item", font=("Microsoft YaHei UI", 11), foreground="#555555", lmargin1=20)
        self.result_text.tag_configure("error_title", font=("Microsoft YaHei UI", 14, "bold"), foreground="#FF4D4F", justify="center")
        self.result_text.tag_configure("error_content", font=("Microsoft YaHei UI", 12), foreground="#FF7875", justify="center")

    def create_styled_button(self, parent, text, command, min_width=80):
        button = tk.Button(
            parent,
            text=text,
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#165DFF",
            fg="white",
            activebackground="#0F4CD0",
            activeforeground="white",
            relief="flat",
            bd=0,
            padx=15,
            pady=8,
            width=min_width,
            cursor="hand2",
            command=command
        )
        
        button._normal_bg = "#165DFF"
        button._hover_bg = "#1550D8"
        button._pressed_bg = "#0D3BA8"
        button._disabled_bg = "#CCCCCC"
        button._normal_fg = "white"
        button._disabled_fg = "#999999"
        
        button.bind("<Enter>", lambda e: self.on_button_enter(button))
        button.bind("<Leave>", lambda e: self.on_button_leave(button))
        button.bind("<ButtonPress-1>", lambda e: self.on_button_press(button))
        button.bind("<ButtonRelease-1>", lambda e: self.on_button_release(button, command))
        
        return button

    def set_button_state(self, button, state):
        if state == "disabled":
            button.config(state="disabled", bg=button._disabled_bg, fg=button._disabled_fg, cursor="arrow")
        else:
            button.config(state="normal", bg=button._normal_bg, fg=button._normal_fg, cursor="hand2")

    def on_button_enter(self, button):
        if button.cget("state") != "disabled":
            button.config(bg=button._hover_bg)

    def on_button_leave(self, button):
        if button.cget("state") != "disabled":
            button.config(bg=button._normal_bg)

    def on_button_press(self, button):
        if button.cget("state") != "disabled":
            button.config(bg=button._pressed_bg, relief="sunken")

    def on_button_release(self, button, command):
        if button.cget("state") != "disabled":
            button.config(bg=button._normal_bg, relief="flat")

    def update_time(self):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)

    def query_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showerror("错误", "请输入城市名称")
            return

        self.result_text.config(state="normal")
        self.result_text.delete(1.0, tk.END)
        self.result_text.config(state="disabled")
        
        self.status_label.config(text=f"正在查询 {city} 的天气...")
        self.root.update()

        try:
            request_params = {
                'key': self.api_key,
                'city': city,
            }

            response = requests.get(self.api_url, params=request_params)

            if response.status_code == 200:
                response_data = response.json()
                self.display_result(response_data, city)
            else:
                self.show_error_message(f"请求失败，状态码: {response.status_code}")
                messagebox.showerror("错误", f"请求失败，状态码: {response.status_code}")

        except Exception as e:
            self.show_error_message(f"发生错误: {str(e)}")
            messagebox.showerror("错误", f"发生错误: {str(e)}")

        finally:
            self.status_label.config(text="查询完成")

    def show_error_message(self, message):
        self.result_text.config(state="normal")
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, "\n\n\n")
        self.result_text.insert(tk.END, "查询失败\n", "error_title")
        self.result_text.insert(tk.END, f"\n{message}\n", "error_content")
        self.result_text.config(state="disabled")

    def insert_separator(self):
        self.result_text.insert(tk.END, "─" * 60 + "\n", "separator")

    def insert_info_line(self, label, value, unit=""):
        self.result_text.insert(tk.END, f"  • {label}: ", "info_label")
        self.result_text.insert(tk.END, f"{value}{unit}\n", "info_value")

    def display_result(self, data, city):
        self.result_text.config(state="normal")
        self.result_text.delete(1.0, tk.END)
        
        if data.get('error_code') == 0:
            self.current_weather_data = data
            self.current_city = city
            self.set_button_state(self.share_text_button, "normal")
            self.set_button_state(self.share_json_button, "normal")
            
            result = data.get('result', {})
            realtime = result.get('realtime', {})

            self.result_text.insert(tk.END, f"{city} 天气信息\n", "title")
            self.result_text.insert(tk.END, f"更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n", "subtitle")
            
            self.insert_separator()
            self.result_text.insert(tk.END, "当前天气\n", "section_title")
            
            weather = realtime.get('weather', '未知')
            self.insert_info_line("天气状况", weather)
            
            temperature = realtime.get('temperature', '未知')
            self.insert_info_line("当前温度", temperature, "°C")
            
            feelst = realtime.get('feelst', '未知')
            self.insert_info_line("体感温度", feelst, "°C")
            
            humidity = realtime.get('humidity', '未知')
            self.insert_info_line("相对湿度", humidity, "%")
            
            direct = realtime.get('direct', '未知')
            power = realtime.get('power', '未知')
            self.insert_info_line("风力风向", f"{direct} {power}")
            
            aqi = realtime.get('aqi', '未知')
            self.insert_info_line("空气质量", aqi)

            future_forecast = result.get('future', [])
            if future_forecast:
                self.result_text.insert(tk.END, "\n")
                self.insert_separator()
                self.result_text.insert(tk.END, "未来预报\n", "section_title")
                
                for forecast in future_forecast:
                    date = forecast.get('date', '未知日期')
                    week = forecast.get('week', '未知')
                    weather = forecast.get('weather', '未知')
                    temperature = forecast.get('temperature', '未知')
                    
                    self.result_text.insert(tk.END, f"  {date} ({week}): ", "info_label")
                    self.result_text.insert(tk.END, f"{weather}, {temperature}\n", "forecast_item")

            life_index = result.get('life', {})
            if life_index:
                self.result_text.insert(tk.END, "\n")
                self.insert_separator()
                self.result_text.insert(tk.END, "生活指数\n", "section_title")
                
                for category, info in life_index.items():
                    name = info.get('name', '未知')
                    desc = info.get('desc', '未知')
                    
                    self.result_text.insert(tk.END, f"  {name}: ", "info_label")
                    self.result_text.insert(tk.END, f"{desc}\n", "life_item")
        else:
            self.current_weather_data = None
            self.current_city = None
            self.set_button_state(self.share_text_button, "disabled")
            self.set_button_state(self.share_json_button, "disabled")
            
            error_code = data.get('error_code', '未知')
            reason = data.get('reason', '未知原因')
            
            self.show_error_message(f"错误码: {error_code}\n原因: {reason}")
        
        self.result_text.config(state="disabled")

    def get_weather_text(self):
        if not self.current_weather_data or not self.current_city:
            return None
        
        data = self.current_weather_data
        city = self.current_city
        result = data.get('result', {})
        
        lines = []
        lines.append(f"{'=' * 25} {city} 天气信息 {'=' * 25}")
        lines.append(f"更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("")
        
        realtime = result.get('realtime', {})
        lines.append("当前天气:")
        lines.append(f"  天气状况: {realtime.get('weather', '未知')}")
        lines.append(f"  当前温度: {realtime.get('temperature', '未知')}°C")
        lines.append(f"  体感温度: {realtime.get('feelst', '未知')}°C")
        lines.append(f"  相对湿度: {realtime.get('humidity', '未知')}%")
        lines.append(f"  风力风向: {realtime.get('direct', '未知')} {realtime.get('power', '未知')}")
        lines.append(f"  空气质量: {realtime.get('aqi', '未知')}")
        
        future_forecast = result.get('future', [])
        if future_forecast:
            lines.append("")
            lines.append("未来预报:")
            for forecast in future_forecast:
                date = forecast.get('date', '未知日期')
                week = forecast.get('week', '未知')
                weather = forecast.get('weather', '未知')
                temperature = forecast.get('temperature', '未知')
                lines.append(f"  {date} ({week}): {weather}, {temperature}")
        
        life_index = result.get('life', {})
        if life_index:
            lines.append("")
            lines.append("生活指数:")
            for category, info in life_index.items():
                name = info.get('name', '未知')
                desc = info.get('desc', '未知')
                lines.append(f"  {name}: {desc}")
        
        return "\n".join(lines)

    def share_as_text(self):
        weather_text = self.get_weather_text()
        if not weather_text:
            messagebox.showwarning("警告", "没有可分享的天气数据")
            return
        
        self.root.clipboard_clear()
        self.root.clipboard_append(weather_text)
        
        self.status_label.config(text="天气信息已复制到剪贴板")
        messagebox.showinfo("成功", f"{self.current_city} 的天气信息已复制到剪贴板！")

    def export_as_json(self):
        if not self.current_weather_data or not self.current_city:
            messagebox.showwarning("警告", "没有可导出的天气数据")
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        default_filename = f"weather_{self.current_city}_{timestamp}.json"
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile=default_filename,
            title="导出天气数据为JSON"
        )
        
        if not file_path:
            return
        
        try:
            export_data = {
                "city": self.current_city,
                "export_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "data": self.current_weather_data
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, ensure_ascii=False, indent=2)
            
            self.status_label.config(text=f"已导出到: {file_path}")
            messagebox.showinfo("成功", f"天气数据已成功导出到:\n{file_path}")
        except Exception as e:
            messagebox.showerror("错误", f"导出失败: {str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
