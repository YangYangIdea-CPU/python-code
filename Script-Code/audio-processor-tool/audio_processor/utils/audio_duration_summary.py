import os
import logging
import sys

from mutagen import File
from tqdm import tqdm


def setup_logger():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def scan_audio_files(root_dir, exts=(".wav", ".mp3", ".flac", ".m4a")):
    """扫描目录下所有音频文件"""
    audio_files = []
    for dirpath, _, filenames in os.walk(root_dir):
        count = sum(1 for f in filenames if f.lower().endswith(exts))
        if count > 0:
            logging.info(f"  {dirpath} -> {count} 个文件")
            for f in filenames:
                if f.lower().endswith(exts):
                    audio_files.append(os.path.join(dirpath, f))
    return audio_files


def analyze_audio_files(audio_files):
    """统计音频文件信息（时长、大小），带进度条"""
    results = []

    with tqdm(total=len(audio_files), desc="处理中", ncols=100) as pbar:
        for file_path in audio_files:
            duration = 0
            size = 0
            try:
                audio = File(file_path)
                if audio is not None and audio.info is not None:
                    duration = audio.info.length
                size = os.path.getsize(file_path)
            except Exception:
                pass

            results.append((file_path, duration, size))

            # 实时显示文件名（避免刷屏）
            filename = os.path.basename(file_path)
            pbar.set_postfix_str(filename[:40])
            pbar.update(1)

    return results


def summarize_by_directory(results):
    """统计每个目录（含父目录）的信息"""
    summary = {}

    for file_path, duration, size in results:
        dir_path = os.path.dirname(file_path)
        parts = dir_path.split(os.sep)

        # 遍历目录层级，逐级累计
        for i in range(1, len(parts) + 1):
            sub_dir = os.sep.join(parts[:i])
            if sub_dir not in summary:
                summary[sub_dir] = {"count": 0, "duration": 0.0, "size": 0}
            summary[sub_dir]["count"] += 1
            summary[sub_dir]["duration"] += duration
            summary[sub_dir]["size"] += size

    return summary


def format_time(seconds: float) -> str:
    """把秒数格式化为 hh:mm:ss"""
    seconds = int(seconds)
    h, m, s = seconds // 3600, (seconds % 3600) // 60, seconds % 60
    return f"{h:02d}:{m:02d}:{s:02d}"


def print_summary(summary):
    """在控制台打印结果"""
    logging.info("统计结果：")
    for dir_path, data in summary.items():
        logging.info(
            f"{dir_path} -> {data['count']} 个文件, "
            f"总时长: {format_time(data['duration'])}, "
            f"总大小: {round(data['size'] / (1024 * 1024), 2)} MB"
        )


def main(root_dir):
    setup_logger()
    logging.info(f"开始统计目录: {root_dir}")

    # 扫描目录
    audio_files = scan_audio_files(root_dir)
    logging.info(f"共找到 {len(audio_files)} 个音频文件，开始统计...")

    # 分析音频
    results = analyze_audio_files(audio_files)

    # 汇总结果
    summary = summarize_by_directory(results)

    # 打印到控制台
    print_summary(summary)


if __name__ == "__main__":
    # 在这里改成你要统计的目录
    ROOT_DIR = r"E:\Major\语音识别项目\录音&数据集\data_YangHuan"
    # ROOT_DIR = r"E:\yang\Documents\录音"
    main(ROOT_DIR)
