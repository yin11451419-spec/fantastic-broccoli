# 自动爬虫系统 (Automatic Web Crawler)

一个功能完整的自动化网页爬虫框架，支持多线程爬取、数据解析、定时任务和数据持久化。

## 🚀 功能特性

- ✅ **多线程爬虫** - 支持并发爬取多个URL
- ✅ **智能重试** - 自动重试失败请求
- ✅ **灵活解析** - 支持CSS选择器和XPath
- ✅ **数据持久化** - SQLite/JSON存储
- ✅ **定时调度** - 支持Cron表达式
- ✅ **日志记录** - 完整的运行日志
- ✅ **异常处理** - 健壮的错误管理
- ✅ **速率控制** - 防止被IP封禁

## 📁 项目结构

```
fantastic-broccoli/
├── crawler/
│   ├── __init__.py
│   ├── core.py           # 爬虫核心引擎
│   ├── parser.py         # 数据解析器
│   ├── storage.py        # 数据存储
│   ├── scheduler.py      # 定时调度
│   └── utils.py          # 工具函数
├── examples/
│   └── example_crawler.py # 使用示例
├── tests/
│   └── test_crawler.py    # 单元测试
├── requirements.txt       # 依赖包
└── README.md             # 项目说明
```

## 🛠️ 安装

```bash
# 克隆项目
git clone https://github.com/yin11451419-spec/fantastic-broccoli.git
cd fantastic-broccoli

# 安装依赖
pip install -r requirements.txt
```

## 💡 快速开始

```python
from crawler.core import Crawler

# 创建爬虫实例
crawler = Crawler(
    urls=['https://example.com'],
    workers=4,
    timeout=10
)

# 启动爬取
results = crawler.run()

# 保存数据
crawler.save_to_json('output.json')
```

## 📖 详细使用

参见 `examples/example_crawler.py`

## 📝 许可证

MIT
