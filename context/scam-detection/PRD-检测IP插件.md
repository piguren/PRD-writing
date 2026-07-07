Rex V3 检测IP插件
1.  需求背景
1. Rex目前存在“一人卖号、多账号共享账号、一号多人代替工作” 的问题。
2. 目前甲方对我们提供的标注员质量、账号安全性有所质疑，需要快速“补信用”。
2. 需求目标
1. 识别真正的风险账号并标记，为项目同事提供需手动多方审核的名单
2. 支持将异常用户移除岗位
3. 需求详情
3.1 流程图
[图片]
3.2 详细功能说明
3.2.1 新Profile Menu顺序+按钮
- Work Status Update（新）
- Profile
- My Jobs → Applications
- My Reviews → Review Tasks
- Earnings （Payment相关功能迁移至此页面，详情请见Rex V3 Payment相关功能迁移）
- Notifications
- Refer & Earn
- Sign out（按钮）
3.2.2 Work Status Update（新） - 弹窗设计可复用
- 标题：Request Work Status Change
- 字段（全部为必填项）：
  - Date Range：时间筛选器
  - Destination 
    - Country/Region：下拉单选
    - State/Province：下拉框单选
    - City：下拉框（或文本框）
  - Reason for change：文本框
- 按钮：
  - Cancel
  - Submit
3.2.3 全局banner+弹窗提醒
- 位置：所有页面的顶部，滑动时保持置顶
- 展示条件（互为“且”）：
  - 已登录
  - Profile和Persona验证（待定 - 现在有多少任务上的用户验证成功了？）均为Approved
  - 未安装插件
- 文案：Security Update Required
- 按钮：Learn More
  - 点击后出现弹窗
  - 标题：Security Update Required
  - Body文案：To ensure account security and prevent unauthorized access, all users are required to install the Rex Identity Verification Extension. You must install this extension to continue your work on Rex.
  - 按钮：Install Now
    - 交互：点击后，根据当前浏览器判断打开哪个页面（Chrome / Firefox / Edge对应的插件商店）；如果不是这三个浏览器，按钮下展示提示：“Your browser isn’t supported. We recommend using Chrome for the best experience.”
  - 底部提示：Having trouble? Contact your project lead for support.
3.3 原型图
3.3.1 低保真
[图片]
[图片]
3.3.2 高保真