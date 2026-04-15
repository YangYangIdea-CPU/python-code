from flask import Flask, render_template, flash, request, url_for, redirect
from flask_sqlalchemy import SQLAlchemy  # 数据库
# 导入工具包；保存上传文件到指定位置， 获取指定位置文件， 播放文件， 统计多条识别数据， 最好识别结果， 单个词语统计, 查找源文件， 文件类型是否符合
from ProjectTools.MyTools import get_filename, voice, avg_statistical, sort_result, single_word, ToNone, allowed_file
# 数据库操作
from ProjectTools.dbTools import AddFile, AddContents, AddResult, AddSingle, AddStats, FindContents, FindUser, \
    ShowFiles, FindFiles, FindTop_content, Find_result, Find_word
# 导入表单配置 登录表单， 测试表单， 优化表单， 文件上传表单
from ProjectTools.FormConfig import LoginForm, TestForm, UploadFile
import random
import os
from RecognitionModel import identify_test, identify_test_B, identify_test_C,  identify_test_D  # 识别程序。可替换


app = Flask(__name__)  # 实例化一个flask对象app
# bootstrap = Bootstrap(app)  # 初始化Bootstrap
app.secret_key = 'abcdefg'
# 配置数据库地址
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:000000@127.0.0.1/voice_project'
# 动态追踪修改设置，如未设置只会提示警告
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True
# 配置数据库
db = SQLAlchemy(app)

ans_lindex_ls = []  # 存放首页识别结果


# 登录页
@app.route('/', methods=['GET', 'POST'])
def login():
    login_form = LoginForm()  # 表单
    if request.method == "POST":
        # 获取请求数据
        username = request.form.get('username')
        password = request.form.get('password')
        # 数据库查询用户有没有注册
        user = FindUser(username)
        # 注册成功进入语音上传界面
        if user:
            # 判断密码是否正确
            if password == user.password:  # user.password 密码
                return redirect(url_for("index"))
            else:
                flash('密码错误')
        else:
            flash('账号不存在，请先注册')

    return render_template('login.html', form=login_form)


# 首页
@app.route('/index', methods=['GET', 'POST'])  # get、post请求
def index():
    local_file = get_filename('static/HomeShow/', ['wav', 'mp3'])  # 获取需要的展示文件
    ans = identify_test(local_file)  # 识别程序
    ans_lindex_ls.append(ans)  # 保存识别数据

    # 防止资源占用，可根实际修改保存数据数量
    if len(ans_lindex_ls) > 10:
        del ans_lindex_ls[0]  # 删除前一条记录

    num = len(ans_lindex_ls)
    s = avg_statistical(ans_lindex_ls)  # 统计多次识别的结果
    sort = sort_result(ans_lindex_ls)

    return render_template('index.html', ans=ans, f=local_file, ls=ans_lindex_ls, n=num, s=s, sort=sort)


# 上传文件页
@app.route('/upload', methods=['GET', 'POST'])
def upload_files():
    # 导入我就上传表单
    form = UploadFile()
    files_ls = get_filename('upload/test', ['wav', '.mp3'])
    # 如果是post请求
    if request.method == "POST":
        for file in request.files.getlist('file'):
            fileName = file.filename  # 获取文件名
            # 判断文件是否符合
            if file and allowed_file(fileName):
                file.save(os.path.join('upload', 'test', fileName))  # 保存文件
            else:
                flash("{}文件类型错误".format(fileName))
        return redirect(url_for('upload_files'))

    return render_template('upload.html', form=form, files=files_ls, n=len(files_ls))


# 测试配置页, GET
@app.route('/config_page', methods=['GET'])  # 一个路由可以绑定多个不同视图，GET请求
def config_get():
    form = TestForm()
    num = len(get_filename("upload/test/", ["mp3", "wav"]))  # 读取上传测试集数据数量

    return render_template('config_get.html', form=form, num=num)


# 测试配置页, POST
@app.route('/config_page', methods=['POST'])  # 一个路由可以绑定多个不同视图，POST请求
def config_post():
    form = TestForm()
    num = len(get_filename("upload/test/", ["mp3", "wav"]))  # 读取上传测试集数据数量

    ans_ls = []  # 用于存放单词识别解放
    config_upload_files = get_filename('upload/test', ['mp3', 'wav'])  # 获取上传文件

    # 获取前端输入内容
    number = request.form.get('number')  # 获取到的识别文件数量
    round_test = request.form.get('round_test')  # 获取到的识别文件次数
    kind = request.form.get('kind')  # 获取到的模型选择

    # 判断输入数据是否符合,符合，进行识别，不符合返回重新输入
    if eval(number) <= num and eval(number) <= 10 and eval(round_test) <= 10:
        new_files = random.sample(config_upload_files, eval(number))  # 不重复抽取进行测试的数量文件
        sign_files = AddFile(kind, new_files)  # 识别文件保存到数据库

        # 选择模型
        if kind == '模型A':
            for j in range(eval(round_test)):
                ans = identify_test(new_files)  # 识别程序
                sign_contents = AddContents(sign_files, ans)  # 识别内容保存到数据库
                AddResult(sign_contents, ans)  # 识别结果保存到数据库
                ans_ls.append(ans)  # 本次识别结果

        elif kind == '模型B':
            for j in range(eval(round_test)):
                ans = identify_test_B(new_files)  # 识别程序
                sign_contents = AddContents(sign_files, ans)  # 识别内容保存到数据库
                AddResult(sign_contents, ans)  # 识别结果保存到数据库
                ans_ls.append(ans)
        elif kind == '模型C':
            for j in range(eval(round_test)):
                ans = identify_test_C(new_files)  # 识别程序
                sign_contents = AddContents(sign_files, ans)  # 识别内容保存到数据库
                AddResult(sign_contents, ans)  # 识别结果保存到数据库
                ans_ls.append(ans)
        elif kind == '模型D':
            for j in range(eval(round_test)):
                ans = identify_test_D(new_files)  # 识别程序
                sign_contents = AddContents(sign_files, ans)  # 识别内容保存到数据库
                AddResult(sign_contents, ans)  # 识别结果保存到数据库
                ans_ls.append(ans)
        # 统计部分
        avg = avg_statistical(ans_ls)  # 平均识别率
        sort = sort_result(ans_ls)  # 最高纪录
        top_id = FindContents(sort)  # 查找最高纪录在数据库内容表的id
        single = single_word(ans_ls)  # 单个词语统计
        single_sign = AddSingle(single)  # 单词频率保存到数据库

        stats_dict = {"识别次数": round_test, "识别模型": kind, "平均识别率": avg, "最高纪录": sort, "单词识别频率": single}  # 字典类型，存放统计部分
        AddStats(sign_files, stats_dict['识别模型'], stats_dict['识别次数'], stats_dict['平均识别率'], top_id, single_sign)  # 识别统计保存到数据库

        return render_template('config_post.html', form=form, num=num, files=new_files, model=kind, ans=ans_ls,
                               n=len(ans_ls), stats=stats_dict)
    else:
        flash("输入有误")
        return redirect(url_for('config_get'))


# wenet识别页
@app.route('/wenet_page')
def wenet():
    return render_template('wenet_get.html')


# 历史结果页
@app.route('/history_results')
def history():
    num = ShowFiles()
    return render_template("history.html", num=num)


# 识别详情页
@app.route('/history_results/<sequence>')
def detail(sequence):
    content_temp = []  # 一个临时列表，存放每次的识别内容
    file = FindFiles(sequence)  # 通过id找识别的文件
    yuan_files = ToNone(
        [file.file1, file.file2, file.file3, file.file4, file.file5, file.file6, file.file7, file.file8, file.file9,
         file.file10])  # 源文件

    # 识别内容
    for con in file.content:  # 反向查询识别内容
        for res in con.result:  # 反向查询识别结果识别率字段
            contentls = ToNone(
                [con.content1, con.content2, con.content3, con.content4, con.content5, con.content6, con.content7,
                 con.content8, con.content9, con.content10, res.rate])  # 每个文件单次识别的结果
        content_temp.append(contentls)  # 将识别内容逐条放入临时列表

    # 统计部分
    for f in file.statistical:
        # 找最高记录的识别内容，并与源文件生存字典。
        top_content = dict(zip(yuan_files, FindTop_content(f.ContentTop)))
        # 查找最高纪录的识别结果，
        r = Find_result(f.ContentTop)
        top_result = {'共识别文件': r.number, '成功次数': r.succeed, '失败次数': r.failure, '未识别次数': r.no_response,
                      '识别率': r.rate}
        w = Find_word(f.frequency_id)  # 找单词频率

        stats_part = {"识别次数": f.number, "平均识别率": f.avg, "最高纪录": (top_content, top_result), "单词识别频率": w}

    # 发送到前端展示部分
    title = {file.id: yuan_files}  # 标题
    message_part = {"识别模型": file.kind, "文件数量": len(yuan_files), "源文件": yuan_files}  # 统计信息部分
    content_part = {"源文件": yuan_files, "数量": len(content_temp), "识别内容": content_temp}

    return render_template("detail.html", title=title, message_part=message_part, contentls_part=content_part,
                           stats=stats_part)


# 首页播放
@app.route('/play/<filename>')
def show_play(filename):
    voice("static/HomeShow//{}".format(filename))
    return redirect(url_for('index'))


# 播放文件
@app.route('/<filename>')
def play(filename):
    voice("upload//test//{}".format(filename))
    return redirect(url_for('upload_files'))


# 查看详情页播放
@app.route('/history_play/<filename>')
def detail_play(filename):
    voice("upload/test/{}".format(filename))
    return '播放{} <p><a href="javascript:history.back(-1)">请手动返回上一页</a></p>'.format(filename)


# 删除文件
@app.route('/upload_files/<filename>')
def delete_files(filename):
    os.remove("upload//test//{}".format(filename))
    return redirect(url_for('upload_files'))


if __name__ == '__main__':
    # print(app.url_map)

    app.run(debug=True)
