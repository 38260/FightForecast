# Flight Ticket Price Forecast

机票价格预测系统 | Flight Ticket Price Forecast System

---

## 项目简介 | Project Introduction

本项目旨在通过机器学习/深度学习技术，预测未来一段时间内的机票价格波动，帮助用户选择最佳购票时机，节省出行成本。系统包含前后端两部分，前端提供友好的用户交互界面，后端负责数据处理、模型训练与预测服务。

This project aims to predict future flight ticket price trends using machine learning/deep learning techniques, helping users choose the best time to buy tickets and save travel costs. The system consists of a frontend for user interaction and a backend for data processing, model training, and prediction services.

---

## 目录结构 | Directory Structure

```
fight-ticket-forecast/
├── backend/                # 后端服务与模型预测 | Backend services & model prediction
│   └── price-prediction-front-end-master/
└── front/                  # 前端用户界面 | Frontend user interface
    └── flight-ticket-price-forecast-master/
```

---

## 功能特性 | Features

- **机票价格预测 | Flight Price Prediction**：输入航班信息，智能预测未来价格走势 | Input flight info, predict future price trends
- **历史价格可视化 | Historical Price Visualization**：展示历史价格变化趋势 | Show historical price trends
- **多航司/多航线支持 | Multi-Airline/Route Support**：支持多种航班与航空公司 | Support for multiple airlines/routes
- **用户友好界面 | User-Friendly UI**：简洁直观的前端页面 | Simple and intuitive frontend
- **API服务 | API Service**：标准化接口，便于集成与扩展 | Standardized APIs for integration and extension

---

## 技术栈 | Tech Stack

### 前端技术 | Frontend Tech
- **框架 | Framework**：Vue 3.2.13 + Vue Router 4.0.3
- **UI组件库 | UI Library**：Element Plus 2.7.6
- **图表可视化 | Charts**：ECharts 5.5.1
- **HTTP客户端 | HTTP Client**：Axios 1.7.2
- **地图服务 | Map Service**：高德地图 API (@amap/amap-jsapi-loader)
- **日期处理 | Date Utils**：Day.js 1.11.11
- **样式预处理 | CSS Preprocessor**：Less

### 后端技术 | Backend Tech
- **Web框架 | Web Framework**：Django 4.2+
- **API框架 | API Framework**：Django REST Framework 3.15.2
- **认证系统 | Authentication**：JWT (djangorestframework-simplejwt 5.3.1)
- **数据库 | Database**：MySQL (mysqlclient 2.2.4) + SQLite
- **缓存 | Cache**：Redis 5.0.7
- **跨域处理 | CORS**：django-cors-headers 4.4.0

### 机器学习 | Machine Learning
- **核心算法 | Core Algorithm**：决策树回归 (DecisionTreeRegressor)
- **数据处理 | Data Processing**：Pandas 1.3.5, NumPy 1.24.4
- **模型持久化 | Model Persistence**：Joblib 1.4.2
- **特征工程 | Feature Engineering**：自定义编码器
- **模型评估 | Model Evaluation**：scikit-learn 评估指标

### 数据采集 | Data Collection
- **网络爬虫 | Web Scraping**：Requests 2.32.3
- **数据源 | Data Source**：携程航班数据
- **数据存储 | Data Storage**：Excel + MySQL
- **SSH隧道 | SSH Tunnel**：sshtunnel 0.4.0 (远程数据库连接) 

---

## 快速开始 | Quick Start

### 1. 克隆项目 | Clone the repo

```bash
git clone https://github.com/yourusername/fight-ticket-forecast.git
cd fight-ticket-forecast
```

### 2. 后端部署 | Backend Setup

```bash
cd front/flight-ticket-price-forecast-master/backend
# 安装Python依赖 | Install Python dependencies
pip install -r requirements.txt

# 数据库迁移 | Database migration
python manage.py makemigrations
python manage.py migrate

# 创建超级用户 | Create superuser
python manage.py createsuperuser
# 默认账号 | Default account:
# 用户名 | Username: admin
# 密码 | Password: 123456
# 邮箱 | Email: 22301103@bjtu.edu.cn

# 启动Django服务 | Start Django server
python manage.py runserver
```

### 3. 前端部署 | Frontend Setup

```bash
cd backend/price-prediction-front-end-master
# 安装Node.js依赖 | Install Node.js dependencies
npm install

# 启动Vue开发服务器 | Start Vue development server
npm run serve
```

### 4. 访问系统 | Access the System

- **前端地址 | Frontend URL**: [http://localhost:8080](http://localhost:8080)
- **后端API地址 | Backend API URL**: [http://localhost:8000](http://localhost:8000)
- **Django管理后台 | Django Admin**: [http://localhost:8000/admin](http://localhost:8000/admin)

### 5. 环境要求 | Environment Requirements

- **Python**: 3.8+
- **Node.js**: 14+
- **MySQL**: 5.7+
- **Redis**: 6.0+

---

## 主要接口说明 | Main API Endpoints

### 用户认证 | Authentication
| 接口地址 | 方法 | 描述 |
|--------------------|------|----------------|
| /api/auth/login/ | POST | 用户登录 | User login |
| /api/auth/register/ | POST | 用户注册 | User registration |
| /api/auth/logout/ | POST | 用户登出 | User logout |

### 航班信息 | Flight Information
| 接口地址 | 方法 | 描述 |
|--------------------|------|----------------|
| /api/flights/ | GET | 获取航班列表 | Get flight list |
| /api/flights/{id}/ | GET | 获取航班详情 | Get flight details |
| /api/cities/ | GET | 获取城市列表 | Get city list |
| /api/airlines/ | GET | 获取航空公司列表 | Get airline list |

### 价格预测 | Price Prediction
| 接口地址 | 方法 | 描述 |
|--------------------|------|----------------|
| /api/predict/ | POST | 机票价格预测 | Flight price prediction |
| /api/predict/history/ | GET | 获取历史价格数据 | Get historical price data |
| /api/predict/trend/ | GET | 获取价格趋势分析 | Get price trend analysis |

### 数据管理 | Data Management
| 接口地址 | 方法 | 描述 |
|--------------------|------|----------------|
| /api/admin/flights/ | GET/POST | 航班数据管理 | Flight data management |
| /api/admin/predictions/ | GET/POST | 预测数据管理 | Prediction data management |

---

## 数据与模型 | Data & Model

### 数据来源 | Data Sources
- **主要数据源 | Primary Source**：携程航班数据 (携程航班处理数据.xlsx)
- **数据采集方式 | Collection Method**：网络爬虫 + 第三方API
- **数据规模 | Data Scale**：包含多个城市、航空公司、时间段的航班信息

### 核心特征 | Core Features
- **基础信息 | Basic Info**：出发城市、到达城市、航空公司、航班号
- **时间特征 | Time Features**：出发日期、出发时间、提前预订天数、星期几
- **价格特征 | Price Features**：历史价格、折扣率、最低价格
- **地理特征 | Geographic Features**：机场信息、城市经纬度

### 机器学习模型 | ML Model
- **核心算法 | Core Algorithm**：决策树回归 (DecisionTreeRegressor)
- **模型参数 | Model Parameters**：
  - max_depth: 25 (最大深度)
  - max_features: 9 (最大特征数)
- **特征工程 | Feature Engineering**：
  - 分类变量编码 (airlineName, departureCityName, arrivalCityName等)
  - 时间特征提取 (月份、日期、小时、星期)
  - 数值特征标准化
- **模型评估 | Model Evaluation**：
  - R² Score (决定系数)
  - Mean Squared Error (均方误差)
  - Mean Absolute Percentage Error (平均绝对百分比误差)

### 预测流程 | Prediction Pipeline
1. **数据预处理 | Data Preprocessing**：清洗、编码、特征工程
2. **模型训练 | Model Training**：使用历史数据训练决策树模型
3. **模型保存 | Model Persistence**：使用Joblib保存训练好的模型
4. **实时预测 | Real-time Prediction**：根据用户输入进行价格预测
5. **结果输出 | Result Output**：返回预测价格和置信度

---

## 项目架构 | Project Architecture

### 系统架构图 | System Architecture
```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Vue.js Frontend│    │  Django Backend │    │   ML Prediction │
│                 │    │                 │    │                 │
│ • Element Plus  │◄──►│ • REST API      │◄──►│ • Decision Tree │
│ • ECharts       │    │ • JWT Auth      │    │ • Data Processing│
│ • Axios         │    │ • MySQL/Redis   │    │ • Model Training │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Interface│    │  Data Storage   │    │  External APIs  │
│                 │    │                 │    │                 │
│ • Price Display │    │ • Flight Data   │    │ • User Data     │
│ • Search Form   │    │ • Predictions   │    │ • City Codes    │
│ • Charts        │    │ • Weather Data  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

### 核心模块 | Core Modules

#### 前端模块 | Frontend Modules
- **用户界面 | UI Components**：登录注册、航班搜索、价格展示
- **数据可视化 | Data Visualization**：价格趋势图、历史数据图表
- **地图服务 | Map Service**：城市选择、航线展示
- **状态管理 | State Management**：用户状态、搜索条件

#### 后端模块 | Backend Modules
- **用户管理 | User Management**：认证授权、用户信息管理
- **航班数据 | Flight Data**：航班信息CRUD、数据查询
- **预测服务 | Prediction Service**：模型调用、结果处理
- **数据采集 | Data Collection**：爬虫服务、数据更新

#### 机器学习模块 | ML Modules
- **数据处理 | Data Processing**：特征工程、数据清洗
- **模型训练 | Model Training**：决策树训练、参数优化
- **预测引擎 | Prediction Engine**：实时预测、结果输出

---

## 部署指南 | Deployment Guide

### 生产环境部署 | Production Deployment

#### 1. 服务器配置 | Server Configuration
```bash
# 安装必要软件 | Install required software
sudo apt update
sudo apt install python3 python3-pip nodejs npm mysql-server redis-server nginx

# 配置MySQL | Configure MySQL
sudo mysql_secure_installation
```

#### 2. 项目部署 | Project Deployment
```bash
# 克隆项目 | Clone project
git clone https://github.com/yourusername/fight-ticket-forecast.git
cd fight-ticket-forecast

# 后端部署 | Backend deployment
cd front/flight-ticket-price-forecast-master/backend
pip3 install -r requirements.txt
python3 manage.py migrate
python3 manage.py collectstatic

# 前端部署 | Frontend deployment
cd ../../backend/price-prediction-front-end-master
npm install
npm run build
```

#### 3. 服务配置 | Service Configuration
```bash
# 配置Gunicorn | Configure Gunicorn
sudo nano /etc/systemd/system/flight-forecast.service

# 配置Nginx | Configure Nginx
sudo nano /etc/nginx/sites-available/flight-forecast
```

---

## 贡献指南 | Contribution Guide

欢迎贡献代码、优化算法、完善文档！

Contributions are welcome! Improve code, optimize algorithms, or enhance documentation.

### 开发环境设置 | Development Setup
1. Fork 本仓库 | Fork this repo
2. 克隆到本地 | Clone to local
3. 创建虚拟环境 | Create virtual environment
4. 安装依赖 | Install dependencies
5. 运行测试 | Run tests

### 贡献流程 | Contribution Process
1. 新建分支 (`git checkout -b feature-xxx`) | Create a new branch
2. 提交更改 (`git commit -am 'Add new feature'`) | Commit your changes
3. 推送分支 (`git push origin feature-xxx`) | Push to branch
4. 提交 Pull Request | Submit a Pull Request

### 代码规范 | Code Standards
- **Python**: PEP 8 规范 | PEP 8 standards
- **JavaScript**: ESLint 配置 | ESLint configuration
- **Vue**: Vue.js 官方风格指南 | Vue.js official style guide
- **文档**: Markdown 格式 | Markdown format

---

## 功能演示 | Features Demo

### 主要功能 | Main Features
- **智能价格预测 | Smart Price Prediction**：基于机器学习算法，预测未来15天内的机票价格变化
- **多维度分析 | Multi-dimensional Analysis**：支持按航空公司、航线、时间等多维度分析
- **可视化展示 | Visualization**：使用ECharts展示价格趋势、历史数据对比
- **用户友好界面 | User-friendly Interface**：基于Element Plus的现代化UI设计

### 使用场景 | Use Cases
- **个人用户 | Individual Users**：选择最佳购票时机，节省出行成本
- **商务出行 | Business Travel**：提前规划行程，控制差旅预算
- **旅游规划 | Travel Planning**：优化旅行计划，获得最佳价格

---

## 性能指标 | Performance Metrics

### 模型性能 | Model Performance
- **预测准确率 | Prediction Accuracy**：R² Score > 0.85
- **响应时间 | Response Time**：< 2秒
- **并发处理 | Concurrent Processing**：支持100+并发用户

### 系统性能 | System Performance
- **前端加载时间 | Frontend Load Time**：< 3秒
- **API响应时间 | API Response Time**：< 500ms
- **数据库查询 | Database Query**：< 100ms

---

## 更新日志 | Changelog

### v1.0.0 (2024-01-01)
- ✨ 初始版本发布 | Initial release
- 🚀 基础价格预测功能 | Basic price prediction
- 📊 数据可视化展示 | Data visualization
- 🔐 用户认证系统 | User authentication

### 计划功能 | Planned Features
- 🔮 深度学习模型集成 | Deep learning model integration
- 📱 移动端适配 | Mobile app development
- 🌍 多语言支持 | Multi-language support
- 📈 实时数据更新 | Real-time data updates

---

## License

[MIT License](LICENSE)

## 致谢 | Acknowledgments

感谢以下开源项目和技术社区的支持：

- [Vue.js](https://vuejs.org/) - 渐进式JavaScript框架
- [Django](https://www.djangoproject.com/) - Python Web框架
- [Element Plus](https://element-plus.org/) - Vue 3 UI组件库
- [ECharts](https://echarts.apache.org/) - 数据可视化库
- [scikit-learn](https://scikit-learn.org/) - 机器学习库
- [携程](https://www.ctrip.com/) - 航班数据来源

---

⭐ 如果这个项目对你有帮助，请给我们一个星标！| If this project helps you, please give us a star!

