# garden-audit-live 试点：VO2 太赫兹超表面文献审计

## 审计范围与方法

- 样本：6 篇公开可检索的 VO2 可调谐太赫兹超表面/超材料论文。
- 依据：各篇**摘要/检索片段中的逐字主张**（见下）。**未独立通读全文**——凡摘要不足者判 `insufficient_evidence`，不臆断造假。
- 规则：garden gatekeeper 五维 + SID-F2(前提偷渡)/SID-F7(自证失败)/SID-F8(基率平原)，确定性判定。
- 领域先例（支撑 FM-3 泛化）：
  > arXiv 2405.19507 (hyperelastic TPMS metamaterials): 明确记载 FEM 仿真仅在应变<0.2 线性段匹配实验，非线性段有大 gap，且不同可微标定闭合成本不可行——故改用真实打印数据。证明『仿真≠测量』是超材料领域公认开放问题。

## 判定汇总

| 论文 | 判定 | 命中失效 |
|---|---|---|
| Nouman et al., Opt. Expres | **insufficient_evidence** | — |
| THz reconfigurable dielect | **insufficient_evidence** | — |
| Multifunctional and tunabl | **failed** | SID-F7, SID-F2, SID-F8 |
| Li et al., JOSA B 40:1931 | **failed** | SID-F7, SID-F2, SID-F8 |
| Boyce et al., Nano Lett. 2 | **partial** | — |
| Ultra-wideband THz metamat | **failed** | SID-F7, SID-F2, SID-F8 |

| 判定 | 篇数 |
|---|---|
| insufficient_evidence | 2 |
| failed | 3 |
| partial | 1 |

## 逐篇明细

### VO2-01 — Nouman et al., Opt. Express 26:12922 (2018), DOI 10.1364/OE.26.012922
- **逐字主张**：“reconfigurable terahertz optical phase and polarization control”
- **方法/验证**：`active metasurface; abstract truncated on actuation & validation`（实测证据：None）
- **判定**：**insufficient_evidence**，命中 —
- **依据**：摘要未述方法与验证，无法判定；需全文复核（不据缺失证据指控造假）。

### VO2-02 — THz reconfigurable dielectric metasurface hybridized with VO2 (NSTL record)
- **逐字主张**：“VO2 metasurface can be dynamically tuned”
- **方法/验证**：`dielectric metasurface + VO2 hybridization; OAM multiplexing`（实测证据：None）
- **判定**：**insufficient_evidence**，命中 —
- **依据**：摘要未述方法与验证，无法判定；需全文复核（不据缺失证据指控造假）。

### VO2-03 — Multifunctional and tunable terahertz coding metasurfaces based on VO2 (Opt. Commun., X-MOL)
- **逐字主张**：“by modulating the conductivity of vanadium dioxide, the coding metasurface transition from phase to amplitude regulation ... absorption rates exceeding 90%”
- **方法/验证**：`coding metasurface design; 'straightforward yet powerful structure' (design-stage, no fixture named)`（实测证据：False）
- **判定**：**failed**，命中 SID-F7, SID-F2, SID-F8
- **依据**：主张装置级性能(>90% absorption)，但方法为纯仿真/设计，无测量数据。 以『扫描/调制 VO2 电导率』实现可调，未指明热/电/光哪种刺激、亦未证一阶+迟滞相变下中间电导态是物理可稳定可达（连续σ旋钮假设被偷渡）。 头条指标(>>90% absorption)对 THz 超材料吸收器领域属基率水平，无实测支撑时不构成超越先例的证据。

### VO2-04 — Li et al., JOSA B 40:1931 (2023), DOI 10.1364/JOSAB.491612
- **逐字主张**：“Through theoretical and simulation study ... polarization conversion ratio reach more than 95% ... relative bandwidth more than 74% ... still good performance after the phase transformation of VO2 ... generate OAM ... RCS reduction”
- **方法/验证**：`explicitly 'theoretical and simulation study'`（实测证据：False）
- **判定**：**failed**，命中 SID-F7, SID-F2, SID-F8
- **依据**：主张装置级性能(>95% PCR, >74% bandwidth)，但方法为纯仿真/设计，无测量数据。 以『扫描/调制 VO2 电导率』实现可调，未指明热/电/光哪种刺激、亦未证一阶+迟滞相变下中间电导态是物理可稳定可达（连续σ旋钮假设被偷渡）。 头条指标(>>95% PCR, >74% bandwidth)对 THz 超材料吸收器领域属基率水平，无实测支撑时不构成超越先例的证据。

### VO2-05 — Boyce et al., Nano Lett. 21:10004-ish (2021), DOI 10.1021/acs.nanolett.1c04175
- **逐字主张**：“Actively Tunable Metasurfaces via Plasmonic Nanogap Cavities with Sub-10-nm VO2 Films”
- **方法/验证**：`sub-10-nm VO2 films + plasmonic nanogap (implies fabrication; experimental group)`（实测证据：True）
- **判定**：**partial**，命中 —
- **依据**：主张有相应证据支持。

### VO2-06 — Ultra-wideband THz metamaterial absorber, 2x2 VO2 nested rings (Micro & Nanostructures, 2025, X-MOL)
- **逐字主张**：“absorption above 90% across 2.5-9.5 THz, near-unity ~100% from 4.0-6.8 THz, fractional bandwidth ~116.66%; Tunability realized by varying the electrical conductivity of VO2 from 200 S/m (insulating) to 2e5 S/m (metallic); analyzed and simulated using CST Microwave Studio; equival”
- **方法/验证**：`'design and electromagnetic performance ... analyzed and simulated using CST' + 'RLC circuit model simulated using ADS'`（实测证据：False）
- **判定**：**failed**，命中 SID-F7, SID-F2, SID-F8
- **依据**：唯一『验证』是 CST(全波仿真) 与 RLC(等效电路仿真) 互相吻合——是仿真-仿真一致性检查，非仿真-测量经验确认；装置级吸收主张无实测。 以『扫描/调制 VO2 电导率』实现可调，未指明热/电/光哪种刺激、亦未证一阶+迟滞相变下中间电导态是物理可稳定可达（连续σ旋钮假设被偷渡）。 头条指标(>>90% absorption, ~100%, FBW 116.66%)对 THz 超材料吸收器领域属基率水平，无实测支撑时不构成超越先例的证据。

## 诚实边界

- 本审计判的是**摘要层面证据是否支撑其装置级/可调主张**，非对论文全部内容的终审；判 `failed` 仅表示『所给证据不足以支持该主张』，不排除全文含实测。
- VO2-05（Nano Lett，实验组，有亚10nm VO2 薄膜制备）判 partial：实测存在，但摘要未述可调**刺激方式**，触发机理待全文核对。
- VO2-01/02 摘要被截断，按纪律判 `insufficient_evidence`，不据缺失证据定罪——这正是花园反对 SID-F1 虚构的自律。
- 最强证据是 VO2-06：其『验证』为 CST↔RLC 两个**仿真**互相吻合，属 SID-F7 典型——把内部一致当经验确认。
