#输入：无
#输出："x=1.0,y=2.0,theta=0.5" 解析成 dict，同时输出'='个数
#边界：无

def parse_kv(kv):
    """
    解析形如"x=1.0,y=2.0,theta=0.5"这样的字符串
    统计'='个数并输出
    """
    kv_dict = {item.split('=')[0]: float(item.split('=')[1]) for item in kv.split(',')}
    equal_count = kv.count('=')
    return kv_dict, equal_count

if __name__ == "__main__":
    kv = "x=1.0,y=2.0,theta=0.5"
    kv_dict, count = parse_kv(kv)
    print(f"解析后的字典：{kv_dict}")
    print(f"等号个数：{count}")