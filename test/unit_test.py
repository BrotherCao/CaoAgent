import sys
import os
from dotenv import load_dotenv

# 将项目根目录加入 sys.path，确保能导入根目录下的模块
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tool_manager import ToolExecutor
from tools import search
from react_agent import ReActAgent
from client import HelloAgentLLM
from log import LogUtil

load_dotenv(override=True)

TAG = 'TEST'

def testToolExecutor():
    toolExecutor = ToolExecutor()
    toolExecutor.registerTool('search', '用于进行网络查询', search)
    searchTool = toolExecutor.getTool('search')
    tools = toolExecutor.getAvailableTools()
    print(f"所有可用工具：{tools}")
    ans = searchTool("梅西是谁？")
    print(f"梅西是谁：{ans}")

def testReActAgent():
    llm = HelloAgentLLM()
    toolExecutor = ToolExecutor()
    toolExecutor.registerTool('search', '用于进行网络查询', search)
    agent = ReActAgent(llm, toolExecutor)
    answer = agent.run("蔡徐坤为什么这么火？")
    LogUtil.info(TAG, f"蔡徐坤为什么这么火：\n{answer}")

if __name__ == '__main__':
   testToolExecutor()
   testReActAgent()
    


