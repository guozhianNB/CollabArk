# MYD-JMX95X 硬件资料索引（Index）  V1.1

> 本文件位于资料目录**第一级**，作为整个资料包的入口索引。编制日期：2026-10-29
> 产品：MYD-JMX95 开发板（含核心板 MYC-JMX95 · NXP i.MX95 · SMARC 2.2，兼容 2.1）
> 本索引提供中文版（本文件）与英文版 `00-Hardware_Index_MYD-JMX95.md`，可按阅读习惯选择查阅。

## 一、这个包里有什么（目录导航）

| 目录 | 内容 | 文件数 |
|---|---|---|
| `01_Documents/` | 手册与引脚表（中文/英文 PDF + PinList xlsx/html） | 8 |
| `02_Schematic_PCB/` | 载板 MYB-SMARC 原理图 / PCB / 丝印（SoM 侧见 03） | 5 |
| `03_Mechanical/` | 机械与 3D 资源（2D-DXF / 3D-STEP / Dimensions / 渲染图） | 18 |
| `04_Component_Datasheet/` | 关键元器件规格书 | 32 |
| **本文件** | 资料索引（入口） | 1 |

## 二、按需求找资料

| 我需要… | 去哪里看 |
|---|---|
| 核心板规格 / 选型 / 电气参数 | `01_Documents/chinese/MYC-JMX95_产品手册-V1.1.pdf` |
| 载板（开发板）接口与使用 | `01_Documents/chinese/MYD-JMX95-硬件用户手册-V1.1.pdf` |
| 设计参考 / 供电与 Layout 建议 | `01_Documents/chinese/MYC-JMX95_硬件设计指南-V1.1.pdf` |
| 引脚定义与复用功能 | `01_Documents/MYC-JMX95_PinList-V1.1.xlsx` / `.html` |
| 英文手册（产品 / 用户 / 设计指南） | `01_Documents/english/` |
| 载板原理图 / PCB / 丝印 | `02_Schematic_PCB/` |
| 二维图 / 三维模型 / 尺寸图 | `03_Mechanical/` |
| 元器件规格书 | `04_Component_Datasheet/` |

## 三、获取与支持

### 3.1 公开获取（随本包发布）
- 全部硬件资料（手册、PinList、原理图 PDF、机械图、元器件规格书）：随本包提供，或到官网 https://www.myir.cn 按型号 **MYD-JMX95 / MYC-JMX95** 检索下载。

### 3.2 需联系米尔获取（销售 / 技术支持）
- 载板原始设计文件 `MYB-SMARC_V10.DSN`（OrCAD）、`MYB-SMARC_V10.brd`（Allegro）
- **物料清单（BOM）**：可由上述原理图直接导出，本包未单列文件
- 三维模型 STEP 与二维 DXF：见 `03_Mechanical/`

### 3.3 不在本包范围（由其他团队/渠道发布）
- **软件 / BSP / 镜像 / 驱动 / 设备树**：软件团队单独发布
- **安全能力（安全启动 / 可信平台模块 / 合规声明）**：安全侧单独提供
- **认证证书（CE / RoHS / REACH / 冲突矿产）**：按目标市场另行提供

### 3.4 联系方式
- 销售邮箱：sales.cn@myir.cn ｜ 官网：https://www.myir.cn
- 技术支持：见各手册「附录三 技术支持说明」
- **本轮资料版本**：V1.1（2026-10-29）

> 注：资料开放范围（哪些需签 NDA / 走审批）请以商务口径为准，如有正式政策文本可替换本节 3.2。

## 四、资料清单（完整文件列表）

### 顶层
- `00-硬件资料索引_MYD-JMX95.md`（本文件，中文版）
- `00-Hardware_Index_MYD-JMX95.md`（英文版 / English）

### 01_Documents/
- `MYC-JMX95_PinList-V1.1.xlsx`
- `MYC-JMX95_PinList-V1.1.html`
- `chinese/MYC-JMX95_产品手册-V1.1.pdf`
- `chinese/MYC-JMX95_硬件设计指南-V1.1.pdf`
- `chinese/MYD-JMX95-硬件用户手册-V1.1.pdf`
- `english/MYC-JMX95_Product_Manual_V1.1.pdf`
- `english/MYD-JMX95_Hardware_Users_Manual_V1.1.pdf`
- `english/MYC-JMX95_Hardware_Design_Guide_V1.1.pdf`

### 02_Schematic_PCB/
- `MYB-SMARC_V10.DSN`
- `MYB-SMARC_V10.brd`
- `MYB-SMARC_V10.pdf`
- `Silkscreen/MYB-SMARC_V10-BOT.pdf`
- `Silkscreen/MYB-SMARC_V10-TOP.pdf`

### 03_Mechanical/
- `MYB-SMARC_V10/2D-DXF/MYB-SMARC_V10-BOT.dxf`
- `MYB-SMARC_V10/2D-DXF/MYB-SMARC_V10-TOP.dxf`
- `MYB-SMARC_V10/3D-Render/MYB-SMARC_V10-BOT1.png`
- `MYB-SMARC_V10/3D-Render/MYB-SMARC_V10-BOT2.png`
- `MYB-SMARC_V10/3D-Render/MYB-SMARC_V10-TOP1.png`
- `MYB-SMARC_V10/3D-Render/MYB-SMARC_V10-TOP2.png`
- `MYB-SMARC_V10/3D-STEP/myb-smarc_v10_asm.stp`
- `MYB-SMARC_V10/Dimensions/3d-myb-smarc_v10.pdf`
- `MYB-SMARC_V10/Dimensions/myb-smarc_v10.pdf`
- `MYC-JMX95_V10/2D-DXF/MYC-JMX95_V10-BOT.dxf`
- `MYC-JMX95_V10/2D-DXF/MYC-JMX95_V10-TOP.dxf`
- `MYC-JMX95_V10/3D-Render/MYC-JMX95_V10-BOT1.png`
- `MYC-JMX95_V10/3D-Render/MYC-JMX95_V10-BOT2.png`
- `MYC-JMX95_V10/3D-Render/MYC-JMX95_V10-TOP1.png`
- `MYC-JMX95_V10/3D-Render/MYC-JMX95_V10-TOP2.png`
- `MYC-JMX95_V10/3D-STEP/myc-jmx95_v10_asm.stp`
- `MYC-JMX95_V10/Dimensions/3d-myc-jmx95_v10.pdf`
- `MYC-JMX95_V10/Dimensions/myc-jmx95_v10.pdf`

### 04_Component_Datasheet/
- `704-06700003-A.pdf`
- `A1251-2A_1.25-2A.pdf`
- `ANB0150x-411-R-4代端子座-规格书_FX.pdf`
- `AN_SM8082A.pdf`
- `APCI0105-H=4.2_B-KEY.pdf`
- `APCI0146-P001A.pdf`
- `B0505S-1WR3.pdf`
- `CH342F_WCH.pdf`
- `ES8390_Everest.pdf`
- `FC-SMA271-.pdf`
- `JYJUSB-SF013K.pdf`
- `NSI1042C-DSWVR_NOVOSENSE.pdf`
- `NSI1050-DDBR.pdf`
- `NSi83085A.pdf`
- `NSi83085E-DSWR_NOVOSENSE.pdf`
- `NX5P3090.pdf`
- `PCA9507D_NXP.pdf`
- `PTN5110NHQZ.pdf`
- `QJ51191-LFB4-7F.pdf`
- `RTL8211FS-CG_DataSheet_1.7.pdf`
- `RX-8025T.pdf`
- `RY3408_Datasheet_V1.0.0.pdf`
- `SM8082AAAC_Silergy.pdf`
- `SM8103ADC_Silergy.pdf`
- `SN74AVC4T245PWR_TI.pdf`
- `SY8308RBC_Silergy.pdf`
- `TPT3232E.pdf`
- `TXS0102DCTR_TI.pdf`
- `ULO-TB02-15RHCM-3.5-2x10P-3000A.pdf`
- `USB_C_Foxconn_UT12111-B1609-7F.pdf`
- `XUTS-2218-0127.pdf`
- `YJL2305A_YJ.pdf`
