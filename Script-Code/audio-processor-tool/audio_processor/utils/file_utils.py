"""
文件操作相关工具
"""

import os
import re
from audio_processor.config import get_logger

logger = get_logger(__name__)


def natural_sort_key(s: str):
    """
    自然排序辅助函数，处理文件名中的数字部分
    例如：file2.txt, file10.txt 会按数字顺序排列
    """
    return [
        int(text) if text.isdigit() else text.lower()
        for text in re.split(r"(\d+)", s)
    ]


def scan_file(root_path: str, file_format: str = None):
    """
    遍历目录，返回文件列表（支持按扩展名过滤，并按自然顺序排序）

    参数:
        root_path (str): 需要遍历的目录
        file_format (str, optional): 文件扩展名（如 '.txt'），默认返回所有文件

    返回:
        list[str]: 文件路径列表
    """
    ans_file = []

    for dirpath, dirnames, filenames in os.walk(root_path):
        dirnames.sort()
        filenames.sort(key=natural_sort_key)

        for filename in filenames:
            if file_format:
                if os.path.splitext(filename)[1].lower() != file_format.lower():
                    continue
            ans_file.append(os.path.join(dirpath, filename))

    logger.info(f"扫描目录 {root_path}，共找到 {len(ans_file)} 个文件")
    return ans_file


def read_txt_to_list(file_path: str):
    """
    按行读取 txt 文件内容，返回列表

    参数:
        file_path (str): 文件路径

    返回:
        list[str]: 每行内容组成的列表
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f.readlines()]
        logger.info(f"成功读取文本文件: {file_path}，共 {len(lines)} 行")
        return lines
    except FileNotFoundError:
        logger.error(f"文件未找到: {file_path}")
    except Exception as e:
        logger.exception(f"读取文件失败: {e}")

    return []


# 使用示例
if __name__ == "__main__":
    # 读取测试文件
    file_path = "../../input_dir/renamed.txt"
    content_list = read_txt_to_list(file_path)

    for line in content_list:
        print(line)
