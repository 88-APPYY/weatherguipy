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
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        self.root.configure(bg="#f0f0f0")
        
        self.current_weather_data = None
        self.current_city = None

        self.api_url = 'http://apis.juhe.cn/simpleWeather/query'
        self.api_key = 'xxxxxxxxxxxxxxxxxxx'

        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self.root, bg="#165DFF", height=70)
        title_frame.pack(fill="x")

        title_label = tk.Label(title_frame, text="天气查询应用", font=("Microsoft YaHei UI", 22, "bold"),
                               bg="#165DFF", fg="white")
        title_label.pack(pady=15)

        content_frame = tk.Frame(self.root, bg="#f0f0f0")
        content_frame.pack(fill="both", expand=True, padx=25, pady=25)

        input_frame = tk.Frame(content_frame, bg="#f0f0f0")
        input_frame.pack(fill="x", pady=10)

        city_label = tk.Label(input_frame, text="请输入城市:", font=("Microsoft YaHei UI", 12), bg="#f0f0f0")
        city_label.pack(side="left", padx=5)

        self.city_entry = ttk.Entry(input_frame, font=("Microsoft YaHei UI", 12), width=20)
        self.city_entry.pack(side="left", padx=5, fill="x", expand=True)
        self.city_entry.insert(0, "大连")

        query_button = self.create_styled_button(input_frame, "查询天气", self.query_weather)
        query_button.pack(side="right", padx=5)

        button_frame = tk.Frame(content_frame, bg="#f0f0f0")
        button_frame.pack(fill="x", pady=5)

        self.share_text_button = self.create_styled_button(button_frame, "分享文本", self.share_as_text)
        self.share_text_button.pack(side="left", padx=5)
        self.share_text_button.config(state="disabled")

        self.share_json_button = self.create_styled_button(button_frame, "导出JSON", self.export_as_json)
        self.share_json_button.pack(side="left", padx=5)
        self.share_json_button.config(state="disabled")

        result_frame = tk.Frame(content_frame, bg="white", bd=1, relief="solid")
        result_frame.pack(fill="both", expand=True, pady=10)

        scrollbar = ttk.Scrollbar(result_frame)
        scrollbar.pack(side="right", fill="y")

        self.result_text = tk.Text(result_frame, wrap="word", font=("Microsoft YaHei UI", 12),
                                   yscrollcommand=scrollbar.set, bg="white", fg="#333333", padx=10, pady=10)
        self.result_text.pack(fill="both", expand=True)
        scrollbar.config(command=self.result_text.yview)

        status_frame = tk.Frame(self.root, bg="#e0e0e0", height=35)
        status_frame.pack(fill="x", side="bottom")

        self.status_label = tk.Label(status_frame, text="准备就绪", font=("Microsoft YaHei UI", 10),
                                     bg="#e0e0e0", fg="#666666")
        self.status_label.pack(side="left", padx=10, pady=8)

        self.time_label = tk.Label(status_frame, text="", font=("Microsoft YaHei UI", 10),
                                   bg="#e0e0e0", fg="#666666")
        self.time_label.pack(side="right", padx=10, pady=8)
        self.update_time()

    def create_styled_button(self, parent, text, command):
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
            padx=20,
            pady=8,
            cursor="hand2",
            command=command
        )
        
        button.bind("<Enter>", lambda e: self.on_button_enter(button))
        button.bind("<Leave>", lambda e: self.on_button_leave(button))
        button.bind("<ButtonPress-1>", lambda e: self.on_button_press(button))
        button.bind("<ButtonRelease-1>", lambda e: self.on_button_release(button, command))
        
        return button

    def on_button_enter(self, button):
        if button.cget("state") != "disabled":
            button.config(bg="#1550D8")

    def on_button_leave(self, button):
        if button.cget("state") != "disabled":
            button.config(bg="#165DFF")

    def on_button_press(self, button):
        if button.cget("state") != "disabled":
            button.config(bg="#0D3BA8", relief="sunken")

    def on_button_release(self, button, command):
        if button.cget("state") != "disabled":
            button.config(bg="#165DFF", relief="flat")

    def update_time(self):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)

    def query_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showerror("错误", "请输入城市名称")
            return

        self.result_text.delete(1.0, tk.END)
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
                self.result_text.insert(tk.END, f"请求失败，状态码: {response.status_code}")
                messagebox.showerror("错误", f"请求失败，状态码: {response.status_code}")

        except Exception as e:
            self.result_text.insert(tk.END, f"发生错误: {str(e)}")
            messagebox.showerror("错误", f"发生错误: {str(e)}")

        finally:
            self.status_label.config(text="查询完成")

    def display_result(self, data, city):
        if data.get('error_code') == 0:
            self.current_weather_data = data
            self.current_city = city
            self.share_text_button.config(state="normal")
            self.share_json_button.config(state="normal")
            
            result = data.get('result', {})

            self.result_text.insert(tk.END, f"{'=' * 25} {city} 天气信息 {'=' * 25}\n\n")

            self.result_text.insert(tk.END, f"当前天气: {result.get('realtime', {}).get('weather', '未知')}\n")
            self.result_text.insert(tk.END, f"当前温度: {result.get('realtime', {}).get('temperature', '未知')}°C\n")
            self.result_text.insert(tk.END, f"体感温度: {result.get('realtime', {}).get('feelst', '未知')}°C\n")
            self.result_text.insert(tk.END, f"湿度: {result.get('realtime', {}).get('humidity', '未知')}%\n")
            self.result_text.insert(tk.END,
                                    f"风力: {result.get('realtime', {}).get('direct', '未知')} {result.get('realtime', {}).get('power', '未知')}\n")
            self.result_text.insert(tk.END, f"空气质量: {result.get('realtime', {}).get('aqi', '未知')}\n\n")

            self.result_text.insert(tk.END, "未来预报:\n")
            future_forecast = result.get('future', [])
            for forecast in future_forecast:
                date = forecast.get('date', '未知日期')
                week = forecast.get('week', '未知')
                weather = forecast.get('weather', '未知')
                temperature = forecast.get('temperature', '未知')
                self.result_text.insert(tk.END, f"{date} ({week}): {weather}, {temperature}\n")

            self.result_text.insert(tk.END, "\n生活指数:\n")
            life_index = result.get('life', {})
            for category, info in life_index.items():
                name = info.get('name', '未知')
                desc = info.get('desc', '未知')
                self.result_text.insert(tk.END, f"{name}: {desc}\n")
        else:
            self.current_weather_data = None
            self.current_city = None
            self.share_text_button.config(state="disabled")
            self.share_json_button.config(state="disabled")
            
            error_code = data.get('error_code', '未知')
            reason = data.get('reason', '未知原因')
            self.result_text.insert(tk.END, f"查询失败\n错误码: {error_code}\n原因: {reason}")

    def get_weather_text(self):
        if not self.current_weather_data or not self.current_city:
            return None
        
        data = self.current_weather_data
        city = self.current_city
        result = data.get('result', {})
        
        lines = []
        lines.append(f"{'=' * 25} {city} 天气信息 {'=' * 25}")
        lines.append("")
        lines.append(f"当前天气: {result.get('realtime', {}).get('weather', '未知')}")
        lines.append(f"当前温度: {result.get('realtime', {}).get('temperature', '未知')}°C")
        lines.append(f"体感温度: {result.get('realtime', {}).get('feelst', '未知')}°C")
        lines.append(f"湿度: {result.get('realtime', {}).get('humidity', '未知')}%")
        lines.append(f"风力: {result.get('realtime', {}).get('direct', '未知')} {result.get('realtime', {}).get('power', '未知')}")
        lines.append(f"空气质量: {result.get('realtime', {}).get('aqi', '未知')}")
        lines.append("")
        lines.append("未来预报:")
        
        future_forecast = result.get('future', [])
        for forecast in future_forecast:
            date = forecast.get('date', '未知日期')
            week = forecast.get('week', '未知')
            weather = forecast.get('weather', '未知')
            temperature = forecast.get('temperature', '未知')
            lines.append(f"{date} ({week}): {weather}, {temperature}")
        
        lines.append("")
        lines.append("生活指数:")
        
        life_index = result.get('life', {})
        for category, info in life_index.items():
            name = info.get('name', '未知')
            desc = info.get('desc', '未知')
            lines.append(f"{name}: {desc}")
        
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
