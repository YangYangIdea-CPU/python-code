import os
import sys
from mutagen import File
import time


def format_time(seconds: float) -> str:
    """把秒数格式化为 hh:mm:ss"""
    seconds = int(seconds)
    h, m, s = seconds // 3600, (seconds % 3600) // 60, seconds % 60
    return f"{h:02d}:{m:02d}:{s:02d}"


def format_size(bytes_size: int) -> str:
    """格式化文件大小"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} TB"


def main_console_output(root_dir):
    """所有输出都在控制台"""
    print("=" * 100)
    print(f"音频文件统计 - 目录: {root_dir}")
    print("=" * 100)

    # 支持的音频格式
    exts = (".wav", ".mp3", ".flac", ".m4a", ".aac", ".ogg")

    # 收集所有音频文件
    print("\n正在扫描音频文件...")
    audio_files = []
    for dirpath, _, filenames in os.walk(root_dir):
        for f in filenames:
            if f.lower().endswith(exts):
                audio_files.append(os.path.join(dirpath, f))

    if not audio_files:
        print("未找到任何音频文件！")
        return

    print(f"找到 {len(audio_files)} 个音频文件\n")

    # 分析每个文件
    print("正在分析音频文件...\n")

    total_duration = 0
    total_size = 0
    processed_files = 0

    # 先处理文件，收集结果
    results = []
    for file_path in audio_files:
        try:
            # 获取文件信息
            size = os.path.getsize(file_path)

            # 获取音频时长
            audio = File(file_path)
            duration = 0
            if audio is not None and audio.info is not None:
                duration = audio.info.length

            total_duration += duration
            total_size += size
            processed_files += 1

            results.append({
                'filename': os.path.basename(file_path),
                'duration': duration,
                'size': size,
                'formatted_duration': format_time(duration),
                'formatted_size': format_size(size)
            })

            # 实时显示处理进度
            # if processed_files % 100 == 0:  # 每100个文件显示一次进度
                # print(f"已处理 {processed_files}/{len(audio_files)} 个文件...")

        except Exception:
            continue

    # 按文件名排序
    results.sort(key=lambda x: x['filename'])

    # 输出每个文件的信息
    print("\n" + "=" * 100)
    print("音频文件详细列表")
    print("=" * 100)

    print(f"\n{'序号':<6} {'文件名':<50} {'时长':<12} {'大小':<12}")
    print("-" * 100)

    for idx, info in enumerate(results, 1):
        print(f"{idx:<6} {info['filename'][:48]:<50} "
              f"{info['formatted_duration']:<12} {info['formatted_size']:<12}")

    print("-" * 100)

    # 输出总计
    print(f"\n{'总计':<56} {format_time(total_duration):<12} {format_size(total_size):<12}")
    print("=" * 100)

    # 输出统计摘要
    print(f"\n统计摘要:")
    print(f"音频文件总数: {processed_files}")
    print(f"总时长: {format_time(total_duration)}")
    print(f"总大小: {format_size(total_size)}")

    if processed_files > 0:
        avg_duration = total_duration / processed_files
        print(f"平均时长: {format_time(avg_duration)}")

    print("=" * 100)
    print("统计时间: ", time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))


if __name__ == "__main__":
    # 支持命令行参数
    if len(sys.argv) > 1:
        ROOT_DIR = sys.argv[1]
    else:
        # 在这里改成你要统计的目录
        ROOT_DIR = r"E:\Major\语音识别项目\录音&数据集\data_YangHuan"

    # 检查目录是否存在
    if not os.path.exists(ROOT_DIR):
        print(f"错误: 目录不存在 - {ROOT_DIR}")
        print("用法: python audio_stats_console.py [目录路径]")
        sys.exit(1)

    main_console_output(ROOT_DIR)