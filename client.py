from openai import OpenAI
from dotenv import load_dotenv
from typing import List, Dict
from log import LogUtil
import os

# 加载.env中的环境变量
load_dotenv(override=True)
TAG = 'HelloAgentLLM'
class HelloAgentLLM:
    """
    兼容OpenAI接口服务，使用流式响应
    """
    def __init__(self, model: str = None, apiKey: str = None, baseUrl: str = None, timeout: int = None):
        """
        初始化客户端
        """
        self.model = model or os.getenv("LLM_MODEL_ID")
        self.apiKey = apiKey or os.getenv("LLM_API_KEY")
        self.baseUrl = baseUrl or os.getenv("LLM_BASE_URL")
        timeout = timeout or int(os.getenv("LLM_TIMEOUT", 60))

        if not all([self.model, self.apiKey, self.baseUrl]):
            LogUtil.error(TAG, "模型ID，API密钥和服务地址必须被提供或定义在env文件中。") 
            raise ValueError("模型ID，API密钥和服务地址必须被提供或定义在env文件中。")
        
        self.client = OpenAI(api_key=self.apiKey, base_url=self.baseUrl, timeout=timeout)

    def think(self, messages: List[Dict[str, str]], temperature: float = 0) -> str:
        LogUtil.info(TAG, f"🧠正在调用{self.model}模型...")
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                stream=True          
            )

            # 处理流式响应
            LogUtil.info(TAG, "大模型响应成功！")
            collected_content = []
            for chunk in response:
                if not chunk.choices:
                    continue
                content = chunk.choices[0].delta.content or ""
                print(f"{content}", end = '')
                collected_content.append(content)
            print()
            return "".join(collected_content)
        except Exception as e:
            LogUtil.error(TAG, f"❌ 调用LLM API时发生错误：{e}")
            return None

if __name__ == '__main__':
    try:
        llmClient = HelloAgentLLM()

        exampleMessages = [
            {"role": "system", "content": "You are a helful assistant that writes Python code."},
            {"role": "user", "content": "写一个快速排序算法"}
        ]    

        print("----调用LLM----")
        responseText = llmClient.think(exampleMessages)
        if responseText:
            print("\n\n------完整模型响应------")         
            print(responseText)
    except ValueError as e:
        print(e)




        