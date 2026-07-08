class LogUtil:
    def info(tag: str, content: str):
        print(f"{tag}: {content}")
    
    def warn(tag: str, content: str):
        print(f"warning>>>>> {tag}: {content}")
    
    def error(tag: str, content: str):
        print(f"Error!!!!! {tag}: {content}")