"""
自定义解析器示例
演示如何创建自定义的CSS选择器和XPath查询
"""
import requests
from crawler import Parser

def example_custom_parser():
    """自定义解析器示例"""
    print("=== 自定义解析器示例 ===\n")
    
    # 获取网页内容
    print("获取网页内容...")
    response = requests.get('https://www.example.com')
    html_content = response.text
    
    # 创建解析器
    parser = Parser(html_content)
    
    # 示例1: 使用CSS选择器
    print("1. 使用CSS选择器:")
    h1_texts = parser.extract_by_css('h1')
    print(f"   所有H1标签: {h1_texts[:3]}")
    
    # 示例2: 使用XPath
    print("\n2. 使用XPath:")
    titles = parser.extract_by_xpath('//title/text()')
    print(f"   页面标题: {titles}")
    
    # 示例3: 使用正则表达式
    print("\n3. 使用正则表达式:")
    emails = parser.extract_by_regex(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
    print(f"   提取的邮箱: {emails}")
    
    # 示例4: 提取特定类型的元素
    print("\n4. 提取特定元素:")
    links = parser.extract_links()
    print(f"   链接总数: {len(links)}")
    
    images = parser.extract_images()
    print(f"   图片总数: {len(images)}")
    
    # 示例5: 提取表格数据 (如果存在)
    print("\n5. 提取表格数据:")
    table_data = parser.extract_table(0)
    if table_data:
        print(f"   表格行数: {len(table_data)}")
        print(f"   第一行: {table_data[0]}")
    else:
        print("   页面中无表格")


if __name__ == '__main__':
    example_custom_parser()
