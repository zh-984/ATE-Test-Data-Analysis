# data_clean.py
# 功能：清洗CSV格式的测试数据（材料实验迁移）

def clean_test_data(file_path):
    # 第1版：哪怕只读文件+打印行数
    with open(file_path, 'r') as f:
        lines = f.readlines()
        print(f"原始数据行数：{len(lines)}")
    return "清洗完成"

# 调用示例
clean_test_data("test_data.csv")
