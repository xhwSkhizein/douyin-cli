# douyin-cli

抖音视频下载 CLI 工具，支持视频、音频、封面下载。

> ⚠️ **仅供学习研究使用，请勿用于非法用途。**

## 免责声明

本项目仅用于技术研究、学习交流与个人数据管理。请在合法合规前提下使用：

- 不得用于侵犯他人隐私、版权或其他合法权益
- 不得用于任何违法违规用途
- 使用者应自行承担因使用本项目产生的全部风险与责任
- 如平台规则、接口策略变更导致功能失效，属于正常技术风险

## 功能特性

- ✅ 抖音链接自动解析
- ✅ 无水印视频下载
- ✅ 音频下载
- ✅ 封面图片下载
- ✅ 自动重试 + 指数退避
- ✅ 进度条显示

## 安装

```bash
# 克隆项目
git clone https://github.com/xhwSkhizein/douyin-cli.git
cd douyin-cli

# 安装依赖
pip install -r requirements.txt
```

## 使用方法

```bash
# 下载视频
python douyin_cli.py "https://v.douyin.com/xxxx/"

# 下载音频
python douyin_cli.py "https://v.douyin.com/xxxx/" --mode audio

# 下载封面
python douyin_cli.py "https://v.douyin.com/xxxx/" --mode cover

# 指定保存目录
python douyin_cli.py "https://v.douyin.com/xxxx/" -o ~/Downloads

# 查看帮助
python douyin_cli.py --help
```

## 选项

| 参数 | 说明 |
|------|------|
| `url` | 抖音分享链接 |
| `-m, --mode` | 下载模式: video/audio/cover (默认: video) |
| `-o, --output-dir` | 保存目录 (默认: ~/Downloads) |
| `-r, --retries` | 最大重试次数 (默认: 3) |
| `-q, --quiet` | 安静模式 |

## 技术原理

本项目基于 [rathodpratham-dev/douyin_video_downloader](https://github.com/rathodpratham-dev/douyin_video_downloader) 实现。

核心原理：

1. **短链解析**: `v.douyin.com/xxx` → 完整 URL
2. **视频 ID 提取**: 从 URL 中解析出 video_id
3. **数据获取**:
   - 优先尝试公开 API（现在基本失效）
   - 降级到网页 HTML 解析（从 `window._ROUTER_DATA` 提取）
4. **无水印转换**: 把 `playwm` 替换成 `play`

## 项目结构

```
douyin-cli/
├── douyin_cli.py    # CLI 入口
├── downloader.py    # 核心下载逻辑
├── utils.py         # 工具函数
├── requirements.txt # Python 依赖
└── .gitignore
```

## License

MIT License - 仅供学习使用。
