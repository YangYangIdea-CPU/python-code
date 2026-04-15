import random



def identify_test(filename):
    '''

    :param filename: 识别的文件名
    :return: 返回一个元组类型，包含两个字典，识别内容与失败结果
    '''
    ls = []
    new_results = []
    succeed = 0  # 成功
    failure = 0  # 失败
    no_reaction = 0  # 未反应
    for file in filename:
        if file[0] == 'p':
            ls.append(file[7:-4])
        else:
            ls.append(file[0:-5])
    results = ['运动', '返回', '你好', '国家', '关闭', '可以', '再见', '谢谢', '喜欢', '吃饭', '一', '二', '三', '四', '五', '你', '我', '他', '未识别']
    for i in range(len(ls)):
        new_results.append(random.choice(results))  # 随机
    res = dict(zip(ls, new_results))  # 识别内容
    for key in res:
        if res[key] == "未识别":
            no_reaction += 1
        else:
            if key == res[key]:
                succeed += 1
            elif key != res[key]:
                failure += 1
    lv = "{:.2%}".format(succeed / len(res))
    ret = {'共识别文件': len(filename), '成功次数': succeed, '失败次数': failure, '未识别次数': no_reaction,
           '识别率': lv}  # 识别属性
    return res, ret  # 以元组形式返回


def test(key, value, my_dict):
    my_dict[key] = value
    print("已优化", my_dict)
    return my_dict


def identify_test_B(filename):
    '''

    :param filename: 识别的文件名
    :return: 返回一个元组类型，包含两个字典，识别内容与失败结果
    '''
    ls = []
    new_results = []
    succeed = 0  # 成功
    failure = 0  # 失败
    no_reaction = 0  # 未反应
    for file in filename:
        if file[0] == 'p':
            ls.append(file[7:-4])
        else:
            ls.append(file[0:-5])
    results = ls.copy()
    res = dict(zip(ls, results))  # 识别内容
    for key in res:
        if len(res[key]) == 0:
            no_reaction += 1
        else:
            if key == res[key]:
                succeed += 1
            elif key != res[key]:
                failure += 1
    lv = "{:.2%}".format(succeed / len(res))
    ret = {'共识别文件': '{}个'.format(len(filename)), '成功次数': succeed, '失败次数': failure, '未识别次数': no_reaction,
           '识别率': lv}  # 识别属性
    return res, ret  # 以元组形式返回


def identify_test_C(filename):
    results = ['运动', '返回', '你好', '国家', '关闭', '可以', '再见', '谢谢', '喜欢', '吃饭', '一', '二', '三', '四', '五', '你', '我', '他', '未识别']
    res = {}
    succeed = 0  # 成功
    failure = 0  # 失败
    no_reaction = 0  # 未反应
    for i in filename:  # 遍历文件列表
        res[i] = word = random.choice(results)  # 一个文件随机识别一个结果。
        # 对结果进行统计
        if res[i] == '未识别':
            no_reaction += 1
        else:
            if i[7:-4] == res[i]:
                succeed += 1
            else:
                failure += 1
    lv = "{:.2%}".format(succeed / len(filename))
    attribute = {'共识别文件': '{}个'.format(len(filename)), '成功次数': succeed, '失败次数': failure, '未识别次数': no_reaction,
           '识别率': lv}  # 识别属性

    return res, attribute


def identify_test_D(filename):
    res = {}
    succeed = 0  # 成功
    failure = 0  # 失败
    no_reaction = 0  # 未反应
    for i in filename:  # 遍历文件列表
        res[i] = i[7:-4]  # 一个文件随机识别一个结果。
        # 对结果进行统计
        if res[i] == '未识别':
            no_reaction += 1
        else:
            if i[7:-4] == res[i]:
                succeed += 1
            else:
                failure += 1
    lv = "{:.2%}".format(succeed / len(filename))
    attribute = {'共识别文件': '{}个'.format(len(filename)), '成功次数': succeed, '失败次数': failure, '未识别次数': no_reaction,
           '识别率': lv}  # 识别属性

    return res, attribute
