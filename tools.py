import requests
import os
from serpapi import SerpApiClient
from log import LogUtil
from dotenv import load_dotenv

load_dotenv()
TAG = "tools"

def get_weather(city: str) -> str:
    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        # 提取天气数据
        current_condition = data['current_condition'][0]
        weather_desc = current_condition['weatherDesc'][0]['value']
        temp_c = current_condition['temp_C']

        # 格式化成自然语言返回
        return f"{city}当前天气：{weather_desc}, 气温{temp_c}摄氏度"
    except requests.exceptions.RequestException as e:
        return f"错误：查询天气时遇到问题 - {e}"
    except (KeyError, IndexError) as e:
        return f"错误：解析天气数据失败，可能是城市名称无效 - {e}"
    

def search(query: str) -> str:
    """
    基于serpapi的网页搜索工具
    """
    LogUtil.info(TAG, f"正在执行网页搜索{query}")
    try:
        api_key = os.getenv("SERPAPI_API_KEY")
        LogUtil.info(TAG, f"api_key: {api_key}")
        if not api_key:
            return "错误，未配置apikey"
        
        params = {
            "engine": "google",
            "q": query,
            "google_domain": "google.com",
            "api_key": api_key,
            "hl": "zh-cn",
            "gl": "cn"
        }

        client = SerpApiClient(params)
        results = client.get_dict()
        LogUtil.info(TAG, f"搜索结果：{results}")
        # 智能解析：优先寻找最直接的答案
        if "answer_box_list" in results:
            return "\n".join(results["answer_box_list"])
        if "answer_box" in results and "answer" in results["answer_box"]:
            return results["answer_box"]["answer"]
        if "knowledge_graph" in results and "description" in results["knowledge_graph"]:
            return results["knowledge_graph"]["description"]
        if "organic_results" in results and results["organic_results"]:
            # 如果没有直接答案，则返回前面三个结果的摘要
            snippets = [
                f"[{i + 1}] {res.get('title', '')}\n{res.get('snippet', '')}"
                for i, res in enumerate(results["organic_results"][:3])
            ] 
            return "\n\n".join(snippets)
        return f"对不起，没有找到关于 '{query}' 的信息"
    except Exception as e:
        return f"搜索时发生错误： {e}"

available_tools = {
    "get_weather": get_weather
}

if __name__ == '__main__':
    ans = search("鸡你太美是什么意思？")
    LogUtil.info(TAG, f"鸡你太美释义：{ans}")   


