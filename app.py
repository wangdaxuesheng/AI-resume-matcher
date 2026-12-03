import streamlit as st
from openai import OpenAI

# 页面配置
st.set_page_config(page_title="AI 简历匹配助手", page_icon="🤖")
st.title("🤖 AI 简历岗位匹配助手")
st.write("输入你的简历和岗位 JD，让大模型 HR 给你做个深度体检！")

# 侧边栏输入 API Key（这样就不用把 Key 写死在代码里，更安全）
with st.sidebar:
    st.header("🔑 配置")
    api_key = st.text_input("请输入你的 DeepSeek API Key", type="password")
    st.markdown("[获取 API Key](https://platform.deepseek.com/)")

# 页面的两个输入框
resume = st.text_area("📝 粘贴你的简历（可去掉隐私信息）：", height=200)
jd = st.text_area("🎯 粘贴目标岗位的 JD：", height=200)

# 按钮
if st.button("开始 AI 分析 🚀"):
    if not api_key:
        st.error("请先在左侧侧边栏输入你的 API Key！")
    elif not resume or not jd:
        st.warning("请把简历和 JD 都填上哦！")
    else:
        with st.spinner("大模型 HR 正在绞尽脑汁分析中，请稍候..."):
            try:
                # 初始化客户端
                client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
                
                # 构造提示词
                prompt = f"""
                你是一个拥有10年经验的互联网大厂HR。
                请帮我对比以下【我的简历】和【目标岗位JD】，完成两项任务：
                1. 给出一个匹配度打分（满分100分）。
                2. 针对我不符合的地方，给出3条具体的简历修改建议。

                【我的简历】：
                {resume}

                【目标岗位JD】：
                {jd}
                """
                
                # 发送请求
                response = client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[
                        {"role": "system", "content": "你是一个非常专业、犀利的资深HR，只看实际能力。"},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7
                )
                
                # 在网页上显示结果
                st.success("分析完成！")
                st.markdown("### 📊 HR 分析报告")
                st.write(response.choices[0].message.content)
                
            except Exception as e:
                st.error(f"出现错误：{e}")