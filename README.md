# 天气查询应用

一个基于 Python + Tkinter 的桌面天气查询工具，通过聚合数据 API 获取实时天气信息。

## 功能

- 输入城市名称查询当前天气
- 显示实时温度、体感温度、湿度、风力、空气质量
- 展示未来多天天气预报
- 显示生活指数（如穿衣、出行建议等）
- 实时时钟显示

## 环境要求

- Python 3.x
- 依赖库：`tkinter`（Python 内置）、`requests`

## 安装依赖

```bash
pip install requests
```

## 运行

```bash
python WeatherApp.py
```

## API 说明

本项目使用 [聚合数据](https://www.juhe.cn/) 的简单天气查询接口。

- 接口地址：`http://apis.juhe.cn/simpleWeather/query`
- 需要在代码中配置有效的 `api_key`，可前往聚合数据平台注册获取。

## 使用方法

1. 启动应用后，在输入框中输入城市名称（默认为"大连"）
2. 点击"查询天气"按钮
3. 查询结果将显示在下方文本区域中

## 项目结构

```
WeatherApp.py   # 主程序文件
```
