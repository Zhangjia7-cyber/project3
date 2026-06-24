# 🤖 AI 智能聊天助手

基于 DeepSeek API 的通用 AI 聊天应用，支持多轮对话和流式输出。

## ✨ 功能特性

- 📝 **多轮对话**：完整的上下文记忆，支持连续追问
- 🚀 **流式输出**：打字机效果，提升聊天体验
- ⚙️ **参数可调**：支持调节 Temperature 和 Max Tokens
- 🎨 **精美界面**：渐变背景 + 毛玻璃效果
- 🔒 **安全可靠**：密钥通过 st.secrets 或 session_state 管理，永不硬编码

## 📁 项目结构

```
ai-chatbot/
├── app.py                 # 主程序
├── requirements.txt       # Python依赖
├── README.md              # 项目说明
├── .gitignore             # Git忽略配置
├── run.bat                # Windows启动脚本
├── run.sh                 # Linux/Mac启动脚本
├── .env.example           # 环境变量模板
└── .streamlit/
    ├── config.toml        # Streamlit配置
    └── secrets.toml.example  # 密钥配置模板
```

## 🛠️ 安装步骤

### 方法一：使用启动脚本（推荐）

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

### 方法二：手动安装

```bash
# 1. 创建虚拟环境
python -m venv venv

# 2. 激活虚拟环境
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

# 3. 安装依赖
pip install -r requirements.txt

# 4. 启动应用
streamlit run app.py
```

## 🔑 配置说明

### 获取 DeepSeek API Key

1. 访问 [DeepSeek 平台](https://platform.deepseek.com/)
2. 注册并登录账号
3. 在控制台获取 API Key

### 配置方式

**方式一：使用 secrets.toml（推荐）**

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

编辑 `.streamlit/secrets.toml`，填入你的 API Key：

```toml
DEEPSEEK_API_KEY = "sk-your-deepseek-api-key-here"
DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"
DEEPSEEK_MODEL = "deepseek-chat"
```

**方式二：在侧边栏手动输入**

启动应用后，在侧边栏的 API Key 输入框中直接输入密钥。

> ⚠️ 注意：手动输入的密钥仅保存在当前会话，刷新页面后需要重新输入。

## 📖 使用说明

1. **启动应用**：运行 `streamlit run app.py`
2. **配置密钥**：在侧边栏输入或配置 secrets.toml
3. **开始对话**：在底部输入框输入问题，按 Enter 或点击发送
4. **连续追问**：AI 会记住对话历史，支持上下文理解
5. **清空对话**：点击侧边栏的「清空对话」按钮重置

## ⚙️ 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| Temperature | 创意程度，值越大越有创意 | 0.7 |
| Max Tokens | 单次回复最大长度 | 1024 |

## ❓ 常见问题

**Q: 支持哪些大模型？**

A: 支持所有兼容 OpenAI SDK 的 API，包括 DeepSeek、OpenAI、智谱、通义千问等。只需修改 Base URL 和 Model Name 即可。

**Q: API Key 会被泄露吗？**

A: 不会。密钥通过 st.secrets 或 session_state 管理，不写入任何文件或日志。`.gitignore` 已忽略 `secrets.toml`，确保不会误提交。

**Q: 为什么提示 API 密钥无效？**

A: 请检查密钥是否正确，确保没有多余空格。如果问题仍然存在，请检查网络连接或联系 DeepSeek 客服。

**Q: 如何更换模型？**

A: 在侧边栏的 Model Name 输入框中填入模型名称即可。

## 📝 安全提醒

- ⚠️ 不要将 secrets.toml 提交到 Git
- ⚠️ 不要在代码中硬编码 API Key
- ⚠️ 建议使用环境变量或 st.secrets 管理密钥
- ⚠️ 不要分享你的 API Key 给他人

## 📧 联系方式

如有问题或建议，欢迎提交 Issue 或 PR！

---

⭐ 如果这个项目对你有帮助，请给个 Star！