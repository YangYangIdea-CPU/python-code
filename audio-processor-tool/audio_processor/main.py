import os
import sys
from utils import file_utils, audio_utils
from audio_processor.config import get_logger, RENAMED_PATH, INPUT_DIR, OUTPUT_DIR

logger = get_logger(__name__)
logger.info('程序启动')

# 检查 renamed.txt
if not os.path.exists(RENAMED_PATH):
    with open(RENAMED_PATH, 'w'):
        pass
    logger.error("renamed.txt文件不存在，程序自动创建文件，请写入内容。")
    sys.exit(1)
logger.info("renamed.txt文件存在")

renamed_list = file_utils.read_txt_to_list(RENAMED_PATH)

# 输出目录
os.makedirs(OUTPUT_DIR, exist_ok=True)
logger.info(f"输出目录：{OUTPUT_DIR}")

# 扫描源文件
file_list = file_utils.scan_file(INPUT_DIR, file_format='.m4a')

# 校验数量
if len(file_list) != len(renamed_list):
    logger.error("音频数量与重命名列表数量不一致")
    sys.exit(1)

# 转换并输出到 OUTPUT_DIR，仅保留 WAV
converted_files = []
for old_path, new_name in zip(file_list, renamed_list):
    wav_path = os.path.join(OUTPUT_DIR, new_name + ".wav")
    converted = audio_utils.audio_format_convert_by_ffmpeg(old_path, output_path=wav_path)
    if converted:
        converted_files.append(converted)

logger.info("文件格式转换完成（仅输出 WAV）")

# 统计时长
stats = audio_utils.get_audio_statistics(OUTPUT_DIR)

total_files = stats["total_files"]              # 总文件数
total_sec = stats["total_seconds"]              # 总时长（秒）
formatted = stats["formatted_duration"]         # 格式化时长
skipped = stats["skipped_files"]                # 跳过的文件列表

logger.info(
    f"总时长：{formatted} ({total_sec:.2f} 秒)，共 {total_files} 个文件，跳过 {len(skipped)} 个"
)
