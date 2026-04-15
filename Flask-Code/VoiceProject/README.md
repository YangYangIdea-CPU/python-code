# 程序环境搭建与使用

## 总体

程序是由python flask框架和MySQL5.7数据库完成的。由pycharm集成开发环境完成编写

因此运行程序的前提条件

* python：推荐使用anaconda，方便对环境管理
* MySQL：应该任意版本都可以
* pycharm：python最好用的集成开发环境之一，

## 环境搭建

### python环境搭建

前提已经下载好Anaconda3

* 方法一

  打开Anaconda的命令行，进入项目的根目录，使用导入环境命令，将环境导入到Anaconda 

  ```
  conda env create -f environment.yml
  ```

* 方法二：

* 打开Anaconda的命令行，Anaconda Prompt 创建一个环境voice

  ```
  conda create -n voice python=3.9
  ```

  激活环境，

  ```
  conda activate voice
  ```

  进入项目根目录，用pip执行导入第三方库导入模块

  ```
  pip install -r requirements.txt
  ```

### MySQL环境搭建

前提已经下载好mysql数据库

这里只需要创建一个数据库`voice_project`

```mysql
CREATE DATABASE voice_project CHARSET=utf8;
```

## 使用

### 打开项目

用pycharm打开项目根目录

![image-20230214104845810](E:\yang\Desktop\专业\PythonCode\Project\VoiceProject\VoiceProject V2\img\image-20230214104845810.png)

配置项目的开发环境

![image-20230214105205714](E:\yang\Desktop\专业\PythonCode\Project\VoiceProject\VoiceProject V2\img\image-20230214105205714.png)

### 修改代码  

修改两处代码

* `app.py`

  修改`app.py`文件，

  文件位置在项目根目录

  修改代码第19行，配置数据库地址

  ```python
  app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:000000@127.0.0.1/voice_project'
  ```

  修改格式是

  ```python
  app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://s'j'k用户名:密码@数据库地址/voice_project'
  ```

* `dbConfig.py`

  修改`dbConfig.py`文件，数据库配置

  文件位置在项目根目录下的ProjectedTools文件夹里面`VoiceProject V2\ProjectTools\dbConfig.py`

  修改第5行，配置数据库地址

  ```python
  app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:000000@127.0.0.1/voice_project'
  ```

  与修改`app.py`文件一样，配置好自己的数据库。

* 登录用户名和密码（可以不设置）

  默认

  * 用户名：admin
  * 密码：00000

  修改用户名和密码也在`dbConfig.py`文件里面，第112行

  ```python
  user = User(username='admin', password='00000')
  ```

  设置自己的用户名和密码

### 运行

* 第一步：创建数据表

  创建数据表的代码文件是`dbConfig.py`，在文件根目录  `VoiceProject V2\ProjectTools\dbConfig.py`

  打开Anaconda的命令行，cd到这个目录

  ![image-20230214132825611](E:\yang\Desktop\专业\PythonCode\Project\VoiceProject\VoiceProject V2\img\image-20230214132825611.png)

  执行python命令

  ```
  python .\dbConfig.py
  ```

  数据表创建完成，如果需要清空数据表中的内容（历史记录）同样运行这条命令

* 运行程序

  运行根目录下`app.py`主程序，本机IP地址：http://127.0.0.1:5000/

  打开网页！

### 运行wenet demo

1. 创建Linux虚拟机，推荐乌班图系统

2. 在Linux系统里面下载docker

3. 执行这四条代码

   ![image-20230214134916423](E:\yang\Desktop\专业\PythonCode\Project\VoiceProject\VoiceProject V2\img\image-20230214134916423.png)

   ```
   wget https://wenet-1256283475.cos.ap-shanghai.myqcloud.com/models/aishell2/20210618_u2pp_conformer_libtorch.tar.gz
   tar -xf 20210618_u2pp_conformer_libtorch.tar.gz
   model_dir=$PWD/20210618_u2pp_conformer_libtorch
   docker run --rm -it -p 10086:10086 -v $model_dir:/home/wenet/model wenetorg/wenet-mini:latest bash /home/run.sh
   ```

   用管理员执行。

4. ![image-20230214134413770](E:\yang\Desktop\专业\PythonCode\Project\VoiceProject\VoiceProject V2\img\image-20230214134413770.png)

   输入虚拟机IP地址，`ws://虚拟机ip地址:10086`，开始识别

## 网页截图

![image-20260415194010728](README.assets/image-20260415194010728.png)

![image-20260415194118873](README.assets/image-20260415194118873.png)

![image-20260415194142903](README.assets/image-20260415194142903.png)

![image-20260415194229355](README.assets/image-20260415194229355.png)

