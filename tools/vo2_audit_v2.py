# -*- coding: utf-8 -*-
"""VO2 太赫兹超表面文献审计 v2：扩到 16 篇，确定性规则 + Wilson 95% CI。
自我修正：F2 仅在'凭电导率σ扫描断言器件动态/实时可重构'时命中；刺激方式是否写明降级 F2。"""
import json
import math


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)


# 字段：stimulus_named(是否明确写热/电/光刺激), sigma_dial(仅凭σ扫描断言动态可重构),
# has_measurement(是否有该论文自己的实测), validation(方法性质), metric
P = [
 dict(id="VO2-01", cite="Nouman2018 Opt.Express 26:12922", claim="reconfigurable THz phase & polarization control",
      validation="not_stated", stimulus_named=None, sigma_dial=None, has_measurement=None, metric=None),
 dict(id="VO2-02", cite="THz reconfigurable dielectric metasurface w/ VO2", claim="VO2 metasurface dynamically tuned",
      validation="not_stated", stimulus_named=None, sigma_dial=None, has_measurement=None, metric=None),
 dict(id="VO2-03", cite="Multifunctional tunable THz coding metasurfaces VO2 (Opt.Commun.)",
      claim="by modulating conductivity of VO2 ... absorption rates exceeding 90%",
      validation="simulation_only", stimulus_named=False, sigma_dial=True, has_measurement=False, metric=">90%"),
 dict(id="VO2-04", cite="Li2023 JOSA B 40:1931", claim="through theoretical and simulation study ... PCR >95%",
      validation="simulation_only", stimulus_named=False, sigma_dial=True, has_measurement=False, metric=">95%"),
 dict(id="VO2-05", cite="Boyce2021 Nano Lett 10.1021/acs.nanolett.1c04175",
      claim="Actively tunable metasurfaces via plasmonic nanogap with sub-10nm VO2 films",
      validation="fabrication_present_actuation_unverified", stimulus_named=True, sigma_dial=None,
      has_measurement=True, metric=None),
 dict(id="VO2-06", cite="Ultra-wideband THz absorber 2x2 VO2 rings (Micro&Nano 2025)",
      claim="CST results showed excellent agreement with RLC circuit model; tunability by varying conductivity of VO2",
      validation="sim_vs_sim", stimulus_named=False, sigma_dial=True, has_measurement=False, metric=">90%, ~100%"),
 dict(id="VO2-07", cite="Liu2024 Physica Scripta 99(3) 10.1088/1402-4896/ad28e3",
      claim="a ... perfect absorber in the terahertz band is simulated and proposed ... absorption above 90%",
      validation="simulation_only", stimulus_named=False, sigma_dial=True, has_measurement=False, metric=">90%"),
 dict(id="VO2-08", cite="Han2026 AIP Advances 16:095115 10.1063/5.0346775",
      claim="proposed and numerically investigated by full-wave simulations (CST); by tuning conductivity of VO2 from 200 to 2e5 S/m, absorption continuously modulated 2.33%-99.96%",
      validation="simulation_only", stimulus_named=True, sigma_dial=True, has_measurement=False, metric=">90%, 99.96%"),
 dict(id="VO2-09", cite="Shi2026 Dalton Trans 10.1039/d6dt00113k",
      claim="modeled and numerically analyzed using COMSOL ... absorptance exceeding 90% ... (a fabrication process is described, but performance is not measured)",
      validation="simulation_only_fab_planned", stimulus_named=True, sigma_dial=True, has_measurement=False, metric=">90%, 105.34% FBW"),
 dict(id="VO2-10", cite="Niu2023 J.Phys.D 10.1088/1361-6463/acd7f7",
      claim="switchable MMA ... over 90% broadband absorption ... based on phase-transition of VO2",
      validation="simulation_only", stimulus_named=False, sigma_dial=True, has_measurement=False, metric=">90%"),
 dict(id="VO2-11", cite="Xing2023 Coatings 13:753 10.3390/coatings13040753",
      claim="Simulation results demonstrate the device acts as an absorber ... temperature-controlled phase change",
      validation="simulation_only", stimulus_named=True, sigma_dial=True, has_measurement=False, metric=None),
 dict(id="VO2-12", cite="Lei2019 Results in Physics 14:102405",
      claim="designed and simulated ... simulated temperature reaches or exceeds the phase transition point of VO2",
      validation="simulation_only", stimulus_named=True, sigma_dial=True, has_measurement=False, metric="near-perfect"),
 dict(id="VO2-13", cite="Tunable Broadband-Narrowband VO2+Graphene (antpedia)",
      claim="switching absorption properties are verified by computer simulation technology (CST) microwave study",
      validation="simulation_only", stimulus_named=False, sigma_dial=True, has_measurement=False, metric=">90%"),
 dict(id="VO2-14", cite="Actively Tunable Single Peak/Broadband VO2 (antpedia)",
      claim="the design ... is simulated using the finite element method ... control the temperature",
      validation="simulation_only", stimulus_named=True, sigma_dial=True, has_measurement=False, metric="perfect absorption"),
 dict(id="VO2-15", cite="Zhang2023 Lanzhou thesis (VO2 EIT-like/absorber)",
      claim="数值模拟结果 ... 吸收率分别达到 91.02%、95.81%、80.37%",
      validation="simulation_only", stimulus_named=False, sigma_dial=True, has_measurement=False, metric=">90%"),
 dict(id="VO2-16", cite="Chen&Liu2021 SPIE Proc 11909 10.1117/12.2605450",
      claim="Design of tunable dual-band absorber based on phase transition of VO2",
      validation="not_stated", stimulus_named=None, sigma_dial=None, has_measurement=None, metric=None),
]


def audit(p):
    sid, reasons = [], []
    v, meas = p["validation"], p["has_measurement"]
    if meas is None or v == "not_stated":
        return {"verdict": "insufficient_evidence", "sid": [],
                "note": "方法/验证在可检索摘要中未述，依纪律不臆断；需全文。"}
    # SID-F7 装置级主张无实测（含 CST↔RLC 仿真互验）
    if meas is False:
        sid.append("SID-F7")
        if v == "sim_vs_sim":
            reasons.append("唯一验证是两种仿真(CST 与 RLC)互相吻合，非仿真-实测。")
        elif v == "simulation_only_fab_planned":
            reasons.append("描述了制备流程，但性能主张仅来自 COMSOL 仿真，未实测。")
        else:
            reasons.append("主张装置级 THz 性能，方法为纯仿真，无该论文实测。")
    # SID-F2 收窄：仅凭σ(电导率)扫描断言'连续/实时动态可重构'。刺激方式写明→降级为部分
    if p["sigma_dial"] is True:
        if p["stimulus_named"]:
            sid.append("SID-F2(轻)")
            reasons.append("以扫描VO2电导率断言动态可调；已写明刺激为热，但仍未证一阶迟滞相变下连续中间态可稳定停留。")
        else:
            sid.append("SID-F2")
            reasons.append("以'调制/扫描VO2电导率'实现可调，既未指明刺激方式，也未证中间电导态物理可达且稳定。")
    # SID-F8 基率平原：>90%/near-perfect/高FBW 是该领域基率
    m = p.get("metric")
    if m and any(t in m for t in ("90", "95", "99", "100", "105.34", "near-perfect", "perfect")):
        if meas is not True:
            sid.append("SID-F8")
            reasons.append("头条吸收指标对 THz 超材料吸收器属基率水平(其引言亦综述大量>90%先例)，无实测则非超越证据。")
    verdict = "failed" if "SID-F7" in sid else ("partial" if v.startswith("fabrication") else "passed")
    return {"verdict": verdict, "sid": sid, "note": " ".join(reasons) or "主张有相应证据支持。"}


for p in P:
    p["audit"] = audit(p)

evaluable = [p for p in P if p["audit"]["verdict"] != "insufficient_evidence"]
nom = sum(1 for p in evaluable if p["audit"]["verdict"] == "failed")
lo, hi = wilson(nom, len(evaluable))
counts = {}
for p in P:
    counts[p["audit"]["verdict"]] = counts.get(p["audit"]["verdict"], 0) + 1

R = ["# VO2 太赫兹超表面文献审计 v2（16 篇 + 置信区间）", ""]
R.append("## 规模与判定")
R.append("")
R.append("- 样本：16 篇公开可检索 VO2 可调谐 THz 超表面/超材料论文（逐字摘录主张）。")
R.append("- 判定分布：%s" % ", ".join("%s=%d" % (k, v) for k, v in counts.items()))
R.append("- **核心观察（可发表级）**：在 %d 篇**可评估**论文中，**%d 篇**（%.0f%%，Wilson 95%% CI [%.0f%%, %.0f%%]）"
         "的**装置级 THz 性能主张仅来自仿真、无该论文实测**。" % (len(evaluable), nom, 100*nom/len(evaluable), 100*lo, 100*hi))
R.append("")
R.append("> 这不是'造假率'，而是'主张-证据匹配度'的**领域级观察**：与 arXiv 2405.19507 自证的 sim-to-reality gap 一致。")
R.append("")
R.append("## 两处自我修正（诚实）")
R.append("")
R.append("1. **收窄 SID-F2**：首轮对全部命中 F2。扩容后发现多篇明确写'temperature/thermal'刺激（VO2-08/09/11/12/14），"
         "故仅凭σ扫描断言动态可调但**刺激已写明**者降级为 `SID-F2(轻)`；F2 现在专指'连刺激方式都未指明'。")
R.append("2. **区分'计划制备'与'已实测'**：VO2-09(Dalton) 详述了溅射+EBL+ICP 制备流程，但性能仍只有 COMSOL 仿真——"
         "描述工艺≠做了工艺，故仍判 `SID-F7`（注明 fab planned）。")
R.append("")
R.append("## 逐篇明细")
R.append("")
for p in P:
    a = p["audit"]
    R.append("- **%s** [%s] %s — %s" % (p["id"], a["verdict"], ",".join(a["sid"]) or "—", p["cite"]))
    R.append("  - 逐字主张：%s" % p["claim"][:200])
    if a["note"]:
        R.append("  - 依据：%s" % a["note"][:300])
report = "\n".join(R) + "\n"
open(r"D:\Synthesis\garden_data\vo2_audit_v2.md", "w", encoding="utf-8", newline="\n").write(report)
json.dump({"papers": P, "counts": counts, "n_evaluable": len(evaluable), "no_measurement": nom,
           "rate": nom/len(evaluable), "wilson95": [lo, hi]},
          open(r"D:\Synthesis\garden_data\vo2_audit_v2.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("verdicts:", counts)
print("evaluable=%d no-measurement=%d rate=%.1f%% Wilson95=[%.1f%%,%.1f%%]" % (len(evaluable), nom, 100*nom/len(evaluable), 100*lo, 100*hi))
print("report bytes:", len(report.encode()))
