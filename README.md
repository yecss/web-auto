# web-auto

基于 `Pytest + Playwright + Allure + YAML + Loguru` 的轻量级 Web UI 自动化测试项目，当前以本地 `JPress` 站点为演示对象，已经覆盖：

- 后台登录
- 后台首页基础校验
- 文章详情页基础校验
- 评论区基础交互校验
- 失败自动截图并附加到 Allure

项目目标很直接：结构清晰、容易上手、方便继续扩展业务页面和测试用例。

## 技术栈

- `Pytest`：测试组织、执行与断言
- `Playwright`：浏览器自动化
- `Allure`：测试报告
- `PyYAML`：配置和测试数据管理
- `Loguru`：日志输出

## 项目结构

```text
web-auto/
├── cases/                       # 测试用例
│   ├── admin_index/
│   ├── article_detail/
│   └── login/
├── config/
│   └── config.yaml              # 运行配置
├── data/
│   └── login.yaml               # 登录相关测试数据
├── docs/                        # 文档目录
├── logs/
│   └── run.log                  # 运行日志
├── pages/                       # Page Object
│   ├── admin_index_page.py
│   ├── article_detail_page.py
│   ├── base_page.py
│   └── login_page.py
├── reports/
│   ├── allure-report/           # Allure 静态报告
│   ├── allure-results/          # Allure 原始结果
│   └── screenshots/             # 失败截图
├── utils/                       # 工具层
│   ├── driver.py
│   ├── logger.py
│   ├── screenshot.py
│   └── yaml_util.py
├── conftest.py                  # 公共 fixtures 与失败截图钩子
├── pytest.ini                   # Pytest 配置
├── requirements.txt             # 依赖列表
└── 架构方案.md
```

## 架构说明

项目采用轻量三层结构：

```text
Case -> Page -> Driver
```

- `cases/` 负责业务场景和断言
- `pages/` 负责页面元素与页面行为封装
- `utils/driver.py` 负责浏览器、上下文和页面实例生命周期

这个结构适合当前规模的自动化项目，避免过度设计，同时保留继续扩展模块的空间。

## 当前已实现能力

### 1. 登录模块

- 失败登录校验
- 成功登录校验
- 成功登录用例从配置文件读取账号密码

相关文件：

- [cases/login/test_login_fail.py](/C:/Users/yecss/Downloads/web-auto/cases/login/test_login_fail.py)
- [cases/login/test_login_success.py](/C:/Users/yecss/Downloads/web-auto/cases/login/test_login_success.py)
- [pages/login_page.py](/C:/Users/yecss/Downloads/web-auto/pages/login_page.py)

### 2. 后台首页模块

已覆盖后台首页是否加载、URL、标题、面包屑、品牌标识、页脚版权和版本号等基础校验。

相关文件：

- [cases/admin_index/test_admin_index_basic.py](/C:/Users/yecss/Downloads/web-auto/cases/admin_index/test_admin_index_basic.py)
- [pages/admin_index_page.py](/C:/Users/yecss/Downloads/web-auto/pages/admin_index_page.py)

### 3. 文章详情模块

已覆盖文章详情页加载、标题、发布日期、摘要、站点介绍，以及评论表单、评论输入框、验证码输入框、提交按钮等交互基础校验。

相关文件：

- [cases/article_detail/test_article_detail_basic.py](/C:/Users/yecss/Downloads/web-auto/cases/article_detail/test_article_detail_basic.py)
- [cases/article_detail/test_article_detail_comment.py](/C:/Users/yecss/Downloads/web-auto/cases/article_detail/test_article_detail_comment.py)
- [pages/article_detail_page.py](/C:/Users/yecss/Downloads/web-auto/pages/article_detail_page.py)

### 4. 公共能力

- Playwright 浏览器驱动封装
- YAML 配置加载
- Loguru 日志输出
- Pytest fixture 管理页面对象
- 失败自动截图
- Allure 附件集成

相关文件：

- [conftest.py](/C:/Users/yecss/Downloads/web-auto/conftest.py)
- [utils/driver.py](/C:/Users/yecss/Downloads/web-auto/utils/driver.py)
- [utils/logger.py](/C:/Users/yecss/Downloads/web-auto/utils/logger.py)
- [utils/screenshot.py](/C:/Users/yecss/Downloads/web-auto/utils/screenshot.py)
- [utils/yaml_util.py](/C:/Users/yecss/Downloads/web-auto/utils/yaml_util.py)

## 运行环境

建议环境：

- Python `3.10+`
- 本地已启动目标站点
- 可访问 `http://localhost:8080`

当前示例默认依赖以下页面可用：

- 后台登录页：`http://localhost:8080/admin/login`
- 后台首页：`http://localhost:8080/admin/index`
- 文章详情页：`http://localhost:8080/article/1`

## 安装依赖

```bash
pip install -r requirements.txt
playwright install chromium
```

## 配置说明

编辑 [config/config.yaml](/C:/Users/yecss/Downloads/web-auto/config/config.yaml)：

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
valid_username: "admin"
valid_password: "admin123"
```

字段说明：

- `base_url`：站点基础地址
- `admin_login_url`：后台登录页地址
- `success_path`：登录成功后的目标路径
- `browser`：浏览器类型，当前默认 `chromium`
- `headless`：是否无头运行
- `timeout`：默认等待超时时间，单位毫秒
- `viewport`：浏览器窗口尺寸
- `valid_username`：成功登录测试使用的用户名
- `valid_password`：成功登录测试使用的密码

说明：

- 如果 `valid_username` 或 `valid_password` 为空，成功登录相关用例会被 `skip`
- 失败登录用例不依赖真实账号

## 测试数据说明

[data/login.yaml](/C:/Users/yecss/Downloads/web-auto/data/login.yaml) 当前包含：

- 失败登录数据
- SQL 注入测试载荷
- XSS 测试载荷
- 边界输入数据

示例：

```yaml
fail:
  username: "wrong_user"
  password: "wrong_password"
```

## 运行测试

运行全部测试：

```bash
pytest
```

运行登录模块：

```bash
pytest cases/login -v
```

运行后台首页模块：

```bash
pytest cases/admin_index -v
```

运行文章详情模块：

```bash
pytest cases/article_detail -v
```

运行单个用例文件：

```bash
pytest cases/login/test_login_fail.py -v
pytest cases/article_detail/test_article_detail_comment.py -v
```

`pytest.ini` 当前默认附带：

```ini
[pytest]
testpaths = cases
python_files = test_*.py
addopts = -v --alluredir=reports/allure-results
```

## 查看报告

测试执行后，Allure 原始结果输出到：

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

## 日志与截图

运行日志输出到：

```text
logs/run.log
```

失败截图输出到：

```text
reports/screenshots/
```

当测试在执行阶段失败时，`conftest.py` 中的 `pytest_runtest_makereport` 会：

- 自动截图
- 把截图作为 PNG 附加到 Allure 报告

## 扩展方式

### 新增页面对象

建议步骤：

1. 在 `pages/` 下新增页面对象文件
2. 定义选择器
3. 封装页面操作和断言方法
4. 如有需要，在 `conftest.py` 中增加 fixture

示例：

```python
class UserPage(BasePage):
    add_button = "button.add-user"

    def click_add_user(self):
        self.click(self.add_button)
```

### 新增测试用例

建议原则：

- 一个用例聚焦一个核心验证点
- 测试逻辑放在 `cases/`
- 页面操作放在 `pages/`
- 测试数据尽量放到 `data/`

示例：

```python
def test_login_fail(login_page, login_data):
    fail_data = login_data["fail"]
    login_page.open()
    login_page.login(fail_data["username"], fail_data["password"])
    login_page.assert_stay_on_login()
```

## 常见问题

### 成功登录用例为什么被跳过

通常是因为 [config/config.yaml](/C:/Users/yecss/Downloads/web-auto/config/config.yaml) 中未配置：

```yaml
valid_username: ""
valid_password: ""
```

当前仓库里的默认值已经填写为：

```yaml
valid_username: "admin"
valid_password: "admin123"
```

如果本地站点账号不同，需要改成你自己的有效账号。

### Playwright 启动失败怎么办

通常是浏览器未安装，执行：

```bash
playwright install chromium
```

### 页面打不开怎么办

先确认本地目标站点已经启动，并且你能在浏览器中访问：

- `http://localhost:8080/admin/login`
- `http://localhost:8080/admin/index`
- `http://localhost:8080/article/1`

### 为什么不继续加更多分层

当前项目规模不需要 `Repository`、`Service` 之类的额外层。对 UI 自动化项目来说，过度抽象通常比结构简单更容易拖慢维护效率。

## 后续建议

比较自然的下一步包括：

1. 把 `data/login.yaml` 里的安全与边界数据接入参数化测试
2. 为后台首页菜单和筛选器补充更细的交互断言
3. 为文章评论提交流程补充更完整的异常提示断言
4. 增加更稳定的通用等待和公共断言工具
