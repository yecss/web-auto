---
name: "web-test-generator"
description: "通过MCP工具查看页面结构，智能分析页面元素和功能，自动生成Playwright页面对象和测试用例。当用户提供URL要求编写测试用例、生成自动化测试代码或添加页面测试时调用。"
---

# Web Test Generator

## 核心思路

提供一个URL → 用MCP工具看页面 → 智能分析页面结构和功能 → 根据实际看到的内容生成对应的页面对象和测试用例。

**不是套用固定模板，而是看到什么写什么。**

## 前置条件

项目需具备 Playwright + pytest 基础框架结构：
```
project/
├── pages/          # 页面对象目录
├── cases/          # 测试用例目录
├── conftest.py     # pytest fixture 配置
├── config/         # 配置文件
└── utils/          # 工具类
```

如果项目结构不同，先调整适配。

## 执行流程

### 第一步：查看目标页面

导航到目标页面并获取页面结构：

```
mcp_streamable-mcp-server_chrome_navigate(url="<目标URL>")
mcp_streamable-mcp-server_chrome_read_page()
```

**关键**：仔细分析返回的页面结构树，理解：
- 这是什么类型的页面？（登录页、列表页、表单页、仪表盘、设置页...）
- 页面有哪些核心功能区域？
- 有哪些可交互元素？（按钮、输入框、下拉框、链接...）
- 有哪些需要验证的状态？（表格数据、表单字段、提示信息...）

不要预设页面一定有什么元素，根据实际返回内容来判断。

### 第二步：分析页面结构

根据页面结构树的返回内容，提取以下信息：

**元素识别原则**：
- 有 `button` 角色 → 生成按钮相关测试
- 有 `textbox`/`input` 角色 → 生成输入验证测试
- 有 `table`/`grid` → 生成数据展示/分页/排序测试
- 有 `link` → 生成链接跳转测试
- 有 `menu`/`navigation` → 生成导航测试
- 有 `dialog`/`modal` → 生成弹窗交互测试
- 有 `form` → 生成表单提交/验证测试
- 有 `list`/`listitem` → 生成列表项测试
- 有 `checkbox`/`radio` → 生成选择器测试

**动态分类**：根据页面实际包含的元素类型，决定测试用例的分类，而不是套用固定的"基础/导航/面板"分类。

### 第三步：创建页面对象

在 `pages/` 目录下创建 `<page_name>_page.py`：

```python
from __future__ import annotations

from pages.base_page import BasePage


class <PageName>Page(BasePage):
    # 根据实际看到的元素写选择器
    # 按功能区域分组，加注释说明

    def __init__(self, page, config: dict):
        super().__init__(page=page, timeout=config.get("timeout", 10000))
        self.config = config
        self.page_url = "<完整URL或从config读取>"

    def open(self) -> None:
        self.goto(self.page_url)
        # 等待页面关键元素出现
        self.wait_visible(<关键元素选择器>)

    def assert_page_loaded(self) -> None:
        assert "<页面标识路径>" in self.page.url
        self.wait_visible(<关键元素选择器>)

    # 根据页面功能添加业务方法
    # 例如：fill_form(), submit(), search(), filter() 等
```

**页面对象编写原则**：
- 只提取页面上**实际存在**的元素
- 不要添加页面上没有的元素
- 选择器尽量简洁、稳定
- 业务方法按需添加，不要写空方法

### 第四步：注册Fixture

在 `conftest.py` 中添加：

```python
from pages.<page_name>_page import <PageName>Page

@pytest.fixture
def <page_name>_page(page, config_data: dict) -> <PageName>Page:
    return <PageName>Page(page=page, config=config_data)
```

### 第五步：创建测试用例

在 `cases/` 目录下创建 `<page_name>/` 目录，**根据页面实际功能**创建对应的测试文件。

**测试分类是动态的**，以下是一些常见场景的参考：

#### 场景A：表单页面（有输入框、提交按钮）
```
test_<page_name>_form.py      - 表单填写、提交、验证
test_<page_name>_validation.py - 表单验证（空值、格式、长度）
```

#### 场景B：列表页面（有表格、分页、筛选）
```
test_<page_name>_list.py       - 列表数据展示
test_<page_name>_filter.py     - 筛选/搜索功能
test_<page_name>_pagination.py - 分页功能
test_<page_name>_sort.py       - 排序功能
```

#### 场景C：仪表盘页面（有面板、图表、统计）
```
test_<page_name>_dashboard.py  - 面板加载、数据展示
test_<page_name>_widgets.py    - 各个widget/区块
test_<page_name>_filters.py    - 日期筛选等
```

#### 场景D：设置页面（有配置项、开关、保存）
```
test_<page_name>_settings.py   - 设置项加载
test_<page_name>_update.py     - 设置修改、保存
test_<page_name>_reset.py      - 重置功能
```

#### 场景E：登录/认证页面
```
test_<page_name>_success.py    - 登录成功
test_<page_name>_fail.py       - 登录失败
test_<page_name>_validation.py - 输入验证
test_<page_name>_security.py   - 安全测试
```

**每个测试文件的内容也是根据页面实际元素来写**，不要套用模板。

#### 测试用例编写参考

```python
import allure

# 页面加载
@allure.title("页面应正确加载")
def test_<page_name>_loads(<page_name>_page):
    <page_name>_page.open()
    <page_name>_page.assert_page_loaded()

# URL验证
@allure.title("页面URL应正确")
def test_<page_name>_url(<page_name>_page):
    <page_name>_page.open()
    assert "<path>" in <page_name>_page.page.url

# 元素可见性 - 根据实际页面元素写
@allure.title("页面应显示<具体元素描述>")
def test_<element>_visible(<page_name>_page):
    <page_name>_page.open()
    assert <page_name>_page.page.is_visible(<page_name>_page.<element_selector>)

# 交互操作 - 根据实际功能写
@allure.title("点击<按钮>应执行<操作>")
def test_click_<button>(<page_name>_page):
    <page_name>_page.open()
    <page_name>_page.click(<page_name>_page.<button_selector>)
    # 根据预期结果写断言

# 表单输入 - 根据实际表单写
@allure.title("<字段>为空时提交应<预期结果>")
def test_<field>_empty_submit(<page_name>_page):
    <page_name>_page.open()
    <page_name>_page.fill(<page_name>_page.<field_selector>, "")
    <page_name>_page.click(<page_name>_page.<submit_selector>)
    # 断言
```

## 命名规范

| 类型 | 规范 | 示例 |
|------|------|------|
| 页面对象文件 | `<page_name>_page.py` | `user_list_page.py` |
| 页面对象类 | `<PageName>Page` | `UserListPage` |
| Fixture名称 | `<page_name>_page` | `user_list_page` |
| 测试目录 | `cases/<page_name>/` | `cases/user_list/` |
| 测试文件 | `test_<page_name>_<module>.py` | `test_user_list_filter.py` |
| 测试函数 | `test_<action>_<target>` | `test_search_by_name` |

## 选择器编写建议

1. **优先使用语义化选择器**：`#id`, `[name="xxx"]`, 角色类型
2. **文本选择器**：`text='文本内容'`
3. **XPath选择器**：`xpath=//h1[contains(text(), '文本')]`
4. **组合选择器**：`a[href*='keyword']`
5. **避免脆弱选择器**：避免使用绝对路径或动态生成的class

## 测试用例编写原则

1. **单一职责**：每个测试只验证一个功能点
2. **独立运行**：测试之间不依赖执行顺序
3. **清晰描述**：使用`@allure.title`提供中文描述
4. **适当断言**：验证关键状态而非所有细节
5. **容错处理**：对后端行为不确定的场景使用`pytest.skip`
6. **基于实际页面**：只测试页面上实际存在的元素和功能

## 注意事项

- 不要预设页面有什么，**看到什么写什么**
- 页面对象中只放页面上实际存在的元素
- 测试文件按需创建，页面没有的功能不要写测试
- fixture作用域默认为function，需要session级别的单独声明
- 测试用例数量不在多，在于覆盖核心功能
- 如果页面元素依赖登录态，测试中需处理登录流程
