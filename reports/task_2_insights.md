
# Task 2: Key Insights from Exploratory Data Analysis
*Ethiopia Financial Inclusion Forecasting Project*
*Author: Haben Etsay | Date: January 29, 2026*

## Executive Summary
Analysis of enriched dataset reveals **five critical insights** explaining Ethiopia's financial inclusion dynamics and informing forecasting model development:

---

## Insight 1: The Registration-Usage Paradox Explains 2021-2024 Slowdown
**Evidence**: 
- 65M+ mobile money registrations (Telebirr 54M + M-Pesa 10M+) between 2021-2024
- Findex account ownership grew only +3pp (46% → 49%)
- Our enrichment OBS_33 shows only **42% active account ratio** (NBE Q2 2024)

**Interpretation**: 
Massive registration drives do not translate to actual financial inclusion. Most accounts are dormant due to:
- Lack of compelling use cases beyond P2P transfers
- Limited merchant payment infrastructure (only recently expanding via EthSwitch QR)
- Rural onboarding friction (KYC barriers, agent density gaps)

**Forecasting Implication**: 
Future growth depends on **active usage drivers** (merchant payments, wage digitization), not registration campaigns. Model must distinguish between registrations and actual usage.

---

## Insight 2: Infrastructure Constraints Limit Rural Inclusion
**Evidence**:
- Rural account ownership: 28.5% (OBS_35) vs urban ~65% (estimated)
- 4G coverage: 68.2% (OBS_31) but concentrated in urban areas
- Smartphone penetration: 32.5% (OBS_32) - insufficient for app-based services in rural areas

**Interpretation**: 
Digital financial services require infrastructure foundations. Rural Ethiopia lacks:
- Reliable 4G connectivity for app-based transactions
- Affordable smartphones for end-users
- Agent networks with liquidity for cash-in/cash-out

**Forecasting Implication**: 
Rural inclusion growth will lag urban by 18-24 months. EVT_13 (Fayda digital ID integration) may accelerate rural onboarding starting 2026 (IL_17 impact link: +5pp rural ownership after 14mo lag).

---

## Insight 3: Gender Gap Persists Despite Digital Channels
**Evidence**:
- Female ownership: 41.0% (OBS_34) vs male ~57% → 16pp gap
- Gap widened slightly from 2021 (14pp) to 2024 (16pp) despite mobile money expansion

**Interpretation**: 
Digital channels alone don't close gender gaps. Structural barriers remain:
- Lower mobile phone ownership among women
- Digital literacy gaps
- Social norms restricting financial autonomy

**Forecasting Implication**: 
Gender-disaggregated forecasting essential. Without targeted interventions (female agent networks, women-focused products), gap will persist at 15-18pp through 2027.

---

## Insight 4: Interoperability is the Critical Catalyst for Usage Growth
**Evidence**:
- EVT_11: National interoperability directive (June 2023)
- IL_15: Estimated +4.5pp impact on digital payment usage after 10mo lag
- P2P transfers now surpass ATM withdrawals (EthSwitch 2024 milestone)

**Interpretation**: 
Interoperability transforms mobile money from walled gardens to a true payment ecosystem. Key effects:
- Enables cross-network P2P transfers (driving volume)
- Prerequisite for merchant payment adoption (QR codes work across providers)
- Builds network effects that increase utility per user

**Forecasting Implication**: 
Interoperability effects materialize with 10-12 month lag. 2024-2025 usage growth should accelerate as interoperability matures. Model must capture this delayed impact.

---

## Insight 5: P2P Dominance Masks Low Merchant Payment Adoption
**Evidence** (from Additional Data Points Guide Sheet D):
- >80% of mobile money transactions are P2P transfers
- Merchant payment adoption remains <15% of digital transactions
- QR merchant network only reached 50k merchants in March 2024 (EVT_12)

**Interpretation**: 
Ethiopians use mobile money primarily for person-to-person transfers (gifts, remittances), not commerce. This explains:
- High registration but low "digital payment" Findex metric (which emphasizes merchant payments)
- Limited economic impact despite high transaction volumes
- Slow progress on usage pillar despite infrastructure investments

**Forecasting Implication**: 
Digital payment usage metric will accelerate only when merchant payments surpass P2P dominance. EVT_12 (QR expansion) + interoperability create conditions for this shift starting 2025-2026.

---

## Data Limitations Identified

| Limitation | Impact on Analysis | Mitigation Strategy |
|------------|-------------------|---------------------|
| Sparse Findex points (5 surveys over 13 years) | Cannot observe intra-survey dynamics | Use operator data + infrastructure proxies as leading indicators |
| No direct merchant payment volume data | Hard to quantify P2P vs merchant split | Use EthSwitch QR merchant count as proxy (EVT_12) |
| Rural infrastructure data gaps | Uncertain 4G/smartphone coverage at woreda level | Conservative rural growth assumptions (+3-4pp/year) |
| Active ratio is NBE estimate (not Findex) | May not perfectly align with survey methodology | Use as explanatory variable only; not direct forecast input |
| Gender-disaggregated usage data missing | Cannot analyze gender gap in digital payments | Request Findex microdata access for Task 3 refinement |

---

## Recommendations for Forecasting Model

1. **Model two-stage adoption**: 
   - Stage 1: Registration (immediate event impact, e.g., Telebirr launch)
   - Stage 2: Active usage (delayed impact, 12-18mo lag for infrastructure/events)

2. **Separate urban/rural trajectories** with infrastructure constraints as limiting factors

3. **Incorporate interoperability lag effect**: +4.5pp usage impact materializing Q2 2024-Q1 2025

4. **Cap growth rates** based on infrastructure ceilings:
   - Smartphone penetration ceiling: ~60% by 2027 (GSMA projection)
   - 4G coverage ceiling: ~85% by 2027 (NIDP target)

5. **Gender gap persistence**: Model female ownership growing at 0.8x male rate without interventions
