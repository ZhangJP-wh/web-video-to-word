# 网页音视频转文字稿（由千问提供语音识别支持）

## 先安装：电脑小白从这里开始

你不需要学编程。最省事的方式是把仓库链接交给**自己电脑上能操作终端和文件的 AI Agent**，让它完成安装；普通聊天窗口只有文字回复，不能代替你操作电脑。

| 你的电脑 | 安装入口 | 验证状态 |
| --- | --- | --- |
| Apple 芯片 Mac（M1/M2/M3/M4 等） | 首次安装.command / bash install.sh | 已在现有 Mac 实测安装和启动 |
| Windows 11，64位 x64（常见 Intel/AMD PC） | install-windows.cmd / install-windows.ps1 | GitHub Windows runner 完整安装/启动验收通过；尚未在全新实体 Windows 11 电脑实测 |
| Intel Mac、Windows 10、Windows ARM/32位、WSL/Linux | 暂无 | 暂不支持自动安装 |

### 方法一：把这一段复制给你电脑上的 Agent（推荐）

> 请把 https://github.com/ZhangJP-wh/web-video-to-word 安装到我的电脑固定目录。先读 README 和安装源码，确认系统支持。Mac 运行 `bash install.sh --open`；Windows x64 运行 `powershell -NoProfile -File .\install-windows.ps1 -Open`。自动安装缺失环境、依赖和 Chromium，运行全部测试和 pip check，启动服务并检查 /health。系统授权/密码及千问登录/验证码让我本人处理。不关闭系统安全、脚本策略或 TLS 校验，不读取日常浏览器 Cookie，不安装本地 ASR，不上传私人资料。失败时按指南修复后重跑；Windows 脚本策略阻止时改用文档的手动 Python 兜底。

**你要做的只有：**把这段话交给 Agent，等待下载和验收，按需确认系统安装授权，最后本人登录千问。Windows 环境齐全时可以接近一键完成；缺环境时使用 WinGet 安装，安装许可和必要的系统授权仍可能需要本人确认。

### 方法二：没有 Agent，自己点几下

1. 点击本页面上方绿色 **Code → Download ZIP**。
2. 下载后“解压缩/全部提取”到一个固定目录，例如 Windows 的 `C:\VideoToWord`，或 Mac 的用户文件夹。不要在压缩包内运行，不要放到受保护的系统目录，安装后不要移动目录。
3. **Mac：**双击 `首次安装.command`。**Windows：**双击 `install-windows.cmd`。保持网络连通，等待依赖、浏览器和测试完成。首次耗时取决于网速，没有固定分钟数。
4. 看到“服务启动及 /health 检查通过”并打开本机网页，即本机安装验收完成。默认地址为 **http://127.0.0.1:8767/**。该地址只在安装工具的这台电脑上使用。
5. 在网页标题旁点击蓝色 **“登录或打开千问”**，在专用窗口中本人登录，处理验证码，完成后关闭登录窗口。Agent 不需要你的密码或 Cookie。
6. 选择一个你有权处理的短音视频文件，或粘贴视频链接，点击橙色 **“开始生成文稿”**。Word 保存到用户“下载”文件夹中的“网页音视频转文字稿（由千问提供语音识别支持）”。
7. 下次使用：Mac 双击 `启动工具.command`；Windows 双击 `start-windows.cmd`。重启电脑后要重新启动工具；Windows 当前不自动设置开机启动。

Windows 版本支持范围依据 [Playwright 官方系统要求](https://playwright.dev/python/docs/intro#system-requirements)。Windows Server 2019+ 可用于自动化验收；普通用户优先使用 Windows 11 x64。

### Windows：缺环境、被阻止或安装失败怎么办

- **缺 Python/Node：**入口自动检测 Python 3.12 x64 和 Node.js 22+ x64；使用已有 WinGet 从明确的 `winget` 来源安装 `Python.Python.3.12`（当前用户）与 `OpenJS.NodeJS.LTS`。不安装本地语音模型。授权提示或安装许可由本人处理。
- **没有 WinGet：**到 [Python 3.12.10 官方页面](https://www.python.org/downloads/release/python-31210/) 下载 **Windows installer (64-bit)**，安装时勾选“Add python.exe to PATH”；到 [Node.js 官方页面](https://nodejs.org/en/download) 安装 **22+ LTS Windows x64**。重新打开终端，再重跑安装入口。
- **提示不允许运行 PowerShell 脚本：**不要运行 `Set-ExecutionPolicy`、`-ExecutionPolicy Bypass` 或关闭安全软件。环境安装好后，在项目文件夹地址栏输入 `cmd` 回车，在命令提示符粘贴 `py -3.12 -X utf8 install.py --open`，直接走 Python 兜底。如果 `py` 不存在，改用已安装 Python 3.12 的完整路径。公司电脑的策略限制需由本人联系管理员。
- **WinGet 安装成功但仍提示找不到环境：**关闭终端，重新打开后重跑入口；脚本也会刷新常见 PATH。
- **端口已占用：**Agent 可用 `powershell -NoProfile -File .\install-windows.ps1 -Port 8768 -Open`，以后使用 `start-windows.cmd -Port 8768`。入口不强制停止其他软件。
- **下载失败：**先恢复网络，再重跑入口。完整报错在终端；服务日志 `work/app.log` 仅在本机查看，不公开上传。
- **不要双击 Mac 的 .command 文件：**Windows 使用上面的 .cmd / .ps1 或 Python 入口。无需 WSL、Git Bash 或开发者模式。

### Mac：环境缺失和手动兜底

优先支持原生 Apple Silicon Mac、Python 3.12、arm64 Node.js 22+。Intel Mac 和 Rosetta 终端不支持 Mac 安装入口；Windows 使用上面的独立入口。首次下载需要网络；尚未在另一台全新 Mac 完成从零安装实测。

### 自己安装

1. 点击 **Code → Download ZIP**，解压到固定位置。不要从压缩包内部运行，也不要在安装后移动目录。
2. 双击“首次安装.command”（同 `bash install.sh --open`）。若 Gatekeeper 阻止，在 Finder 对信任的文件右键打开并遵循系统提示，不关闭系统安全保护。
3. 安装器自动检查 macOS/arm64、Python 3.12、Node.js 22+；若已有 `/opt/homebrew/bin/brew`，使用它安装缺失环境，不使用 sudo。Homebrew 自身报错时按其输出处理，再重跑入口。
4. 没有 Homebrew 且缺环境时，安装器一次给出一个明确的“下一步”：安装官方 Python 3.12 macOS universal2 包，或 Node.js 22+ LTS macOS ARM64 包，然后重跑。必要的安装包系统授权由本人完成，不自动安装 Homebrew。
5. 验收完成后网页会打开。点击“登录或打开千问”，本人完成登录/验证码。健康检查只验证本机服务，不能证明千问登录有效或云端转写成功。

入口依次创建/修复 `.venv`（损坏环境重命名为 `.venv.backup-*`，不删除资料）、安装 requirements、pip check、安装 Playwright Chromium、真实启动一次无登录的 Chromium、运行全部测试，再后台启动服务并等待最多30秒验证 `/health`。任何步骤失败都会停止，不报告安装成功。可重复运行；不会停止其他进程或覆盖其他副本的服务。端口占用时使用 `bash install.sh --port 8768 --open`，今后以同端口启动。

常用命令：

```bash
bash install.sh                 # 安装、验收并启动，适合无交互 Agent
bash install.sh --no-start      # 安装和验收，不启动
bash install.sh --start-only --open  # 启动已安装工具并验证；不重新安装依赖
```

双击“启动工具.command”使用默认8767端口。自动登录 Mac 后启动仍为自选功能：双击“启用自动启动.command”，不是首次安装必需步骤。

### 手动兜底和故障处理

可自行安装 [Python 3.12 universal2](https://www.python.org/downloads/release/python-31210/) 和 [Node.js 22+ LTS ARM64](https://nodejs.org/en/download)，然后执行 `python3.12 install.py --open`。安装器使用 macOS 系统证书，保持 HTTPS 验证；若官方 Python 的证书未配置，可运行 Applications/Python 3.12/Install Certificates.command 后重试。已有 Node 的终端 PATH 必须能找到它；`install.sh` 自动加入常见官方及 Homebrew 路径。

安装失败保留终端具体报错；网络下载中断后重跑入口。服务失败时仅在本机查看 `work/app.log`，不要公开上传可能包含任务信息的日志。损坏 venv 的备份可在确认新环境正常后由本人清理。不要删除 `work`，其中有任务和千问专用登录资料。

更新前先停止当前服务（自动启动版本先运行“停用自动启动.command”），备份自己的 work 资料，再更新源码并重跑安装器；需要时重新启用自动启动。朋友电脑不会因 GitHub 更新自动升级。其他副本占用端口时，安装器拒绝复用，不强制关闭。

### 什么算安装完成，什么仍要本人操作

安装器自动检查系统与版本，创建或修复 venv，安装 requirements 和 Playwright Chromium，真实启动一次无登录浏览器，运行全部测试与 pip check，后台启动服务并验证 `/health` 的安装目录及仅 qianwen 引擎。任何一步失败都会停止，不会假报成功。

千问登录/验证码、系统授权，以及 Windows 安装包可能要求的许可确认仍由本人处理。健康检查不代表千问已登录，也不代表一次真实云端转写成功。文件锁、进程管理、FFmpeg 和“打开文档所在位置”已增加 Windows 兼容；自动启动的 launchd 命令仍只适用于 Mac。


## 工具说明


粘贴视频网页链接，工具在本机下载音轨并生成 Word。YouTube 和 X 把音频交给 Gemini 做逐字识别；其他网站上传到已登录的千问。不安装或使用本地语音模型。

## 使用流程

1. 首次安装后，双击“配置千问登录.command”，在专用窗口登录千问，返回终端按回车。
2. 双击“启动工具.command”，打开终端给出的本机网页地址。公开安装版默认为 http://127.0.0.1:8767/。
3. 可点击或拖拽本地音视频文件到上传入口（每次一个，最大6GB），或粘贴视频页面链接，点击橙色“开始生成文稿”。YouTube 和 X 会自动改用 Gemini；哔哩哔哩等其他网站，以及本地文件，仍走千问。任务添加成功后链接框自动清空，可继续粘贴下一条；提交失败时保留链接。链接输入框关闭浏览器历史自动填充。
4. 稍后回来查看文稿，或点击“打开文档所在位置”。任务记录最新的排在最上面。

本地文件与链接共用橙色“开始生成文稿”按钮，选择文件会清空链接，输入链接会取消文件选择。上传仅复制文件，完成后清理工具副本，不删除用户原文件。千问登录、原文、发言人和时间戳设置沿用现有流程。每份 Word 第一行保留原视频网页链接（本地上传则注明来源文件名），按视频标题或本地文件名命名，包含全部识别原文、时间戳和发言人信息。显著提示：

> 本文稿内容为语音模型识别结果，需要注意：可能有错别字和识别不准确之处。

所有文稿直接保存在 `~/Downloads/网页音视频转文字稿（由千问提供语音识别支持）/`，不建立任务二级文件夹。完成文档结构和内容完整性检查后，原下载媒体移入废纸篓，临时音轨清理。程序检查不代表人工确认识别准确率。Word 已生成的任务可以另做“快速总结”，见下文；没有配置总结 API 时不会生成总结。

## YouTube 和 X 使用 Gemini

YouTube 和 X 的链接会自动改用 Gemini 做语音识别。YouTube 包括 youtube.com、youtu.be、短视频和嵌入页这些常见链接。X 包括 x.com 和 twitter.com 上常见的视频帖链接。哔哩哔哩、抖音和其他网站，以及在本机选择的音视频文件，仍然走原来的千问流程。

这两类链接都会先在本机下载音视频，抽出音频，再把音频交给 Gemini 的专用转写模型 `gemini-transcribe-1`。这样得到的是完整原文，并带上每段的起止时间。大约 15 分钟以内，文稿还会区分发言人。超过大约 15 分钟时，原文和时间戳仍然完整，发言人可以不再分开。Word 和千问结果用同一种写法：第一行是来源链接，里面有同样的准确性提示、时间戳和识别原文。Word 检查通过之后，下载的媒体才移入废纸篓，临时音频才会删除。

Gemini 失败时，页面直接写出失败原因。工具不会自动改回千问。还没有填写 Gemini 密钥时，YouTube 或 X 的任务会直接失败，并提示到顶部「API接入」填写 Gemini，也不会改走千问。

Gemini 密钥填在顶部「API接入」打开的填写区里，单独一栏，标题是「Gemini 语音识别」。它和上面的「总结 API」（地址、密钥、模型）分开。填写区的位置和开关不变，也不会挪到总结正文下面。密钥框按密码方式遮住。保存后页面只显示「已保存密钥」，不再显示完整密钥。密钥框留空再保存，表示不修改已经保存的密钥。密钥只写在本机的 `gemini-api.local.json`，这个文件已在 `.gitignore` 中，不要提交。也可以设置环境变量 `GEMINI_API_KEY`，它优先于本机文件。

## 快速总结

Word 已经生成的任务，在“Word 已生成，可以查看”这几个字的紧右边有“快速总结”按钮，同一行，中间只留一小段间距。旁边还没有有内容的同名 Markdown 时，按钮是天蓝色，写着“快速总结”。已经有这份总结时，按钮变成绿色“已总结”，绿色和“查看 Word 文稿”相同，点它只打开已保存的总结。这一篇的总结已经发给 API、结果还没回来时，按钮变成灰蓝色“正在总结”。请求失败又没有留下总结文件时，按钮回到天蓝色“快速总结”。短时间点开好几篇时，每张卡片各自显示自己的状态。文稿还在生成时没有这个按钮。第一次点击展开右侧总结；再点同一篇则收起；右边正显示另一篇时，点这一篇会换成这一篇的总结并保持展开。点“收起”也同样收起。展开后，左栏最宽只到标题文字的右端，也就是完整显示的两行“网页音视频转文字稿”和“（由千问提供语音识别支持）”的末尾。窗口再拉宽时，只加宽右边。窗口窄到放不下左栏这个宽度再加一个同样宽的右栏时，左右仍一样宽并一起变窄。收起后只留左边原来的一栏，不会空出半个右边。按钮上的字保持一行；一行放不下时，整个按钮换到下一行，字不会从按钮中间断开。右侧白色框的上缘与被总结的那张任务卡白色区域的上缘对齐。下缘按自己的内容往下展开，把填写项或总结全文显示完整；页面不够高时整页滚动，不在白框内部再裁切。还没有可显示的总结时，生成过程中显示“正在总结…”，完成后按 Markdown 排版显示标题、序号和列表。点“收起”可回到原来的宽度。

“查看 Word 文稿”在右侧同一栏打开文稿正文，不再跳到单独页面。这时右侧标题是“Word 文稿”，不显示“重新总结”。再点同一篇的“查看 Word 文稿”会收起；点另一篇会换成那一篇的文稿。正在看总结时点“查看 Word 文稿”会换成文稿，正在看文稿时点“快速总结”“已总结”或“正在总结”会换成总结。点“收起”会关掉整个右边。

总结写成与该 Word 完全同名的 `.md`，保存在同一个“下载/网页音视频转文字稿（由千问提供语音识别支持）”文件夹。再次点开时，如果这个文件已经有内容，就直接显示它，不再请求总结 API，也不把它当成 API 已经接通。文件不存在，或文件是空的，才会请求 API 并保存。同一页里来回切换时，先马上显示刚才看过的文字，再以文件夹里的文件为准；两边不一致就显示文件。总结详情最下面靠右有“重新总结”。点一下会再次请求 API，成功后覆盖右侧文字和同名 Markdown。这次请求失败时，原来的总结和文件都保留，并在按钮上方显示原因。

总结 API 在顶部“显示任务状态”右边的“API接入”里设置，总结正文里默认不出现填写框。同一填写区里还有单独的「Gemini 语音识别」，和总结 API 的地址、密钥、模型分开。位置和开关不变，填写区不会出现在总结正文下面。右边收起时点“API接入”，右侧只显示地址、密钥和模型。右边已经在看总结或 Word 时再点，填写区出现在窗口右上角、大标题右边的空白里，总结或 Word 仍留在下面原来的右侧内容区。总结正文和“已保存在 Word 同一文件夹”那一行之间有一根灰线。“重新总结”仍在总结页右下角。填写区已经打开时再点“API接入”，只收起填写区；如果右边只剩填写区，就收起整个右边。点“收起”会关掉总结、Word 和填写区。没有可用 API 时，总结页只提示去点“API接入”，不在正文里放表单。保存后写入本机 `summary-api.local.json`（已在 `.gitignore` 中，不要提交）。密钥框是密码框，保存后页面只显示“已保存密钥”，不再显示完整密钥。密钥框留空表示不修改已经保存的密钥。也可以设置环境变量 `SUMMARY_API_URL`、`SUMMARY_API_KEY`、`SUMMARY_API_MODEL`。环境变量优先于本页保存的值；如果被盖过，总结页会写明哪一项仍以环境变量为准。保存后会自动发一个很短的请求测试 API，不是整篇总结。测试通过，或一次真正请求 API 并成功的总结，填写表单仍留在原地，并同时显示“API连接正常”。只是打开已经保存的 Markdown，不会变成“API连接正常”。测试失败时，填写表单和失败原因一起显示。

默认请求是常见的对话补全格式：POST 到该地址，密钥放在 `Authorization: Bearer`，正文是 `messages`。系统提示词在 `summary_prompt.txt`，要求在尽量不遗漏要点的前提下，用提纲或带序号的段落总结，并且只返回 Markdown。返回内容取 `choices[0].message.content`。如果服务的请求或返回形状不同，只改 `summary_api.py` 里的 `request_summary` 和 `parse_summary`。

Mac 独立窗口需要已经包含窗口加宽的版本。网页会告诉窗口要加多宽；窗口向右加宽，并且不会超出屏幕。屏幕不够放两个原来那么宽的栏时，两栏一起变窄，仍然一样宽。普通浏览器标签页通常不允许网页改窗口大小，这时左右栏仍各占一半，页面可以横向滚动。

## 登录与删除

页面上有标题旁蓝色“登录或打开千问”按钮。识别任务检测到登录失效后显示需要重新登录；点击按钮登录、关闭登录窗口，再点击重试。空闲时不保证实时发现过期，也不会主动抢占屏幕。 首次使用会提示可能未登录；上传或确认上传失败时，在保留具体错误的同时提示可能未登录，建议点击“登录或打开千问”确认后重试。明确的存储或额度限制仍显示原原因，不误报为登录失效。

已完成任务的“删除任务并同步到千问”与“查看 Word 文稿”“打开文档所在位置”同排，不再提供重复下载按钮。每条任务的“删除任务并同步到千问”会停止该任务，将相关本机文件、已完成和未完成 Word、任务记录移入废纸篓；点击“删除任务并同步到千问”会删除对应千问记录，云端删除后无法恢复。删除结果逐项列出工具任务记录、本机文稿及任务文件、对应千问记录，每项成功显示绿色、失败显示红色；千问记录未找到而按成功处理时显示绿色并注明情况。绿色成功提示在卡片消失后显示3秒自动清空；红色失败提示保留；失败原因保留在任务卡片并随刷新显示。成功删除后任务卡片立即从工具列表消失，旧的刷新结果不会把卡片重新显示。云端删除失败则保留本机任务和文稿，提示原因后可重试；未上传的任务只清理本机。仅删除含本工具任务编号且唯一匹配的记录，千问未找到对应记录时仍清理本机，整体按成功处理，并明确注明未找到、未执行云端删除；多个匹配记录或页面/登录异常仍视为失败。模型和登录信息不会上传 GitHub。

后台启动识别进程失败会显示具体失败原因，不会一直停在排队状态；个别任务记录异常不会停止后续队列。

## 上传成功确认

只有千问页面显示本次文件名对应的记录后，才标记上传确认成功。点击确认不再被当作成功依据。等待记录最多2分钟，期间保存页面诊断。没有确认时停止并保留音频，不自动重复上传；需检查页面后再恢复。记录存在也不等于转写完成。

## 运行状态

状态对应实际步骤：下载、提取音频、准备上传音频、连接千问、上传、等待千问结果、导出原文、生成并检查 Word、清理媒体、完成。YouTube 和 X 在提取音频之后显示交给 Gemini、等待 Gemini 识别。没有千问内部进度数据时，只显示等待结果，不断言云端正在识别。Word 生成后清理结束或记录清理错误，才显示完成。

## 故障恢复加固

页面加载超时会自动重试，最多3次；复用已经提交的千问任务和保存的文稿链接，不重复上传。登录失效立即提示用户，不自动反复尝试登录。导出菜单等待可见及选项完整后才操作。加载异常保留媒体和页面诊断，文稿验证失败不清理源文件。工具会显示千问页面明确可见的错误提示（如上传失败、额度不足、服务异常），保留文件供重试；未明确报错时不推断原因。千问提示云端存储已满时立即停止并保留本机音频；请用户自行清理千问记录后重试，同步删除按钮可清理对应云端记录。自动恢复不能保证第三方改版、网络中断或服务限额永不影响任务。

## HTTPS 证书

下载依赖 certifi 的可信证书。已将 certifi 列为必需组件并保留，清理旧模型时不会移除；不关闭 HTTPS 证书校验。若下载出现 CERTIFICATE_VERIFY_FAILED，请在项目中执行 `.venv/bin/python -m pip install -r requirements.txt` 恢复依赖后重试。

## 抖音链接

精选页中包含数字 modal_id 的链接会转换成 /video/视频编号 供下载器使用，Word 保留用户原链接。抖音仍可能要求有效浏览器 Cookie 并拒绝自动下载；转换链接不保证成功。当前页面没有抖音登录配置，不读取日常浏览器 Cookie，不绕过访问限制。

## 无声视频

下载文件如果没有音轨，不能做语音识别。工具明确提示并保留媒体；如果网页播放有声音，请提供有声音的版本。工具不会把画面上的文字当作语音识别结果。

## 限制与隐私

这是独立开源工具，“由千问提供支持”表示语音识别使用千问网页服务，不表示千问官方出品或合作授权。

其他网站的音频上传千问服务器。YouTube 和 X 的音频上传 Gemini。后台浏览器使用自己的本机登录目录，不读取用户日常浏览器 Cookie。Gemini 密钥只留在本机，不要放进仓库。千问页面改版、登录验证、服务额度、网络故障可能导致任务暂停。网页免费政策由服务方决定，本项目不保证永久免费或不限量。

当前按千问页面限制处理单文件：最长 6 小时、音频最大 500MB；超过限制会提示失败。上述两条是千问页面的限制。YouTube 和 X 改走 Gemini，不再套用这两条；Gemini 转写大约可到 8 小时，其中发言人区分大约只到 15 分钟。默认选择中英文自由说、不翻译、多人讨论，其他语言需要适配。下载能力由 [yt-dlp](https://github.com/yt-dlp/yt-dlp) 决定，不保证支持所有网页，不绕过付费或 DRM，请处理有权使用的媒体。

## 安装验收与验证范围

Windows 的 PowerShell 完整入口、Chromium 下载/启动、全部测试、pip check、服务健康检查和重复启动已经通过 [GitHub 自动化验收](https://github.com/ZhangJP-wh/web-video-to-word/actions/runs/37684113530)。runner 预置了 Python/Node，因此 WinGet 缺环境安装、本人登录千问和实体新电脑安装不属于这次自动化验收。

安装入口运行 `test_reader test_app test_qianwen test_task_controls test_install test_runtime_compat test_summary test_gemini` 全部测试及 pip check。安装器回归覆盖错误架构/Node版本、损坏环境保留与修复、符号链接保护、依赖失败中止、错误服务身份拒绝和正确服务复用。千问单元测试使用模拟结果，不调用用户账号。Gemini 相关测试使用模拟响应，不调用真实接口，也不使用真实密钥。

需要验证云端完整流程时，由用户提供获授权的短音频，本人登录后检查千问原文、Word、来源链接、提示、发言人、时间戳及媒体清理。此项涉及用户内容，不属于安装器自动测试。不得把任务记录、个人文稿、音视频、work、.venv、Cookie 或缓存提交仓库。

本次具体验证结果见 `验证记录.json`。另一台全新 Mac、全新实体 Windows 电脑、官方安装包授权、WinGet 和 Homebrew 缺环境安装分支仍需要独立实测，不能承诺所有新电脑无人干预安装。

## 主要文件

`app.py` 网页服务；`reader.py` 下载与 Word；`qianwen_browser.py` 千问后台浏览器；`gemini_transcribe.py` YouTube 和 X 的 Gemini 转写；`summary_api.py` 快速总结接口；`task_controls.py` 删除任务；`install.sh` 统一环境入口；`install.py` 安装和健康验收；`requirements.txt` 依赖；`INSTALL_GUIDE.md` 含完整源码的安装指南。

自包含安装指南由 `tools/build_guides.py` 从公开源码重建，Markdown 和 Word 同步维护。

本项目采用 MIT 许可证，第三方组件遵循各自许可证。

失败或需要重新登录的任务提供黄色背景、深色文字的“重试任务”按钮。

页面声明浅色 color-scheme，仅影响本页面；独立 Chrome 应用窗口的原生右键菜单仍需实际确认，不保证由网页样式控制。

删除操作采用持久化后台队列：千问浏览器被识别或登录占用时显示等待、空闲后自动执行；关闭页面不取消，服务重启后恢复。重复点击不重复排队；新识别任务让待删除操作优先。等待超过6小时或真实错误时明确提示失败并保留文件。已有运行服务需加载本次更新后生效。

### 千问多页面与登录提示
后台共用一个专用 Chromium 浏览器和登录资料，每个操作使用独立页面，最多两个转写任务并行；删除使用另一个后台页面，同一任务先停止再删除。千问自身的配额和并发限制仍会如实显示。登录状态每分钟检查，验证成功显示“已登录千问”，失效显示“需登录千问”并弹窗提醒；无法验证显示“正在验证登录”。登录窗口需要在当前浏览器操作结束后打开。首次启用请运行“加载本次更新.command”。

更新前已启动的旧任务会继续使用旧浏览器连接；等待其结束后再打开登录窗口。占用、验证失败和未登录会分别提示，不把浏览器占用误报为安装环境错误。本机浏览器控制连接不经过网络代理。

### 查看后台状态与旧版切换
标题旁的湖蓝色“显示任务状态”按钮打开只读状态窗口，显示任务阶段、错误、记录更新时间、登录状态和共享浏览器实际页面截图，每3秒刷新。关闭窗口不停止任务。没有页面截图时明确说明，更新时间不是转写进度。旧版本任务占用浏览器时，可运行“修复浏览器占用并加载更新.command”：核实并停止占用本工具浏览器的旧 reader，保留本地媒体和千问提交记录，再恢复任务；不删除或重置登录资料。切换后需实测千问任务恢复。

B站下载兼容：可选播放接口仅返回访问验证凭据时，保留公开网页已有的播放地址；不会绕过登录、付费或观看权限。网页本身也没有地址时，明确提示下载失败，尚未上传千问。

补充下载重试：B站播放接口只有验证信息时，有限重读公开播放器网页，核对 cid 后提取已有媒体地址，避免误取其他分集。已验证两条失败样例的完整音频下载和解码；这不代表千问转写已完成。

千问Word导出：共享浏览器下载被取消时，使用该次导出事件的原始URL，在同一已登录页面读取文件；验证Word结构后保存。重试复用已保存的千问文稿链接，避免重复上传。

### 固定任务编号与文稿排序
任务按添加顺序分配永久递增编号，标题及Word文件名显示“1 - 视频标题”。删除留空号，重试保留原编号；新任务继续递增，不复用编号。工具列表和Mac文稿文件夹均按编号倒序（Finder按名称倒序，自然数字排序）；尚未完成任务没有Word文件，所以文件夹只包含列表的已完成部分。编号账本位于私人work目录，勿删除以免丢失连续编号。现有任务按添加时间补编号。用户手动切换Finder排序会影响显示，可重新选择名称倒序。

工具Logo采用蓝色圆角底板、红色播放符号与黄色便签图案；网页标题左侧和Mac独立应用Dock共用该图案。更新Mac图标后退出并重新打开独立应用即可加载，后台任务继续运行。

最新图标原始包：[MacAppIcon.zip](icons/MacAppIcon.zip)，包含 macOS ICNS 与各尺寸 PNG。网页标志高度为标题字号的 2.5 倍（以蓝色图案的可见边缘为准，补偿透明留白与阴影），与标题第一行底部对齐；登录状态和显示任务状态按钮位于第二行。

千问 Word 导出下载会先校验 ZIP 完整性和正文，空文件不算下载成功。下载连接失败或文件不完整时自动重试（最多三次），复用已有云端文稿，不重新上传音频；失败保留本机媒体。

超过50MB的音频改由同一电脑上的浏览器直接选择文件路径，仍遵守千问500MB和6小时限制。YouTube访问验证与千问登录分别提示；匿名下载器未必能复用普通浏览器验证，可使用本地文件入口。

YouTube要求登录或人机验证时，会打开隔离的专用浏览器窗口。本人完成验证后关闭该窗口，工具用该窗口的会话重试一次；15分钟未完成则保留任务。不会读取日常浏览器Cookie，验证不保证YouTube允许后台下载。专用资料位于私人work目录，不应公开。

YouTube人工登录窗口使用已安装的正式版Chrome直接启动，不由Playwright控制，也不启用调试接口。专用配置与日常Chrome隔离；完成后关闭专用窗口，后台仅读取该专用配置的Cookie。系统可能要求授权访问Chrome加密凭据；登录成功仍不保证YouTube允许下载。

等待YouTube人工验证时，任务卡显示“已关闭验证弹窗，重新开始任务”。完成验证并关闭专用窗口后点击它，通知原任务继续，不重复排队；Chrome仍有后台进程时也可确认。

新上传千问的音频以固定任务序号和标题命名，例如“52 - 标题”，与工具任务列表及Word文件保持一致。重试和删除不会改变序号；已经上传的旧云端记录保留原名称和删除匹配信息，不重新上传。

YouTube 登录或人机验证由所有任务共用一个专用 Chrome 窗口及登录目录。等待中的任务共用验证结果，完成后 10 分钟内不会重复弹窗；后续下载优先复用已保存的登录状态。任意等待任务上的手动确认按钮可通知所有等待任务继续。专用登录目录仅在本机 work/ 内，禁止上传或分享。网站仍可能再次要求验证。更新后请先完成并关闭旧验证窗口，再运行“加载本次更新.command”；已失败的任务可以重试。

新任务生成 Word 后，会先确认文件已保存到目标文件夹，并通过结构、完整内容和文件校验，再自动删除对应的千问云端记录。仅定位本任务的上传记录；保存或校验失败时不删除。云端清理失败不影响已生成的 Word，任务卡片显示清理状态。此规则用于更新后完成的任务，不批量删除此前完成的记录。

千问轮询会检查当前任务精确匹配记录的“任务失败”状态，确认失败后停止等待，并显示黄色“重新开始任务”按钮。重启会先清理对应失败云端记录，再使用保留的本机音频重新提交，保留原任务序号。检查发生在每轮等待中，页面网络延迟可能影响同步速度。

重启工具或刷新页面时，会检查未完成任务是否仍由后台运行或排队；失去执行进程的任务显示“任务已中断，进度已保留”，并在删除按钮旁提供黄色“重新开始任务”。不会把仍运行的任务误判为中断，仍在运行的任务不会重复提交。重启使用原任务和保存的进度；网络错误已明确失败的任务也提供同一重启按钮。

提交成功的接口直接返回已持久化的任务卡片信息与固定序号，页面立即显示卡片，不等待下一轮列表轮询。重复提交已完成链接会显示原记录并说明已完成，不再误报已加入队列。

新任务按完全相同的网页链接，或完全相同的上传文件名（含扩展名，区分大小写）检查重复；发现重复不建立新任务，红色加粗弹窗提示“当前任务有重复”及已有任务序号。已删除记录不参与检查；明确点击“重新开始任务”不受重复检查阻止。

重复检查还按平台视频 ID 匹配：YouTube 的 watch、youtu.be、shorts、embed、live 链接指向同一视频时，不受分享参数和播放起点影响，均视为重复。B 站标准视频链接忽略分享参数，但保留分 P，不同分 P 不视为重复。未知链接形式仍按完整链接比较，不仅凭标题判断。检查适用于已有本机任务记录，无需重新录入；原有完全相同文件名规则保持。

页面名称与 Word 目标文件夹统一为“网页音视频转文字稿（由千问提供语音识别支持）”。列表将未完成及失败任务置顶，各组内部仍按固定序号倒序；任务成功后自动回到完成任务的原序号位置，序号和文件名不重新编号。升级会保留已有文稿，并兼容之前的输出目录路径。

打开、刷新页面或重启工具时会执行一次自检，自动安排已有任务继续未完成步骤；30 秒内重复加载合并为一次自检。已通过完整性校验的 Word 不重复导出，只重试尚未完成的本机清理和千问记录清理；已保留文稿则从导出继续，其余任务使用保存的进度恢复。每次自检只安排一次重试，登录、验证或浏览器占用仍需按提示人工处理。

## 仅收到本文档：完整源码

AI Agent 可按 FILE 标记逐个提取文件，再核对文件校验.json；运行 `bash install.sh`。仅提取这里列出的公开源码，不迁移他人的登录资料。

### FILE: .gitignore
```text
.venv/
work/
outputs/
__pycache__/
*.pyc
.DS_Store
.env
.env.*
*cookie*
summary-api.local.json
gemini-api.local.json
*.log

.venv.backup-*/

# Local personal data and authentication state must never be published.
*.mp3
*.m4a
*.mp4
*.wav
*.webm
*.sqlite
*.sqlite3
*storage-state*

# Local personal data and authentication state must never be published.
*.mp3
*.m4a
*.mp4
*.wav
*.webm
*.sqlite
*.sqlite3
*storage-state*
```

### FILE: app.py
```text
"""Loopback-only background transcription and Word export."""
import os
import hashlib
import html
import json
import queue
import re
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, unquote, parse_qs

from runtime_compat import venv_python
from reader import ROOT, WORK, OUTPUT, LEGACY_OUTPUT, NOTICE, save_json, download_url

HOST = '127.0.0.1'
PORT = int(os.environ.get('VIDEO_READER_PORT', '8767'))
tasks = queue.Queue()
pending = set()
mutex = threading.Lock()
generations = {}
cancelled = set()
login_process = None
active_readers = {}
deletion_queue = None
deletion_queue_lock = threading.Lock()

def get_deletion_queue():
    global deletion_queue
    with deletion_queue_lock:
        if deletion_queue is None:
            from deletion_queue import DeletionQueue
            def failed(ident,error):
                folder=WORK/'jobs'/ident
                meta=json.loads((folder/'job.json').read_text()) if (folder/'job.json').exists() else {}
                report=deletion_report(False,meta.get('qianwen_delete_result','deleted' if meta.get('qianwen_cloud_deleted') else 'failed'),error)
                if folder.exists():
                    (folder/'.deleting').unlink(missing_ok=True)
                    save_json(folder/'delete-result.json',report)
                return report
            def stop_target(ident):
                from task_controls import reader_pids,stop_reader
                with mutex:
                    generation=generations.get(ident)
                    if generation:cancelled.add((ident,generation))
                    for pid in reader_pids(ROOT,WORK/'jobs'/ident):stop_reader(pid)
            deletion_queue=DeletionQueue(WORK,delete_task,failed,stop_target)
            deletion_queue.start()
        return deletion_queue


def document_path(ident):
    job = WORK / 'jobs' / ident
    meta = json.loads((job / 'job.json').read_text(encoding="utf-8"))
    path = Path(meta.get('document', '/nonexistent')).resolve()
    migrated = OUTPUT / path.name
    if path.parent in (OUTPUT.parent / '网页视频转文字稿（由千问提供语音识别支持）', OUTPUT.parent / '网页视频转语音识别文字稿（由千问提供支持）', OUTPUT.parent / '网页视频转语音文稿', OUTPUT.parent / '网页视频转语音识别文字稿') and migrated.is_file():
        path = migrated.resolve()
    if not any(root.resolve() in path.parents for root in (OUTPUT, LEGACY_OUTPUT, ROOT / 'outputs', OUTPUT.parent / '网页视频转文字稿（由千问提供语音识别支持）', OUTPUT.parent / '网页视频转语音识别文字稿（由千问提供支持）', OUTPUT.parent / '网页视频转语音文稿', OUTPUT.parent / '网页视频转语音识别文字稿')) or not path.is_file():
        raise ValueError('文档不存在')
    return path


def document_html(ident):
    """Readable HTML for one Word file: titles, headings, and paragraphs. No page chrome."""
    from docx import Document
    doc = Document(document_path(ident))
    parts = []
    for paragraph in doc.paragraphs:
        text = html.escape(paragraph.text)
        if paragraph.style.name == 'Title':
            parts.append(f'<h1>{text}</h1>')
        elif paragraph.style.name.startswith('Heading'):
            parts.append(f'<h2>{text}</h2>')
        elif paragraph.text == NOTICE:
            parts.append(f'<p class=notice>{text}</p>')
        else:
            parts.append(f'<p>{text}</p>')
    return ''.join(parts)


def preview_document(ident):
    body = document_html(ident)
    return ('''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>查看文稿</title>
<style>body{max-width:850px;margin:40px auto;padding:0 24px;font:18px/1.9 -apple-system,sans-serif;color:#24322d}p{white-space:pre-wrap;overflow-wrap:anywhere}a{color:#245441}h1{font-size:30px}.notice{background:#fff3cd;color:#9c0006;font-weight:bold;padding:16px;border-left:4px solid #b07800}</style>'''
            + f'<a href="/">返回任务列表</a> · <a href="/document/{ident}" download>下载 Word</a>'
            + '<main>' + body + '</main></html>').encode()


def reveal_document(ident):
    path = document_path(ident)
    if os.name == 'nt':
        os.startfile(str(path.parent))
        return
    result = subprocess.run(['/usr/bin/open', '-a', 'Finder', str(path.parent)],
                            capture_output=True, text=True, timeout=15)
    if result.returncode:
        raise ValueError('Mac 未能打开 Finder。请从 Finder 双击启动文件，在正常环境中重启网页服务后再试。')


def saved_summary_markdown(path):
    """Sibling Markdown with the same base name. Missing or blank files are not a summary."""
    target = Path(path).with_suffix('.md')
    if not target.is_file():
        return None
    text = target.read_text(encoding='utf-8')
    if not text.strip():
        return None
    return text


def summarize_job(ident, force=False):
    """Show the saved sibling Markdown, or call the summary API when that file is missing, empty, or a new summary was requested."""
    from summary_api import markdown_to_html, summarize_document
    path = document_path(ident)
    target = path.with_suffix('.md')
    if not force:
        existing = saved_summary_markdown(path)
        if existing is not None:
            return {'ok': True, 'markdown': existing, 'html': markdown_to_html(existing),
                    'filename': target.name, 'saved': True, 'save_error': '', 'from_file': True}
    markdown = summarize_document(path)
    saved = True
    save_error = ''
    try:
        text = markdown if markdown.endswith('\n') else markdown + '\n'
        partial = target.with_name(target.name + '.partial')
        partial.write_text(text, encoding='utf-8')
        partial.replace(target)
    except OSError:
        saved = False
        save_error = '总结已生成，但未能写入 Markdown 文件。'
    return {'ok': True, 'markdown': markdown, 'html': markdown_to_html(markdown),
            'filename': target.name, 'saved': saved, 'save_error': save_error, 'from_file': False}



def fetch_title(ident, url):
    """Resolve metadata independently of the sequential transcription queue."""
    try:
        result = subprocess.run(
            [str(venv_python(ROOT)), '-m', 'yt_dlp', '--skip-download',
             '--no-playlist', '--ignore-no-formats-error', '--no-warnings',
             '--socket-timeout', '8', '--retries', '0', '--print', 'title', download_url(url)],
            capture_output=True, text=True, timeout=40)
        title = result.stdout.strip().splitlines()[-1] if result.stdout.strip() else ''
        if result.returncode or not title or title == 'NA':
            return
        with mutex:
            path = WORK / 'jobs' / ident / 'job.json'
            meta = json.loads(path.read_text(encoding="utf-8"))
            # Active reader owns job.json. Separate metadata avoids competing writes.
            save_json(path.parent / 'page-title.json', {'title': title, 'url': url})
    except (OSError, ValueError, subprocess.SubprocessError):
        pass


def start_title_lookup(ident, url):
    threading.Thread(target=fetch_title, args=(ident, url), daemon=True).start()


def resume_jobs():
    # Classify orphaned work for explicit restart; keep live readers untouched.
    list_jobs()


def classify_interrupted(folder, item):
    if item.get('state') in ('completed','failed','login_required','interrupted') or (folder/'.deleting').exists():
        return item
    from runtime_compat import file_lock
    with mutex:
        if folder.name in pending:
            return item
        with (folder/'.prepare.lock').open('a') as lock:
            try:
                file_lock.flock(lock,file_lock.LOCK_EX | file_lock.LOCK_NB)
            except BlockingIOError:
                return item
            try:
                fresh=json.loads((folder/'job.json').read_text())
                if fresh.get('state') not in ('completed','failed','login_required','interrupted'):
                    fresh.update(state='interrupted',error='任务已中断，已保留处理进度。请点击“重新开始任务”。')
                    save_json(folder/'job.json',fresh)
                return fresh
            finally:
                file_lock.flock(lock,file_lock.LOCK_UN)

def task_created_at(folder):
    marker = folder / '.prepare.lock'
    path = marker if marker.exists() else folder
    stat = path.stat()
    return getattr(stat, 'st_birthtime', stat.st_mtime)


def job_has_summary(item):
    """True when the Word file already has a same-name Markdown with content."""
    document = item.get('document') or ''
    path = Path(document)
    if not path.is_file():
        return False
    try:
        return saved_summary_markdown(path) is not None
    except (OSError, UnicodeError):
        return False


def list_jobs():
    from task_numbering import numbers
    numbering=numbers(WORK)
    items = []
    for path in (WORK / 'jobs').glob('*/job.json'):
        try:
            item = classify_interrupted(path.parent,json.loads(path.read_text(encoding="utf-8")))
            item['id'] = path.parent.name
            item['task_number']=numbering[item['id']]
            deletion=path.parent/'delete-result.json'
            if deletion.exists():item['deletion_result']=json.loads(deletion.read_text(encoding="utf-8"))
            title_path = path.parent / 'page-title.json'
            if not item.get('title') and title_path.exists():
                item['title'] = json.loads(title_path.read_text(encoding="utf-8")).get('title')
            item['created_at'] = item.get('created_at', task_created_at(path.parent))
            item['has_document'] = bool(item.get('document') and Path(item['document']).is_file())
            item['has_summary'] = job_has_summary(item)
            items.append(item)
        except (ValueError, OSError):
            pass
    return sorted(items,key=lambda item:(item.get('state')=='completed',-item['task_number']))


def submission_result(ident):
    from task_numbering import numbers
    folder=WORK/'jobs'/ident
    item=json.loads((folder/'job.json').read_text())
    item.update(id=ident,task_number=numbers(WORK)[ident])
    item['has_document']=bool(item.get('document') and Path(item['document']).is_file())
    item['has_summary']=job_has_summary(item)
    return {'id':ident,'job':item}


def worker():
    while True:
        ident, url, generation = tasks.get()
        log=None
        try:
            folder = WORK / 'jobs' / ident
            from runtime_compat import file_lock as fcntl
            if (ident,generation) in cancelled or not folder.exists():continue
            with (folder / '.prepare.lock').open('a') as lock:
                while True:
                    if (ident,generation) in cancelled or not folder.exists() or (folder/'.deleting').exists():break
                    try:
                        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                        fcntl.flock(lock, fcntl.LOCK_UN)
                        break
                    except BlockingIOError:time.sleep(.2)
            with mutex:
                if (ident,generation) in cancelled or not folder.exists() or (folder/'.deleting').exists():continue
                log=(folder/'run.log').open('ab')
                process=subprocess.Popen([str(venv_python(ROOT)),str(ROOT/'reader.py'),
                     'prepare',url,'--engine',json.loads((folder/'job.json').read_text(encoding="utf-8")).get('engine','qianwen')],
                     stdout=log,stderr=log,start_new_session=True)
                active_readers[ident]=(process,generation)
            result=process.wait();log.close()
            if result==0:(folder/'run.log').unlink(missing_ok=True)
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            record=WORK/'jobs'/ident/'job.json'
            if record.exists() and (ident,generation) not in cancelled:
                try:
                    meta=json.loads(record.read_text(encoding="utf-8"))
                    meta.update(state='failed',error='后台任务未能启动或任务记录异常：'+str(error))
                    save_json(record,meta)
                except (OSError,ValueError):pass
        finally:
            if log is not None:log.close()
            with mutex:
                if generations.get(ident)==generation:
                    pending.discard(ident);generations.pop(ident,None)
                cancelled.discard((ident,generation))
                if active_readers.get(ident,(None,None))[1]==generation:active_readers.pop(ident,None)
            tasks.task_done()


def deletion_report(success, cloud_status, error=''):
    cloud={'deleted':'删除成功','not_uploaded':'无需删除：此任务未上传到千问',
           'not_found':'未找到对应千问记录，未执行云端删除；本机清理按成功处理'}
    local='删除成功' if success else '未删除成功，任务已保留'
    files='删除成功（已移入废纸篓）' if success else ('未全部删除成功，请检查并重试' if cloud_status in cloud else '未执行删除，文件已保留')
    elements=[{'label':'工具任务列表记录','detail':local,'status':'success' if success else 'failed'},
              {'label':'本机文稿及任务文件','detail':files,'status':'success' if success else 'failed'},
              {'label':'对应的千问记录','detail':cloud.get(cloud_status,'删除失败：'+error),'status':'success' if cloud_status in cloud else 'failed'}]
    message=('删除成功' if success else '删除失败')+'\n'+'\n'.join(e['label']+'：'+e['detail'] for e in elements)
    if not success and cloud_status in cloud:message+='\n失败原因：'+error
    return {'status':'success' if success else 'failed','message':message,'elements':elements,'at':time.time()}


def delete_task(ident):
    from task_controls import trash_task, stop_reader
    with mutex:
        generation=generations.get(ident)
        if generation:cancelled.add((ident,generation))
        process=active_readers.get(ident,(None,None))[0]
        if process and process.poll() is None:stop_reader(process.pid)
        folder=WORK/'jobs'/ident
        (folder/'.deleting').touch()
        try:
            # Also stop readers recovered after a web-service restart.
            from task_controls import reader_pids
            for pid in reader_pids(ROOT,folder):stop_reader(pid)
            from runtime_compat import file_lock as fcntl
            with (folder/'.prepare.lock').open('a') as lock:
                deadline=time.monotonic()+15
                while True:
                    try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);break
                    except BlockingIOError:
                        if time.monotonic()>deadline:raise ValueError('任务尚未停止，请稍后重试删除')
                        time.sleep(.2)
                result=subprocess.run([str(venv_python(ROOT)),str(ROOT/'qianwen_browser.py'),'delete','--job',ident],capture_output=True,text=True,timeout=120)
                if result.returncode:raise ValueError('千问同步删除失败，本机任务和文稿已保留：'+(result.stderr.strip().splitlines()[-1] if result.stderr.strip() else '后台浏览器未能完成删除'))
        except Exception as error:
            (folder/'.deleting').unlink(missing_ok=True)
            meta=json.loads((folder/'job.json').read_text(encoding="utf-8"))
            if meta.get('state') not in ('completed','failed','login_required'):
                meta.update(state='failed',error='任务已停止，千问同步删除未完成：'+str(error))
                save_json(folder/'job.json',meta)
            raise
        cloud_meta=json.loads((folder/'job.json').read_text(encoding="utf-8"))
        cloud_status=cloud_meta.get('qianwen_delete_result','deleted' if cloud_meta.get('qianwen_cloud_deleted') else 'failed')
        result=trash_task(ROOT,WORK,[OUTPUT,OUTPUT.parent/'网页视频转文字稿（由千问提供语音识别支持）',OUTPUT.parent/'网页视频转语音识别文字稿（由千问提供支持）',LEGACY_OUTPUT,ROOT/'outputs',OUTPUT.parent/'网页视频转语音文稿'],ident)
        pending.discard(ident);generations.pop(ident,None)
        result['deletion_result']=deletion_report(True,cloud_status)
        result['message']=result['deletion_result']['message']
        return result


auth_check_process = None
auth_check_started = 0

def login_status():
    global auth_check_process,auth_check_started
    if time.time()-auth_check_started>60 and (auth_check_process is None or auth_check_process.poll() is not None) and not (login_process and login_process.poll() is None):
        auth_check_started=time.time()
        with (WORK/"qianwen-auth-check.log").open("ab") as log:
            auth_check_process=subprocess.Popen([str(venv_python(ROOT)),str(ROOT/"qianwen_browser.py"),"check-auth"],stdout=log,stderr=log,start_new_session=True)
    path=WORK/'qianwen-auth.json'
    state=json.loads(path.read_text(encoding="utf-8")) if path.exists() else {'status':'unknown'}
    if not state.get('last_success'):
        successes=[item.get('added_at',0) for item in list_jobs() if item.get('state')=='completed' and item.get('model')=='qianwen-web']
        if successes:state['last_success']=max(successes)
    state['window_open']=bool(login_process and login_process.poll() is None)
    result_path=WORK/'qianwen-login-result.json'
    if login_process and login_process.poll() not in (None,0):
        result=json.loads(result_path.read_text(encoding='utf-8')) if result_path.exists() else {}
        state['error']=result.get('error','千问登录窗口未能打开，请重试；若仍失败请检查登录错误记录。')
    return state


def open_login():
    global login_process
    with mutex:
        if login_process and login_process.poll() is None:return {'ok':True,'message':'登录窗口已经打开。'}
        (WORK/'qianwen-login-result.json').unlink(missing_ok=True)
        with (WORK/'qianwen-login.log').open('ab') as log:
            login_process=subprocess.Popen([str(venv_python(ROOT)),str(ROOT/'qianwen_browser.py'),'login-ui'],
                                           stdin=subprocess.DEVNULL,stdout=log,stderr=log,start_new_session=True)
    return {'ok':True,'message':'正在打开千问登录窗口；登录完成后关闭该窗口即可。'}


def enqueue(url, engine="qianwen", recovery=False):
    """Queue a task. YouTube and X select Gemini from the link; other callers may still pass engine."""
    ident = hashlib.sha256(url.encode()).hexdigest()[:12]
    local = url.startswith('local://') and (WORK/'jobs'/ident/'job.json').is_file()
    if not local and (urlparse(url).scheme not in ('http', 'https') or not urlparse(url).hostname):
        raise ValueError('请输入完整的 HTTP/HTTPS 视频页面链接')
    ident = hashlib.sha256(url.encode()).hexdigest()[:12]
    folder = WORK / 'jobs' / ident
    folder.mkdir(parents=True, exist_ok=True)
    with mutex:
        if ident in pending:
            return ident
        meta = json.loads((folder / 'job.json').read_text(encoding="utf-8")) if (folder / 'job.json').exists() else {}
        if not recovery and meta.get('state') == 'completed' and Path(meta.get('document', '/nonexistent')).is_file():
            return ident
        from runtime_compat import file_lock as fcntl
        with (folder / '.prepare.lock').open('a') as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return ident
            (folder/'.deleting').unlink(missing_ok=True)
            from gemini_transcribe import engine_for
            meta.setdefault('created_at', task_created_at(folder))
            meta.update(url=url, state='queued', engine=engine_for(url, meta.get('source_kind')))
            if recovery:meta['recovery_requested']=True
            meta.pop('error', None)
            save_json(folder / 'job.json', meta)
            from task_numbering import numbers
            numbers(WORK)
        pending.add(ident)
        generation=__import__('uuid').uuid4().hex
        generations[ident]=generation
        tasks.put((ident, url, generation))
        if not meta.get('title') and not local:
            start_title_lookup(ident, url)
    return ident


self_check_lock=threading.Lock()
last_self_check=0

def self_check():
    global last_self_check
    with self_check_lock:
        if time.monotonic()-last_self_check<30:return {'ok':True,'queued':0,'message':'自检已执行，正在继续未完成步骤。'}
        last_self_check=time.monotonic()
        queued=0
        for item in list_jobs():
            cloud_pending=any(item.get(k) for k in ('qianwen_submitted','qianwen_submission_attempted','qianwen_url','qianwen_upload_confirmed')) and not item.get('qianwen_delete_resolved')
            needs=item.get('state')!='completed' or not item.get('has_document') or cloud_pending or item.get('cleanup_error')
            if not needs:continue
            folder=WORK/'jobs'/item['id']
            if (folder/'.deleting').exists():continue
            with mutex:
                if item['id'] in pending:continue
            from runtime_compat import file_lock
            with (folder/'.prepare.lock').open('a') as lock:
                try:file_lock.flock(lock,file_lock.LOCK_EX | file_lock.LOCK_NB)
                except BlockingIOError:continue
                file_lock.flock(lock,file_lock.LOCK_UN)
            try:
                enqueue(item['url'],item.get('engine','qianwen'),recovery=True)
            except (OSError,ValueError,KeyError):
                continue
            queued+=1
        return {'ok':True,'queued':queued,'message':f'自检完成，已安排 {queued} 个任务继续未完成步骤。'}

submission_mutex=threading.Lock()

class DuplicateTask(ValueError):
    def __init__(self, task_numbers):
        self.task_numbers=task_numbers
        super().__init__('当前任务有重复；与序号 '+ '、'.join(map(str,task_numbers))+' 的任务记录重复。')

def video_identity(url):
    """Canonical identities for supported URL forms; unknown URLs stay exact."""
    try:
        parsed=urlparse(url)
        if parsed.scheme not in ('http','https'):return None
        host=(parsed.hostname or '').lower()
        query=parse_qs(parsed.query)
        parts=parsed.path.strip('/').split('/')
        video=None
        if host in ('youtu.be','www.youtu.be') and len(parts)==1:
            video=parts[0]
        elif host in ('youtube.com','www.youtube.com','m.youtube.com','music.youtube.com','youtube-nocookie.com','www.youtube-nocookie.com'):
            if parsed.path.rstrip('/')=='/watch' and len(query.get('v',[]))==1:video=query['v'][0]
            elif len(parts)==2 and parts[0] in ('shorts','embed','live'):video=parts[1]
        if video and re.fullmatch(r'[A-Za-z0-9_-]{11}',video):return ('youtube',video)
        if host in ('bilibili.com','www.bilibili.com','m.bilibili.com'):
            match=re.fullmatch(r'/video/(BV[A-Za-z0-9]{10}|av[0-9]+)/?',parsed.path)
            if match:
                pages=query.get('p',['1'])
                if len(pages)!=1 or not pages[0].isdigit() or int(pages[0])<1:return None
                return ('bilibili',match[1],int(pages[0]))
    except (TypeError,ValueError):
        pass
    return None

def reject_duplicate(url=None, original_name=None):
    from task_numbering import numbers
    matches=[]
    identity=video_identity(url) if url is not None else None
    for record in (WORK/'jobs').glob('*/job.json'):
        item=json.loads(record.read_text())
        stored=item.get('original_filename')
        if not stored and item.get('source_kind')=='local':
            label=item.get('source_label','')
            if label.startswith('本地上传文件：'):stored=label[len('本地上传文件：'):]
        if (url is not None and (item.get('url')==url or (identity is not None and video_identity(item.get('url'))==identity))) or (original_name is not None and stored==original_name):
            matches.append(record.parent.name)
    if matches:
        ledger=numbers(WORK)
        raise DuplicateTask(sorted(ledger[i] for i in matches))

def submit_url(url, restart=False):
    with submission_mutex:
        if not restart:reject_duplicate(url=url)
        from gemini_transcribe import engine_for, require_configured
        if engine_for(url) == 'gemini':
            require_configured()
        return enqueue(url)

MEDIA_EXTENSIONS={'.mp4','.mov','.mkv','.webm','.avi','.wmv','.m4v','.flv','.mp3','.wav','.m4a','.aac','.ogg','.flac','.aiff','.wma','.amr','.mpeg','.mpg','.opus'}

def receive_upload(stream, length, original_name):
    with submission_mutex:
        reject_duplicate(original_name=Path(original_name.replace('\\','/')).name)
        return _receive_upload(stream,length,original_name)

def _receive_upload(stream, length, original_name):
    """Stream a browser-selected file into an isolated task; never move the user's original."""
    import uuid, shutil
    from reader import filename
    name=Path(original_name.replace('\\','/')).name
    if Path(name).suffix.lower() not in MEDIA_EXTENSIONS:
        raise ValueError('请选择支持的音频或视频文件')
    if not 0 < length <= 6_000_000_000:
        raise ValueError('文件为空或超过 6GB')
    url='local://'+uuid.uuid4().hex
    ident=hashlib.sha256(url.encode()).hexdigest()[:12]
    folder=WORK/'jobs'/ident
    media=folder/'media';media.mkdir(parents=True)
    target=media/(filename(Path(name).stem)+Path(name).suffix.lower())
    try:
        remaining=length
        with target.open('wb') as output:
            while remaining:
                chunk=stream.read(min(1024*1024,remaining))
                if not chunk:raise ValueError('文件上传中断，请重新选择并提交')
                output.write(chunk);remaining-=len(chunk)
        save_json(folder/'job.json',{'url':url,'source_kind':'local','source_label':'本地上传文件：'+name,'original_filename':name,
            'title':Path(name).stem,'name':filename(Path(name).stem),'media':str(target),
            'state':'queued','engine':'qianwen','created_at':time.time()})
        return enqueue(url)
    except Exception:
        shutil.rmtree(folder,ignore_errors=True)
        raise


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data, kind='application/json; charset=utf-8'):
        payload = data if isinstance(data, bytes) else json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(payload)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(payload)

    def allowed(self):
        return self.headers.get('Host') in (f'{HOST}:{PORT}', f'localhost:{PORT}')

    def do_GET(self):
        if not self.allowed():
            return self.reply(403, {'error': '仅允许本机访问'})
        if self.path == '/':
            return self.reply(200, (ROOT / 'index.html').read_bytes(), 'text/html; charset=utf-8')
        if self.path == '/manifest.webmanifest':
            return self.reply(200, (ROOT / 'manifest.webmanifest').read_bytes(), 'application/manifest+json; charset=utf-8')
        if self.path == '/icons/app-icon.svg':
            return self.reply(200, (ROOT / 'icons' / 'app-icon.svg').read_bytes(), 'image/svg+xml; charset=utf-8')
        if self.path == '/health':
            return self.reply(200, {'ok': True, 'project': str(ROOT), 'pid': os.getpid(), 'engines': ['qianwen'], 'task_controls': True, 'local_upload': True, 'cloud_delete': True})
        if self.path == '/runtime/status':
            from runtime_status import snapshot
            return self.reply(200,snapshot(ROOT,list_jobs(),login_status()))
        match=re.fullmatch(r'/runtime/page/([0-9]+)',self.path)
        if match:
            path=WORK/'browser-live'/(match.group(1)+'.png')
            if path.exists():return self.reply(200,path.read_bytes(),'image/png')
            return self.reply(404,{'error':'当前没有可显示的页面截图'})
        if self.path == '/qianwen/status':
            return self.reply(200, login_status())
        if self.path == '/jobs':
            return self.reply(200, list_jobs())
        if self.path == '/deletions':
            return self.reply(200, get_deletion_queue().results())
        if self.path == '/summary/config':
            from summary_api import describe_config
            from gemini_transcribe import describe_config as describe_gemini
            payload = describe_config()
            payload.update(describe_gemini())
            return self.reply(200, payload)
        body_view = re.fullmatch(r'/preview/([0-9a-f]{12})/body', self.path)
        if body_view:
            try:
                return self.reply(200, {'html': document_html(body_view.group(1))})
            except (OSError, ValueError):
                return self.reply(404, {'error': '文档不存在'})
        match = re.fullmatch(r'/(document|preview)/([0-9a-f]{12})', self.path)
        if match:
            kind, ident = match.groups()
            job = WORK / 'jobs' / ident
            if kind == 'preview':
                try:
                    return self.reply(200, preview_document(ident), 'text/html; charset=utf-8')
                except (OSError, ValueError):
                    return self.reply(404, {'error': '文档不存在'})
            try:
                path = document_path(ident)
            except (OSError, ValueError):
                return self.reply(404, {'error': '文档不存在'})
            mime = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            if path.is_file():
                return self.reply(200, path.read_bytes(), mime)
        self.reply(404, {'error': '未找到'})

    def do_POST(self):
        if not self.allowed() or self.headers.get('Origin') not in (f'http://{HOST}:{PORT}', f'http://localhost:{PORT}'):
            return self.reply(403, {'error': '请求来源不符'})
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if self.path == '/upload':
                self.connection.settimeout(120)
                return self.reply(200, submission_result(receive_upload(self.rfile,length,unquote(self.headers.get('X-File-Name','')))))
            if not 0 < length <= 5_000_000:
                raise ValueError('提交内容为空或过大')
            data = json.loads(self.rfile.read(length))
            if not isinstance(data,dict):raise ValueError('提交内容必须是对象')
            if self.path == '/self-check':
                return self.reply(200,self_check())
            if self.path == '/jobs':
                if not isinstance(data.get('url'),str):raise ValueError('请提交有效的网页链接')
                return self.reply(200, submission_result(submit_url(data['url'].strip(),data.get('action')=='restart')))
            verification=re.fullmatch(r'/youtube/confirm/([0-9a-f]{12})',self.path)
            if verification:
                from youtube_verification import confirm
                return self.reply(200,confirm(WORK/'jobs'/verification.group(1)))
            if self.path == '/qianwen/login':
                return self.reply(200, open_login())
            deletion=re.fullmatch(r'/delete/([0-9a-f]{12})',self.path)
            if deletion:
                ident=deletion.group(1)
                try:
                    report=get_deletion_queue().submit(ident)
                except (ValueError,OSError,subprocess.SubprocessError) as error:
                    folder=WORK/'jobs'/ident
                    meta=json.loads((folder/'job.json').read_text(encoding="utf-8")) if (folder/'job.json').exists() else {}
                    cloud_status=meta.get('qianwen_delete_result','deleted' if meta.get('qianwen_cloud_deleted') else 'failed')
                    report=deletion_report(False,cloud_status,str(error))
                    if folder.exists():save_json(folder/'delete-result.json',report)
                    return self.reply(400,{'error':str(error),'deletion_result':report})
                return self.reply(202,{'ok':True,'deletion_result':report})
            match = re.fullmatch(r'/reveal/([0-9a-f]{12})', self.path)
            if match:
                reveal_document(match.group(1))
                return self.reply(200, {'ok': True})
            if self.path == '/summary/config':
                from summary_api import SummaryError, describe_config, probe_summary_api, save_local_config
                from gemini_transcribe import save_request_config
                try:
                    described = save_local_config(data)
                except SummaryError as error:
                    described = describe_config()
                    described.update(save_request_config(data))
                    described.update(api_ok=False, error=str(error), api_failed=True)
                    return self.reply(400, described)
                described.update(save_request_config(data))
                if not described.get('configured'):
                    described['summary_skipped'] = True
                    return self.reply(200, described)
                try:
                    probe_summary_api()
                except SummaryError as error:
                    described.update(api_ok=False, error=str(error), api_failed=True)
                    return self.reply(400, described)
                described['api_ok'] = True
                return self.reply(200, described)
            summary = re.fullmatch(r'/summary/([0-9a-f]{12})', self.path)
            if summary:
                return self.reply(200, summarize_job(summary.group(1), force=data.get('force') is True))
            self.reply(404, {'error': '未找到'})
        except DuplicateTask as error:
            self.close_connection=True
            return self.reply(409,{'error':str(error),'duplicate':True,'task_numbers':error.task_numbers})
        except (ValueError, KeyError, OSError, subprocess.SubprocessError) as error:
            payload = {'error': str(error)}
            if getattr(error, 'api_failed', False):
                payload['api_failed'] = True
            self.reply(400, payload)


if __name__ == '__main__':
    (WORK / 'jobs').mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    get_deletion_queue()
    resume_jobs()
    self_check()
    for _ in range(2):threading.Thread(target=worker, daemon=True).start()
    print(f'网页视频转语音识别文字稿（由千问提供支持）：http://{HOST}:{PORT}', flush=True)
    server.serve_forever()
```

### FILE: bilibili_download.py
```text
"""Retry public page playback data when optional Bilibili API has no streams."""
from urllib.parse import urlsplit,parse_qs,urlencode
from yt_dlp.extractor.bilibili import BiliBiliIE
class BiliBiliPageFallbackIE(BiliBiliIE):
    @classmethod
    def ie_key(cls):return 'BiliBili'
    def _real_extract(self,url):
        self.source_url=url
        return super()._real_extract(url)
    def _download_playinfo(self,*args,**kwargs):
        info=super()._download_playinfo(*args,**kwargs)
        if kwargs.get('fatal') is False and info and 'v_voucher' in info and not self.extract_formats(info):
            self.report_warning('B站播放接口没有返回媒体地址，重新读取公开网页中的播放器数据。')
            bvid,cid=args[:2]
            source=getattr(self,'source_url','https://www.bilibili.com/video/'+bvid+'/')
            part=parse_qs(urlsplit(source).query).get('p',['1'])[0]
            for extra in ({'p':part,'t':'0'},{'p':part}):
                page=self._download_webpage('https://www.bilibili.com/video/'+bvid+'/?'+urlencode(extra),bvid,fatal=False)
                if not page:continue
                state=self._search_json(r'window\.__INITIAL_STATE__\s*=',page,'page state',bvid,default={})
                selected=state.get('videoData',{}).get('cid')
                if str(selected)!=str(cid):continue # Never substitute a different episode.
                play=self._search_json(r'window\.__playinfo__\s*=',page,'page playback',bvid,default={}).get('data',{})
                if self.extract_formats(play):return play
            return None # Preserve initial-page data if these pages also lack streams.
        return info

def register(downloader):
    downloader.add_info_extractor(BiliBiliPageFallbackIE())
```

### FILE: browser_service.py
```text
"""One headless browser owner; clients use separate pages over loopback CDP."""
import os,time,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PORT=18769

def endpoint():
    import urllib.request,json
    try:
        # Loopback control traffic must never go through system/environment proxies.
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(f'http://127.0.0.1:{PORT}/json/version',timeout=1) as r:
            data=json.load(r)
        return data['webSocketDebuggerUrl']
    except Exception:return None

def serve():
    from runtime_compat import file_lock as fcntl
    from playwright.sync_api import sync_playwright
    os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH',str(ROOT/'work/browser-bin'))
    with (ROOT/'work/qianwen-browser.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        with sync_playwright() as p:
            context=p.chromium.launch_persistent_context(str(ROOT/'work/qianwen-browser-profile'),headless=True,accept_downloads=True,viewport={'width':1920,'height':1600},args=[f'--remote-debugging-port={PORT}','--remote-debugging-address=127.0.0.1'])
            live=ROOT/'work/browser-live';live.mkdir(exist_ok=True)
            last_capture=0
            try:
                while True:
                    if time.time()-last_capture>3:
                        pages=[]
                        for i,page in enumerate(context.pages[1:]):
                            try:
                                page.screenshot(path=str(live/(str(i)+'.png')),timeout=1500)
                                pages.append({'index':i,'title':page.title(),'url':page.url})
                            except Exception:pass
                        from reader import save_json
                        save_json(live/'status.json',{'at':time.time(),'pages':pages})
                        last_capture=time.time()
                    for page in context.pages[1:]:
                        session=context.new_cdp_session(page)
                        target=session.send('Target.getTargetInfo')['targetInfo']['targetId'];session.detach()
                        owner=ROOT/'work/browser-page-owners'/target
                        if owner.exists():
                            try:os.kill(int(owner.read_text()),0)
                            except ProcessLookupError:
                                page.close();owner.unlink(missing_ok=True)
                            except (ValueError,PermissionError):pass
                    context.pages[0].wait_for_timeout(1000)
            finally:context.close()
if __name__=='__main__':serve()
```

### FILE: check_recovery.py
```text
"""Controlled launchd recovery check. Run from the normal Mac user environment."""
import argparse
import json
import os
import plistlib
import subprocess
import time
import urllib.request
from pathlib import Path
from launch_service import LABEL
ROOT=Path(__file__).resolve().parent

def health(port):
    with urllib.request.urlopen(f'http://127.0.0.1:{port}/health',timeout=2) as response:
        data=json.load(response)
    if data.get('project')!=str(ROOT):raise ValueError('页面不属于当前项目，停止测试。')
    return data

def reader_pids():
    pids=set()
    for lock in (ROOT/'work/jobs').glob('*/.prepare.lock'):
        result=subprocess.run(['/usr/sbin/lsof','-t',str(lock)],capture_output=True,text=True)
        pids.update(int(value) for value in result.stdout.split())
    return pids

def run(port):
    report={'passed':False,'tested_at':time.time(),'port':port}
    try:
        path=Path.home()/'Library/LaunchAgents'/(LABEL+'.plist')
        config=plistlib.loads(path.read_bytes())
        if config.get('WorkingDirectory')!=str(ROOT) or not config.get('KeepAlive') or not config.get('AbandonProcessGroup'):
            raise ValueError('启动项不匹配或缺少自动恢复设置，未停止服务。')
        before=health(port);report['before_pid']=before['pid']
        readers=reader_pids()-{before['pid']}
        started=time.monotonic()
        result=subprocess.run(['/bin/launchctl','kill','SIGTERM',f'gui/{os.getuid()}/{LABEL}'],capture_output=True,text=True)
        if result.returncode:raise RuntimeError(result.stderr.strip())
        while time.monotonic()-started<45:
            try:
                after=health(port)
                if after['pid']!=before['pid']:
                    report.update(after_pid=after['pid'],recovery_seconds=round(time.monotonic()-started,2))
                    with urllib.request.urlopen(f'http://127.0.0.1:{port}/jobs') as response:
                        report['task_count']=len(json.load(response))
                    for pid in readers:
                        try:os.kill(pid,0)
                        except ProcessLookupError:raise RuntimeError('原识别进程已退出，需要检查是否正常完成。')
                    report.update(passed=True,preserved_reader_pids=sorted(readers));break
            except OSError:pass
            time.sleep(.5)
        if not report['passed']:raise RuntimeError('45 秒内未观察到网页服务恢复。')
    except (OSError,ValueError,RuntimeError) as error:report['error']=str(error)
    finally:
        (ROOT/'work').mkdir(exist_ok=True)
        (ROOT/'work/recovery-test.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if not report['passed']:raise SystemExit('测试未通过或未能执行，请保留以上报错。')
    print('自动恢复实测通过，原识别进程保留。')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--port',type=int,default=8767)
    run(parser.parse_args().port)
```

### FILE: cloud_migration.py
```text
"""One-time migration from local ASR to Qianwen; preserves jobs and documents."""
import json,shutil,subprocess,time
from pathlib import Path
from reader import ROOT,WORK,OUTPUT,save_json
from task_controls import reader_pids,stop_reader
OLD=OUTPUT.parent/'网页视频转语音识别文字稿'
def main():
    for folder in (WORK/'jobs').glob('*'):
        record=folder/'job.json'
        if not record.exists():continue
        meta=json.loads(record.read_text())
        if meta.get('engine')!='qianwen' and meta.get('state')!='completed':
            for pid in reader_pids(ROOT,folder):stop_reader(pid)
            meta.update(engine='qianwen',state='queued');meta.pop('error',None)
        if meta.get('document') and Path(meta['document']).parent==OLD:
            meta['document']=str(OUTPUT/Path(meta['document']).name)
        save_json(record,meta)
        reservation=folder/'export-target.json'
        if reservation.exists():
            value=json.loads(reservation.read_text())
            if Path(value['path']).parent==OLD:value['path']=str(OUTPUT/Path(value['path']).name);save_json(reservation,value)
        for item in folder.iterdir():
            if item.name.startswith('checkpoints-') or item.name=='speaker-turns.json':
                if item.is_dir():shutil.rmtree(item)
                else:item.unlink()
    if OLD.exists():
        if not OUTPUT.exists():OLD.rename(OUTPUT)
        else:
            for item in OLD.iterdir():
                dest=OUTPUT/item.name
                if dest.exists():raise RuntimeError('新旧目录有同名文件，已保留，请检查：'+item.name)
                item.rename(dest)
            OLD.rmdir()
    cache=WORK/'model-cache'
    size=sum(p.stat().st_size for p in cache.rglob('*') if p.is_file() and not p.is_symlink()) if cache.exists() else 0
    shutil.rmtree(cache,ignore_errors=True)
    from importlib.metadata import distributions
    from packaging.requirements import Requirement
    normalize=lambda value:value.lower().replace('_','-').replace('.','-')
    installed={normalize(d.metadata['Name']):d for d in distributions()}
    keep=set(); pending=['yt-dlp','python-docx','imageio-ffmpeg','send2trash','ds-store','playwright','pip','setuptools','packaging','certifi']
    while pending:
        name=normalize(pending.pop())
        if name in keep:continue
        keep.add(name)
        if name not in installed:continue
        for spec in installed[name].requires or []:
            requirement=Requirement(spec)
            if requirement.marker is None or any(requirement.marker.evaluate({'extra':extra}) for extra in ('','default')):pending.append(requirement.name)
    packages=sorted(set(installed)-keep)
    subprocess.run([str(ROOT/'.venv/bin/python'),'-m','pip','uninstall','-y',*packages],check=True)
    subprocess.run([str(ROOT/'.venv/bin/python'),'-m','pip','check'],check=True)
    save_json(WORK/'cloud-migration.json',{'ok':True,'removed_model_cache_bytes':size,'output':str(OUTPUT)})
    print('已移除本地模型及推理组件，文稿文件夹已更新。')
if __name__=='__main__':main()
```

### FILE: deletion_queue.py
```text
"""Persistent pending deletions; busy browser is waiting, never a false failure."""
import json,re,threading,time
from pathlib import Path
from reader import save_json
from runtime_compat import file_lock as fcntl

def browser_busy(work):
    from browser_service import endpoint
    if endpoint():return False
    with (Path(work)/'qianwen-browser.lock').open('a') as handle:
        try:
            fcntl.flock(handle,fcntl.LOCK_EX|fcntl.LOCK_NB)
            fcntl.flock(handle,fcntl.LOCK_UN)
            return False
        except BlockingIOError:return True

def waiting_report():
    elements=[{'label':label,'status':'pending','detail':detail} for label,detail in [
        ('工具任务列表记录','等待同步删除，暂时保留'),('本机文稿及任务文件','等待同步删除，文件已保留'),
        ('对应的千问记录','等待千问浏览器空闲，将自动重试；若登录窗口开着，请关闭该窗口')]]
    return {'status':'pending','message':'删除已加入后台队列，等待千问浏览器空闲后自动执行。','elements':elements,'at':time.time()}

class DeletionQueue:
    def __init__(self,work,delete,failed,on_submit=lambda ident:None):
        self.work=Path(work);self.folder=self.work/'deletion-queue';self.folder.mkdir(parents=True,exist_ok=True)
        self.delete=delete;self.failed=failed;self.on_submit=on_submit
        self.lock=threading.RLock();self.finished={};self.started=False
    def submit(self,ident):
        if not re.fullmatch('[0-9a-f]{12}',ident):raise ValueError('无效任务编号')
        with self.lock:
            job=self.work/'jobs'/ident
            if not (job/'job.json').exists():raise ValueError('任务已不存在，请刷新列表')
            record=self.folder/(ident+'.json')
            if record.exists():return json.loads(record.read_text())['report']
            self.on_submit(ident)
            (job/'.deleting').touch()
            report=waiting_report();save_json(record,{'id':ident,'created_at':time.time(),'report':report})
            save_json(job/'delete-result.json',report);self.finished.pop(ident,None)
            return report
    def has_pending(self):return any(self.folder.glob('*.json'))
    def results(self):
        with self.lock:
            now=time.time();self.finished={k:v for k,v in self.finished.items() if now-v['at']<600}
            result=dict(self.finished)
            for p in self.folder.glob('*.json'):
                try:result[p.stem]=json.loads(p.read_text())['report']
                except (OSError,ValueError):continue
            return result
    def run_once(self):
        for path in sorted(self.folder.glob('*.json'),key=lambda p:p.stat().st_mtime):
            try:
                record=json.loads(path.read_text());ident=record['id']
                if time.time()-record['created_at']>6*3600:raise ValueError('等待千问浏览器空闲超过6小时，请关闭登录窗口后重试删除')
                if browser_busy(self.work):return
                try:report=self.delete(ident)['deletion_result']
                except Exception as error:
                    if '千问浏览器正在使用中' in str(error):
                        (self.work/'jobs'/ident/'.deleting').touch();return
                    raise
            except Exception as error:
                report=self.failed(path.stem,str(error))
            with self.lock:
                self.finished[path.stem]=report;path.unlink(missing_ok=True)
    def start(self):
        with self.lock:
            if self.started:return
            self.started=True
        def loop():
            while True:
                try:self.run_once()
                except Exception:pass # Records persist for the next pass/restart.
                time.sleep(2)
        threading.Thread(target=loop,daemon=True).start()
```

### FILE: gemini-api.example.json
```text
{
  "api_key": "",
  "说明": "复制本文件为 gemini-api.local.json 再填写 api_key。这个密钥只给 YouTube 和 X 的语音识别使用，和总结 API 分开。也可以改用环境变量 GEMINI_API_KEY，环境变量优先于这个文件。不要把填好的 gemini-api.local.json 提交到 Git。"
}
```

### FILE: gemini_transcribe.py
```text
"""YouTube 和 X 的语音识别。只使用 Gemini 专用转写模型。

gemini-transcribe-1 面向音频文件，verbatim 模式可以返回逐字原文和词级时间戳；
发言人区分官方限制大约是 15 分钟。普通视频理解模型可能改写或漏句，所以这里不用它，
也不把网页链接直接交给 Gemini。YouTube 和 X 都先由现有下载流程得到音频，再上传。

密钥只来自环境变量 GEMINI_API_KEY 或本机 gemini-api.local.json。不要把密钥写进代码。
"""
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
GEMINI_MODEL = 'gemini-transcribe-1'
DIARIZE_MAX_SECONDS = 15 * 60
ORIGIN = 'https://generativelanguage.googleapis.com'
POLL_SECONDS = 2
_YOUTUBE_HOSTS = ('youtube.com', 'youtu.be', 'youtube-nocookie.com')
_X_HOSTS = ('x.com', 'twitter.com')
_PENDING = {'in_progress', 'queued', 'running', 'pending', 'processing', 'requires_action'}
_FAILED = {'failed', 'cancelled', 'canceled', 'expired', 'incomplete'}
SPEAKER_METHOD = '发言人由 Gemini 转写模型区分；每段时间是这一段话的起止。'
NO_SPEAKER_METHOD = '音频超过约 15 分钟，Gemini 不区分发言人；原文和时间戳仍然完整，每段时间是这一段话的起止。'


class GeminiError(ValueError):
    """Shown to the user. Never include the API key."""

    def __init__(self, message):
        super().__init__(message)
        self.api_failed = True


class GeminiNotConfigured(GeminiError):
    def __init__(self):
        super().__init__('YouTube 和 X 需要使用 Gemini。请点击顶部“API接入”，填写 Gemini 密钥后再试。本次不会改用千问。')


def _host(url):
    try:
        parsed = urlparse(str(url))
    except ValueError:
        return ''
    if parsed.scheme not in ('http', 'https'):
        return ''
    return (parsed.hostname or '').lower().rstrip('.')


def _matches(host, names):
    return any(host == name or host.endswith('.' + name) for name in names)


def source_site(url):
    """Return youtube, x, or an empty string. Lookalike hosts stay empty."""
    host = _host(url)
    if host and _matches(host, _YOUTUBE_HOSTS):
        return 'youtube'
    if host and _matches(host, _X_HOSTS):
        return 'x'
    return ''


def engine_for(url, source_kind=None):
    """Local files and every site except YouTube and X stay on Qianwen."""
    if source_kind == 'local' or str(url).startswith('local://'):
        return 'qianwen'
    if source_site(url):
        return 'gemini'
    return 'qianwen'


def diarize_for(duration):
    return float(duration) <= DIARIZE_MAX_SECONDS


def transcription_mode(duration):
    mode = {'type': 'verbatim', 'timestamp_granularities': ['word']}
    if diarize_for(duration):
        mode['diarization_mode'] = 'speaker'
    return mode


def config_path(environ=None):
    environ = os.environ if environ is None else environ
    override = str(environ.get('GEMINI_API_CONFIG') or '').strip()
    if override:
        return Path(override)
    return ROOT / 'gemini-api.local.json'


def _read_file_config(file_path):
    if not file_path.is_file():
        return {}
    try:
        loaded = json.loads(file_path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        raise GeminiError('Gemini 配置文件无法读取，请检查本机的 gemini-api.local.json。本次不会改用千问。') from None
    if not isinstance(loaded, dict):
        raise GeminiError('Gemini 配置文件无法读取，请检查本机的 gemini-api.local.json。本次不会改用千问。')
    return loaded


def load_api_key(environ=None, path=None):
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    env_value = str(environ.get('GEMINI_API_KEY') or '').strip()
    if env_value:
        return env_value
    return str(_read_file_config(file_path).get('api_key') or '').strip()


def require_configured(environ=None, path=None):
    key = load_api_key(environ=environ, path=path)
    if not key:
        raise GeminiNotConfigured()
    return key


def describe_config(environ=None, path=None):
    """页面用的状态。不返回密钥本身。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    file_cfg = _read_file_config(file_path)
    file_key = str(file_cfg.get('api_key') or '').strip()
    env_key = str(environ.get('GEMINI_API_KEY') or '').strip()
    if env_key:
        key_from = 'env'
    elif file_key:
        key_from = 'file'
    else:
        key_from = 'none'
    notice = ''
    if key_from == 'env':
        notice = 'Gemini 密钥当前以环境变量 GEMINI_API_KEY 为准，本页保存的密钥暂不生效。去掉该环境变量后，才会改用这里保存的密钥。'
    return {
        'has_gemini_key': bool(file_key),
        'gemini_configured': bool(env_key or file_key),
        'gemini_key_from': key_from,
        'gemini_notice': notice,
    }


def save_local_config(fields, environ=None, path=None):
    """写入本机配置。空密钥表示不改已保存的密钥。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    existing = _read_file_config(file_path)
    typed_key = fields.get('api_key')
    if isinstance(typed_key, str) and typed_key.strip():
        stored_key = typed_key.strip()
    else:
        stored_key = str(existing.get('api_key') or '')
    if not file_path.exists() and not stored_key:
        return describe_config(environ=environ, path=file_path)
    data = {
        'api_key': stored_key,
        '说明': '本文件由 API接入页保存，已在 .gitignore 中，不要提交到 Git。环境变量 GEMINI_API_KEY 优先于这里的值。',
    }
    file_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = file_path.with_name(file_path.name + '.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(file_path)
    try:
        file_path.chmod(0o600)
    except OSError:
        pass
    described = describe_config(environ=environ, path=file_path)
    described['gemini_saved'] = True
    return described


def save_request_config(fields, environ=None, path=None):
    """页面同时提交总结配置时，只在带了 Gemini 字段时改 Gemini 密钥。"""
    if not isinstance(fields, dict) or 'gemini_api_key' not in fields:
        return describe_config(environ=environ, path=path)
    return save_local_config({'api_key': fields.get('gemini_api_key')}, environ=environ, path=path)


def _cjk(char):
    code = ord(char)
    return (0x3400 <= code <= 0x9FFF) or (0x3000 <= code <= 0x303F) or (0xFF00 <= code <= 0xFFEF)


def join_words(parts):
    text = ''
    for part in parts:
        if not part:
            continue
        if not text:
            text = part
            continue
        previous, nxt = text[-1], part[0]
        if (previous.isspace() or nxt.isspace() or _cjk(previous) or _cjk(nxt)
                or nxt in '，。！？、；：,.!?;:)]}）】》”’' or previous in '([（【《“‘'):
            text += part
        else:
            text += ' ' + part
    return text.strip()


def parse_offset(value):
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, dict):
        return float(value.get('seconds') or 0) + float(value.get('nanos') or 0) / 1_000_000_000
    text = str(value).strip()
    if not text:
        return None
    if text.endswith('ms'):
        return float(text[:-2]) / 1000
    if text.endswith('s'):
        text = text[:-1]
    return float(text)


def _speaker_label(raw, mapping):
    if raw not in mapping:
        mapping[raw] = f'发言人{len(mapping) + 1}'
    return mapping[raw]


def segments_from_words(words, require_speakers):
    """Group word annotations into the same start/end blocks the Word export already uses."""
    segments = []
    current = None
    mapping = {}
    for word in words:
        if not isinstance(word, dict):
            continue
        piece = str(word.get('text') or word.get('word') or '').strip()
        if not piece:
            continue
        try:
            start = parse_offset(word.get('start_offset'))
            end = parse_offset(word.get('end_offset'))
        except (TypeError, ValueError):
            start = end = None
        if start is None or end is None:
            raise GeminiError('Gemini 没有返回完整时间戳，无法生成带时间戳的文稿。本次不会改用千问。')
        start = max(0.0, float(start))
        end = max(start, float(end))
        raw_speaker = str(word.get('speaker') or word.get('speaker_label') or '').strip()
        if require_speakers and not raw_speaker:
            raise GeminiError('Gemini 没有返回发言人。大约 15 分钟以内的文稿需要区分发言人。本次不会改用千问。')
        speaker = _speaker_label(raw_speaker, mapping) if raw_speaker else ''
        split = current is None or speaker != current['speaker'] or start - current['end'] >= 1
        if not split and current is not None:
            built = join_words(current['words'])
            split = len(built) >= 160 and built[-1:] in '。！？!?…'
        if split:
            current = {'start': start, 'end': end, 'speaker': speaker, 'words': [piece]}
            segments.append(current)
        else:
            current['end'] = end
            current['words'].append(piece)
    for segment in segments:
        segment['text'] = join_words(segment.pop('words'))
    segments = [segment for segment in segments if segment['text']]
    if not segments:
        raise GeminiError('Gemini 没有返回识别原文。本次不会改用千问。')
    if require_speakers and any(not segment['speaker'] for segment in segments):
        raise GeminiError('Gemini 没有返回发言人。大约 15 分钟以内的文稿需要区分发言人。本次不会改用千问。')
    return segments


def _iter_steps(payload):
    if isinstance(payload.get('steps'), list):
        yield from payload['steps']
    interaction = payload.get('interaction')
    if isinstance(interaction, dict) and isinstance(interaction.get('steps'), list):
        yield from interaction['steps']


def extract_words(payload):
    words = []
    texts = []
    for step in _iter_steps(payload):
        if not isinstance(step, dict):
            continue
        for content in step.get('content') or []:
            if not isinstance(content, dict):
                continue
            if content.get('text'):
                texts.append(str(content['text']))
            for annotation in content.get('annotations') or []:
                if isinstance(annotation, dict) and annotation.get('type') == 'word_info':
                    words.append(annotation)
    output = str(payload.get('output_text') or '').strip()
    if not output and texts:
        output = texts[0].strip()
    return words, output


def transcript_from_payload(payload, duration):
    words, output = extract_words(payload)
    require_speakers = diarize_for(duration)
    segments = segments_from_words(words, require_speakers)
    languages = []
    for word in words:
        code = str(word.get('language_code') or '').strip()
        if code and code not in languages:
            languages.append(code)
    if require_speakers:
        method = SPEAKER_METHOD
    elif any(segment.get('speaker') for segment in segments):
        method = '音频超过约 15 分钟，仍保留 Gemini 返回的发言人；原文和时间戳完整，每段时间是这一段话的起止。'
    else:
        method = NO_SPEAKER_METHOD
    return {
        'model': GEMINI_MODEL,
        'language': '、'.join(languages) if languages else '自动检测',
        'segments': segments,
        'text': output or '\n'.join(segment['text'] for segment in segments),
        'speaker_method': method,
        'diarized': require_speakers,
    }


class _RejectRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise GeminiError('Gemini 返回了意外的跳转。本次不会改用千问。')


def _opener():
    from summary_api import https_context
    return urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=https_context()),
        _RejectRedirect,
        urllib.request.ProxyHandler({}),
    )


def _key_headers(url, key):
    host = (urlparse(url).hostname or '').lower()
    origin_host = (urlparse(ORIGIN).hostname or '').lower()
    if host == origin_host or host == 'generativelanguage.googleapis.com' or host.endswith('.generativelanguage.googleapis.com'):
        return {'x-goog-api-key': key}
    return {}


def _request(method, url, key, data=None, headers=None, timeout=120):
    from summary_api import _certificate_failure
    merged = {'User-Agent': 'web-video-to-word-gemini'}
    merged.update(_key_headers(url, key))
    if headers:
        merged.update(headers)
    request = urllib.request.Request(url, data=data, headers=merged, method=method)
    try:
        with _opener().open(request, timeout=timeout) as response:
            return response.status, {name.lower(): value for name, value in response.headers.items()}, response.read()
    except GeminiError:
        raise
    except urllib.error.HTTPError as error:
        body = error.read()
        return error.code, {name.lower(): value for name, value in error.headers.items()}, body
    except urllib.error.URLError as error:
        if _certificate_failure(error):
            raise GeminiError('无法验证 Gemini 的 HTTPS 证书。请检查网络没有拦截 HTTPS。本次不会改用千问。') from None
        raise GeminiError('无法连接 Gemini。请检查网络。本次不会改用千问。') from None
    except TimeoutError:
        raise GeminiError('Gemini 语音识别超时。本次不会改用千问。') from None


def _ensure_ok(status, action):
    if 200 <= status < 300:
        return
    if status in (401, 403):
        raise GeminiError(f'Gemini 语音识别失败（HTTP {status}）。请点击顶部“API接入”检查 Gemini 密钥。本次不会改用千问。')
    raise GeminiError(f'{action}失败（HTTP {status}）。本次不会改用千问。')


def _json_body(body):
    if not body:
        return {}
    try:
        data = json.loads(body.decode('utf-8'))
    except (UnicodeError, json.JSONDecodeError):
        raise GeminiError('Gemini 返回了无法读取的内容。本次不会改用千问。') from None
    if not isinstance(data, dict):
        raise GeminiError('Gemini 返回了无法读取的内容。本次不会改用千问。')
    return data


def _file_record(payload):
    record = payload.get('file') if isinstance(payload.get('file'), dict) else payload
    return record if isinstance(record, dict) else {}


def _header(headers, name):
    return str(headers.get(name.lower()) or '').strip()


def _stream_upload(url, key, path, timeout):
    import http.client
    from summary_api import https_context
    parsed = urlparse(url)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname:
        raise GeminiError('Gemini 上传地址无效。本次不会改用千问。')
    port = parsed.port or (443 if parsed.scheme == 'https' else 80)
    connection = None
    try:
        if parsed.scheme == 'https':
            connection = http.client.HTTPSConnection(parsed.hostname, port, timeout=timeout, context=https_context())
        else:
            connection = http.client.HTTPConnection(parsed.hostname, port, timeout=timeout)
        target = parsed.path or '/'
        if parsed.query:
            target += '?' + parsed.query
        size = path.stat().st_size
        headers = {
            'Content-Type': 'audio/wav',
            'Content-Length': str(size),
            'X-Goog-Upload-Command': 'upload, finalize',
            'X-Goog-Upload-Offset': '0',
            'User-Agent': 'web-video-to-word-gemini',
        }
        headers.update(_key_headers(url, key))
        connection.putrequest('POST', target)
        for name, value in headers.items():
            connection.putheader(name, value)
        connection.endheaders()
        with path.open('rb') as handle:
            while True:
                chunk = handle.read(1024 * 1024)
                if not chunk:
                    break
                connection.send(chunk)
        response = connection.getresponse()
        status = response.status
        body = response.read()
    except GeminiError:
        raise
    except TimeoutError:
        raise GeminiError('Gemini 语音识别超时。本次不会改用千问。') from None
    except OSError:
        raise GeminiError('无法连接 Gemini。请检查网络。本次不会改用千问。') from None
    finally:
        if connection is not None:
            connection.close()
    _ensure_ok(status, '把音频交给 Gemini')
    return _file_record(_json_body(body))


def _wait_active(name, key):
    deadline = time.monotonic() + 180
    while True:
        status, _headers, body = _request('GET', ORIGIN + '/v1beta/' + name.lstrip('/'), key, timeout=60)
        _ensure_ok(status, 'Gemini 查询音频')
        record = _file_record(_json_body(body))
        state = str(record.get('state') or 'ACTIVE').upper()
        if state == 'ACTIVE':
            return record
        if state == 'FAILED':
            raise GeminiError('Gemini 没有接受这段音频。本次不会改用千问。')
        if time.monotonic() > deadline:
            raise GeminiError('Gemini 准备音频超时。本次不会改用千问。')
        time.sleep(POLL_SECONDS)


def upload_audio(path, key):
    path = Path(path)
    size = path.stat().st_size
    if size <= 0:
        raise GeminiError('音频是空的，没有交给 Gemini。本次不会改用千问。')
    record = None
    try:
        start = json.dumps({'file': {'display_name': 'transcription-audio'}}).encode()
        status, headers, _body = _request(
            'POST', ORIGIN + '/upload/v1beta/files', key, data=start, timeout=120,
            headers={
                'Content-Type': 'application/json',
                'X-Goog-Upload-Protocol': 'resumable',
                'X-Goog-Upload-Command': 'start',
                'X-Goog-Upload-Header-Content-Length': str(size),
                'X-Goog-Upload-Header-Content-Type': 'audio/wav',
            })
        _ensure_ok(status, '把音频交给 Gemini')
        upload_url = _header(headers, 'x-goog-upload-url')
        if not upload_url:
            raise GeminiError('Gemini 没有返回上传地址。本次不会改用千问。')
        record = _stream_upload(upload_url, key, path, timeout=max(180, int(size / 200_000) + 60))
        state = str(record.get('state') or 'ACTIVE').upper()
        if state == 'FAILED':
            raise GeminiError('Gemini 没有接受这段音频。本次不会改用千问。')
        if state != 'ACTIVE':
            if not record.get('name'):
                raise GeminiError('Gemini 没有返回音频编号。本次不会改用千问。')
            refreshed = _wait_active(record['name'], key)
            refreshed.setdefault('name', record.get('name'))
            refreshed.setdefault('uri', record.get('uri'))
            refreshed.setdefault('mimeType', record.get('mimeType') or 'audio/wav')
            record = refreshed
        if not record.get('uri'):
            raise GeminiError('Gemini 没有返回音频地址。本次不会改用千问。')
        return record
    except Exception:
        _delete_file(record, key)
        raise


def _interaction_status(payload):
    status = payload.get('status')
    if not status and isinstance(payload.get('interaction'), dict):
        status = payload['interaction'].get('status')
    return str(status or '').lower()


def _interaction_id(payload):
    ident = payload.get('id')
    if not ident and isinstance(payload.get('interaction'), dict):
        ident = payload['interaction'].get('id')
    return str(ident or '').strip()


def _interaction_url(ident):
    if ident.startswith('http://') or ident.startswith('https://'):
        return ident
    ident = ident.removeprefix('/')
    if ident.startswith('v1beta/'):
        return ORIGIN + '/' + ident
    if not ident.startswith('interactions/'):
        ident = 'interactions/' + ident
    return ORIGIN + '/v1beta/' + ident


def _delete_file(record, key):
    name = str((record or {}).get('name') or '').strip()
    if not name:
        return
    try:
        _request('DELETE', ORIGIN + '/v1beta/' + name.lstrip('/'), key, timeout=60)
    except (GeminiError, OSError, TimeoutError):
        return


def create_and_wait(uploaded, duration, key):
    mode = transcription_mode(duration)
    payload = {
        'model': GEMINI_MODEL,
        'background': True,
        'input': [{
            'type': 'audio',
            'uri': uploaded['uri'],
            'mime_type': uploaded.get('mimeType') or uploaded.get('mime_type') or 'audio/wav',
        }],
        'generation_config': {'transcription_config': {'mode': mode}},
    }
    status, _headers, body = _request(
        'POST', ORIGIN + '/v1beta/interactions', key,
        data=json.dumps(payload).encode(),
        headers={'Content-Type': 'application/json', 'Accept': 'application/json'},
        timeout=180)
    _ensure_ok(status, 'Gemini 语音识别')
    result = _json_body(body)
    deadline = time.monotonic() + min(6 * 3600, max(20 * 60, float(duration) * 2))
    while _interaction_status(result) in _PENDING:
        if time.monotonic() > deadline:
            raise GeminiError('Gemini 语音识别超时。本次不会改用千问。')
        ident = _interaction_id(result)
        if not ident:
            raise GeminiError('Gemini 没有返回识别任务编号。本次不会改用千问。')
        time.sleep(POLL_SECONDS)
        status, _headers, body = _request('GET', _interaction_url(ident), key, timeout=60)
        _ensure_ok(status, 'Gemini 语音识别')
        result = _json_body(body)
    state = _interaction_status(result)
    if state in _FAILED:
        raise GeminiError('Gemini 语音识别失败。本次不会改用千问。')
    return result


def transcribe_audio(path, duration, progress=None, environ=None):
    """Upload one audio file and return Qianwen-shaped segments. Never calls Qianwen."""
    key = require_configured(environ=environ)
    duration = float(duration)
    if duration <= 0:
        raise GeminiError('音频时长无效，没有交给 Gemini。本次不会改用千问。')
    if progress:
        progress('gemini_uploading')
    uploaded = upload_audio(Path(path), key)
    try:
        if progress:
            progress('gemini_transcribing')
        payload = create_and_wait(uploaded, duration, key)
        return transcript_from_payload(payload, duration)
    finally:
        _delete_file(uploaded, key)
```

### FILE: index.html
```text
<!doctype html>
<html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>网页音视频转文字稿（由千问提供语音识别支持）</title>
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAACAAAAAgCAYAAABzenr0AAAJiElEQVR4nJ2XeYxfVRXHP/e+937L/GZ+s7TMdKbr1JmWFijSIpTFWjWgVhIT3IMIAWLEaDTxL2NMqQjGPyAGFwwJYZEYgtawlpaCtGBqCwIGFKGWlhY6023aWX7re3cx573fTJdATHzJ/b33u/e+c8495/s95zz4gOuRR3zwvPeh914Div/78kpkiCyR+UE71On7vfKglFLuzI3r16fGwC3/W+0tolmJqDNkeK83gOeUNXVSt7yTLWzcF69uK0RfdM5egGMWnoKHwHpw3ivnT74szwrlZV7W5dDIPjDW0QR1zGteN1ZvvGGZ2nGmLjU9Ifc7/0ZhaKH7dTFUN+SLiiQBY8CaVKDIbRmbKU71ebDu5Nxp6x60+E1D3IQ4dg+MxPo7G1ZRl61ihJp2+z2vEMyebZ/s7QuuPDGG9dZ5Z6xyaOWCAG8AE+OUToVPx8i5043x08+teXlMrJwRVZ4dBieOuWeK6KtGVmElHPp5CCTmPbPt92f3BVdWjhP3V0eDHlMPdRAFZWf02Uf+qQca4zqIclpZtDNoY1U6rFfaobRv3WXInJU5lEapoLuowihUwbHDJi506SvHEr63QSm3fhuBoFTdA2HfgfjttnJu4YIdm1m66z7dKC9mx6d+xPKX7mfO6E5MzyB7z/0Cu+dfxFTsSYzBao0EbyY0ZOGQkXrHwyVzNe3K8efdnkIe58OQStXudUmwbMNarJY4dO9hYaj0wuoEuvTSds17o+RffZnCrpdoe/s1/IRB7z/Akud+yyU77mVOPEWYi9DG4YxPFRoHsYVEnn12v7BfMz+X8JtnxzheF5gpFTe99jBYiRvzhQ0ptSxJb5ALda2CS2IJosJbTfXocWzToKoNmIqx45ZZu7Zy2eM/Y9m7rxHlIpQPUIlPDZCResDDRf2ajxQNtzxxjPGwg75OLWsi2Ae5IDAEvaI747ZSRXFfbDLwZEcwNBOFk2M1Y6g3UFM1bBWiffu54LE7WfPiQ/TYBlaHqSfE5aalfKhk2PDUMZJyDx8bKhIJOjLSex2k1C3NGJB4opQ6AmKnWgZ4EqfxVjY4vByvmaCqdXwlwR5vMu+5jVzx+/X0Hj5I7ANi41ndrxluM2x48iiN9m7OW5jHOpN6JaNehg/tCWYMcJY09aX0kZ1pMG3LGy71RuqeRpIaQa2BmqzRrAa073qRwe1PUQ8Vl/bDcMnw002Z8nPnFzDGYrzKDJCc0TJEWC1XeGqqFE5nJ7Z4o3HOZwYZ28pIWgCDS0DSYb46yvuNiC3d53NJHyxps9z69BhxRw/nzCuQJEby7gxFTktgKlsIUxDaVjbLEDkzUjpNQ1sMSSzOBoTijfETPN0xzMPrvs1V6y5iRSnm1s1Habb3sGxeDpO03N5KuDblq2RpnxniTjHAtLKYxCfDgEwEKB3irYLYZ+FIFGFlgtEa3H/21ez6+Ne55opFrJkX85OnjjKen8XwrCLjddBKEypS8OWVoRg2qcQRE0nUQv4ZIfAZ+4icBZ8jsJLHNaH1OBsRJh6OHeXZ0hAPf+4mqisv51urinx0juXO5w7T1xuypu8E5WiEnkKTclSnPWzQHsUUAxkVDk6Uufs/a4jyAV6Zkx5wFpXyN4B32hYw+P5GDuUG2DOwlKE3OukZfZ0jdPHQ8NW8/Onr6V48l68sVSyfZfndi4e45sJ3WTF3HJpNcVOrQGRhEwwldYsLFD2RwSdVrM9nFGAaA4IvIPKOnWuv5eVqmaneRbBkKX9o/oDnCkvZv3gltdWfYHFnwCcHYVmX4a7tx/nqee+yoryP6ogoNSlws5KvUFpKgSDAowNFRB1tGymsTguBc6S13HlH50CZI9d/k7yDgrNUVp7HvvPPoyOCOZHl0nmKJR0xt28Z40srDrBy/ij1o5pcJIqnzyWYcXgvVHY4m2AannwpJK/q1NzJraH8xFjlfJiW2CCw9KsstcZe0xEZuoQfGi4eCBkqJfz48TGCNsfaRSPUDk2lMUykXgtS5eRyahlap/2ATrOPwL5JKWxwVDzgBN20QCjcblFGXOd1xt2g9V/ev7g/YLCYcNvm40wVuhnsmKJRN+RyGY2lrKR9TSpHqGZx0tGk6E5SruUKUNS19HD50zCgA5cmoek2q5UVs/jB6oGARYWEnz9zgqSjm2XdeY4cqxIbizYN6VPSk0qXpbRCazFaRAvhBBsWk2bWhI6whkkgf2oIvKSYrK1KG7WZnCD1fEBnyreO48rdLO2LGK87Eh9RixXtOdXygMviLXUkTRpSfAQHRtoSnI9QTFBreHQIkUlxT2pAvZLU47YwK5eneGD1gGZh3nD71nF0Zzdn94UkiSXU0paF1EyIDyX2mrTCKfmRU4sRNo15WGinac6iOPEGj22qsqm5QA2dC5MVV5sx4MDI5Eh7KWyEYVgwxvpAK3X5/IC5UcxtW8ZRXV0M9QZYqQkoAjzGB0w2A1TBYmKDEcSL/anrxZUJ2lfAhITj7/LgCxPcfeQ6v+D8BSqpu8bE8fpoVhW9V/c9+sL+StO+ogvKJw6XWIin6vxi6wSuvSt1e2LcycKixEtBymedS2gvaTp6Ispn5Sn3RZQHcnTMLVDq04SVPdz1F8Wvxm6mb3iFK3eFvlJL/rFnx6MHBLVpTyht2XUP7L12+JzBB7Vzdrzi1J6Ddd3bnWfwrKjlTkknGVtE8d4xxar8X/nakpdo1COqTajEYZrvJ5uCk4DJhmH3oRK7Js+nf+4cXyyXbKk9Cif3vnfTH29ecK/oDkW5fLHcs/aWp4Mbrrt7YNngzWFRM7yww0VYL0KyLiKrYjKERm05z+aD5/LEv7oxxmHSPBJCkAMdSe5DKU2hrcC8xTkVFtp0oZ0wfn/kTwf+vvvJ6YOr6ZT45TsOFN/c8svZy9ddc9OsxcM3Fsodc4VFadRbne+0ASl1JVElpCcXIVGYUVFSyHTXM73PShpo1I7rsZFH9r/1zh3NeZ85uPOHqt6K5snrGw+Oll594ncdnd2DS+YuW35ZrtS1OIzynToIQuetyhqKTLxOP61sWnOE99PsUWk2Et45wjBQtUZyVDWq+6qHRncePMy/yyuvmNz+XVWZ1qlONUCuz27y+dwbb+X2vfB82KwcDlwxVm02p1whVlQh31nSzkaq3pzwOpAWutVN2VzaZTaTitP1yJvudh0m7c4obQ4XOpNFn7/RnjUfu3mdkpI5c33op7fg4s3W+vJt2X0bsLTj5Dv9q/DpJDDagZL/27ZB79qZbxWWg/+wr2VZ/y8vPTaWMGoQDAAAAABJRU5ErkJggg==">
<meta name="theme-color" content="#245491">
<meta name="color-scheme" content="light">
<style>
:root{color-scheme:light !important}
body{font:16px/1.7 -apple-system,BlinkMacSystemFont,sans-serif;color:#24322d;background:#f4f6f3;max-width:920px;margin:48px auto;padding:0 24px}h1{font-size:32px}h1 button{font-size:14px;padding:6px 10px;font-weight:normal;vertical-align:middle;white-space:nowrap}input,button,.action{font:inherit;padding:10px 14px;border:1px solid #c6d1ca;border-radius:8px}input[type=url]{flex:1;min-width:180px}button,.action,a.action{background:#245441;color:white;cursor:pointer;text-decoration:none;display:inline-block;white-space:nowrap;flex-shrink:0}form,.actions{display:flex;gap:12px;flex-wrap:wrap}article{background:white;padding:24px;border:1px solid #e0e7e1;border-radius:12px;margin:20px 0}small{color:#62736b}a{color:#245441}#message{color:#8b4520;white-space:pre-line}#message.success{color:#176538;background:#eaf7ee;padding:12px;border-radius:8px}#message.failure{color:#a52222;background:#fff0f0;padding:12px;border-radius:8px}.delete-result{font-weight:bold;white-space:pre-wrap}.notice{background:#fff3cd;color:#9c0006;padding:14px 18px;border-left:4px solid #b07800;font-weight:bold}.secondary{background:white;color:#245441}
#url::placeholder{color:#757575;opacity:1}#upload-zone{background:#fff;color:#757575;font:inherit;text-align:center;border:1px dashed #c6d1ca;border-radius:8px;padding:12px 14px;cursor:pointer;flex-basis:100%;box-sizing:border-box}#file-name{display:block;font-size:14px;color:#000}#form input[type=url]{order:0}#form button{order:1}#upload-zone{order:2}#qianwen-login{background:#004B93;border-color:#004B93}#qianwen-login:hover{background:#003B75}#form button{background:#D65A00;border-color:#D65A00}#form button:hover{background:#B94D00}.retry-task{background:#FFD54F;border-color:#FFD54F;color:#24322d}.retry-task:hover{background:#FFC928;border-color:#FFC928}#runtime-show,#api-access{background:#169bb4;border-color:#169bb4}#runtime-show:hover,#api-access:hover{background:#127e93}#runtime-dialog{width:min(850px,90vw);max-height:85vh;border:1px solid #c6d1ca;border-radius:12px;overflow:auto}#runtime-dialog img{max-width:100%;border:1px solid #ddd}#runtime-dialog::backdrop{background:#0005}.tool-logo{width:122px;height:122px;object-fit:contain;flex:none;margin-right:16px;transform:translate(-6.67px,-3px);transform-origin:top left}h1{display:flex;align-items:flex-start;line-height:1;margin-bottom:16px}.tool-title{color:#287FB8;font-size:58px;line-height:1;font-weight:inherit;min-width:0}.tool-title-main,.tool-title-support{display:block}.tool-title-support{font-size:39px;margin-top:8px;margin-left:-.58em}@media(max-width:800px){.tool-title{font-size:clamp(20px,5.5vw,58px)}.tool-title-support{font-size:.6724em;margin-top:.1333em}.tool-logo{width:2.1034em;height:2.1034em}h1{font-size:clamp(20px,5.5vw,58px)}}.title-actions{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:24px}.title-actions button{font-size:14px;padding:6px 10px;font-weight:normal}article{margin-right:24px}article h2{line-height:1.3;margin-top:10px;margin-bottom:8px}article>p:not(.actions){line-height:1.35;margin-top:8px;margin-bottom:8px}@media(max-width:600px){article{margin-right:0}}article .action{background:#16A34A;border-color:#16A34A;color:#fff}article .action:hover{background:#15803D;border-color:#15803D}
.status-line{display:flex;align-items:center;justify-content:flex-start;gap:8px;flex-wrap:wrap}.quick-summary{margin:0;background:#1593D4;border-color:#1593D4;color:#fff;padding:6px 14px;white-space:nowrap}.quick-summary:hover{background:#0E7EB8;border-color:#0E7EB8}.quick-summary.done{background:#16A34A;border-color:#16A34A}.quick-summary.done:hover{background:#15803D;border-color:#15803D}.quick-summary.pending{background:#5B7C99;border-color:#5B7C99}.quick-summary.pending:hover{background:#4A6A86;border-color:#4A6A86}
#workspace{display:flex;align-items:flex-start;width:100%}#tool{width:100%;min-width:0}#summary-pane[hidden]{display:none}body.summary-open{max-width:none}body.summary-open #workspace{width:100%;gap:32px;align-items:stretch}body.summary-open #tool,body.summary-open #summary-pane{flex:1 1 0;width:0;min-width:0;max-width:none}body.summary-open article{margin-right:0}#summary-pane{position:relative}#summary-tools[hidden]{display:none}
.summary-head{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 8px;flex:none}.summary-head h2{margin:0;font-size:25px;line-height:1.3;color:#1593D4}#summary-collapse{font-size:16px}.summary-task{margin:0 0 8px;font-weight:bold;flex:none}.summary-card{position:relative;width:100%;box-sizing:border-box;overflow:visible;background:#fff;border:1px solid #e0e7e1;border-radius:12px;padding:16px 18px;font-size:18px}.summary-body{overflow:visible;line-height:1.65}.summary-body.pending{color:#62736b}.summary-body.error{color:#a52222;font-weight:bold}.summary-saved{flex:none;margin:0}#summary-result{display:flow-root}#summary-tools{margin-top:16px;padding-top:14px;border-top:1px solid #c6d1ca}.summary-body h1{font-size:27px;line-height:1.35;margin:8px 0}.summary-body h2{font-size:23px;line-height:1.35;margin:16px 0 8px}.summary-body h3{font-size:19px;line-height:1.35;margin:14px 0 6px}.summary-body p{margin:8px 0;overflow-wrap:anywhere}.summary-body ol,.summary-body ul{margin:8px 0;padding-left:1.4em}.summary-body li{margin:4px 0}.summary-body code,.summary-body pre{background:#eef3f0;border-radius:6px}.summary-body code{padding:0 4px}.summary-body pre{padding:12px;overflow:auto}.summary-saved{color:#176538}#summary-pane{display:flex;flex-direction:column}#summary-api-panel{position:absolute;top:0;left:0;right:0;z-index:2;box-sizing:border-box;margin:0;background:#fff;border:1px solid #e0e7e1;border-radius:12px;padding:16px 18px}#summary-api-panel[hidden],#summary-tools[hidden],#summary-result[hidden],#summary-task[hidden],#summary-card[hidden]{display:none}#summary-api-form{display:flex;flex-direction:column;align-items:stretch;margin:0;padding-top:0;border-top:none}#summary-api-form[hidden]{display:none}#summary-api-form p{margin:4px 0}#summary-api-form label{display:block;margin:4px 0 2px}#summary-api-form input{width:100%;box-sizing:border-box;padding:4px 8px}#summary-api-form button{align-self:flex-start;background:#1593D4;border-color:#1593D4;color:#fff;padding:6px 14px}#summary-api-status{display:flex;align-items:center;gap:8px;margin:0 0 8px;font-size:14px;color:#176538}#summary-api-status[hidden]{display:none}#summary-api-key-state,#gemini-api-key-state{color:#176538}#summary-api-form .api-group{font-weight:bold;margin:12px 0 4px}#summary-api-form .api-group:first-child{margin-top:0}#summary-api-form .api-hint{color:#62736b;font-size:14px;margin:0 0 4px}#summary-api-note{color:#8b4520}#summary-result.pending{color:#62736b}#summary-result.error{color:#a52222;font-weight:bold}#summary-again-error{margin:8px 0 0;color:#a52222;font-weight:bold;font-size:16px}#summary-again-error:empty{display:none}.summary-actions{display:flex;justify-content:flex-end;margin:12px 0 0}#summary-again{background:#1593D4;border-color:#1593D4;color:#fff;padding:6px 14px;font-size:16px}#summary-again:hover{background:#0E7EB8;border-color:#0E7EB8}#summary-again:disabled{opacity:.7;cursor:default}</style>
<div id="workspace"><div id="tool">
<h1><img class="tool-logo" src="/icons/app-icon.svg" alt="工具Logo"><span class="tool-title"><span class="tool-title-main">网页音视频转文字稿</span><span class="tool-title-support">（由千问提供语音识别支持）</span></span></h1>
<div class="title-actions"><button type="button" id="qianwen-login">正在验证登录</button> <button type="button" id="runtime-show">显示任务状态</button> <button type="button" id="api-access">API接入</button></div>
<p>粘贴网页链接，后台下载并默认交给千问识别语音、区分发言人，生成带时间戳、以视频标题命名的 Word。</p>
<form id="form" autocomplete="off"><input id="url" autocomplete="off" aria-label="音视频网页链接" type="url" placeholder="粘贴YouTube、B站、小宇宙等音视频网页链接"><label id="upload-zone" tabindex="0">点击或将音视频文件拖拽到此处上传<input id="media-file" type="file" accept="audio/*,video/*,.mkv,.flac,.opus" hidden><span id="file-name"></span></label><button>开始生成文稿</button></form>
<p class="actions"><span id="login-status" role="status">正在读取登录千问状态…</span></p><p id="message" role="status"></p>
<p class="notice">本文稿内容为语音模型识别结果，需要注意：可能有错别字和识别不准确之处。</p>
<p><small>Word 保存到“下载/网页音视频转文字稿（由千问提供语音识别支持）”。音频将上传千问服务器；需要登录时点击上方“登录或打开千问”。完成后直接查看或打开所在位置。Word 完整性检查通过后自动将原音视频移入废纸篓并清理临时音轨。快速总结会在同一文件夹保存同名 Markdown。</small></p>
<div id="jobs"></div>
<dialog id="runtime-dialog"><button id="runtime-close" type="button">关闭状态窗口</button><h2>后台任务状态</h2><p>关闭此窗口只隐藏显示，不会停止后台任务。页面截图每几秒更新。</p><div id="runtime-content"></div></dialog>
</div>
<aside id="summary-pane" hidden aria-label="快速总结"><div id="summary-api-panel" hidden><p id="summary-api-status" hidden><span>API连接正常</span></p><form id="summary-api-form" autocomplete="off"><p class="api-group">总结 API</p><label>地址<input id="summary-api-url" name="summary-api-url" type="url" autocomplete="off" placeholder="https://你的服务/v1/chat/completions"></label><label>总结密钥<input id="summary-api-key" name="summary-api-key" type="password" autocomplete="new-password" placeholder="没有密钥可留空"></label><p id="summary-api-key-state"></p><label>模型<input id="summary-api-model" name="summary-api-model" type="text" autocomplete="off" placeholder="可选"></label><p class="api-group">Gemini 语音识别</p><p class="api-hint">YouTube 和 X 使用这一栏。其他网站和本地文件仍走千问。</p><label>Gemini 密钥<input id="gemini-api-key" name="gemini-api-key" type="password" autocomplete="new-password" placeholder="留空表示不修改已保存的密钥"></label><p id="gemini-api-key-state"></p><button type="submit">保存</button><p id="summary-api-note"></p></form></div><div class="summary-card" id="summary-card"><div class="summary-head"><h2 id="summary-heading">快速总结</h2><button type="button" id="summary-collapse" class="secondary">收起</button></div><p id="summary-task" class="summary-task"></p><div id="summary-body" class="summary-body"><div id="summary-result"></div><div id="summary-tools"><p id="summary-saved" class="summary-saved"></p><p id="summary-again-error"></p><p class="summary-actions"><button type="button" id="summary-again">重新总结</button></p></div></div></div></aside>
</div>
<script>

const historicalTaskTimes={};
const statusDialog=document.querySelector('#runtime-dialog');
document.querySelector('#runtime-close').onclick=()=>statusDialog.close();
document.querySelector('#runtime-show').onclick=()=>{statusDialog.showModal();refreshRuntime()};
async function refreshRuntime(){if(!statusDialog.open)return;let host=document.querySelector('#runtime-content');try{let response=await fetch('/runtime/status');if(!response.ok)throw Error('状态功能需要加载本次更新');let data=await response.json();host.replaceChildren();function row(text){let p=document.createElement('p');p.textContent=text;host.append(p)}row(data.browser);row('登录：'+(data.login.error||data.login.check_error||({valid:'已验证登录',required:'需要登录',unknown:'尚未确认'}[data.login.status]||'尚未确认')));for(let task of data.tasks){row(task.title+'：'+(stages[task.state]||task.state)+(task.error?'；'+task.error:'')+'；记录更新于 '+task.seconds_since_record_update+' 秒前'+(task.uploaded?'；已确认上传':''))}for(let page of data.pages){row('实际千问页面：'+(page.title||page.url));let img=document.createElement('img');img.alt='正在运行的千问页面截图';img.src='/runtime/page/'+page.index+'?at='+data.at;host.append(img)}if(!data.pages.length)row('当前暂无共享浏览器页面截图；旧任务还未接入共享浏览器时无法显示其实时页面。')}catch(e){host.textContent=e.message}}
setInterval(refreshRuntime,3000);
const stages={youtube_verifying:'等待YouTube人工验证：请在弹出的窗口完成登录或验证，完成后关闭窗口，工具自动重试',queued:'排队中',downloading:'正在下载',downloaded:'下载完成',diarizing:'正在准备千问识别',transcribing:'正在准备千问识别',cloud_preparing:'正在准备上传音频',cloud_transcribing:'等待千问处理结果或加载文稿页面',extracting_audio:'正在提取音频',gemini_uploading:'正在把音频交给 Gemini',gemini_transcribing:'正在等待 Gemini 语音识别',cloud_connecting:'正在连接千问并检查登录',cloud_uploading:'正在向千问上传音频',cloud_confirming_upload:'等待千问页面确认上传记录（尚未确认成功）',retry_waiting:'页面加载超时，稍后自动重试',generating_document:'正在生成并检查 Word 文稿',cleaning:'Word 已生成，正在清理原音视频和临时文件',cloud_exporting:'正在导出千问原文 Word',completed:'Word 已生成，可以查看',login_required:'需要重新登录千问',failed:'处理失败，进度已保留'};
const msg=document.querySelector('#message');
let deleteNoticeTimer;
function renderDeletionResult(target,result){target.replaceChildren();let heading=document.createElement('div');heading.textContent=result.status==='success'?'删除成功':result.status==='pending'?'正在同步删除…':'删除失败';heading.style.color=result.status==='success'?'#176538':result.status==='pending'?'#8b4520':'#a52222';target.append(heading);if(result.elements){for(let element of result.elements){let row=document.createElement('div');row.textContent=element.label+'：'+element.detail;row.style.color=(element.status==='success'||(!element.status&&/^(删除成功|无需删除|未找到对应千问记录)/.test(element.detail)))?'#176538':element.status==='pending'?'#8b4520':'#a52222';target.append(row)}}else{let row=document.createElement('div');row.textContent=result.message;row.style.color=result.status==='success'?'#176538':'#a52222';target.append(row)}}
function showDeletionResult(result,success){clearTimeout(deleteNoticeTimer);msg.className=success?'success':'failure';renderDeletionResult(msg,result);let displayed=msg.textContent;if(success){deleteNoticeTimer=setTimeout(()=>{if(msg.className==='success'&&msg.textContent===displayed){msg.replaceChildren();msg.className=''}},3000)}}
const deletedTaskIds=new Set();const deletionResults=new Map();let refreshSequence=0;let visibleJobs=[];
async function requireControls(){let h=await(await fetch('/health')).json();if(!h.task_controls)throw Error('请双击“加载本次更新.command”，让网页服务加载登录和删除功能。')}
document.querySelector('#qianwen-login').onclick=async()=>{try{await requireControls();let r=await post('/qianwen/login',{});msg.textContent=r.message}catch(e){msg.textContent=e.message}};
let loginPrompted=false;
async function refreshLogin(){try{let h=await(await fetch('/health')).json();if(!h.task_controls){document.querySelector('#login-status').textContent='新功能需要加载本次更新';return}let s=await(await fetch('/qianwen/status')).json();let verified=s.status==='valid'&&Date.now()/1000-s.checked_at<180;document.querySelector('#qianwen-login').textContent=verified?'已登录千问':s.status==='required'?'需登录千问':s.check_error?'登录状态待确认':'正在验证登录';if(verified)loginPrompted=false;if(s.status==='required'&&!loginPrompted){loginPrompted=true;alert('千问未登录或登录已失效，请点击标题旁的登录按钮，完成登录后重试任务。');}let text=s.window_open?'请在千问窗口中完成登录，完成后关闭窗口':s.status==='required'?'千问需要重新登录，请点击标题旁的“登录或打开千问”按钮':s.last_success?'最近成功转写：'+new Date(s.last_success*1000).toLocaleString()+'；任务中会继续验证登录':'登录状态待验证，可能千问未登录；首次使用请点击“登录或打开千问”完成登录';document.querySelector('#login-status').textContent=s.error||(s.check_error?'暂时无法验证千问登录：'+s.check_error:text);if(s.error&&msg.textContent.startsWith('正在打开千问登录窗口')){msg.textContent='打开失败：'+s.error;msg.style.color='#a52222'}}catch(e){document.querySelector('#login-status').textContent='暂时无法读取登录状态'}}
function showDuplicate(numbers){let dialog=document.querySelector('#duplicate-warning');if(!dialog){dialog=document.createElement('dialog');dialog.id='duplicate-warning';let text=document.createElement('p');text.style.color='#c62828';text.style.fontWeight='bold';text.setAttribute('role','alert');dialog.append(text);let close=document.createElement('button');close.textContent='知道了';close.onclick=()=>dialog.close();dialog.append(close);document.body.append(dialog)}dialog.querySelector('p').textContent='当前任务有重复。与序号 '+numbers.join('、')+' 的任务记录重复。';if(!dialog.open)dialog.showModal();msg.style.color='#c62828';msg.style.fontWeight='bold';}
async function post(url,data){let r=await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});let j=await r.json();if(!r.ok){if(j.duplicate)showDuplicate(j.task_numbers);let error=Error(j.error);error.deletionResult=j.deletion_result;error.apiFailed=!!j.api_failed;throw error}return j}
let selectedFile=null;
const zone=document.querySelector('#upload-zone'),picker=document.querySelector('#media-file'),urlInput=document.querySelector('#url');
function selectFile(file){if(!file)return;selectedFile=file;urlInput.value='';document.querySelector('#file-name').textContent=file.name}
picker.onchange=()=>selectFile(picker.files[0]);
zone.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();picker.click()}};
zone.ondragover=e=>{e.preventDefault()};zone.ondrop=e=>{e.preventDefault();if(e.dataTransfer.files.length!==1){msg.textContent='每次请选择一个音视频文件';return}selectFile(e.dataTransfer.files[0])};
urlInput.oninput=()=>{if(urlInput.value){selectedFile=null;picker.value='';document.querySelector('#file-name').textContent=''}};
document.querySelector('#form').onsubmit=async e=>{e.preventDefault();msg.style.color='';msg.style.fontWeight='';try{if('qianwen'==='qianwen'){let health=await(await fetch('/health')).json();if(!health.engines?.includes('qianwen'))throw Error('网页服务需要加载新版。请完成登录千问配置后再试。')}if(selectedFile){let h=await(await fetch('/health')).json();if(!h.local_upload)throw Error('请双击“加载本次更新.command”启用本地文件入口。');let button=document.querySelector('#form button');button.disabled=true;msg.textContent='正在将文件交给本机后台，请稍候…';try{let r=await fetch('/upload',{method:'POST',headers:{'Content-Type':'application/octet-stream','X-File-Name':encodeURIComponent(selectedFile.name)},body:selectedFile});let j=await r.json();if(!r.ok){if(j.duplicate)showDuplicate(j.task_numbers);throw Error(j.error)}showSubmittedJob(j.job);msg.textContent=j.job?.state==='completed'?'这个链接已有完成的任务，已显示对应记录。':'任务 '+(j.job?.task_number||'')+' 已加入后台队列。'}finally{button.disabled=false}}else{if(!urlInput.value.trim())throw Error('请粘贴链接或选择音视频文件');let result=await post('/jobs',{url:urlInput.value,engine:'qianwen'});showSubmittedJob(result.job);msg.textContent=result.job?.state==='completed'?'这个链接已有完成的任务，已显示对应记录。':'任务 '+(result.job?.task_number||'')+' 已加入后台队列。'}deletedTaskIds.clear();selectedFile=null;picker.value='';document.querySelector('#file-name').textContent='';document.querySelector('#url').value='';await refresh()}catch(e){msg.textContent=e.message}};
function taskHeading(j){return (j.task_number?j.task_number+' - ':'')+unnumberedHeading(j)}
function unnumberedHeading(j){let title=j.title;if(j.state==='queued')return '待处理 · '+(title||'正在获取标题（'+new URL(j.url).hostname+' / '+(new URL(j.url).searchParams.get('v')||new URL(j.url).pathname.split('/').filter(Boolean).pop()||j.id)+'）');return title||'正在获取标题 · '+j.id}
function link(text,url,style){let a=document.createElement('a');a.textContent=text;a.href=url;if(style)a.className=style;return a}
async function refreshDeletions(){try{let r=await fetch('/deletions');if(!r.ok)return;let reports=await r.json();for(let [id,report] of Object.entries(reports)){if(report.status==='pending'){deletionResults.set(id,report)}else if(deletionResults.get(id)?.status==='pending'){if(report.status==='success'){deletedTaskIds.add(id);deletionResults.delete(id);showDeletionResult(report,true)}else{deletionResults.set(id,report);showDeletionResult(report,false)}}}}catch(e){}}
function canQuickSummary(job){return !!job&&!!job.has_document}
function summaryButtonState(job,inFlight){if(inFlight)return {label:'正在总结',kind:'pending'};if(job&&job.has_summary)return {label:'已总结',kind:'done'};return {label:'快速总结',kind:'ready'}}
let summaryBaseWidth=null;let summaryRequest=0;let summaryTaskId=null;let paneMode='summary';let apiPanelOpen=false;const summaryMemory=new Map();const summarizingIds=new Set();
function paintSummaryButton(button,job){const state=summaryButtonState(job,summarizingIds.has(job.id));button.className='quick-summary '+state.kind;button.textContent=state.label}
function markSummarizing(id,active){if(active)summarizingIds.add(id);else summarizingIds.delete(id);const button=document.querySelector('article[data-task-id="'+id+'"] button.quick-summary');const job=visibleJobs.find(item=>item.id===id);if(button&&job)paintSummaryButton(button,job)}
function noteSummarySaved(id){const job=visibleJobs.find(item=>item.id===id);if(job)job.has_summary=true}
function alignSummaryCard(){const pane=document.querySelector('#summary-pane');const card=document.querySelector('#summary-card');if(pane)pane.style.paddingTop='0px';if(!document.body.classList.contains('summary-open')||!summaryTaskId){if(card)card.style.marginTop='0px';return}const article=document.querySelector('article[data-task-id="'+summaryTaskId+'"]');if(!article||!pane||!card)return;card.style.marginTop='0px';const top=article.getBoundingClientRect().top-pane.getBoundingClientRect().top;card.style.marginTop=Math.max(0,Math.round(top))+'px';card.style.height='auto';card.style.top=''}
function summaryClickAction(open,currentId,jobId,currentMode,mode){const shown=currentMode||'summary';const next=mode||'summary';return open&&currentId===jobId&&shown===next?'close':'show'}
function equalColumnWidths(container,gap){const each=Math.max(0,(container-gap)/2);return {left:each,right:each}}
function paneColumnWidths(container,gap,titleCap){const inner=Math.max(0,container-gap);const equal=inner/2;if(equal<=titleCap)return {left:equal,right:equal};return {left:titleCap,right:inner-titleCap}}
function summaryExtraFor(baseWidth){const target=920*2+32+48;const extra=Math.round(target-(baseWidth||1100));return Math.min(1200,Math.max(200,extra))}
function apiAccessAction(paneOpen,mode,apiOpen){const beside=paneOpen&&(mode==='summary'||mode==='word');if(apiOpen)return beside?'hide-panel':'close-pane';return paneOpen?'show-beside':'open-only'}
function summaryFailureText(message,apiFailed){const text=message||'总结失败';if(!(apiFailed||text==='还没有配置 API')||text.includes('API接入'))return text;return text+'。请点击顶部“API接入”。'}
function summaryMarksApiConnected(result){return !!result&&result.from_file!==true}
function summaryPendingWait(hasMemory){return hasMemory?400:160}
function toolWindowBridge(){return window.webkit&&window.webkit.messageHandlers&&window.webkit.messageHandlers.toolWindow}
function expandSummaryWindow(){if(summaryBaseWidth==null)summaryBaseWidth=window.outerWidth||1100;const extra=summaryExtraFor(summaryBaseWidth);const bridge=toolWindowBridge();if(bridge){bridge.postMessage({action:'expand',extra:extra});return}const before=window.outerWidth;const target=summaryBaseWidth+extra;try{window.resizeTo(target,window.outerHeight)}catch(e){}if(Math.abs(window.outerWidth-before)<8){try{window.resizeBy(target-window.outerWidth,0)}catch(e){}}}
function restoreSummaryWindow(){const bridge=toolWindowBridge();if(bridge){bridge.postMessage({action:'restore'});return}if(summaryBaseWidth!=null){try{window.resizeTo(summaryBaseWidth,window.outerHeight)}catch(e){}}}
function setApiConnected(connected){document.querySelector('#summary-api-form').hidden=false;document.querySelector('#summary-api-status').hidden=!connected;if(connected)document.querySelector('#summary-api-note').textContent=''}
function applySummaryConfig(data){document.querySelector('#summary-api-url').value=data.file_url||'';document.querySelector('#summary-api-model').value=data.file_model||'';const key=document.querySelector('#summary-api-key');key.value='';document.querySelector('#summary-api-key-state').textContent=data.has_file_key?'已保存密钥':'尚未保存密钥';const geminiKey=document.querySelector('#gemini-api-key');geminiKey.value='';document.querySelector('#gemini-api-key-state').textContent=data.has_gemini_key?'已保存密钥':(data.gemini_configured?'密钥由环境变量提供':'尚未保存密钥');document.querySelector('#summary-api-note').textContent=[data.notice,data.gemini_notice].filter(Boolean).join('')}
async function loadSummaryConfig(){try{const response=await fetch('/summary/config');const data=await response.json();if(!response.ok)throw Error(data.error||'暂时无法读取总结 API 配置');applySummaryConfig(data)}catch(e){document.querySelector('#summary-api-note').textContent=e.message}}
function syncPaneChrome(){const word=paneMode==='word';const summary=paneMode==='summary';const heading=word?'Word 文稿':(summary?'快速总结':'API接入');document.querySelector('#summary-heading').textContent=heading;document.querySelector('#summary-pane').setAttribute('aria-label',heading);document.querySelector('#summary-task').hidden=paneMode==='api';document.querySelector('#summary-result').hidden=paneMode==='api';document.querySelector('#summary-tools').hidden=!summary;document.querySelector('#summary-card').hidden=paneMode==='api';document.querySelector('#summary-api-panel').hidden=!apiPanelOpen}
function setPaneMode(mode){paneMode=mode;syncPaneChrome()}
function toggleApiAccess(){const paneOpen=document.body.classList.contains('summary-open');const action=apiAccessAction(paneOpen,paneMode,apiPanelOpen);if(action==='hide-panel'){apiPanelOpen=false;syncPaneChrome();alignSummaryCard();return}if(action==='close-pane'){closeSummaryPane();return}apiPanelOpen=true;if(action==='open-only'){paneMode='api';summaryTaskId=null;revealPane()}syncPaneChrome();loadSummaryConfig();alignSummaryCard()}
function designedTitleCap(){const source=document.querySelector('#tool h1');const probe=source.cloneNode(true);probe.setAttribute('aria-hidden','true');probe.style.cssText='position:absolute;left:0;top:0;visibility:hidden;width:max-content;max-width:none;margin:0;';const title=probe.querySelector('.tool-title');const support=probe.querySelector('.tool-title-support');const main=probe.querySelector('.tool-title-main');const logo=probe.querySelector('.tool-logo');title.style.fontSize='58px';title.style.lineHeight='1';support.style.fontSize='39px';support.style.marginTop='8px';support.style.marginLeft='-0.58em';support.style.whiteSpace='nowrap';main.style.whiteSpace='nowrap';logo.style.width='122px';logo.style.height='122px';logo.style.marginRight='16px';logo.style.flex='none';document.body.appendChild(probe);const box=probe.getBoundingClientRect();const textRight=Math.max(main.getBoundingClientRect().right,support.getBoundingClientRect().right);const margin=parseFloat(getComputedStyle(source).marginLeft)||0;const cap=Math.ceil(textRight-box.left+margin);probe.remove();return cap}
function applyTitleCap(){const tool=document.querySelector('#tool');if(!document.body.classList.contains('summary-open')){tool.style.maxWidth='';return}tool.style.maxWidth=designedTitleCap()+'px'}
function revealPane(){document.body.classList.add('summary-open');document.querySelector('#summary-pane').hidden=false;applyTitleCap();expandSummaryWindow();alignSummaryCard();requestAnimationFrame(()=>requestAnimationFrame(alignSummaryCard))}
function openSummaryPane(){revealPane();setPaneMode('summary');loadSummaryConfig()}
function closeSummaryPane(){summaryTaskId=null;paneMode='summary';apiPanelOpen=false;document.body.classList.remove('summary-open');document.querySelector('#summary-pane').hidden=true;applyTitleCap();restoreSummaryWindow()}
function showStoredSummary(result,resultBox,saved){resultBox.className='';if(result.html)resultBox.innerHTML=result.html;else resultBox.textContent=result.markdown||'';saved.style.color=result.saved?'#176538':'#a52222';saved.textContent=result.saved?('已保存在 Word 同一文件夹，文件名：'+result.filename):(result.save_error||'未能保存 Markdown 文件')}
function applySummaryResult(result){showStoredSummary(result,document.querySelector('#summary-result'),document.querySelector('#summary-saved'));if(summaryMarksApiConnected(result))setApiConnected(true);alignSummaryCard()}
function resetResummaryControl(){const button=document.querySelector('#summary-again');button.disabled=false;button.textContent='重新总结';document.querySelector('#summary-again-error').textContent=''}
function showSummaryTask(job){summaryTaskId=job.id;openSummaryPane();document.querySelector('#summary-task').textContent=taskHeading(job);resetResummaryControl()}
async function showWord(job){if(summaryClickAction(document.body.classList.contains('summary-open'),summaryTaskId,job.id,paneMode,'word')==='close'){++summaryRequest;closeSummaryPane();return}const seq=++summaryRequest;summaryTaskId=job.id;revealPane();setPaneMode('word');document.querySelector('#summary-task').textContent=taskHeading(job);const resultBox=document.querySelector('#summary-result');resultBox.className='pending';resultBox.textContent='正在打开文稿…';alignSummaryCard();try{const response=await fetch('/preview/'+job.id+'/body');const data=await response.json();if(!response.ok)throw Error(data.error||'无法打开文稿');if(seq!==summaryRequest)return;resultBox.className='';resultBox.innerHTML=data.html||'';alignSummaryCard()}catch(e){if(seq!==summaryRequest)return;resultBox.className='error';resultBox.textContent=e.message||'无法打开文稿';alignSummaryCard()}}
async function startSummary(job){if(summaryClickAction(document.body.classList.contains('summary-open'),summaryTaskId,job.id,paneMode,'summary')==='close'){++summaryRequest;closeSummaryPane();return}if(summarizingIds.has(job.id)){showSummaryTask(job);const resultBox=document.querySelector('#summary-result');const saved=document.querySelector('#summary-saved');const remembered=summaryMemory.get(job.id);if(remembered)showStoredSummary(remembered,resultBox,saved);else{saved.textContent='';saved.style.color='';resultBox.className='pending';resultBox.textContent='正在总结…'}alignSummaryCard();return}const willCallApi=!job.has_summary;const seq=++summaryRequest;showSummaryTask(job);const resultBox=document.querySelector('#summary-result');const saved=document.querySelector('#summary-saved');const remembered=summaryMemory.get(job.id);if(remembered)showStoredSummary(remembered,resultBox,saved);else{saved.textContent='';saved.style.color='';resultBox.className='';resultBox.textContent=''}alignSummaryCard();if(willCallApi)markSummarizing(job.id,true);const pendingTimer=setTimeout(()=>{if(seq!==summaryRequest)return;resultBox.className='pending';resultBox.textContent='正在总结…';alignSummaryCard()},summaryPendingWait(!!remembered));try{const result=await post('/summary/'+job.id,{});clearTimeout(pendingTimer);if(result.from_file||result.saved)noteSummarySaved(job.id);summaryMemory.set(job.id,result);if(seq!==summaryRequest)return;applySummaryResult(result)}catch(e){clearTimeout(pendingTimer);if(seq!==summaryRequest)return;resultBox.className='error';resultBox.textContent=summaryFailureText(e.message,e.apiFailed);if(e.apiFailed)setApiConnected(false);alignSummaryCard()}finally{if(willCallApi)markSummarizing(job.id,false)}}
async function reshowSummary(){if(!summaryTaskId)return;const jobId=summaryTaskId;const seq=++summaryRequest;const button=document.querySelector('#summary-again');const errorLine=document.querySelector('#summary-again-error');button.disabled=true;button.textContent='正在重新总结…';errorLine.textContent='';markSummarizing(jobId,true);try{const result=await post('/summary/'+jobId,{force:true});if(result.saved||result.from_file)noteSummarySaved(jobId);summaryMemory.set(jobId,result);if(seq!==summaryRequest)return;applySummaryResult(result)}catch(e){if(seq!==summaryRequest)return;errorLine.textContent=summaryFailureText(e.message,e.apiFailed);if(e.apiFailed)setApiConnected(false);alignSummaryCard()}finally{markSummarizing(jobId,false);if(seq===summaryRequest){button.disabled=false;button.textContent='重新总结'}}}
document.querySelector('#summary-again').onclick=()=>reshowSummary();
document.querySelector('#api-access').onclick=()=>toggleApiAccess();
document.querySelector('#summary-api-form').onsubmit=async e=>{e.preventDefault();const note=document.querySelector('#summary-api-note');note.textContent='正在保存并测试 API…';try{const response=await fetch('/summary/config',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({url:document.querySelector('#summary-api-url').value.trim(),api_key:document.querySelector('#summary-api-key').value,model:document.querySelector('#summary-api-model').value.trim(),gemini_api_key:document.querySelector('#gemini-api-key').value})});const savedConfig=await response.json();if(savedConfig.file_url!==undefined||savedConfig.has_file_key!==undefined)applySummaryConfig(savedConfig);if(!response.ok||savedConfig.api_ok===false){setApiConnected(false);note.textContent=savedConfig.error||'API 无法使用';return}if(savedConfig.summary_skipped){setApiConnected(false);note.textContent='总结 API 还没填写。需要快速总结时再保存地址。';return}const resultBox=document.querySelector('#summary-result');if(resultBox.classList.contains('error')){resultBox.textContent='';resultBox.className=''}setApiConnected(true);alignSummaryCard()}catch(err){setApiConnected(false);note.textContent=err.message}};
window.addEventListener('resize',()=>{applyTitleCap();alignSummaryCard()});window.addEventListener('scroll',alignSummaryCard,true);if(window.ResizeObserver){const summaryResize=new ResizeObserver(()=>alignSummaryCard());summaryResize.observe(document.querySelector('#tool'))}
document.querySelector('#summary-collapse').onclick=()=>closeSummaryPane();
function renderJobs(jobs){visibleJobs=jobs;jobs=jobs.filter(j=>!deletedTaskIds.has(j.id));jobs.sort((a,b)=>Number(a.state==='completed')-Number(b.state==='completed')||(a.task_number&&b.task_number?b.task_number-a.task_number:(b.created_at??historicalTaskTimes[b.id]??b.added_at??Infinity)-(a.created_at??historicalTaskTimes[a.id]??a.added_at??Infinity)));let host=document.querySelector('#jobs');host.replaceChildren();for(let j of jobs){let card=document.createElement('article');card.dataset.taskId=j.id;let h=document.createElement('h2');h.textContent=taskHeading(j);card.append(h);let p=document.createElement('p');let statusText=(j.document&&!j.has_document)?'Word 文件已不在原保存位置，重新提交链接可生成':(stages[j.state]||'状态暂未识别：'+String(j.state));if(j.state==='interrupted')statusText='任务已中断，进度已保留';if(j.qianwen_task_failed&&j.state==='failed')statusText='千问任务失败，进度已保留';if(canQuickSummary(j)){p.className='status-line';let statusLabel=document.createElement('span');statusLabel.textContent=statusText;p.append(statusLabel);let summarize=document.createElement('button');summarize.type='button';paintSummaryButton(summarize,j);summarize.onclick=()=>startSummary(j);p.append(summarize)}else p.textContent=statusText;card.append(p);if(j.source_kind==='local'){let source=document.createElement('p');source.textContent=j.source_label;card.append(source)}else card.append(link('原网页',j.url));let deletion=deletionResults.get(j.id)||j.deletion_result;if(deletion){let status=document.createElement('p');status.className='delete-result';status.setAttribute('role','alert');status.style.color=deletion.status==='failed'?'#a52222':'#8b4520';renderDeletionResult(status,deletion);card.append(status)}if(j.error){let err=document.createElement('p');err.textContent=j.error;card.append(err)}if(j.cloud_cleanup_state){let cloud=document.createElement('p');cloud.textContent=j.cloud_cleanup_state==='pending'?'Word 已保存，正在删除对应的千问记录…':j.cloud_cleanup_state==='completed'?'对应的千问记录已清理。':'Word 已保存；千问记录尚未清理：'+(j.cloud_cleanup_error||'请稍后在千问中检查');card.append(cloud)}if(j.cleanup_error){let note=document.createElement('p');note.textContent='Word 已生成，但部分临时文件未清理：'+j.cleanup_error;card.append(note)}if(j.has_document){let actions=document.createElement('p');actions.className='actions';let viewWord=document.createElement('button');viewWord.type='button';viewWord.className='action';viewWord.textContent='查看 Word 文稿';viewWord.onclick=()=>showWord(j);actions.append(viewWord);let reveal=document.createElement('button');reveal.type='button';reveal.className='secondary';reveal.textContent='打开文档所在位置';let revealStatus=document.createElement('small');revealStatus.setAttribute('role','status');reveal.onclick=async()=>{reveal.disabled=true;revealStatus.textContent='正在打开文件夹…';try{await post('/reveal/'+j.id,{});revealStatus.textContent='已打开 Finder 文件夹。';msg.textContent='已打开文档所在的 Finder 文件夹。'}catch(e){revealStatus.textContent='打开失败：'+e.message;msg.textContent='打开失败：'+e.message}finally{reveal.disabled=false}};actions.append(reveal);actions.append(revealStatus);card.append(actions);let note=document.createElement('small');note.textContent=j.temporary_files_removed?(j.media_trashed?'原音视频已移入废纸篓，临时音轨已清理。':'原音视频与临时音轨已清理。'):'Word 内容未经人工校对。';card.append(note)}let controls=document.createElement('p');controls.className='actions';if(j.state==='youtube_verifying'){let resume=document.createElement('button');resume.className='retry-task';resume.textContent='已关闭验证弹窗，重新开始任务';resume.onclick=async()=>{resume.disabled=true;try{let result=await post('/youtube/confirm/'+j.id,{});msg.textContent=result.message;await refresh()}catch(e){msg.textContent=e.message;resume.disabled=false}};controls.append(resume)}if(j.state==='failed'||j.state==='login_required'||j.state==='interrupted'){let retry=document.createElement('button');retry.textContent='重新开始任务';retry.className='retry-task';retry.onclick=async()=>{try{await post('/jobs',{url:j.url,engine:'qianwen',action:'restart'});await refresh()}catch(e){msg.textContent=e.message}};controls.append(retry)}let remove=document.createElement('button');remove.type='button';remove.className='secondary';remove.style.color='#a52222';remove.textContent='删除任务记录';if(deletion?.status==='pending'){remove.disabled=true;remove.textContent='正在同步删除…'}remove.onclick=async()=>{if(!confirm('删除“'+(j.title||j.id)+'”？将停止该任务，把本机任务文件和相关文稿移入废纸篓。同时删除对应的千问云端记录，云端删除后无法恢复。'))return;deletionResults.set(j.id,{status:'pending',message:'正在删除并同步到千问，请稍候…'});msg.className='';msg.textContent='正在删除并同步到千问，请稍候…';remove.disabled=true;remove.textContent='正在同步删除…';try{let health=await(await fetch('/health')).json();if(!health.cloud_delete)throw Error('请先双击加载本次更新.command启用千问同步删除');await requireControls();let r=await post('/delete/'+j.id,{});if(r.deletion_result?.status==='pending'){deletionResults.set(j.id,r.deletion_result);msg.className='';renderDeletionResult(msg,r.deletion_result);await refresh();return}deletedTaskIds.add(j.id);++refreshSequence;document.querySelectorAll('article[data-task-id="'+j.id+'"]').forEach(node=>node.remove());deletionResults.delete(j.id);showDeletionResult(r.deletion_result||{status:'success',message:r.message},true);await refresh()}catch(e){let message=e.deletionResult?.message||('删除失败\n工具任务列表记录：未删除成功\n本机文稿及任务文件：未确认删除成功\n对应的千问记录：未确认删除成功\n原因：'+e.message);let report=e.deletionResult||{status:'failed',message};deletionResults.set(j.id,report);showDeletionResult(report,false);let status=card.querySelector('.delete-result');if(!status){status=document.createElement('p');status.className='delete-result';status.setAttribute('role','alert');card.append(status)}status.style.color='#a52222';renderDeletionResult(status,report);remove.disabled=false;remove.textContent='删除任务记录'}};if(j.has_document){card.querySelector('.actions').append(remove)}else{controls.append(remove)}if(controls.children.length)card.append(controls);host.append(card)}alignSummaryCard()}
function showSubmittedJob(job){if(!job)throw Error('任务请求已接收，但后台版本较旧，未返回任务记录。请加载本次更新后刷新页面确认。');++refreshSequence;deletedTaskIds.delete(job.id);renderJobs([job,...visibleJobs.filter(j=>j.id!==job.id)]);document.querySelector('article[data-task-id="'+job.id+'"]')?.scrollIntoView({block:'nearest',behavior:'smooth'});}
async function refresh(){const sequence=++refreshSequence;try{await refreshDeletions();let jobs=await(await fetch('/jobs')).json();if(sequence!==refreshSequence)return;renderJobs(jobs);await refreshLogin()}catch(e){msg.textContent='后台连接中断，请重新启动工具。'}}
async function initialCheck(){try{let result=await post('/self-check',{});msg.textContent=result.message}catch(e){msg.textContent='自动自检未完成：'+e.message}await refresh()}initialCheck();setInterval(refresh,6000);
</script></html>
```

### FILE: install-windows.cmd
```text
@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -File "%~dp0install-windows.ps1" -Open %*
set "install_result=%errorlevel%"
if not "%install_result%"=="0" echo Installation failed. See README: Windows manual fallback. Do not disable security or execution policy.
pause
exit /b %install_result%
```

### FILE: install-windows.ps1
```text
﻿# Windows PowerShell 5.1+. Never changes execution policy or disables security.
param([switch]$NoStart, [switch]$StartOnly, [switch]$Open, [int]$Port = 8767)
$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
Set-Location -LiteralPath $PSScriptRoot
function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path', 'User') + ';' + [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + $env:Path
}
function Find-Python {
    $candidates = @("$env:LOCALAPPDATA\Programs\Python\Python312\python.exe", "$env:ProgramFiles\Python312\python.exe")
    $launcher = Get-Command py.exe -ErrorAction SilentlyContinue
    if ($launcher) {
        $found = $null
        try { $found = & $launcher.Source -3.12 -c 'import sys; print(sys.executable)' 2>$null } catch { $found = $null }
        if ($LASTEXITCODE -eq 0 -and $found) { $candidates = @($found) + $candidates }
    }
    $command = Get-Command python.exe -ErrorAction SilentlyContinue
    if ($command -and $command.Source -notlike '*WindowsApps*') { $candidates += $command.Source }
    foreach ($candidate in $candidates) {
        if (Test-Path -LiteralPath $candidate) {
            & $candidate -c 'import sys,platform; sys.exit(not (sys.version_info[:2]==(3,12) and sys.maxsize>2**32 and platform.machine().lower() in (''amd64'',''x86_64'')))' 2>$null
            if ($LASTEXITCODE -eq 0) { return $candidate }
        }
    }
    return $null
}
function Test-Node {
    $node = Get-Command node.exe -ErrorAction SilentlyContinue
    if (-not $node) { return $false }
    & $node.Source -e 'process.exit(process.arch === ''x64'' && Number(process.versions.node.split(''.'')[0]) >= 22 ? 0 : 1)'
    return ($LASTEXITCODE -eq 0)
}
function Install-Package([string]$Id, [string[]]$ExtraArgs) {
    if (-not (Get-Command winget.exe -ErrorAction SilentlyContinue)) {
        throw '缺少 WinGet。下一步：按 README 手动安装官方 Python 3.12 64位和 Node.js LTS x64，然后重跑入口。'
    }
    & winget.exe install --id $Id --exact --source winget --architecture x64 --accept-source-agreements --accept-package-agreements @ExtraArgs
    if ($LASTEXITCODE -ne 0) { throw "WinGet 安装 $Id 未完成。请按上方错误处理或使用 README 官方安装包，再重跑；系统授权由本人完成。" }
    Refresh-Path
}
try {
    if ([Environment]::OSVersion.Platform -ne 'Win32NT' -or [Environment]::OSVersion.Version.Build -lt 17763 -or $env:PROCESSOR_ARCHITECTURE -ne 'AMD64') {
        throw '需要 Windows 11 x64（或 Windows Server 2019+） 和64位 PowerShell。Windows ARM、32位和 WSL 尚不支持。'
    }
    $osInfo = Get-CimInstance Win32_OperatingSystem
    if ($osInfo.ProductType -eq 1 -and [Environment]::OSVersion.Version.Build -lt 22000) {
        throw '需要 Windows 11 x64；当前 Playwright 不正式支持 Windows 10，不能承诺自动安装。'
    }
    Refresh-Path
    $python = Find-Python
    if (-not $python) { Install-Package 'Python.Python.3.12' @('--scope', 'user'); $python = Find-Python }
    if (-not $python) { throw '下一步：重新打开终端后重跑入口；仍失败时安装 README 中的 Python 3.12 64位官方包。' }
    if (-not (Test-Node)) { Install-Package 'OpenJS.NodeJS.LTS' @() }
    if (-not (Test-Node)) { throw '下一步：重新打开终端再重跑；仍失败时安装 Node.js 22+ LTS x64 官方包。' }
    $installArgs = @('install.py', '--port', "$Port")
    if ($NoStart) { $installArgs += '--no-start' }
    if ($StartOnly) { $installArgs += '--start-only' }
    if ($Open) { $installArgs += '--open' }
    & $python @installArgs
    exit $LASTEXITCODE
} catch {
    Write-Host "未完成：$_" -ForegroundColor Red
    exit 1
}
```

### FILE: install.py
```text
#!/usr/bin/env python3
"""Idempotent installation and verified local startup; stdlib only at entry."""
import argparse
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path
from runtime_compat import venv_python

ROOT = Path(__file__).resolve().parent
TESTS = ['test_reader', 'test_app', 'test_qianwen', 'test_task_controls', 'test_install', 'test_runtime_compat', 'test_summary', 'test_gemini']


def run(args, **kwargs):
    print('执行：' + ' '.join(map(str, args)), flush=True)
    return subprocess.run(list(map(str, args)), check=True, cwd=ROOT, **kwargs)


def check_environment():
    system, machine = platform.system(), platform.machine().lower()
    if not ((system == 'Darwin' and machine == 'arm64') or (system == 'Windows' and machine in ('amd64', 'x86_64'))):
        raise RuntimeError('支持原生 Apple Silicon Mac 或 Windows 11 x64；不支持 Rosetta、Intel Mac、Windows ARM/32位和 Linux。')
    if system == 'Windows' and sys.maxsize <= 2**32:
        raise RuntimeError('Windows 需要64位 Python 3.12，请安装官方 x64 安装包。')
    if system == 'Windows':
        version = sys.getwindowsversion()
        if version.build < 17763 or (version.product_type == 1 and version.build < 22000):
            raise RuntimeError('需要 Windows 11 x64 或 Windows Server 2019+；当前 Playwright 不正式支持 Windows 10。')
    if sys.version_info[:2] != (3, 12):
        raise RuntimeError('需要 Python 3.12。请运行系统对应的安装入口。')
    node = shutil.which('node')
    if not node:
        raise RuntimeError('缺少 Node.js。请运行系统对应的安装入口。')
    info = json.loads(subprocess.check_output(
        [node, '-p', 'JSON.stringify({version:process.versions.node,arch:process.arch})'], text=True))
    expected_arch = 'x64' if system == 'Windows' else 'arm64'
    if int(info['version'].split('.')[0]) < 22 or info['arch'] != expected_arch:
        raise RuntimeError('需要与系统架构一致的 Node.js 22+。请运行对应系统的安装入口。')


def ensure_venv():
    folder = ROOT / '.venv'
    python = venv_python(ROOT)
    if folder.is_symlink():
        raise RuntimeError('.venv 是符号链接，请先人工核查其目标；安装器不会修改。')
    healthy = False
    if python.exists():
        try:
            info = json.loads(subprocess.check_output([str(python), '-c',
                'import sys,platform,json;print(json.dumps([list(sys.version_info[:2]),platform.machine(),sys.prefix,sys.base_prefix]))'], text=True, timeout=10))
            healthy = info[0] == [3, 12] and info[1].lower() == platform.machine().lower() and Path(info[2]).resolve() == folder.resolve() and info[2] != info[3]
        except (OSError, ValueError, subprocess.SubprocessError):
            pass
    if not healthy:
        if folder.exists():
            # Preserve rather than delete a potentially non-standard environment.
            backup = ROOT / ('.venv.backup-' + str(time.time_ns()))
            folder.rename(backup)
            print(f'旧环境保留在 {backup.name}；任务和登录资料不受影响。', flush=True)
        run([sys.executable, '-m', 'venv', folder])
    return python


def health(port):
    # Bypass ambient HTTP proxies for local checks.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(f'http://127.0.0.1:{port}/health', timeout=2) as response:
        return json.load(response)


def validate_health(data):
    if not (isinstance(data, dict) and data.get('ok') is True and data.get('project') == str(ROOT) and data.get('engines') == ['qianwen']):
        raise RuntimeError('端口上的服务不是本目录的千问工具。请关闭对应旧服务，或使用 --port 选择空闲端口；未停止任何进程。')


def started_service_matches(pid, launcher_pid):
    if pid == launcher_pid:
        return True
    if platform.system() != 'Windows':
        return False
    # Windows venv python.exe redirects to a child interpreter. Verify ancestry,
    # script and working directory rather than accepting an arbitrary PID.
    import psutil
    try:
        process = psutil.Process(pid)
        args = process.cmdline()
        return (any(p.pid == launcher_pid for p in process.parents()) and
                len(args) >= 2 and Path(args[1]).resolve() == ROOT / 'app.py' and
                Path(process.cwd()).resolve() == ROOT)
    except (psutil.NoSuchProcess, psutil.AccessDenied, OSError, ValueError):
        return False


def start_service(python, port):
    try:
        data = health(port)
    except (OSError, ValueError):
        data = None
    if data is not None:
        validate_health(data)
        print('本目录服务已运行，健康检查通过。')
        return
    with socket.socket() as probe:
        try:
            probe.bind(('127.0.0.1', port))
        except OSError as error:
            raise RuntimeError(f'端口 {port} 被占用，请用 --port 选择空闲端口；未停止其他服务。') from error
    env = os.environ.copy()
    env['VIDEO_READER_PORT'] = str(port)
    work = ROOT / 'work'
    work.mkdir(exist_ok=True)
    with (work / 'app.log').open('ab') as log:
        child = subprocess.Popen([str(python), str(ROOT / 'app.py')], cwd=ROOT, env=env,
            stdin=subprocess.DEVNULL, stdout=log, stderr=log,
            **({'creationflags': subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {'start_new_session': True}))
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline:
        if child.poll() is not None:
            raise RuntimeError('服务启动失败，请查看本机 work/app.log（不要公开上传日志）。')
        try:
            data = health(port)
        except (OSError, ValueError):
            time.sleep(.5)
            continue
        try:
            validate_health(data)
            if not started_service_matches(data.get('pid'), child.pid):
                raise RuntimeError('健康检查的进程与本次启动不一致，请检查端口。')
        except RuntimeError:
            child.terminate()
            raise
        print('服务启动及 /health 检查通过。')
        return
    child.terminate()
    raise RuntimeError('服务健康检查超时，本次启动的进程已请求停止；请查看本机 work/app.log。')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-start', action='store_true', help='只安装和验收，不启动服务')
    parser.add_argument('--start-only', action='store_true', help='启动已安装环境并验证健康状态')
    parser.add_argument('--port', type=int, default=8767)
    parser.add_argument('--open', action='store_true', help='健康检查通过后打开工具网页')
    args = parser.parse_args(argv)
    if not 1024 <= args.port <= 65535:
        parser.error('端口应在 1024～65535 之间')
    if args.no_start and args.start_only:
        parser.error('--no-start 和 --start-only 不能同时使用')
    check_environment()
    os.environ['PLAYWRIGHT_BROWSERS_PATH'] = str(ROOT / 'work/browser-bin')
    # macOS system trust roots; never disable TLS verification.
    if Path('/etc/ssl/cert.pem').is_file():
        for key in ('PIP_CERT', 'SSL_CERT_FILE', 'NODE_EXTRA_CA_CERTS'):
            os.environ.setdefault(key, '/etc/ssl/cert.pem')
    if args.start_only:
        python = venv_python(ROOT)
        if not python.exists():
            raise RuntimeError('请先运行系统对应的安装入口完成安装。')
    else:
        python = ensure_venv()
        run([python, '-m', 'ensurepip', '--upgrade'])
        run([python, '-m', 'pip', 'install', '--upgrade', 'pip'])
        run([python, '-m', 'pip', 'install', '-r', ROOT / 'requirements.txt'])
        run([python, '-m', 'pip', 'check'])
        run([python, '-m', 'playwright', 'install', 'chromium'])
        run([python, '-c', 'from playwright.sync_api import sync_playwright\nwith sync_playwright() as p:\n b=p.chromium.launch(); b.close()'])
        run([python, '-m', 'unittest', *TESTS, '-q'])
    if not args.no_start:
        # Bootstrap runs under system Python; Windows process verification uses
        # psutil installed inside the project venv, never the global environment.
        if platform.system() == 'Windows' and Path(sys.prefix).resolve() != (ROOT/'.venv').resolve():
            command = [python, ROOT/'install.py', '--start-only', '--port', str(args.port)]
            if args.open:
                command.append('--open')
            run(command)
            return
        start_service(python, args.port)
        url = f'http://127.0.0.1:{args.port}/'
        print(f'工具地址：{url}\n请点击网页“登录或打开千问”，由本人完成账号登录/验证码。健康检查不代表已登录或云端转写成功。')
        if args.open:
            if os.name == 'nt':
                os.startfile(url)
            else:
                run(['/usr/bin/open', url])
    else:
        print('安装和本机验收完成。运行 bash install.sh --start-only 启动。')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        raise SystemExit(f'未完成：{error}\n修复上述问题后重新运行系统对应的安装入口；不要提交 work、日志或登录资料。')
```

### FILE: install.sh
```text
#!/bin/bash
# No curl | sh, sudo, Gatekeeper changes, or access to browser credentials.
set -euo pipefail
trap 'echo "安装未完成（入口第 $LINENO 行）。请按上方错误处理后重新运行 bash install.sh；若 Homebrew 安装失败，可改用 README 中的官方安装包。" >&2' ERR
cd -- "$(dirname -- "$0")"
export PATH="/opt/homebrew/opt/python@3.12/bin:/opt/homebrew/opt/node@22/bin:/opt/homebrew/bin:/Library/Frameworks/Python.framework/Versions/3.12/bin:/usr/local/bin:$PATH"
if [[ "$(uname -s)" != Darwin || "$(uname -m)" != arm64 ]]; then
  echo '仅支持原生 Apple Silicon Mac。若正在用 Rosetta，请在终端的“显示简介”取消“使用 Rosetta 打开”后重试。' >&2
  exit 1
fi
python_ok() {
  command -v python3.12 >/dev/null && python3.12 -c 'import sys,platform;sys.exit(not (sys.version_info[:2]==(3,12) and platform.machine()=="arm64"))'
}
node_ok() {
  command -v node >/dev/null && node -e 'process.exit(process.arch === "arm64" && Number(process.versions.node.split(".")[0]) >= 22 ? 0 : 1)'
}
if ! python_ok || ! node_ok; then
  if [[ -x /opt/homebrew/bin/brew ]]; then
    echo '使用已有的 Apple Silicon Homebrew 安装缺失环境（不使用 sudo）。'
    if ! python_ok; then /opt/homebrew/bin/brew install python@3.12; fi
    if ! node_ok; then /opt/homebrew/bin/brew install node@22; fi
    hash -r
  fi
fi
if ! python_ok; then
  echo '下一步：打开 https://www.python.org/downloads/release/python-31210/ ，安装 macOS universal2 安装包，然后重新运行 bash install.sh。系统密码由你本人输入。' >&2
  exit 1
fi
if ! node_ok; then
  echo '下一步：打开 https://nodejs.org/en/download ，安装 Node.js 22 或以上 LTS 的 macOS ARM64 安装包，然后重新运行 bash install.sh。系统密码由你本人输入。' >&2
  exit 1
fi
exec python3.12 install.py "$@"
```

### FILE: launch_service.py
```text
"""Manage a per-user launchd service; no administrator privileges required."""
import argparse
import json
import os
import plistlib
import signal
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABEL = 'com.zhangjp.web-video-to-word'


def configuration(root, port):
    root = Path(root).resolve()
    return {'Label': LABEL, 'ProgramArguments': [str(root / '.venv/bin/python'), str(root / 'app.py')],
            'WorkingDirectory': str(root), 'RunAtLoad': True, 'KeepAlive': True,
            'ThrottleInterval': 10, 'AbandonProcessGroup': True,
            'EnvironmentVariables': {'VIDEO_READER_PORT': str(port),
                'PATH': '/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin',
                'PYTHONUNBUFFERED': '1'},
            'StandardOutPath': str(root / 'work/service.log'),
            'StandardErrorPath': str(root / 'work/service.log')}


def launchctl(*args, check=True):
    result = subprocess.run(['/bin/launchctl', *args], capture_output=True, text=True)
    if check and result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip() or 'launchctl 操作失败')
    return result


def stop_standalone(port):
    """Only stop a listener whose executable arguments and cwd match this project."""
    result = subprocess.run(['/usr/sbin/lsof', '-t', f'-iTCP:{port}', '-sTCP:LISTEN'], capture_output=True, text=True)
    for pid in set(result.stdout.split()):
        cwd = subprocess.run(['/usr/sbin/lsof', '-a', '-p', pid, '-d', 'cwd', '-Fn'], capture_output=True, text=True).stdout
        try:
            command = subprocess.run(['/bin/ps', '-p', pid, '-o', 'command='], capture_output=True, text=True).stdout
            matching = str(ROOT / 'app.py') in command
        except OSError:
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/', timeout=2) as response:
                matching = response.read() == (ROOT / 'index.html').read_bytes()
        if 'n' + str(ROOT) + '\n' not in cwd or not matching:
            raise RuntimeError(f'端口 {port} 的进程身份无法确认为本工具，未关闭该进程。')
        os.kill(int(pid), signal.SIGTERM)
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        r = subprocess.run(['/usr/sbin/lsof', '-t', f'-iTCP:{port}', '-sTCP:LISTEN'], capture_output=True, text=True)
        if not r.stdout.strip():
            return
        time.sleep(.25)
    raise RuntimeError('旧网页服务尚未退出，未继续安装。')


def install(port):
    if not (ROOT / '.venv/bin/python').is_file():
        raise RuntimeError('请先完成首次安装。')
    folder = Path.home() / 'Library/LaunchAgents'
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (LABEL + '.plist')
    config = configuration(ROOT, port)
    if path.exists():
        previous = plistlib.loads(path.read_bytes())
        if previous.get('WorkingDirectory') != str(ROOT):
            raise RuntimeError('已有另一份工具的同名启动项，请先核查，不自动覆盖。')
    domain = f'gui/{os.getuid()}'
    target = domain + '/' + LABEL
    (ROOT / 'work').mkdir(exist_ok=True)
    if launchctl('print', target, check=False).returncode == 0:
        if path.exists() and plistlib.loads(path.read_bytes()) == config:
            launchctl('kickstart', target)
            print(f'自动启动服务已配置：http://127.0.0.1:{port}/')
            return
        launchctl('bootout', target)
    stop_standalone(port)
    path.write_bytes(plistlib.dumps(config))
    path.chmod(0o644)
    launchctl('enable', target)
    try:
        launchctl('bootstrap', domain, str(path))
    except RuntimeError:
        env = os.environ.copy()
        env['VIDEO_READER_PORT'] = str(port)
        with (ROOT / 'work/service.log').open('ab') as log:
            subprocess.Popen(config['ProgramArguments'], cwd=ROOT, env=env,
                             stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
        raise
    deadline = time.monotonic() + 25
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/health', timeout=2) as response:
                health = json.load(response)
            if health.get('project') == str(ROOT):
                print(f'自动启动与自动恢复已启用：http://127.0.0.1:{port}/')
                return
        except (OSError, ValueError):
            pass
        time.sleep(.5)
    raise RuntimeError('启动项已安装，但服务未通过健康检查；请查看 work/service.log。')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['install', 'status', 'uninstall'])
    parser.add_argument('--port', type=int, default=8767)
    args = parser.parse_args()
    if not 1024 <= args.port <= 65535:
        parser.error('端口应在 1024～65535 之间')
    target = f'gui/{os.getuid()}/{LABEL}'
    if args.action == 'install':
        install(args.port)
    elif args.action == 'status':
        result = launchctl('print', target, check=False)
        print(result.stdout or '本工具自动启动项未加载。')
    else:
        path = Path.home() / 'Library/LaunchAgents' / (LABEL + '.plist')
        if path.exists():
            config = plistlib.loads(path.read_bytes())
            if config.get('WorkingDirectory') != str(ROOT):
                raise RuntimeError('启动项属于其他副本，未删除。')
            launchctl('bootout', target, check=False)
            path.unlink()
        print('已停用本工具的自动启动；Word 和任务记录均保留。')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        raise SystemExit(f'未完成：{error}。若系统限制操作，请从 Finder 双击自动启动设置文件。')
```

### FILE: mac-app/build.command
```text
#!/bin/zsh
set -e
cd -- "${0:A:h}"
app='网页视频转语音识别文字稿.app'
mkdir -p "$app/Contents/MacOS" "$app/Contents/Resources"
cp app.icns "$app/Contents/Resources/app-current.icns"
cp Info.plist "$app/Contents/Info.plist"
cache_dir=$(mktemp -d "${TMPDIR:-/tmp}/web-video-swift.XXXXXX")
trap 'rm -rf "$cache_dir"' EXIT
swiftc -module-cache-path "$cache_dir" Main.swift -o "$app/Contents/MacOS/WebVideoToWord" -framework Cocoa -framework WebKit
codesign --force --sign - "$app"
swift -module-cache-path "$cache_dir" -e 'import AppKit; let image=NSImage(contentsOfFile:CommandLine.arguments[2])!; guard NSWorkspace.shared.setIcon(image,forFile:CommandLine.arguments[1],options:[]) else { fatalError("无法设置持久应用图标") }' "$PWD/$app" "$PWD/app.icns"
printf '已生成独立浅色窗口应用：%s\n' "$app"
```

### FILE: qianwen_browser.py
```text
"""Qianwen web adapter. Uses an isolated local browser profile, never private APIs."""
import os
from contextlib import contextmanager
import argparse
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', str(ROOT/'work/browser-bin'))
PROFILE = ROOT / 'work/qianwen-browser-profile'
URL = 'https://www.qianwen.com/discover/audioread'
MODEL = 'qianwen-web'


def read_export(path, duration):
    from docx import Document
    doc = Document(path)
    segments = []
    current = None
    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()
        match = re.fullmatch(r'(发言人.*?)\s+((?:\d+:)?\d{2}:\d{2})', text)
        if match:
            parts = list(map(int, match[2].split(':')))
            seconds = sum(n * 60 ** i for i, n in enumerate(reversed(parts)))
            if seconds > duration + 5 or (segments and seconds < segments[-1]['start']):
                raise ValueError('千问时间戳与音频时长不符，保留原媒体')
            if current is not None:
                current['end'] = seconds
            current = {'start': seconds, 'end': duration, 'speaker': match[1], 'text': ''}
            segments.append(current)
        elif current is not None and text:
            current['text'] += ('\n' if current['text'] else '') + text
    if doc.tables:
        raise ValueError('千问导出出现未支持的表格结构，保留媒体，需更新导入器')
    if not segments or any(not s['text'] for s in segments):
        raise ValueError('千问导出缺少完整原文、发言人或时间戳，保留媒体')
    return {'model': MODEL, 'language': '中英文自由说', 'segments': segments,
            'speaker_method': '发言人由千问网页识别；结束时间取下一段起点，末段取音频总长。'}


class LoginRequired(RuntimeError):
    pass


def upload_failure_message(state, message):
    """Suggest login only for unconfirmed uploads; never claim expiry without evidence."""
    if state in ('cloud_connecting', 'cloud_uploading', 'cloud_confirming_upload'):
        if not re.search('存储已满|超限|不足|限制|不翻译|500MB|6小时|登录|50Mb|50MB|Cannot transfer|文件', message):
            return message + '\n可能千问未登录或登录已失效，请点击“登录或打开千问”，确认登录后重试。若已登录，请检查上方具体错误原因。'
    return message


def auth_state(status, error=None):
    from reader import save_json
    path=ROOT/'work/qianwen-auth.json'
    previous=__import__('json').loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    previous.update(status=status,checked_at=time.time())
    previous.pop('check_error',None)
    if error:previous['check_error']=str(error)
    if status=='valid':previous['last_success']=time.time()
    save_json(path,previous)


def require_login_if_visible(page):
    prompts=page.get_by_role('dialog').filter(has_text=re.compile('登录|验证码|手机号'))
    for prompt in prompts.all():
        if prompt.is_visible():
            auth_state('required')
            raise LoginRequired('千问需要重新登录或完成验证。请点击页面上的“登录或打开千问”，完成后重试任务。')
    buttons=[button for name in ('登录','登录/注册','立即登录')
             for button in page.get_by_role('button',name=name,exact=True).all()]
    if any(button.is_visible() for button in buttons):
        auth_state('required')
        raise LoginRequired('千问未登录或登录已失效，请点击“登录或打开千问”完成登录后重试。')


def require_cloud_available(page):
    """Surface explicit visible errors, without interpreting transcript text as errors."""
    messages=[]
    for alert in page.get_by_role('alert').all():
        if alert.is_visible():
            text=alert.inner_text().strip()
            if re.search('失败|出错|错误|异常|已满|超限|不足|重试|限制|不可用',text):
                messages.append(text)
    if messages:
        raise RuntimeError('千问页面提示：'+'；'.join(messages)+'。本机文件已保留，请处理后重试。')


class ExportDownloadError(RuntimeError):
    pass


def save_export_download(download,page,destination):
    """Validate every download before committing it; recover canceled/empty CDP exports."""
    import base64,io
    from zipfile import ZipFile,BadZipFile
    partial=destination.with_suffix('.partial.docx')
    def validate(data):
        try:
            with ZipFile(io.BytesIO(data)) as archive:
                if 'word/document.xml' not in archive.namelist() or archive.testzip():
                    raise ValueError('缺少正文或文件损坏')
        except (BadZipFile,ValueError) as error:
            raise ExportDownloadError('千问Word导出文件为空或不完整，尚未生成文稿；原媒体已保留') from error
    try:
        try:
            download.save_as(str(partial))
            data=partial.read_bytes()
            validate(data)
        except Exception:
            # XMLHttpRequest avoids the page's patched fetch implementation.
            try:
                encoded=page.evaluate("""url => new Promise((resolve,reject) => {
                    const xhr=new XMLHttpRequest();xhr.open('GET',url);xhr.responseType='arraybuffer';xhr.timeout=60000;
                    xhr.onload=()=>{if(xhr.status && (xhr.status<200 || xhr.status>=300)){reject(new Error('HTTP '+xhr.status));return;}
                        const bytes=new Uint8Array(xhr.response);
                        if(bytes.length>50*1024*1024){reject(new Error('文件超过50MB'));return;}
                        let binary='';for(let i=0;i<bytes.length;i+=8192)binary+=String.fromCharCode(...bytes.subarray(i,i+8192));resolve(btoa(binary));};
                    xhr.onerror=()=>reject(new Error('导出下载连接失败'));xhr.ontimeout=()=>reject(new Error('导出下载超时'));xhr.send();
                })""",download.url)
                data=base64.b64decode(encoded,validate=True)
                validate(data)
            except Exception as error:
                raise ExportDownloadError('千问文稿导出下载失败，已保留云端记录和本机音频；请稍后重试，无需重新上传') from error
        partial.write_bytes(data)
        partial.replace(destination)
    finally:
        partial.unlink(missing_ok=True)

def set_local_upload_file(page,chooser,path):
    """The managed Chromium runs on this host; CDP can select its local files directly."""
    if path.stat().st_size <= 50*1024*1024:
        chooser.set_files(str(path))
        return
    import uuid
    marker='local-upload-'+uuid.uuid4().hex
    chooser.element.evaluate('(element,id)=>element.setAttribute("data-local-upload",id)',marker)
    session=page.context.new_cdp_session(page)
    try:
        root=session.send('DOM.getDocument',{'depth':-1,'pierce':True})['root']['nodeId']
        node=session.send('DOM.querySelector',{'nodeId':root,'selector':'[data-local-upload="'+marker+'"]'})['nodeId']
        if not node:raise RuntimeError('未找到上传输入框，请重试')
        session.send('DOM.setFileInputFiles',{'nodeId':node,'files':[str(path.resolve())]})
    finally:
        session.detach()
        chooser.element.evaluate('(element)=>element.removeAttribute("data-local-upload")')

class TaskContext:
    def __init__(self,context):
        self.page=context.new_page()
        self.pages=[self.page]
        session=context.new_cdp_session(self.page)
        target=session.send("Target.getTargetInfo")["targetInfo"]["targetId"]
        session.detach()
        self.owner=ROOT/"work/browser-page-owners"/target
        self.owner.parent.mkdir(exist_ok=True)
        self.owner.write_text(str(os.getpid()))

@contextmanager
def browser_context(playwright, headed=False):
    from browser_service import endpoint
    from runtime_compat import venv_python,file_lock as fcntl
    PROFILE.mkdir(parents=True, exist_ok=True)
    if not headed:
        if not endpoint():
            with (ROOT/'work/browser-service.log').open('ab') as log:
                subprocess.Popen([str(venv_python(ROOT)),str(ROOT/'browser_service.py')],stdout=log,stderr=log,start_new_session=True)
            for _ in range(40):
                if endpoint():break
                time.sleep(.25)
        address=endpoint()
        if not address:raise RuntimeError('千问浏览器正在使用中，请关闭登录窗口或稍后重试。')
        browser=playwright.chromium.connect_over_cdp(address)
        task=TaskContext(browser.contexts[0])
        try:yield task
        finally:
            try:
                task.page.close()
                task.owner.unlink(missing_ok=True)
            finally:browser.close() # CDP disconnect; shared browser stays alive.
        return
    address=endpoint()
    if address:
        browser=playwright.chromium.connect_over_cdp(address)
        if len(browser.contexts[0].pages)>1:
            browser.close()
            raise RuntimeError('后台任务仍在使用千问，请等待当前操作完成后登录。')
        browser.new_browser_cdp_session().send('Browser.close')
        browser.close()
        time.sleep(1)
    with (ROOT/'work/qianwen-browser.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:raise RuntimeError('千问浏览器正在使用中，请关闭登录窗口或等待任务完成后再试。')
        context=playwright.chromium.launch_persistent_context(str(PROFILE),headless=False,accept_downloads=True,viewport={'width':1920,'height':1600})
        try:yield context
        finally:context.close()

def check_auth():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        with browser_context(p) as context:
            page=context.pages[0];page.goto(URL,wait_until='domcontentloaded')
            page.wait_for_timeout(1500)
            require_login_if_visible(page)
            page.get_by_text('中英文自由说',exact=True).wait_for(timeout=30000)
            require_login_if_visible(page)
            auth_state('valid')


def export_with_retry(audio, job, meta, save):
    """Retry browser timeouts only; saved submission and document URL prevent reupload."""
    from playwright.sync_api import TimeoutError as BrowserTimeout
    for attempt in range(3):
        try:
            return export_audio(audio,job,meta,save)
        except (BrowserTimeout, ExportDownloadError):
            if attempt==2:raise
            meta.update(state='retry_waiting',retry_attempt=attempt+1)
            save(job/'job.json',meta)
            time.sleep(5*(attempt+1))


def export_panel(page,job):
    from playwright.sync_api import expect
    panel=page.get_by_role('tooltip').filter(visible=True).first
    panel.wait_for(state='visible',timeout=30000)
    checks=panel.get_by_role('checkbox')
    try:
        expect(checks).to_have_count(5,timeout=30000)
    except AssertionError as error:
        from playwright.sync_api import TimeoutError
        page.screenshot(path=str(job/'browser-diagnostic.png'),full_page=True)
        (job/'browser-diagnostic.txt').write_text(page.locator('body').inner_text(), encoding="utf-8")
        raise TimeoutError('千问导出选项尚未加载完整，已保留任务和媒体') from error
    return panel,checks


def confirm_submission(page,title,job,meta,save,timeout=120000):
    from playwright.sync_api import TimeoutError as BrowserTimeout
    meta['state']='cloud_confirming_upload';save(job/'job.json',meta)
    deadline=time.monotonic()+timeout/1000
    while time.monotonic()<deadline:
        require_login_if_visible(page)
        try:
            page.get_by_text(title,exact=True).filter(visible=True).first.wait_for(timeout=1000)
            meta.update(qianwen_submitted=True,qianwen_upload_confirmed=True,state='cloud_transcribing')
            save(job/'job.json',meta)
            return
        except BrowserTimeout:
            body=page.locator('body').inner_text()
            (job/'browser-diagnostic.txt').write_text(body, encoding="utf-8")
            events=job/'upload-events.txt'
            previous=events.read_text(encoding="utf-8") if events.exists() else ''
            if not previous.endswith(body+'\n'):
                events.write_text((previous+'\n'+str(time.time())+'\n'+body+'\n')[-64000:], encoding="utf-8")
            if '存储已满' in body and '删除不用的记录' in body:
                meta.update(qianwen_submission_attempted=False,qianwen_submitted=False,qianwen_upload_confirmed=False)
                save(job/'job.json',meta)
                raise RuntimeError('千问账号云端存储已满，请在千问中自行删除不需要的记录后重试。本机音频已保留；本次未删除云端记录。')
            require_cloud_available(page)
            meta['last_browser_check']=time.time();save(job/'job.json',meta)
    raise RuntimeError('千问页面未出现本次上传记录，尚未确认上传成功。已保留音频，请诊断后重试；不会重复自动上传。')


def export_audio(audio, job, meta, save):
    from playwright.sync_api import sync_playwright
    from reader import ffmpeg, filename
    meta['state']='cloud_preparing';save(job/'job.json',meta)
    from task_numbering import numbers,document_name
    numbered_title=document_name(numbers(job.parent.parent)[job.name],filename(meta['title']))
    upload = job/'media'/(numbered_title+'.mp3')
    if not upload.exists():
        subprocess.run([ffmpeg(), '-nostdin', '-v', 'error', '-y', '-i', str(audio),
                        '-c:a', 'libmp3lame', '-b:a', '64k', str(upload)], check=True)
    if meta['audio_duration'] > 6*3600 or upload.stat().st_size > 500*1024*1024:
        raise ValueError('超过千问网页单文件6小时或音频500MB限制，保留媒体')
    with sync_playwright() as p:
        with browser_context(p) as context:
            page = context.pages[0] if context.pages else context.new_page()
            meta['state']='cloud_connecting';save(job/'job.json',meta)
            page.goto(meta.get('qianwen_url') or URL)
            page.screenshot(path=str(job/'browser-diagnostic.png'), full_page=True)
            (job/'browser-diagnostic.txt').write_text(page.locator('body').inner_text(), encoding="utf-8")
            require_login_if_visible(page)
            if not meta.get('qianwen_url'):
                try:
                    page.get_by_text('中英文自由说', exact=True).wait_for(timeout=30000)
                except Exception as error:
                    require_login_if_visible(page)
                    raise RuntimeError('千问上传页面未加载完成，可能千问未登录或页面无法访问。请点击“登录或打开千问”，确认登录后重试。') from error
                page.get_by_text('中英文自由说', exact=True).click()
                page.get_by_text('多人讨论', exact=True).click()
                if not page.get_by_text('不翻译', exact=True).is_visible():
                    raise RuntimeError('未确认不翻译设置，停止上传')
                if not meta.get('qianwen_submitted') and not meta.get('qianwen_submission_attempted'):
                    meta['state']='cloud_uploading';save(job/'job.json',meta)
                    with page.expect_file_chooser() as chooser:
                        page.get_by_role('button', name=re.compile('点击或将')).click()
                    set_local_upload_file(page,chooser.value,upload)
                    page.screenshot(path=str(job/'upload-selected.png'),full_page=True)
                    (job/'upload-selected.txt').write_text(page.locator('body').inner_text(), encoding="utf-8")
                    from playwright.sync_api import expect
                    expect(page.get_by_role('button',name='确 认',exact=True)).to_be_enabled(timeout=120000)
                    meta['qianwen_upload_title']=upload.stem
                    meta['qianwen_numbered_title']=True
                    meta['qianwen_submission_attempted']=True;save(job/'job.json',meta)
                    page.get_by_role('button', name='确 认', exact=True).click()
                    page.screenshot(path=str(job/'upload-confirmed.png'),full_page=True)
                    (job/'upload-confirmed.txt').write_text(page.locator('body').inner_text(), encoding="utf-8")
                    require_login_if_visible(page)
                title = upload.stem
                confirm_submission(page,title,job,meta,save)
                deadline = time.monotonic() + 6 * 3600
                while time.monotonic() < deadline:
                    require_login_if_visible(page)
                    require_task_not_failed(page,title,job,meta,save)
                    require_cloud_available(page)
                    from playwright.sync_api import TimeoutError as BrowserTimeout
                    try:
                        if '/efficiency/doc/transcripts/' not in page.url:
                            page.get_by_text(title, exact=True).filter(visible=True).first.click(timeout=10000)
                        if '/efficiency/doc/transcripts/' in page.url:
                            meta['qianwen_url']=page.url;save(job/'job.json',meta)
                        page.get_by_role('button', name='导出', exact=True).wait_for(timeout=10000)
                    except BrowserTimeout:
                        require_task_not_failed(page,title,job,meta,save)
                        page.screenshot(path=str(job/'browser-diagnostic.png'),full_page=True)
                        (job/'browser-diagnostic.txt').write_text(page.locator('body').inner_text(), encoding="utf-8")
                        meta['last_browser_check']=time.time();save(job/'job.json',meta)
                        time.sleep(5)
                        continue
                    meta['qianwen_url'] = page.url; save(job/'job.json', meta)
                    break
                else:
                    raise RuntimeError('千问处理超过等待上限，保留媒体以便检查')
            require_task_not_failed(page,upload.stem,job,meta,save)
            meta['state']='cloud_exporting';save(job/'job.json',meta)
            page.get_by_role('button', name='导出', exact=True).wait_for(timeout=60000)
            page.screenshot(path=str(job/'browser-diagnostic.png'), full_page=True)
            (job/'browser-diagnostic.txt').write_text(page.locator('body').inner_text(), encoding="utf-8")
            require_cloud_available(page)
            page.get_by_role('button', name='导出', exact=True).click()
            panel,checks=export_panel(page,job)
            checks.nth(0).check()
            for i in range(1, 5): checks.nth(i).uncheck()
            if not panel.get_by_text('.docx', exact=True).first.is_visible():
                raise RuntimeError('导出格式不是 Word')
            for text in ('发言人', '时间戳'):
                if not panel.get_by_text(text, exact=True).is_visible():
                    raise RuntimeError('千问导出未包含'+text+'，请在千问导出设置中勾选')
            meta['state'] = 'cloud_exporting'; save(job/'job.json', meta)
            destination = job/'qianwen-original.docx'
            with page.expect_download(timeout=120000) as download:
                panel.get_by_role('button', name='导出', exact=True).click()
            save_export_download(download.value,page,destination)
    raw = read_export(destination, meta['audio_duration'])
    auth_state('valid')
    upload.unlink(missing_ok=True)
    return raw


def require_task_not_failed(page, title, job, meta, save):
    """Inspect only this task's exact row, never another failed record."""
    if '/efficiency/doc/transcripts/' in page.url:
        failed=page.get_by_text('任务失败',exact=True).is_visible()
    else:
        rows=page.locator('[data-e2e-test-id="folders_item_div"]').filter(has=page.get_by_text(title,exact=True))
        failed=rows.count()==1 and rows.get_by_text('任务失败',exact=True).is_visible()
    meta['last_browser_check']=time.time()
    if failed:
        meta.update(state='failed',qianwen_task_failed=True,error='千问已确认任务失败，本机音频已保留。请点击“重新开始任务”。')
        save(job/'job.json',meta)
        raise RuntimeError(meta['error'])
    save(job/'job.json',meta)


def delete_cloud_record(page, job, meta, save):
    """Delete only the exact tool-uploaded title containing this task's identifier."""
    from playwright.sync_api import expect
    from reader import filename
    if meta.get('qianwen_cloud_deleted') or meta.get('qianwen_delete_resolved'):return
    if not any(meta.get(key) for key in ('qianwen_submitted','qianwen_submission_attempted','qianwen_url','qianwen_upload_confirmed')):
        meta.update(qianwen_delete_resolved=True,qianwen_delete_result='not_uploaded');save(job/'job.json',meta);return
    title=meta.get('qianwen_upload_title') or filename(meta['title'])+'-'+job.name
    if not title.endswith('-'+job.name):
        if not meta.get('qianwen_numbered_title'):raise RuntimeError('无法确认千问记录归属，未执行删除')
        from task_numbering import numbers,document_name
        expected=document_name(numbers(job.parent.parent)[job.name],filename(meta['title']))
        if not meta.get('qianwen_numbered_title') or title!=expected:
            raise RuntimeError('无法确认千问记录归属，未执行删除')
    require_login_if_visible(page)
    page.get_by_text('最近记录',exact=False).first.wait_for(timeout=30000)
    rows=page.locator('[data-e2e-test-id="folders_item_div"]').filter(has=page.get_by_text(title,exact=True))
    try:expect(rows).to_have_count(1,timeout=15000)
    except AssertionError as error:
        require_login_if_visible(page)
        require_cloud_available(page)
        if rows.count()==0:
            meta.update(qianwen_delete_resolved=True,qianwen_delete_result='not_found')
            save(job/'job.json',meta)
            return
        raise RuntimeError('存在多个匹配的千问记录，无法唯一定位，未执行云端删除') from error
    rows.locator('[data-name="action"] .ant-dropdown-trigger').click()
    page.get_by_role('menuitem',name='删除',exact=True).click()
    dialog=page.get_by_role('dialog').filter(has_text='确定删除本记录吗？')
    dialog.wait_for(state='visible',timeout=10000)
    dialog.get_by_role('button',name='确定删除',exact=True).click()
    expect(rows).to_have_count(0,timeout=30000)
    require_cloud_available(page)
    meta.update(qianwen_cloud_deleted=True,qianwen_delete_resolved=True,qianwen_delete_result='deleted');save(job/'job.json',meta)


def delete_cloud(job):
    import json
    from reader import save_json
    from playwright.sync_api import sync_playwright
    meta=json.loads((job/'job.json').read_text(encoding="utf-8"))
    if meta.get('qianwen_cloud_deleted') or meta.get('qianwen_delete_resolved'):return
    if not any(meta.get(key) for key in ('qianwen_submitted','qianwen_submission_attempted','qianwen_url','qianwen_upload_confirmed')):
        meta.update(qianwen_delete_resolved=True,qianwen_delete_result='not_uploaded');save_json(job/'job.json',meta);return
    with sync_playwright() as p:
        with browser_context(p) as context:
            page=context.pages[0] if context.pages else context.new_page()
            page.goto(URL,wait_until='domcontentloaded')
            delete_cloud_record(page,job,meta,save_json)


def login(ui=False):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        with browser_context(p, headed=True) as context:
            page = context.pages[0] if context.pages else context.new_page()
            page.goto(URL)
            if ui:
                while not page.is_closed():
                    try:
                        require_login_if_visible(page)
                        if page.get_by_text('中英文自由说',exact=True).is_visible():auth_state('valid')
                        page.wait_for_timeout(500)
                    except LoginRequired:page.wait_for_timeout(500)
                    except Exception:break
            else:
                input('请在专用浏览器中登录千问，确认音视频速读页面可用后，在此按回车保存登录。')
    print('登录环境已保存在本机。后台任务不会打开此浏览器窗口。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('command', choices=['login','login-ui','delete','check-auth'])
    parser.add_argument('--job')
    args=parser.parse_args()
    if args.command=='check-auth':
        try:check_auth()
        except LoginRequired:pass
        except Exception as error:
            auth_state('unknown',error)
    elif args.command=='delete':
        if not args.job or not re.fullmatch('[0-9a-f]{12}',args.job):parser.error('任务编号不合法')
        delete_cloud(ROOT/'work/jobs'/args.job)
    else:
        from reader import save_json
        result=ROOT/'work/qianwen-login-result.json'
        save_json(result,{'status':'opening','at':time.time()})
        try:
            login(ui=args.command=='login-ui')
            save_json(result,{'status':'closed','at':time.time()})
        except Exception as error:
            message=str(error)
            if '浏览器正在使用中' in message:
                message='千问浏览器被更新前启动的任务或登录窗口占用，请等待该任务结束或关闭登录窗口后再试。'
            save_json(result,{'status':'failed','error':message,'at':time.time()})
            raise
```

### FILE: reader.py
```text
#!/usr/bin/env python3
"""Background download, Qianwen cloud speech recognition and verified Word export."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import unicodedata
import wave
import time
from pathlib import Path
from runtime_compat import IS_WINDOWS

ROOT = Path(__file__).resolve().parent
WORK = ROOT / 'work'
LEGACY_OUTPUT = Path.home() / 'Downloads' / '音视频文稿'
OUTPUT = Path.home() / 'Downloads' / '网页音视频转文字稿（由千问提供语音识别支持）'
PREVIOUS_OUTPUTS = [OUTPUT.parent / '网页视频转文字稿（由千问提供语音识别支持）', OUTPUT.parent / '网页视频转语音识别文字稿（由千问提供支持）']
# Preserve old installations and unfinished task paths after a name change.
for previous in PREVIOUS_OUTPUTS:
    if previous.is_dir() and not OUTPUT.exists():
        previous.rename(OUTPUT)
NOTICE = '本文稿内容为语音模型识别结果，需要注意：可能有错别字和识别不准确之处。'


def save_json(path, value):
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')
    tmp.replace(path)


def filename(title):
    title = unicodedata.normalize('NFC', title)
    title = re.sub(r'[\x00-\x1f/\\:*?"<>|]', '_', title).strip(' .')
    # macOS filenames have a byte limit, rather than a character limit.
    while len(title.encode('utf-8')) > 190:
        title = title[:-1]
    if re.fullmatch(r'(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\..*)?', title, re.I):
        title = '_' + title
    return title or '未命名音视频'


def ffmpeg():
    import imageio_ffmpeg
    folder = WORK / 'bin'
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / ('ffmpeg.exe' if IS_WINDOWS else 'ffmpeg')
    if not target.exists():
        if IS_WINDOWS:
            __import__('shutil').copy2(imageio_ffmpeg.get_ffmpeg_exe(), target)
        else:
            target.symlink_to(imageio_ffmpeg.get_ffmpeg_exe())
    os.environ['PATH'] = str(folder) + os.pathsep + os.environ.get('PATH', '')
    return str(target)


def stamp(seconds):
    seconds = int(seconds)
    return f'{seconds // 3600:02}:{seconds // 60 % 60:02}:{seconds % 60:02}'


def load_job(job):
    path = Path(job).resolve()
    if path.parent != (WORK / 'jobs').resolve() or not path.is_dir():
        raise ValueError('任务必须位于本项目 work/jobs 下')
    return path, json.loads((path / 'job.json').read_text(encoding="utf-8"))


def make_blocks(segments, limit=2200):
    # Keep each audio interval and each speaker turn visible, rather than merging timestamps.
    return [dict(seg, id=i + 1, text=seg['text'].strip())
            for i, seg in enumerate(segments) if seg.get('text', '').strip()]


def download_url(url):
    """Normalize Douyin modal pages without changing the source link in the document."""
    from urllib.parse import urlparse,parse_qs
    parts=urlparse(url)
    if parts.hostname in ('douyin.com','www.douyin.com'):
        ident=parse_qs(parts.query).get('modal_id',[''])[0]
        if re.fullmatch(r'[0-9]+',ident):return 'https://www.douyin.com/video/'+ident
    return url


def extract_audio(executable,media,destination):
    result=subprocess.run([executable,'-nostdin','-v','error','-y','-i',str(media),
                           '-vn','-ac','1','-ar','16000','-c:a','pcm_s16le',str(destination)],
                          capture_output=True,text=True)
    if result.returncode:
        destination.unlink(missing_ok=True)
        if 'does not contain any stream' in result.stderr:
            raise ValueError('下载的视频没有音轨，无法生成语音文字稿。原视频已保留；如果原网页播放时有声音，请提供其他有声音的视频版本。')
        raise ValueError('音频提取失败，原视频已保留。转换器提示：'+result.stderr.strip()[-600:])


def prepare(args):
    import certifi
    os.environ['SSL_CERT_FILE'] = certifi.where()
    from yt_dlp import YoutubeDL
    from urllib.parse import urlparse
    if urlparse(args.url).scheme not in ('http', 'https', 'local'):
        raise ValueError('请输入 HTTP 或 HTTPS 网页链接')
    try:
        os.nice(10)
    except (PermissionError, AttributeError):
        print('当前执行环境不允许调整进程优先级，继续单任务处理。', flush=True)
    ff = ffmpeg()
    ident = hashlib.sha256(args.url.encode()).hexdigest()[:12]
    job = WORK / 'jobs' / ident
    job.mkdir(parents=True, exist_ok=True)
    lock = job / '.prepare.lock'
    # OS file locks release automatically after an interrupted process.
    from runtime_compat import file_lock as fcntl
    with lock.open('a') as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        meta = {'url': args.url, 'state': 'downloading'}
        if (job / 'job.json').exists():
            meta = json.loads((job / 'job.json').read_text(encoding="utf-8"))
            if meta.pop('recovery_requested',False) and Path(meta.get('document','/nonexistent')).is_file():
                save_json(job/'job.json',meta)
                recover_saved_document(job,meta)
                return
            if meta.get('state') == 'completed' and Path(meta.get('document', '/nonexistent')).is_file():
                print(f'已有任务，无需重复处理：{job}', flush=True)
                return
            if meta.get('state') == 'completed' and (job / 'raw-transcript.json').exists():
                build_document(job)
                return
        from gemini_transcribe import GEMINI_MODEL, engine_for, require_configured
        engine = engine_for(args.url, meta.get('source_kind'))
        cached=job/'raw-transcript.json'
        if cached.is_file():
            try:raw=json.loads(cached.read_text())
            except (OSError,ValueError):raw={}
            if raw.get('segments') and (engine != 'gemini' or raw.get('model') == GEMINI_MODEL):
                build_document(job,raw)
                return
        if engine != 'gemini' and meta.get('qianwen_task_failed'):
            from qianwen_browser import delete_cloud
            try:
                delete_cloud(job)
            except Exception as error:
                meta.update(state='failed',error='重新开始前未能清理千问失败记录：'+str(error))
                save_json(job/'job.json',meta)
                raise
            meta=json.loads((job/'job.json').read_text())
            for key in list(meta):
                if key.startswith('qianwen_') or key.startswith('cloud_cleanup_'):
                    meta.pop(key,None)
            save_json(job/'job.json',meta)
        meta.setdefault('created_at', getattr(job.stat(), 'st_birthtime', job.stat().st_mtime))
        meta.pop('error', None)
        meta['engine'] = engine
        if engine == 'gemini':
            meta.pop('qianwen_task_failed', None)
        meta['state'] = 'downloading'
        save_json(job / 'job.json', meta)
        try:
            if engine == 'gemini':
                require_configured()
            media_folder = job / 'media'
            options = {'noplaylist': True, 'ffmpeg_location': str(Path(ff).parent),
                       'format': 'bestvideo[height<=480]+bestaudio/best/bestaudio',
                       'outtmpl': str(media_folder / '%(title).60s.%(ext)s'),
                       'merge_output_format': 'mkv', 'retries': 5,
                       'socket_timeout': 30, 'overwrites': False}
            node = Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node'
            if node.exists():
                options['js_runtimes'] = {'node': {'path': str(node)}}
            from youtube_verification import saved_profile
            youtube_profile = saved_profile(job) if 'youtube.com' in args.url or 'youtu.be' in args.url else None
            if youtube_profile:
                options['cookiesfrombrowser'] = ('chrome', str(youtube_profile.resolve()))
            if args.cookies_browser and not youtube_profile:
                options['cookiesfrombrowser'] = (args.cookies_browser,)
            if meta.get('source_kind') == 'local' and (not meta.get('media') or not Path(meta['media']).is_file()):
                raise ValueError('本地上传文件已不存在，请重新上传')
            if not meta.get('media') or not Path(meta['media']).exists():
                media_folder.mkdir(parents=True, exist_ok=True)
                with YoutubeDL(options) as downloader:
                    from bilibili_download import register
                    register(downloader)
                    try:
                        info = downloader.extract_info(download_url(args.url), download=True)
                    except Exception as error:
                        from youtube_verification import needs_verification,verify
                        if needs_verification(error):
                            cookies=verify(download_url(args.url),job,meta,save_json)
                            meta['state']='downloading';meta.pop('error',None);save_json(job/'job.json',meta)
                            retry_options=dict(options);retry_options['cookiesfrombrowser']=('chrome',str(cookies.resolve()))
                            with YoutubeDL(retry_options) as verified_downloader:
                                info=verified_downloader.extract_info(download_url(args.url),download=True)
                        elif 'No video formats found' in str(error) and 'bilibili.com' in args.url:
                            raise ValueError('B站未提供可下载的音视频地址，可能需要B站访问验证或登录；尚未上传千问。重复重试不一定有效，可使用本地文件入口。') from error
                        else:raise
                    if not info or info.get('_type') in ('playlist', 'multi_video'):
                        raise ValueError('此页面包含多个媒体，请提供具体视频链接')
                    name = filename(info.get('title', '未命名音视频'))
                    merged = media_folder / (Path(downloader.prepare_filename(info)).stem + '.mkv')
                    source = merged if merged.exists() else Path(downloader.prepare_filename(info))
                    if not source.is_file():
                        raise ValueError('下载结束后未找到媒体文件')
                    target = media_folder / (name + source.suffix)
                    if source != target:
                        source.replace(target)
                    meta.update(title=info.get('title', name), name=name,
                                duration=info.get('duration'), media=str(target),
                                source_id=info.get('id'), state='downloaded')
                    save_json(job / 'job.json', meta)
            wav = Path(meta.get('audio', str(Path(meta['media']).parent / 'transcription-audio.wav')))
            meta['audio'] = str(wav)
            if not wav.exists():
                meta['state']='extracting_audio';save_json(job/'job.json',meta)
                partial = wav.with_name('transcription-audio.partial.wav')
                extract_audio(ff,Path(meta['media']),partial)
                partial.replace(wav)
            with wave.open(str(wav)) as audio:
                duration = audio.getnframes() / audio.getframerate()
            if not duration:
                raise ValueError('音轨为空')
            meta['audio_duration'] = duration
            if meta.get('duration') and abs(duration - meta['duration']) > max(5, duration * .01):
                raise ValueError('下载音轨时长与网页时长不符，需要检查')
            meta['model'] = GEMINI_MODEL if engine == 'gemini' else 'qianwen-web'
            meta['state'] = 'gemini_uploading' if engine == 'gemini' else 'cloud_preparing'
            save_json(job / 'job.json', meta)
            os.environ.setdefault('SSL_CERT_FILE', '/etc/ssl/cert.pem')
            raw_path = job / 'raw-transcript.json'
            raw = json.loads(raw_path.read_text(encoding="utf-8")) if raw_path.exists() else {}
            if engine == 'gemini':
                if raw.get('model') != GEMINI_MODEL or not raw.get('segments'):
                    from gemini_transcribe import transcribe_audio

                    def report_gemini(state):
                        meta['state'] = state
                        save_json(job / 'job.json', meta)

                    raw = transcribe_audio(wav, duration, report_gemini)
                    save_json(raw_path, raw)
            elif raw.get('model') != 'qianwen-web':
                from qianwen_browser import export_with_retry
                raw = export_with_retry(wav, job, meta, save_json)
                save_json(raw_path, raw)
            meta['state']='generating_document';save_json(job/'job.json',meta)
            build_document(job, raw)
            print(f'Word 已生成：{job}', flush=True)
        except Exception as error:
            from gemini_transcribe import GeminiError
            if isinstance(error, GeminiError):
                meta.update(state='failed', error=str(error))
                save_json(job / 'job.json', meta)
                raise
            from qianwen_browser import LoginRequired, upload_failure_message
            message=upload_failure_message(meta.get('state'),str(error))
            if 'Sign in to confirm' in message and '[youtube]' in message:
                message='YouTube要求登录或人机验证，当前无法获取音视频；尚未上传千问。请在YouTube完成验证后重试，或使用已取得的本地音视频文件。千问登录不能解决此问题。'
            if 'Fresh cookies' in message and 'Douyin' in message:
                message='抖音限制了自动下载，需要有效的抖音浏览器 Cookie。精选页链接已转换成单视频地址，但尚未下载成功；千问转写尚未开始。'
            meta.update(state='login_required' if isinstance(error,LoginRequired) else 'failed', error=message)
            save_json(job / 'job.json', meta)
            raise


def hyperlink(paragraph, url):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    link = OxmlElement('w:hyperlink')
    link.set(qn('r:id'), paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True))
    run = OxmlElement('w:r')
    props = OxmlElement('w:rPr')
    color = OxmlElement('w:color')
    color.set(qn('w:val'), '0563C1')
    props.append(color)
    run.append(props)
    text = OxmlElement('w:t')
    text.text = url
    run.append(text)
    link.append(run)
    paragraph._p.append(link)


def verify_document(path, meta, blocks):
    from docx import Document
    from zipfile import ZipFile
    with ZipFile(path) as archive:
        if archive.testzip():
            raise ValueError('Word 文件损坏')
    doc = Document(path)
    texts = [p.text for p in doc.paragraphs]
    if not texts or texts[0] != (meta.get('source_label') if meta.get('source_kind') == 'local' else meta['url']):
        raise ValueError('Word 缺少来源信息')
    if NOTICE not in texts:
        raise ValueError('Word 缺少识别准确性提示')
    for block in blocks:
        caption = f'[{stamp(block["start"])}–{stamp(block["end"])}] {block.get("speaker", "")}'
        if caption not in texts:
            raise ValueError('Word 缺少时间戳或发言人标注')
        if block['text'] not in texts:
            raise ValueError('Word 未完整保存语音识别结果')
    return {'zip_valid': True, 'first_line_url': meta.get('source_kind') != 'local', 'first_line_source': True, 'notice_present': True,
            'all_blocks_present': len(blocks), 'accuracy': '未经人工校对的语音模型识别结果'}


def clear_intermediate(job, meta):
    import shutil
    report = json.loads((job / 'validation.json').read_text(encoding="utf-8"))
    path = Path(meta['document'])
    if hashlib.sha256(path.read_bytes()).hexdigest() != report['document_sha256']:
        raise ValueError('Word 已改动，拒绝清理原媒体')
    raw = json.loads((job / 'raw-transcript.json').read_text(encoding="utf-8"))
    verify_document(path, meta, make_blocks(raw['segments']))
    for key in ('media', 'audio'):
        if not meta.get(key):
            continue
        media = Path(meta[key])
        if media.is_symlink() or media.parent.resolve() not in (job.resolve(), (job / 'media').resolve(), (LEGACY_OUTPUT / job.name).resolve()):
            raise ValueError('媒体不在本工具的任务目录内，拒绝清理')
        if media.exists():
            from send2trash import send2trash
            if key == 'media':
                send2trash(str(media.resolve()))
                meta['media_trashed'] = True
            else:
                media.unlink()
    for name in ('transcription-audio.wav', 'transcription-audio.partial.wav'):
        for folder in (job, job / 'media', LEGACY_OUTPUT / job.name):
            (folder / name).unlink(missing_ok=True)
    for checkpoint in job.glob('checkpoints-*'):
        if checkpoint.is_dir() and not checkpoint.is_symlink():
            shutil.rmtree(checkpoint)
    for name in ('blocks.json', '原始转写.txt', 'ChatGPT校对任务.txt', 'chatgpt-result.json',
                 '网页校对结果.json', 'submitted-result.json', 'result.json', 'speaker-turns.json',
                 'qianwen-original.docx', 'browser-diagnostic.png', 'browser-diagnostic.txt', 'upload-selected.png', 'upload-selected.txt', 'upload-confirmed.png', 'upload-confirmed.txt', 'upload-events.txt', 'upload-recovery.png', 'upload-recovery.txt',
                 'browser-elements.json', 'browser-rows.json', 'browser-structure.json'):
        (job / name).unlink(missing_ok=True)
    meta['temporary_files_removed'] = True
    save_json(job / 'job.json', meta)


def configure_folder_sort(folder):
    """Persist Finder list-view settings for this output folder only."""
    if IS_WINDOWS:
        return
    from ds_store import DSStore
    settings = folder / '.DS_Store'
    with DSStore.open(str(settings), 'r+' if settings.exists() and settings.stat().st_size else 'w+') as store:
        preferences = {
            'viewOptionsVersion': 1, 'iconSize': 16.0, 'showIconPreview': True,
            'sortColumn': 'name', 'textSize': 13.0, 'useRelativeDates': True,
            'calculateAllSizes': False, 'columns': {
                'name': {'index': 0, 'width': 450, 'visible': True, 'ascending': False},
                'dateAdded': {'index': 1, 'width': 180, 'visible': True, 'ascending': False},
                'dateModified': {'index': 2, 'width': 180, 'visible': False, 'ascending': False},
                'size': {'index': 3, 'width': 90, 'visible': True, 'ascending': False},
                'kind': {'index': 4, 'width': 130, 'visible': True, 'ascending': True}}}
        store['.']['vstl'] = ('type', b'Nlsv')
        store['.']['lsvp'] = preferences


def build_document(job, raw=None):
    from docx import Document
    from docx.shared import Pt, RGBColor
    from docx.enum.text import WD_COLOR_INDEX
    from docx.oxml.ns import qn
    job, meta = load_job(job)
    raw = raw if raw is not None else json.loads((job / 'raw-transcript.json').read_text(encoding="utf-8"))
    blocks = make_blocks(raw.get('segments', []))
    if not blocks:
        raise ValueError('识别结果为空，保留媒体，不生成 Word')
    from task_numbering import numbers,document_name
    numbered_name=document_name(numbers(job.parent.parent)[job.name],meta['name'])
    folder = OUTPUT
    folder.mkdir(parents=True, exist_ok=True)
    path = Path(meta['document']) if meta.get('document') and Path(meta['document']).parent == folder else folder / (numbered_name + '.docx')
    if path.exists() and str(path) != meta.get('document'):
        path = folder / (numbered_name + ' (' + job.name + ').docx')
    doc = Document()
    normal = doc.styles['Normal']
    normal.font.name = 'Arial'
    normal.font.size = Pt(11)
    normal.element.rPr.rFonts.set(qn('w:eastAsia'), 'PingFang SC')
    if meta.get('source_kind') == 'local':
        doc.add_paragraph(meta['source_label'])
    else:
        hyperlink(doc.add_paragraph(), meta['url'])
    doc.add_heading(meta['title'], 0)
    notice = doc.add_paragraph().add_run(NOTICE)
    notice.bold = True
    notice.font.color.rgb = RGBColor.from_string('9C0006')
    notice.font.highlight_color = WD_COLOR_INDEX.YELLOW
    doc.add_paragraph('时间戳为原音视频片段的起止范围，并非逐字对齐。' + raw.get('speaker_method', '历史识别结果未区分发言人。'))
    doc.add_heading('语音识别文稿', 1)
    for block in blocks:
        doc.add_paragraph(f'[{stamp(block["start"])}–{stamp(block["end"])}] {block.get("speaker", "")}', 'Caption')
        doc.add_paragraph(block['text'])
    save_json(job/'export-target.json', {'path': str(path), 'url': meta['url']})
    partial = path.with_suffix('.partial.docx')
    doc.save(partial)
    report = verify_document(partial, meta, blocks)
    partial.replace(path)
    # Page order uses the first successful export time; Finder uses the system's added date.
    meta.setdefault('added_at', time.time())
    configure_folder_sort(folder)
    report['document_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    save_json(job / 'validation.json', report)
    meta.update(state='cleaning', document=str(path), blocks=len(blocks),
                language=raw.get('language'), model=raw.get('model', meta.get('model')),
                document_type='raw_asr')
    for key in ('review_flags', 'import_error', 'error', 'cleanup_error'):
        meta.pop(key, None)
    save_json(job / 'job.json', meta)
    try:
        clear_intermediate(job, meta)
    except (OSError, ValueError) as error:
        meta['cleanup_error'] = str(error)
        save_json(job / 'job.json', meta)
    meta['state']='completed'
    save_json(job/'job.json',meta)
    cleanup_cloud_after_export(job,meta)
    return path


def recover_saved_document(job,meta):
    try:
        path=Path(meta['document'])
        report=json.loads((job/'validation.json').read_text())
        raw=json.loads((job/'raw-transcript.json').read_text())
        if path.parent.resolve()!=OUTPUT.resolve() or hashlib.sha256(path.read_bytes()).hexdigest()!=report['document_sha256']:
            raise ValueError('已保存 Word 的路径或校验不一致，保留文档，未执行清理')
        verify_document(path,meta,make_blocks(raw['segments']))
    except (OSError,ValueError,KeyError) as error:
        meta.update(state='failed',error=str(error));save_json(job/'job.json',meta)
        return
    meta['state']='completed'
    meta.pop('error',None)
    save_json(job/'job.json',meta)
    if meta.get('cleanup_error') or not meta.get('temporary_files_removed'):
        try:
            clear_intermediate(job,meta);meta.pop('cleanup_error',None)
        except (OSError,ValueError) as error:meta['cleanup_error']=str(error)
        save_json(job/'job.json',meta)
    cleanup_cloud_after_export(job,meta)


def cleanup_cloud_after_export(job, meta):
    """Remove only this task's cloud record after verifying its final local Word."""
    if meta.get('qianwen_delete_resolved') or not any(meta.get(k) for k in
            ('qianwen_submitted','qianwen_submission_attempted','qianwen_url','qianwen_upload_confirmed')):
        return
    meta['cloud_cleanup_state']='pending'
    save_json(job/'job.json',meta)
    try:
        path=Path(meta['document'])
        if path.parent.resolve()!=OUTPUT.resolve() or not path.is_file():
            raise ValueError('目标文件夹中尚未确认保存 Word，未删除千问记录')
        report=json.loads((job/'validation.json').read_text())
        if hashlib.sha256(path.read_bytes()).hexdigest()!=report['document_sha256']:
            raise ValueError('Word 校验不一致，未删除千问记录')
        raw=json.loads((job/'raw-transcript.json').read_text())
        verify_document(path,meta,make_blocks(raw['segments']))
        from qianwen_browser import delete_cloud
        delete_cloud(job)
        fresh=json.loads((job/'job.json').read_text())
        meta.update(fresh)
        if not meta.get('qianwen_delete_resolved'):
            raise RuntimeError('尚未确认千问记录删除成功')
        meta['cloud_cleanup_state']='completed'
        meta.pop('cloud_cleanup_error',None)
    except Exception as error:
        meta['cloud_cleanup_state']='failed'
        meta['cloud_cleanup_error']=str(error)
    save_json(job/'job.json',meta)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    prep = sub.add_parser('prepare')
    prep.add_argument('url')
    prep.add_argument('--engine', choices=['qianwen', 'gemini'], default='qianwen')
    prep.add_argument('--cookies-browser', choices=['chrome', 'safari', 'firefox', 'edge'])
    export = sub.add_parser('export', help='从已有识别结果生成 Word')
    export.add_argument('job')
    args = parser.parse_args()
    if args.command == 'prepare':
        prepare(args)
    else:
        print(build_document(args.job))


if __name__ == '__main__':
    main()
```

### FILE: requirements.txt
```text
yt-dlp[default]
python-docx
imageio-ffmpeg
send2trash
ds-store
playwright
certifi

portalocker>=3,<4; sys_platform == "win32"
psutil>=6,<8; sys_platform == "win32"
```

### FILE: runtime_compat.py
```text
"""Small platform boundary for Windows 11 x64 and native Apple Silicon Mac."""
import os
from pathlib import Path

IS_WINDOWS = os.name == "nt"


def venv_python(root):
    return Path(root) / '.venv' / ('Scripts/python.exe' if IS_WINDOWS else 'bin/python')


class FileLock:
    LOCK_EX, LOCK_NB, LOCK_UN = 1, 2, 4

    @staticmethod
    def flock(handle, flags):
        import portalocker
        if flags & FileLock.LOCK_UN:
            portalocker.unlock(handle)
            return
        mode = portalocker.LOCK_EX
        if flags & FileLock.LOCK_NB:
            mode |= portalocker.LOCK_NB
        try:
            portalocker.lock(handle, mode)
        except portalocker.exceptions.LockException as error:
            raise BlockingIOError('文件正在被其他进程使用') from error


# Preserve existing Mac flock behavior and interoperability with running versions.
if IS_WINDOWS:
    file_lock = FileLock
else:
    import fcntl as file_lock
```

### FILE: runtime_status.py
```text
"""Read-only runtime inspection. Viewing never stops or changes a task."""
import json,subprocess,time
from pathlib import Path
from runtime_compat import file_lock as fcntl

def snapshot(root,jobs,login):
    from browser_service import endpoint
    work=Path(root)/'work';shared=bool(endpoint());busy=False
    with (work/'qianwen-browser.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);fcntl.flock(lock,fcntl.LOCK_UN)
        except BlockingIOError:busy=True
    owners=[]
    if busy and not shared:
        result=subprocess.run(['lsof','-t',str(work/'qianwen-browser.lock')],capture_output=True,text=True)
        pids=set(result.stdout.split())
        for job in jobs:
            r=subprocess.run(['lsof','-t',str(work/'jobs'/job['id']/'.prepare.lock')],capture_output=True,text=True)
            if pids.intersection(r.stdout.split()):owners.append(job.get('title') or job['id'])
    items=[]
    for job in jobs:
        record=work/'jobs'/job['id']/'job.json'
        items.append({'id':job['id'],'title':job.get('title') or job['id'],'state':job['state'],'error':job.get('error'),
            'seconds_since_record_update':round(time.time()-record.stat().st_mtime) if record.exists() else None,
            'last_browser_check':job.get('last_browser_check'),
            'uploaded':bool(job.get('qianwen_upload_confirmed'))})
    pages=[];path=work/'browser-live/status.json'
    if path.exists():
        try:
            data=json.loads(path.read_text())
            if time.time()-data['at']<15:pages=data['pages']
        except (ValueError,KeyError):pass
    browser='共享后台浏览器已连接' if shared else ('旧任务占用浏览器：'+'、'.join(owners) if owners else '浏览器被其他进程占用，未确认是登录窗口') if busy else '后台浏览器尚未启动'
    return {'at':time.time(),'browser':browser,'login':login,'tasks':items,'pages':pages}
```

### FILE: smoke_qianwen.py
```text
"""Run the independent cloud workflow from the normal Mac environment."""
import hashlib
import json
import subprocess
import time
from pathlib import Path
import reader
from qianwen_browser import export_audio


def main():
    result={'passed':False,'started_at':time.time()}
    ident=hashlib.sha256(b'qianwen-smoke-test-20-seconds-v2').hexdigest()[:12]
    job=reader.WORK/'jobs'/ident
    (job/'media').mkdir(parents=True,exist_ok=True)
    meta={'url':'',
          'title':'千问独立后台完整测试（仅20秒片段）','name':'千问独立后台完整测试（仅20秒片段）',
          'audio_duration':20,'engine':'qianwen','state':'cloud_transcribing',
          'created_at':time.time()}
    existing=job/'job.json'
    if existing.exists():
        previous=json.loads(existing.read_text())
        for key in ('qianwen_submitted','qianwen_url'): 
            if key in previous:meta[key]=previous[key]
    try:
        candidates=[]
        for other in (reader.WORK/'jobs').glob('*/job.json'):
            data=json.loads(other.read_text())
            audio=Path(data.get('audio','/nonexistent'))
            if other.parent!=job and audio.is_file():candidates.append((other.stat().st_mtime,audio,data))
        if not candidates:
            raise ValueError('测试用的已下载音轨不存在，请让 Codex 选择其他测试音轨。')
        _,source,source_meta=max(candidates,key=lambda item:item[0])
        meta['url']=source_meta['url']
        clip=job/'media'/'test-20-seconds.wav'
        subprocess.run([reader.ffmpeg(),'-nostdin','-v','error','-y','-i',str(source),
                        '-t','20',str(clip)],check=True)
        meta.update(audio=str(clip),media=str(clip))
        reader.save_json(existing,meta)
        print('正在无窗口浏览器中上传20秒测试片段、等待千问转写并导出Word……',flush=True)
        raw=export_audio(clip,job,meta,reader.save_json)
        reader.save_json(job/'raw-transcript.json',raw)
        reader.save_json(existing,meta)
        document=reader.build_document(job,raw)
        result.update(passed=True,document=str(document),elapsed_seconds=round(time.time()-result['started_at'],2),segments=len(raw['segments']))
        print('独立后台完整流程测试通过。Word：'+str(document),flush=True)
    except Exception as error:
        result['error']=str(error)
        # Retain current cloud task identity for a safe retry.
        current=json.loads(existing.read_text()) if existing.exists() else meta
        current.update(state='failed',error=str(error))
        reader.save_json(existing,current)
        print('测试未通过：'+str(error),flush=True)
    finally:
        reader.save_json(reader.WORK/'qianwen-smoke-test.json',result)
    return 0 if result['passed'] else 1


if __name__=='__main__':raise SystemExit(main())
```

### FILE: smoke_qianwen_runner.py
```text
"""A bounded local test runner; retry only on an explicit file request."""
import subprocess
import sys
import time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
request=ROOT/'work/qianwen-test-request.txt'
last=None
end=time.monotonic()+600
first=True
while time.monotonic()<end:
    current=request.read_text() if request.exists() else ''
    if first or current!=last:
        first=False;last=current
        subprocess.run([sys.executable,str(ROOT/'smoke_qianwen.py')])
        print('测试结果已保存。保留此窗口即可，接下来十分钟内可后台重试；按Ctrl+C结束。',flush=True)
    time.sleep(1)
```

### FILE: start-windows.cmd
```text
@echo off
cd /d "%~dp0"
powershell.exe -NoProfile -File "%~dp0install-windows.ps1" -StartOnly -Open %*
set "install_result=%errorlevel%"
if not "%install_result%"=="0" pause
exit /b %install_result%
```

### FILE: summary-api.example.json
```text
{
  "url": "",
  "api_key": "",
  "model": "",
  "说明": "复制本文件为 summary-api.local.json 再填写。url 填总结服务的完整地址（默认按对话补全接口 POST，返回 choices[0].message.content 的 Markdown）。api_key 填密钥，没有密钥就留空。model 可选。也可以改用环境变量 SUMMARY_API_URL、SUMMARY_API_KEY、SUMMARY_API_MODEL，环境变量优先于这个文件。不要把填好的 summary-api.local.json 提交到 Git。"
}
```

### FILE: summary_api.py
```text
"""快速总结的唯一出口。厂长接入 API 时，优先只改配置；请求形状不同时再改本文件。

配置优先级：
1. 环境变量 SUMMARY_API_URL、SUMMARY_API_KEY、SUMMARY_API_MODEL
2. 本地文件 summary-api.local.json（已加入 .gitignore，不要提交）
   可从 summary-api.example.json 复制。可用 SUMMARY_API_CONFIG 指向别的路径。

未配置地址时，summarize_document 抛出 SummaryNotConfigured，提示「还没有配置 API」。

默认请求是常见的对话补全接口：
POST {url}
Authorization: Bearer {api_key}    （没有密钥时不发送）
{"model": "...", "messages": [{"role":"system","content":提示词}, {"role":"user","content":文稿}]}

提示词在 summary_prompt.txt，可直接改，不必改代码。
返回优先取 choices[0].message.content，并要求它是 Markdown。
如果服务的请求或返回形状不同，只改 request_summary 和 parse_summary。
"""
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class SummaryError(ValueError):
    """Shown to the user. Never include the API key or response secrets."""

    def __init__(self, message, api_failed=True):
        super().__init__(message)
        self.api_failed = api_failed


class SummaryNotConfigured(SummaryError):
    def __init__(self):
        super().__init__('还没有配置 API')


def config_path(environ=None):
    environ = os.environ if environ is None else environ
    override = str(environ.get('SUMMARY_API_CONFIG') or '').strip()
    if override:
        return Path(override)
    return ROOT / 'summary-api.local.json'


def load_config(environ=None, path=None):
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    file_cfg = {}
    if file_path.is_file():
        try:
            loaded = json.loads(file_path.read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            raise SummaryError('总结 API 配置文件无法读取，请检查 summary-api.local.json') from None
        if not isinstance(loaded, dict):
            raise SummaryError('总结 API 配置文件必须是 JSON 对象')
        file_cfg = loaded

    def pick(env_name, file_key):
        env_value = str(environ.get(env_name) or '').strip()
        if env_value:
            return env_value
        value = file_cfg.get(file_key, '')
        return str(value).strip() if value is not None else ''

    return {'url': pick('SUMMARY_API_URL', 'url'), 'api_key': pick('SUMMARY_API_KEY', 'api_key'),
            'model': pick('SUMMARY_API_MODEL', 'model')}


def _read_file_config(file_path):
    if not file_path.is_file():
        return {}
    try:
        loaded = json.loads(file_path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        raise SummaryError('总结 API 配置文件无法读取，请检查 summary-api.local.json') from None
    if not isinstance(loaded, dict):
        raise SummaryError('总结 API 配置文件必须是 JSON 对象')
    return loaded


def _field_source(environ, file_cfg, env_name, file_key):
    if str(environ.get(env_name) or '').strip():
        return 'env'
    if str(file_cfg.get(file_key) or '').strip():
        return 'file'
    return 'none'


def describe_config(environ=None, path=None):
    """页面用的配置状态。不返回密钥本身。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    file_cfg = _read_file_config(file_path)
    url_from = _field_source(environ, file_cfg, 'SUMMARY_API_URL', 'url')
    key_from = _field_source(environ, file_cfg, 'SUMMARY_API_KEY', 'api_key')
    model_from = _field_source(environ, file_cfg, 'SUMMARY_API_MODEL', 'model')
    notices = []
    if url_from == 'env':
        notices.append('地址当前以环境变量 SUMMARY_API_URL 为准，本页保存的地址暂不生效。去掉该环境变量后，才会改用这里保存的地址。')
    if key_from == 'env':
        notices.append('密钥当前以环境变量 SUMMARY_API_KEY 为准，本页保存的密钥暂不生效。去掉该环境变量后，才会改用这里保存的密钥。')
    if model_from == 'env':
        notices.append('模型当前以环境变量 SUMMARY_API_MODEL 为准，本页保存的模型暂不生效。去掉该环境变量后，才会改用这里保存的模型。')
    effective = load_config(environ=environ, path=file_path)
    return {
        'file_url': str(file_cfg.get('url') or '').strip(),
        'file_model': str(file_cfg.get('model') or '').strip(),
        'has_file_key': bool(str(file_cfg.get('api_key') or '').strip()),
        'configured': bool(effective['url']),
        'url_from': url_from,
        'key_from': key_from,
        'model_from': model_from,
        'notice': ''.join(notices),
    }


def save_local_config(fields, environ=None, path=None):
    """把页面填写的三项写入本地配置。空密钥表示不改已保存的密钥。"""
    environ = os.environ if environ is None else environ
    file_path = config_path(environ) if path is None else Path(path)
    existing = _read_file_config(file_path)
    url = str(fields.get('url') or '').strip()
    model = str(fields.get('model') or '').strip()
    if url:
        from urllib.parse import urlparse
        parsed = urlparse(url)
        if parsed.scheme not in ('http', 'https') or not parsed.netloc:
            raise SummaryError('总结 API 地址需要是完整的 HTTP 或 HTTPS 链接')
    typed_key = fields.get('api_key')
    if fields.get('clear_key') and not (isinstance(typed_key, str) and typed_key.strip()):
        stored_key = ''
    elif isinstance(typed_key, str) and typed_key.strip():
        stored_key = typed_key.strip()
    else:
        stored_key = str(existing.get('api_key') or '')
    data = {
        'url': url,
        'api_key': stored_key,
        'model': model,
        '说明': '本文件由总结页保存，已在 .gitignore 中，不要提交到 Git。环境变量 SUMMARY_API_URL、SUMMARY_API_KEY、SUMMARY_API_MODEL 优先于这里的值。',
    }
    file_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = file_path.with_name(file_path.name + '.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(file_path)
    described = describe_config(environ=environ, path=file_path)
    described['saved'] = True
    return described


def load_prompt():
    path = ROOT / 'summary_prompt.txt'
    try:
        text = path.read_text(encoding='utf-8').strip()
    except OSError:
        raise SummaryError('找不到总结提示词 summary_prompt.txt') from None
    if not text:
        raise SummaryError('总结提示词是空的')
    return text


def document_plaintext(path):
    from docx import Document
    document = Document(path)
    lines = [paragraph.text.strip() for paragraph in document.paragraphs if paragraph.text.strip()]
    return '\n\n'.join(lines)


def unwrap_markdown_fence(text):
    stripped = text.strip()
    match = re.fullmatch(r'```(?:markdown|md)?\s*\n(.*)\n```', stripped, re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else stripped


def parse_summary(raw):
    """取出 Markdown。兼容对话补全响应，也接受直接返回的 Markdown 文本。"""
    raw = raw.strip()
    if not raw:
        raise SummaryError('总结服务没有返回内容')
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return unwrap_markdown_fence(raw)
    if isinstance(data, dict):
        choices = data.get('choices')
        if isinstance(choices, list) and choices and isinstance(choices[0], dict):
            message = choices[0].get('message') or {}
            content = message.get('content') if isinstance(message, dict) else None
            text = _content_text(content)
            if text:
                return unwrap_markdown_fence(text)
        for key in ('markdown', 'summary', 'content', 'text'):
            text = _content_text(data.get(key))
            if text:
                return unwrap_markdown_fence(text)
    raise SummaryError('总结服务返回了内容，但没有找到 Markdown 正文。请让 API 返回 choices[0].message.content，或只改 parse_summary。')


def _content_text(content):
    if isinstance(content, str) and content.strip():
        return content.strip()
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, str) and item.strip():
                parts.append(item.strip())
            elif isinstance(item, dict) and isinstance(item.get('text'), str) and item['text'].strip():
                parts.append(item['text'].strip())
        if parts:
            return '\n'.join(parts)
    return ''


def _extra_ca_files():
    """System CA bundles that python.org builds often do not load by default."""
    candidates = [
        os.environ.get('SSL_CERT_FILE', ''),
        '/etc/ssl/cert.pem',
        '/private/etc/ssl/cert.pem',
        '/etc/ssl/certs/ca-certificates.crt',
        '/etc/pki/tls/certs/ca-bundle.crt',
        '/etc/pki/ca-trust/extracted/pem/tls-ca-bundle.pem',
    ]
    found = []
    for candidate in candidates:
        if candidate and candidate not in found and Path(candidate).is_file():
            found.append(candidate)
    return found


def https_context():
    """Verify HTTPS with certifi plus the system store or CA file. Never disable verification.

    python.org Python on Mac often has an empty OpenSSL cert directory, so the default
    context has no CA certificates and every HTTPS call fails. Windows already loads the
    system certificate store in create_default_context; certifi covers the public roots
    on both systems.
    """
    import ssl
    import certifi
    context = ssl.create_default_context()
    context.load_verify_locations(cafile=certifi.where())
    for path in _extra_ca_files():
        try:
            context.load_verify_locations(cafile=path)
        except (OSError, ssl.SSLError):
            continue
    context.verify_mode = ssl.CERT_REQUIRED
    context.check_hostname = True
    return context


def _certificate_failure(error):
    import ssl
    reason = getattr(error, 'reason', error)
    if isinstance(reason, ssl.SSLError):
        return True
    return 'CERTIFICATE_VERIFY_FAILED' in str(reason)


def _validate_service_url(url):
    from urllib.parse import urlparse
    parsed = urlparse(url)
    if parsed.scheme not in ('http', 'https') or not parsed.netloc:
        raise SummaryError('总结 API 地址需要是完整的 HTTP 或 HTTPS 链接', api_failed=True)


def _post_chat(config, messages, max_tokens=None):
    """Send one chat request. The API key is only placed in the Authorization header."""
    _validate_service_url(config['url'])
    payload = {'messages': messages}
    if config.get('model'):
        payload['model'] = config['model']
    if max_tokens:
        payload['max_tokens'] = max_tokens
    headers = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'web-video-to-word-summary'}
    if config.get('api_key'):
        headers['Authorization'] = 'Bearer ' + config['api_key']
    body = json.dumps(payload, ensure_ascii=False).encode()
    request = urllib.request.Request(config['url'], data=body, headers=headers, method='POST')
    try:
        with urllib.request.urlopen(request, timeout=30 if max_tokens else 180, context=https_context()) as response:
            raw = response.read().decode('utf-8')
    except urllib.error.HTTPError as error:
        raise SummaryError(f'总结服务返回错误（HTTP {error.code}）。请检查 API 地址、密钥和返回格式。') from None
    except urllib.error.URLError as error:
        if _certificate_failure(error):
            raise SummaryError('无法验证总结服务的 HTTPS 证书。请检查 API 地址，或确认网络没有拦截 HTTPS。') from None
        raise SummaryError('无法连接总结服务。请检查 API 地址和网络。') from None
    except TimeoutError:
        raise SummaryError('总结服务超时。请稍后重试。') from None
    return parse_summary(raw)


def request_summary(config, prompt, document_text, document_name):
    """唯一的文稿总结调用。换 API 时改 _post_chat 即可。"""
    return _post_chat(config, [
        {'role': 'system', 'content': prompt},
        {'role': 'user', 'content': f'文件名：{document_name}\n\n{document_text}'},
    ])


def probe_summary_api(environ=None, path=None):
    """One short request to see whether the saved API answers. Not a document summary."""
    config = load_config(environ=environ, path=path)
    if not config['url']:
        raise SummaryNotConfigured()
    text = _post_chat(config, [{'role': 'user', 'content': '请只回复：好'}], max_tokens=1)
    if not str(text).strip():
        raise SummaryError('总结服务没有返回内容')
    return {'ok': True}


def summarize_document(path, environ=None, config_file=None):
    config = load_config(environ=environ, path=config_file)
    if not config['url']:
        raise SummaryNotConfigured()
    text = document_plaintext(path)
    if not text.strip():
        raise SummaryError('Word 文稿是空的，无法总结', api_failed=False)
    return request_summary(config, load_prompt(), text, Path(path).name)


def markdown_to_html(markdown):
    """把总结 Markdown 转成不含原始 HTML 的标题、段落和列表。"""
    import html as html_lib
    lines = markdown.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    parts = []
    paragraph = []

    def inline(text):
        escaped = html_lib.escape(text)
        escaped = re.sub(r'`([^`]+)`', r'<code>\1</code>', escaped)
        escaped = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', escaped)
        escaped = re.sub(r'__([^_]+)__', r'<strong>\1</strong>', escaped)
        escaped = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', escaped)
        return escaped

    def flush_paragraph():
        if paragraph:
            parts.append('<p>' + inline(' '.join(paragraph)) + '</p>')
            paragraph.clear()

    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            flush_paragraph()
            index += 1
            continue
        if line.strip().startswith('```'):
            flush_paragraph()
            index += 1
            code = []
            while index < len(lines) and not lines[index].strip().startswith('```'):
                code.append(html_lib.escape(lines[index]))
                index += 1
            if index < len(lines):
                index += 1
            parts.append('<pre><code>' + '\n'.join(code) + '</code></pre>')
            continue
        heading = re.match(r'(#{1,6})\s+(.*)$', line.strip())
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            parts.append(f'<h{level}>{inline(heading.group(2).strip())}</h{level}>')
            index += 1
            continue
        if re.match(r'\d+[.)]\s+\S', line.strip()) or re.match(r'[-*+]\s+\S', line.strip()):
            flush_paragraph()
            ordered = bool(re.match(r'\d+[.)]\s+\S', line.strip()))
            tag = 'ol' if ordered else 'ul'
            items = []
            pattern = r'\d+[.)]\s+(.*)$' if ordered else r'[-*+]\s+(.*)$'
            while index < len(lines):
                matched = re.match(pattern, lines[index].strip())
                if not matched:
                    break
                items.append('<li>' + inline(matched.group(1).strip()) + '</li>')
                index += 1
            parts.append(f'<{tag}>{"".join(items)}</{tag}>')
            continue
        paragraph.append(line.strip())
        index += 1
    flush_paragraph()
    return ''.join(parts)
```

### FILE: summary_prompt.txt
```text
请总结用户下一条消息中的 Word 文稿。文稿来自语音识别，可能有错别字。

必须遵守：
1. 在最大程度保证信息完整、要素要点不遗漏的前提下进行总结。不要为了简短而丢掉关键事实、数字、人名、时间、观点、因果关系和结论。
2. 以提纲形式，或带序号的段落形式来写。
3. 只返回 Markdown。请使用标题、有序列表或编号段落，方便直接排版显示。
4. 不要把全文包进代码块，不要附加“以下是总结”之类的前后说明。
5. 不要编造文稿里没有的内容。识别不确定的地方保持谨慎，不要补写成确定事实。
```

### FILE: task_controls.py
```text
"""Stop one verified reader and move its local artifacts to the Trash."""
import json
import os
import re
import shlex
import signal
import subprocess
import time
from pathlib import Path


def reader_pids(root, folder):
    if os.name == 'nt':
        import psutil
        verified = []
        for process in psutil.process_iter(['pid', 'cmdline']):
            try:
                args = process.info['cmdline'] or []
                if len(args) >= 4 and Path(args[1]).resolve() == (root/'reader.py').resolve() and args[2] == 'prepare' and args[3] == json.loads((folder/'job.json').read_text(encoding='utf-8'))['url']:
                    verified.append(process.pid)
            except (psutil.NoSuchProcess, psutil.AccessDenied, OSError, ValueError):
                continue
        return verified
    result=subprocess.run(['/usr/sbin/lsof','-t',str(folder/'.prepare.lock')],capture_output=True,text=True)
    verified=[]
    for value in result.stdout.split():
        pid=int(value)
        command=subprocess.run(['/bin/ps','-p',str(pid),'-o','command='],capture_output=True,text=True)
        args=shlex.split(command.stdout.strip())
        if len(args)>=3 and args[1]==str(root/'reader.py') and args[2]=='prepare':verified.append(pid)
    return verified


def stop_reader(pid):
    if os.name == 'nt':
        import psutil
        try:
            parent = psutil.Process(pid)
            children = parent.children(recursive=True)
            for process in reversed(children):
                try: process.terminate()
                except psutil.NoSuchProcess: pass
            parent.terminate()
            psutil.wait_procs(children + [parent], timeout=10)
        except psutil.NoSuchProcess:
            pass
        return
    children=subprocess.run(['/usr/bin/pgrep','-P',str(pid)],capture_output=True,text=True)
    for child in children.stdout.split():stop_reader(int(child))
    try:os.kill(pid,signal.SIGTERM)
    except ProcessLookupError:pass


def trash_task(root, work, output_roots, ident):
    from send2trash import send2trash
    from docx import Document
    from runtime_compat import file_lock as fcntl
    if not re.fullmatch('[0-9a-f]{12}',ident):raise ValueError('任务编号不合法')
    folder=work/'jobs'/ident
    if folder.is_symlink() or not folder.exists():raise ValueError('任务不存在')
    meta=json.loads((folder/'job.json').read_text(encoding="utf-8"))
    (folder/'.deleting').touch()
    for pid in reader_pids(root,folder):stop_reader(pid)
    # Do not remove files until the reader has actually relinquished ownership.
    with (folder/'.prepare.lock').open('a') as lock:
        deadline=time.monotonic()+15
        while True:
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB);break
            except BlockingIOError:
                if time.monotonic()>deadline:
                    (folder/'.deleting').unlink(missing_ok=True)
                    raise ValueError('任务尚未停止，未删除文件。请稍后重试。')
                time.sleep(.2)
        meta=json.loads((folder/'job.json').read_text(encoding="utf-8"))
        candidates=set()
        owned=set()
        reservation=folder/'export-target.json'
        if reservation.exists():
            record=json.loads(reservation.read_text(encoding="utf-8"))
            if record.get('url')==meta.get('url'):
                target=Path(record['path'])
                owned.update([target,target.with_suffix('.partial.docx')])
                candidates.update(owned)
        if meta.get('document'):
            candidates.add(Path(meta['document']));owned.add(Path(meta['document']))
        name=meta.get('name')
        if name:
            for base in output_roots:
                for suffix in ('.docx','.partial.docx'):
                    candidates.add(base/(name+suffix))
                    candidates.add(base/(name+' ('+ident+')'+suffix))
        for path in candidates:
            if path.exists() and (path.is_symlink() or not any(base.resolve() in path.resolve().parents for base in output_roots)):
                raise ValueError('文稿路径不属于工具输出目录，未删除任务')
        for path in candidates:
            if not path.exists():continue
            if path.is_symlink() or not any(base.resolve() in path.resolve().parents for base in output_roots):
                raise ValueError('文稿路径不属于工具输出目录，未删除任务')
            try:
                paragraphs=Document(path).paragraphs
                belongs=path in owned or bool(paragraphs and paragraphs[0].text==meta.get('url'))
            except Exception:
                # An incomplete file is owned only if it was explicitly recorded.
                belongs=str(path)==meta.get('document') or path in owned
                if not belongs and path.suffix=='.docx' and '.partial' in path.name:
                    raise ValueError('无法确认未完成文稿的归属，已保留文件，请检查')
            if belongs:send2trash(str(path.resolve()))
        for base in output_roots[1:]:
            legacy=base/ident
            if legacy.is_dir() and not legacy.is_symlink():send2trash(str(legacy.resolve()))
        # Windows cannot recycle a directory containing an open lock handle.
        if os.name == 'nt':
            fcntl.flock(lock, fcntl.LOCK_UN)
            lock.close()
        send2trash(str(folder.resolve()))
    return {'ok':True,'message':'本机任务与相关文件已移入废纸篓。千问云端记录需在千问网页中管理。'}
```

### FILE: task_numbering.py
```text
"""Persistent task IDs: deletion never releases a sequence number."""
import json,time
from pathlib import Path
from runtime_compat import file_lock as fcntl

def numbers(work):
    work=Path(work);work.mkdir(parents=True,exist_ok=True)
    with (work/'task-numbers.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        path=work/'task-numbers.json'
        ledger=json.loads(path.read_text()) if path.exists() else {'next':1,'tasks':{}}
        ledger.setdefault('created',{})
        pending=[]
        for record in (work/'jobs').glob('*/job.json'):
            meta=json.loads(record.read_text());stat=record.parent.stat()
            created=meta.get('created_at',getattr(stat,'st_birthtime',stat.st_mtime))
            ident=record.parent.name
            if ident in ledger['tasks'] and ledger['created'].get(ident,created)==created:
                ledger['created'][ident]=created;continue
            pending.append((created,ident))
        for created,ident in sorted(pending):
            ledger['created'][ident]=created
            ledger['tasks'][ident]=ledger['next'];ledger['next']+=1
        from reader import save_json
        save_json(path,ledger)
        return dict(ledger['tasks'])

def document_name(number,name):return f'{number} - {name}'

def migrate_documents(work,output):
    """Rename only recorded completed documents; never touch a running reader."""
    from reader import save_json,configure_folder_sort
    mapping=numbers(work);output=Path(output);renamed=[]
    for record in (Path(work)/'jobs').glob('*/job.json'):
        with (record.parent/'.prepare.lock').open('a') as lock:
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:continue
            meta=json.loads(record.read_text())
            if meta.get('state')!='completed' or not meta.get('document'):continue
            old=Path(meta['document'])
            if old.parent.resolve()!=output.resolve() or not old.is_file() or old.is_symlink():continue
            new=output/(document_name(mapping[record.parent.name],meta['name'])+'.docx')
            if new!=old:
                if new.exists():raise ValueError('编号文稿名称已存在，未覆盖：'+new.name)
                old.rename(new);meta['document']=str(new);save_json(record,meta)
                save_json(record.parent/'export-target.json',{'path':str(new),'url':meta['url']})
                renamed.append(new.name)
    if output.exists():configure_folder_sort(output)
    return renamed
```

### FILE: test_app.py
```text
import json
import tempfile
import queue
import unittest
from pathlib import Path
from unittest.mock import patch
from docx import Document
import app


class PageTests(unittest.TestCase):
    def fixture(self, root):
        job = root / 'work/jobs/123456abcdef'
        job.mkdir(parents=True)
        output = root / 'downloads'
        output.mkdir()
        path = output / '文稿.docx'
        doc = Document()
        doc.add_paragraph('https://example.com/video')
        doc.add_heading('测试标题', 0)
        doc.add_paragraph(app.NOTICE)
        doc.add_paragraph('全文末尾 <script>不能执行</script>')
        doc.save(path)
        (job / 'job.json').write_text(json.dumps({'document': str(path)}), encoding="utf-8")
        return job, output, path

    def test_preview_contains_saved_text_and_notice(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output):
                page = app.preview_document(job.name).decode()
                fragment = app.document_html(job.name)
            self.assertIn('全文末尾 &lt;script&gt;不能执行&lt;/script&gt;', page)
            self.assertIn(app.NOTICE, page)
            self.assertIn('class=notice', page)
            self.assertNotIn('<script>', page)
            self.assertIn(fragment, page)
            self.assertIn('<h1>', fragment)
            self.assertNotIn('<script>', fragment)

    def test_reveal_exact_document_without_shell(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('app.subprocess.run') as run, patch('app.os.startfile', create=True) as startfile:
                run.return_value.returncode = 0
                app.reveal_document(job.name)
                if app.os.name == 'nt':
                    startfile.assert_called_once_with(str(path.resolve().parent))
                    run.assert_not_called()
                else:
                    run.assert_called_once_with(['/usr/bin/open', '-a', 'Finder', str(path.resolve().parent)], capture_output=True, text=True, timeout=15)
                path.unlink()
                with self.assertRaises(ValueError):
                    app.reveal_document(job.name)

    def test_queued_title_is_read_from_separate_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job = root / 'jobs/123456abcdef'
            job.mkdir(parents=True)
            (job / 'job.json').write_text(json.dumps({'url': 'https://example.com/v', 'state': 'queued'}), encoding="utf-8")
            (job / 'page-title.json').write_text(json.dumps({'title': '对话视频'}), encoding="utf-8")
            with patch.object(app, 'WORK', root),patch.object(app,'pending',{job.name}):
                items = app.list_jobs()
            self.assertEqual(items[0]['title'], '对话视频')
            self.assertEqual(items[0]['state'], 'queued')

    def test_title_lookup_does_not_overwrite_active_progress(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job = root / 'jobs/123456abcdef'
            job.mkdir(parents=True)
            meta = {'url': 'https://example.com/v', 'state': 'transcribing', 'transcribed_seconds': 123}
            (job / 'job.json').write_text(json.dumps(meta), encoding="utf-8")
            with patch.object(app, 'WORK', root), patch('app.subprocess.run') as run:
                run.return_value.returncode = 0
                run.return_value.stdout = '对话标题\n'
                app.fetch_title(job.name, meta['url'])
            self.assertEqual(json.loads((job / 'job.json').read_text(encoding="utf-8")), meta)
            self.assertEqual(json.loads((job / 'page-title.json').read_text(encoding="utf-8"))['title'], '对话标题')

    def test_restart_recovers_only_unfinished_in_original_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for ident, state, created in [('000000000001','queued',3), ('000000000002','transcribing',1),
                                           ('000000000003','completed',2), ('000000000004','failed',4)]:
                folder = root / 'jobs' / ident
                folder.mkdir(parents=True)
                (folder/'job.json').write_text(json.dumps({'state':state,'created_at':created,'url':'https://example.com/'+ident}), encoding="utf-8")
            restored = queue.Queue()
            with patch.object(app,'WORK',root), patch.object(app,'tasks',restored), patch.object(app,'pending',set()), patch('app.start_title_lookup'):
                app.resume_jobs()
                self.assertTrue(restored.empty())
                for ident in ['000000000001','000000000002']:
                    self.assertEqual(json.loads((root/'jobs'/ident/'job.json').read_text())['state'],'interrupted')

    def test_live_reader_and_queued_tasks_are_not_interrupted(self):
        from runtime_compat import file_lock
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);folder=root/'jobs/000000000001';folder.mkdir(parents=True)
            record=folder/'job.json';record.write_text(json.dumps({'state':'transcribing','url':'https://example.com'}))
            with patch.object(app,'WORK',root),patch.object(app,'pending',set()):
                with (folder/'.prepare.lock').open('a') as lock:
                    file_lock.flock(lock,file_lock.LOCK_EX | file_lock.LOCK_NB)
                    self.assertEqual(app.list_jobs()[0]['state'],'transcribing')
                    file_lock.flock(lock,file_lock.LOCK_UN)
                with patch.object(app,'pending',{folder.name}):
                    self.assertEqual(app.list_jobs()[0]['state'],'transcribing')
                self.assertEqual(app.list_jobs()[0]['state'],'interrupted')



class SubmissionSnapshotTests(unittest.TestCase):
    def test_submission_response_contains_numbered_persisted_card(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);job=root/'jobs/123456abcdef';job.mkdir(parents=True)
            (job/'job.json').write_text(json.dumps({'url':'https://example.com','state':'queued'}))
            with patch.object(app,'WORK',root):
                response=app.submission_result(job.name)
            self.assertEqual(response['job']['id'],job.name)
            self.assertEqual(response['job']['state'],'queued')
            self.assertGreater(response['job']['task_number'],0)
            self.assertFalse(response['job']['has_document'])

class WorkerFailureTests(unittest.TestCase):
    def test_launch_failure_is_visible_and_next_job_runs(self):
        from unittest.mock import MagicMock
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)
            identifiers=['000000000001','000000000002']
            for ident in identifiers:
                folder=work/'jobs'/ident;folder.mkdir(parents=True)
                (folder/'job.json').write_text(json.dumps({'url':'https://example.com/'+ident,'state':'queued','engine':'qianwen'}), encoding="utf-8")
            fakequeue=MagicMock()
            fakequeue.get.side_effect=[(ident,'https://example.com/'+ident,ident) for ident in identifiers]+[StopIteration()]
            process=MagicMock();process.wait.return_value=0
            with patch.object(app,'WORK',work),patch.object(app,'tasks',fakequeue),patch.object(app,'pending',set(identifiers)),patch.object(app,'generations',{}),patch.object(app,'cancelled',set()),patch.object(app,'active_readers',{}),patch('app.subprocess.Popen',side_effect=[OSError('launch failed'),process]) as run:
                with self.assertRaises(StopIteration):app.worker()
            first=json.loads((work/'jobs'/identifiers[0]/'job.json').read_text(encoding="utf-8"))
            self.assertEqual(first['state'],'failed');self.assertIn('launch failed',first['error'])
            self.assertEqual(run.call_count,2)
            self.assertEqual(fakequeue.task_done.call_count,2)

class LocalUploadTests(unittest.TestCase):
    def test_rejects_incomplete_upload_without_queuing_or_residue(self):
        import io
        with tempfile.TemporaryDirectory() as tmp,patch.object(app,'WORK',Path(tmp)),patch.object(app,'enqueue') as enqueue:
            with self.assertRaisesRegex(ValueError,'上传中断'):
                app.receive_upload(io.BytesIO(b'abc'),10,'test.mp3')
            enqueue.assert_not_called()
            self.assertFalse(list((Path(tmp)/'jobs').glob('*/job.json')))

    def test_http_upload_streams_file_and_preserves_chinese_name(self):
        import hashlib, http.client, threading
        from urllib.parse import quote
        from http.server import ThreadingHTTPServer
        server=ThreadingHTTPServer(('127.0.0.1',0),app.Handler)
        port=server.server_port
        def same_ident(url, engine='qianwen', recovery=False):
            return hashlib.sha256(url.encode()).hexdigest()[:12]
        with tempfile.TemporaryDirectory() as tmp,patch.object(app,'WORK',Path(tmp)),patch.object(app,'PORT',port),patch.object(app,'enqueue',side_effect=same_ident) as enqueue:
            thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            try:
                conn=http.client.HTTPConnection('127.0.0.1',port)
                conn.request('POST','/upload',body=b'example-audio',headers={'Origin':f'http://127.0.0.1:{port}','X-File-Name':quote('采访.mp3'),'Content-Type':'application/octet-stream'})
                response=conn.getresponse();result=json.loads(response.read());conn.close()
                ident=same_ident(enqueue.call_args.args[0])
                self.assertEqual(response.status,200);self.assertEqual(result['id'],ident)
                self.assertGreater(result['job']['task_number'],0)
                enqueue.assert_called_once()
                meta=json.loads((Path(tmp)/'jobs'/ident/'job.json').read_text(encoding="utf-8"))
                self.assertEqual(meta['source_label'],'本地上传文件：采访.mp3')
                self.assertEqual(Path(meta['media']).read_bytes(),b'example-audio')
            finally:server.shutdown();server.server_close();thread.join()

    def test_unsupported_file_rejected_before_writing(self):
        import io
        with tempfile.TemporaryDirectory() as tmp,patch.object(app,'WORK',Path(tmp)):
            with self.assertRaises(ValueError):app.receive_upload(io.BytesIO(b'abc'),3,'a.command')
            self.assertFalse((Path(tmp)/'jobs').exists())

class SynchronizedDeleteTests(unittest.TestCase):
    def test_missing_cloud_record_success_reports_all_three_elements(self):
        report=app.deletion_report(True,'not_found')
        self.assertEqual(report['status'],'success')
        self.assertEqual(len(report['elements']),3)
        self.assertIn('未找到对应千问记录',report['elements'][2]['detail'])
        self.assertIn('删除成功',report['elements'][0]['detail'])

    def test_partial_failure_keeps_cloud_success_in_report(self):
        report=app.deletion_report(False,'deleted','文件被占用')
        self.assertEqual(report['elements'][2]['detail'],'删除成功')
        self.assertEqual([e['status'] for e in report['elements']],['failed','failed','success'])
        self.assertIn('未全部删除成功',report['elements'][1]['detail'])
        self.assertIn('文件被占用',report['message'])

    def test_failed_deletion_result_survives_task_list_refresh(self):
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp);folder=work/'jobs/123456abcdef';folder.mkdir(parents=True)
            (folder/'job.json').write_text(json.dumps({'state':'completed','created_at':1}), encoding="utf-8")
            (folder/'delete-result.json').write_text(json.dumps({'status':'failed','message':'删除失败：登录失效'}), encoding="utf-8")
            with patch.object(app,'WORK',work):
                self.assertEqual(app.list_jobs()[0]['deletion_result']['message'],'删除失败：登录失效')

    def test_successful_delete_removes_task_from_list(self):
        import shutil
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp);folder=work/'jobs/123456abcdef';folder.mkdir(parents=True)
            (folder/'job.json').write_text(json.dumps({'state':'completed','created_at':1}), encoding="utf-8")
            def trash(root,work,outputs,ident):
                shutil.rmtree(work/'jobs'/ident)
                return {'ok':True}
            with patch.object(app,'WORK',work),patch('task_controls.reader_pids',return_value=[]),patch('task_controls.trash_task',side_effect=trash),patch('app.subprocess.run',return_value=SimpleNamespace(returncode=0)):
                self.assertEqual(len(app.list_jobs()),1)
                self.assertTrue(app.delete_task('123456abcdef')['ok'])
                self.assertEqual(app.list_jobs(),[])

    def test_cloud_failure_preserves_local_document_and_task(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp);folder=work/'jobs/123456abcdef';folder.mkdir(parents=True)
            doc=work/'keep.docx';doc.write_bytes(b'keep')
            (folder/'job.json').write_text(json.dumps({'state':'completed','document':str(doc)}), encoding="utf-8")
            with patch.object(app,'WORK',work),patch('task_controls.reader_pids',return_value=[]),patch('task_controls.trash_task') as trash,patch('app.subprocess.run',return_value=SimpleNamespace(returncode=1,stderr='登录失效')):
                with self.assertRaisesRegex(ValueError,'登录失效'):app.delete_task('123456abcdef')
                trash.assert_not_called()
            self.assertTrue(doc.exists());self.assertTrue((folder/'job.json').exists())
            self.assertFalse((folder/'.deleting').exists())

if __name__ == '__main__':
    unittest.main()

class DuplicateTaskTests(unittest.TestCase):
    def test_exact_link_and_filename_with_extension(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);job=root/'jobs/123456abcdef';job.mkdir(parents=True)
            (job/'job.json').write_text(json.dumps({'url':'https://example.com/a?x=1','source_kind':'local','source_label':'本地上传文件：测试.MP4','created_at':1}))
            with patch.object(app,'WORK',root):
                with self.assertRaises(app.DuplicateTask) as caught:app.reject_duplicate(url='https://example.com/a?x=1')
                self.assertEqual(caught.exception.task_numbers,[1])
                with self.assertRaises(app.DuplicateTask):app.reject_duplicate(original_name='测试.MP4')
                app.reject_duplicate(original_name='测试.mp4')
                app.reject_duplicate(original_name='测试.mp3')
                app.reject_duplicate(url='https://example.com/a?x=2')

    def test_restart_bypasses_duplicate_guard(self):
        with patch('app.reject_duplicate') as guard,patch('app.enqueue',return_value='task'):
            self.assertEqual(app.submit_url('https://example.com',True),'task');guard.assert_not_called()

class VideoIdentityTests(unittest.TestCase):
    def test_youtube_share_variants_match(self):
        expected=('youtube','abcdefghijk')
        for url in ['https://youtu.be/abcdefghijk?si=share','https://www.youtube.com/watch?v=abcdefghijk&t=20','https://m.youtube.com/watch?feature=share&v=abcdefghijk','https://youtube.com/shorts/abcdefghijk','https://youtube.com/embed/abcdefghijk','https://youtube.com/live/abcdefghijk']:
            self.assertEqual(app.video_identity(url),expected)
        self.assertNotEqual(app.video_identity('https://youtu.be/abcdefghijK'),expected)
        self.assertIsNone(app.video_identity('https://youtube.com.attacker.test/watch?v=abcdefghijk'))

    def test_bilibili_parts_are_distinct(self):
        base='https://www.bilibili.com/video/BV1234567890'
        self.assertEqual(app.video_identity(base),app.video_identity(base+'?p=1&share_source=copy'))
        self.assertNotEqual(app.video_identity(base),app.video_identity(base+'?p=2'))
        self.assertIsNone(app.video_identity(base+'?p=bad'))

    def test_duplicate_guard_checks_saved_alternate_url(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);job=root/'jobs/123456abcdef';job.mkdir(parents=True)
            (job/'job.json').write_text(json.dumps({'url':'https://youtube.com/watch?v=abcdefghijk','created_at':1}))
            with patch.object(app,'WORK',root):
                with self.assertRaises(app.DuplicateTask):app.reject_duplicate(url='https://youtu.be/abcdefghijk?si=share')
                app.reject_duplicate(url='https://youtu.be/abcdefghijK')

class CompletionOrderTests(unittest.TestCase):
    def test_unfinished_first_then_return_to_number_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for n,state in [(1,'failed'),(2,'completed'),(3,'completed')]:
                job=root/'jobs'/f'{n:012x}';job.mkdir(parents=True)
                (job/'job.json').write_text(json.dumps({'state':state,'created_at':n,'url':'https://example.com/'+str(n)}))
            with patch.object(app,'WORK',root):
                items=app.list_jobs()
                self.assertEqual([i['task_number'] for i in items],[1,3,2])
                record=root/'jobs/000000000001/job.json'
                meta=json.loads(record.read_text());meta['state']='completed';record.write_text(json.dumps(meta))
                self.assertEqual([i['task_number'] for i in app.list_jobs()],[3,2,1])

class SelfCheckTests(unittest.TestCase):
    def test_retries_cleanup_and_interrupted_only_once(self):
        records=[{'id':'000000000001','state':'completed','has_document':True,'url':'https://a','qianwen_url':'https://cloud'}, {'id':'000000000002','state':'failed','url':'https://b'}, {'id':'000000000003','state':'completed','has_document':True,'url':'https://c','qianwen_delete_resolved':True}]
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for item in records:(root/'jobs'/item['id']).mkdir(parents=True)
            with patch.object(app,'WORK',root),patch.object(app,'last_self_check',0),patch.object(app,'pending',set()),patch('app.list_jobs',return_value=records),patch('app.enqueue') as queue:
                self.assertEqual(app.self_check()['queued'],2)
                app.self_check();self.assertEqual(queue.call_count,2)
                self.assertTrue(all(c.kwargs['recovery'] for c in queue.call_args_list))
```

### FILE: test_bilibili_download.py
```text
import unittest
from unittest.mock import patch
from bilibili_download import BiliBiliPageFallbackIE
class FallbackTests(unittest.TestCase):
 def test_optional_voucher_does_not_override_page(self):
  ie=BiliBiliPageFallbackIE()
  with patch('yt_dlp.extractor.bilibili.BiliBiliIE._download_playinfo',return_value={'v_voucher':'test'}),patch.object(ie,'extract_formats',return_value=[]),patch.object(ie,'report_warning'),patch.object(ie,'_download_webpage',return_value=None):
   self.assertIsNone(ie._download_playinfo('video','cid',fatal=False))
 def test_playable_api_kept(self):
  ie=BiliBiliPageFallbackIE();info={'dash':{'audio':[]}}
  with patch('yt_dlp.extractor.bilibili.BiliBiliIE._download_playinfo',return_value=info):self.assertIs(ie._download_playinfo('video','cid',fatal=False),info)
 def test_required_api_not_suppressed(self):
  ie=BiliBiliPageFallbackIE();info={'v_voucher':'test'}
  with patch('yt_dlp.extractor.bilibili.BiliBiliIE._download_playinfo',return_value=info):self.assertIs(ie._download_playinfo('video','cid'),info)

 def test_matching_page_streams_used(self):
  ie=BiliBiliPageFallbackIE();api={'v_voucher':'test'};play={'dash':{'audio':[{'id':1}]}}
  with patch('yt_dlp.extractor.bilibili.BiliBiliIE._download_playinfo',return_value=api),patch.object(ie,'extract_formats',side_effect=lambda data: [] if data==api else [{'url':'media'}]),patch.object(ie,'report_warning'),patch.object(ie,'_download_webpage',return_value='page'),patch.object(ie,'_search_json',side_effect=[{'videoData':{'cid':123}},{'data':play}]):
   self.assertIs(ie._download_playinfo('BVtest',123,fatal=False),play)
 def test_other_episode_not_used(self):
  ie=BiliBiliPageFallbackIE()
  with patch('yt_dlp.extractor.bilibili.BiliBiliIE._download_playinfo',return_value={'v_voucher':'test'}),patch.object(ie,'extract_formats',return_value=[]),patch.object(ie,'report_warning'),patch.object(ie,'_download_webpage',return_value='page'),patch.object(ie,'_search_json',return_value={'videoData':{'cid':999}}):
   self.assertIsNone(ie._download_playinfo('BVtest',123,fatal=False))
```

### FILE: test_browser_service.py
```text
import unittest
from unittest.mock import Mock,patch
from qianwen_browser import browser_context
class SharedPagesTests(unittest.TestCase):
 def test_each_client_owns_only_its_page(self):
  p=Mock();browser=p.chromium.connect_over_cdp.return_value;context=Mock();browser.contexts=[context]
  first,second=Mock(),Mock();context.new_page.side_effect=[first,second]
  with patch('browser_service.endpoint',return_value='ws://127.0.0.1:18769/devtools/browser/test'), patch('qianwen_browser.TaskContext',side_effect=lambda ctx: Mock(page=ctx.new_page(),pages=[])):
   # Exercise close ownership using independent page wrappers.
   from qianwen_browser import TaskContext
   TaskContext.side_effect=lambda ctx: type('Owned',(),{'page':(page:=ctx.new_page()),'pages':[page],'owner':Mock()})()
   with browser_context(p) as one:
    with browser_context(p) as two:
     self.assertIs(one.pages[0],first);self.assertIs(two.pages[0],second)
    second.close.assert_called_once();first.close.assert_not_called()
   first.close.assert_called_once();context.close.assert_not_called()
 def test_shared_browser_is_not_busy_for_deletion(self):
  from deletion_queue import browser_busy
  with patch('browser_service.endpoint',return_value='ws://localhost/test'):
   self.assertFalse(browser_busy('/unused'))

class LoginDiagnosticsTests(unittest.TestCase):
 def test_endpoint_explicitly_bypasses_proxy(self):
  from browser_service import endpoint
  import json
  response=Mock();response.__enter__=Mock(return_value=response);response.__exit__=Mock(return_value=False)
  response.read.return_value=json.dumps({'webSocketDebuggerUrl':'ws://127.0.0.1/test'}).encode()
  with patch('urllib.request.ProxyHandler') as proxy,patch('urllib.request.build_opener') as opener:
   opener.return_value.open.return_value=response
   self.assertEqual(endpoint(),'ws://127.0.0.1/test');proxy.assert_called_once_with({})
 def test_login_failure_surfaces_actual_busy_reason(self):
  import app,tempfile,json,time
  from pathlib import Path
  with tempfile.TemporaryDirectory() as tmp:
   work=Path(tmp);(work/'qianwen-auth.json').write_text('{}')
   (work/'qianwen-login-result.json').write_text(json.dumps({'error':'旧任务占用浏览器'}))
   process=Mock();process.poll.return_value=1
   with patch.object(app,'WORK',work),patch.object(app,'login_process',process),patch.object(app,'auth_check_started',time.time()),patch.object(app,'list_jobs',return_value=[]):
    self.assertEqual(app.login_status()['error'],'旧任务占用浏览器')
```

### FILE: test_deletion_queue.py
```text
import tempfile,json,unittest
from pathlib import Path
from unittest.mock import Mock,patch
from deletion_queue import DeletionQueue
class QueueTests(unittest.TestCase):
 def setup_queue(self):
  tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);work=Path(tmp.name);job=work/'jobs/123456abcdef';job.mkdir(parents=True);(job/'job.json').write_text('{}')
  delete=Mock(return_value={'deletion_result':{'status':'success','at':1}});failed=Mock(return_value={'status':'failed','at':1});q=DeletionQueue(work,delete,failed)
  return q,delete,failed,job
 def test_busy_waits_and_free_executes(self):
  q,delete,failed,job=self.setup_queue();self.assertEqual(q.submit(job.name)['status'],'pending')
  with patch('deletion_queue.browser_busy',return_value=True):q.run_once()
  delete.assert_not_called();failed.assert_not_called();self.assertTrue(q.has_pending())
  with patch('deletion_queue.browser_busy',return_value=False):q.run_once()
  delete.assert_called_once_with(job.name);self.assertFalse(q.has_pending())
 def test_restart_and_duplicate_submit(self):
  q,delete,failed,job=self.setup_queue();q.submit(job.name);q.submit(job.name)
  self.assertEqual(len(list(q.folder.glob('*.json'))),1)
  restored=DeletionQueue(q.work,delete,failed)
  with patch('deletion_queue.browser_busy',return_value=False):restored.run_once()
  delete.assert_called_once()
 def test_nonbusy_failure_is_reported(self):
  q,delete,failed,job=self.setup_queue();q.submit(job.name);delete.side_effect=ValueError('登录失效')
  with patch('deletion_queue.browser_busy',return_value=False):q.run_once()
  failed.assert_called_once_with(job.name,'登录失效');self.assertFalse(q.has_pending())
 def test_lock_race_stays_pending(self):
  q,delete,failed,job=self.setup_queue();q.submit(job.name);delete.side_effect=ValueError('千问浏览器正在使用中')
  with patch('deletion_queue.browser_busy',return_value=False):q.run_once()
  failed.assert_not_called();self.assertTrue(q.has_pending())
 def test_expired_queue_has_clear_failure(self):
  q,delete,failed,job=self.setup_queue();q.submit(job.name);p=q.folder/(job.name+'.json');d=json.loads(p.read_text());d['created_at']=0;p.write_text(json.dumps(d));q.run_once()
  delete.assert_not_called();self.assertIn('超过6小时',failed.call_args.args[1]);self.assertFalse(q.has_pending())

class QueueHTTPTests(unittest.TestCase):
 def test_delete_returns_pending_without_claiming_success(self):
  import app,http.client,threading
  from http.server import ThreadingHTTPServer
  fake=Mock();fake.submit.return_value= {'status':'pending','message':'等待千问浏览器空闲'}
  server=ThreadingHTTPServer(('127.0.0.1',0),app.Handler)
  with patch.object(app,'PORT',server.server_port),patch.object(app,'get_deletion_queue',return_value=fake):
   thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
   try:
    conn=http.client.HTTPConnection('127.0.0.1',server.server_port)
    conn.request('POST','/delete/123456abcdef',body='{}',headers={'Content-Type':'application/json','Origin':f'http://127.0.0.1:{server.server_port}'})
    response=conn.getresponse();data=json.loads(response.read())
    self.assertEqual(response.status,202);self.assertEqual(data['deletion_result']['status'],'pending')
    fake.submit.assert_called_once_with('123456abcdef');conn.close()
   finally:server.shutdown();server.server_close();thread.join()
```

### FILE: test_export_download.py
```text
import unittest,tempfile,base64,io,zipfile
from pathlib import Path
from unittest.mock import Mock
from qianwen_browser import save_export_download
class ExportTests(unittest.TestCase):
 def test_cancelled_download_uses_same_page_and_validates_word(self):
  stream=io.BytesIO()
  with zipfile.ZipFile(stream,'w') as z:z.writestr('word/document.xml','<document/>')
  download=Mock();download.save_as.side_effect=RuntimeError('Download.save_as: canceled');download.url='blob:export'
  page=Mock();page.evaluate.return_value=base64.b64encode(stream.getvalue()).decode()
  with tempfile.TemporaryDirectory() as tmp:
   target=Path(tmp)/'original.docx';save_export_download(download,page,target);self.assertEqual(target.read_bytes(),stream.getvalue())
  self.assertEqual(page.evaluate.call_args.args[1],'blob:export')
 def test_invalid_download_not_saved(self):
  download=Mock();download.save_as.side_effect=RuntimeError('canceled');page=Mock();page.evaluate.return_value=base64.b64encode(b'<html>login</html>').decode()
  with tempfile.TemporaryDirectory() as tmp:
   target=Path(tmp)/'original.docx'
   with self.assertRaises(RuntimeError):save_export_download(download,page,target)
   self.assertFalse(target.exists())

 def test_empty_saved_download_uses_recovery(self):
  stream=io.BytesIO()
  with zipfile.ZipFile(stream,'w') as z:z.writestr('word/document.xml','<document/>')
  download=Mock();download.url='blob:export';download.save_as.side_effect=lambda path:Path(path).write_bytes(b'')
  page=Mock();page.evaluate.return_value=base64.b64encode(stream.getvalue()).decode()
  with tempfile.TemporaryDirectory() as tmp:
   target=Path(tmp)/'original.docx';save_export_download(download,page,target);self.assertEqual(target.read_bytes(),stream.getvalue())
 def test_network_failure_leaves_no_partial_file(self):
  download=Mock();download.save_as.side_effect=RuntimeError('canceled');page=Mock();page.evaluate.side_effect=RuntimeError('Failed to fetch')
  with tempfile.TemporaryDirectory() as tmp:
   target=Path(tmp)/'original.docx'
   with self.assertRaisesRegex(RuntimeError,'无需重新上传'):save_export_download(download,page,target)
   self.assertFalse(target.exists());self.assertFalse(target.with_suffix('.partial.docx').exists())

 def test_large_file_uses_local_cdp_path(self):
  from qianwen_browser import set_local_upload_file
  with tempfile.TemporaryDirectory() as tmp:
   path=Path(tmp)/'large.mp3'
   with path.open('wb') as f:f.truncate(51*1024*1024)
   chooser=Mock();page=Mock();session=page.context.new_cdp_session.return_value
   session.send.side_effect=[{'root':{'nodeId':1}},{'nodeId':2},{}]
   set_local_upload_file(page,chooser,path)
   chooser.set_files.assert_not_called();session.send.assert_any_call('DOM.setFileInputFiles',{'nodeId':2,'files':[str(path.resolve())]});session.detach.assert_called_once()
 def test_file_size_error_does_not_suggest_login(self):
  from qianwen_browser import upload_failure_message
  error='Cannot transfer files larger than 50Mb'
  self.assertEqual(upload_failure_message('cloud_uploading',error),error)
```

### FILE: test_gemini.py
```text
"""YouTube / X routing and Gemini transcription. Mock responses only; no real key or network."""
import argparse
import hashlib
import json
import os
import subprocess
import tempfile
import threading
import unittest
import wave
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from docx import Document
import app
import gemini_transcribe
import reader


SECRET = 'gemini-test-key-do-not-store'


def write_wav(path, seconds=1):
    with wave.open(str(path), 'wb') as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(16000)
        handle.writeframes(b'\0' * int(seconds * 16000 * 2))


def word(text, start, end, speaker=''):
    item = {'type': 'word_info', 'text': text, 'start_offset': f'{start}s', 'end_offset': f'{end}s'}
    if speaker:
        item['speaker'] = speaker
    return item


def completed_payload(words):
    return {
        'id': 'interactions/demo',
        'status': 'completed',
        'output_text': ''.join(item['text'] for item in words),
        'steps': [{'type': 'model_output', 'content': [{'type': 'text', 'text': 'transcript', 'annotations': words}]}],
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = payload if isinstance(payload, bytes) else payload.encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def _read(self):
        length = int(self.headers.get('Content-Length') or 0)
        body = self.rfile.read(length)
        path = self.path.split('?')[0]
        self.server.calls.append(path)
        self.server.keys.append(self.headers.get('x-goog-api-key'))
        return path, body

    def do_POST(self):
        path, body = self._read()
        if path == '/upload/v1beta/files':
            self.send_response(200)
            self.send_header('x-goog-upload-url', self.server.upload_url)
            self.send_header('Content-Length', '0')
            self.end_headers()
            return
        if path == '/upload/session':
            payload = {'file': {'name': 'files/demo', 'uri': 'files/demo', 'mimeType': 'audio/wav', 'state': self.server.upload_state}}
            return self._send(200, json.dumps(payload))
        if path == '/v1beta/interactions':
            self.server.interaction = json.loads(body.decode())
            if self.server.fail_status:
                leaked = self.headers.get('x-goog-api-key') or ''
                return self._send(self.server.fail_status, json.dumps({'error': {'message': 'bad ' + leaked}}))
            if self.server.pending_once:
                self.server.pending_once = False
                return self._send(200, json.dumps({'id': 'interactions/demo', 'status': 'in_progress'}))
            return self._send(200, json.dumps(self.server.completed))
        self._send(404, '{}')

    def do_GET(self):
        path, _body = self._read()
        if path == '/v1beta/files/demo':
            return self._send(200, json.dumps({'name': 'files/demo', 'uri': 'files/demo', 'mimeType': 'audio/wav', 'state': 'ACTIVE'}))
        if path.startswith('/v1beta/interactions/'):
            return self._send(200, json.dumps(self.server.completed))
        self._send(404, '{}')

    def do_DELETE(self):
        self.server.calls.append('DELETE ' + self.path.split('?')[0])
        self.server.deleted = True
        self._send(500 if self.server.delete_fails else 200, b'')

    def log_message(self, format, *args):
        return


class GeminiServer:
    def __enter__(self):
        self.httpd = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.httpd.calls = []
        self.httpd.keys = []
        self.httpd.upload_url = f'http://127.0.0.1:{self.httpd.server_port}/upload/session'
        self.httpd.upload_state = 'PROCESSING'
        self.httpd.fail_status = 0
        self.httpd.pending_once = False
        self.httpd.completed = completed_payload([])
        self.httpd.deleted = False
        self.httpd.delete_fails = False
        self.httpd.interaction = None
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)
        self.thread.start()
        return self.httpd

    def __exit__(self, *args):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=3)


class RoutingTests(unittest.TestCase):
    def test_youtube_and_x_select_gemini_and_other_links_stay_on_qianwen(self):
        gemini_urls = [
            'https://www.youtube.com/watch?v=abcdefghijk',
            'https://youtu.be/abcdefghijk?si=share',
            'https://m.youtube.com/shorts/abcdefghijk',
            'https://music.youtube.com/watch?v=abcdefghijk',
            'https://www.youtube-nocookie.com/embed/abcdefghijk',
            'https://x.com/someuser/status/1234567890',
            'https://www.x.com/i/status/1234567890?s=20',
            'https://twitter.com/someuser/status/1234567890',
            'https://mobile.twitter.com/someuser/status/1234567890/video/1',
        ]
        qianwen_urls = [
            'https://www.bilibili.com/video/BV1234567890',
            'https://www.douyin.com/video/1',
            'https://example.com/watch?v=abcdefghijk',
            'https://youtube.com.attacker.test/watch?v=abcdefghijk',
            'https://notyoutube.com/watch?v=abcdefghijk',
            'https://notx.com/someuser/status/1',
            'https://x.com.attacker.test/someuser/status/1',
            'local://abc123',
        ]
        for url in gemini_urls:
            self.assertEqual(gemini_transcribe.engine_for(url), 'gemini', url)
        for url in qianwen_urls:
            self.assertEqual(gemini_transcribe.engine_for(url), 'qianwen', url)
        self.assertEqual(gemini_transcribe.engine_for('https://www.youtube.com/watch?v=abcdefghijk', 'local'), 'qianwen')
        self.assertEqual(gemini_transcribe.source_site('https://twitter.com/a/status/1'), 'x')
        self.assertEqual(gemini_transcribe.source_site('https://youtu.be/abcdefghijk'), 'youtube')

    def test_enqueue_records_engine_and_missing_key_does_not_queue(self):
        import queue
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / 'jobs').mkdir()
            missing = work / 'missing-gemini.json'
            env = {'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(missing)}
            with patch.object(app, 'WORK', work), patch.object(app, 'start_title_lookup'), patch.dict(os.environ, env, clear=False):
                with patch.object(app, 'enqueue', wraps=app.enqueue) as queued:
                    with self.assertRaises(gemini_transcribe.GeminiNotConfigured) as caught:
                        app.submit_url('https://www.youtube.com/watch?v=abcdefghijk')
                    queued.assert_not_called()
                self.assertIn('API接入', str(caught.exception))
                self.assertIn('不会改用千问', str(caught.exception))
                with self.assertRaises(gemini_transcribe.GeminiNotConfigured):
                    app.submit_url('https://x.com/someuser/status/123')
                ident = app.submit_url('https://www.bilibili.com/video/BV1234567890')
                self.assertEqual(json.loads((work / 'jobs' / ident / 'job.json').read_text())['engine'], 'qianwen')
                local = 'local://uploaded-file'
                local_id = hashlib.sha256(local.encode()).hexdigest()[:12]
                local_job = work / 'jobs' / local_id
                local_job.mkdir()
                (local_job / 'job.json').write_text(json.dumps({'url': local, 'source_kind': 'local', 'title': '本地', 'state': 'queued'}), encoding='utf-8')
                self.assertEqual(app.enqueue(local), local_id)
                self.assertEqual(json.loads((local_job / 'job.json').read_text())['engine'], 'qianwen')
                with patch.dict(os.environ, {'GEMINI_API_KEY': SECRET}, clear=False):
                    x_ident = app.submit_url('https://twitter.com/someuser/status/987654321')
                record = (work / 'jobs' / x_ident / 'job.json').read_text(encoding='utf-8')
                self.assertEqual(json.loads(record)['engine'], 'gemini')
                self.assertNotIn(SECRET, record)
            while True:
                try:
                    app.tasks.get_nowait()
                except queue.Empty:
                    break
                app.tasks.task_done()
            app.pending.clear()


class KeyStorageTests(unittest.TestCase):
    def test_key_stays_out_of_the_repository_and_responses(self):
        root = gemini_transcribe.ROOT
        gitignore = (root / '.gitignore').read_text(encoding='utf-8')
        self.assertIn('gemini-api.local.json', gitignore)
        example = json.loads((root / 'gemini-api.example.json').read_text(encoding='utf-8'))
        self.assertEqual(example['api_key'], '')
        ignored = subprocess.run(['git', 'check-ignore', 'gemini-api.local.json'], cwd=root, capture_output=True, text=True)
        self.assertEqual(ignored.returncode, 0)
        tracked = subprocess.check_output(['git', 'ls-files'], cwd=root, text=True).splitlines()
        self.assertNotIn('gemini-api.local.json', tracked)
        source = (root / 'gemini_transcribe.py').read_text(encoding='utf-8')
        self.assertNotIn('qianwen_browser', source)
        self.assertNotIn('import qianwen', source)
        self.assertNotIn('AIza', source)
        self.assertNotIn(SECRET, source)
        for name in ('app.py', 'reader.py', 'index.html', 'README.md', 'gemini-api.example.json'):
            text = (root / name).read_text(encoding='utf-8')
            self.assertNotIn(SECRET, text, name)
            self.assertNotIn('AIza', text, name)
        page = (root / 'index.html').read_text(encoding='utf-8')
        self.assertLess(page.index('id="summary-api-panel"'), page.index('id="gemini-api-key"'))
        self.assertLess(page.index('id="gemini-api-key"'), page.index('id="summary-card"'))
        self.assertLess(page.index('总结 API'), page.index('Gemini 语音识别'))
        self.assertIn('type="password"', page[page.index('id="gemini-api-key"'):page.index('id="gemini-api-key"') + 120])

    def test_save_hides_the_key_and_blank_keeps_the_saved_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'gemini-api.local.json'
            env = {'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(path)}
            with patch.dict(os.environ, env, clear=False):
                saved = gemini_transcribe.save_local_config({'api_key': SECRET})
                again = gemini_transcribe.save_local_config({'api_key': ''})
                described = gemini_transcribe.describe_config()
            blob = json.dumps(saved) + json.dumps(again) + json.dumps(described)
            self.assertNotIn(SECRET, blob)
            self.assertNotIn('api_key', blob)
            self.assertTrue(saved['has_gemini_key'])
            self.assertTrue(again['has_gemini_key'])
            self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['api_key'], SECRET)
            with patch.dict(os.environ, {'GEMINI_API_KEY': 'env-gemini-key', 'GEMINI_API_CONFIG': str(path)}, clear=False):
                overridden = gemini_transcribe.describe_config()
                self.assertEqual(gemini_transcribe.load_api_key(), 'env-gemini-key')
            self.assertEqual(overridden['gemini_key_from'], 'env')
            self.assertNotIn('env-gemini-key', json.dumps(overridden))
            self.assertIn('GEMINI_API_KEY', overridden['gemini_notice'])

    def test_http_save_does_not_return_the_gemini_key(self):
        import http.client
        from io import BytesIO

        class Response(BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                summary = Path(tmp) / 'summary-api.local.json'
                gemini = Path(tmp) / 'gemini-api.local.json'
                env = {'SUMMARY_API_URL': '', 'SUMMARY_API_KEY': '', 'SUMMARY_API_MODEL': '', 'SUMMARY_API_CONFIG': str(summary),
                       'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(gemini)}
                payload = json.dumps({'choices': [{'message': {'content': '好'}}]}).encode()
                with patch.object(app, 'PORT', port), patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', return_value=Response(payload)):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    body = json.dumps({'url': 'https://saved.example/v1', 'api_key': 'summary-secret', 'model': 'demo', 'gemini_api_key': SECRET}).encode()
                    conn.request('POST', '/summary/config', body=body, headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    posted = response.read().decode()
                    conn.close()
                    self.assertEqual(response.status, 200)
                    self.assertNotIn(SECRET, posted)
                    self.assertNotIn('summary-secret', posted)
                    self.assertTrue(json.loads(posted)['has_gemini_key'])
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('GET', '/summary/config')
                    fetched = conn.getresponse().read().decode()
                    conn.close()
                    self.assertNotIn(SECRET, fetched)
                    self.assertTrue(json.loads(fetched)['has_gemini_key'])
                    self.assertEqual(json.loads(gemini.read_text(encoding='utf-8'))['api_key'], SECRET)
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', '/summary/config', body=json.dumps({'url': '', 'api_key': '', 'model': '', 'gemini_api_key': ''}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    skipped = json.loads(conn.getresponse().read().decode())
                    conn.close()
                    self.assertTrue(skipped['summary_skipped'])
                    self.assertTrue(skipped['has_gemini_key'])
                    self.assertNotIn(SECRET, json.dumps(skipped))
                    self.assertEqual(json.loads(gemini.read_text(encoding='utf-8'))['api_key'], SECRET)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class TranscriptShapeTests(unittest.TestCase):
    def test_boundary_and_word_grouping(self):
        self.assertTrue(gemini_transcribe.diarize_for(15 * 60))
        self.assertFalse(gemini_transcribe.diarize_for(15 * 60 + 1))
        self.assertEqual(gemini_transcribe.transcription_mode(900)['diarization_mode'], 'speaker')
        self.assertNotIn('diarization_mode', gemini_transcribe.transcription_mode(901))
        self.assertEqual(gemini_transcribe.transcription_mode(901)['timestamp_granularities'], ['word'])
        short = gemini_transcribe.segments_from_words([
            word('今天', 0, 1, 'spk:0'), word('好', 1, 2, 'spk:0'),
            word('Hello', 2, 3, 'spk:1'), word('there', 3, 4, 'spk:1'),
        ], True)
        self.assertEqual(short[0]['speaker'], '发言人1')
        self.assertEqual(short[0]['text'], '今天好')
        self.assertEqual(short[1]['text'], 'Hello there')
        self.assertEqual(short[1]['speaker'], '发言人2')
        with self.assertRaises(gemini_transcribe.GeminiError) as missing_speaker:
            gemini_transcribe.segments_from_words([word('只有文字', 0, 1)], True)
        self.assertIn('发言人', str(missing_speaker.exception))
        self.assertIn('不会改用千问', str(missing_speaker.exception))
        with self.assertRaises(gemini_transcribe.GeminiError) as missing_time:
            gemini_transcribe.segments_from_words([{'type': 'word_info', 'text': '甲', 'speaker': 'spk:0'}], False)
        self.assertIn('时间戳', str(missing_time.exception))
        long = gemini_transcribe.segments_from_words([word('完整原文甲', 0, 2), word('完整原文乙', 1000, 1002)], False)
        self.assertEqual([item['text'] for item in long], ['完整原文甲', '完整原文乙'])
        self.assertTrue(all(item['speaker'] == '' for item in long))

    def _transcribe(self, server, duration, words):
        server.completed = completed_payload(words)
        with tempfile.TemporaryDirectory() as tmp:
            audio = Path(tmp) / 'audio.wav'
            write_wav(audio, 1)
            with patch.object(gemini_transcribe, 'ORIGIN', f'http://127.0.0.1:{server.server_port}'), patch.object(gemini_transcribe, 'POLL_SECONDS', 0), patch.dict(os.environ, {'GEMINI_API_KEY': SECRET, 'GEMINI_API_CONFIG': str(Path(tmp) / 'missing.json')}, clear=False):
                result = gemini_transcribe.transcribe_audio(audio, duration)
        return result

    def test_short_audio_requests_speakers_and_word_keeps_them(self):
        words = [word('今天', 0, 1, 'spk:0'), word('好', 1, 2, 'spk:0'), word('Hello', 2, 3, 'spk:1'), word('there', 3, 4, 'spk:1')]
        with GeminiServer() as server:
            server.pending_once = True
            result = self._transcribe(server, 120, words)
            self.assertTrue(server.deleted)
            mode = server.interaction['generation_config']['transcription_config']['mode']
            self.assertEqual(server.interaction['model'], 'gemini-transcribe-1')
            self.assertEqual(mode['type'], 'verbatim')
            self.assertEqual(mode['timestamp_granularities'], ['word'])
            self.assertEqual(mode['diarization_mode'], 'speaker')
            self.assertNotIn(SECRET, json.dumps(server.interaction))
            self.assertIn(SECRET, server.keys)
            self.assertIn('/v1beta/interactions/demo', server.calls)
        self.assertNotIn(SECRET, json.dumps(result))
        self._assert_word(result, 'https://www.youtube.com/watch?v=abcdefghijk', speakers=True)

    def test_long_audio_skips_diarization_but_keeps_text_and_timestamps(self):
        words = [word('完整原文甲', 0, 2), word('完整原文乙', 1000, 1002)]
        with GeminiServer() as server:
            result = self._transcribe(server, 15 * 60 + 1, words)
            mode = server.interaction['generation_config']['transcription_config']['mode']
            self.assertNotIn('diarization_mode', mode)
            self.assertEqual(mode['timestamp_granularities'], ['word'])
            self.assertTrue(server.deleted)
        self._assert_word(result, 'https://x.com/someuser/status/123', speakers=False)

    def test_http_failure_does_not_include_the_key(self):
        with GeminiServer() as server:
            server.upload_state = 'ACTIVE'
            server.fail_status = 500
            with tempfile.TemporaryDirectory() as tmp:
                audio = Path(tmp) / 'audio.wav'
                write_wav(audio, 1)
                with patch.object(gemini_transcribe, 'ORIGIN', f'http://127.0.0.1:{server.server_port}'), patch.dict(os.environ, {'GEMINI_API_KEY': SECRET, 'GEMINI_API_CONFIG': str(Path(tmp) / 'missing.json')}, clear=False):
                    with self.assertRaises(gemini_transcribe.GeminiError) as caught:
                        gemini_transcribe.transcribe_audio(audio, 30)
            self.assertIn('HTTP 500', str(caught.exception))
            self.assertIn('不会改用千问', str(caught.exception))
            self.assertNotIn(SECRET, str(caught.exception))
            self.assertTrue(server.deleted)

    def test_delete_failure_still_returns_the_transcript(self):
        words = [word('留下原文', 0, 2, 'spk:0')]
        with GeminiServer() as server:
            server.upload_state = 'ACTIVE'
            server.delete_fails = True
            result = self._transcribe(server, 30, words)
            self.assertTrue(server.deleted)
        self.assertEqual(result['segments'][0]['text'], '留下原文')
        self.assertEqual(result['model'], 'gemini-transcribe-1')

    def _assert_word(self, raw, url, speakers):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / 'work'
            output = Path(tmp) / 'out'
            job = work / 'jobs' / 'task'
            job.mkdir(parents=True)
            reader.save_json(job / 'job.json', {'url': url, 'title': '测试标题', 'name': '测试标题', 'state': 'downloaded'})
            reader.save_json(job / 'raw-transcript.json', raw)
            with patch.object(reader, 'WORK', work), patch.object(reader, 'OUTPUT', output):
                path = reader.build_document(job, raw)
            texts = [paragraph.text for paragraph in Document(path).paragraphs]
        self.assertEqual(texts[0], url)
        self.assertIn(reader.NOTICE, texts)
        captions = [text for text in texts if text.startswith('[')]
        self.assertTrue(captions)
        self.assertTrue(all('\u2013' in text for text in captions))
        joined = '\n'.join(texts)
        for segment in raw['segments']:
            self.assertIn(segment['text'], texts)
        if speakers:
            self.assertIn('发言人1', joined)
            self.assertIn('发言人2', joined)
            self.assertTrue(any('发言人1' in text for text in captions))
            self.assertTrue(any('发言人2' in text for text in captions))
        else:
            self.assertIn('不区分发言人', joined)
            self.assertTrue(all('发言人' not in text for text in captions))
            self.assertIn('[00:00:00\u201300:00:02]', captions[0])
            self.assertIn('[00:16:40\u201300:16:42]', captions[1])


class ReaderRoutingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.work = root / 'work'
        self.output = root / 'out'
        (self.work / 'jobs').mkdir(parents=True)
        self.addCleanup(self.temp.cleanup)
        for name, value in (('WORK', self.work), ('OUTPUT', self.output)):
            patcher = patch.object(reader, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.trash = root / 'trash'
        self.trash.mkdir()
        def move_to_trash(name):
            Path(name).replace(self.trash / Path(name).name)
        trash = patch('send2trash.send2trash', side_effect=move_to_trash)
        trash.start()
        self.addCleanup(trash.stop)
        ffmpeg = patch.object(reader, 'ffmpeg', return_value='/unused')
        ffmpeg.start()
        self.addCleanup(ffmpeg.stop)
        self.config = root / 'gemini-api.local.json'
        env = patch.dict(os.environ, {'GEMINI_API_KEY': '', 'GEMINI_API_CONFIG': str(self.config)}, clear=False)
        env.start()
        self.addCleanup(env.stop)

    def place(self, url, seconds=1, **extra):
        job = self.work / 'jobs' / hashlib.sha256(url.encode()).hexdigest()[:12]
        job.mkdir(exist_ok=True)
        audio = job / 'transcription-audio.wav'
        write_wav(audio, seconds)
        meta = {'url': url, 'title': '测试标题', 'name': '测试标题', 'media': str(audio), 'audio': str(audio),
                'duration': seconds, 'state': 'downloaded'}
        meta.update(extra)
        reader.save_json(job / 'job.json', meta)
        return job, audio

    def prepare(self, url):
        reader.prepare(argparse.Namespace(url=url, cookies_browser=None, engine='qianwen'))

    def test_youtube_and_x_use_gemini_word_and_cleanup(self):
        raw = {'model': 'gemini-transcribe-1', 'speaker_method': gemini_transcribe.SPEAKER_METHOD,
               'segments': [{'start': 0, 'end': 1, 'speaker': '发言人1', 'text': '完整识别原文'}]}
        for url in ('https://www.youtube.com/watch?v=abcdefghijk', 'https://x.com/someuser/status/55'):
            with self.subTest(url=url):
                job, audio = self.place(url)
                seen = {}

                def fake(path, duration, progress=None, environ=None):
                    seen['duration'] = duration
                    seen['path'] = str(path)
                    if progress:
                        progress('gemini_uploading')
                        progress('gemini_transcribing')
                    return raw

                with patch.dict(os.environ, {'GEMINI_API_KEY': SECRET}, clear=False), patch('gemini_transcribe.transcribe_audio', side_effect=fake), patch('qianwen_browser.export_with_retry') as qwen:
                    self.prepare(url)
                qwen.assert_not_called()
                saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
                self.assertEqual(saved['state'], 'completed')
                self.assertEqual(saved['engine'], 'gemini')
                self.assertEqual(saved['model'], 'gemini-transcribe-1')
                self.assertEqual(seen['duration'], 1)
                self.assertNotIn(SECRET, json.dumps(saved))
                texts = [paragraph.text for paragraph in Document(saved['document']).paragraphs]
                self.assertEqual(texts[0], url)
                self.assertIn(reader.NOTICE, texts)
                self.assertIn('[00:00:00\u201300:00:01] 发言人1', texts)
                self.assertIn('完整识别原文', texts)
                self.assertFalse(audio.exists())
                self.assertTrue((self.trash / audio.name).exists())
                self.assertTrue(saved['temporary_files_removed'])

    def test_other_link_and_local_file_still_use_qianwen(self):
        qwen_raw = {'model': 'qianwen-web', 'segments': [{'start': 0, 'end': 1, 'speaker': '发言人 1', 'text': '千问原文'}]}
        cases = [
            ('https://www.bilibili.com/video/BV1234567890', {}),
            ('local://abc', {'source_kind': 'local', 'source_label': '本地上传文件：youtube.com-采访.wav'}),
        ]
        for url, extra in cases:
            with self.subTest(url=url):
                job, _audio = self.place(url, **extra)
                with patch('qianwen_browser.export_with_retry', return_value=qwen_raw) as qwen, patch('gemini_transcribe.transcribe_audio') as gemini:
                    self.prepare(url)
                qwen.assert_called_once()
                gemini.assert_not_called()
                saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
                self.assertEqual(saved['engine'], 'qianwen')
                self.assertEqual(saved['state'], 'completed')

    def test_missing_gemini_key_fails_without_qianwen(self):
        url = 'https://youtu.be/abcdefghijk'
        job, audio = self.place(url)
        reader.save_json(job / 'raw-transcript.json', {'model': 'qianwen-web', 'segments': [{'start': 0, 'end': 1, 'speaker': '发言人 1', 'text': '不该沿用千问'}]})
        with patch('qianwen_browser.export_with_retry') as qwen, patch('gemini_transcribe.transcribe_audio') as gemini:
            with self.assertRaises(gemini_transcribe.GeminiNotConfigured):
                self.prepare(url)
        qwen.assert_not_called()
        gemini.assert_not_called()
        saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
        self.assertEqual(saved['state'], 'failed')
        self.assertIn('API接入', saved['error'])
        self.assertIn('不会改用千问', saved['error'])
        self.assertTrue(audio.exists())
        self.assertFalse(list(self.output.glob('*.docx')))

    def test_gemini_call_failure_fails_without_qianwen(self):
        url = 'https://twitter.com/someuser/status/123'
        job, audio = self.place(url)
        with patch.dict(os.environ, {'GEMINI_API_KEY': SECRET}, clear=False), patch('qianwen_browser.export_with_retry') as qwen, patch('gemini_transcribe.transcribe_audio', side_effect=gemini_transcribe.GeminiError('Gemini 语音识别失败（HTTP 503）。本次不会改用千问。')):
            with self.assertRaises(gemini_transcribe.GeminiError):
                self.prepare(url)
        qwen.assert_not_called()
        saved = json.loads((job / 'job.json').read_text(encoding='utf-8'))
        self.assertEqual(saved['state'], 'failed')
        self.assertIn('HTTP 503', saved['error'])
        self.assertIn('不会改用千问', saved['error'])
        self.assertNotIn(SECRET, saved['error'])
        self.assertNotIn(SECRET, json.dumps(saved))
        self.assertTrue(audio.exists())
        self.assertFalse(list(self.output.glob('*.docx')))


if __name__ == '__main__':
    unittest.main()
```

### FILE: test_install.py
```text
"""Installer safety and recovery regressions; no network/login in unit tests."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import install


class InstallerTests(unittest.TestCase):
    def test_platform_rejected_before_commands(self):
        with patch.object(install.platform, 'system', return_value='Linux'), patch.object(install, 'run') as run:
            with self.assertRaisesRegex(RuntimeError, 'Windows'):
                install.main([])
            run.assert_not_called()

    def test_wrong_node_version_or_arch_rejected(self):
        for version, arch in [('20.0.0', 'arm64'), ('22.0.0', 'x64')]:
            with self.subTest(version=version, arch=arch), patch.object(install.platform, 'system', return_value='Darwin'), patch.object(install.platform, 'machine', return_value='arm64'), patch.object(install.sys, 'version_info', (3,12)), patch.object(install.shutil, 'which', return_value='/node'), patch.object(install.subprocess, 'check_output', return_value=json.dumps(dict(version=version, arch=arch))):
                with self.assertRaisesRegex(RuntimeError, 'Node.js 22'):
                    install.check_environment()

    def test_broken_venv_preserved_and_rebuilt(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(install, 'ROOT', Path(tmp)), patch.object(install, 'run') as run:
            folder = Path(tmp) / '.venv'
            folder.mkdir()
            (folder / 'marker').write_text('preserve', encoding="utf-8")
            install.ensure_venv()
            backups = list(Path(tmp).glob('.venv.backup-*'))
            self.assertEqual(len(backups), 1)
            self.assertEqual((backups[0] / 'marker').read_text(encoding="utf-8"), 'preserve')
            self.assertEqual(run.call_args.args[0][-2:], ['venv', folder])

    def test_healthy_venv_reused(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(install, 'ROOT', Path(tmp)), patch.object(install, 'run') as run:
            python = install.venv_python(Path(tmp))
            python.parent.mkdir(parents=True)
            python.touch()
            info = [[3,12], install.platform.machine(), str(Path(tmp)/'.venv'), '/base']
            with patch.object(install.subprocess, 'check_output', return_value=json.dumps(info)):
                self.assertEqual(install.ensure_venv(), python)
            run.assert_not_called()

    def test_symlink_environment_not_modified(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(install, 'ROOT', Path(tmp)), patch.object(install, 'run') as run:
            try:
                (Path(tmp)/'.venv').symlink_to(Path(tmp)/'other')
            except OSError:
                self.skipTest('Windows symlink privilege unavailable')
            with self.assertRaisesRegex(RuntimeError, '符号链接'):
                install.ensure_venv()
            run.assert_not_called()

    def test_foreign_service_never_started_or_stopped(self):
        with patch.object(install, 'health', return_value={'ok':True,'project':'/other','engines':['qianwen']}), patch.object(install.subprocess, 'Popen') as popen:
            with self.assertRaisesRegex(RuntimeError, '不是本目录'):
                install.start_service(Path('/python'), 8767)
            popen.assert_not_called()

    def test_same_service_reused(self):
        with patch.object(install, 'health', return_value={'ok':True,'project':str(install.ROOT),'engines':['qianwen']}), patch.object(install.subprocess, 'Popen') as popen:
            install.start_service(Path('/python'), 8767)
            popen.assert_not_called()

    def test_health_requires_cloud_only(self):
        for data in ([], {'ok':False,'project':str(install.ROOT),'engines':['qianwen']}, {'ok':True,'project':str(install.ROOT),'engines':['local']}):
            with self.assertRaises(RuntimeError):
                install.validate_health(data)

    def test_failed_dependency_stops_before_start(self):
        with patch.object(install, 'check_environment'), patch.object(install, 'ensure_venv', return_value=Path('/python')), patch.object(install, 'run', side_effect=subprocess.CalledProcessError(1, 'pip')), patch.object(install, 'start_service') as start:
            with self.assertRaises(subprocess.CalledProcessError):
                install.main([])
            start.assert_not_called()

    def test_no_start_runs_all_acceptance_steps(self):
        with patch.object(install, 'check_environment'), patch.object(install, 'ensure_venv', return_value=Path('/python')), patch.object(install, 'run') as run, patch.object(install, 'start_service') as start:
            install.main(['--no-start'])
            commands = [list(map(str,c.args[0])) for c in run.call_args_list]
            self.assertTrue(any(c[1:]==['-m','pip','check'] for c in commands))
            self.assertTrue(any(c[1:]==['-m','playwright','install','chromium'] for c in commands))
            self.assertTrue(any('unittest' in c and all(t in c for t in install.TESTS) for c in commands))
            start.assert_not_called()

if __name__ == '__main__':
    unittest.main()
```

### FILE: test_qianwen.py
```text
import tempfile
import unittest
from pathlib import Path
from docx import Document
from qianwen_browser import read_export

class QianwenExportTests(unittest.TestCase):
    def test_unconfirmed_upload_suggests_login_and_preserves_cause(self):
        from qianwen_browser import upload_failure_message
        for state in ('cloud_connecting','cloud_uploading','cloud_confirming_upload'):
            message=upload_failure_message(state,'上传按钮等待超时')
            self.assertIn('上传按钮等待超时',message)
            self.assertIn('可能千问未登录',message)
            self.assertIn('登录或打开千问',message)

    def test_explicit_other_failures_do_not_suggest_login(self):
        from qianwen_browser import upload_failure_message
        for message in ('千问账号云端存储已满','超过500MB限制','千问需要登录'):
            self.assertEqual(upload_failure_message('cloud_uploading',message),message)
        for state in ('downloading','cloud_preparing','cloud_transcribing','generating_document'):
            self.assertEqual(upload_failure_message(state,'失败'),'失败')

    def export(self, lines):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup)
        path=Path(temp.name)/'export.docx';doc=Document()
        for line in lines:doc.add_paragraph(line)
        doc.save(path);return path
    def test_preserves_all_paragraphs_and_speakers(self):
        p=self.export(['标题','2026年10月07日','发言人1   00:00','第一段。','继续讲话。','发言人2   00:12','第二段。'])
        result=read_export(p,20)
        self.assertEqual(result['segments'],[{'start':0,'end':12,'speaker':'发言人1','text':'第一段。\n继续讲话。'},{'start':12,'end':20,'speaker':'发言人2','text':'第二段。'}])
    def test_rejects_missing_timestamps(self):
        with self.assertRaises(ValueError):read_export(self.export(['只有正文']),20)
    def test_rejects_wrong_duration(self):
        with self.assertRaises(ValueError):read_export(self.export(['发言人1   01:00','正文']),20)
    def test_rejects_empty_segment(self):
        with self.assertRaises(ValueError):read_export(self.export(['发言人1   00:00']),20)

class RecoveryTests(unittest.TestCase):
    def test_download_certificate_bundle_loads_trusted_roots(self):
        import certifi,ssl
        context=ssl.create_default_context(cafile=certifi.where())
        self.assertGreater(context.cert_store_stats()['x509_ca'],0)
        self.assertEqual(context.verify_mode,ssl.CERT_REQUIRED)

    def test_timeout_reuses_saved_cloud_document(self):
        from unittest.mock import patch
        from playwright.sync_api import TimeoutError
        import qianwen_browser as browser
        meta={};calls=[]
        def export(audio,job,record,save):
            calls.append(record.get('qianwen_url'))
            if len(calls)==1:
                record.update(qianwen_submitted=True,qianwen_url='https://www.qianwen.com/efficiency/doc/transcripts/test')
                raise TimeoutError('loading')
            return {'model':'qianwen-web'}
        with patch.object(browser,'export_audio',side_effect=export),patch.object(browser.time,'sleep'):
            result=browser.export_with_retry(None,Path('/tmp/test'),meta,lambda *args:None)
        self.assertEqual(result['model'],'qianwen-web')
        self.assertEqual(calls,[None,meta['qianwen_url']])

    def test_login_error_is_not_retried(self):
        from unittest.mock import patch
        import qianwen_browser as browser
        with patch.object(browser,'export_audio',side_effect=browser.LoginRequired('login')) as run:
            with self.assertRaises(browser.LoginRequired):browser.export_with_retry(None,Path('/tmp/test'),{},lambda *args:None)
        self.assertEqual(run.call_count,1)

    def test_timeout_retry_is_bounded(self):
        from unittest.mock import patch
        from playwright.sync_api import TimeoutError
        import qianwen_browser as browser
        with patch.object(browser,'export_audio',side_effect=TimeoutError('loading')) as run,patch.object(browser.time,'sleep'):
            with self.assertRaises(TimeoutError):browser.export_with_retry(None,Path('/tmp/test'),{},lambda *args:None)
        self.assertEqual(run.call_count,3)

    def test_export_options_wait_before_selection(self):
        from unittest.mock import MagicMock,patch
        import qianwen_browser as browser
        page=MagicMock();panel=page.get_by_role.return_value.filter.return_value.first
        checks=panel.get_by_role.return_value
        with patch('playwright.sync_api.expect') as expect:
            browser.export_panel(page,Path('/tmp/test'))
            panel.wait_for.assert_called_once_with(state='visible',timeout=30000)
            expect.assert_called_once_with(checks)
            expect.return_value.to_have_count.assert_called_once_with(5,timeout=30000)
        checks.count.assert_not_called()

class UploadConfirmationTests(unittest.TestCase):
    def page(self):
        from unittest.mock import MagicMock
        page=MagicMock()
        page.get_by_role.return_value.filter.return_value.all.return_value=[]
        page.get_by_role.return_value.all.return_value=[]
        page.locator.return_value.inner_text.return_value='最近记录'
        return page

    def test_submission_requires_visible_record(self):
        import qianwen_browser as browser
        page=self.page();meta={'qianwen_submission_attempted':True}
        with tempfile.TemporaryDirectory() as tmp:
            browser.confirm_submission(page,'test-task',Path(tmp),meta,lambda *args:None)
        page.get_by_text.return_value.filter.return_value.first.wait_for.assert_called_once_with(timeout=1000)
        self.assertTrue(meta['qianwen_upload_confirmed'])
        self.assertEqual(meta['state'],'cloud_transcribing')

    def test_absent_record_does_not_claim_submission_success(self):
        from unittest.mock import patch
        from playwright.sync_api import TimeoutError
        import qianwen_browser as browser
        page=self.page();page.get_by_text.return_value.filter.return_value.first.wait_for.side_effect=TimeoutError('absent')
        meta={'qianwen_submission_attempted':True}
        with tempfile.TemporaryDirectory() as tmp,patch.object(browser.time,'monotonic',side_effect=[0,0,130]):
            with self.assertRaisesRegex(RuntimeError,'未出现本次上传记录'):
                browser.confirm_submission(page,'test-task',Path(tmp),meta,lambda *args:None)
        self.assertFalse(meta.get('qianwen_upload_confirmed',False))
        self.assertEqual(meta['state'],'cloud_confirming_upload')
        page.locator.assert_called()

    def test_cloud_storage_full_stops_without_claiming_upload(self):
        from playwright.sync_api import TimeoutError
        import qianwen_browser as browser
        page=self.page()
        page.get_by_text.return_value.filter.return_value.first.wait_for.side_effect=TimeoutError('absent')
        page.locator.return_value.inner_text.return_value='任务添加成功，请在「我的记录」查看进展\n存储已满\n请删除不用的记录后重试'
        meta={'qianwen_submission_attempted':True}
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(RuntimeError,'云端存储已满'):
                browser.confirm_submission(page,'test-task',Path(tmp),meta,lambda *args:None)
        self.assertFalse(meta['qianwen_upload_confirmed'])
        self.assertFalse(meta['qianwen_submission_attempted'])
        page.get_by_text.return_value.filter.return_value.first.wait_for.assert_called_once()

class CloudErrorTests(unittest.TestCase):
    def test_visible_cloud_error_is_preserved(self):
        from unittest.mock import MagicMock
        from qianwen_browser import require_cloud_available
        page=MagicMock();alert=MagicMock()
        alert.is_visible.return_value=True;alert.inner_text.return_value='上传失败，请稍后重试'
        page.get_by_role.return_value.all.return_value=[alert]
        with self.assertRaisesRegex(RuntimeError,'上传失败，请稍后重试'):
            require_cloud_available(page)

    def test_success_or_hidden_alert_does_not_fail_task(self):
        from unittest.mock import MagicMock
        from qianwen_browser import require_cloud_available
        page=MagicMock();success=MagicMock();hidden=MagicMock()
        success.is_visible.return_value=True;success.inner_text.return_value='任务添加成功'
        hidden.is_visible.return_value=False;hidden.inner_text.return_value='上传失败'
        page.get_by_role.return_value.all.return_value=[success,hidden]
        require_cloud_available(page)

class CloudDeleteSafetyTests(unittest.TestCase):
    def test_rejects_record_title_without_task_identifier(self):
        from unittest.mock import MagicMock
        import qianwen_browser as browser
        page=MagicMock()
        with self.assertRaisesRegex(RuntimeError,'归属'):
            browser.delete_cloud_record(page,Path('/tmp/123456abcdef'),{'qianwen_submitted':True,'qianwen_upload_title':'同名视频'},lambda *args:None)
        page.get_by_role.assert_not_called()

    def test_recent_records_counter_does_not_block_deletion(self):
        from unittest.mock import MagicMock,patch
        import qianwen_browser as browser
        page=UploadConfirmationTests().page();meta={'title':'测试','qianwen_submitted':True}
        # The actual header is “最近记录 + 4”; exact matching must not be used.
        def text_locator(text,exact=False):
            if text=='最近记录' and exact:raise AssertionError('header includes counter')
            return MagicMock()
        page.get_by_text.side_effect=text_locator
        with patch('playwright.sync_api.expect'):
            browser.delete_cloud_record(page,Path('/tmp/123456abcdef'),meta,lambda *args:None)
        self.assertTrue(meta['qianwen_cloud_deleted'])
        page.get_by_text.assert_any_call('最近记录',exact=False)

    def test_missing_cloud_record_allows_local_cleanup_without_claiming_deleted(self):
        from unittest.mock import patch
        import qianwen_browser as browser
        page=UploadConfirmationTests().page();meta={'title':'测试','qianwen_submitted':True}
        page.locator.return_value.filter.return_value.count.return_value=0
        with patch('playwright.sync_api.expect') as expect:
            expect.return_value.to_have_count.side_effect=AssertionError('record absent')
            browser.delete_cloud_record(page,Path('/tmp/123456abcdef'),meta,lambda *args:None)
        self.assertEqual(meta['qianwen_delete_result'],'not_found')
        self.assertTrue(meta['qianwen_delete_resolved'])
        self.assertFalse(meta.get('qianwen_cloud_deleted',False))
        page.locator.return_value.filter.return_value.locator.assert_not_called()

    def test_ambiguous_record_never_clicks_delete(self):
        from unittest.mock import MagicMock,patch
        import qianwen_browser as browser
        page=UploadConfirmationTests().page();meta={'title':'测试','qianwen_submitted':True}
        with patch('playwright.sync_api.expect') as expect:
            expect.return_value.to_have_count.side_effect=AssertionError('two records')
            with self.assertRaisesRegex(RuntimeError,'唯一定位'):
                browser.delete_cloud_record(page,Path('/tmp/123456abcdef'),meta,lambda *args:None)
        page.locator.return_value.filter.return_value.locator.assert_not_called()
        self.assertFalse(meta.get('qianwen_cloud_deleted',False))

if __name__=='__main__':unittest.main()

class CloudTaskFailureTests(unittest.TestCase):
    def test_exact_failed_task_is_recorded(self):
        from unittest.mock import Mock
        from pathlib import Path
        from qianwen_browser import require_task_not_failed
        page=Mock();page.url='https://www.qianwen.com/efficiency';row=page.locator.return_value.filter.return_value
        row.count.return_value=1;row.get_by_text.return_value.is_visible.return_value=True
        meta={};save=Mock()
        with self.assertRaises(RuntimeError):require_task_not_failed(page,'7 - title',Path('/tmp/job'),meta,save)
        self.assertTrue(meta['qianwen_task_failed']);self.assertEqual(meta['state'],'failed')
        page.get_by_text.assert_called_with('7 - title',exact=True)

    def test_other_failed_records_do_not_fail_current_task(self):
        from unittest.mock import Mock
        from pathlib import Path
        from qianwen_browser import require_task_not_failed
        page=Mock();page.url='https://www.qianwen.com/efficiency';row=page.locator.return_value.filter.return_value
        row.count.return_value=0;meta={}
        require_task_not_failed(page,'7 - title',Path('/tmp/job'),meta,Mock())
        self.assertNotIn('qianwen_task_failed',meta)
```

### FILE: test_reader.py
```text
import argparse
import hashlib
import json
import tempfile
import unittest
import wave
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch
from docx import Document
import reader


def reader_audio_duration(wav):
    with wave.open(str(wav)) as audio:
        return audio.getnframes() / audio.getframerate()


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.work = root / 'work'
        self.output = root / 'Downloads'
        (self.work / 'jobs').mkdir(parents=True)
        for name, value in [('WORK', self.work), ('OUTPUT', self.output)]:
            p = patch.object(reader, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(self.temp.cleanup)
        self.trash = Path(self.temp.name) / 'trash'; self.trash.mkdir()
        p = patch('send2trash.send2trash', side_effect=lambda name: Path(name).rename(self.trash / Path(name).name))
        self.trash_mock = p.start(); self.addCleanup(p.stop)

    def fixture(self, seconds=1):
        url = 'https://example.com/video'
        job = self.work / 'jobs' / hashlib.sha256(url.encode()).hexdigest()[:12]
        job.mkdir(exist_ok=True)
        audio = job / 'transcription-audio.wav'
        with wave.open(str(audio), 'wb') as a:
            a.setnchannels(1); a.setsampwidth(2); a.setframerate(16000)
            a.writeframes(b'\0' * (seconds * 16000 * 2))
        meta = {'url': url, 'title': '测试标题', 'name': '测试标题', 'media': str(audio),
                'audio': str(audio), 'duration': seconds, 'state': 'downloaded'}
        reader.save_json(job / 'job.json', meta)
        return job, meta, audio

    def test_automatic_word_generation_and_cleanup(self):
        job, meta, audio = self.fixture()
        raw={'model':'qianwen-web','segments':[{'start':0,'end':1,'speaker':'发言人 1','text':'完整识别文字 80%。'}]}
        with patch('qianwen_browser.export_audio',return_value=raw), patch.object(reader,'ffmpeg',return_value='/unused'):
            reader.prepare(argparse.Namespace(url=meta['url'],cookies_browser=None,engine='qianwen'))
        saved = json.loads((job / 'job.json').read_text(encoding="utf-8"))
        self.assertEqual(saved['state'], 'completed')
        doc = Document(saved['document'])
        texts = [p.text for p in doc.paragraphs]
        self.assertEqual(texts[0], meta['url'])
        self.assertIn(reader.NOTICE, texts)
        self.assertIn('完整识别文字 80%。', texts)
        warning = next(p for p in doc.paragraphs if p.text == reader.NOTICE)
        self.assertTrue(warning.runs[0].bold)
        self.assertIsNotNone(warning.runs[0].font.highlight_color)
        self.assertNotIn('ChatGPT 总结', texts)
        self.assertEqual(Path(saved['document']).name, '1 - 测试标题.docx')
        self.assertFalse(audio.exists())
        self.assertTrue((self.trash / audio.name).exists())
        self.assertEqual(Path(saved['document']).parent, self.output)
        self.assertIn('[00:00:00–00:00:01] 发言人 1', texts)
        self.assertFalse(list(job.glob('checkpoints-*')))
        self.assertFalse((job / 'ChatGPT校对任务.txt').exists())
        self.assertTrue(saved['temporary_files_removed'])

    def test_local_upload_pipeline_preserves_user_original(self):
        import io, app, shutil
        original=Path(self.temp.name)/'我的录音.wav'
        with wave.open(str(original),'wb') as a:
            a.setnchannels(1);a.setsampwidth(2);a.setframerate(16000);a.writeframes(b'\0'*32000)
        with patch.object(app,'WORK',self.work),patch.object(app,'enqueue',side_effect=lambda url: __import__('hashlib').sha256(url.encode()).hexdigest()[:12]):
            ident=app.receive_upload(io.BytesIO(original.read_bytes()),original.stat().st_size,original.name)
        job=self.work/'jobs'/ident;meta=json.loads((job/'job.json').read_text(encoding="utf-8"))
        raw={'model':'qianwen-web','segments':[{'start':0,'end':1,'speaker':'发言人 1','text':'本地文件全部原文'}]}
        with patch('qianwen_browser.export_audio',return_value=raw),patch.object(reader,'ffmpeg',return_value='/unused'),patch.object(reader,'extract_audio',side_effect=lambda ff,src,dst:shutil.copy2(src,dst)):
            reader.prepare(argparse.Namespace(url=meta['url'],cookies_browser=None,engine='qianwen'))
        saved=json.loads((job/'job.json').read_text(encoding="utf-8"));texts=[p.text for p in Document(saved['document']).paragraphs]
        self.assertEqual(saved['state'],'completed')
        self.assertEqual(texts[0],'本地上传文件：我的录音.wav')
        self.assertEqual(Path(saved['document']).name,'1 - 我的录音.docx')
        self.assertIn('[00:00:00–00:00:01] 发言人 1',texts)
        self.assertTrue(original.exists());self.assertFalse(Path(meta['media']).exists())

    def test_speaker_changes_keep_separate_timestamps(self):
        job, meta, audio = self.fixture(4)
        raw = {'segments': [
            {'start': 0, 'end': 2, 'speaker': '发言人 1', 'text': '第一人发言'},
            {'start': 2, 'end': 4, 'speaker': '发言人 2', 'text': '第二人发言'}]}
        reader.save_json(job / 'raw-transcript.json', raw)
        path = reader.build_document(job, raw)
        texts = [p.text for p in Document(path).paragraphs]
        self.assertIn('[00:00:00–00:00:02] 发言人 1', texts)
        self.assertIn('[00:00:02–00:00:04] 发言人 2', texts)
        self.assertIn('第一人发言', texts)
        self.assertIn('第二人发言', texts)

    def test_empty_result_preserves_media(self):
        job, meta, audio = self.fixture()
        with self.assertRaises(ValueError):
            reader.build_document(job, {'segments': []})
        self.assertTrue(audio.exists())

    def test_modified_word_blocks_cleanup(self):
        job, meta, audio = self.fixture()
        raw = {'segments': [{'start': 0, 'end': 1, 'text': '原文'}]}
        reader.save_json(job / 'raw-transcript.json', raw)
        path = reader.build_document(job, raw)
        audio.write_bytes(b'retained')
        path.write_bytes(path.read_bytes() + b'changed')
        meta = json.loads((job / 'job.json').read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            reader.clear_intermediate(job, meta)
        self.assertTrue(audio.exists())


if __name__ == '__main__':
    unittest.main()

class AudioExtractionTests(unittest.TestCase):
    def test_real_silent_video_gives_readable_error_and_preserves_source(self):
        import subprocess,imageio_ffmpeg
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp);source=folder/'silent.mp4';target=folder/'temporary.wav'
            executable=imageio_ffmpeg.get_ffmpeg_exe()
            subprocess.run([executable,'-v','error','-f','lavfi','-i','color=size=16x16:rate=1','-t','1','-an',str(source)],check=True)
            with self.assertRaisesRegex(ValueError,'没有音轨'):
                reader.extract_audio(executable,source,target)
            self.assertTrue(source.exists());self.assertFalse(target.exists())

    def test_real_audio_extracts_readable_wave(self):
        import subprocess,imageio_ffmpeg
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp);source=folder/'sound.wav';target=folder/'temporary.wav'
            executable=imageio_ffmpeg.get_ffmpeg_exe()
            subprocess.run([executable,'-v','error','-f','lavfi','-i','sine=frequency=440:duration=1',str(source)],check=True)
            reader.extract_audio(executable,source,target)
            with wave.open(str(target)) as audio:
                self.assertEqual(audio.getframerate(),16000)
                self.assertEqual(audio.getnchannels(),1)
                self.assertGreater(audio.getnframes(),0)

class DownloadLinkTests(unittest.TestCase):
    def test_douyin_selected_video_is_normalized(self):
        source='https://www.douyin.com/jingxuan?modal_id=7689068026368380196'
        self.assertEqual(reader.download_url(source),'https://www.douyin.com/video/7689068026368380196')
    def test_other_site_modal_parameter_is_untouched(self):
        source='https://example.com/jingxuan?modal_id=123'
        self.assertEqual(reader.download_url(source),source)
    def test_invalid_douyin_id_is_untouched(self):
        source='https://www.douyin.com/jingxuan?modal_id=invalid'
        self.assertEqual(reader.download_url(source),source)

class CloudCleanupTests(PipelineTests):
    def exported(self):
        job,meta,audio=self.fixture()
        meta['qianwen_url']='https://www.qianwen.com/test'
        reader.save_json(job/'job.json',meta)
        raw={'segments':[{'start':0,'end':1,'speaker':'发言人 1','text':'完整文字'}]}
        reader.save_json(job/'raw-transcript.json',raw)
        return job,meta,raw

    def test_delete_only_after_word_is_saved_and_validated(self):
        job,meta,raw=self.exported()
        def deleted(folder):
            saved=json.loads((folder/'job.json').read_text())
            self.assertTrue(Path(saved['document']).is_file())
            self.assertTrue((folder/'validation.json').is_file())
            saved.update(qianwen_cloud_deleted=True,qianwen_delete_resolved=True)
            reader.save_json(folder/'job.json',saved)
        with patch('qianwen_browser.delete_cloud',side_effect=deleted) as delete:
            path=reader.build_document(job,raw)
        delete.assert_called_once_with(job.resolve())
        saved=json.loads((job/'job.json').read_text())
        self.assertEqual(saved['cloud_cleanup_state'],'completed');self.assertTrue(path.exists())

    def test_cloud_failure_keeps_completed_word(self):
        job,meta,raw=self.exported()
        with patch('qianwen_browser.delete_cloud',side_effect=RuntimeError('登录失效')):
            path=reader.build_document(job,raw)
        saved=json.loads((job/'job.json').read_text())
        self.assertEqual(saved['state'],'completed');self.assertEqual(saved['cloud_cleanup_state'],'failed');self.assertTrue(path.exists())

    def test_invalid_word_never_deletes_cloud(self):
        job,meta,raw=self.exported()
        with patch.object(reader,'verify_document',side_effect=ValueError('损坏')),patch('qianwen_browser.delete_cloud') as delete:
            with self.assertRaises(ValueError):reader.build_document(job,raw)
        delete.assert_not_called()

class SavedWordRecoveryTests(CloudCleanupTests):
    def test_cleanup_retry_does_not_regenerate_word(self):
        job,meta,raw=self.exported()
        with patch('qianwen_browser.delete_cloud',side_effect=RuntimeError('busy')):
            path=reader.build_document(job,raw)
        before=path.read_bytes();saved=json.loads((job/'job.json').read_text())
        def deleted(folder):
            m=json.loads((folder/'job.json').read_text());m.update(qianwen_delete_resolved=True,qianwen_cloud_deleted=True);reader.save_json(folder/'job.json',m)
        with patch('qianwen_browser.delete_cloud',side_effect=deleted),patch.object(reader,'build_document') as build:
            reader.recover_saved_document(job,saved)
            build.assert_not_called()
        self.assertEqual(path.read_bytes(),before)
        self.assertEqual(json.loads((job/'job.json').read_text())['cloud_cleanup_state'],'completed')
```

### FILE: test_runtime_compat.py
```text
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
import install
import reader
import runtime_compat


class CompatibilityTests(unittest.TestCase):
    def test_venv_layout(self):
        with patch.object(runtime_compat, 'IS_WINDOWS', True):
            self.assertTrue(runtime_compat.venv_python('/tmp').parts[-2:] == ('Scripts','python.exe'))
        with patch.object(runtime_compat, 'IS_WINDOWS', False):
            self.assertTrue(runtime_compat.venv_python('/tmp').parts[-2:] == ('bin','python'))

    def test_lock_excludes_another_process(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'lock'
            with path.open('a') as handle:
                runtime_compat.file_lock.flock(handle, runtime_compat.file_lock.LOCK_EX | runtime_compat.file_lock.LOCK_NB)
                code = "from runtime_compat import file_lock as f; import sys\nh=open(sys.argv[1],'a')\ntry: f.flock(h,f.LOCK_EX|f.LOCK_NB)\nexcept BlockingIOError: sys.exit(0)\nsys.exit(1)"
                result=subprocess.run([sys.executable,'-c',code,str(path)],capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stderr)

    def test_windows_environment(self):
        with patch.object(install.platform,'system',return_value='Windows'), patch.object(install.platform,'machine',return_value='AMD64'), patch.object(install.sys,'version_info',(3,12)), patch.object(install.sys,'getwindowsversion',create=True,return_value=MagicMock(build=22631,product_type=1)), patch.object(install.shutil,'which',return_value='node.exe'), patch.object(install.subprocess,'check_output',return_value=json.dumps({'version':'24.0.0','arch':'x64'})):
            install.check_environment()

    def test_windows_service_redirector_identity(self):
        fake = MagicMock()
        process = fake.Process.return_value
        process.parents.return_value = [MagicMock(pid=123)]
        process.cmdline.return_value = ['python.exe', str(install.ROOT/'app.py')]
        process.cwd.return_value = str(install.ROOT)
        with patch.object(install.platform,'system',return_value='Windows'), patch.dict(sys.modules, {'psutil':fake}):
            self.assertTrue(install.started_service_matches(456,123))
            process.cmdline.return_value = ['python.exe', str(install.ROOT/'other.py')]
            self.assertFalse(install.started_service_matches(456,123))
            process.cmdline.return_value = ['python.exe', str(install.ROOT/'app.py')]
            process.parents.return_value = [MagicMock(pid=999)]
            self.assertFalse(install.started_service_matches(456,123))

    def test_windows_10_rejected_before_dependency_install(self):
        with patch.object(install.platform,'system',return_value='Windows'), patch.object(install.platform,'machine',return_value='AMD64'), patch.object(install.sys,'getwindowsversion',create=True,return_value=MagicMock(build=19045,product_type=1)), patch.object(install,'run') as run:
            with self.assertRaisesRegex(RuntimeError,'Windows 11'):
                install.check_environment()
            run.assert_not_called()

    def test_windows_arm_rejected(self):
        with patch.object(install.platform,'system',return_value='Windows'), patch.object(install.platform,'machine',return_value='ARM64'):
            with self.assertRaises(RuntimeError):install.check_environment()

    def test_reserved_filename(self):
        for name in ['CON','nul.txt','COM1','LPT9.docx']:
            self.assertTrue(reader.filename(name).startswith('_'))
        self.assertEqual(reader.filename('普通标题'),'普通标题')

    def test_windows_ffmpeg_uses_copy_not_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); source=root/'original.exe';source.write_bytes(b'ffmpeg')
            with patch.object(reader,'WORK',root), patch.object(reader,'IS_WINDOWS',True), patch('imageio_ffmpeg.get_ffmpeg_exe',return_value=str(source)):
                target=Path(reader.ffmpeg())
                self.assertEqual(target.name,'ffmpeg.exe')
                self.assertFalse(target.is_symlink())
                self.assertEqual(target.read_bytes(),b'ffmpeg')

if __name__ == '__main__':unittest.main()
```

### FILE: test_runtime_status.py
```text
import unittest,tempfile,json
from pathlib import Path
from unittest.mock import patch
class StatusTests(unittest.TestCase):
 def test_readonly_status_does_not_mutate_job(self):
  from runtime_status import snapshot
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);job=root/'work/jobs/123456abcdef';job.mkdir(parents=True)
   record=job/'job.json';record.write_text('{"state":"failed"}');before=record.read_bytes()
   with patch('browser_service.endpoint',return_value='ws://localhost/test'):
    data=snapshot(root,[{'id':job.name,'state':'failed','title':'任务','error':'失败'}],{'status':'unknown'})
   self.assertEqual(record.read_bytes(),before);self.assertEqual(data['tasks'][0]['error'],'失败');self.assertIn('已连接',data['browser']);self.assertEqual(data['pages'],[])
```

### FILE: test_summary.py
```text
"""Quick summary API, saving, and the not-configured message. No real network or secrets."""
import json
import os
import tempfile
import threading
import unittest
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from docx import Document
import app
import summary_api


CLEAN_ENV = {'SUMMARY_API_URL': '', 'SUMMARY_API_KEY': '', 'SUMMARY_API_MODEL': '', 'SUMMARY_API_CONFIG': ''}


def write_docx(path, paragraphs):
    document = Document()
    for text in paragraphs:
        document.add_paragraph(text)
    document.save(path)


class PromptAndConfigTests(unittest.TestCase):
    def test_prompt_requires_complete_outline_markdown(self):
        text = summary_api.load_prompt()
        self.assertIn('信息完整', text)
        self.assertIn('不遗漏', text)
        self.assertIn('提纲', text)
        self.assertIn('Markdown', text)

    def test_example_config_has_no_secret_and_is_not_active(self):
        example = json.loads((summary_api.ROOT / 'summary-api.example.json').read_text(encoding='utf-8'))
        self.assertEqual(example['url'], '')
        self.assertEqual(example['api_key'], '')
        source = (summary_api.ROOT / 'summary_api.py').read_text(encoding='utf-8')
        self.assertNotIn('sk-', source)
        self.assertNotRegex(source, r'api_key\s*=\s*[\'\"][^\'\"]+[\'\"]')
        gitignore = (summary_api.ROOT / '.gitignore').read_text(encoding='utf-8')
        self.assertIn('summary-api.local.json', gitignore)

    def test_missing_config_raises_clear_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / 'missing.json'
            with patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(missing)}, clear=False):
                with self.assertRaises(summary_api.SummaryNotConfigured) as caught:
                    summary_api.summarize_document(Path(tmp) / 'unused.docx')
        self.assertEqual(str(caught.exception), '还没有配置 API')

    def test_environment_overrides_local_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'summary-api.local.json'
            path.write_text(json.dumps({'url': 'https://file.example/v1', 'api_key': 'file-key', 'model': 'file-model'}), encoding='utf-8')
            with patch.dict(os.environ, {'SUMMARY_API_URL': 'https://env.example/v1', 'SUMMARY_API_KEY': '', 'SUMMARY_API_MODEL': ''}, clear=False):
                config = summary_api.load_config(path=path)
            self.assertEqual(config['url'], 'https://env.example/v1')
            self.assertEqual(config['api_key'], 'file-key')
            self.assertEqual(config['model'], 'file-model')


class SummaryRequestTests(unittest.TestCase):
    def test_posts_prompt_and_document_and_hides_key_on_failure(self):
        secret = 'secret-key-do-not-leak'
        seen = {}

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers.get('Content-Length', '0'))
                seen['auth'] = self.headers.get('Authorization')
                seen['body'] = json.loads(self.rfile.read(length).decode())
                if self.path == '/fail':
                    payload = secret.encode()
                    self.send_response(500)
                else:
                    payload = json.dumps({'choices': [{'message': {'content': '```markdown\n## 提纲\n\n1. 保留要点\n```'}}]}).encode()
                    self.send_response(200)
                self.send_header('Content-Length', str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def log_message(self, format, *args):
                return

        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                doc = Path(tmp) / '12 - 示例文稿.docx'
                write_docx(doc, ['https://example.com/video', '示例标题', '发言里提到数字 42 和结论。'])
                url = f'http://127.0.0.1:{server.server_port}/ok'
                config = {'url': url, 'api_key': secret, 'model': 'demo-model'}
                markdown = summary_api.request_summary(config, summary_api.load_prompt(), summary_api.document_plaintext(doc), doc.name)
                self.assertEqual(markdown, '## 提纲\n\n1. 保留要点')
                self.assertEqual(seen['auth'], 'Bearer ' + secret)
                self.assertIn('信息完整', seen['body']['messages'][0]['content'])
                self.assertIn('Markdown', seen['body']['messages'][0]['content'])
                self.assertIn('发言里提到数字 42', seen['body']['messages'][1]['content'])
                self.assertEqual(seen['body']['model'], 'demo-model')
                self.assertNotIn(secret, json.dumps(seen['body']))
                config['url'] = f'http://127.0.0.1:{server.server_port}/fail'
                with self.assertRaises(summary_api.SummaryError) as caught:
                    summary_api.request_summary(config, '提示词', '正文', doc.name)
                self.assertNotIn(secret, str(caught.exception))
                self.assertIn('HTTP 500', str(caught.exception))
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class MarkdownRenderTests(unittest.TestCase):
    def test_renders_headings_and_lists_without_raw_html(self):
        html = summary_api.markdown_to_html('## 提纲\n\n1. 第一点 **重点**\n2. 第二点\n\n- 补充\n\n<script>alert(1)</script>')
        self.assertIn('<h2>提纲</h2>', html)
        self.assertIn('<ol><li>第一点 <strong>重点</strong></li><li>第二点</li></ol>', html)
        self.assertIn('<ul><li>补充</li></ul>', html)
        self.assertIn('&lt;script&gt;', html)
        self.assertNotIn('<script>', html)


class SummaryEndpointTests(unittest.TestCase):
    def fixture(self, root, state='completed', with_document=True):
        job = root / 'work/jobs/123456abcdef'
        job.mkdir(parents=True)
        output = root / 'downloads'
        output.mkdir()
        path = output / '12 - 示例文稿.docx'
        if with_document:
            write_docx(path, ['https://example.com/video', '示例标题', app.NOTICE, '需要被总结的正文。'])
        (job / 'job.json').write_text(json.dumps({'state': state, 'document': str(path), 'url': 'https://example.com/video', 'created_at': 1}), encoding='utf-8')
        return job, output, path

    def test_unconfigured_click_returns_message_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            missing = root / 'missing.json'
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(missing)}, clear=False):
                with self.assertRaises(summary_api.SummaryNotConfigured):
                    app.summarize_job(job.name)
            self.assertFalse((output / '12 - 示例文稿.md').exists())
            self.assertTrue(path.is_file())

    def test_saves_same_name_markdown_beside_word(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', return_value='## 示例提纲\n\n1. 正文要点') as generate:
                result = app.summarize_job(job.name)
            saved = output / '12 - 示例文稿.md'
            self.assertTrue(result['saved'])
            self.assertFalse(result['from_file'])
            generate.assert_called_once()
            self.assertEqual(result['filename'], saved.name)
            self.assertEqual(saved.read_text(encoding='utf-8'), '## 示例提纲\n\n1. 正文要点\n')
            self.assertIn('<h2>示例提纲</h2>', result['html'])
            self.assertIn('<ol><li>正文要点</li></ol>', result['html'])
            self.assertNotIn('## 示例提纲', result['html'])

    def test_existing_markdown_skips_the_api_and_keeps_the_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            saved.write_text('## 已经保存\n\n1. 不要重算\n', encoding='utf-8')
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            config = root / 'summary-api.local.json'
            config.write_text(json.dumps({'url': 'https://saved.example/v1', 'api_key': 'do-not-touch', 'model': 'demo'}), encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(config)}, clear=False), patch('summary_api.summarize_document', side_effect=AssertionError('API should not be called')):
                result = app.summarize_job(job.name)
            self.assertTrue(result['from_file'])
            self.assertTrue(result['saved'])
            self.assertEqual(result['markdown'], '## 已经保存\n\n1. 不要重算\n')
            self.assertIn('<h2>已经保存</h2>', result['html'])
            self.assertEqual(saved.read_text(encoding='utf-8'), '## 已经保存\n\n1. 不要重算\n')
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)
            self.assertEqual(config.read_text(encoding='utf-8'), json.dumps({'url': 'https://saved.example/v1', 'api_key': 'do-not-touch', 'model': 'demo'}))
            self.assertNotIn('do-not-touch', json.dumps(result))

    def test_missing_markdown_calls_the_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', return_value='## 新总结\n\n1. 要点') as generate:
                result = app.summarize_job(job.name)
            generate.assert_called_once()
            self.assertFalse(result['from_file'])
            self.assertEqual((output / '12 - 示例文稿.md').read_text(encoding='utf-8'), '## 新总结\n\n1. 要点\n')

    def test_empty_markdown_calls_the_api(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            for blank in ('', ' \n\t\n'):
                saved.write_text(blank, encoding='utf-8')
                with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', return_value='## 补上的总结\n\n1. 要点') as generate:
                    result = app.summarize_job(job.name)
                generate.assert_called_once()
                self.assertFalse(result['from_file'])
                self.assertEqual(saved.read_text(encoding='utf-8'), '## 补上的总结\n\n1. 要点\n')

    def test_forced_resummary_replaces_the_saved_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            saved.write_text('## 旧总结\n\n1. 旧要点\n', encoding='utf-8')
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            config = root / 'summary-api.local.json'
            config_text = json.dumps({'url': 'https://saved.example/v1', 'api_key': 'do-not-touch', 'model': 'demo'})
            config.write_text(config_text, encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(config)}, clear=False), patch('summary_api.summarize_document', return_value='## 新总结\n\n1. 新要点') as generate:
                reused = app.summarize_job(job.name)
                replaced = app.summarize_job(job.name, force=True)
            self.assertTrue(reused['from_file'])
            self.assertEqual(reused['markdown'], '## 旧总结\n\n1. 旧要点\n')
            generate.assert_called_once()
            self.assertFalse(replaced['from_file'])
            self.assertIn('<h2>新总结</h2>', replaced['html'])
            self.assertEqual(saved.read_text(encoding='utf-8'), '## 新总结\n\n1. 新要点\n')
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)
            self.assertEqual(config.read_text(encoding='utf-8'), config_text)
            self.assertNotIn('do-not-touch', json.dumps(replaced))

    def test_failed_forced_resummary_leaves_the_old_markdown(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            original = '## 旧总结\n\n1. 旧要点\n'
            saved.write_text(original, encoding='utf-8')
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch('summary_api.summarize_document', side_effect=summary_api.SummaryError('无法连接总结服务。请检查 API 地址和网络。')):
                with self.assertRaises(summary_api.SummaryError) as error:
                    app.summarize_job(job.name, force=True)
            self.assertTrue(error.exception.api_failed)
            self.assertEqual(saved.read_text(encoding='utf-8'), original)
            self.assertFalse(saved.with_name(saved.name + '.partial').exists())
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)

    def test_job_list_reports_a_saved_summary_without_rewriting_the_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root)
            saved = output / '12 - 示例文稿.md'
            job_before = (job / 'job.json').read_text(encoding='utf-8')
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output):
                missing = app.list_jobs()
                self.assertEqual(len(missing), 1)
                self.assertFalse(missing[0]['has_summary'])
                saved.write_text(' \n\t', encoding='utf-8')
                blank = app.list_jobs()
                self.assertFalse(blank[0]['has_summary'])
                saved.write_text('## 已经保存\n\n1. 要点\n', encoding='utf-8')
                ready = app.list_jobs()
            self.assertTrue(ready[0]['has_summary'])
            self.assertTrue(ready[0]['has_document'])
            self.assertEqual((job / 'job.json').read_text(encoding='utf-8'), job_before)
            self.assertNotIn('has_summary', job_before)

    def test_missing_word_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            job, output, path = self.fixture(root, with_document=False)
            with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output):
                with self.assertRaises(ValueError):
                    app.summarize_job(job.name)

    def test_http_not_configured_and_success(self):
        import http.client
        from http.server import ThreadingHTTPServer
        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                job, output, path = self.fixture(root)
                missing = root / 'missing.json'
                with patch.object(app, 'WORK', root / 'work'), patch.object(app, 'OUTPUT', output), patch.object(app, 'PORT', port), patch.dict(os.environ, {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(missing)}, clear=False):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', f'/summary/{job.name}', body=b'{}', headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    payload = json.loads(response.read())
                    conn.close()
                    self.assertEqual(response.status, 400)
                    self.assertEqual(payload['error'], '还没有配置 API')
                    self.assertFalse((output / '12 - 示例文稿.md').exists())
                    with patch('summary_api.summarize_document', side_effect=['## 已完成\n\n1. 要点', '## 重新总结\n\n1. 新要点']) as generate:
                        conn = http.client.HTTPConnection('127.0.0.1', port)
                        conn.request('POST', f'/summary/{job.name}', body=b'{}', headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                        response = conn.getresponse()
                        payload = json.loads(response.read())
                        conn.close()
                        self.assertEqual(response.status, 200)
                        self.assertFalse(payload['from_file'])
                        conn = http.client.HTTPConnection('127.0.0.1', port)
                        conn.request('POST', f'/summary/{job.name}', body=b'{}', headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                        reused = json.loads(conn.getresponse().read())
                        conn.close()
                        self.assertTrue(reused['from_file'])
                        self.assertEqual(generate.call_count, 1)
                        conn = http.client.HTTPConnection('127.0.0.1', port)
                        conn.request('POST', f'/summary/{job.name}', body=json.dumps({'force': True}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                        replaced = json.loads(conn.getresponse().read())
                        conn.close()
                    self.assertEqual(generate.call_count, 2)
                    self.assertFalse(replaced['from_file'])
                    self.assertEqual((output / '12 - 示例文稿.md').read_text(encoding='utf-8'), '## 重新总结\n\n1. 新要点\n')
                    self.assertTrue(payload['saved'])
                    self.assertEqual(payload['markdown'], '## 已完成\n\n1. 要点')
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class SummaryConfigFormTests(unittest.TestCase):
    def test_page_save_stores_key_locally_without_returning_it(self):
        secret = 'page-secret-do-not-return'
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'summary-api.local.json'
            env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path)}
            with patch.dict(os.environ, env, clear=False):
                saved = summary_api.save_local_config({'url': 'https://saved.example/v1', 'api_key': secret, 'model': 'demo'})
                again = summary_api.save_local_config({'url': 'https://saved.example/v1', 'api_key': '', 'model': 'demo'})
            blob = json.dumps(saved, ensure_ascii=False) + json.dumps(again, ensure_ascii=False)
            self.assertNotIn(secret, blob)
            self.assertNotIn('api_key', blob)
            self.assertTrue(saved['has_file_key'])
            self.assertTrue(saved['configured'])
            self.assertEqual(saved['file_url'], 'https://saved.example/v1')
            stored = json.loads(path.read_text(encoding='utf-8'))
            self.assertEqual(stored['api_key'], secret)
            self.assertEqual(stored['api_key'], json.loads(path.read_text(encoding='utf-8'))['api_key'])
            self.assertTrue(again['has_file_key'])
            with patch.dict(os.environ, env, clear=False):
                self.assertEqual(summary_api.load_config()['url'], 'https://saved.example/v1')
                self.assertEqual(summary_api.load_config()['api_key'], secret)

    def test_environment_override_is_explained_and_still_wins(self):
        secret = 'file-secret-not-used'
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'summary-api.local.json'
            env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path), 'SUMMARY_API_URL': 'https://env.example/v1', 'SUMMARY_API_KEY': 'env-secret'}
            with patch.dict(os.environ, env, clear=False):
                described = summary_api.save_local_config({'url': 'https://file.example/v1', 'api_key': secret, 'model': 'file-model'})
                effective = summary_api.load_config()
            self.assertEqual(effective['url'], 'https://env.example/v1')
            self.assertEqual(effective['api_key'], 'env-secret')
            self.assertEqual(described['file_url'], 'https://file.example/v1')
            self.assertEqual(described['url_from'], 'env')
            self.assertEqual(described['key_from'], 'env')
            self.assertIn('SUMMARY_API_URL', described['notice'])
            self.assertIn('SUMMARY_API_KEY', described['notice'])
            self.assertNotIn(secret, json.dumps(described))
            self.assertNotIn('env-secret', json.dumps(described))

    def test_http_config_round_trip_hides_secret(self):
        import http.client
        secret = 'http-secret-do-not-show'
        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'summary-api.local.json'
                env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path)}
                from io import BytesIO

                class Response(BytesIO):
                    def __enter__(self):
                        return self

                    def __exit__(self, *args):
                        self.close()

                payload = json.dumps({'choices': [{'message': {'content': '好'}}]}).encode()
                with patch.object(app, 'PORT', port), patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', return_value=Response(payload)):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', '/summary/config', body=json.dumps({'url': 'https://saved.example/v1', 'api_key': secret, 'model': 'demo'}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    posted = response.read().decode()
                    conn.close()
                    self.assertEqual(response.status, 200)
                    self.assertTrue(json.loads(posted)['api_ok'])
                    self.assertNotIn(secret, posted)
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('GET', '/summary/config')
                    fetched = conn.getresponse().read().decode()
                    conn.close()
                    self.assertNotIn(secret, fetched)
                    self.assertTrue(json.loads(fetched)['has_file_key'])
                    self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['api_key'], secret)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class ApiProbeTests(unittest.TestCase):
    def test_probe_is_a_one_token_request_without_the_document_or_key(self):
        from io import BytesIO
        secret = 'probe-secret-do-not-log'
        seen = {}

        class Response(BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        def capture(request, timeout=None, context=None):
            seen['body'] = json.loads(request.data.decode())
            seen['timeout'] = timeout
            seen['auth'] = request.get_header('Authorization')
            return Response(json.dumps({'choices': [{'message': {'content': '好'}}]}).encode())

        missing = Path(tempfile.mkdtemp()) / 'missing.json'
        env = {**CLEAN_ENV, 'SUMMARY_API_URL': 'https://api.example/v1', 'SUMMARY_API_KEY': secret, 'SUMMARY_API_MODEL': 'demo-model', 'SUMMARY_API_CONFIG': str(missing)}
        with patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', side_effect=capture):
            self.assertEqual(summary_api.probe_summary_api(), {'ok': True})
        self.assertEqual(seen['body']['messages'], [{'role': 'user', 'content': '请只回复：好'}])
        self.assertEqual(seen['body']['max_tokens'], 1)
        self.assertEqual(seen['body']['model'], 'demo-model')
        self.assertEqual(seen['timeout'], 30)
        self.assertNotIn(secret, json.dumps(seen['body']))
        self.assertEqual(seen['auth'], 'Bearer ' + secret)

    def test_failed_probe_keeps_the_saved_file_and_hides_the_key(self):
        import http.client
        secret = 'failed-probe-secret'
        server = ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'summary-api.local.json'
                env = {**CLEAN_ENV, 'SUMMARY_API_CONFIG': str(path)}
                with patch.object(app, 'PORT', port), patch.dict(os.environ, env, clear=False), patch('urllib.request.urlopen', side_effect=urllib.error.URLError(ConnectionRefusedError())):
                    conn = http.client.HTTPConnection('127.0.0.1', port)
                    conn.request('POST', '/summary/config', body=json.dumps({'url': 'https://saved.example/v1', 'api_key': secret, 'model': 'demo'}).encode(), headers={'Origin': f'http://127.0.0.1:{port}', 'Content-Type': 'application/json'})
                    response = conn.getresponse()
                    posted = response.read().decode()
                    conn.close()
                self.assertEqual(response.status, 400)
                body = json.loads(posted)
                self.assertFalse(body['api_ok'])
                self.assertTrue(body['api_failed'])
                self.assertIn('无法连接', body['error'])
                self.assertTrue(body['has_file_key'])
                self.assertNotIn(secret, posted)
                self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['api_key'], secret)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)


class HttpsVerificationTests(unittest.TestCase):
    def test_context_requires_verification_and_includes_certifi(self):
        import certifi
        import ssl
        context = summary_api.https_context()
        bundled = ssl.create_default_context(cafile=certifi.where())
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)
        self.assertNotEqual(context.verify_mode, ssl.CERT_NONE)
        self.assertGreaterEqual(context.cert_store_stats()['x509_ca'], bundled.cert_store_stats()['x509_ca'])
        self.assertGreater(bundled.cert_store_stats()['x509_ca'], 0)

    def test_request_uses_that_context(self):
        import ssl
        from io import BytesIO
        payload = json.dumps({'choices': [{'message': {'content': '## 提纲\n\n1. 要点'}}]}).encode()

        class Response(BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *args):
                self.close()

        with patch('urllib.request.urlopen', return_value=Response(payload)) as opened:
            text = summary_api.request_summary({'url': 'https://api.example/v1/chat/completions', 'api_key': '', 'model': ''}, '提示', '正文', '文稿.docx')
        self.assertIn('要点', text)
        context = opened.call_args.kwargs['context']
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)

    def test_certificate_failure_is_not_described_as_a_dead_network(self):
        import ssl
        failure = urllib.error.URLError(ssl.SSLError('CERTIFICATE_VERIFY_FAILED'))
        refused = urllib.error.URLError(ConnectionRefusedError())
        with patch('urllib.request.urlopen', side_effect=failure):
            with self.assertRaises(summary_api.SummaryError) as cert_error:
                summary_api.request_summary({'url': 'https://api.example/v1', 'api_key': '', 'model': ''}, '提示', '正文', '文稿.docx')
        self.assertIn('证书', str(cert_error.exception))
        self.assertNotIn('无法连接总结服务', str(cert_error.exception))
        with patch('urllib.request.urlopen', side_effect=refused):
            with self.assertRaises(summary_api.SummaryError) as network_error:
                summary_api.request_summary({'url': 'https://api.example/v1', 'api_key': '', 'model': ''}, '提示', '正文', '文稿.docx')
        self.assertIn('网络', str(network_error.exception))


if __name__ == '__main__':
    unittest.main()
```

### FILE: test_task_controls.py
```text
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from docx import Document
import task_controls
import qianwen_browser


class TaskControlTests(unittest.TestCase):
    def setup_files(self, root):
        folder=root/'work/jobs/123456abcdef';folder.mkdir(parents=True)
        output=root/'output';output.mkdir()
        path=output/'测试.docx';doc=Document();doc.add_paragraph('https://example.com/test');doc.add_paragraph('正文');doc.save(path)
        meta={'name':'测试','url':'https://example.com/test','document':str(path)}
        (folder/'job.json').write_text(json.dumps(meta), encoding="utf-8")
        (folder/'media').mkdir();(folder/'media/video.mp4').write_bytes(b'test')
        return folder,output,path

    def run_delete(self, root, output):
        trash=root/'trash';trash.mkdir()
        def move(path):shutil.move(path,trash/Path(path).name)
        with patch('send2trash.send2trash',side_effect=move),patch('task_controls.reader_pids',return_value=[]):
            task_controls.trash_task(root,root/'work',[output],'123456abcdef')
        return trash

    def test_removes_task_media_document_and_reserved_partial(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);folder,output,path=self.setup_files(root)
            partial=path.with_suffix('.partial.docx');partial.write_bytes(b'incomplete zip')
            (folder/'export-target.json').write_text(json.dumps({'url':'https://example.com/test','path':str(path)}), encoding="utf-8")
            trash=self.run_delete(root,output)
            self.assertFalse(folder.exists());self.assertFalse(path.exists());self.assertFalse(partial.exists())
            self.assertTrue((trash/'123456abcdef/media/video.mp4').exists())
            self.assertTrue((trash/'测试.docx').exists());self.assertTrue((trash/'测试.partial.docx').exists())

    def test_preserves_unrelated_document_with_same_title(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);folder,output,path=self.setup_files(root)
            meta=json.loads((folder/'job.json').read_text(encoding="utf-8"));meta.pop('document');(folder/'job.json').write_text(json.dumps(meta), encoding="utf-8")
            doc=Document();doc.add_paragraph('https://other.example/video');doc.save(path)
            self.run_delete(root,output);self.assertTrue(path.exists())

    def test_rejects_document_outside_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);folder,output,path=self.setup_files(root)
            outside=root/'private.docx';shutil.copy2(path,outside)
            meta=json.loads((folder/'job.json').read_text(encoding="utf-8"));meta['document']=str(outside);(folder/'job.json').write_text(json.dumps(meta), encoding="utf-8")
            with patch('task_controls.reader_pids',return_value=[]),patch('send2trash.send2trash'),self.assertRaises(ValueError):
                task_controls.trash_task(root,root/'work',[output],'123456abcdef')
            self.assertTrue(outside.exists());self.assertTrue(folder.exists())

    def test_invalid_identifier_cannot_escape_job_folder(self):
        with self.assertRaises(ValueError):task_controls.trash_task(Path('/tmp'),Path('/tmp'),[], '../escape')

    def test_login_prompt_becomes_explicit_login_required(self):
        from unittest.mock import MagicMock
        page=MagicMock();prompt=MagicMock();prompt.is_visible.return_value=True
        page.get_by_role.return_value.filter.return_value.all.return_value=[prompt]
        with patch('qianwen_browser.auth_state') as state,self.assertRaises(qianwen_browser.LoginRequired):
            qianwen_browser.require_login_if_visible(page)
        state.assert_called_once_with('required')

    def test_login_buttons_use_exact_names(self):
        from unittest.mock import MagicMock
        page=MagicMock()
        page.get_by_role.return_value.filter.return_value.all.return_value=[]
        page.get_by_role.return_value.all.return_value=[]
        qianwen_browser.require_login_if_visible(page)
        for name in ('登录','登录/注册','立即登录'):
            page.get_by_role.assert_any_call('button',name=name,exact=True)

if __name__=='__main__':unittest.main()
```

### FILE: test_task_numbering.py
```text
import unittest,tempfile,json,shutil
from pathlib import Path
from task_numbering import numbers,migrate_documents
class NumberTests(unittest.TestCase):
 def test_delete_leaves_gap_and_retry_keeps_number(self):
  with tempfile.TemporaryDirectory() as tmp:
   work=Path(tmp)
   for ident,t in [('first',1),('second',2)]:
    job=work/'jobs'/ident;job.mkdir(parents=True);(job/'job.json').write_text(json.dumps({'created_at':t}))
   self.assertEqual(numbers(work),{'first':1,'second':2})
   shutil.rmtree(work/'jobs/first');job=work/'jobs/third';job.mkdir();(job/'job.json').write_text('{"created_at":3}')
   self.assertEqual(numbers(work)['third'],3);self.assertEqual(numbers(work)['second'],2)
 def test_document_rename_updates_owned_paths(self):
  with tempfile.TemporaryDirectory() as tmp:
   work=Path(tmp)/'work';job=work/'jobs/one';job.mkdir(parents=True);output=Path(tmp)/'output';output.mkdir();old=output/'title.docx';old.write_bytes(b'example')
   meta={'created_at':1,'state':'completed','name':'title','url':'source','document':str(old)};(job/'job.json').write_text(json.dumps(meta))
   from unittest.mock import patch
   with patch('reader.configure_folder_sort'):migrate_documents(work,output)
   self.assertEqual((output/'1 - title.docx').read_bytes(),b'example');self.assertFalse(old.exists());self.assertEqual(json.loads((job/'job.json').read_text())['document'],str(output/'1 - title.docx'))
```

### FILE: test_youtube_verification.py
```text
import unittest
from youtube_verification import needs_verification
class VerificationTests(unittest.TestCase):
 def test_youtube_challenge(self):self.assertTrue(needs_verification("ERROR: [youtube] abc: Sign in to confirm you’re not a bot"))
 def test_other_failure_does_not_open_window(self):
  for error in ["HTTP Error 403", "千问未登录", "[youtube] Video unavailable"]:self.assertFalse(needs_verification(error))

 def test_normal_chrome_has_no_automation_connection(self):
  import tempfile
  from pathlib import Path
  from unittest.mock import patch,Mock
  from youtube_verification import verify
  with tempfile.TemporaryDirectory() as tmp:
   job=Path(tmp)/'work/jobs/task';job.mkdir(parents=True);cookies=job.parent.parent/'youtube-verification/youtube-manual-chrome/Default/Cookies';cookies.parent.mkdir(parents=True);cookies.touch()
   with patch('youtube_verification.chrome_path',return_value=Path('/chrome')),patch('youtube_verification.subprocess.Popen') as launch:
    verify('https://www.youtube.com/watch?v=test',job,{},Mock())
    args=launch.call_args.args[0]
    self.assertFalse(any('remote-debugging' in arg or 'enable-automation' in arg for arg in args))
    self.assertTrue(any('youtube-manual-chrome' in arg for arg in args))

 def test_confirmation_only_for_waiting_task(self):
  import tempfile,json
  from pathlib import Path
  from youtube_verification import confirm
  with tempfile.TemporaryDirectory() as tmp:
   job=Path(tmp);(job/'job.json').write_text(json.dumps({'state':'youtube_verifying'}));self.assertTrue(confirm(job)['ok']);self.assertTrue((job/'youtube-verification-confirmed').exists())
   (job/'job.json').write_text(json.dumps({'state':'completed'}))
   with self.assertRaises(ValueError):confirm(job)

 def test_two_tasks_reuse_one_window(self):
  import tempfile
  from pathlib import Path
  from unittest.mock import patch,Mock
  from youtube_verification import verify,shared_root
  with tempfile.TemporaryDirectory() as tmp:
   jobs=[Path(tmp)/'work/jobs'/str(i) for i in range(2)]
   for job in jobs:job.mkdir(parents=True)
   cookies=shared_root(jobs[0])/'youtube-manual-chrome/Default/Cookies';cookies.parent.mkdir(parents=True);cookies.touch()
   with patch('youtube_verification.chrome_path',return_value=Path('/chrome')),patch('youtube_verification.subprocess.Popen') as launch:
    first=verify('https://youtube.com/watch?v=one',jobs[0],{},Mock())
    second=verify('https://youtube.com/watch?v=two',jobs[1],{},Mock())
    self.assertEqual(first,second);self.assertEqual(launch.call_count,1)

 def test_any_waiting_task_can_confirm_shared_window(self):
  import tempfile,json
  from pathlib import Path
  from youtube_verification import confirm,shared_root
  with tempfile.TemporaryDirectory() as tmp:
   job=Path(tmp)/'work/jobs/task';job.mkdir(parents=True)
   (job/'job.json').write_text(json.dumps({'state':'youtube_verifying','youtube_shared_verification':True}))
   confirm(job);self.assertTrue((shared_root(job)/'confirmed').exists())

 def test_concurrent_tasks_wait_for_one_window(self):
  import tempfile,time,threading
  from concurrent.futures import ThreadPoolExecutor
  from pathlib import Path
  from unittest.mock import patch,Mock
  from youtube_verification import verify,shared_root
  with tempfile.TemporaryDirectory() as tmp:
   jobs=[Path(tmp)/'work/jobs'/str(i) for i in range(2)]
   for job in jobs:job.mkdir(parents=True)
   cookies=shared_root(jobs[0])/'youtube-manual-chrome/Default/Cookies';cookies.parent.mkdir(parents=True);cookies.touch()
   opened=threading.Event();release=threading.Event()
   process=Mock();process.poll.side_effect=lambda:0 if release.is_set() else None
   def launch(*args,**kwargs):opened.set();return process
   with patch('youtube_verification.chrome_path',return_value=Path('/chrome')),patch('youtube_verification.subprocess.Popen',side_effect=launch) as popen:
    with ThreadPoolExecutor(max_workers=2) as pool:
     a=pool.submit(verify,'https://youtube.com/a',jobs[0],{},Mock())
     self.assertTrue(opened.wait(2))
     b=pool.submit(verify,'https://youtube.com/b',jobs[1],{},Mock())
     time.sleep(.1);self.assertFalse(b.done());release.set()
     self.assertEqual(a.result(timeout=3),b.result(timeout=3));self.assertEqual(popen.call_count,1)
```

### FILE: tools/build_guides.py
```text
"""Rebuild public self-contained guides from tracked source; never read work/."""
import hashlib
import json
import subprocess
from pathlib import Path
from docx import Document

ROOT = Path(__file__).resolve().parents[1]
files = sorted(subprocess.check_output(['git','ls-files','-z'], cwd=ROOT).decode().split('\0')[:-1])
files = sorted(set(files + ['install.sh', 'test_install.py', 'tools/build_guides.py', 'runtime_compat.py', 'test_runtime_compat.py', 'install-windows.ps1', 'install-windows.cmd', 'start-windows.cmd', 'deletion_queue.py', 'test_deletion_queue.py', 'browser_service.py', 'test_browser_service.py', 'runtime_status.py', 'test_runtime_status.py', 'bilibili_download.py', 'test_bilibili_download.py', 'test_export_download.py', 'youtube_verification.py', 'test_youtube_verification.py', 'task_numbering.py', 'test_task_numbering.py', 'gemini_transcribe.py', 'test_gemini.py', 'gemini-api.example.json', '修复浏览器占用并加载更新.command']))
files = [f for f in files if f.endswith(('.py','.sh','.command','.html','.ps1','.cmd')) or f in ('requirements.txt','.gitignore','summary_prompt.txt','summary-api.example.json','gemini-api.example.json')]
checks = {f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in files}
(ROOT/'文件校验.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n', encoding="utf-8")
text = (ROOT/'README.md').read_text(encoding="utf-8") + '\n## 仅收到本文档：完整源码\n\nAI Agent 可按 FILE 标记逐个提取文件，再核对文件校验.json；运行 `bash install.sh`。仅提取这里列出的公开源码，不迁移他人的登录资料。\n\n'
for f in files + ['文件校验.json']:
    text += f'### FILE: {f}\n```text\n' + (ROOT/f).read_text(encoding="utf-8").rstrip() + '\n```\n\n'
(ROOT/'INSTALL_GUIDE.md').write_text(text, encoding="utf-8")
doc = Document()
in_code = False
for line in text.splitlines():
    if line == '```text':
        in_code = True
        doc.add_paragraph(line)
    elif line == '```' and in_code:
        in_code = False
        doc.add_paragraph(line)
    elif not in_code and line.startswith('# '): doc.add_heading(line[2:],level=0)
    elif not in_code and line.startswith('## '): doc.add_heading(line[3:],level=1)
    elif not in_code and line.startswith('### '): doc.add_heading(line[4:],level=2)
    else: doc.add_paragraph(line)
doc.save(ROOT/'安装与使用指南.docx')
print(f'Rebuilt guides with {len(files)} public source files.')
```

### FILE: youtube_verification.py
```text
"""Human login in normal installed Chrome, with a dedicated private profile."""
import os,time,subprocess,sys,json
from runtime_compat import file_lock
from pathlib import Path

def needs_verification(message):
    return '[youtube]' in str(message) and 'Sign in to confirm' in str(message)

def chrome_path():
    candidates=[Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'),Path.home()/'Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    if sys.platform=='win32':
        candidates=[Path(os.environ.get(k,''))/'Google/Chrome/Application/chrome.exe' for k in ('PROGRAMFILES','PROGRAMFILES(X86)','LOCALAPPDATA')]
    for path in candidates:
        if path.is_file():return path
    raise RuntimeError('未找到正式版Google Chrome，请安装后再重试YouTube验证')

REUSE_SECONDS = 600

def shared_root(job):
    return job.parent.parent / 'youtube-verification'

def saved_profile(job):
    profile = shared_root(job) / 'youtube-manual-chrome'
    return profile if any((profile / 'Default' / p).is_file() for p in ('Network/Cookies', 'Cookies')) else None

def recently_verified(root):
    try:
        age = time.time() - float((root / 'verified-at').read_text())
        return 0 <= age < REUSE_SECONDS
    except (OSError, ValueError):
        return False

def verify(url,job,meta,save,timeout=900):
    root = shared_root(job)
    root.mkdir(parents=True,exist_ok=True)
    profile = root / 'youtube-manual-chrome'
    marker = root / 'confirmed'
    meta.update(state='youtube_verifying',youtube_shared_verification=True,
        error='等待共享YouTube验证：只需在一个专用窗口完成登录或验证并关闭窗口，所有等待任务将继续。')
    save(job/'job.json',meta)
    deadline = time.monotonic()+timeout
    with (root / 'session.lock').open('a') as lock:
        while True:
            try:
                file_lock.flock(lock,file_lock.LOCK_EX | file_lock.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise RuntimeError('等待共享YouTube验证超时，请完成专用窗口验证后重试')
                time.sleep(.5)
        try:
            if recently_verified(root) and saved_profile(job):
                return profile
            profile.mkdir(parents=True,exist_ok=True)
            marker.unlink(missing_ok=True)
            process=subprocess.Popen([str(chrome_path()),'--user-data-dir='+str(profile.resolve()),'--no-first-run','--no-default-browser-check','--disable-background-mode','--new-window',url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            while process.poll() is None and not marker.exists():
                if time.monotonic()>deadline:
                    raise RuntimeError('YouTube验证窗口仍未关闭；请完成登录并关闭专用窗口后手动确认。')
                time.sleep(.5)
            marker.unlink(missing_ok=True)
            if not saved_profile(job):
                raise RuntimeError('Chrome未保存验证会话，请在专用窗口完成登录后再重试')
            (root / 'verified-at').write_text(str(time.time()))
            return profile
        finally:
            file_lock.flock(lock,file_lock.LOCK_UN)

def confirm(job):
    import json
    record=job/'job.json'
    if not record.is_file():raise ValueError('任务不存在')
    meta=json.loads(record.read_text())
    if meta.get('state')!='youtube_verifying':raise ValueError('任务当前不在等待YouTube验证，请刷新页面')
    if meta.get('youtube_shared_verification'):
        root=shared_root(job);root.mkdir(parents=True,exist_ok=True)
        (root/'confirmed').touch()
    else:
        (job/'youtube-verification-confirmed').touch()
    return {'ok':True,'message':'已确认关闭验证窗口，正在继续原任务，请稍候。'}
```

### FILE: 修复浏览器占用并加载更新.command
```text
#!/bin/zsh
cd -- "${0:A:h}" || exit 1
.venv/bin/python - <<'PY'
import json,subprocess,time,os,plistlib
from pathlib import Path
from task_controls import reader_pids,stop_reader
from reader import save_json
from launch_service import LABEL
from browser_service import endpoint
root=Path.cwd();work=root/'work'
plist=Path.home()/'Library/LaunchAgents'/(LABEL+'.plist')
if not plist.exists() or plistlib.loads(plist.read_bytes()).get('WorkingDirectory')!=str(root):raise SystemExit('未找到属于当前项目的自动启动服务，未执行切换。')
if not endpoint():
    owners=set(subprocess.run(['lsof','-t',str(work/'qianwen-browser.lock')],capture_output=True,text=True).stdout.split())
    for record in (work/'jobs').glob('*/job.json'):
        verified=reader_pids(root,record.parent)
        if not owners.intersection(str(pid) for pid in verified):continue
        for pid in verified:stop_reader(pid)
        from runtime_compat import file_lock as f
        with (record.parent/'.prepare.lock').open('a') as lock:
            deadline=time.monotonic()+20
            while True:
                try:f.flock(lock,f.LOCK_EX|f.LOCK_NB);break
                except BlockingIOError:
                    if time.monotonic()>deadline:raise SystemExit('旧进程仍未退出，文件和任务已保留。')
                    time.sleep(.25)
            meta=json.loads(record.read_text());meta.update(state='queued');meta.pop('error',None);save_json(record,meta)
            print('已保留媒体和千问提交记录，切换任务：'+meta.get('title',record.parent.name))
for record in (work/'jobs').glob('*/job.json'):
    meta=json.loads(record.read_text())
    if meta.get('state')=='failed' and '千问浏览器正在使用中' in meta.get('error',''):
        meta.update(state='queued');meta.pop('error',None);save_json(record,meta)
subprocess.run(['/bin/launchctl','kill','SIGTERM',f'gui/{os.getuid()}/{LABEL}'],check=True)
print('切换完成。请刷新工具页面，并点击“显示任务状态”查看后台进展。')
PY
result=$?
read '?按回车关闭窗口。'
exit "$result"
```

### FILE: 停用自动启动.command
```text
#!/bin/zsh
cd "${0:A:h}" || exit 1
.venv/bin/python launch_service.py uninstall --port 8767
result=$?
read 'reply?按回车关闭窗口。'
exit $result
```

### FILE: 切换千问并清理本地模型.command
```text
#!/bin/zsh
cd -- "${0:A:h}" || exit 1
uid_value=$(id -u)
service="gui/$uid_value/com.zhangjp.web-video-to-word"
plist="$HOME/Library/LaunchAgents/com.zhangjp.web-video-to-word.plist"
# Temporarily unload to prevent an old worker restarting during migration.
/bin/launchctl bootout "$service" 2>/dev/null || true
.venv/bin/python cloud_migration.py
result=$?
/bin/launchctl bootstrap "gui/$uid_value" "$plist" 2>/dev/null || /bin/launchctl kickstart "$service"
if (( result != 0 )); then
 print '迁移未完成，请把以上错误发给 Codex。'
else
 print '已完成千问专用版切换。刷新工具页面即可。'
fi
read '?按回车关闭窗口。'
```

### FILE: 加载本次更新.command
```text
#!/bin/zsh
cd -- "${0:A:h}" || exit 1
.venv/bin/python - <<'PY'
import os, plistlib, subprocess
from pathlib import Path
from launch_service import LABEL
root=Path.cwd()
path=Path.home()/'Library/LaunchAgents'/(LABEL+'.plist')
if not path.exists():
    raise SystemExit('尚未启用自动启动。请先关闭手动网页服务，再运行启动工具.command。')
config=plistlib.loads(path.read_bytes())
if config.get('WorkingDirectory')!=str(root):
    raise SystemExit('自动启动项属于另一个项目副本，未停止服务。')
subprocess.run(['/bin/launchctl','kill','SIGTERM',f'gui/{os.getuid()}/{LABEL}'],check=True)
print('网页服务正在自动恢复。请稍后刷新工具页面。正在识别的任务会保留。')
PY
result=$?
read '?按回车关闭窗口。'
exit "$result"
```

### FILE: 启动工具.command
```text
#!/bin/zsh
cd "${0:A:h}" || exit 1
/bin/bash install.sh --start-only --open
result=$?
if (( result != 0 )); then read 'reply?请按上方提示处理；按回车关闭窗口。'; fi
exit $result
```

### FILE: 启用自动启动.command
```text
#!/bin/zsh
cd "${0:A:h}" || exit 1
.venv/bin/python launch_service.py install --port 8767
result=$?
read 'reply?按回车关闭窗口。'
exit $result
```

### FILE: 测试千问后台流程.command
```text
#!/bin/zsh
cd -- "${0:A:h}" || exit 1
export SSL_CERT_FILE=/etc/ssl/cert.pem
export NODE_EXTRA_CA_CERTS=/etc/ssl/cert.pem
.venv/bin/python smoke_qianwen_runner.py
result=$?
read '?测试结束，按回车关闭窗口。'
exit "$result"
```

### FILE: 自动恢复测试.command
```text
#!/bin/zsh
cd "${0:A:h}" || exit 1
.venv/bin/python check_recovery.py --port 8767
result=$?
read 'reply?按回车关闭窗口。'
exit $result
```

### FILE: 配置千问登录.command
```text
#!/bin/zsh
cd -- "${0:A:h}" || exit 1
export SSL_CERT_FILE=/etc/ssl/cert.pem
export PIP_CERT=/etc/ssl/cert.pem
export NODE_EXTRA_CA_CERTS=/etc/ssl/cert.pem
export PLAYWRIGHT_BROWSERS_PATH="$PWD/work/browser-bin"
.venv/bin/python -m pip install playwright || exit 1
.venv/bin/python -m playwright install chromium || exit 1
.venv/bin/python qianwen_browser.py login || exit 1
/bin/launchctl kill SIGTERM "gui/$(id -u)/com.zhangjp.web-video-to-word" 2>/dev/null || true
echo "登录配置完成。如已启用自动启动，服务将自动加载新版。"
read '?按回车关闭窗口。'
```

### FILE: 首次安装.command
```text
#!/bin/zsh
cd "${0:A:h}" || exit 1
/bin/bash install.sh --open
result=$?
if (( result != 0 )); then print '安装未完成，请按上方“下一步”操作后重试。'; fi
read 'reply?按回车关闭窗口。'
exit $result
```

### FILE: 文件校验.json
```text
{
  ".gitignore": "0e3200c1038846ef50a86b7eb8a57d59e4d3f3e74391dbfb44ce0a74df278092",
  "app.py": "7e4b3acd75751c54ccf17750c516e7b23cc1926f12e81a9dbd36e80ad37217bd",
  "bilibili_download.py": "286ed2197bb0763f3f060aea40075d0cb4a46c1252ef19a0343358e00dd40f5d",
  "browser_service.py": "4bb4e16ac5b1f0ba53a46e3df01a55b5072f4d1dcbd3c48e745aaf55d8e5136a",
  "check_recovery.py": "7fb929eabc113b13551764fe57caa4f72e7f37f6cded04a75c590fe54e1a3d2d",
  "cloud_migration.py": "cc5c02b953f404a280f0230e836ff9a5fe04f3e7002361ef9b8b8cdc244c07a0",
  "deletion_queue.py": "f9fef20b033ab62baa5fd40b4e1ce383d4bed3c8dde54f80a468417c03dc3cad",
  "gemini-api.example.json": "40c15211a4594805624819c7b5c1beebabc3144561619762a5103e29d0653a30",
  "gemini_transcribe.py": "104bc5da3911948bd0677b0e2cf7e5e59848470df3271cc0c5d78a041d794c37",
  "index.html": "92b783e36cb422790ad9aad50138093d634be468b50491a58acf3b346e639399",
  "install-windows.cmd": "181344afef4643cc95c8098d5839cdf8df98963e8d05a13991deb41c8a38c2ed",
  "install-windows.ps1": "727a49a50e928b435c2863aff20dd8b20be4b0c5662d971c71ac8a4554dbaedd",
  "install.py": "f9704b763c389eb66519d47ad651fc505c520c1f7cc1206250bf08428730cd44",
  "install.sh": "abead2c9d17bc14579905cab745be4220776c7d954a96042028c7b4855164826",
  "launch_service.py": "2cadb70ee153b678af24a6eb9e911d7e6e2ae4906ca8d3115ff8bb723d516dba",
  "mac-app/build.command": "627167a4001f77c5d6335c8e3849e316d20192652815b930ea811f22a80a380d",
  "qianwen_browser.py": "d2ca83f16f299db95720cfcfdc53e8e7e997cb1bd4901b1eaa9c203720fcd933",
  "reader.py": "52aad217100c312af0f4b75d9f37d1fc31429f6f1b6069012099e301233ba8e6",
  "requirements.txt": "ca2ed115c7d5ef1c7d63e54519aa39795e35d48d74ac5e8b7be278ccc8e7f083",
  "runtime_compat.py": "88356cfde1ee32b4a9100f48ee374ed7e5ac0ba558f6a8626dde430c10b1191f",
  "runtime_status.py": "53e0df100829fd59b385b1fbdddb8bb0da17ff0a5ba88d91c2fb4b29ba2d5c3a",
  "smoke_qianwen.py": "5a41ae58b74a8f2edaaadeb36c60235646989c5bdb2aa49e17d72dfd8778f71e",
  "smoke_qianwen_runner.py": "10c6047ad2b7ae20cac3945b41f8afdc047975fd2da3ef0dc576f3753a512409",
  "start-windows.cmd": "c7337ce90691fcda24e0bf19b584ff342288322681552433921f92ef399ed9b8",
  "summary-api.example.json": "af2808db56f74a38422fee21c6bfafa76eb8edae85e9d9b6fb7826060d5665ac",
  "summary_api.py": "98769f4819075be63f64cb0b6ccf7a2752067ded2ddbe626835f81c81f580cf5",
  "summary_prompt.txt": "88852c4c516c593ab254a7330260143375eaf8210eb65cf317743619f9c586b0",
  "task_controls.py": "e452af89723c6a0506012cb48a931bb7286132925ed33d56db0069ef6e29fba4",
  "task_numbering.py": "fb2249ca9dc6d7c8fb7ac28cf9e23e15d6796f544e8dc2faed6d67ca8dcbb34e",
  "test_app.py": "5af6e079e18d02df3b544066754548a600076b300aec7cd7c77ac33e4ee4d16b",
  "test_bilibili_download.py": "7d880288610b8e78afb0927f074275b737b143b5b81750c4caf51d99ebe7dae1",
  "test_browser_service.py": "fa30cf65671ef804c0fee82b0cecced1a3748bbc9f2209cde584ceb8aa49a2c3",
  "test_deletion_queue.py": "172f0a40974d00804f6d7e0d0fbcdf72acc7178c1d301c7cfec678d88985db71",
  "test_export_download.py": "9a9df755dd836be1ffdabde04ea1da8021258db75be2c8b89c39c5b48bb3f605",
  "test_gemini.py": "40757dcedb477748cebeb84184d1f99b882f3244acbc4f282d0b284c75922436",
  "test_install.py": "5ecdd4f27fc1761c89a27fd5d623377f05315a318cbb622bbd615686798b4941",
  "test_qianwen.py": "c6714e95259548f920bc8be68002d40c655aa9c5cfc30b0653bda3d37f6e374a",
  "test_reader.py": "6fa5bec1d12e33b21e2df64e4d6588df0a9c90b88e45f6275a4e3d58eeee0036",
  "test_runtime_compat.py": "e7e4d7ddc223a5586ab803f7969a4a6eb69861f64d1257b48f02ade15a939188",
  "test_runtime_status.py": "4b255845c0a0fdb89f76f0fbd04d43d0162c35428ebef9ff3724470abbe6baca",
  "test_summary.py": "8d3839ac42d3dbc67d7cbad5d28fca02d181264f79b943989c4f698e41787e7c",
  "test_task_controls.py": "4c7ef80bd87e091c6140d660cacd406f932048ba89809b4a9236e1b327d3b9b5",
  "test_task_numbering.py": "0c1223029045edc6ff1210b2376505722b4e30f62ba4ab33c7d340042925afc8",
  "test_youtube_verification.py": "80a4e86f691f5d8996ee4db7c21663f59becec74bda71a5045ba45385c2bb5dc",
  "tools/build_guides.py": "dedccf5479d7a4517a2582666988db00d8c40592256779a22f20612832c04b4c",
  "youtube_verification.py": "f5b8f2ea1901a0ad10f8ad18ff4854ec7057af3e06f784c8c962756b5b7c4e60",
  "修复浏览器占用并加载更新.command": "518dadc5853e369bd88d24645d55c42ef7af42595edd8f88defe62c3bb5a32d6",
  "停用自动启动.command": "0c2353cd41fd56b737864d09d6fe83f8b7d62cc1c51757e86fe0bc6bbd76b682",
  "切换千问并清理本地模型.command": "39ae5c718d5854f9fec85e13cd2c6fc683cb3c07844dffdd29697f97cfeeaaf4",
  "加载本次更新.command": "ceabb97ebf2b3d7df5568844de02733bc9e09f9c877621985bdaf801a182b978",
  "启动工具.command": "d04ece1eecd95cc76065918bac7b07bc9d6cd9988e853fc93a15bb185602e218",
  "启用自动启动.command": "3475ec88b5c035f49adc0a13b3a14a09255ca19aa600a750051f6a8f1d8a07b6",
  "测试千问后台流程.command": "365ea7c455b38238341c79e3f2db6531de8053c34a909c4a210a19248a680c8c",
  "自动恢复测试.command": "e5f7e855d99cd648d6ae2e1382da651e8afb7597f184e08d1661d6daef5cc7f6",
  "配置千问登录.command": "3bc9b14516ab4c169b0cd7a9c595778965167f7f7ce533eab5ad7b3abd835fac",
  "首次安装.command": "79eb3d678dd13a8115cfba58933713a6557929264a79b7e5143ee65c35987fb0"
}
```

