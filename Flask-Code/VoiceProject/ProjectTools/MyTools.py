import os
import pygame
from flask import flash


def allowed_file(filename):
    """
    判断文件类型是否符合
    :param filename: 文件
    :return: 是否符合
    """
    return '.' in filename and \
           filename.rsplit('.', 1)[1] in ['mp3', 'wav']


def uploads(location, files):
    '''

    :param location: 文件保存位置
    :param files: 文件
    :return:
    '''
    for file in files:  # 遍历文件
        # 上传文件不能为空
        if file.filename != '':
            file_ext = os.path.splitext(file.filename)[1]
            # 上传文件是否符合规定的文件类型
            if file_ext not in ['.mp3', '.jpg', '.png', '.wav']:
                flash('文件类型错误')
            file.save(os.path.join('upload', location, file.filename))  # 保存文件


def get_filename(path, filetype):  # 输入路径、文件类型 例如'.csv'
    """

    :param path: 文件路径
    :param filetype: 文件类型
    :return:
    """
    name = []
    for root, dirs, files in os.walk(path):
        for i in files:
            for n in filetype:
                if n + ' ' in i + ' ':  # 这里后面不加一个字母可能会出问题，加上一个（不一定是空格）可以解决99.99%的情况
                    name.append(i)
    return name  # 输出由有后缀的文件名组成的列表


def voice(filename):  # 声音播放
    pass
    '''

    :param filename: 需要播放文件的文件名
    :return:
    '''
    pygame.mixer.init()  # 初始化
    pygame.mixer.music.load(filename)  # 加载音乐文件
    pygame.mixer.music.play()  # 开始播放音乐流
    return 0


def write_txt(content, file_type='TXT'):
    pass


def avg_statistical(ls):
    '''

    :param ls: 多次识别的结果
    :return: 求多次识别的平均识别率
    '''
    t_ls = []  # 存放识别率
    for i in range(len(ls)):
        t_ls.append((float(ls[i][1]['识别率'].strip('%')) / 100))  # 找出识别率，转换，放进列表
    return "{:.2%}".format(sum(t_ls) / len(ls))


def sort_result(ls):
    '''

    :param ls: 多次识别的结果
    :return: 返回识别效果最好的一次
    '''
    t = 0
    # if len(ls) == 1:
    #     return ls[0]
    for i in range(len(ls)):  # 遍历列表
        if ls[i][1]['成功次数'] >= t:
            t = ls[i][1]['成功次数']
            r = ls[i]
    return r


def single_word(ans_ls):
    '''

    :param ans_ls: 保存结果的列表
    :return: 字典类型，单个词语识别频率
    '''
    res_ls = {}
    if "p" in list(ans_ls[0][0].keys())[0]:
        for key in ans_ls[0][0].keys():
            res_ls[key] = 0  # 为新的字典进行赋键初始化
        for l in ans_ls:  # 遍历列表中的元组
            for key in l[0]:  # 遍历元组中的识别内容
                # if key[7:-4] == l[0][key]:
                if l[0][key] in key:
                    res_ls[key] += 1
    else:
        for key in ans_ls[0][0].keys():
            res_ls[key] = 0  # 为新的字典进行赋键初始化
        for l in ans_ls:
            # print(l[0])/
            for key in l[0]:
                if key == l[0][key]:
                    res_ls[key] += 1
    return sorted(res_ls.items(), key=lambda x: x[1], reverse=True)



def find_file(target_ls, overall_ls):
    """

    :param target_ls: 需要查找的文件
    :param overall_ls: 从哪里找这些文件
    :return: res_files,列表类型
    """
    res_ls = []
    for target in target_ls:
        for overall in overall_ls:
            if target == overall[7:-4]:
                res_ls.append(overall)
    return res_ls


def ToNone(ls):
    """

    :param ls:  需要处理的列表
    :return:  去除列表空元素，并返回
    """
    new_ls =[]  # 新列表
    for l in ls:
        if l:
            new_ls.append(l)
    return new_ls

