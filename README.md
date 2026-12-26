# LeetcodeHot100 · 力扣热题 100 讲

[在线阅读](https://shangqin.github.io/LeetcodeHot100/) · [下载完整 PDF（v0.3）](https://github.com/shangqin/LeetcodeHot100/releases/download/v0.3/LeetcodeHot100-v0.3.pdf) · [版本记录](https://github.com/shangqin/LeetcodeHot100/releases/tag/v0.3)

面向会写基础 C++、刚开始系统学习算法的读者。100 道题按 14 个专题编排，共 217 份 C++17 实现。每题从一组具体输入出发，先做直观解法，再找出重复计算或额外存储，逐步推导改进方案。每一步都分析时间和空间开销。

## v0.3 逐步图解

[按题查看 100 题的解法顺序、图解步骤和 PDF 起始页](docs/v0.3.md)

每种主要解法配分步图解。先在纸上算出下一步，再点「单步查看」核对。打印时所有步骤自动展开。解法对照表后说明每种方法的适用条件，以及时间、辅助空间和输入可否改写之间的取舍。

- [70. 爬楼梯](https://shangqin.github.io/LeetcodeHot100/070-climbing-stairs.html) 从递归、填表、滚动变量推到二进制快速倍增。
- [416. 分割等和子集](https://shangqin.github.io/LeetcodeHot100/416-partition-equal-subset-sum.html) 比较二维表、倒序更新和位集平移。

## 学习记录

- **继续阅读**　每道题分别保存上一次读到的小节和位置。首页可回到最近阅读的位置，打开指定小节链接时优先跳到该小节。
- **标记进度**　在目录或题目页选择「未开始」「练习中」「已掌握」。首页进度按已掌握的题数计算。阅读和收藏不会自动改变掌握程度。
- **星标收藏**　点击星形按钮即可收藏或取消收藏。勾选「只看收藏」后，仍可按关键词、专题、难度和进度筛选。
- **备份与恢复**　在首页「我的进度」中导出 JSON 文件。在另一个浏览器中导入，检查预览后确认替换。导入覆盖本站原记录，建议先导出当前备份。

记录只保存在当前浏览器的网站存储中，免登录，不上传、不自动同步。清除网站数据、退出隐私浏览或更换设备可能导致记录丢失。建议使用在线版或本地 HTTP 服务，直接打开本地文件时浏览器可能按文件隔离存储。PDF 只包含讲义内容。

## 从哪里开始

- [两数之和](https://shangqin.github.io/LeetcodeHot100/001-two-sum.html)　比较枚举、排序和哈希查找，观察为什么要先查后存。
- [接雨水](https://shangqin.github.io/LeetcodeHot100/042-trapping-rain-water.html)　从逐列计算走到前后缀最大值，再用双指针减少存储。
- [二叉树的直径](https://shangqin.github.io/LeetcodeHot100/543-diameter-of-binary-tree.html)　区分向父结点返回的高度与经过当前结点的路径长度。

网站支持按题号、题名、知识点和难度检索。每题都可逐步演示、复制代码、独立打印。完整 PDF 为 464 页 A4，含可点击目录和书签，双面长边翻转打印共 232 张纸。

题号和难度来自[力扣热题 HOT 100 题单](https://leetcode.cn/problem-list/2cktkvj/)。讲义使用独立编写的题意说明、示例与推导。第 253 题为会员题，采用自编会议排期问题讲解。代码按力扣接口独立使用，基础解法用于推导，部分不满足进阶限制。测试在本地运行，未提交在线判题。

## 构建和测试

网页构建只依赖 Python 3.10 及以上版本的标准库。无需抓取题面或登录力扣。

```sh
python3 build.py --pages
python3 scripts/check_site.py
python3 -m http.server 8000 --directory output
```

访问 [本地预览](http://localhost:8000/)。推送到 main 后，GitHub Actions 会在干净的目录中构建、测试并部署网页到 GitHub Pages。在线版的 PDF 按 VERSION 中的版本号直接链接到 GitHub Release。

题目顺序见 [chapters.py](chapters.py)。第 1 题使用独立模板，其余题源文件采用 [lessons/FORMAT.md](lessons/FORMAT.md) 中的格式。修改题解后，在项目根目录用 Clang 复核示例。

```sh
python3 check.py all
python3 scripts/test_two_sum.py
clang++ -std=c++17 -O2 tmp/test.cpp -o tmp/test
tmp/test
```

## 导出本地打印版

需另装 Chrome、中文字体、Node.js、Playwright 和 pypdf。参考输出使用 macOS 的苹方字体。字体与浏览器版本可能影响分页。

```sh
python3 -m pip install pypdf==6.21.4
npm install --no-save --no-package-lock playwright
python3 build.py
node scripts/webcheck.cjs
node scripts/studycheck.cjs
node scripts/print.cjs
python3 bind.py
```

不带参数的构建使用本地 PDF 链接。合并后的 PDF 位于 output/pdf，文件名包含版本号。可以用 python3 package_site.py 制作个人离线包。发布时只上传带版本号的完整 PDF，生成目录和本地缓存不进入 Git。
