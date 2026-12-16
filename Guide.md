# NutriLens

解压后双击 Start.cmd，或在解压目录运行 python server.py。需要 Python 3，浏览器打开 http://127.0.0.1:18737/ 。关闭终端可停止服务。直接打开 index.html 可离线计算、录入。浏览器按地址分别保存数据。

在「AI 助手」输入饮食偏好、带入当前配餐或追问上一份餐单。写明“500 千卡”等单一目标后可按比例调整各项克数，也可以还原。点击应用到配餐继续修改。模型建议需核对，不提供医疗诊断或过敏原保证。

右上角设置统一管理AI 助手及食物导入。使用 Ollama 时请先启动本机服务并选择已安装模型，默认端口 11434。LM Studio 默认端口 1234。云端选择 OpenAI 或 DeepSeek，填入兼容模型 ID 和自己的密钥。密钥仅在页面会话中保留，刷新后清除。

云端请求可能计费，会发送当前问题、最近四轮对话、配餐和食物库的部分数据。切换前可点新对话清空记录。请勿输入敏感个人信息。

「我的食物」支持手动录入、CSV 模板和文本提取。八项成分按每 100 克填报，钠用毫克，能量用千卡，其余用克。来源和名称不要含逗号。提交前核对，缺失值不能当零。

## Quick start

Launch Start.cmd on Windows or run python server.py with Python 3. Open Settings to configure the shared connection for chat and food import. Local Ollama and LM Studio use ports 11434 and 1234 respectively. Cloud providers require a compatible model ID and your own key. Keys are kept in memory. Cloud requests may transmit recent conversation and food data and incur fees. Open index.html for offline composition tools. Review generated suggestions independently.


Provider icons from LobeHub Icons (MIT). See ICONS-LICENSE.txt. The cloud key shown in the demo is a masked placeholder.
