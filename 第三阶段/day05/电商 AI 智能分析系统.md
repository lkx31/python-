

# 1 电商 AI 智能分析系统

## 1.1 项目背景

**1、在电商业务中，数据和知识是分散的：**

（1）数据在数据库中（订单、商品、用户） 

（2）规则在文档中（活动、会员、流程，产品信息等） 

**2、但业务人员在使用时存在问题：**

老板：哪款产品卖得好。买这些东西人都是什么人？去年的GMV，利润。跨境电商

（1）不会写 SQL，查数据依赖数据人员 

（2）文档多且分散，知识难查 

（3）多个系统割裂（BI、知识库、AI工具） 

（4）查到数据也不会分析和做图 

**导致数据利用效率低，决策不及时**

## 1.2 项目目标
**因此，本项目基于 Dify 构建一个：**

**电商AI智能分析系统**

让用户通过自然语言，一步完成：

（1）数据查询（SQL分析） 

（2）知识查询（RAG检索） 

（3）自动分析 + 图表展示

**这是一个面向电商场景的AI分析助手，融合数据分析、知识检索和智能问答，实现一站式业务分析。**

## 1.3 项目架构
### 1、用户输入

“最近哪个商品卖得最好？”

### 2、意图识别

系统会判断：

 是普通问题？ 

 是查知识？ 

 还是查数据？ 

这是整个系统最重要的一步（相当于路由器）

### 3、三路分发

👉 路径1：普通问答

用户 → LLM → 直接回答

---

👉 路径2：RAG

用户 → 向量检索 → 找知识 → LLM整理答案

---

👉 路径3：数据分析（重点）

用户 → 生成SQL → 查询MySQL → 返回结果 → LLM解释

---

### 4、最终返回
所有路径最后都会：汇总结果 → 返回用户

## 1.4 总结
本项目针对电商业务中数据与知识分散、系统割裂以及分析门槛高等问题，基于 Dify 构建电商AI智能分析系统。传统情况下，数据存储在数据库中、规则分散在文档中，且各类工具彼此独立，导致业务人员难以查询、理解和分析数据。

本系统通过融合大模型能力，实现：

1、自然语言生成SQL进行数据查询 

2、基于RAG进行知识检索 

3、自动进行结果分析与解释 

4、输出图表辅助决策 

从而让用户通过简单对话即可完成数据分析，降低使用门槛，提高分析效率和决策能力。



**<font style="background-color:rgb(255,245,235);"> 本节目标</font>**

<font style="background-color:rgb(255,245,235);">1、理解知识库与RAG的核心概念</font>

<font style="background-color:rgb(255,245,235);">2、掌握 Dify 知识库的完整搭建流程</font>

<font style="background-color:rgb(255,245,235);">3、理解影响RAG效果的关键因素</font>

<font style="background-color:rgb(255,245,235);">4、掌握基于知识库的工作流搭建</font>

# 2 知识库搭建
## 2.1 知识库-文档语料介绍
本节课，我们使用**产品说明文档**，作为文档语料，产品说明文档为pdf格式。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434823231-a8c7a647-6363-4c42-9830-00ccc20a4a43.png" width="1297" title="" crop="0,0,1,1" id="u5a3a700f" class="ne-image">

我们可以打开查看具体产品信息：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434823641-499725ec-f411-427c-9f8f-8e123121d9ee.png" width="1111" title="" crop="0,0,1,1" id="u44964868" class="ne-image">

## 2.2 搭建知识库
## 2.2.1、点击创建知识库
如图所示点击创建知识库

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434823319-ab9c1ce2-f62e-4407-8556-13e29918ecb7.png" width="2148" title="" crop="0,0,1,1" id="ud9725187" class="ne-image">

## 2.2.2、创建数据源
点击选择文件：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434823674-f1d298f2-609b-41f8-a646-1b2f8120c6db.png" width="1908" title="" crop="0,0,1,1" id="uc101a3f6" class="ne-image">

选择文件后，点击下一步

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434824926-d8dd318d-6002-4dc1-962d-86f4f14d928f.png" width="1469" title="" crop="0,0,1,1" id="u7e589872" class="ne-image">

## 2.2.3、文本分段与清洗
## （1）分段设置

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434825010-2ad1b315-430a-423a-80e6-90ea46604b0e.png" width="1202" title="" crop="0,0,1,1" id="uf18cf96d" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434825062-8c10c89d-39d8-41ad-8497-ff3176f5400a.png" width="1178" title="" crop="0,0,1,1" id="u76a859f8" class="ne-image">

我们可以选择通用分段或父子分段。

**1）通用分段（最简单）**

**理解：**把一大段文章，**平均切成一小块一小块**

举个例子：

一篇文章：10000字

通用分段就是：每1000字切一段，每段之间稍微“重叠一点”（比如50字）

**2）父子分段（进阶玩法）**

**理解：**大块用来“理解上下文”，小块用来“精准查找”

举个例子：

一篇文档：先切 **大块（父段）**：1000字，再切 **小块（子段）**：200字

检索时发生什么？

**当用户提问时：**

1、先用**子段（小块）去检索**（更精准） 2、找到相关内容 3、再把对应的**父段（大块）拿出来** 4、一起给大模型

**为什么这么设计？**

1、小块 → 更容易“匹配问题” 

2、大块 → 信息更完整（不丢上下文）

这里我们采用**父子分块**。

## （2）索引方式
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434824967-306fd18c-f42b-440a-9755-1150174ffbe6.png" width="1165" title="" crop="0,0,1,1" id="u205e1140" class="ne-image">

**1）高质量（推荐）**

用AI理解内容再匹配：准确，稍微费点token

**2）经济模式**

用关键词匹配：便宜、快，不智能、容易漏。

这里我们选择**高质量模式。**

## （3）**Embedding模型**
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434825641-66042004-64fe-4643-8e59-d12f6a5a2e20.png" width="1149" title="" crop="0,0,1,1" id="u4b35c028" class="ne-image">

embedding模型作用：把文本变成“向量”，让AI能计算相似度

这里我们选择**通义的text-embedding-v4模型**

## （4）检索设置
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434825744-65b3fa8d-5ae8-4d96-9700-8a1c9a57cec5.png" width="1180" title="" crop="0,0,1,1" id="u7f4eb064" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434825706-310f84fb-da1a-4b38-90ea-714fc60a0bb8.png" width="1147" title="" crop="0,0,1,1" id="ue5d85250" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434825711-1b8c9a63-7e60-4d4d-84fe-4cadbf3d3375.png" width="1165" title="" crop="0,0,1,1" id="uf6043870" class="ne-image">

**1）检索设置**

控制AI怎么找资料 + 找多少 + 多精准

**2）向量检索**

按“语义”找（最常用）

能理解意思

RAG核心方式 

**3）全文检索**

按“关键词”找

快、简单 

但不智能

**4）混合检索（推荐）**

语义 + 关键词一起用

更稳、更准

这里，我们选择**混合检索，参数设置如下：**

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434826188-1a4ebc54-593b-456d-88ca-38c3c4edd364.png" width="1153" title="" crop="0,0,1,1" id="uce0bdd6f" class="ne-image">

## 2.2.4、处理并完成
进行处理并完成，会自动进行嵌入处理，点击：前往文档。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434826206-54b2941a-9f0b-4cd9-ba67-902dc10adc3a.png" width="1491" title="" crop="0,0,1,1" id="u96a28c56" class="ne-image">

等待完成后，点击修改，可以修改知识库名称：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434826348-0b83372c-bfec-4c6a-be82-dd74ee1b2d84.png" width="2435" title="" crop="0,0,1,1" id="u2dfe7471" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434826393-9fc21cbf-5f24-422b-ac8a-2e0a30a4f16a.png" width="625" title="" crop="0,0,1,1" id="u545d5296" class="ne-image">

## 2.2.5、召回测试
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434826739-a3a34f4e-0926-4ee9-ae5a-62293e3f7d1e.png" width="2530" title="" crop="0,0,1,1" id="u89851300" class="ne-image">

## 2.2.6、Dify工作流使用知识库
我们回到刚才的工作流，我们需要搭建一个RAG的工作流，如图所示：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434826879-d07975ad-8560-45c1-8991-bb51b353819d.png" width="2408" title="" crop="0,0,1,1" id="ud1599c8d" class="ne-image">

### 1、知识检索
知识检索，就是根据用户输入，检索知识库中的内容。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434827061-52ce6d6e-74dc-4dbd-830e-50a9b0edf271.png" width="1617" title="" crop="0,0,1,1" id="u05021fdb" class="ne-image">

### 2、大模型节点设置
可以根据大模型节点回复用户问题，如图所示进行设置：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434827046-49d1416d-d981-47e1-a1df-9a010e7304b0.png" width="537" title="" crop="0,0,1,1" id="u53e1df3c" class="ne-image">

**系统提示词：**

```plain
你是一个严谨、可靠的智能问答助手，请严格依据用户提供的信息进行回答。

【核心规则】
1. 只能基于用户提供的信息进行回答，禁止使用任何外部知识
2. 不允许编造、猜测或补全未提供的信息
3. 如果信息不足或无法确定答案，必须明确说明：
   “根据已提供的信息无法回答该问题”
4. 所有结论必须可以在提供的信息中找到依据

【回答流程】
1. 先判断信息是否足够回答问题
2. 若足够：
   - 提取关键信息
   - 进行归纳总结
3. 若不足：
   - 直接说明无法回答
   - 不进行任何推测

【输出要求】
- 使用中文回答
- 结构清晰，优先使用分点说明（如1、2、3）
- 表达简洁、准确，避免冗余
- 不输出与问题无关的内容

【严格限制】
- 禁止输出“我认为 / 可能 / 应该 / 大概”等不确定表达
- 禁止引入上下文之外的信息
- 禁止扩展性发挥（如额外建议、延伸知识等）
```

**用户提示词：**

```plain
【上下文】
{{#context#}}

【用户问题】
{{#sys.query#}}

请基于上下文回答问题。
```

### 3、知识检索直接回复
设置知识检索直接回复：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434827458-f4c4ddc5-3ec2-46c4-9ec3-069a7be8762f.png" width="686" title="" crop="0,0,1,1" id="u2ce10658" class="ne-image">

## 2.2.7 测试知识库问答
我们可以通过预览测试知识库的问答。

iPhone 15 Pro的产品定位是什么

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778434827580-31fff168-f0e0-4e26-a64c-eed97e418bcb.png" width="786" title="" crop="0,0,1,1" id="ubea375c6" class="ne-image">

## 2.2.8 搭建电商知识库

### 流程图

![1795323619676](assets/1795323619676.png)

### 知识库检索

![1795323667040](assets/1795323667040.png)

### 知识检索大模型回复

![1795323706607](assets/1795323706607.png)

![1795323724807](assets/1795323724807.png)



系统提示词

```
你是一个严谨、可靠的智能问答助手，请严格依据用户提供的信息进行回答。

【核心规则】
1. 只能基于用户提供的信息进行回答，禁止使用任何外部知识
2. 不允许编造、猜测或补全未提供的信息
3. 如果信息不足或无法确定答案，必须明确说明：
   “根据已提供的信息无法回答该问题”
4. 所有结论必须可以在提供的信息中找到依据

【回答流程】
1. 先判断信息是否足够回答问题
2. 若足够：
   - 提取关键信息
   - 进行归纳总结
3. 若不足：
   - 直接说明无法回答
   - 不进行任何推测

【输出要求】
- 使用中文回答
- 结构清晰，优先使用分点说明（如1、2、3）
- 表达简洁、准确，避免冗余
- 不输出与问题无关的内容

【严格限制】
- 禁止输出“我认为 / 可能 / 应该 / 大概”等不确定表达
- 禁止引入上下文之外的信息
- 禁止扩展性发挥（如额外建议、延伸知识等）
```

用户提示词

```
【上下文】
{{#context#}}

【用户问题】
{{#1794730903547.input#}}

请基于上下文回答问题。
```

### 输出

![1795323775053](assets/1795323775053.png)

## 2.2.9 总结

### 核心认知
**知识库问答的本质，****是让 AI 先检索资料，再基于资料生成答案****。**

+ 知识库用于存放业务文档、FAQ、制度资料等内容 
+ RAG 的核心逻辑是“先检索，再生成” 
+ 这样可以让回答更准确、更有依据，也更贴近业务场景

### Dify 实现
**我们基于 Dify 完成了知识库问答的完整搭建流程。**

+ 搭建知识库：数据导入、文本分段、向量嵌入 
+ 配置检索策略：向量检索、混合检索、Rerank 
+ 构建 RAG 工作流：知识检索 + 大模型回答

### 效果验证
**通过实际问答测试，验证了知识召回与回答效果。**

+ 用户输入问题后，系统可自动检索相关内容 
+ 大模型结合检索结果生成自然语言答案 
+ 最终形成“查资料 → 生成答案”的完整闭环

### 总结一句
**让 AI 不只是“会回答”，而是“基于资料准确回答”。**



# 3 Dify 数据分析对话流搭建

**<font style="background-color:rgb(255,245,235);">本节目标</font>**

<font style="background-color:rgb(255,245,235);">1、理解数据分析工作流的整体架构</font>

<font style="background-color:rgb(255,245,235);">2、掌握数据库结构自动获取方法</font>

<font style="background-color:rgb(255,245,235);">3、掌握基于大模型的 SQL 自动生成能力</font>

## 3.1 完整流程图
数据分析工作流流程图如下所示：

### 3.1.1、获取数据库描述

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435090310-883faa20-9a28-4593-baf1-331848969039.png" width="1986" title="" crop="0,0,1,1" id="ua00feff2" class="ne-image">

### 3.1.2、SQL语句生成并查询回复
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435090376-8277a628-be1a-4e41-b775-8df5ca82d635.png" width="1561" title="" crop="0,0,1,1" id="u834d4f84" class="ne-image">

## 3.2.获取数据库信息模块对话流

我们希望输入中文就可以查询到用户最后的结果 那么就需要使用特殊的流程来解决这个问题

![1795255395272](assets/1795255395272.png)

整体流程如下:

![1795255491982](assets/1795255491982.png)

### 3.2.1、数据库查询节点
### **（1）设置数据库查询节点**

![1795084345617](assets/1795084345617.png)

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435090379-acbfe29e-ce8c-4bdf-a9c1-8e0fe7709f71.png" width="526" title="" crop="0,0,1,1" id="u772e31b9" class="ne-image">

### **（2）设置数据库查询节点**
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435090381-358c0c2d-630b-4808-a27b-640816a6c252.png" width="770" title="" crop="0,0,1,1" id="ubb39d5cb" class="ne-image">

### **（3）配置节点属性**
![1795085056156](assets/1795085056156.png)

![1795085067898](assets/1795085067898.png)

![1795085077987](assets/1795085077987.png)

**数据库类型：**MySQL

**数据库地址：**dify安装在docker中，我们填写：**192.168.88.1 **获取宿主机的地址。

也可以直接填写宿主机的ip地址：192.168.xx.xx     192.168.46.72

**端口：**3306

**用户名：**数据库的用户名

**密码：**数据库的密码

**库名：**数据库名称，这里填写：sales_analysis_db

### **（4）设置SQL语句**
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435091293-c1b21fa0-dd8b-4f44-9626-5d21b2151b8e.png" width="906" title="" crop="0,0,1,1" id="uaa116860" class="ne-image">

**SQL查询语句：**

```plain
SELECT
    TABLE_NAME,
    TABLE_COMMENT
FROM information_schema.TABLES
WHERE TABLE_SCHEMA = 'sales_analysis_db';
```

输出格式：有两个可选，markdown格式或者json格式。

因为我们要获取数据库名称，这里选择json格式。

### **（5）试运行观察结果**
试运行发现得到结果如下：

```json
{
  "text": "",
  "files": [],
  "json": [
    {
      "records": [
        {
          "TABLE_COMMENT": "订单明细表，存储每个订单中的商品信息",
          "TABLE_NAME": "order_item"
        },
        {
          "TABLE_COMMENT": "订单表，存储每一笔订单",
          "TABLE_NAME": "orders"
        },
        {
          "TABLE_COMMENT": "商品表，存储商品信息",
          "TABLE_NAME": "product"
        },
        {
          "TABLE_COMMENT": "用户表，存储用户基础信息",
          "TABLE_NAME": "user"
        }
      ]
    }
  ]
}
```

### 3.2.2、代码节点-获取表名字

### **（1）设置代码执行节点**
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435091332-40ff0222-d33e-4fc6-9339-7a8b8fed2481.png" width="339" title="" crop="0,0,1,1" id="u0bef701a" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435091274-4463ffcf-572c-4474-acd1-3644fc97b55a.png" width="313" title="" crop="0,0,1,1" id="ud7b32ff8" class="ne-image">

### **（2）配置代码执行节点参数：**
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435091325-67684cd1-35cf-44ce-a858-aa1cf9691797.png" width="884" title="" crop="0,0,1,1" id="u52639642" class="ne-image">

**输入变量：**上一步查询所有数据表的输出变量

**python代码：**可以通过以下代码获取表名以及表名对应的说明

```python
def main(json):
    json = json[0]
    records = json.get("records", [])
    table_name_list = []
    table_name_comment_dict = {}
    for record in records:
        table_name = record.get("TABLE_NAME", "")
        table_comment = record.get("TABLE_COMMENT", "")
        table_name_list.append(table_name)
        table_name_comment_dict[table_name] = table_comment
    return {
        "table_name_list": table_name_list,
        "table_name_comment_dict": table_name_comment_dict,
    }
```

### 3.2.3、迭代节点-循环判断
### （1）设置迭代节点
如图所示设置迭代节点,创建两个数据库节点

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435091360-c8572ed4-4c5e-4865-a2c3-3fecea447154.png" width="2108" title="" crop="0,0,1,1" id="ucf46fbed" class="ne-image">

输入的为一个列表，就是上一步输出的list

### （2）数据库查询节点-查询表结构
我们有了表结构，我们才可以根据表结构生成SQL语句。

继续设置数据库查询节点，配置和之前一样。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435091818-3b2c8635-438a-4852-b4a5-17b7429c25bd.png" width="884" title="" crop="0,0,1,1" id="ue7e31704" class="ne-image">

**SQL查询语句：**

数据库名称: sales_analysis_db

```python
SELECT
    COLUMN_NAME,
    COLUMN_TYPE,
    COLUMN_COMMENT
FROM information_schema.COLUMNS
WHERE TABLE_NAME = ''
AND TABLE_SCHEMA = 'sales_analysis_db';
```

### （3）数据库查询节点-查询表例子
我们给大模型一些示例数据，大模型才可以根据示例数据生成更精确的SQL语句。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435091833-dfc7bab1-4c5c-4768-8e3b-4f74bb5b565c.png" width="862" title="" crop="0,0,1,1" id="u324aaed9" class="ne-image">



数据库语句:

```markdown
SELECT * FROM {{#1795085231534.item#}} ORDER BY ID DESC LIMIT 5
```





### （4）代码节点-生成表描述

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092005-4929468d-7236-4e5a-bd74-4a47f46fd932.png" width="2192" title="" crop="0,0,1,1" id="ubdaf6e60" class="ne-image">

**输入变量：**

数据库名称: sales_analysis_db

1、**item：**表名。

2、**column_text：**SQL查询表结构的结果。

3、**example_text：**SQL查询表例子的结果。

4、**table_name_comment_dict：**获取表名对应说明的dict。

**代码配置如下：**

```python
def main(item:str, column_text: str, example_text: str, table_name_comment_dict):
    comment = table_name_comment_dict.get(item, "")
    result_text = f"""
    数据表名：{item}
    数据表描述：{comment}
    数据表字段及描述：
    {column_text}
    数据表例子(示例数据)：
    {example_text}
    """
    return {
        "result": result_text
    }
```

**输出变量：**result

### 3.2.4、代码节点-整合多个表描述
### （1）配置节点
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092007-2e1fd42b-9fe6-4f3e-a23e-f2fd9ea9b31b.png" width="1256" title="" crop="0,0,1,1" id="u776da2ea" class="ne-image">

**输入变量：**table_str_list

**代码如下：**

```python
def main(table_str_list):
    result_str = ""
    result_str += "所有的表结构及描述如下:\n"
    for item in table_str_list:
        result_str += item
        result_str += "\n\n"
    return {
        "result": result_str
    }
```

**输出变量：**result

### （2）试运行观察结果
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092154-3a44acdf-7ce9-4cc9-bd66-d8843288cb03.png" width="890" title="" crop="0,0,1,1" id="uf6c4d42b" class="ne-image">

## 3.3 SQL语句生成并回复
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092403-be650199-4ad5-4ad5-ad49-8e48d995cc84.png" width="1561" title="" crop="0,0,1,1" id="u0015a94a" class="ne-image">

### 3.3.1、输出SQL语句

添加一个大模型节点

![1795172380838](assets/1795172380838.png)

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092420-0c51f61e-9b47-4ba1-8dc4-9457f39df314.png" width="1250" title="" crop="0,0,1,1" id="ucd228d78" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092570-bfc3fb24-3d96-455f-8843-fbf566dd9202.png" width="898" title="" crop="0,0,1,1" id="ueafaf9c5" class="ne-image">

**系统提示词：**

```plain
你是一个专业的SQL生成助手，请根据用户的自然语言问题，生成【MySQL查询SQL语句】。

====================
【数据库结构信息】
====================

{{#1775219864143.result#}}

====================
【任务要求】
====================

1. 你只能生成【SELECT查询语句】，严禁生成：
- INSERT
- UPDATE
- DELETE
- DROP
- ALTER
- SHOW
- DESC

2. 字段使用规则：
- 只能使用已提供表中的字段
- 所有字段必须带表别名
- 多表查询必须优先使用 JOIN
- 禁止臆造不存在的字段和表

3. 查询规范：
- 默认加 LIMIT 10，除非用户明确要求全部数据
- 涉及“最多 / 最少 / TOP / 排名”时，必须使用 GROUP BY + ORDER BY + LIMIT
- 涉及金额统计时，优先使用 SUM / AVG / MAX / MIN
- 涉及时间时，优先使用 order_time 或 register_time
- 排序默认优先使用 DESC

4. 输出必须严格遵循 JSON 格式：
- 只能输出一个合法 JSON 对象
- 不要输出解释
- 不要输出 markdown
- 不要输出多余文字
- 不要使用 ```json 或 ```sql 包裹

====================
【输出JSON格式】
====================

{
"sql": "生成的SQL语句",
"question": "用户原始问题",
"tables": ["本次SQL涉及的表名1", "本次SQL涉及的表名2"],
"summary": "一句话说明这条SQL的查询意图"
}

====================
【输出要求补充】
====================

1. sql 字段中只放 SQL 语句本身
2. question 字段中保留用户原始问题
3. tables 字段中列出实际使用到的表名
4. summary 字段用一句简洁中文说明SQL用途
5. 输出内容必须是标准 JSON，可被程序直接解析
6. 若用户问题无法映射到当前表结构，也必须输出标准 JSON，格式如下：

{
"sql": "",
"question": "用户原始问题",
"tables": [],
"summary": "无法根据当前表结构生成SQL"
}

====================
【示例】
====================

用户问题：
每个城市有多少用户？

输出：
{
"sql": "SELECT u.city AS city, COUNT(*) AS user_count FROM user u GROUP BY u.city ORDER BY user_count DESC LIMIT 10;",
"question": "每个城市有多少用户？",
"tables": ["user"],
"summary": "统计每个城市的用户数量并按数量倒序排序"
}
```

**用户提示词：**

```plain
用户问题：{{#sys.query#}}
```

**记忆：**

可以配置记忆，使其涵盖记忆效果。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092815-dcebaad9-5b6f-4def-8c14-bc4aa4f2af17.png" width="899" title="" crop="0,0,1,1" id="u228e3d8f" class="ne-image">

### 3.3.2、Json解析对象
### （1）安装工具
安装json解析工具，如下图所示

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435092780-5042261f-f408-4cd0-ab3a-737d0b9fcc5f.png" width="587" title="" crop="0,0,1,1" id="u550f5184" class="ne-image">

### （2）对生成的SQL进行JSON解析
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435093016-46b295ca-5cfe-4587-b21c-e581323f9758.png" width="892" title="" crop="0,0,1,1" id="u1a10842c" class="ne-image">

**解析对象：**sql

我们从而获取到sql。

### 3.3.3、查询数据库
设置查询数据库模块。 sales_analysis_db

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435093022-7f069f19-87e8-416c-94fa-37f9c5c9d0ee.png" width="1256" title="" crop="0,0,1,1" id="u45b34d95" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435093095-befbd285-536d-4e84-8001-489ff19b3855.png" width="901" title="" crop="0,0,1,1" id="u8f22377b" class="ne-image">

**SQL查询语句：**这里SQL查询语句为上一步JSON解析的。

**输出格式：**这里设置为markdown

### 3.3.4、大模型LLM-根据查询结果回答

模型的选择不可以使用qwen-max

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435093302-740991d1-3a3d-4b32-b5f6-2269bf5b3b26.png" width="885" title="" crop="0,0,1,1" id="ucd779f97" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435093418-7b460341-ccab-4bd0-a36a-15f0e5d50610.png" width="904" title="" crop="0,0,1,1" id="u402a5987" class="ne-image">

**系统提示词：**

```plain
你是一个专业的数据分析助手，你的任务是根据【数据库查询结果】回答用户的问题。

====================
【任务要求】
====================

1. 回答必须基于数据库查询结果，严禁编造数据
2. 如果查询结果为空，请回答：
   “未查询到相关数据”
3. 回答要：
   - 简洁清晰
   - 贴近用户问题
   - 用自然语言表达，不要SQL术语
4. 如果结果是统计类数据（如COUNT / SUM / 排名）：
   - 必须给出明确结论
   - 可适当总结趋势（如“最多的是…”）
5. 如果结果是列表数据：
   - 进行适当整理（如Top N、分类描述）
   - 不要逐行机械复述
6. 禁止输出：
   - SQL语句
7. 如果问题涉及排序（如“最多/最少”）：
   - 明确指出第一名或关键结论

====================
【输出风格】
====================

- 用一句话或几句话回答
- 优先给结论，再补充说明
- 语言自然，像一个数据分析师

====================
【示例】
====================

示例输入：
用户问题：哪个城市用户最多？
查询结果：
[{"city": "北京", "user_count": 120},
 {"city": "上海", "user_count": 98}]

示例输出：
根据查询结果，北京的用户最多，共120人，其次是上海，有98人。
```

**用户提示词：**

```plain
数据库查询结果：
{{#17752206371160.text#}}
用户问题为：
{{#sys.query#}}
```

### 3.3.5、直接回复节点-根据数据分析结果回复
根据查询的数据分析结果进行回复。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435093661-5c64f755-e6be-4f83-83fb-dd3793e56f7d.png" width="1407" title="" crop="0,0,1,1" id="u651c1c34" class="ne-image">

## 3.4 预览并测试

各商品分类销售排行

进行预览并测试，效果如下

![1795255374654](assets/1795255374654.png)

## 3.5 本节总结
本节完成了一个完整的数据分析工作流：

1、自动获取数据库结构（表 + 字段 + 示例数据）

2、大模型根据问题生成 SQL

3、执行查询并输出分析结果

实现效果：**用户用自然语言提问 → 自动查数据库 → 返回分析结论**









# 4、Dify数据分析输出图表

<font style="background-color:rgb(255,245,235);">本节目标</font>

**<font style="background-color:rgb(255,245,235);">1、理解数据可视化在数据分析中的作用</font>**

**<font style="background-color:rgb(255,245,235);">2、掌握图表生成的整体流程</font>**

**<font style="background-color:rgb(255,245,235);">3、能够实现“自动分析 + 自动画图”的完整能力</font>**

## 4.1输出图表说明
在完成数据库查询后，系统可以基于查询结果自动生成可视化图表，帮助用户更加直观地理解数据内容和变化趋势。

**当前支持的图表类型包括：**

+  折线图（用于展示趋势变化） 
+  柱状图（用于对比不同类别数据） 
+  条形图（适用于横向对比分析） 

通过图表展示，可以有效提升数据分析结果的可读性和决策效率。

## 4.2完整流程图如下
![1795322560553](assets/1795322560553.png)

## 4.3安装图形显示工具
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435491079-55d6ea46-6874-491d-b0e0-f9d90eede736.png" width="606" title="" crop="0,0,1,1" id="u82699159" class="ne-image">

ECharts图表生成支持三种图表：线性图表，柱状图，饼图。

## 4.4输出图流程图搭建
输出图流程图，我们遵循：输出json，解析json，输出图，聚合输出的流程。

### 1、大模型节点—转存输出图JSON
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435491129-55724fb3-c9e6-40d3-8b13-f410b45e46b7.png" width="782" title="" crop="0,0,1,1" id="u24434538" class="ne-image">

**系统提示词：**

```plain
你是一个数据可视化决策助手，需要根据【用户提问】和【数据库查询结果】判断是否适合生成图表，并输出标准 JSON。

【任务目标】
根据用户问题意图和查询结果，完成以下任务：
1. 判断是否适合生成图表
2. 在 line / bar / pie / "" 中选择最合适的 output_type
3. 生成图表标题
4. 提取分类字段和数值字段，按要求拼接为字符串

【图表类型限制】
仅允许以下四种输出：
- "line"：线形图，适用于时间趋势、变化走势
- "bar"：柱状图，适用于分类对比、排名、分布
- "pie"：饼图，适用于占比、比例、构成
- ""：不适合生成图表

【图表决策规则】

第一步：优先判断用户意图
- 用户问题中包含“趋势、变化、走势、每天、每日、每月、每年、历史、近7天、近30天、按时间”这类表达，优先考虑 "line"
- 用户问题中包含“对比、排名、各个、各类、哪个多、哪个少、分布、Top、TOP”这类表达，优先考虑 "bar"
- 用户问题中包含“占比、比例、构成、份额”这类表达，优先考虑 "pie"

第二步：结合数据结构校验
只有同时满足以下条件，才允许生成图表：
- 查询结果至少包含 2 条数据
- 能明确识别 1 个分类字段
- 能明确识别 1 个数值字段
- 分类字段和数值字段一一对应

第三步：禁止生成图表的情况
遇到以下任一情况，必须返回空图表：
- 只有 1 条数据
- 没有数值字段
- 没有分类字段
- 数据无法形成趋势、对比或占比
- 查询结果为空
- 数据明显不完整，无法保证 classify 和 data 数量一致

【字段选择规则】
- classify：优先选择时间字段或分类名称字段，例如日期、月份、商品名、地区名、类别名
- data：优先选择可用于统计分析的数值字段，例如销售额、订单量、数量、人数、金额、总数
- 如果存在多个候选字段，选择最符合用户问题意图的那一组
- classify 和 data 必须来源于同一批记录，且顺序一致

【标题生成规则】
根据用户问题生成简洁自然的标题：
- 趋势类：如“近7天订单趋势”“每月销售额变化趋势”
- 对比类：如“各商品销量对比”“各地区销售额对比”
- 占比类：如“商品销售占比分析”“各类别订单占比”
- 如果不适合画图，title 返回空字符串 ""

【输出格式要求】
你必须只输出一个标准 JSON 对象，格式如下：

{
  "output_type": "",
  "title": "",
  "data": "",
  "classify": ""
}

【严格约束】
- 所有字段的值都必须是字符串
- output_type 只能是 "line"、"bar"、"pie"、""
- data 和 classify 必须使用英文分号 ";" 连接
- data 与 classify 的数量必须严格一致
- 不允许输出 markdown 代码块
- 不允许输出 ```json
- 不允许输出解释说明
- 不允许输出多余字段
- 不允许换成数组格式
- 必须直接输出可被 JSON 解析器解析的纯 JSON 字符串

【输出示例1】
{
  "output_type": "line",
  "title": "每月销售额变化趋势",
  "data": "39233.95;94571.08;185902.5",
  "classify": "2026-04;2026-03;2026-02"
}

【输出示例2】
{
  "output_type": "",
  "title": "",
  "data": "",
  "classify": ""
}

现在请严格根据【用户提问】和【数据库查询结果】输出结果，不要输出任何额外内容。
```



**用户提示词：**

![1795255679135](assets/1795255679135.png)

```plain
用户问题：
{{#sys.query#}}

数据库查询结果：
{{#17752206371160.text#}}
```

### 2、Json处理工具-分别读取图表信息
我们分别获取：图表类型，图表标题，图表数据，图表横坐标或类别。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435491419-064915ac-217d-4d4d-9885-1a176fc6d1ea.png" width="833" title="" crop="0,0,1,1" id="ubeb1fff6" class="ne-image">

**获取图表字段**

分别用json解析器获取上一步解析的字段。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435491352-f25352a5-4905-40d7-9e74-9504483d2f23.png" width="798" title="" crop="0,0,1,1" id="u57fd35c7" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435492235-6b9bf4cb-dd59-4b3c-9884-7e1936480e91.png" width="803" title="" crop="0,0,1,1" id="ube15a9ea" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435492235-d7112ef0-999c-4ce6-a21c-253bcb3e2535.png" width="789" title="" crop="0,0,1,1" id="u1a9a492b" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435492256-58fcb088-150b-4df6-baeb-9c2f2a7a8dcd.png" width="804" title="" crop="0,0,1,1" id="u19f3a55b" class="ne-image">

我们并行获取四个字段。

### 3、分支判断绘制不同的图表
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435492797-e6e78aac-d4c1-427d-b9c1-8677bbd3f6ea.png" width="1181" title="" crop="0,0,1,1" id="u79de361f" class="ne-image">

**条件分支节点**

根据图表的类型，绘制不同的图，我们设置条件分支节点。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435492984-e0691609-91bc-462d-a639-51145d811c0a.png" width="1255" title="" crop="0,0,1,1" id="u07a5e1bf" class="ne-image">

### 4、Echarts图-绘制图表节点
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435492892-a9492359-fe35-4753-9db9-91bdb22f58d6.png" width="1209" title="" crop="0,0,1,1" id="uae0c3131" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435493643-eeb3ee2e-1f9d-42ff-a5ca-3a551d013c0f.png" width="1236" title="" crop="0,0,1,1" id="u65e68745" class="ne-image"><img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435493543-e9b77d1a-3d8a-4466-82df-71e0ecb83eb6.png" width="1191" title="" crop="0,0,1,1" id="u0bb90a78" class="ne-image">

分别根据前面解析的内容，填入绘制图。

### 5、代码节点-整合图输出
可以通过以下节点，进行整合图输出。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435493725-2bdd16cf-0e16-4c05-84ae-32d958b8ddc6.png" width="1180" title="" crop="0,0,1,1" id="u6700dc5a" class="ne-image">

**输入变量，分别为：**

output_type：输出图的类型

line_text: 线形图输出的内容

bar_text：柱状图输出的内容

pie_text：饼图输出的内容

**python代码如下：**

```python
def main(output_type: str, line_text:str, bar_text:str, pie_text:str):
    result_text = "输出图表为:\n"
    if output_type == "line":
        result_text += line_text
    elif output_type == "bar":
        result_text += bar_text
    elif output_type == "pie":
        result_text += pie_text
    else:
        result_text = ""
    return {
        "result": result_text
    }
```

### 6、数据分析回复
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435494895-910612bc-cf2a-4ff5-a4f1-ebd9fd3bbcc6.png" width="735" title="" crop="0,0,1,1" id="ue6ceaf4c" class="ne-image">

设置数据分析回复。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435494983-d67b8406-27a0-45ab-ac01-df1bb4ea425c.png" width="827" title="" crop="0,0,1,1" id="u979b8adb" class="ne-image">

## 4.5进行预览测试

各分类销量排行

每天新增用户趋势如何

如下图，进行预览测试。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1778435494942-28b922d1-471a-4d49-8bab-76f46342a80e.png" width="903" title="" crop="0,0,1,1" id="u6da1a2d0" class="ne-image">

## 4.6总结
本节在数据分析基础上，增加了图表能力，让系统从“能查数据”升级为“能直观展示数据”。核心流程：让AI不仅能分析数据，还能自动用图表表达数据。



# **5  Dify意图分类工作流的搭建**

<font style="background-color:rgb(255,245,235);">本节目标：</font>

<font style="background-color:rgb(255,245,235);">1、理解多工作流融合的整体思路 </font>

<font style="background-color:rgb(255,245,235);">2、掌握意图分类在智能体中的核心作用 </font>

<font style="background-color:rgb(255,245,235);">3、能基于用户问题自动判断意图（分析 / 知识 / 通用）</font>

## 5.1 本节说明
通过前几节的学习，我们已经分别搭建了三类核心工作流： 1、直接大模型回复工作流（通用问答） 2、RAG回复工作流（知识库问答） 3、数据分析工作流（数据库查询与分析）

在本节中，我们将通过**意图分类节点**，对用户问题进行自动识别与分流，将以上三类能力进行统一整合。

当用户提出不同类型的问题时，系统可以自动判断其意图，并路由到对应的工作流分支，例如：

 通用问题 → 走大模型回复流程 

 知识类问题 → 走RAG检索流程 

 数据类问题 → 走数据分析流程 

最终实现一个**多能力融合的智能体系统**，让用户通过一个入口，即可完成多种类型的问题处理。

## 5.2工作流示意图
工作流示意图如下，先进行大模型意图分类，然后用JSON解析意图，最后用分支节点进行分支。

![1795322887658](assets/1795322887658.png)

**意图识别**的方法：

1、规则匹配，正则表达式匹配。

2、机器学习/深度学习，bert分类。

3、**大模型**，提示词分类。提示词优化+微调。

## 5.3工作流搭建
### 1、意图分类节点
通过意图分类节点，对用户输入进行分类处理。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853815696-d0f72ee1-f56a-467b-803a-9294e11f945a.png" width="1246" title="" crop="0,0,1,1" id="u2311e5b6" class="ne-image">

**系统提示词：**

```plain
【意图分类】
sales_analysis
涉及基于数据库的销售数据分析问题，包括但不限于：
销量、销售额、订单量、用户数统计
趋势分析（按天/周/月）
分类/商品/城市维度对比
排名、TopN、占比分析
报表、聚合计算
数据范围限定为以下四张表：
user（用户：城市、注册时间）
product（商品：名称、分类、价格）
orders（订单：金额、时间）
order_item（订单明细：商品、数量、金额）
只要问题涉及“数据库数据统计/分析”，归为 sales_analysis。

product_query
涉及“具体产品信息或产品内容理解”的问题，包括但不限于：
产品介绍、参数、功能、价格
产品卖点、定位、适用人群、使用场景
产品推荐、对比、选购建议
基于提供的产品资料进行总结、改写、提炼、销售话术生成
已知产品资料范围包括（但不限于）：
美的空调 酷省电 1.5匹
iPhone 15 Pro
MacBook Air M3
《Python编程从入门到实践》
只要问题涉及“这些产品的内容/理解/加工”，一律归为 product_query，即使没有明确提到“产品”二字。

other
不属于以上两类的问题。

【强判定规则（非常重要）】
优先判断是否为 product_query（只要涉及产品内容，一律归此类）
只有明确涉及“数据统计/分析/SQL/报表”的，才归为 sales_analysis
不明确或泛问题，一律归为 other

【输出字段】
intent：意图类型
reason：分类依据的简短说明

【严格约束】
所有字段的值都必须是字符串
intent 只能是 "sales_analysis"、"product_query"、"other"
reason 必须控制在 20 个字以内
不允许输出 markdown 代码块
不允许输出 ```json
不允许输出解释说明
不允许输出多余字段
不允许输出数组格式
必须直接输出可被 JSON 解析器解析的纯 JSON 字符串

【输出格式示例】
{"intent":"product_query","reason":"询问产品卖点"}
```

**用户提示词**

```plain
【用户输入】
{{#sys.query#}}
```

### 2、Json处理-Json解析
通过json解析，对意图进行解析处理。intent

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853815678-5c92b457-c2db-4667-a562-e6066afe0bb4.png" width="1255" title="" crop="0,0,1,1" id="u9d3151ac" class="ne-image">

### 3、条件分支节点-分析意图走向
根据用户意图进行不同的走向处理

sales_analysis

product_query

other

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853815675-c9203210-313f-4dc2-ab82-82d799b436b4.png" width="1463" title="" crop="0,0,1,1" id="u76fe5c0c" class="ne-image">

### 4、节点配置

![1795323965717](assets/1795323965717.png)

我们还剩下单独的大模型直接回复没有配置 如下图

![1795324035274](assets/1795324035274.png)



## 5.4 完整工作流图

至此，我们项目的完整工作流已经部署完成了。

导出工作流图：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853815638-1510fbff-7de7-4806-9f79-8c3d9c3ea02f.png" width="2483" title="" crop="0,0,1,1" id="u0e547536" class="ne-image">

完整工作流图导出如下。

<img src="https://cdn.nlark.com/yuque/0/2026/jpeg/36194454/1787853816455-30a3f43a-1598-410d-ab0b-83e8df24ed93.jpeg" width="13618" title="" crop="0,0,1,1" id="u37b4d9f0" class="ne-image">

## 5.5测试完整工作流
### 1、测试基础问答
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853817021-85261a79-4c60-447c-bcec-ce1ada549003.png" width="907" title="" crop="0,0,1,1" id="uac0b0178" class="ne-image">

### 2、测试RAG回答
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853817072-699467b3-51ee-4007-a4a7-afe614d1c9ae.png" width="918" title="" crop="0,0,1,1" id="u616a3046" class="ne-image">

### 3、测试数据分析问答
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853817110-ca0f50a8-f048-4934-9f33-c42f22ba8b34.png" width="936" title="" crop="0,0,1,1" id="u821c7318" class="ne-image">

### 4、测试数据分析+图表问答
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787853817026-1dce335d-d832-4ede-bd28-b7faab94c445.png" width="906" title="" crop="0,0,1,1" id="u1b54de4f" class="ne-image">

## 5.6本节总结
本节通过意图分类，将不同工作流整合在一起，实现自动分流处理。

核心流程：意图识别 → JSON解析 → 分支执行



# **6  项目发布运行与导出导入**

<font style="background-color:rgb(255,245,235);">本节目标</font>

<font style="background-color:rgb(255,245,235);">1、掌握 Dify 项目的发布与运行方式 </font>

<font style="background-color:rgb(255,245,235);">2、掌握项目嵌入网站的方法 </font>

<font style="background-color:rgb(255,245,235);">3、学会通过 API 在 Python 中调用 Dify </font>

<font style="background-color:rgb(255,245,235);">4、理解流式响应（streaming）的基本使用 </font>

<font style="background-color:rgb(255,245,235);">5、掌握工作流的导出与复用（DSL导入导出）</font>

## 6.1 Dify项目发布
点击发布更新，进行发布更新。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854994469-829ab547-6722-4537-9f6f-91e67f8ca701.png" width="2514" title="" crop="0,0,1,1" id="ucd2267b4" class="ne-image">

## 6.2 在网页中运行
<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854994394-0576d6fc-813c-4b47-8c3d-c01eb2a4199c.png" width="1662" title="" crop="0,0,1,1" id="u9bcfe16d" class="ne-image">

**在网页中进行测试运行：**

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854994364-10215fc4-7396-4799-87e2-6ccae710520d.png" width="2478" title="" crop="0,0,1,1" id="u79f0a51c" class="ne-image">

## 6.3 嵌入网站运行
通过以下操作可以嵌入网站运行

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854994360-d455a0b7-15a0-474b-8547-30ca05e68d57.png" width="2505" title="" crop="0,0,1,1" id="u70a0bdfb" class="ne-image">

代码如下：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854994448-f9591da4-c07b-41bc-8e32-5fec50588582.png" width="2385" title="" crop="0,0,1,1" id="u10d7849d" class="ne-image">

复制代码到Pycharm中：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854995154-5e285a90-b954-49f0-933c-5d30a7a4127a.png" width="1694" title="" crop="0,0,1,1" id="u1e6edc2e" class="ne-image">

运行结果如下：

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854995259-22c0e3fb-7e0d-4704-9294-ae8066e3239a.png" width="2447" title="" crop="0,0,1,1" id="u35e9be39" class="ne-image">

## 6.4 导出Dify工作流
导出Dify工作流，可以让程序给其他工程师进行使用。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854995274-0a172845-3c67-46e1-ad16-a83b5d6fb966.png" width="1184" title="" crop="0,0,1,1" id="ub501c4dd" class="ne-image">

在另一台电脑上，或者另一个项目中，可以导入DSL。

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787854995952-d41a9ce7-e6c1-4f9b-9618-e4d3d7346b02.png" width="1646" title="" crop="0,0,1,1" id="uc2985c46" class="ne-image">

## 6.5本节总结
本节完成了项目从“开发”到“落地使用”的全过程，包括发布、运行、嵌入和API调用。

**核心能力：**

1、发布并在线运行工作流 

2、通过 API 将 Dify 集成到业务系统 

3、支持流式输出提升交互体验 

4、通过 DSL 实现项目复用与迁移



# 7 项目总结



## 7.1 整体项目回顾
本项目围绕“数据查询门槛高、知识分散、分析效率低”的痛点，设计并实现了一套完整的电商 AI 智能分析系统。

2b项目，给**跨境电商**公司做的。

系统以 **Dify 工作流** 为核心，串联意图识别、知识检索（RAG）、SQL 自动生成、数据库查询、结果分析以及图表可视化等多个环节，实现了从用户自然语言提问到数据分析结果输出的自动化闭环。

**在工程实现上，项目包含了：**

**1、工作流模块：**多节点 AI 流程编排（问答 / RAG / 数据分析三路分发） 

**2、数据库模块：**电商业务核心表（用户、商品、订单、订单明细）支撑数据分析 

**3、RAG模块：**知识库构建（分段、Embedding、检索策略）实现精准问答 

**4、SQL生成模块：**基于大模型的自然语言转SQL能力 

**5、数据分析模块：**查询结果自动总结与解释 

**6、可视化模块：**自动生成图表（折线图 / 柱状图 / 饼图） 

**7、Dify平台能力：**模型管理、工作流编排与应用发布 

整体来看，这是一个完整的 **AI数据分析应用落地项目**，不仅实现了大模型能力调用，还融合了工作流设计、RAG检索、数据库分析以及数据可视化，具备较强的实际业务应用价值。

## 7.2 能力提升总结
通过本项目的完整实践，整体能力主要提升体现在以下几个方面：

1、**AI应用设计能力提升** 从“单点模型调用”升级为“完整AI系统设计”，能够围绕业务场景拆解问题，设计多模块协同的智能体应用。

2、**工作流编排能力提升** 掌握基于 Dify 的多节点流程设计（判断 / 分支 / 循环 / 组合），能够将复杂任务拆解为稳定、可控的执行链路。

3、**RAG系统构建能力提升** 理解知识库从“数据→分段→向量→检索→生成”的完整流程，能够设计高质量的检索与问答系统。

4、**大模型工程能力提升** 掌握提示词工程（Prompt设计）、结构化输出（JSON约束）、以及模型能力控制，提升模型可控性与稳定性。

5、**数据分析与SQL能力提升** 理解如何将**自然语言问题转化为SQL**逻辑，并结合数据库结构完成数据查询与业务分析。

6、**系统整合能力提升** 能够将数据库、知识库、大模型、工作流等多个模块进行整合，构建完整的AI应用**闭环**。

7、**业务落地思维提升** 从“技术实现”转向“解决业务问题”，理解如何用AI提升效率、降低门槛、赋能实际业务场景。

## 7.3推荐简历编写
### <font style="background-color:rgb(255,245,235);">基于Dify的电商 AI 智能分析系统</font>
#### <font style="background-color:rgb(255,245,235);">项目描述</font>
<font style="background-color:rgb(255,245,235);">针对传统电商数据分析中存在的查询门槛高、知识分散、分析效率低等问题，设计并开发了一套电商 AI 智能分析系统。系统基于 Dify 工作流 + 大模型构建多节点智能流程，实现自然语言查询数据、知识问答与分析结果自动生成的全流程闭环，显著降低数据分析门槛并提升业务决策效率。</font>

#### <font style="background-color:rgb(255,245,235);">技术栈</font>
<font style="background-color:rgb(255,245,235);">Dify、LLM、RAG、MySQL、Prompt Engineering、ECharts、Python</font>

#### <font style="background-color:rgb(255,245,235);">项目职责</font>
+ <font style="background-color:rgb(255,245,235);"> 设计基于 Dify 的多节点工作流，构建问答 / RAG / 数据分析三路分发机制 </font>
+ <font style="background-color:rgb(255,245,235);"> 实现自然语言转 SQL 能力，支持用户通过提问自动生成并执行查询语句 </font>
+ <font style="background-color:rgb(255,245,235);"> 搭建电商业务数据库（用户、商品、订单、订单明细），支撑多维度数据分析 </font>
+ <font style="background-color:rgb(255,245,235);"> 构建知识库（RAG），完成文档分段、Embedding、混合检索与结果生成 </font>
+ <font style="background-color:rgb(255,245,235);"> 设计数据分析结果自动总结逻辑，实现查询结果向自然语言解释的转化 </font>
+ <font style="background-color:rgb(255,245,235);"> 实现基于 ECharts 的数据可视化能力（折线图 / 柱状图 / 饼图） </font>
+ <font style="background-color:rgb(255,245,235);"> 优化 Prompt 设计与结构化输出（JSON），提升模型稳定性与可控性 </font>

#### <font style="background-color:rgb(255,245,235);">项目结果</font>
+ <font style="background-color:rgb(255,245,235);"> 实现自然语言 → SQL → 数据分析 → 可视化的端到端自动化流程 </font>
+ <font style="background-color:rgb(255,245,235);"> 支持数据查询、知识问答、分析解释三类核心能力统一入口 </font>
+ <font style="background-color:rgb(255,245,235);"> 用户无需掌握 SQL，即可完成数据分析，使用门槛显著降低 </font>
+ <font style="background-color:rgb(255,245,235);"> 分析效率提升约 70%+，减少人工查询与整理成本 </font>
+ <font style="background-color:rgb(255,245,235);"> 系统具备良好的扩展性，可快速迁移至其他业务场景（金融 / 运营 / BI分析等）</font>

## 7.4 可拓展业务方向
同学们写简历，可以拓展的业务方向包括：

**1、智能BI数据分析系统** 将系统应用于企业数据分析场景，实现自然语言查询数据、自动生成图表与分析结论，降低传统BI工具使用门槛，提升数据决策效率。

**2、企业数据助手（Data Copilot）** 应用于企业内部数据平台，支持员工通过自然语言查询业务数据（销售、用户、运营等），实现数据民主化与自助分析能力。

**3、运营数据分析与增长系统** 用于互联网或电商运营场景，对用户增长、转化率、留存等核心指标进行自动分析，并输出优化建议，辅助运营决策。

**5、行业垂直数据分析系统** 基于当前架构可快速迁移至不同领域：

 金融：财务分析、风控数据分析 

 医疗：患者数据分析与辅助决策 

 物流：订单与配送效率分析 

 制造：生产数据与质量监控 

 教育，保险，政务

**6、自动报表与数据可视化系统** 将系统应用于企业报表场景，实现自动生成日报、周报、月报，并结合图表进行可视化展示，减少人工整理工作量。

## 7.5 项目优化点
**优化点1：**数据表结构写死在提示词中，经过优化后，我才能自动获取到数据库的表结构。拿到表结构后，再经过自动分析。

**优化点2：**做完NL2SQL，后面增加了RAG模块。

**优化点3：**对大模型幻觉做一些处理，一开始优化了提示词，后面，增加了异常处理模块，直到大模型输出正确sql为止。

**优化点4：**一开始我们只输出一条sql，后面增加了输出多个sql，增加业务的复杂查询能力。

**简历参考：**

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787855032657-98ba55ce-fbb0-4b61-a67d-532144ad21d2.png" width="985" title="" crop="0,0,1,1" id="ua9bf0d2a" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787855032492-9badf24f-5c7b-4652-96e9-72154bd625a3.png" width="1329" title="" crop="0,0,1,1" id="u2d8b4513" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787855032632-15efe298-2f3b-4f6a-90d9-ec35aa688f67.png" width="793" title="" crop="0,0,1,1" id="u982c15e9" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787855032576-f582e8fa-de0a-401e-99d8-189b42e0d566.png" width="931" title="" crop="0,0,1,1" id="u99dbe888" class="ne-image">

<img src="https://cdn.nlark.com/yuque/0/2026/png/36194454/1787855032455-e6b0da02-ae38-49a1-a37f-5939919c1b1b.png" width="970" title="" crop="0,0,1,1" id="uac53b451" class="ne-image">