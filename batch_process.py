"""
批量处理B站视频的脚本
"""

import json
from pathlib import Path
from typing import List
from bili_whisper import BiliWhisper
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class BatchProcessor:
    """批量处理视频"""

    def __init__(self, output_dir: str = "outputs"):
        self.whisper = BiliWhisper(output_dir)
        self.results = []

    def process_urls_from_file(self, file_path: str, model: str = "base", api_key: str = None):
        """
        从文件中读取URL并批量处理

        文件格式: 每行一个URL

        Args:
            file_path: 包含URL的文本文件路径
            model: Whisper模型
            api_key: OpenAI API密钥
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip()]

        logger.info(f"找到 {len(urls)} 个URL")
        self.process_urls(urls, model, api_key)

    def process_urls(self, urls: List[str], model: str = "base", api_key: str = None):
        """
        处理URL列表

        Args:
            urls: URL列表
            model: Whisper模型
            api_key: OpenAI API密钥
        """
        for i, url in enumerate(urls, 1):
            try:
                logger.info(f"处理 [{i}/{len(urls)}]: {url}")
                result = self.whisper.process_video(url, model, api_key)
                self.results.append(result)
                logger.info(f"✓ 成功: {result['title']}")
            except Exception as e:
                logger.error(f"✗ 失败: {e}")
                self.results.append({
                    "url": url,
                    "error": str(e),
                    "status": "failed"
                })

    def save_report(self, output_path: str = "batch_report.json"):
        """保存处理报告"""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.results, f, ensure_ascii=False, indent=2)
        logger.info(f"报告已保存: {output_path}")

    def print_summary(self):
        """打印摘要"""
        successful = [r for r in self.results if "summary" in r]
        failed = [r for r in self.results if r.get("status") == "failed"]

        print("\n" + "="*60)
        print("【批处理完成】")
        print(f"总数: {len(self.results)}")
        print(f"成功: {len(successful)}")
        print(f"失败: {len(failed)}")
        print("="*60)

        if successful:
            print("\n【成功列表】")
            for r in successful:
                print(f"  ✓ {r['title']}")

        if failed:
            print("\n【失败列表】")
            for r in failed:
                print(f"  ✗ {r['url']}: {r.get('error', '未知错误')}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: python batch_process.py <url_file> [--model base|small] [--api-key xxx]")
        print("\n示例:")
        print("  python batch_process.py urls.txt")
        print("  python batch_process.py urls.txt --model small")
        sys.exit(1)

    file_path = sys.argv[1]
    model = "base"
    api_key = None

    # 解析命令行参数
    for i in range(2, len(sys.argv)):
        if sys.argv[i] == "--model" and i + 1 < len(sys.argv):
            model = sys.argv[i + 1]
        elif sys.argv[i] == "--api-key" and i + 1 < len(sys.argv):
            api_key = sys.argv[i + 1]

    processor = BatchProcessor()
    processor.process_urls_from_file(file_path, model, api_key)
    processor.print_summary()
    processor.save_report()
