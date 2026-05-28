import os

def get_project_root()->str:
    """
    获取工程所在的根目录
    :return: 字符串根目录
    """
    #当前文件的绝对路径的上一级目录，就是工程根目录
    current=os.path.dirname(os.path.abspath(__file__))
    root_path=os.path.dirname(current)
    return root_path

def get_abs_path(relative_path:str)->str:
    """
    传递相对路径，得到绝对路径
    :param relative_path: 相对路径，相对于工程根目录
    :return: 绝对路径
    """
    project_path=get_project_root()
    abs_path=os.path.join(project_path,relative_path)
    return abs_path

if __name__ == '__main__':
    print(get_abs_path("config.json"))