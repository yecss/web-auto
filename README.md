# web-auto

一个轻量级 Web 自动化测试框架，基于 `Pytest + Playwright + Allure + YAML + Loguru` 搭建，当前已提供本地 `JPress` 后台登录页的示例用例。

项目目标很明确：

- 结构简单，容易上手
- 分层清晰，便于维护
- 能直接扩展更多页面和测试用例

## 1. 技术栈

- `Pytest`：测试执行与断言
- `Playwright`：浏览器自动化
- `Allure`：测试报告
- `PyYAML`：配置和测试数据管理
- `Loguru`：运行日志输出

## 2. 项目结构

```text
web-auto/
├── cases/                      # 测试用例
│   └── login/
│       ├── test_login_fail.py
│       └── test_login_success.py
├── config/                     # 配置文件
│   └── config.yaml
├── data/                       # 测试数据
│   └── login.yaml
├── docs/                       # 设计文档与计划文档
├── logs/                       # 运行日志
├── pages/                      # 页面对象
│   ├── base_page.py
│   └── login_page.py
├── reports/                    # 测试报告与截图
│   ├── allure-report/
│   ├── allure-results/
│   └── screenshots/
├── utils/                      # 工具类
│   ├── common.py
│   ├── driver.py
│   ├── logger.py
│   ├── screenshot.py
│   ├── wait.py
│   └── yaml_util.py
├── conftest.py                 # 公共 fixtures
├── pytest.ini                  # pytest 配置
├── requirements.txt            # Python 依赖
└── 架构方案.md
```

## 3. 架构说明

本项目采用轻量三层结构：

```text
Case -> Page -> Driver
```

说明如下：

- `cases/`
  - 负责测试场景、断言和业务流程组合
- `pages/`
  - 负责页面元素和页面行为封装
- `utils/driver.py`
  - 负责浏览器、上下文和页面实例的创建与关闭

这样设计的目的，是避免为小型自动化项目引入过多层级，比如 `Repository`、`Service`、复杂 DDD 分层等。对于个人维护或小团队项目，当前这种结构更直接，也更容易扩展。

## 4. 当前已实现内容

当前已经实现：

- Playwright 浏览器驱动封装
- YAML 配置读取
- 日志输出
- 登录页 Page Object
- 后台登录失败用例
- 后台登录成功用例骨架
- Allure 报告目录约定

登录页地址：

```text
http://localhost:8080/admin/login
```

当前登录页使用的关键选择器如下：

- 用户名输入框：`input[name="user"]`
- 密码输入框：`input[name="pwd"]`
- 登录按钮：`button[type="submit"]`

## 5. 环境准备

建议环境：

- Python `3.10+`
- 本地已启动目标站点
- 可访问 `http://localhost:8080/admin/login`

你本地当前示例依赖这个地址可用，否则登录用例无法执行。

## 6. 安装依赖

安装 Python 依赖：

```bash
pip install -r requirements.txt
```

安装 Playwright 浏览器：

```bash
playwright install chromium
```

## 7. 配置说明

编辑 [config/config.yaml](C:\Users\yecss\Downloads\web-auto\config\config.yaml)：

```yaml
base_url: "http://localhost:8080"
admin_login_url: "http://localhost:8080/admin/login"
success_path: "/admin/index"
browser: "chromium"
headless: false
timeout: 10000
viewport:
  width: 1440
  height: 900
valid_username: ""
valid_password: ""
```

字段说明：

- `base_url`：站点基础地址
- `admin_login_url`：后台登录页地址
- `success_path`：登录成功后跳转路径
- `browser`：浏览器类型，当前默认 `chromium`
- `headless`：是否无头运行
- `timeout`：默认等待超时时间，单位毫秒
- `valid_username`：有效登录账号
- `valid_password`：有效登录密码

注意：

- 如果 `valid_username` 和 `valid_password` 为空，成功登录用例会自动跳过
- 失败登录用例不依赖真实账号，可以直接运行

## 8. 测试数据说明

[data/login.yaml](C:\Users\yecss\Downloads\web-auto\data\login.yaml) 当前保存失败登录测试数据：

```yaml
fail:
  username: "wrong_user"
  password: "wrong_password"
```

这个文件适合存放：

- 错误账号密码
- 边界输入数据
- 特殊字符测试数据
- 不同业务场景的表单数据

## 9. 运行测试

运行全部测试：

```bash
pytest
```

只运行登录模块：

```bash
pytest cases/login -v
```

只运行失败登录用例：

```bash
pytest cases/login/test_login_fail.py -v
```

只运行成功登录用例：

```bash
pytest cases/login/test_login_success.py -v
```

## 10. 查看测试报告

Pytest 运行后，Allure 原始结果会输出到：

```text
reports/allure-results/
```

本地直接查看报告：

```bash
allure serve reports/allure-results
```

生成静态报告：

```bash
allure generate reports/allure-results -o reports/allure-report --clean
```

## 11. 日志与截图

运行日志输出到：

```text
logs/run.log
```

截图目录预留在：

```text
reports/screenshots/
```

后续如果你要在失败时自动截图，可以直接复用：

- `pages/base_page.py` 中的 `screenshot()`
- `utils/screenshot.py` 中的路径生成工具

## 12. 如何扩展新页面

新增页面时，建议按这个步骤做：

1. 在 `pages/` 下新增页面对象文件
2. 定义页面元素选择器
3. 封装页面操作方法
4. 在 `cases/` 下按业务模块创建测试目录
5. 在 `data/` 下增加对应 YAML 数据文件

例如新增用户管理页面：

```text
pages/user_page.py
cases/user/test_create_user.py
data/user.yaml
```

页面对象建议保持这种风格：

```python
class UserPage(BasePage):
    add_button = "button.add-user"

    def click_add_user(self):
        self.click(self.add_button)
```

不要把过多业务逻辑塞进 `conftest.py`，公共 fixture 和页面操作要分开。

## 13. 如何扩展新用例

新增测试用例时，建议遵守下面的原则：

- 一个用例只验证一个核心场景
- 用例文件按业务模块分类
- 测试数据尽量放到 YAML 中
- 页面操作写到 Page Object，不要直接在测试里堆 selector

例如：

```python
def test_login_fail(login_page, login_data):
    fail_data = login_data["fail"]
    login_page.open()
    login_page.login(fail_data["username"], fail_data["password"])
    login_page.assert_stay_on_login()
```

## 14. 当前示例说明

### 失败登录用例

文件：

- [cases/login/test_login_fail.py](C:\Users\yecss\Downloads\web-auto\cases\login\test_login_fail.py)

行为：

- 打开后台登录页
- 输入错误账号密码
- 点击登录
- 断言页面仍停留在登录页

### 成功登录用例

文件：

- [cases/login/test_login_success.py](C:\Users\yecss\Downloads\web-auto\cases\login\test_login_success.py)

行为：

- 从配置文件读取真实账号密码
- 登录成功后断言跳转到 `/admin/index`

前提：

- 你必须在 [config/config.yaml](C:\Users\yecss\Downloads\web-auto\config\config.yaml) 中填写有效账号密码

## 15. 常见问题

### 1. 为什么成功登录用例被跳过？

因为 [config/config.yaml](C:\Users\yecss\Downloads\web-auto\config\config.yaml) 里的：

```yaml
valid_username: ""
valid_password: ""
```

还没有填真实账号密码。

### 2. 为什么 Playwright 启动失败？

通常是没有安装浏览器，执行：

```bash
playwright install chromium
```

### 3. 为什么访问不到登录页？

先确认本地服务已经启动，并且你能在浏览器中打开：

```text
http://localhost:8080/admin/login
```

### 4. 为什么不继续拆 Repository / Service 层？

因为当前项目规模不需要。自动化框架最大的风险之一不是太简单，而是太复杂。当前结构已经足够支持后续继续扩展 `login`、`order`、`user` 等模块。

## 16. 后续建议

这个项目下一步比较自然的扩展方向有：

1. 给成功登录补充“URL + 页面元素”双重断言
2. 增加失败自动截图
3. 增加登录态复用，减少重复登录
4. 按业务继续扩展 `user`、`order` 等模块
