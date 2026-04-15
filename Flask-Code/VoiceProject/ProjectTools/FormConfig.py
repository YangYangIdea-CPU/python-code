from flask import Flask
# 导入wtf扩展的表单类
from flask_wtf import FlaskForm
# 导入自定义表单需要的字段；表单提交按钮，密码文本字段，文本字段，整数类型， 文本字段值为整数
from wtforms import SubmitField, PasswordField, StringField, IntegerField, SelectMultipleField
# 导入wtf提供的表单验证器
from wtforms.validators import DataRequired
# 导入文件上传表单
from flask_wtf.file import FileField, FileAllowed, FileRequired

app = Flask(__name__)


# 登录页表单
class LoginForm(FlaskForm):
    username = StringField("用户名：", validators=[DataRequired("请输入用户名")])  # 用户名
    password = PasswordField("密码：", validators=[DataRequired("请输入密码")])  # 字典
    submit = SubmitField("登录")  # 登录


# 配置页表单
class TestForm(FlaskForm):
    number = IntegerField("随机选取文件数量：", validators=[DataRequired("请输入数字")])  # 识别文件的数量控制
    round_test = IntegerField("识别次数：", validators=[DataRequired("请输入数字")])  # 识别文件的次数控制
    kind = SelectMultipleField(
        label='选择模型:', choices=['模型A', '模型B', '模型C', '模型D', ])
    submit = SubmitField("提交")


# 模型优化表单
class OptimizeForm(FlaskForm):
    key = StringField("键：", validators=[DataRequired("请输入修改键")])
    value = StringField("值：", validators=[DataRequired("请输入正确值")])
    submit = SubmitField("提交")


# 文件上传表单
class UploadFile(FlaskForm):
    file = FileField('File', validators=[
        FileRequired('文件未选择'),
        FileAllowed(['wav', 'mp3'], '只能上传wav,mp3格式文件')])
    submit = SubmitField('上传文件')


if __name__ == "__main__":
    app.run(debug=True)
