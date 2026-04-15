import os
import sys
from utils import file_utils, audio_utils
from audio_processor.config import get_logger, RENAMED_PATH, INPUT_DIR, OUTPUT_DIR

logger = get_logger(__name__)

# 全局路径（默认用 config 的值）
renamed_path = RENAMED_PATH
input_dir = INPUT_DIR
output_dir = OUTPUT_DIR

def step_check_renamed():
    global renamed_path
    logger.info("开始检查 renamed.txt")
    if not os.path.exists(renamed_path):
        with open(renamed_path, 'w'):
            pass
        logger.error(f"{renamed_path} 文件不存在，已自动创建，请写入内容。")
        return False
    logger.info(f"{renamed_path} 文件存在")
    return True

def step_convert():
    logger.info("开始执行批量转换并重命名为 WAV")
    if not step_check_renamed():
        logger.warning("renamed.txt 检查失败，转换未执行")
        return
    renamed_list = file_utils.read_txt_to_list(renamed_path)
    logger.info(f"已读取重命名列表，共 {len(renamed_list)} 条记录")

    file_list = file_utils.scan_file(input_dir, file_format='.m4a')
    logger.info(f"在输入目录 {input_dir} 扫描到 {len(file_list)} 个 m4a 文件")

    if len(file_list) != len(renamed_list):
        logger.error("音频数量与重命名列表数量不一致")
        return

    os.makedirs(output_dir, exist_ok=True)
    for old_path, new_name in zip(file_list, renamed_list):
        wav_path = os.path.join(output_dir, new_name + ".wav")
        logger.info(f"转换文件: {old_path} -> {wav_path}")
        audio_utils.audio_format_convert_by_ffmpeg(old_path, output_path=wav_path)

    logger.info("文件格式转换完成（仅输出 WAV）")

def step_statistics():
    logger.info("开始统计音频时长")
    os.makedirs(output_dir, exist_ok=True)
    stats = audio_utils.get_audio_statistics(output_dir)
    logger.info(
        f"统计结果: 总时长={stats['formatted_duration']} ({stats['total_seconds']:.2f} 秒)，"
        f"文件数={stats['total_files']}，跳过={len(stats['skipped_files'])}"
    )
    if stats["skipped_files"]:
        logger.warning(f"跳过的文件: {stats['skipped_files']}")

def step_set_paths():
    """允许用户修改路径，并检测有效性"""
    global renamed_path, input_dir, output_dir
    logger.info("开始修改路径设置")

    print("\n=== 修改路径（回车表示保持默认） ===")
    new_renamed = input(f"renamed.txt 路径（默认: {renamed_path}）：").strip()
    new_input = input(f"输入目录（默认: {input_dir}）：").strip()
    new_output = input(f"输出目录（默认: {output_dir}）：").strip()

    # 检查 renamed.txt
    if new_renamed:
        if not os.path.exists(new_renamed):
            try:
                with open(new_renamed, 'w'):
                    pass
                logger.warning(f"renamed.txt 不存在，已自动创建: {new_renamed}")
            except Exception as e:
                logger.error(f"无法创建 renamed.txt: {new_renamed}, 错误: {e}")
                print("❌ renamed.txt 无法使用，保持原路径")
            else:
                renamed_path = new_renamed
        else:
            if os.path.isfile(new_renamed):
                renamed_path = new_renamed
            else:
                logger.error(f"无效的 renamed.txt 路径（不是文件）: {new_renamed}")
                print("❌ renamed.txt 路径无效，保持原路径")

    # 检查输入目录
    if new_input:
        if os.path.isdir(new_input):
            input_dir = new_input
        else:
            logger.error(f"输入目录无效: {new_input}")
            print("❌ 输入目录无效，保持原路径")

    # 检查输出目录
    if new_output:
        try:
            os.makedirs(new_output, exist_ok=True)
            output_dir = new_output
        except Exception as e:
            logger.error(f"无法创建输出目录: {new_output}, 错误: {e}")
            print("❌ 输出目录无效，保持原路径")

    logger.info(f"路径设置完成: renamed={renamed_path}, 输入={input_dir}, 输出={output_dir}")
    logger.info("✅ 路径设置完成。")

if __name__ == "__main__":
    logger.info("程序启动")
    while True:
        print("\n=== 音频处理工具 ===")
        print("1. 检查 renamed.txt")
        print("2. 批量转换并重命名为 WAV")
        print("3. 统计音频时长")
        print("4. 修改路径设置")
        print("0. 退出")
        choice = input("请选择操作: ").strip()

        if choice == "1":
            step_check_renamed()
        elif choice == "2":
            step_convert()
        elif choice == "3":
            step_statistics()
        elif choice == "4":
            step_set_paths()
        elif choice == "0":
            logger.info("程序结束")
            print("程序结束。")
            break
        else:
            logger.warning(f"无效选择: {choice}")
            print("无效选择，请重新输入。")
