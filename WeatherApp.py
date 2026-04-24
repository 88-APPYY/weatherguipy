import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("天气查询应用")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        self.root.configure(bg="#f0f0f0")

        # API配置
        self.api_url = 'http://apis.juhe.cn/simpleWeather/query'
        self.api_key = 'xxxxxxxxxxxxxxxxxxx'

        # 创建界面
        self.create_widgets()

    def create_widgets(self):
        # 标题
        title_frame = tk.Frame(self.root, bg="#165DFF", height=60)
        title_frame.pack(fill="x")

        title_label = tk.Label(title_frame, text="天气查询应用", font=("Arial", 20, "bold"),
                               bg="#165DFF", fg="white")
        title_label.pack(pady=10)

        # 主内容区域
        content_frame = tk.Frame(self.root, bg="#f0f0f0")
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # 城市输入区域
        input_frame = tk.Frame(content_frame, bg="#f0f0f0")
        input_frame.pack(fill="x", pady=10)

        city_label = tk.Label(input_frame, text="请输入城市:", font=("Arial", 12), bg="#f0f0f0")
        city_label.pack(side="left", padx=5)

        self.city_entry = ttk.Entry(input_frame, font=("Arial", 12), width=20)
        self.city_entry.pack(side="left", padx=5, fill="x", expand=True)
        self.city_entry.insert(0, "大连")

        query_button = ttk.Button(input_frame, text="查询天气", command=self.query_weather)
        query_button.pack(side="right", padx=5)

        # 结果显示区域
        result_frame = tk.Frame(content_frame, bg="white", bd=1, relief="solid")
        result_frame.pack(fill="both", expand=True, pady=10)

        # 创建滚动条
        scrollbar = ttk.Scrollbar(result_frame)
        scrollbar.pack(side="right", fill="y")

        # 创建文本框
        self.result_text = tk.Text(result_frame, wrap="word", font=("Arial", 12),
                                   yscrollcommand=scrollbar.set)
        self.result_text.pack(fill="both", expand=True)
        scrollbar.config(command=self.result_text.yview)

        # 状态栏
        status_frame = tk.Frame(self.root, bg="#e0e0e0", height=30)
        status_frame.pack(fill="x", side="bottom")

        self.status_label = tk.Label(status_frame, text="准备就绪", font=("Arial", 10),
                                     bg="#e0e0e0", fg="#666666")
        self.status_label.pack(side="left", padx=10, pady=5)

        self.time_label = tk.Label(status_frame, text="", font=("Arial", 10),
                                   bg="#e0e0e0", fg="#666666")
        self.time_label.pack(side="right", padx=10, pady=5)
        self.update_time()

    def update_time(self):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)

    def query_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showerror("错误", "请输入城市名称")
            return

        # 清空结果区域
        self.result_text.delete(1.0, tk.END)

        # 更新状态
        self.status_label.config(text=f"正在查询 {city} 的天气...")
        self.root.update()

        try:
            # 构建请求参数
            request_params = {
                'key': self.api_key,
                'city': city,
            }

            # 发起请求
            response = requests.get(self.api_url, params=request_params)

            # 处理响应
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
            # 更新状态
            self.status_label.config(text="查询完成")

    def display_result(self, data, city):
        # 检查返回状态
        if data.get('error_code') == 0:
            # 查询成功
            result = data.get('result', {})

            # 基本信息
            self.result_text.insert(tk.END, f"{'=' * 20} {city} 天气信息 {'=' * 20}\n\n")

            # 当前天气
            self.result_text.insert(tk.END, f"当前天气: {result.get('realtime', {}).get('weather', '未知')}\n")
            self.result_text.insert(tk.END, f"当前温度: {result.get('realtime', {}).get('temperature', '未知')}°C\n")
            self.result_text.insert(tk.END, f"体感温度: {result.get('realtime', {}).get('feelst', '未知')}°C\n")
            self.result_text.insert(tk.END, f"湿度: {result.get('realtime', {}).get('humidity', '未知')}%\n")
            self.result_text.insert(tk.END,
                                    f"风力: {result.get('realtime', {}).get('direct', '未知')} {result.get('realtime', {}).get('power', '未知')}\n")
            self.result_text.insert(tk.END, f"空气质量: {result.get('realtime', {}).get('aqi', '未知')}\n\n")

            # 未来预报
            self.result_text.insert(tk.END, "未来预报:\n")
            future_forecast = result.get('future', [])
            for forecast in future_forecast:
                date = forecast.get('date', '未知日期')
                week = forecast.get('week', '未知')
                weather = forecast.get('weather', '未知')
                temperature = forecast.get('temperature', '未知')
                self.result_text.insert(tk.END, f"{date} ({week}): {weather}, {temperature}\n")

            # 生活指数
            self.result_text.insert(tk.END, "\n生活指数:\n")
            life_index = result.get('life', {})
            for category, info in life_index.items():
                name = info.get('name', '未知')
                desc = info.get('desc', '未知')
                self.result_text.insert(tk.END, f"{name}: {desc}\n")
        else:
            # 查询失败
            error_code = data.get('error_code', '未知')
            reason = data.get('reason', '未知原因')
            self.result_text.insert(tk.END, f"查询失败\n错误码: {error_code}\n原因: {reason}")


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()