# 北京地铁 S410 · TF2

地下岛式站参考[国贸站 1 号线站台和站厅布局](https://zh.wikipedia.org/wiki/国贸站_(北京市)#车站结构)，地下一层侧式站参考[北京市交通委员会对八角游乐园站改造前格局的说明](https://jtw.beijing.gov.cn/zmhd/jtdjt/202511/t20251127_4308097.html)。站体尺寸、出入口和室内陈设按游戏需要设计，未建国贸站 10 号线换乘部分。两站采用无屏蔽门的开放站台，灯箱图案由建模脚本生成。

地面岛式站参考[四惠站的车站结构](https://zh.wikipedia.org/wiki/四惠站#车站结构)，保留地面岛台和二层站厅，按一座岛台、两条线路重新布局。站房、入口和天窗均为本项目建模。

高架侧式站的网格和材质由本项目生成。建筑配色与钢柱造型参考[《北京日报》对八通线车站设计的报道](https://news.sina.com.cn/c/2003-11-05/13461061498s.shtml)。站厅通道、桥墩、楼梯和站台布置为游戏适配设计。

源车为本地 DKZ4G_Project / PreCBTC_S410 的 S4101 至 S4106。保留 S410 车号和客室线路图，改为 TF2 网格、分级细节、材质和运动节点。新增灯面与动态站名屏按原有网格定位。以下保留原工程关于驾驶室参考与元件的署名信息。

运行声音引用 TF2 自带音效。开关门提示、门机及落锁声取自项目提供的实拍录像 `VID_20260806_095847_HDR10PLUS.mp4`，主要取样区间为 01:31–01:35 和 01:56–02:00，经剪辑、滤波和电平调整后转为 44.1 kHz 单声道 PCM。原视频不随包分发。

# DKZ4G S410 · 素材与录音来源

## 驾驶台与电气柜

以 N509FZ 拍摄的 [01 0116 驾驶室照片](https://commons.wikimedia.org/wiki/File:Driving_cab_of_01_0116_%2820210526145054%29.jpg) 量取透视和位置。原图许可为 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。原工程的原图对照页 用本机原文件显示局部视野，标点另作图层。该车与模型的车号不同。电气柜、DMI 和雨刷按用户提供的近照补充。照片仅作几何和布局参考，游戏里的仪表图层、文字、按钮和灯位按模型重新制作。

元件来自 [FreeCAD Parts Library](https://github.com/FreeCAD/FreeCAD-library/tree/abe9eaf5243196137c68b25dda740b30dae6a423/Electrical%20Parts)，按 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) 署名。[库内许可原文](https://github.com/FreeCAD/FreeCAD-library/blob/abe9eaf5243196137c68b25dda740b30dae6a423/LICENSE-Assets)和[本地副本](LICENSE-Assets.txt)均可查阅。

导入时将 STEP 曲面三角化，去掉隐藏件，分离固定壳体、按钮帽和拨柄，更换材质并按照片调整外露尺度与动作轴。通用断路器和按钮用于近似可见结构，实车型号仍待确认。

| 图源 | 作者 | 原文件 SHA-256 |
|---|---|---|
| [Schneider_EZ9F16110_MCB.step](https://github.com/FreeCAD/FreeCAD-library/blob/abe9eaf5243196137c68b25dda740b30dae6a423/Electrical%20Parts/Breakers/Schneider_EZ9F16110_MCB/Schneider_EZ9F16110_MCB.step) | Charles Fox | 58325292174a9bdb2d1d7397c930e6c5230701db28e7b55f7f85e33cdf79c604 |
| [Blue Push-button - 22 mm.step](https://github.com/FreeCAD/FreeCAD-library/blob/abe9eaf5243196137c68b25dda740b30dae6a423/Electrical%20Parts/Push%20buttons/Blue%20Push-button%20-%2022%20mm.step) | Henrique Enzweiler | 21d285b8e15458f15cd7f2c0917c9f06424ef8cb734a40519fa08ef62059a586 |
| [Emergency stop mushroom head push-button - 22 mm.step](https://github.com/FreeCAD/FreeCAD-library/blob/abe9eaf5243196137c68b25dda740b30dae6a423/Electrical%20Parts/Push%20buttons/Emergency%20stop%20mushroom%20head%20push-button%20-%2022%20mm.step) | Henrique Enzweiler | b612e2c08da28fd4d9d6555ebb0b3d37819638f8f5fc76af9c6d5b3ecd9e6e8d |
| [Green Push-button - 22 mm.step](https://github.com/FreeCAD/FreeCAD-library/blob/abe9eaf5243196137c68b25dda740b30dae6a423/Electrical%20Parts/Push%20buttons/Green%20Push-button%20-%2022%20mm.step) | Henrique Enzweiler | f25cf8e88b15c862c13408ebc8686aff19fb350690c76f713a104c3e891927de |
| [Red Push-button - 22 mm.step](https://github.com/FreeCAD/FreeCAD-library/blob/abe9eaf5243196137c68b25dda740b30dae6a423/Electrical%20Parts/Push%20buttons/Red%20Push-button%20-%2022%20mm.step) | Henrique Enzweiler | d97fe5ab8c3dbc015d1187301b9fc8ad9e31aeb668900a042bf90b98fe4f9a1b |
