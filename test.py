from agent import graph


""" # 方式1：直接使用已创建的实例
result = graph.invoke({"messages": [("user", "你好，请介绍一下你自己")]})
print(result["messages"][-1].content) """

""" # 方式2：重新构建（确保独立测试）
graph = build_graph()
result = graph.invoke({"messages": []}) """

# 准备初始输入，通常是包含 'messages' 的字典
inputs = {"messages": [("user", "推荐3个南宁旅游打卡点")]}

""" # --- 方法一：使用 invoke，等待最终结果 ---
print("--- 使用 invoke 测试 ---")
final_state = graph.invoke(inputs)
# 打印最后一条消息
print(final_state["messages"][-1].content) """

# --- 方法二：使用 stream，观察每一步的执行过程（推荐）---
print("\n--- 使用 stream 测试 ---")
for event in graph.stream(inputs):
    # event 的格式通常是 {'节点名': {'state': '更新内容'}}
    for node_name, state_update in event.items():
        print(f"节点 '{node_name}' 产生了更新: {state_update}")

# test.py


""" # 模拟多轮对话
conversations = [
    "你好，我叫小明",
    "我刚才说我叫什么名字？",
    "今天的日期"
]

for user_input in conversations:
    print(f"\n用户: {user_input}")
    result = graph.invoke({"messages": [("user", user_input)]})
    response = result["messages"][-1].content
    print(f"助手: {response}") """