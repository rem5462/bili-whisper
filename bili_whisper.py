"""
Bili Whisper - B站视频快速总结工具
使用Whisper进行语音识别，使用LLM进行总结
"""

import os
import json
import subprocess
import sys
from pathlib import Path
from typing import Optional, Tuple
import requests
from datetime import datetime
import logging

# 尝试导入whisper库
try:
    import whisper as whisper_lib
    WHISPER_AVAILABLE = True
except ImportError:
    WHISPER_AVAILABLE = False
    whisper_lib = None

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BiliWhisper:
    """B站视频总结工具"""

    def __init__(self, output_dir: str = "outputs"):
        """初始化工具"""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.downloads_dir = self.output_dir / "downloads"
        self.downloads_dir.mkdir(exist_ok=True)
        self.transcripts_dir = self.output_dir / "transcripts"
        self.transcripts_dir.mkdir(exist_ok=True)
        self.summaries_dir = self.output_dir / "summaries"
        self.summaries_dir.mkdir(exist_ok=True)

    def download_video(self, url: str, video_title: Optional[str] = None) -> Tuple[str, str]:
        """
        下载B站视频（仅下载音频或最低画质视频）

        Args:
            url: B站视频链接 (支持 https://www.bilibili.com/video/BV...)
            video_title: 自定义视频标题

        Returns:
            (音频/视频文件路径, 视频标题)
        """
        logger.info(f"开始下载视频: {url}")

        # 使用yt-dlp下载音频或最低画质视频
        output_template = str(self.downloads_dir / "%(title)s.%(ext)s")

        # B站视频下载命令 - 优先下载最高质量的音频
        # B站提供 m4a 格式的音频，无需进行音频提取
        cmd_audio = [
            "yt-dlp",
            "-f", "m4a",  # B站音频格式，直接下载最优音频
            "-o", output_template,
            "--no-warnings",
            "-R", "3",
            url
        ]

        try:
            logger.info("尝试下载音频（m4a格式）...")
            result = subprocess.run(cmd_audio, capture_output=True, text=True, check=True)
            logger.info("音频下载成功")

            # 获取下载的文件（优先查找m4a音频文件）
            audio_files = list(self.downloads_dir.glob("*.m4a"))
            if audio_files:
                audio_path = str(audio_files[-1])
                title = audio_files[-1].stem
                logger.info(f"使用音频文件: {audio_path}")
                return audio_path, title

            # 如果没有找到m4a文件，查找mp3文件
            mp3_files = list(self.downloads_dir.glob("*.mp3"))
            if mp3_files:
                audio_path = str(mp3_files[-1])
                title = mp3_files[-1].stem
                logger.info(f"使用MP3文件: {audio_path}")
                return audio_path, title

        except subprocess.CalledProcessError as e:
            error_msg = e.stderr if e.stderr else str(e)
            logger.warning(f"音频下载失败，尝试下载最低画质视频: {error_msg}")

            # 回退方案：直接下载最低画质视频
            cmd_video = [
                "yt-dlp",
                "-f", "worst/worst[ext=mp4]/30016",  # 最低画质，或具体的格式ID
                "-o", output_template,
                "--no-warnings",
                "-R", "3",
                url
            ]

            try:
                logger.info("尝试下载最低画质视频...")
                result = subprocess.run(cmd_video, capture_output=True, text=True, check=True)
                logger.info("视频下载成功")

                # 获取下载的文件
                video_files = list(self.downloads_dir.glob("*.mp4"))
                if not video_files:
                    video_files = list(self.downloads_dir.glob("*.*"))

                if video_files:
                    video_path = str(video_files[-1])
                    title = video_files[-1].stem
                    logger.info(f"使用视频文件: {video_path}")
                    return video_path, title

            except subprocess.CalledProcessError as e:
                error_msg = e.stderr if e.stderr else str(e)
                logger.error(f"视频下载失败: {error_msg}")
                raise Exception(f"视频下载失败: {error_msg}")

    def extract_audio(self, video_path: str, video_title: str) -> str:
        """
        从视频中提取音频

        Args:
            video_path: 视频文件路径
            video_title: 视频标题

        Returns:
            音频文件路径
        """
        logger.info("开始提取音频...")

        # 清理video_title中可能的重复_audio后缀
        clean_title = video_title.replace("_audio_audio", "_audio").replace("_audio_audio", "_audio")
        while "_audio_audio" in clean_title:
            clean_title = clean_title.replace("_audio_audio", "_audio")

        audio_path = self.downloads_dir / f"{clean_title}_audio.mp3"

        # 检查输入文件是否已经是音频文件
        if video_path.endswith(('.mp3', '.m4a', '.wav', '.flac')):
            logger.info(f"输入已是音频文件，直接使用: {video_path}")
            return video_path

        # 如果音频文件已存在，直接返回
        if audio_path.exists():
            logger.info(f"音频文件已存在，跳过提取: {audio_path}")
            return str(audio_path)

        cmd = [
            "ffmpeg",
            "-i", video_path,
            "-q:a", "5",  # 音频质量 (0=最好, 9=最差)
            "-n",  # 不覆盖已存在的文件
            str(audio_path)
        ]

        try:
            subprocess.run(cmd, capture_output=True, text=True, check=True)
            logger.info(f"音频提取成功: {audio_path}")
            return str(audio_path)
        except subprocess.CalledProcessError as e:
            logger.error(f"提取音频失败: {e.stderr}")
            raise Exception(f"音频提取失败: {e.stderr}")

    def transcribe_audio(self, audio_path: str, video_title: str, model: str = "base") -> str:
        """
        使用Whisper进行语音识别

        Args:
            audio_path: 音频文件路径
            video_title: 视频标题
            model: whisper模型大小 (tiny, base, small, medium, large)

        Returns:
            转录文本
        """
        logger.info(f"开始转录音频 (使用{model}模型)...")

        if not WHISPER_AVAILABLE:
            logger.error("Whisper库未安装")
            raise Exception("Whisper未安装。请运行: pip install openai-whisper")

        try:
            # 使用whisper库进行转录
            logger.info(f"加载Whisper模型: {model}")
            whisper_model = whisper_lib.load_model(model, device="cuda" if self._has_cuda() else "cpu")

            logger.info(f"开始转录: {audio_path}")
            result = whisper_model.transcribe(audio_path, language="zh")

            transcript = result.get('text', '')
            logger.info(f"转录完成，获得 {len(transcript)} 个字符的文本")

            # 保存为JSON格式
            json_output = {
                "text": transcript,
                "language": "zh",
                "model": model
            }
            output_path = self.transcripts_dir / f"{video_title}.json"
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(json_output, f, ensure_ascii=False, indent=2)
            logger.info(f"转录结果已保存: {output_path}")

            # 转录完成后清理临时文件
            self._cleanup_cache()

            return transcript

        except Exception as e:
            logger.error(f"转录失败: {e}")
            raise Exception(f"转录失败: {str(e)}")

    def summarize_text(
        self,
        text: str,
        api_key: str = None,
        max_length: int = 500,
        llm_base_url: str = "https://api.openai.com/v1",
        llm_model: str = "gpt-3.5-turbo"
    ) -> str:
        """
        使用LLM进行文本总结

        Args:
            text: 要总结的文本
            api_key: LLM API密钥（可选）
            max_length: 最大总结长度
            llm_base_url: LLM API基础URL（默认为OpenAI）
            llm_model: LLM模型名称（默认为gpt-3.5-turbo）

        Returns:
            总结文本
        """
        logger.info("开始生成摘要...")

        # 如果提供了API密钥，使用API
        if api_key:
            return self._summarize_with_llm(
                text,
                api_key,
                max_length,
                llm_base_url,
                llm_model
            )
        else:
            # 否则使用本地方法（提取关键句子）
            return self._summarize_local(text, max_length)

    def _summarize_with_llm(
        self,
        text: str,
        api_key: str,
        max_length: int,
        llm_base_url: str,
        llm_model: str
    ) -> str:
        """使用LLM API进行总结（支持OpenAI、DeepSeek等兼容API）"""
        try:
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }

            payload = {
                "model": llm_model,
                "messages": [
                    {
                        "role": "system",
                        "content": "你是一个专业的视频内容总结专家。请用中文总结以下视频转录内容，突出关键信息和要点。"
                    },
                    {
                        "role": "user",
                        "content": f"请总结以下内容（最多{max_length}字）:\n\n{text}"
                    }
                ],
                "temperature": 0.7,
                "max_tokens": max_length
            }

            # 构造完整的API端点URL（支持任何OpenAI兼容的API）
            api_url = f"{llm_base_url.rstrip('/')}/chat/completions"

            logger.info(f"调用LLM API: {api_url} (模型: {llm_model})")

            response = requests.post(
                api_url,
                headers=headers,
                json=payload,
                timeout=60
            )

            if response.status_code == 200:
                result = response.json()
                summary = result['choices'][0]['message']['content']
                logger.info("摘要生成成功")
                return summary
            else:
                logger.warning(f"LLM API错误: {response.status_code} - {response.text}")
                return self._summarize_local(text, max_length)

        except Exception as e:
            logger.warning(f"LLM总结失败，使用本地方法: {e}")
            return self._summarize_local(text, max_length)

    def _summarize_local(self, text: str, max_length: int) -> str:
        """使用本地方法进行简单总结（提取关键句子）"""
        sentences = [s.strip() for s in text.split('。') if s.strip()]

        if not sentences:
            return text[:max_length]

        # 计算句子评分（包含关键词）
        keywords = ['重要', '关键', '总结', '主要', '核心', '中心', '首先', '其次', '最后', '因此']
        scores = {}

        for i, sentence in enumerate(sentences):
            score = sum(1 for keyword in keywords if keyword in sentence)
            scores[i] = score

        # 获取评分最高的句子
        sorted_sentences = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        top_indices = sorted([idx for idx, _ in sorted_sentences[:len(sentences)//3 or 1]])

        summary = '。'.join([sentences[i] for i in top_indices])

        if len(summary) > max_length:
            summary = summary[:max_length] + "..."

        return summary

    def process_video(
        self,
        url: str,
        model: str = "base",
        api_key: str = None,
        llm_base_url: str = "https://api.openai.com/v1",
        llm_model: str = "gpt-3.5-turbo"
    ) -> dict:
        """
        完整处理一个B站视频

        Args:
            url: B站视频URL
            model: Whisper模型大小
            api_key: LLM API密钥（可选）
            llm_base_url: LLM API基础URL
            llm_model: LLM模型名称

        Returns:
            处理结果字典
        """
        try:
            # 第一步：下载视频
            video_path, video_title = self.download_video(url)

            # 第二步：提取音频
            audio_path = self.extract_audio(video_path, video_title)

            # 第三步：转录音频
            transcript = self.transcribe_audio(audio_path, video_title, model)

            # 第四步：生成总结
            summary = self.summarize_text(
                transcript,
                api_key,
                llm_base_url=llm_base_url,
                llm_model=llm_model
            )

            # 保存结果
            result = {
                "title": video_title,
                "url": url,
                "transcript_length": len(transcript),
                "summary_length": len(summary),
                "transcript": transcript[:500],  # 只保存前500字
                "summary": summary
            }

            # 保存到JSON文件
            result_path = self.summaries_dir / f"{video_title}_result.json"
            with open(result_path, 'w', encoding='utf-8') as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

            logger.info(f"视频处理完成: {result_path}")
            return result

        except Exception as e:
            logger.error(f"处理失败: {e}")
            raise

    def _cleanup_cache(self):
        """清理缓存文件（删除音频文件）"""
        try:
            logger.info("清理缓存文件...")
            # 删除downloads文件夹中的音频和视频文件
            for file_path in self.downloads_dir.glob("*.*"):
                try:
                    file_path.unlink()
                    logger.info(f"已删除: {file_path.name}")
                except Exception as e:
                    logger.warning(f"删除文件失败 {file_path.name}: {e}")
            logger.info("缓存清理完成")
        except Exception as e:
            logger.warning(f"清理缓存失败: {e}")

    @staticmethod
    def _has_cuda() -> bool:
        """检查是否有CUDA支持"""
        try:
            import torch
            return torch.cuda.is_available()
        except:
            return False


def main():
    """命令行入口"""
    import argparse

    parser = argparse.ArgumentParser(
        description="B站视频快速总结工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python bili_whisper.py https://www.bilibili.com/video/BV1xx411c7mD
  python bili_whisper.py https://www.bilibili.com/video/BV1xx411c7mD --model small --api-key sk-xxx
        """
    )

    parser.add_argument("url", help="B站视频链接")
    parser.add_argument("--model", default="base",
                       choices=["tiny", "base", "small", "medium", "large"],
                       help="Whisper模型大小 (default: base)")
    parser.add_argument("--api-key", help="OpenAI API密钥（用于更好的总结）")
    parser.add_argument("--output-dir", default="outputs",
                       help="输出目录 (default: outputs)")

    args = parser.parse_args()

    # 从环境变量读取API密钥（如果没有提供）
    if not args.api_key:
        args.api_key = os.getenv("OPENAI_API_KEY")

    whisper = BiliWhisper(args.output_dir)
    result = whisper.process_video(args.url, args.model, args.api_key)

    print("\n" + "="*60)
    print(f"视频标题: {result['title']}")
    print(f"视频链接: {result['url']}")
    print("="*60)
    print(f"\n【摘要】\n{result['summary']}\n")
    print("="*60)
    print(f"转录文本: {result['transcript_length']} 字")
    print(f"完整结果已保存到: outputs/summaries/{result['title']}_result.json")
    print("="*60)


if __name__ == "__main__":
    main()
