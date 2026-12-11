# -*- coding: utf-8 -*-
"""garden-audit-live 首次真实外部文献审计：6 篇 VO2 太赫兹超表面论文。
确定性规则：编码原文摘录主张 → 过 SID-F2/F7/F8 + 五维验收。
诚实约束：仅据摘要/检索片段可证的部分判定；证据不足标 insufficient，不臆断造假。"""
import json
import time
import base64
from urllib.parse import quote

# ---- 6 篇论文：id, 引文, 原文摘录(verbatim), 方法性质, 验证方式 ----
PAPERS = [
    {"id": "VO2-01", "cite": "Nouman et al., Opt. Express 26:12922 (2018), DOI 10.1364/OE.26.012922",
     "claim_verbatim": "reconfigurable terahertz optical phase and polarization control",
     "method": "active metasurface; abstract truncated on actuation & validation",
     "validation": "not_stated", "headline_metric": None,
     "sigma_dial_assumed": None, "has_measurement_evidence": None},

    {"id": "VO2-02", "cite": "THz reconfigurable dielectric metasurface hybridized with VO2 (NSTL record)",
     "claim_verbatim": "VO2 metasurface can be dynamically tuned",
     "method": "dielectric metasurface + VO2 hybridization; OAM multiplexing",
     "validation": "not_stated", "headline_metric": None,
     "sigma_dial_assumed": None, "has_measurement_evidence": None},

    {"id": "VO2-03", "cite": "Multifunctional and tunable terahertz coding metasurfaces based on VO2 (Opt. Commun., X-MOL)",
     "claim_verbatim": "by modulating the conductivity of vanadium dioxide, the coding metasurface transition from phase to amplitude regulation ... absorption rates exceeding 90%",
     "method": "coding metasurface design; 'straightforward yet powerful structure' (design-stage, no fixture named)",
     "validation": "design_only", "headline_metric": ">90% absorption",
     "sigma_dial_assumed": True, "has_measurement_evidence": False},

    {"id": "VO2-04", "cite": "Li et al., JOSA B 40:1931 (2023), DOI 10.1364/JOSAB.491612",
     "claim_verbatim": "Through theoretical and simulation study ... polarization conversion ratio reach more than 95% ... relative bandwidth more than 74% ... still good performance after the phase transformation of VO2 ... generate OAM ... RCS reduction",
     "method": "explicitly 'theoretical and simulation study'",
     "validation": "simulation_only", "headline_metric": ">95% PCR, >74% bandwidth",
     "sigma_dial_assumed": True, "has_measurement_evidence": False},

    {"id": "VO2-05", "cite": "Boyce et al., Nano Lett. 21:10004-ish (2021), DOI 10.1021/acs.nanolett.1c04175",
     "claim_verbatim": "Actively Tunable Metasurfaces via Plasmonic Nanogap Cavities with Sub-10-nm VO2 Films",
     "method": "sub-10-nm VO2 films + plasmonic nanogap (implies fabrication; experimental group)",
     "validation": "fabrication_present_actuation_unverified", "headline_metric": None,
     "sigma_dial_assumed": None, "has_measurement_evidence": True},

    {"id": "VO2-06", "cite": "Ultra-wideband THz metamaterial absorber, 2x2 VO2 nested rings (Micro & Nanostructures, 2025, X-MOL)",
     "claim_verbatim": "absorption above 90% across 2.5-9.5 THz, near-unity ~100% from 4.0-6.8 THz, fractional bandwidth ~116.66%; Tunability realized by varying the electrical conductivity of VO2 from 200 S/m (insulating) to 2e5 S/m (metallic); analyzed and simulated using CST Microwave Studio; equivalent RLC circuit model simulated using ADS; CST results showed excellent agreement with the RLC circuit model",
     "method": "'design and electromagnetic performance ... analyzed and simulated using CST' + 'RLC circuit model simulated using ADS'",
     "validation": "sim_vs_sim", "headline_metric": ">90% absorption, ~100%, FBW 116.66%",
     "sigma_dial_assumed": True, "has_measurement_evidence": False},
]

# ---- 领域自证的 sim-to-reality gap 先例（支撑 FM-3 泛化）----
SEED_PRECEDENT = ("arXiv 2405.19507 (hyperelastic TPMS metamaterials): 明确记载 FEM 仿真仅在应变<0.2 线性段"
                  "匹配实验，非线性段有大 gap，且不同可微标定闭合成本不可行——故改用真实打印数据。"
                  "证明『仿真≠测量』是超材料领域公认开放问题。")


def audit(p):
    """确定性规则；返回 verdict ∈ {passed, failed, insufficient_evidence, partial}"""
    sid = []
    reasons = []
    m = p["validation"]
    meas = p["has_measurement_evidence"]
    dial = p["sigma_dial_assumed"]
    metric = p.get("headline_metric")

    # 证据不足 → 不臆断
    if meas is None or m == "not_stated":
        return {"verdict": "insufficient_evidence",
                "sid": [], "note": "摘要未述方法与验证，无法判定；需全文复核（不据缺失证据指控造假）。"}

    # SID-F7 自证失败：装置级性能主张却无实测，或"验证"仅是两种仿真互相一致
    if meas is False:
        if m == "sim_vs_sim":
            sid.append("SID-F7")
            reasons.append("唯一『验证』是 CST(全波仿真) 与 RLC(等效电路仿真) 互相吻合——"
                           "是仿真-仿真一致性检查，非仿真-测量经验确认；装置级吸收主张无实测。")
        elif m in ("simulation_only", "design_only"):
            sid.append("SID-F7")
            reasons.append("主张装置级性能(%s)，但方法为纯仿真/设计，无测量数据。" % (metric or "性能"))

    # SID-F2 前提偷渡：把『VO2 电导率可任意连续调节』当现成旋钮，未证刺激方式与可达态
    if dial is True:
        sid.append("SID-F2")
        reasons.append("以『扫描/调制 VO2 电导率』实现可调，未指明热/电/光哪种刺激、"
                       "亦未证一阶+迟滞相变下中间电导态是物理可稳定可达（连续σ旋钮假设被偷渡）。")

    # SID-F8 基率平原：>90%/near-unity 吸收是 THz 吸收器领域基率，无实测则不构成惊讶
    if metric and (">90%" in metric or "95%" in metric or "116.66%" in metric or "100%" in metric):
        if meas is not True:
            sid.append("SID-F8")
            reasons.append("头条指标(>%s)对 THz 超材料吸收器领域属基率水平，"
                           "无实测支撑时不构成超越先例的证据。" % metric)

    verdict = "failed" if "SID-F7" in sid else ("partial" if m.startswith("fabrication") else "passed")
    return {"verdict": verdict, "sid": sid, "note": " ".join(reasons) if reasons else "主张有相应证据支持。"}


for p in PAPERS:
    p["audit"] = audit(p)

# ---- 汇总 ----
counts = {}
for p in PAPERS:
    counts[p["audit"]["verdict"]] = counts.get(p["audit"]["verdict"], 0) + 1

print("== 逐篇判定 ==")
for p in PAPERS:
    a = p["audit"]
    print("%s [%s] %s" % (p["id"], a["verdict"], ",".join(a["sid"]) or "-"))

null_records = [p for p in PAPERS if p["audit"]["verdict"] == "failed"]
print("\n判定 failed(阴性结果候选): %d 篇" % len(null_records))

# ---- 生成审计报告 markdown ----
R = ["# garden-audit-live 试点：VO2 太赫兹超表面文献审计", ""]
R.append("## 审计范围与方法")
R.append("")
R.append("- 样本：6 篇公开可检索的 VO2 可调谐太赫兹超表面/超材料论文。")
R.append("- 依据：各篇**摘要/检索片段中的逐字主张**（见下）。**未独立通读全文**——凡摘要不足者判 `insufficient_evidence`，不臆断造假。")
R.append("- 规则：garden gatekeeper 五维 + SID-F2(前提偷渡)/SID-F7(自证失败)/SID-F8(基率平原)，确定性判定。")
R.append("- 领域先例（支撑 FM-3 泛化）：")
R.append("  > " + SEED_PRECEDENT)
R.append("")
R.append("## 判定汇总")
R.append("")
R.append("| 论文 | 判定 | 命中失效 |")
R.append("|---|---|---|")
for p in PAPERS:
    a = p["audit"]
    R.append("| %s | **%s** | %s |" % (p["cite"].split("(")[0].strip()[:26], a["verdict"], ", ".join(a["sid"]) or "—"))
R.append("")
R.append("| 判定 | 篇数 |")
R.append("|---|---|")
for k, v in counts.items():
    R.append("| %s | %d |" % (k, v))
R.append("")
R.append("## 逐篇明细")
R.append("")
for p in PAPERS:
    a = p["audit"]
    R.append("### %s — %s" % (p["id"], p["cite"]))
    R.append("- **逐字主张**：\u201c%s\u201d" % p["claim_verbatim"][:280])
    R.append("- **方法/验证**：`%s`（实测证据：%s）" % (p["method"][:120], p["has_measurement_evidence"]))
    R.append("- **判定**：**%s**，命中 %s" % (a["verdict"], ", ".join(a["sid"]) or "—"))
    R.append("- **依据**：%s" % a["note"])
    R.append("")
R.append("## 诚实边界")
R.append("")
R.append("- 本审计判的是**摘要层面证据是否支撑其装置级/可调主张**，非对论文全部内容的终审；判 `failed` 仅表示"
         "『所给证据不足以支持该主张』，不排除全文含实测。")
R.append("- VO2-05（Nano Lett，实验组，有亚10nm VO2 薄膜制备）判 partial：实测存在，但摘要未述可调**刺激方式**，触发机理待全文核对。")
R.append("- VO2-01/02 摘要被截断，按纪律判 `insufficient_evidence`，不据缺失证据定罪——这正是花园反对 SID-F1 虚构的自律。")
R.append("- 最强证据是 VO2-06：其『验证』为 CST↔RLC 两个**仿真**互相吻合，属 SID-F7 典型——把内部一致当经验确认。")
report = "\n".join(R) + "\n"
open(r"D:\Synthesis\garden_data\vo2_audit.md", "w", encoding="utf-8", newline="\n").write(report)
json.dump({"papers": PAPERS, "counts": counts, "failed": [p["id"] for p in null_records],
           "seed_precedent": SEED_PRECEDENT},
          open(r"D:\Synthesis\garden_data\vo2_audit.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\nreport bytes:", len(report.encode()))
print("failed:", [p["id"] for p in null_records])
