from flask_sqlalchemy import SQLAlchemy
from flask import Flask

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:000000@127.0.0.1/voice_project'
app.config["SECRET_KEY"] = "ASDFGHJKL"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = True
db = SQLAlchemy(app)


# 用户表
class User(db.Model):
    __tablename__ = 'users'
    username = db.Column(db.String(32), primary_key=True)  # 创建用户名字段， 主键
    password = db.Column(db.String(32))  # 创建密码字段


# 识别文件表
class File(db.Model):
    __tablename__ = "files"
    id = db.Column(db.Integer, primary_key=True)  # id，主键
    kind = db.Column(db.String(64))  # 识别模型
    file1 = db.Column(db.String(64))  # 识别文件, 可以为空
    file2 = db.Column(db.String(64))
    file3 = db.Column(db.String(64))
    file4 = db.Column(db.String(64))
    file5 = db.Column(db.String(64))
    file6 = db.Column(db.String(64))
    file7 = db.Column(db.String(64))
    file8 = db.Column(db.String(64))
    file9 = db.Column(db.String(64))
    file10 = db.Column(db.String(64))
    content = db.relationship("Content", backref="files")  # 内容关系关联， backref反向访问
    statistical = db.relationship("Statistical", backref="files")  # 统计关系关联， backref反向访问
    wordfrequency = db.relationship("WordFrequency", backref="files")  # 单词频率关系关联， backref反向访问


# 识别内容表
class Content(db.Model):
    __tablename__ = "contents"
    id = db.Column(db.Integer, primary_key=True)  # id，主键
    file_id = db.Column(db.Integer, db.ForeignKey("files.id"))  # 外键， 文件id
    content1 = db.Column(db.String(64))
    content2 = db.Column(db.String(64))
    content3 = db.Column(db.String(64))
    content4 = db.Column(db.String(64))
    content5 = db.Column(db.String(64))
    content6 = db.Column(db.String(64))
    content7 = db.Column(db.String(64))
    content8 = db.Column(db.String(64))
    content9 = db.Column(db.String(64))
    content10 = db.Column(db.String(64))
    result = db.relationship("Result", backref="contents")  # 结果关系关联， backref反向访问


# 识别结果表
class Result(db.Model):
    __tablename__ = "results"
    id = db.Column(db.Integer, primary_key=True)  # id，主键
    content_id = db.Column(db.Integer, db.ForeignKey("contents.id"))  # 外键， 内容id
    number = db.Column(db.String(64))  # 共识别文件数
    succeed = db.Column(db.String(64))  # 成功次数
    failure = db.Column(db.String(64))  # 识别次数
    no_response = db.Column(db.String(64))  # 未识别次数
    rate = db.Column(db.String(64))  # 识别率


# 识别统计表
class Statistical(db.Model):
    __tablename__ = "statistical"
    id = db.Column(db.Integer, primary_key=True)  # id，主键
    file_id = db.Column(db.Integer, db.ForeignKey("files.id"), nullable=False)  # 识别文件， 文件id， 外键， 不为空
    kind = db.Column(db.String(64), nullable=False)  # 识别模型， 不为空
    number = db.Column(db.String(64), nullable=False)  # 共识别次数， 不为空
    avg = db.Column(db.String(64), nullable=False)  # 平均识别率， 不为空
    ContentTop = db.Column(db.Integer, db.ForeignKey("contents.id"), nullable=False)  # 最高纪录， 内容id， 外键， 不为空
    frequency_id = db.Column(db.Integer, db.ForeignKey("word_frequency.id"), nullable=False)  # 单词频率， 频率id， 外键， 不为空


# 单词频率表
class WordFrequency(db.Model):
    __tablename__ = "word_frequency"
    id = db.Column(db.Integer, primary_key=True)  # id，主键
    file_id = db.Column(db.Integer, db.ForeignKey("files.id"))  # 外键， 文件id
    word1 = db.Column(db.String(64))  # 单词
    frequency1 = db.Column(db.String(64))  # 频率
    word2 = db.Column(db.String(64))
    frequency2 = db.Column(db.String(64))
    word3 = db.Column(db.String(64))
    frequency3 = db.Column(db.String(64))
    word4 = db.Column(db.String(64))
    frequency4 = db.Column(db.String(64))
    word5 = db.Column(db.String(64))
    frequency5 = db.Column(db.String(64))
    word6 = db.Column(db.String(64))
    frequency6 = db.Column(db.String(64))
    word7 = db.Column(db.String(64))
    frequency7 = db.Column(db.String(64))
    word8 = db.Column(db.String(64))
    frequency8 = db.Column(db.String(64))
    word9 = db.Column(db.String(64))
    frequency9 = db.Column(db.String(64))
    word10 = db.Column(db.String(64))
    frequency10 = db.Column(db.String(64))
    statistical = db.relationship("Statistical", backref="word_frequency")  # 识别统计表关系关联， backref反向访问


if __name__ == "__main__":
    db.drop_all()  # 删除数据库
    db.create_all()  # 创建数据库

    user = User(username='admin', password='00000')
    db.session.add(user)
    db.session.commit()
