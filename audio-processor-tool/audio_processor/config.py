import logging
import os
from datetime import datetime

# ========== 路径配置 ==========
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# 输入目录
INPUT_DIR = os.path.join(BASE_DIR, "input_dir")
RENAMED_PATH = os.path.join(INPUT_DIR, "renamed.txt")

# 输出目录（带日期）
TODAY_TIME = datetime.now().strftime("%m%d")
OUTPUT_DIR = os.path.join(BASE_DIR, "out_dir", f"out_dir-{TODAY_TIME}")

# 确保目录存在
os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


# ========== 日志配置 ==========
LOG_FORMAT = "[%(asctime)s] [%(levelname)s] %(name)s: %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# 日志文件放到 OUTPUT_DIR 里
LOG_FILE = os.path.join(OUTPUT_DIR, "app.log")

logging.basicConfig(
    level=logging.INFO,
    format=LOG_FORMAT,
    datefmt=DATE_FORMAT,
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

def get_logger(name: str):
    """获取带全局配置的 logger"""
    return logging.getLogger(name)
