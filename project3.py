#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🤖 AI 智能聊天助手
基于 DeepSeek API 的通用 AI 聊天应用，支持多轮对话和流式输出
"""

import streamlit as st
from openai import OpenAI
import os
from dotenv import load_dotenv

# ==================== 页面配置 ====================
st.set_page_config(
    page_title="🤖 AI 智能聊天助手",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== 自定义样式 ====================
def get_custom_css():
    """自定义CSS样式，实现渐变背景和毛玻璃效果"""
    return """
    <style>
    /* 全局渐变背景 */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        min-height: 100vh;
    }
    
    /* 主标题样式 */
    .main-title {
        font-size: 36px;
        font-weight: bold;
        color: #ffffff;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
        text-align: center;
        margin-bottom: 8px;
    }
    
    .subtitle {
        font-size: 16px;
        color: rgba(255, 255, 255, 0.8);
        text-align: center;
        margin-bottom: 30px;
    }
    
    /* 消息气泡 */
    .user-message {
        background: rgba(255, 255, 255, 0.25);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 15px 20px;
        margin: 10px 0;
        max-width: 70%;
        margin-left: auto;
        text-align: left;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    
    .ai-message {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 15px 20px;
        margin: 10px 0;
        max-width: 70%;
        margin-right: auto;
        text-align: left;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }
    
    /* 消息内容样式 */
    .message-content {
        color: rgba(255, 255, 255, 0.95);
        line-height: 1.6;
    }
    
    /* 消息时间戳 */
    .message-time {
        font-size: 12px;
        color: rgba(255, 255, 255, 0.5);
        margin-top: 5px;
        text-align: right;
    }
    
    /* 输入框和按钮 */
    .stTextInput>div>div>input {
        background: rgba(255, 255, 255, 0.15);
        border-radius: 15px;
        border: 1px solid rgba(255, 255, 255, 0.3);
        color: #ffffff;
        padding: 12px 20px;
    }
    
    .stButton>button {
        border-radius: 15px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 12px 30px;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: scale(1.03);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    /* 侧边栏样式 */
    .css-1lcbmhc {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* 滑块样式 */
    .stSlider>div>div>div>div {
        background: rgba(255, 255, 255, 0.2);
    }
    
    /* 滚动条样式 */
    ::-webkit-scrollbar {
        width: 6px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 3px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.3);
        border-radius: 3px;
    }
    
    /* 固定输入区域 */
    .fixed-input {
        position: fixed;
        bottom: 0;
        left: 200px;
        right: 20px;
        background: linear-gradient(to top, rgba(102, 126, 234, 0.9), transparent);
        padding: 20px;
        backdrop-filter: blur(10px);
    }
    
    /* 移动端适配 */
    @media (max-width: 768px) {
        .fixed-input {
            left: 0;
            right: 0;
        }
        .user-message, .ai-message {
            max-width: 90%;
        }
    }
    </style>
    """

# ==================== 系统提示词 ====================
DEFAULT_SYSTEM_PROMPT = """你是一位乐于助人的AI助手，请用中文回答用户的问题。你的回答要清晰、准确、有条理。"""

# ==================== API调用函数（支持流式输出）====================
def call_llm_stream(messages, api_key, base_url, model_name, temperature, max_tokens):
    """
    调用大语言模型进行对话（流式输出）
    :param messages: 完整的消息列表（包含历史对话）
    :param api_key: API密钥
    :param base_url: API基础URL
    :param model_name: 模型名称
    :param temperature: 温度参数
    :param max_tokens: 最大token数
    :return: 流式响应生成器
    """
    try:
        client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        
        # 构建完整的消息列表：系统提示 + 历史对话
        full_messages = [{"role": "system", "content": st.session_state.get("system_prompt", DEFAULT_SYSTEM_PROMPT)}] + messages
        
        response = client.chat.completions.create(
            model=model_name,
            messages=full_messages,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=True  # 开启流式输出
        )
        
        # 流式生成响应
        for chunk in response:
            if chunk.choices[0].delta.content is not None:
                yield chunk.choices[0].delta.content
    
    except Exception as e:
        # 错误处理 - 不暴露敏感信息
        error_msg = str(e).lower()
        if "api key" in error_msg or "invalid" in error_msg:
            yield "❌ API密钥无效，请检查密钥配置"
        elif "rate limit" in error_msg or "quota" in error_msg:
            yield "❌ API调用额度不足，请稍后再试"
        elif "timeout" in error_msg:
            yield "❌ 请求超时，请检查网络连接"
        else:
            yield f"❌ 请求失败：{str(e)[:50]}..."

# ==================== 消息渲染函数 ====================
def render_message(message):
    """渲染单条消息"""
    if message["role"] == "user":
        st.markdown(f'<div class="user-message"><div class="message-content">👤 {message["content"]}</div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="ai-message"><div class="message-content">🤖 {message["content"]}</div></div>', unsafe_allow_html=True)

# ==================== 主函数 ====================
def main():
    # 应用自定义样式
    st.markdown(get_custom_css(), unsafe_allow_html=True)
    
    # 初始化会话状态
    if "messages" not in st.session_state:
        st.session_state["messages"] = []
    
    if "api_key" not in st.session_state:
        st.session_state["api_key"] = ""
    
    if "system_prompt" not in st.session_state:
        st.session_state["system_prompt"] = DEFAULT_SYSTEM_PROMPT
    
    # ==================== 侧边栏配置 ====================
    with st.sidebar:
        st.title("⚙️ 配置")
        
        # API密钥配置
        st.subheader("API 设置")
        
        # 优先读取secrets
        api_key = st.secrets.get("DEEPSEEK_API_KEY", "")
        
        if not api_key:
            # 若无secrets，则显示输入框
            api_key_input = st.text_input(
                "API Key",
                value=st.session_state["api_key"],
                type="password",
                placeholder="请输入您的DeepSeek API密钥",
                help="密钥仅保存在当前会话，刷新即清空"
            )
            st.session_state["api_key"] = api_key_input
            api_key = api_key_input
        
        # Base URL配置
        base_url = st.text_input(
            "Base URL",
            value=st.secrets.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
            placeholder="https://api.deepseek.com/v1"
        )
        
        # 模型名称配置
        model_name = st.text_input(
            "Model Name",
            value=st.secrets.get("DEEPSEEK_MODEL", "deepseek-chat"),
            placeholder="deepseek-chat"
        )
        
        st.markdown("---")
        
        # 参数配置
        st.subheader("参数设置")
        
        # Temperature滑块
        temperature = st.slider(
            "Temperature（创意程度）",
            min_value=0.0,
            max_value=1.5,
            value=0.7,
            step=0.1,
            help="值越大回答越有创意，值越小回答越准确"
        )
        
        # Max Tokens滑块
        max_tokens = st.slider(
            "Max Tokens（回复长度）",
            min_value=256,
            max_value=4096,
            value=1024,
            step=256,
            help="限制单次回复的最大token数量"
        )
        
        st.markdown("---")
        
        # 系统提示词配置
        st.subheader("系统提示词")
        system_prompt = st.text_area(
            "自定义提示词",
            value=st.session_state["system_prompt"],
            height=100,
            placeholder="输入自定义的系统提示词...",
            help="设置AI助手的行为和角色"
        )
        st.session_state["system_prompt"] = system_prompt
        
        st.markdown("---")
        
        # 清空对话按钮
        if st.button("🔄 清空对话", use_container_width=True):
            st.session_state["messages"] = []
        
        st.markdown("---")
        
        # 使用说明
        st.subheader("📖 使用说明")
        st.markdown("""
        1. 在下方输入框输入您的问题
        2. 按 Enter 或点击发送按钮提交
        3. AI会记住您的对话历史，支持连续追问
        4. 点击「清空对话」可重置聊天记录
        """)
        
        # 安全提醒
        st.markdown("---")
        st.warning("⚠️ 请妥善保管您的API密钥，不要分享给他人！")
    
    # ==================== 主界面 ====================
    
    # 标题区域
    st.markdown('<div class="main-title">🤖 AI 智能聊天助手</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">基于 DeepSeek 的智能对话助手</div>', unsafe_allow_html=True)
    
    # 对话历史
    st.subheader("💬 对话记录")
    message_container = st.container()
    
    with message_container:
        for message in st.session_state["messages"]:
            render_message(message)
    
    # 输入区域（固定在底部）
    st.markdown("---")
    
    # 使用 st.chat_input 实现固定底部输入框
    user_input = st.chat_input(
        "请输入您的问题...",
        key="chat_input"
    )
    
    # 处理用户输入
    if user_input:
        input_text = user_input.strip()
        
        if not input_text:
            st.toast("请输入内容", icon="⚠️")
        elif not api_key:
            st.error("请先在侧边栏配置API密钥")
        else:
            # 添加用户消息
            st.session_state["messages"].append({
                "role": "user",
                "content": input_text
            })
            
            # 调用AI（流式输出）
            with st.spinner("🤖 AI 正在思考..."):
                # 使用 st.write_stream 实现打字机效果
                response = st.write_stream(call_llm_stream(
                    st.session_state["messages"],
                    api_key,
                    base_url,
                    model_name,
                    temperature,
                    max_tokens
                ))
            
            # 添加AI回复
            st.session_state["messages"].append({
                "role": "assistant",
                "content": response
            })
            
            # 保留最近30条消息
            if len(st.session_state["messages"]) > 30:
                st.session_state["messages"] = st.session_state["messages"][-30:]
            
            # 刷新页面显示新消息
            st.rerun()

# ==================== 入口函数 ====================
if __name__ == "__main__":
    main()
