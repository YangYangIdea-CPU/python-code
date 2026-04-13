"""
音频工具相关模块
"""
from __future__ import annotations

import os
import subprocess
import wave
from mutagen import File
from tqdm import tqdm
from audio_processor.config import get_logger

logger = get_logger(__name__)


# ======================
# 音频格式转换
# ======================
def audio_format_convert_by_ffmpeg(input_path: str, output_dir: str | None = None, output_path: str | None = None) -> str | None:
    """
    使用 ffmpeg 将音频文件转为 WAV 格式（16kHz 单声道 PCM）
    """
    if not os.path.isfile(input_path):
        logger.error(f"输入文件不存在: {input_path}")
        return None

    # 处理输出路径
    if output_path is None:
        filename = os.path.splitext(os.path.basename(input_path))[0] + ".wav"
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
            output_path = os.path.join(output_dir, filename)
        else:
            output_path = os.path.splitext(input_path)[0] + ".wav"
    else:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # ffmpeg 命令
    command = [
        "ffmpeg", "-y",
        "-i", input_path,
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        output_path
    ]

    try:
        subprocess.run(command, check=True, stderr=subprocess.PIPE, stdout=subprocess.PIPE)
        logger.info(f"转换成功: {output_path}")
        return output_path
    except subprocess.CalledProcessError as e:
        logger.error(f"ffmpeg 转换失败: {e.stderr.decode('utf-8', errors='ignore')}")
    except FileNotFoundError:
        logger.error("未找到 ffmpeg，请确认已正确安装并添加到系统环境变量")

    return None


# ======================
# 工具函数
# ======================
def format_duration(seconds: float) -> str:
    """将秒数格式化为 HH:MM:SS.mmm"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}"


def collect_audio_files(directory: str) -> list[str]:
    """递归收集目录下的所有支持的音频文件"""
    supported_exts = {
        ".mp3", ".wav", ".flac", ".aac",
        ".ogg", ".m4a", ".opus", ".wma"
    }

    audio_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if os.path.splitext(file)[1].lower() in supported_exts:
                audio_files.append(os.path.join(root, file))
    return audio_files


def get_wav_duration(file_path: str) -> float:
    """获取 WAV 文件的时长（秒）"""
    with wave.open(file_path, "rb") as f:
        frames = f.getnframes()
        rate = f.getframerate()
        return frames / float(rate)


# ======================
# 音频统计
# ======================
def get_audio_statistics(directory: str, show_progress: bool = True) -> dict:
    """
    统计目录下音频文件的总时长、文件数量和异常文件
    """
    audio_files = collect_audio_files(directory)
    total_seconds = 0.0
    skipped_files = []

    iterator = tqdm(audio_files, unit="file", desc="扫描音频文件") if show_progress else audio_files

    for file_path in iterator:
        try:
            if file_path.lower().endswith(".wav"):
                duration = get_wav_duration(file_path)
            else:
                audio = File(file_path)
                if not audio or not hasattr(audio, "info") or not hasattr(audio.info, "length"):
                    raise ValueError("无法获取音频时长")
                duration = audio.info.length

            total_seconds += duration
        except Exception as e:
            skipped_files.append((file_path, str(e)))
            logger.warning(f"跳过文件: {file_path}，原因: {e}")

    stats = {
        "total_files": len(audio_files),
        "valid_files": len(audio_files) - len(skipped_files),
        "skipped_files": skipped_files,
        "total_seconds": total_seconds,
        "formatted_duration": format_duration(total_seconds)
    }

    logger.info(
        f"统计完成：共 {stats['total_files']} 个文件，有效 {stats['valid_files']} 个，总时长 {stats['formatted_duration']}"
    )
    return stats


# ======================
# 测试入口
# ======================
if __name__ == "__main__":
    test_dir = "../../input_dir"
    result = get_audio_statistics(test_dir, show_progress=True)
    print(result)
