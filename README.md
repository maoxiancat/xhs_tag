# xhs_tag

小红书推荐流笔记 **Tag 采集工具**。登录后遍历探索页热门笔记，提取正文中的话题标签，写入 CSV，方便统计近期热门 tag 出现次数。

> 仅供个人学习与数据分析使用。请遵守 [小红书用户协议](https://www.xiaohongshu.com) 与当地法律法规，控制请求频率，不要用于商业或大规模采集。

## 功能

- 手机号 + 短信验证码登录（Selenium 打开 Chrome）
- 从探索页推荐流抓取当前可见笔记
- 解析笔记详情页中的 `#话题标签`
- 将 tag 追加写入 `文章存放处/tag.csv`，一行一个
- 抓完一轮后刷新页面，可重复执行以扩大样本量

代码里还留有下载封面图、标题、正文、视频的注释实现，需要时再自行打开。

## 环境要求

- Python 3.8+
- Google Chrome
- ChromeDriver（Selenium 4 一般会自动匹配；若失败请自行安装并加入 PATH）

依赖：

```text
selenium
requests
```

## 安装

```bash
git clone https://github.com/maoxiancat/xhs_tag.git
cd xhs_tag/xhs_tag
pip install selenium requests
```

## 使用

在 `xhs_tag/xhs_tag` 目录下运行：

```bash
python test.py
```

按提示操作：

1. 输入登录用的 **手机号**
2. 输入浏览器 **Cookie**（当前主流程采集 tag 可不填；下载视频时需要）
3. 在终端输入短信 **验证码** 并回车
4. 脚本会自动打开笔记、抽取 tag、写 CSV，并多次刷新推荐流继续采集

`test.py` 里连续调用了多次 `getAllEssay()`。想少抓或少刷新，改调用次数即可。

### Cookie 怎么拿

1. 浏览器登录 [xiaohongshu.com](https://www.xiaohongshu.com)
2. 打开开发者工具 → Network，刷新页面
3. 点任意请求，把 Request Headers 里的 `Cookie` 整段复制下来

## 项目结构

```text
xhs_tag/
├── README.md
└── xhs_tag/
    ├── selffunction.py    # 登录、解析笔记、提取 tag
    ├── test.py            # 入口：登录后循环采集
    └── 文章存放处/
        └── tag.csv        # 输出：每行一个 tag
```

主要函数：

| 函数 | 作用 |
| --- | --- |
| `login()` | 打开登录页，填写手机号与验证码 |
| `getEssay(url, name)` | 打开单篇笔记，用正则抽出 `#hash-tag` |
| `getAllEssay()` | 遍历当前页 `note-item`，逐篇采集后刷新 |
| `sanitize_filename()` | 清理标题中的非法文件名字符 |

## 输出示例

`文章存放处/tag.csv`：

```text
恋爱危机
分手复合
毕业季
小众旅行地
西湖拍照
```

同一个 tag 可能出现多次，这是有意保留的：用 Excel、Python 或 `sort | uniq -c` 就能统计热度。

```python
from collections import Counter

with open("文章存放处/tag.csv", encoding="utf-8") as f:
    tags = [line.strip() for line in f if line.strip()]

for tag, count in Counter(tags).most_common(20):
    print(f"{tag}\t{count}")
```

## 注意事项

- 小红书前端改版后，页面 XPath / class / `data-v-*` 可能失效，需要对照最新 DOM 改 `selffunction.py` 里的选择器。
- 登录与验证码依赖真实浏览器，不要关 Chrome 窗口。
- 采集间隔已用 `time.sleep` 做了简单限速，请勿改成高频请求，以免触发风控。
- `tag.csv` 是追加写入（`mode='a'`），重复运行会继续往文件末尾加数据。
