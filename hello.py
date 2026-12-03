"""第一个示例程序：向世界问好。"""


def greet(name: str) -> str:
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("GitHub"))