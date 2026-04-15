# 数据库：数据库配置， 文件表， 内容表， 结果表， 识别统计表， 单词频率表, 用户表
from ProjectTools.dbConfig import db, File, Content, Result, Statistical, WordFrequency, User
from flask import flash

# 插入文件数据，并返回对应的id
from ProjectTools.MyTools import ToNone


def AddFile(kind, FileLs):
    """

    :param kind:  使用的模型
    :param FileLs: 需要保存数据库的文件列表
    :return: 返回文件数据在数据库的id
    """
    if len(FileLs) == 1:
        f = File(kind=kind, file1=FileLs[0])
        sign = File.query.filter(File.file1 == FileLs[0])

    elif len(FileLs) == 2:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1])

    elif len(FileLs) == 3:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2])

    elif len(FileLs) == 4:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2], file4=FileLs[3])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2],
                                 File.file4 == FileLs[3])

    elif len(FileLs) == 5:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2], file4=FileLs[3], file5=FileLs[4])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2],
                                 File.file4 == FileLs[3], File.file5 == FileLs[4])
    elif len(FileLs) == 6:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2], file4=FileLs[3], file5=FileLs[4],
                 file6=FileLs[5])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2],
                                 File.file4 == FileLs[3], File.file5 == FileLs[4], File.file6 == FileLs[5])

    elif len(FileLs) == 7:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2], file4=FileLs[3], file5=FileLs[4],
                 file6=FileLs[5], file7=FileLs[6])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2],
                                 File.file4 == FileLs[3], File.file5 == FileLs[4], File.file6 == FileLs[5],
                                 File.file7 == FileLs[6])

    elif len(FileLs) == 8:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2], file4=FileLs[3], file5=FileLs[4],
                 file6=FileLs[5], file7=FileLs[6], file8=FileLs[7])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2],
                                 File.file4 == FileLs[3], File.file5 == FileLs[4], File.file6 == FileLs[5],
                                 File.file7 == FileLs[6], File.file8 == FileLs[7])
    elif len(FileLs) == 9:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2], file4=FileLs[3], file5=FileLs[4],
                 file6=FileLs[5], file7=FileLs[6], file8=FileLs[7], file9=FileLs[8])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2],
                                 File.file4 == FileLs[3], File.file5 == FileLs[4], File.file6 == FileLs[5],
                                 File.file7 == FileLs[6], File.file8 == FileLs[7], File.file9 == FileLs[8])

    elif len(FileLs) == 10:
        f = File(kind=kind, file1=FileLs[0], file2=FileLs[1], file3=FileLs[2], file4=FileLs[3], file5=FileLs[4],
                 file6=FileLs[5], file7=FileLs[6], file8=FileLs[7], file9=FileLs[8], file10=FileLs[9])
        sign = File.query.filter(File.file1 == FileLs[0], File.file2 == FileLs[1], File.file3 == FileLs[2],
                                 File.file4 == FileLs[3], File.file5 == FileLs[4], File.file6 == FileLs[5],
                                 File.file7 == FileLs[6], File.file8 == FileLs[7], File.file9 == FileLs[8],
                                 File.file10 == FileLs[9])

    db.session.add(f)
    db.session.commit()

    for i in sign:
        return i.id


def AddContents(file_id, ContentLs):
    """

    :param file_id: 识别文件的数据库id
    :param ContentLs:  需要保存数据库的识别内容列表
    :return:  返回识别内容在数据库的id
    """
    if len(list(ContentLs[0].values())) == 1:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0])

    elif len(list(ContentLs[0].values())) == 2:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1])

    elif len(list(ContentLs[0].values())) == 3:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2])

    elif len(list(ContentLs[0].values())) == 4:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2], content4=list(ContentLs[0].values())[3])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3])

    elif len(list(ContentLs[0].values())) == 5:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2], content4=list(ContentLs[0].values())[3],
                    content5=list(ContentLs[0].values())[4])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4], )

    elif len(list(ContentLs[0].values())) == 6:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2], content4=list(ContentLs[0].values())[3],
                    content5=list(ContentLs[0].values())[4], content6=list(ContentLs[0].values())[5])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5], )

    elif len(list(ContentLs[0].values())) == 7:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2], content4=list(ContentLs[0].values())[3],
                    content5=list(ContentLs[0].values())[4], content6=list(ContentLs[0].values())[5],
                    content7=list(ContentLs[0].values())[6])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6], )

    elif len(list(ContentLs[0].values())) == 8:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2], content4=list(ContentLs[0].values())[3],
                    content5=list(ContentLs[0].values())[4], content6=list(ContentLs[0].values())[5],
                    content7=list(ContentLs[0].values())[6], content8=list(ContentLs[0].values())[7])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6],
                                    Content.content8 == list(ContentLs[0].values())[7], )

    elif len(list(ContentLs[0].values())) == 9:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2], content4=list(ContentLs[0].values())[3],
                    content5=list(ContentLs[0].values())[4], content6=list(ContentLs[0].values())[5],
                    content7=list(ContentLs[0].values())[6], content8=list(ContentLs[0].values())[7],
                    content9=list(ContentLs[0].values())[8])
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6],
                                    Content.content8 == list(ContentLs[0].values())[7],
                                    Content.content9 == list(ContentLs[0].values())[8], )

    elif len(list(ContentLs[0].values())) == 10:
        c = Content(file_id=file_id, content1=list(ContentLs[0].values())[0], content2=list(ContentLs[0].values())[1],
                    content3=list(ContentLs[0].values())[2], content4=list(ContentLs[0].values())[3],
                    content5=list(ContentLs[0].values())[4], content6=list(ContentLs[0].values())[5],
                    content7=list(ContentLs[0].values())[6], content8=list(ContentLs[0].values())[7],
                    content9=list(ContentLs[0].values())[8], content10=list(ContentLs[0].values())[9], )
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6],
                                    Content.content8 == list(ContentLs[0].values())[7],
                                    Content.content9 == list(ContentLs[0].values())[8],
                                    Content.content10 == list(ContentLs[0].values())[9],
                                    )

    db.session.add(c)
    db.session.commit()

    for i in sign:
        return i.id


def AddResult(content_id, ResultLs):
    """

    :param content_id:  识别内容的id
    :param ResultLs:  需要保存的结果列表
    :return:
    """
    r = Result(content_id=content_id, number=list(ResultLs[1].values())[0], succeed=list(ResultLs[1].values())[1],
               failure=list(ResultLs[1].values())[2], no_response=list(ResultLs[1].values())[3],
               rate=list(ResultLs[1].values())[4])
    db.session.add(r)
    db.session.commit()


def AddSingle(SingleData):
    """

    :param SingleData:  单词频率数据
    :return:  数据表频率id
    """
    if len(SingleData) == 1:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1])
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1], )

    elif len(SingleData) == 2:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1])
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1])

    elif len(SingleData) == 3:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1], )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1], )
    elif len(SingleData) == 4:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1],
                            word4=SingleData[3][0], frequency4=SingleData[3][1], )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1],
                                          WordFrequency.word4 == SingleData[3][0],
                                          WordFrequency.frequency4 == SingleData[3][1], )

    elif len(SingleData) == 5:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1],
                            word4=SingleData[3][0], frequency4=SingleData[3][1],
                            word5=SingleData[4][0], frequency5=SingleData[4][1], )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1],
                                          WordFrequency.word4 == SingleData[3][0],
                                          WordFrequency.frequency4 == SingleData[3][1],
                                          WordFrequency.word5 == SingleData[4][0],
                                          WordFrequency.frequency5 == SingleData[4][1], )

    elif len(SingleData) == 6:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1],
                            word4=SingleData[3][0], frequency4=SingleData[3][1],
                            word5=SingleData[4][0], frequency5=SingleData[4][1],
                            word6=SingleData[5][0], frequency6=SingleData[5][1],
                            )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1],
                                          WordFrequency.word4 == SingleData[3][0],
                                          WordFrequency.frequency4 == SingleData[3][1],
                                          WordFrequency.word5 == SingleData[4][0],
                                          WordFrequency.frequency5 == SingleData[4][1],
                                          WordFrequency.word6 == SingleData[5][0],
                                          WordFrequency.frequency6 == SingleData[5][1],
                                          )

    elif len(SingleData) == 7:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1],
                            word4=SingleData[3][0], frequency4=SingleData[3][1],
                            word5=SingleData[4][0], frequency5=SingleData[4][1],
                            word6=SingleData[5][0], frequency6=SingleData[5][1],
                            word7=SingleData[6][0], frequency7=SingleData[6][1],
                            )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1],
                                          WordFrequency.word4 == SingleData[3][0],
                                          WordFrequency.frequency4 == SingleData[3][1],
                                          WordFrequency.word5 == SingleData[4][0],
                                          WordFrequency.frequency5 == SingleData[4][1],
                                          WordFrequency.word6 == SingleData[5][0],
                                          WordFrequency.frequency6 == SingleData[5][1],
                                          WordFrequency.word7 == SingleData[6][0],
                                          WordFrequency.frequency7 == SingleData[6][1],
                                          )

    elif len(SingleData) == 8:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1],
                            word4=SingleData[3][0], frequency4=SingleData[3][1],
                            word5=SingleData[4][0], frequency5=SingleData[4][1],
                            word6=SingleData[5][0], frequency6=SingleData[5][1],
                            word7=SingleData[6][0], frequency7=SingleData[6][1],
                            word8=SingleData[7][0], frequency8=SingleData[7][1],
                            )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1],
                                          WordFrequency.word4 == SingleData[3][0],
                                          WordFrequency.frequency4 == SingleData[3][1],
                                          WordFrequency.word5 == SingleData[4][0],
                                          WordFrequency.frequency5 == SingleData[4][1],
                                          WordFrequency.word6 == SingleData[5][0],
                                          WordFrequency.frequency6 == SingleData[5][1],
                                          WordFrequency.word7 == SingleData[6][0],
                                          WordFrequency.frequency7 == SingleData[6][1],
                                          WordFrequency.word8 == SingleData[7][0],
                                          WordFrequency.frequency8 == SingleData[7][1],
                                          )

    elif len(SingleData) == 9:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1],
                            word4=SingleData[3][0], frequency4=SingleData[3][1],
                            word5=SingleData[4][0], frequency5=SingleData[4][1],
                            word6=SingleData[5][0], frequency6=SingleData[5][1],
                            word7=SingleData[6][0], frequency7=SingleData[6][1],
                            word8=SingleData[7][0], frequency8=SingleData[7][1],
                            word9=SingleData[8][0], frequency9=SingleData[8][1],
                            )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1],
                                          WordFrequency.word4 == SingleData[3][0],
                                          WordFrequency.frequency4 == SingleData[3][1],
                                          WordFrequency.word5 == SingleData[4][0],
                                          WordFrequency.frequency5 == SingleData[4][1],
                                          WordFrequency.word6 == SingleData[5][0],
                                          WordFrequency.frequency6 == SingleData[5][1],
                                          WordFrequency.word7 == SingleData[6][0],
                                          WordFrequency.frequency7 == SingleData[6][1],
                                          WordFrequency.word8 == SingleData[7][0],
                                          WordFrequency.frequency8 == SingleData[7][1],
                                          WordFrequency.word9 == SingleData[8][0],
                                          WordFrequency.frequency9 == SingleData[8][1],
                                          )

    elif len(SingleData) == 10:
        sig = WordFrequency(word1=SingleData[0][0], frequency1=SingleData[0][1],
                            word2=SingleData[1][0], frequency2=SingleData[1][1],
                            word3=SingleData[2][0], frequency3=SingleData[2][1],
                            word4=SingleData[3][0], frequency4=SingleData[3][1],
                            word5=SingleData[4][0], frequency5=SingleData[4][1],
                            word6=SingleData[5][0], frequency6=SingleData[5][1],
                            word7=SingleData[6][0], frequency7=SingleData[6][1],
                            word8=SingleData[7][0], frequency8=SingleData[7][1],
                            word9=SingleData[8][0], frequency9=SingleData[8][1],
                            word10=SingleData[9][0], frequency10=SingleData[9][1],
                            )
        sign = WordFrequency.query.filter(WordFrequency.word1 == SingleData[0][0],
                                          WordFrequency.frequency1 == SingleData[0][1],
                                          WordFrequency.word2 == SingleData[1][0],
                                          WordFrequency.frequency2 == SingleData[1][1],
                                          WordFrequency.word3 == SingleData[2][0],
                                          WordFrequency.frequency3 == SingleData[2][1],
                                          WordFrequency.word4 == SingleData[3][0],
                                          WordFrequency.frequency4 == SingleData[3][1],
                                          WordFrequency.word5 == SingleData[4][0],
                                          WordFrequency.frequency5 == SingleData[4][1],
                                          WordFrequency.word6 == SingleData[5][0],
                                          WordFrequency.frequency6 == SingleData[5][1],
                                          WordFrequency.word7 == SingleData[6][0],
                                          WordFrequency.frequency7 == SingleData[6][1],
                                          WordFrequency.word8 == SingleData[7][0],
                                          WordFrequency.frequency8 == SingleData[7][1],
                                          WordFrequency.word9 == SingleData[8][0],
                                          WordFrequency.frequency9 == SingleData[8][1],
                                          WordFrequency.word10 == SingleData[9][0],
                                          WordFrequency.frequency10 == SingleData[9][1],
                                          )

    db.session.add(sig)
    db.session.commit()
    for i in sign:
        return i.id


def AddStats(fileID, kind, number, avg, contentID, wordID):
    """

    :param fileID:  数据库的文件id
    :param kind: 识别模型
    :param number:  共识别文件
    :param avg:  平均识别率
    :param contentID: 最高记录即内容id
    :param wordID: 单词id
    :return:
    """
    sta = Statistical(file_id=fileID, kind=kind, number=number, avg=avg, ContentTop=contentID, frequency_id=wordID)
    db.session.add(sta)
    db.session.commit()


def FindContents(ContentLs):
    """
    查找最高纪录在内容表的id
    :param ContentLs:  需要保存数据库的识别内容列表
    :return:  返回识别内容在数据库的id
    """
    if len(list(ContentLs[0].values())) == 1:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0])

    elif len(list(ContentLs[0].values())) == 2:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1])

    elif len(list(ContentLs[0].values())) == 3:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2])

    elif len(list(ContentLs[0].values())) == 4:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3])

    elif len(list(ContentLs[0].values())) == 5:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4], )

    elif len(list(ContentLs[0].values())) == 6:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5], )

    elif len(list(ContentLs[0].values())) == 7:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6], )

    elif len(list(ContentLs[0].values())) == 8:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6],
                                    Content.content8 == list(ContentLs[0].values())[7], )

    elif len(list(ContentLs[0].values())) == 9:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6],
                                    Content.content8 == list(ContentLs[0].values())[7],
                                    Content.content9 == list(ContentLs[0].values())[8], )

    elif len(list(ContentLs[0].values())) == 10:
        sign = Content.query.filter(Content.content1 == list(ContentLs[0].values())[0],
                                    Content.content2 == list(ContentLs[0].values())[1],
                                    Content.content3 == list(ContentLs[0].values())[2],
                                    Content.content4 == list(ContentLs[0].values())[3],
                                    Content.content5 == list(ContentLs[0].values())[4],
                                    Content.content6 == list(ContentLs[0].values())[5],
                                    Content.content7 == list(ContentLs[0].values())[6],
                                    Content.content8 == list(ContentLs[0].values())[7],
                                    Content.content9 == list(ContentLs[0].values())[8],
                                    Content.content10 == list(ContentLs[0].values())[9],
                                    )

    for i in sign:
        return i.id


def FindUser(username, password=None):
    user = User.query.get(username)
    return user


def ShowFiles():
    """

    :return:  返回数据库所有识别文件2
    """
    f = File.query.all()  # 返回列表类型
    for i in f:
        new_ls = []
        ls = [i.file1, i.file2, i.file3, i.file4, i.file5, i.file6, i.file7, i.file8, i.file9, i.file10]
        for l in ls:
            if l:
                new_ls.append(l)
        flash((i.id, new_ls))
    return len(f)


def FindFiles(fileID):
    """

    :param fileID: 通过文件fi找在文件表中的识别文件
    :return:  返回识别文件
    """
    f = File.query.get(fileID)
    return f


def FindTop_content(TopID):
    """

    :param TopID: 通过最高纪录id找在内容表中的识别内容
    :return:  返回识别内容
    """
    c = Content.query.get(TopID)
    ls = ToNone(
        [c.content1, c.content2, c.content3, c.content4, c.content5, c.content6, c.content7, c.content8, c.content9,
         c.content10])
    return ls


def Find_result(TopID):
    """

    :param TopID: 通过最高纪录id找在结果表中的识别内容
    :return: 返回识别结果
    """
    r = Result.query.get(TopID)
    return r


def Find_word(FrequencyID):
    """

    :param FrequencyID: 通过频率id找在频率表中的对应内容
    :return: 返回单词频率
    """
    temp_ls = []
    w = WordFrequency.query.get(FrequencyID)
    ls = [(w.word1, w.frequency1), (w.word2, w.frequency2), (w.word3, w.frequency3), (w.word4, w.frequency4),
          (w.word5, w.frequency5), (w.word6, w.frequency6), (w.word7, w.frequency7), (w.word8, w.frequency8),
          (w.word9, w.frequency9), (w.word10, w.frequency10), ]
    for i in ls:
        if i[0] and i[1]:
            temp_ls.append(i)
    return temp_ls

