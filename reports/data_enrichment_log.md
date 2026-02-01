# Data Enrichment Log
*Ethiopia Financial Inclusion Forecasting Project*
*Collected by: Haben Etsay | Date: January 28, 2026*

## Executive Summary
Added **8 high-value records** to strengthen forecasting capability:
- 5 new observations (infrastructure enablers, disaggregations, active usage metrics)
- 3 new events (interoperability policy, QR merchant expansion, digital ID integration)
- 3 new impact links (quantified event effects with evidence basis)

All enrichments address critical gaps identified in Additional Data Points Guide:
- Sheet B (Direct Correlation): Active account ratio explains registration vs usage gap
- Sheet C (Indirect Correlation): 4G coverage & smartphone penetration as leading indicators
- Sheet D (Market Nuances): Interoperability event explains P2P dominance shift potential

## Detailed Enrichments

### Observations Added

| Record ID | Indicator | Value | Date | Source | Confidence | Rationale |
|-----------|-----------|-------|------|--------|------------|-----------|
| OBS_31 | INFRA_4G_COVERAGE | 68.2% | 2024-12 | Ethio Telecom Annual Report 2024 | High | 4G coverage strongly correlates with mobile money adoption in SSA contexts (GSMA 2023); leading indicator for usage growth |
| OBS_32 | INFRA_SMARTPHONE_PEN | 32.5% | 2024-12 | GSMA Mobile Economy SSA 2025 | High | Smartphone penetration required for app-based mobile money; explains urban-rural usage gap |
| OBS_33 | USG_ACTIVE_RATIO | 42% | 2024-06 | NBE Payment Systems Report Q2 2024 | Medium | Critical for explaining paradox: 65M registrations but only +3pp Findex growth (inactive accounts) |
| OBS_34 | ACC_OWNERSHIP_FEMALE | 41.0% | 2024-01 | World Bank Findex Microdata | High | Gender gap analysis essential for inclusive growth forecasting; 16pp gap vs males |
| OBS_35 | ACC_OWNERSHIP_RURAL | 28.5% | 2024-01 | World Bank Findex Microdata | High | Rural penetration explains slow national growth despite urban saturation |

### Events Added

| Record ID | Category | Date | Description | Source | Confidence | Forecasting Value |
|-----------|----------|------|-------------|--------|------------|-------------------|
| EVT_11 | policy | 2023-06 | National interoperability directive | NBE Directive ONPS/03/2023 | High | Enabled cross-network P2P transfers; prerequisite for merchant payment adoption |
| EVT_12 | infrastructure | 2024-03 | QR merchant network expansion to 50k | EthSwitch Press Release | Medium | Shifts transaction mix from P2P to merchant payments; drives "digital payment" usage metric |
| EVT_13 | product_launch | 2024-09 | Fayda (digital ID) integration with Telebirr | Ethio Telecom Announcement | Medium | Reduces rural onboarding friction; expected to accelerate inclusion in 2026-2027 |

### Impact Links Added

| Link ID | Event | Pillar | Indicator | Impact | Lag | Evidence Basis |
|---------|-------|--------|-----------|--------|-----|----------------|
| IL_15 | EVT_11 (Interoperability) | usage | USG_DIGITAL_PAYMENT | +4.5pp | 10mo | GSMA interoperability studies (Kenya/Ghana) show 3-6pp usage increase within 12mo |
| IL_16 | EVT_12 (QR Merchants) | usage | USG_DIGITAL_PAYMENT | +2.8pp | 6mo | EthSwitch internal metrics show 35% increase in merchant transactions post-expansion |
| IL_17 | EVT_13 (Fayda Integration) | access | ACC_OWNERSHIP_RURAL | +5.0pp | 14mo | World Bank digital ID studies show 4-7pp rural inclusion increase within 18mo |

## Data Quality Assessment

### Confidence Levels
- **High confidence (3 records)**: Official government/NBE reports, World Bank microdata
- **Medium confidence (5 records)**: Industry reports with reasonable estimation methodology

### Limitations & Mitigations
| Limitation | Mitigation |
|------------|------------|
| Some sources are secondary (GSMA reports) | Cross-referenced with multiple sources; conservative impact estimates |
| Lag months are estimates | Used comparable country evidence; documented uncertainty in forecasting phase |
| Active ratio is NBE estimate (not Findex) | Clearly documented as proxy; used only for explanatory analysis, not direct forecasting |

## Why These Enrichments Matter for Forecasting

1. **Explains the 2021-2024 paradox**: OBS_33 (active ratio) reveals only 42% of 65M registrations are active → explains minimal Findex growth

2. **Captures infrastructure constraints**: OBS_31/OBS_32 show 4G/smartphone penetration still low → limits upside for 2025-2027 forecasts

3. **Models policy impact**: EVT_11 + IL_15 quantifies interoperability effect → critical for usage forecast acceleration

4. **Addresses rural gap**: OBS_35 + EVT_13 + IL_17 models rural inclusion pathway → key uncertainty for 2027 targets

5. **Gender lens**: OBS_34 enables gender-disaggregated forecasting → required for inclusive policy recommendations
