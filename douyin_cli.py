#!/usr/bin/env python3
"""抖音下载器 CLI 工具"""

import argparse
import sys
from pathlib import Path

# 添加当前目录到 path
sys.path.insert(0, str(Path(__file__).parent))

from downloader import (
    ContentTypeValidationError,
    DouyinAPIError,
    DouyinDownloader,
    DownloadFailedError,
)
from utils import (
    DouyinDownloaderError,
    InvalidDouyinURLError,
    LinkResolutionError,
    VideoIdExtractionError,
    setup_logging,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="抖音视频下载器 - 支持视频/音频/封面下载",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  douyin-cli "https://v.douyin.com/xxxx/"
  douyin-cli "https://v.douyin.com/xxxx/" --mode video
  douyin-cli "https://v.douyin.com/xxxx/" --mode audio
  douyin-cli "https://v.douyin.com/xxxx/" --mode cover -o ~/Downloads
        """
    )
    parser.add_argument("url", nargs="?", help="抖音分享链接")
    parser.add_argument(
        "--mode", "-m",
        choices=["video", "audio", "cover"],
        default="video",
        help="下载模式: video=视频, audio=音频, cover=封面 (默认: video)",
    )
    parser.add_argument(
        "--output-dir", "-o",
        default="~/Downloads",
        help="下载保存目录 (默认: ~/Downloads)",
    )
    parser.add_argument(
        "--connect-timeout",
        type=int,
        default=10,
        help="连接超时秒数 (默认: 10)",
    )
    parser.add_argument(
        "--read-timeout",
        type=int,
        default=30,
        help="读取超时秒数 (默认: 30)",
    )
    parser.add_argument(
        "--retries", "-r",
        type=int,
        default=3,
        help="最大重试次数 (默认: 3)",
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="安静模式，不显示进度条",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="douyin-cli 1.0.0",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    # 处理路径
    output_dir = Path(args.output_dir).expanduser()
    
    # 获取 URL
    share_input = (args.url or input("请输入抖音链接: ")).strip()
    if not share_input:
        print("错误: 请提供抖音链接", file=sys.stderr)
        return 1

    # 设置日志
    logger = setup_logging(logger_name="douyin-cli")

    # 创建下载器
    downloader = DouyinDownloader(
        output_dir=output_dir,
        timeout=(args.connect_timeout, args.read_timeout),
        max_retries=args.retries,
        backoff_factor=1.0,
        logger=logger,
    )

    try:
        result = downloader.download_from_share_url(
            share_input=share_input,
            mode=args.mode,
            show_progress=not args.quiet,
        )
    except (
        InvalidDouyinURLError,
        LinkResolutionError,
        VideoIdExtractionError,
        DouyinAPIError,
        DownloadFailedError,
        ContentTypeValidationError,
        DouyinDownloaderError,
    ) as exc:
        logger.error("下载失败: %s", exc)
        print(f"错误: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:
        logger.exception("未知错误: %s", exc)
        print(f"未知错误: {exc}", file=sys.stderr)
        return 1
    finally:
        downloader.close()

    # 输出结果
    print(f"\n✅ 下载完成!")
    print(f"   视频ID: {result.video_id}")
    print(f"   标题: {result.title[:50]}..." if len(result.title) > 50 else f"   标题: {result.title}")
    print(f"   保存路径: {result.file_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
