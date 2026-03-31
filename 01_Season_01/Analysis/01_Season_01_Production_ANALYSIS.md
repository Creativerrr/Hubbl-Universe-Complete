# Tableau Deep Analysis: Hubbl Universe Unveiled Season 01 Streaming & TV (PRODUCTION).twbx
## Complete Project Blueprint for AI Recreation

**Source File:** `C:\Users\batdorjb\Downloads\Hubbl_Universe_Complete\01_Season_01\Original_Tableau_Files\Hubbl Universe Unveiled Season 01 Streaming & TV (PRODUCTION).twbx`
**Tableau Version:** 2023.3.1 (20233.23.1227.1336)
**Platform:** win
**Server:** `http://awspdtab01:8577`
**Site:** Hubbl
**Path:** /t/Hubbl/workbooks/HubblUniverseUnveiledSeason01DEVStreamingTV
**Analysis Date:** 2026-03-31 16:12
**Worksheets:** 56 | **Dashboards:** 1 | **Calculated Fields:** 175 | **Parameters:** 20


---

## Table of Contents
- [1. Project Overview](#project-overview)
- [2. Data Sources & SQL](#data-sources--sql)
- [3. Color Palettes](#color-palettes)
- [4. Parameters](#parameters)
- [5. Calculated Fields (All Formulas)](#calculated-fields-all-formulas)
- [6. Worksheets](#worksheets)
- [7. Dashboards & Layout](#dashboards--layout)
- [8. Dashboard Text Content](#dashboard-text-content)
- [9. Stories](#stories)
- [10. Actions & Interactivity](#actions--interactivity)
- [11. Images & Assets](#images--assets)
- [12. Extracted Files](#extracted-files)
- [13. Folder Context (Other Project Files)](#folder-context-other-project-files)
- [14. CSV/Data File Analysis](#csv-data-file-analysis)
- [15. Recreation Checklist](#recreation-checklist)


---
## 1. Project Overview

- **Workbook Version:** 18.1
- **Build:** 2023.3.1 (20233.23.1227.1336)

### Global Styles
- **all:** {'font-family': 'Arial'}
- **all:** {'font-family': 'Arial'}

### Component Summary
| Component | Count |
|-----------|-------|
| Datasources | 59 |
| Parameters | 20 |
| Calculated Fields | 175 |
| Worksheets | 56 |
| Dashboards | 1 |
| Stories | 0 |
| Actions | 1 |
| Images | 16 |


---
## 2. Data Sources & SQL

### 2.1 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:** true | **Has Connection:** 

#### Connections
- **Type:** redshift
  - Server: `kayo-datalake-prod.cmnjllvlurbx.ap-southeast-2.redshift.amazonaws.com`
  - Port: 5439
  - Database: `datalake`
  - Schema: `data`
  - Username: `kayo_data_viewer`
  - SSL: require

#### Custom SQL Queries
**Custom SQL Query:**
```sql
SELECT 
    device_id, 
    device_type, 
    device_mac_address, 
    device_model, 
    device_postal_code, 
    data_source, 
    martian_id, 
    brand, 
    sitting_session_id, 
    sitting_start_date, 
    sitting_start_tstp, 
    stitting_end_tstp , 
    sitting_duration
FROM 
    data.fct_app_usage_summary
WHERE 
    sitting_start_date >>= '2024-03-04'
```

#### Columns (from metadata)
| Remote Name | Local Name | Type |
|-------------|------------|------|
| device_id | [device_id] | string |
| device_type | [device_type] | string |
| device_mac_address | [device_mac_address] | string |
| device_model | [device_model] | string |
| device_postal_code | [device_postal_code] | string |
| data_source | [data_source] | string |
| martian_id | [martian_id] | string |
| brand | [brand] | string |
| sitting_session_id | [sitting_session_id] | string |
| sitting_start_date | [sitting_start_date] | date |
| sitting_start_tstp | [sitting_start_tstp] | datetime |
| stitting_end_tstp | [stitting_end_tstp] | datetime |
| sitting_duration | [sitting_duration] | integer |

#### Groups / Sets
- **Action (App Name)** [[Action (App Name)]]: [function=crossjoin], [function=level-members]
- **Action (App Name,Custom Date Header,Variance Header,Prior Period Value)** [[Action (App Name,Custom Date Header,Variance Header,Prior Period Value)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (App Name,Device Type)** [[Action (App Name,Device Type)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)** [[Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Variance Header,Prior Period Value,Previous Day Header)** [[Action (Custom Date Header,Variance Header,Prior Period Value,Previous Day Header)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Device Type)** [[Action (Device Type)]]: [function=crossjoin], [function=level-members]
- **Action (State)** [[Action (State)]]: [function=crossjoin], [function=level-members]


### 2.2 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:** true | **Has Connection:** 

#### Tables
- `[sqlproxy]` (name: sqlproxy)

#### Columns (from metadata)
| Remote Name | Local Name | Type |
|-------------|------------|------|
| brand | [brand] | string |
| data_source | [data_source] | string |
| device_id | [device_id] | string |
| device_mac_address | [device_mac_address] | string |
| device_make | [device_make] | string |
| device_model | [device_model] | string |
| device_partner | [device_partner] | string |
| device_postal_code | [device_postal_code] | string |
| device_receiver_id | [device_receiver_id] | string |
| device_type | [device_type] | string |
| event_end_date | [event_end_date] | date |
| event_end_tstp | [event_end_tstp] | datetime |
| event_id | [event_id] | string |
| event_start_date | [event_start_date] | date |
| event_start_tstp | [event_start_tstp] | datetime |
| martian_id | [martian_id] | string |
| meta_physical_partition_date | [meta_physical_partition_date] | string |
| meta_process | [meta_process] | string |

#### Groups / Sets
- **Action (App Name)** [[Action (App Name)]]: [function=crossjoin], [function=level-members]
- **Action (App Name,Custom Date Header,Variance Header,Prior Period Value)** [[Action (App Name,Custom Date Header,Variance Header,Prior Period Value)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (App Name,Device Type)** [[Action (App Name,Device Type)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)** [[Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Variance Header,Prior Period Value,Previous Day Header)** [[Action (Custom Date Header,Variance Header,Prior Period Value,Previous Day Header)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Device Type)** [[Action (Device Type)]]: [function=crossjoin], [function=level-members]
- **Action (State)** [[Action (State)]]: [function=crossjoin], [function=level-members]


### 2.3 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.4 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.5 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.6 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.7 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.8 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.9 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.10 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.11 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.12 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.13 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.14 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.15 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.16 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.17 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.18 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.19 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.20 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.21 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.22 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.23 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.24 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.25 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.26 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.27 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.28 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.29 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.30 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.31 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.32 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.33 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.34 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.35 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.36 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.37 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.38 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.39 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.40 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.41 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.42 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.43 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.44 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.45 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.46 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.47 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.48 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.49 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.50 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.51 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.52 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.53 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.54 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.55 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.56 fct_app_usage_summary
- **Internal Name:** `federated.0npxhhf03mj1ab142e1i003zk0qb`
- **Inline:**  | **Has Connection:** 


### 2.57 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.58 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.59 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


---
## 3. Color Palettes

### Hubbl Dark Blue to Green
- **Type:** regular | **Custom:** true
- **Colors (20):**
```
  #010141, #001351, #001f60, #002b6f, #00377d, #00448a, #005196, #005da1
  #006aaa, #0077b2, #0085b8, #0092bc, #009fbf, #00acc0, #00b9c0, #00c6be
  #00d3bc, #00dfb9, #00ecb5, #2af8b0
```

---
## 4. Parameters

| # | Caption | Name | Type | Default | Domain | Values/Range |
|---|---------|------|------|---------|--------|--------------|
| 1 | **End Date for ADVERTISER** | `[End Date (copy)_1103100435010920449]` | date | #2024-04-09# | any | any |
| 2 | **End Date for TV** | `[End Date for ADVERTISER (copy)_1056657070967537667]` | date | #2024-04-09# | any | any |
| 3 | **End Date for TV ADV** | `[End Date for TV (copy)_1177691311264149527]` | date | #2024-04-09# | any | any |
| 4 | **Choose Granularity ** | `[Granularity Matrix (copy)_1103100435012947970]` | string | "Daily" | list | "Daily"; "Weekly"; "Monthly" |
| 5 | **Granularity Matrix** | `[Parameter 1 1]` | string | "Daily" | list | "Daily"; "Weekly"; "Monthly" |
| 6 | **Start Date for Explorer** | `[Parameter 10]` | date | #2024-03-04# | any | any |
| 7 | **End Date for Explorer** | `[Parameter 11]` | date | #2024-03-30# | any | any |
| 8 | **p.STREAMING APP SWAP** | `[Parameter 1]` | string | "STC APPLETV" (Apple TV) | list | "STC BINGE" = BINGE; "STC KAYO" = Kayo; "STC LIFESTYLE" = LifeStyle; "STC FLASH"... |
| 9 | **p.Select Streaming App** | `[Parameter 2]` | string | "binge" | list | "binge"; "kayo"; "lifestyle"; "flash"; "youtube"; "youtube kids"; "netflix"; "pr... |
| 10 | **Device Type Parameter** | `[Parameter 3]` | string | "All" | list | "All"; "IpStb" = Puck; "IpTv" = TV |
| 11 | **Select TV Channel** | `[Parameter 4]` | string | "foxtel sports" | list | "7plus"; "9now"; "10play"; "a&e"; "abc"; "al jazeera"; "animal planet"; "arena";... |
| 12 | **Granularity 4** | `[Parameter 9 1 1]` | string | "Monthly" (Monthly) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 13 | **Granularity 1** | `[Parameter 9 1]` | string | "Monthly" (Monthly) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 14 | **Granularity 2** | `[Parameter 9 2]` | string | "Daily" (Daily) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 15 | **Granularity 3** | `[Parameter 9 3]` | string | "Daily" (Daily) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 16 | **Date Granularity** | `[Parameter 9]` | string | "week" (Weekly) | list | "day" = Daily; "week" = Weekly; "month" = Monthly; "quarter" = Quarterly; "year"... |
| 17 | **Start Date for ADVERTISER** | `[Start Date (copy)_1103100435010695168]` | date | #2024-03-04# | any | any |
| 18 | **Start Date for TV** | `[Start Date for ADVERTISER (copy)_1056657070967611396]` | date | #2024-03-04# | any | any |
| 19 | **Start Date for TV ADV** | `[Start Date for TV (copy)_1177691311264059414]` | date | #2024-03-04# | any | any |
| 20 | **p.TV CHANNEL SWAP** | `[p.STREAMING APP SWAP (copy)_1177691311244623872]` | string | "STC SBS" (SBS) | list | "STC FOXTELSPORT" = FOXTEL SPORT; "STC FOX NEWS" = FOX NEWS; "STC SKYNEWS" = SKY... |

### Parameter Details

**Choose Granularity ** (`[Granularity Matrix (copy)_1103100435012947970]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**Granularity Matrix** (`[Parameter 1 1]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**p.STREAMING APP SWAP** (`[Parameter 1]`)
  - `"STC BINGE"` -> **BINGE**
  - `"STC KAYO"` -> **Kayo**
  - `"STC LIFESTYLE"` -> **LifeStyle**
  - `"STC FLASH"` -> **Flash**
  - `"STC YOUTUBE"` -> **Youtube**
  - `"STC YOUTUBEKIDS"` -> **Youtube Kids**
  - `"STC NETFLIX"` -> **Netflix**
  - `"STC PRIMEVIDEO"` -> **Prime Video**
  - `"STC DISNEYPLUS"` -> **Disney+**
  - `"STC APPLETV"` -> **Apple TV**
  - `"STC PARAMOUNTPLUS"` -> **Paramount+**

**p.Select Streaming App** (`[Parameter 2]`)
  - `"binge"`
  - `"kayo"`
  - `"lifestyle"`
  - `"flash"`
  - `"youtube"`
  - `"youtube kids"`
  - `"netflix"`
  - `"prime video"`
  - `"apple tv"`
  - `"disney+"`

**Device Type Parameter** (`[Parameter 3]`)
  - `"All"`
  - `"IpStb"` -> **Puck**
  - `"IpTv"` -> **TV**

**Select TV Channel** (`[Parameter 4]`)
  - `"7plus"`
  - `"9now"`
  - `"10play"`
  - `"a&e"`
  - `"abc"`
  - `"al jazeera"`
  - `"animal planet"`
  - `"arena"`
  - `"ausbiz"`
  - `"bbc"`
  - `"bloomberg"`
  - `"boomerang"`
  - `"boxsets"`
  - `"cartoon network"`
  - `"cgtn"`
  - `"classics"`
  - `"cnbc"`
  - `"cnn"`
  - `"comedy"`
  - `"crime"`
  - `"crime & investigation"`
  - `"discovery"`
  - `"docos"`
  - `"dreamworks"`
  - `"espn"`
  - `"et now"`
  - `"fox news"`
  - `"fox8"`
  - `"foxtel one"`
  - `"foxtel sports"`
  - `"france 24"`
  - `"gb news"`
  - `"history"`
  - `"i24"`
  - `"ign"`
  - `"investigation discovery"`
  - `"lmn"`
  - `"main event"`
  - `"msnbc"`
  - `"network 10"`
  - `"newsasia"`
  - `"newsmax"`
  - `"nhk world"`
  - `"nickelodeon"`
  - `"nine network"`
  - `"racing.com"`
  - `"real.life"`
  - `"sbs"`
  - `"sea today"`
  - `"seven network"`
  - `"showcase"`
  - `"sky news"`
  - `"sleuth"`
  - `"ticker news"`
  - `"times now"`
  - `"tlc"`
  - `"trt world"`
  - `"uktv"`
  - `"universal"`
  - `"usa today"`
  - `"wwe"`

**Granularity 4** (`[Parameter 9 1 1]`)
  - `"Daily"` -> **Daily**
  - `"Weekly"` -> **Weekly**
  - `"Monthly"` -> **Monthly**

**Granularity 1** (`[Parameter 9 1]`)
  - `"Daily"` -> **Daily**
  - `"Weekly"` -> **Weekly**
  - `"Monthly"` -> **Monthly**

**Granularity 2** (`[Parameter 9 2]`)
  - `"Daily"` -> **Daily**
  - `"Weekly"` -> **Weekly**
  - `"Monthly"` -> **Monthly**

**Granularity 3** (`[Parameter 9 3]`)
  - `"Daily"` -> **Daily**
  - `"Weekly"` -> **Weekly**
  - `"Monthly"` -> **Monthly**

**Date Granularity** (`[Parameter 9]`)
  - `"day"` -> **Daily**
  - `"week"` -> **Weekly**
  - `"month"` -> **Monthly**
  - `"quarter"` -> **Quarterly**
  - `"year"` -> **Yearly**

**p.TV CHANNEL SWAP** (`[p.STREAMING APP SWAP (copy)_1177691311244623872]`)
  - `"STC FOXTELSPORT"` -> **FOXTEL SPORT**
  - `"STC FOX NEWS"` -> **FOX NEWS**
  - `"STC SKYNEWS"` -> **SKY NEWS**
  - `"STC FOXTELONE"` -> **FOXTEL ONE**
  - `"STC FOX8"` -> **FOX8**
  - `"STC ABC"` -> **ABC**
  - `"STC 7PLUS"` -> **7PLUS**
  - `"STC 9NOW"` -> **9NOW**
  - `"STC SBS"` -> **SBS**
  - `"STC 10PLAY"` -> **10PLAY**
  - `"STC SEVENNETWORK"` -> **SEVEN NETWORK**


---
## 5. Calculated Fields (All Formulas)

**Total: 175 calculated fields**

### Datasource: fct_app_usage_summary

#### Active Accounts
- **Internal Name:** `[Calculation_2936135895323336705]`
- **Type:** integer (measure)
- **Formula Length:** 24 chars
```tableau
ZN(COUNTD([martian_id]))
```

#### Active Accounts Comparison
- **Internal Name:** `[Calculation_67202197331529729]`
- **Type:** real (measure)
- **Formula Length:** 357 chars
```tableau
if [Parameters].[Parameter 1 1] <> 'Daily' then 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -1)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -1))
ELSE 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -7)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -7)) 
END
```

#### Active Accounts One Day Comparison
- **Internal Name:** `[Active Accounts Comparison (copy)_67202197375389710]`
- **Type:** real (measure)
- **Formula Length:** 200 chars
```tableau
if [Parameters].[Parameter 1 1] = 'Daily' then 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -1)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -1))
END
```

#### Active Devices
- **Internal Name:** `[Active Accounts (copy)_2936135895354077189]`
- **Type:** integer (measure)
- **Formula Length:** 19 chars
```tableau
COUNTD([device_id])
```

#### Active Devices Comparison
- **Internal Name:** `[Active Accounts Comparison (copy)_67202197351243780]`
- **Type:** real (measure)
- **Formula Length:** 423 chars
```tableau
if [Parameters].[Parameter 1 1] <> 'Daily' then 
(ZN([Active Accounts (copy)_2936135895354077189]) - LOOKUP(ZN([Active Accounts (copy)_2936135895354077189]), -1)) / ABS(LOOKUP(ZN([Active Accounts (copy)_2936135895354077189]), -1))
ELSE 
(ZN([Active Accounts (copy)_2936135895354077189]) - LOOKUP(ZN([Active Accounts (copy)_2936135895354077189]), -7)) / ABS(LOOKUP(ZN([Active Accounts (copy)_2936135895354077189]), -7)) 
END
```

#### Active Devices One Day Comparison
- **Internal Name:** `[New Accounts One Day Comparison (copy)_3072440155340881927]`
- **Type:** real (measure)
- **Formula Length:** 233 chars
```tableau
if [Parameters].[Parameter 1 1] = 'Daily' then 
(ZN([Active Accounts (copy)_2936135895354077189]) - LOOKUP(ZN([Active Accounts (copy)_2936135895354077189]), -1)) / ABS(LOOKUP(ZN([Active Accounts (copy)_2936135895354077189]), -1))
END
```

#### Average Duration
- **Internal Name:** `[Calculation_2936135895679954953]`
- **Type:** real (measure)
- **Formula Length:** 72 chars
```tableau
SUM([Calculation_2936135895652216842])/[Calculation_2936135895679848456]
```

#### Average Duration Comparison
- **Internal Name:** `[Active Accounts Comparison (copy 2)_67202197379358738]`
- **Type:** real (measure)
- **Formula Length:** 357 chars
```tableau
if [Parameters].[Parameter 1 1] <> 'Daily' then 
(ZN([Calculation_1535164530998583297]) - LOOKUP(ZN([Calculation_1535164530998583297]), -1)) / ABS(LOOKUP(ZN([Calculation_1535164530998583297]), -1))
ELSE 
(ZN([Calculation_1535164530998583297]) - LOOKUP(ZN([Calculation_1535164530998583297]), -7)) / ABS(LOOKUP(ZN([Calculation_1535164530998583297]), -7)) 
END
```

#### Average Duration One Day Comparison
- **Internal Name:** `[Active Accounts One Day Comparison (copy)_3072440155342606344]`
- **Type:** real (measure)
- **Formula Length:** 200 chars
```tableau
if [Parameters].[Parameter 1 1] = 'Daily' then 
(ZN([Calculation_1535164530998583297]) - LOOKUP(ZN([Calculation_1535164530998583297]), -1)) / ABS(LOOKUP(ZN([Calculation_1535164530998583297]), -1))
END
```

#### Average Streaming Hours
- **Internal Name:** `[Calculation_1535164530998583297]`
- **Type:** real (measure)
- **Formula Length:** 38 chars
```tableau
AVG([Calculation_1535164530997358592])
```

#### Choose Granularity 
- **Internal Name:** `[Granularity Matrix (copy)_1103100435012947970]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Daily"
```

#### Current Period Filter
- **Internal Name:** `[Calculation_67202197332619266]`
- **Type:** integer (measure)
- **Formula Length:** 58 chars
```tableau
if [Calculation_4024177418872791042] = 0 then 1 else 0 end
```

#### Custom Date Header ADVERTISER
- **Internal Name:** `[Custom Date Header (copy)_1103100435015004163]`
- **Type:** string (dimension)
- **Formula Length:** 1216 chars
```tableau
IF 
[Parameters].[Granularity Matrix (copy)_1103100435012947970] = 'Daily'
AND [sitting_start_date] >= [Parameters].[Start Date (copy)_1103100435010695168]
AND [sitting_start_date] <= [Parameters].[End Date (copy)_1103100435010920449]
THEN
STR(LEFT(DATENAME('weekday',[sitting_start_date]),3))+' '+DATENAME('day',[sitting_start_date])+'-'+STR(LEFT(DATENAME('month',[sitting_start_date]),3)) 
ELSEIF 
[Parameters].[Granularity Matrix (copy)_1103100435012947970] = 'Weekly'
AND DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',[Parameters].[Parameter 10])
AND DATETRUNC('week',[sitting_start_date]) <= DATETRUNC('week',DATEADD('week',-1,[Parameters].[Parameter 11]))
THEN 'wc '+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),10),2)+'-'+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),7),2)
ELSEIF
[Parameters].[Granularity Matrix (copy)_1103100435012947970] = 'Monthly'
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',[Parameters].[Parameter 10])
AND DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',DATEADD('month',-1,[Parameters].[Parameter 11]))
THEN STR(LEFT(DATENAME('month',[sitting_start_date]),3))+'-'+(STR(DATEPART('year',[sitting_start_date])-2000)) 
END
```

#### Custom Date Header For Explorer
- **Internal Name:** `[Calculation_117093635206918149]`
- **Type:** string (dimension)
- **Formula Length:** 1072 chars
```tableau
IF 
[Parameters].[Parameter 1 1] = 'Daily'
AND [sitting_start_date] >= [Parameters].[Parameter 10]
AND [sitting_start_date] <= [Parameters].[Parameter 11]
THEN
STR(LEFT(DATENAME('weekday',[sitting_start_date]),3))+' '+DATENAME('day',[sitting_start_date])+'-'+STR(LEFT(DATENAME('month',[sitting_start_date]),3)) 
ELSEIF 
[Parameters].[Parameter 1 1] = 'Weekly'
AND DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',[Parameters].[Parameter 10])
AND DATETRUNC('week',[sitting_start_date]) <= DATETRUNC('week',DATEADD('week',-1,[Parameters].[Parameter 11]))
THEN 'wc '+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),10),2)+'-'+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),7),2)
ELSEIF
[Parameters].[Parameter 1 1] = 'Monthly'
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',[Parameters].[Parameter 10])
AND DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',DATEADD('month',-1,[Parameters].[Parameter 11]))
THEN STR(LEFT(DATENAME('month',[sitting_start_date]),3))+'-'+(STR(DATEPART('year',[sitting_start_date])-2000)) 
END
```

#### Custom Date Header KPI
- **Internal Name:** `[Custom Date Header (copy)_67202197335703555]`
- **Type:** string (dimension)
- **Formula Length:** 773 chars
```tableau
IF 
[Parameters].[Parameter 1 1] = 'Daily'

AND [sitting_start_date] <= [Parameters].[Parameter 11]
THEN
DATENAME('day',[sitting_start_date])+'-'+STR(LEFT(DATENAME('month',[sitting_start_date]),3)) 
ELSEIF 
[Parameters].[Parameter 1 1] = 'Weekly'
AND DATETRUNC('week',[sitting_start_date]) <= DATETRUNC('week',DATEADD('week',-1,[Parameters].[Parameter 11]))
THEN 'wc '+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),10),2)+'-'+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),7),2)
ELSEIF
[Parameters].[Parameter 1 1] = 'Monthly'
AND DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',DATEADD('month',-1,[Parameters].[Parameter 11]))
THEN STR(LEFT(DATENAME('month',[sitting_start_date]),3))+'-'+(STR(DATEPART('year',[sitting_start_date])-2000)) 
END
```

#### Daily Min Date - Dont Del 
- **Internal Name:** `[Daily Max Date - Dont Del (copy)_1072982627163463705]`
- **Type:** date (dimension)
- **Formula Length:** 126 chars
```tableau
{ FIXED : MAX(IF [Parameters].[Parameter 1 1] = 'Daily' THEN DATE(DATEADD('day',-28,[Calculation_1072982627158679571])) END) }
```

#### Date Header For Brand
- **Internal Name:** `[Calculation_1535164531030069252]`
- **Type:** string (dimension)
- **Formula Length:** 1038 chars
```tableau
IF 
[Parameters].[Parameter 1 1] = 'Daily'
AND [sitting_start_date] >= [Parameters].[Parameter 10]
AND [sitting_start_date] <= [Parameters].[Parameter 11]
THEN
STR(LEFT(DATENAME('weekday', [sitting_start_date]), 3)) + ' ' + STR(DAY([sitting_start_date])) + '-' + LEFT(DATENAME('month', [sitting_start_date]), 3)
ELSEIF 
[Parameters].[Parameter 1 1] = 'Weekly'
AND [sitting_start_date] >= DATETRUNC('week', [Parameters].[Parameter 10])
AND [sitting_start_date] < DATEADD('week', 1, DATETRUNC('week', [Parameters].[Parameter 11]))
THEN 
'Week of ' + STR(DAY(DATETRUNC('week', [sitting_start_date]))) + '-' + LEFT(DATENAME('month', DATETRUNC('week', [sitting_start_date])), 3) + '-' + STR(YEAR(DATETRUNC('week', [sitting_start_date])))
ELSEIF
[Parameters].[Parameter 1 1] = 'Monthly'
AND [sitting_start_date] >= DATETRUNC('month', [Parameters].[Parameter 10])
AND [sitting_start_date] <= DATETRUNC('month', [Parameters].[Parameter 11])
THEN 
LEFT(DATENAME('month', [sitting_start_date]), 3) + '-' + STR(YEAR([sitting_start_date]) - 2000)
END
```

#### DATE RANGE FOR ADVERTISER
- **Internal Name:** `[Calculation_74590871906861056]`
- **Type:** boolean (dimension)
- **Formula Length:** 156 chars
```tableau
[sitting_start_date] >= [Parameters].[Start Date (copy)_1103100435010695168] 
AND
[sitting_start_date] <= [Parameters].[End Date (copy)_1103100435010920449]
```

#### DATE RANGE FOR EXPLORER
- **Internal Name:** `[DATE RANGE FOR ADVERTISER (copy)_74590871924682755]`
- **Type:** boolean (dimension)
- **Formula Length:** 108 chars
```tableau
[sitting_start_date] >= [Parameters].[Parameter 10] 
AND
[sitting_start_date] <= [Parameters].[Parameter 11]
```

#### DATE RANGE FOR TV
- **Internal Name:** `[DATE RANGE FOR ADVERTISER (copy)_1056657070967832581]`
- **Type:** boolean (dimension)
- **Formula Length:** 186 chars
```tableau
[sitting_start_date] >= [Parameters].[Start Date for ADVERTISER (copy)_1056657070967611396] 
AND
[sitting_start_date] <= [Parameters].[End Date for ADVERTISER (copy)_1056657070967537667]
```

#### Daypart Formatted Time
- **Internal Name:** `[Calculation_1072138186961616899]`
- **Type:** string (dimension)
- **Formula Length:** 556 chars
```tableau
// Name this calculated field "Formatted Time"
IF DATEPART('minute', [sitting_start_tstp]) = 0 THEN
    // For times on the hour, show hour and AM/PM
    STR(DATEPART('hour', [sitting_start_tstp]) % 12) + ":00 " + IF DATEPART('hour', [sitting_start_tstp]) < 12 THEN "AM" ELSE "PM" END
ELSE
    // For times not on the hour, show hour:minute and AM/PM
    STR(DATEPART('hour', [sitting_start_tstp]) % 12) + ":" + RIGHT("0" + STR(DATEPART('minute', [sitting_start_tstp])), 2) + " " + IF DATEPART('hour', [sitting_start_tstp]) < 12 THEN "AM" ELSE "PM" END
END
```

#### Dayparting
- **Internal Name:** `[Calculation_643451797148725248]`
- **Type:** string (dimension)
- **Formula Length:** 1461 chars
```tableau
IF DATEPART('weekday', [sitting_start_tstp]) >= 2 AND DATEPART('weekday', [sitting_start_tstp]) <= 6 THEN
    IF DATEPART('hour', [sitting_start_tstp]) >= 0 AND DATEPART('hour', [sitting_start_tstp]) < 6 THEN
        "Overnight"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 6 AND DATEPART('hour', [sitting_start_tstp]) < 9 THEN
        "Breakfast"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 9 AND DATEPART('hour', [sitting_start_tstp]) < 16 THEN
        "Daytime"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 16 AND DATEPART('hour', [sitting_start_tstp]) < 18 THEN
        "Fringe"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 18 AND DATEPART('hour', [sitting_start_tstp]) < 22 THEN
        "Prime Time"
    ELSE
        "Late Night"
    END
ELSE
    IF DATEPART('hour', [sitting_start_tstp]) >= 0 AND DATEPART('hour', [sitting_start_tstp]) < 6 THEN
        "Overnight"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 6 AND DATEPART('hour', [sitting_start_tstp]) < 9 THEN
        "Breakfast"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 9 AND DATEPART('hour', [sitting_start_tstp]) < 12 THEN
        "Weekend AM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 12 AND DATEPART('hour', [sitting_start_tstp]) < 18 THEN
        "Weekend PM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 18 AND DATEPART('hour', [sitting_start_tstp]) < 22 THEN
        "Prime Time"
    ELSE
        "Late Night"
    END
END
```

#### Dayparting Weekday 
- **Internal Name:** `[Calculation_643451797155831809]`
- **Type:** string (dimension)
- **Formula Length:** 843 chars
```tableau
IF DATEPART('weekday', [sitting_start_tstp]) >= 2 AND DATEPART('weekday', [sitting_start_tstp]) <= 6 THEN
    IF DATEPART('hour', [sitting_start_tstp]) >= 1 AND DATEPART('hour', [sitting_start_tstp]) < 6 THEN
        "Overnight"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 6 AND DATEPART('hour', [sitting_start_tstp]) < 9 THEN
        "Breakfast"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 9 AND DATEPART('hour', [sitting_start_tstp]) < 16 THEN
        "Daytime"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 16 AND DATEPART('hour', [sitting_start_tstp]) < 18 THEN
        "Fringe"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 18 AND DATEPART('hour', [sitting_start_tstp]) < 23 THEN
        "Prime Time"
    ELSE
        "Late Night"
    END
ELSE
    "Weekend" // Or you can leave this blank if you prefer
END
```

#### Dayparting Weekend 
- **Internal Name:** `[Calculation_643451797155966978]`
- **Type:** string (dimension)
- **Formula Length:** 847 chars
```tableau
IF DATEPART('weekday', [sitting_start_tstp]) = 1 OR DATEPART('weekday', [sitting_start_tstp]) = 7 THEN
    IF DATEPART('hour', [sitting_start_tstp]) >= 1 AND DATEPART('hour', [sitting_start_tstp]) < 6 THEN
        "Overnight"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 6 AND DATEPART('hour', [sitting_start_tstp]) < 9 THEN
        "Breakfast"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 9 AND DATEPART('hour', [sitting_start_tstp]) < 12 THEN
        "Weekend AM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 12 AND DATEPART('hour', [sitting_start_tstp]) < 18 THEN
        "Weekend PM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 18 AND DATEPART('hour', [sitting_start_tstp]) < 23 THEN
        "Prime Time"
    ELSE
        "Late Night"
    END
ELSE
    "Weekday" // Or you can leave this blank if you prefer
END
```

#### Detailed Streaming Duration
- **Internal Name:** `[Calculation_1535164531007868930]`
- **Type:** string (dimension)
- **Formula Length:** 330 chars
```tableau
// Calculated Field: "Detailed Sitting Duration"
STR(INT(DATEDIFF('second', [sitting_start_tstp], [stitting_end_tstp]) / 3600)) + " hours " + 
STR(INT((DATEDIFF('second', [sitting_start_tstp], [stitting_end_tstp]) % 3600) / 60)) + " minutes " + 
STR(DATEDIFF('second', [sitting_start_tstp], [stitting_end_tstp]) % 60) + " seconds"
```

#### Device Type Filter
- **Internal Name:** `[Calculation_2936135895655653387]`
- **Type:** boolean (dimension)
- **Formula Length:** 123 chars
```tableau
IF [device_type] = [Parameters].[Parameter 3] 
THEN TRUE
ELSEIF [Parameters].[Parameter 3] = 'All'
THEN TRUE
ELSE FALSE
END
```

#### Device Type Parameter
- **Internal Name:** `[Parameter 3]`
- **Type:** string (measure)
- **Formula Length:** 5 chars
```tableau
"All"
```

#### Duration In Hours
- **Internal Name:** `[Calculation_3072440155685609488]`
- **Type:** real (measure)
- **Formula Length:** 41 chars
```tableau
SUM([Calculation_2936135895652216842])/60
```

#### Duration Min
- **Internal Name:** `[Calculation_2936135895652216842]`
- **Type:** real (measure)
- **Formula Length:** 36 chars
```tableau
[Calculation_1535164530997358592]/60
```

#### End Date for ADVERTISER
- **Internal Name:** `[End Date (copy)_1103100435010920449]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-04-09#
```

#### End Date for Explorer
- **Internal Name:** `[Parameter 11]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-30#
```

#### End Date for TV
- **Internal Name:** `[End Date for ADVERTISER (copy)_1056657070967537667]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-04-09#
```

#### Event Date Min
- **Internal Name:** `[Calculation_1072982627165446171]`
- **Type:** date (dimension)
- **Formula Length:** 35 chars
```tableau
{ FIXED :MIN([sitting_start_date])}
```

#### Events Count
- **Internal Name:** `[Calculation_2936135895679848456]`
- **Type:** integer (measure)
- **Formula Length:** 27 chars
```tableau
COUNT([sitting_session_id])
```

#### Events Count Sorting
- **Internal Name:** `[Intentional Plays Sorting (copy)_1654298865889550336]`
- **Type:** integer (measure)
- **Formula Length:** 53 chars
```tableau
RANK_UNIQUE([Calculation_2936135895679848456],'desc')
```

#### Exclude Custom Header Active Accounts
- **Internal Name:** `[Calculation_6041227105501220864]`
- **Type:** integer (measure)
- **Formula Length:** 79 chars
```tableau
{ EXCLUDE  [Calculation_117093635206918149]: [Calculation_2936135895323336705]}
```

#### Exclude Custom Header Active Devices
- **Internal Name:** `[Exclude Custom Header Active Accounts (copy)_6041227105509249026]`
- **Type:** integer (measure)
- **Formula Length:** 90 chars
```tableau
{ EXCLUDE  [Calculation_117093635206918149]: [Active Accounts (copy)_2936135895354077189]}
```

#### Exclude Custom Header Avg Duration
- **Internal Name:** `[Exclude Custom Header Active Devices (copy)_6041227105510264835]`
- **Type:** real (measure)
- **Formula Length:** 79 chars
```tableau
{ EXCLUDE  [Calculation_117093635206918149]: [Calculation_1535164530998583297]}
```

#### Granularity Matrix
- **Internal Name:** `[Parameter 1 1]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Daily"
```

#### Highlight Channel Name
- **Internal Name:** `[Calculation_1177691311300370458]`
- **Type:** boolean (dimension)
- **Formula Length:** 78 chars
```tableau
[Streaming App Brands (copy)_1056657070952464386] = [Parameters].[Parameter 4]
```

#### Hubbl Launch Date
- **Internal Name:** `[Calculation_74590871909777410]`
- **Type:** date (dimension)
- **Formula Length:** 83 chars
```tableau
IF [sitting_start_date] >= #2024-03-04# THEN
[sitting_start_date]
ELSE
    NULL
END
```

#### Last
- **Internal Name:** `[Calculation_4024177418872791042]`
- **Type:** integer (measure)
- **Formula Length:** 6 chars
```tableau
LAST()
```

#### Max Date - Dont Del
- **Internal Name:** `[Calculation_1072982627158679571]`
- **Type:** date (dimension)
- **Formula Length:** 37 chars
```tableau
{ FIXED : MAX([sitting_start_date]) }
```

#### MAX(1)
- **Internal Name:** `[Calculation_523824996713066506]`
- **Type:** integer (measure)
- **Formula Length:** 6 chars
```tableau
MAX(1)
```

#### MAX(1) (1)
- **Internal Name:** `[Calculation_523824996713017352]`
- **Type:** integer (measure)
- **Formula Length:** 6 chars
```tableau
MAX(1)
```

#### Month Ending Date
- **Internal Name:** `[Calculation_1072982627158491154]`
- **Type:** date (dimension)
- **Formula Length:** 205 chars
```tableau
IF DATE(DATEADD( 'day', -1, DATEADD( 'month', 1, DATETRUNC( 'month', [sitting_start_date] )))) < TODAY()
THEN
DATE(DATEADD( 'day', -1, DATEADD( 'month', 1, DATETRUNC( 'month', [sitting_start_date] ))))
END
```

#### Month Starting Date
- **Internal Name:** `[Calculation_1449033197060034563]`
- **Type:** date (dimension)
- **Formula Length:** 58 chars
```tableau
DATE(DATETRUNC('month',[Calculation_1072982627158491154]))
```

#### Monthly Max Date - Dont Del
- **Internal Name:** `[Weekly Max Date - Dont Del (copy)_1072982627159511062]`
- **Type:** date (dimension)
- **Formula Length:** 106 chars
```tableau
{ FIXED : MAX(IF [Calculation_1072982627158491154] < TODAY() THEN [Calculation_1072982627158491154] END) }
```

#### Monthly Min Date - Dont Del
- **Internal Name:** `[Monthly Max Date - Dont Del (copy)_1072982627166257180]`
- **Type:** date (dimension)
- **Formula Length:** 322 chars
```tableau
{MIN(
IF DATE(DATETRUNC('month',DATEADD('month',-7,[Weekly Max Date - Dont Del (copy)_1072982627159511062])))>=[Calculation_1072982627165446171] 
THEN DATE(DATETRUNC('month',DATEADD('month',-7,[Weekly Max Date - Dont Del (copy)_1072982627159511062])))
ELSE
DATE(DATETRUNC('month',[Calculation_1072982627158491154]))
END
)}
```

#### p.Select Streaming App
- **Internal Name:** `[Parameter 2]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"binge"
```

#### p.STREAMING APP SWAP
- **Internal Name:** `[Parameter 1]`
- **Type:** string (measure)
- **Formula Length:** 13 chars
```tableau
"STC APPLETV"
```

#### p.TV CHANNEL SWAP
- **Internal Name:** `[p.STREAMING APP SWAP (copy)_1177691311244623872]`
- **Type:** string (measure)
- **Formula Length:** 9 chars
```tableau
"STC SBS"
```

#### Previous Active Accounts
- **Internal Name:** `[Previous Custom Date Header (copy)_67202197384917014]`
- **Type:** integer (measure)
- **Formula Length:** 195 chars
```tableau
//LOOKUP(ATTR([Custom Date Header KPI]), -1)
if [Parameters].[Parameter 1 1] <> 'Daily' then 
LOOKUP([Calculation_2936135895323336705], -1)
ELSE 
LOOKUP([Calculation_2936135895323336705], -7)
END
```

#### Previous Active Devices
- **Internal Name:** `[Previous New Accounts (copy)_3072440155301625857]`
- **Type:** integer (measure)
- **Formula Length:** 217 chars
```tableau
//LOOKUP(ATTR([Custom Date Header KPI]), -1)
if [Parameters].[Parameter 1 1] <> 'Daily' then 
LOOKUP([Active Accounts (copy)_2936135895354077189], -1)
ELSE 
LOOKUP([Active Accounts (copy)_2936135895354077189], -7)
END
```

#### Previous Avg Duration
- **Internal Name:** `[Previous New Accounts (copy)_3072440155303297026]`
- **Type:** real (measure)
- **Formula Length:** 195 chars
```tableau
//LOOKUP(ATTR([Custom Date Header KPI]), -1)
if [Parameters].[Parameter 1 1] <> 'Daily' then 
LOOKUP([Calculation_1535164530998583297], -1)
ELSE 
LOOKUP([Calculation_1535164530998583297], -7)
END
```

#### Previous Custom Date Header
- **Internal Name:** `[Calculation_67202197383282709]`
- **Type:** string (measure)
- **Formula Length:** 231 chars
```tableau
//LOOKUP(ATTR([Custom Date Header KPI]), -1)
if [Parameters].[Parameter 1 1] <> 'Daily' then 
LOOKUP(ATTR([Custom Date Header (copy)_67202197335703555]), -1)
ELSE 
LOOKUP(ATTR([Custom Date Header (copy)_67202197335703555]), -7)
END
```

#### Previous Day Header
- **Internal Name:** `[Variance Day Header (copy)_3072440155329392645]`
- **Type:** string (dimension)
- **Formula Length:** 67 chars
```tableau
IF [Parameters].[Parameter 1 1]='Daily' 
THEN '(Previous Day):'
END
```

#### Prior Period Value
- **Internal Name:** `[Calculation_67202197386854423]`
- **Type:** string (dimension)
- **Formula Length:** 210 chars
```tableau
IF [Parameters].[Parameter 1 1] = 'Daily'
THEN
'Same Day Last Week'
ELSEIF  [Parameters].[Parameter 1 1] = 'Weekly'
THEN
'Previous Week'
ELSEIF [Parameters].[Parameter 1 1] = 'Monthly'
THEN
'Previous Month'
END
```

#### Select Streaming App Filter
- **Internal Name:** `[Calculation_1056657070945480705]`
- **Type:** string (dimension)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1056657070933176320] = [Parameters].[Parameter 2] THEN [Calculation_1056657070933176320] ELSE NULL END
```

#### Select TV Channel
- **Internal Name:** `[Parameter 4]`
- **Type:** string (measure)
- **Formula Length:** 15 chars
```tableau
"foxtel sports"
```

#### Start Date for ADVERTISER
- **Internal Name:** `[Start Date (copy)_1103100435010695168]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### Start Date for Explorer
- **Internal Name:** `[Parameter 10]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### Start Date for TV
- **Internal Name:** `[Start Date for ADVERTISER (copy)_1056657070967611396]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### State
- **Internal Name:** `[Calculation_117093635529203724]`
- **Type:** string (dimension)
- **Formula Length:** 1423 chars
```tableau
IF INT([device_postal_code]) >= 1000 AND  INT([device_postal_code]) <=2599 
THEN 'NSW'
ELSEIF INT([device_postal_code]) >= 2619 AND  INT([device_postal_code]) <=2898 
THEN 'NSW'
ELSEIF INT([device_postal_code]) >= 2921 AND  INT([device_postal_code]) <=2999 
THEN 'NSW'
ELSEIF INT([device_postal_code]) >= 3000 AND  INT([device_postal_code]) <=3999 
THEN 'VIC'
ELSEIF INT([device_postal_code]) >= 8000 AND  INT([device_postal_code]) <=8999 
THEN 'VIC'
ELSEIF INT([device_postal_code]) >= 4000 AND  INT([device_postal_code]) <=4999 
THEN 'QLD'
ELSEIF INT([device_postal_code]) >= 9000 AND  INT([device_postal_code]) <=9999 
THEN 'QLD'
ELSEIF INT([device_postal_code]) >= 6000 AND  INT([device_postal_code]) <=6797 
THEN 'WA'
ELSEIF INT([device_postal_code]) = 6999
THEN 'WA'
ELSEIF INT([device_postal_code]) >= 0200 AND  INT([device_postal_code]) <=0299 
THEN 'ACT' 
ELSEIF INT([device_postal_code]) >= 2600 AND  INT([device_postal_code]) <=2618 
THEN 'ACT' 
ELSEIF INT([device_postal_code]) >= 2900 AND  INT([device_postal_code]) <=2920 
THEN 'ACT'
ELSEIF INT([device_postal_code]) >= 5000 AND  INT([device_postal_code]) <=5999 
THEN 'SA'
ELSEIF INT([device_postal_code]) >= 0800 AND  INT([device_postal_code]) <=0999 
THEN 'NT'
ELSEIF INT([device_postal_code]) >= 7000 AND  INT([device_postal_code]) <=7150 
THEN 'TAS'
ELSEIF INT([device_postal_code]) >= 7152 AND  INT([device_postal_code]) <=7999 
THEN 'TAS'
ELSE NULL
END
```

#### STC 10PLAY
- **Internal Name:** `[STC 7PLUS (copy)_1177691311255502858]`
- **Type:** string (dimension)
- **Formula Length:** 44 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC 10PLAY"
```

#### STC 10PLAY VISIBILITY
- **Internal Name:** `[STC 7PLUS VISIBILITY (copy)_1177691311257321493]`
- **Type:** boolean (dimension)
- **Formula Length:** 116 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC 10PLAY"
```

#### STC 7PLUS
- **Internal Name:** `[STC ABC (copy)_1177691311255252999]`
- **Type:** string (dimension)
- **Formula Length:** 43 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC 7PLUS"
```

#### STC 7PLUS VISIBILITY
- **Internal Name:** `[STC 9NOW VISIBILITY (copy)_1177691311257124883]`
- **Type:** boolean (dimension)
- **Formula Length:** 115 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC 7PLUS"
```

#### STC 9NOW
- **Internal Name:** `[STC 7PLUS (copy)_1177691311255334920]`
- **Type:** string (dimension)
- **Formula Length:** 42 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC 9NOW"
```

#### STC 9NOW VISIBILITY
- **Internal Name:** `[STC ABC VISIBILITY (copy)_1177691311256977426]`
- **Type:** boolean (dimension)
- **Formula Length:** 114 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC 9NOW"
```

#### STC ABC
- **Internal Name:** `[STC FOX NEWS (copy)_1177691311255146502]`
- **Type:** string (dimension)
- **Formula Length:** 41 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC ABC"
```

#### STC ABC VISIBILITY
- **Internal Name:** `[STC FOX NEWS VISIBILITY (copy)_1177691311256662033]`
- **Type:** boolean (dimension)
- **Formula Length:** 113 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC ABC"
```

#### STC APPLETV
- **Internal Name:** `[Calculation_1583578222017912842]`
- **Type:** string (dimension)
- **Formula Length:** 48 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC APPLETV"
```

#### STC APPLETV VISIBILITY
- **Internal Name:** `[Calculation_1583578222018002955]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC APPLETV"
```

#### STC BINGE
- **Internal Name:** `[STC KAYO (copy)_1535164531066642439]`
- **Type:** string (dimension)
- **Formula Length:** 46 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC BINGE"
```

#### STC BINGE VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531066769416]`
- **Type:** boolean (dimension)
- **Formula Length:** 82 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC BINGE"
```

#### STC DISNEYPLUS
- **Internal Name:** `[Calculation_1583578222017024005]`
- **Type:** string (dimension)
- **Formula Length:** 51 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC DISNEYPLUS"
```

#### STC DISNEYPLUS VISIBILITY
- **Internal Name:** `[Calculation_1583578222017269766]`
- **Type:** boolean (dimension)
- **Formula Length:** 87 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC DISNEYPLUS"
```

#### STC FLASH
- **Internal Name:** `[STC KAYO (copy)_1535164531067781131]`
- **Type:** string (dimension)
- **Formula Length:** 46 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC FLASH"
```

#### STC FLASH VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531067940876]`
- **Type:** boolean (dimension)
- **Formula Length:** 82 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC FLASH"
```

#### STC FOX NEWS
- **Internal Name:** `[STC FOXTELSPORT (copy)_1177691311254642691]`
- **Type:** string (dimension)
- **Formula Length:** 46 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC FOX NEWS"
```

#### STC FOX NEWS VISIBILITY
- **Internal Name:** `[STC FOXTELSPORT VISIBILITY (copy)_1177691311255769100]`
- **Type:** boolean (dimension)
- **Formula Length:** 118 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOX NEWS"
```

#### STC FOX8
- **Internal Name:** `[STC FOX NEWS (copy)_1177691311254945797]`
- **Type:** string (dimension)
- **Formula Length:** 42 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC FOX8"
```

#### STC FOX8 VISIBILITY
- **Internal Name:** `[STC FOXTELONE VISIBILITY (copy)_1177691311256526864]`
- **Type:** boolean (dimension)
- **Formula Length:** 114 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOX8"
```

#### STC FOXTELONE
- **Internal Name:** `[STC FOX NEWS (copy)_1177691311254822916]`
- **Type:** string (dimension)
- **Formula Length:** 47 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC FOXTELONE"
```

#### STC FOXTELONE VISIBILITY
- **Internal Name:** `[STC FOXTELSPORT VISIBILITY (copy)_1177691311256326159]`
- **Type:** boolean (dimension)
- **Formula Length:** 119 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOXTELONE"
```

#### STC FOXTELSPORT
- **Internal Name:** `[STC APPLETV (copy)_1177691311252303873]`
- **Type:** string (dimension)
- **Formula Length:** 49 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC FOXTELSPORT"
```

#### STC FOXTELSPORT VISIBILITY
- **Internal Name:** `[STC APPLETV VISIBILITY (copy)_1177691311252885506]`
- **Type:** boolean (dimension)
- **Formula Length:** 121 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOXTELSPORT"
```

#### STC KAYO
- **Internal Name:** `[STC PARAMOUNTPLUS (copy)_1535164531066273797]`
- **Type:** string (dimension)
- **Formula Length:** 45 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC KAYO"
```

#### STC KAYO VISIBILITY
- **Internal Name:** `[STC PARAMOUNTPLUS VISIBILITY (copy)_1535164531066462214]`
- **Type:** boolean (dimension)
- **Formula Length:** 81 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC KAYO"
```

#### STC LIFESTYLE
- **Internal Name:** `[STC BINGE (copy)_1535164531067125769]`
- **Type:** string (dimension)
- **Formula Length:** 50 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC LIFESTYLE"
```

#### STC LIFESTYLE VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531067318282]`
- **Type:** boolean (dimension)
- **Formula Length:** 86 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC LIFESTYLE"
```

#### STC NETFLIX
- **Internal Name:** `[Calculation_1583578222016364545]`
- **Type:** string (dimension)
- **Formula Length:** 48 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC NETFLIX"
```

#### STC NETFLIX VISIBILITY
- **Internal Name:** `[Calculation_1583578222016532482]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC NETFLIX"
```

#### STC PARAMOUNTPLUS
- **Internal Name:** `[Calculation_1583578222018629646]`
- **Type:** string (dimension)
- **Formula Length:** 54 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC PARAMOUNTPLUS"
```

#### STC PARAMOUNTPLUS VISIBILITY
- **Internal Name:** `[Calculation_1583578222018736143]`
- **Type:** boolean (dimension)
- **Formula Length:** 90 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC PARAMOUNTPLUS"
```

#### STC PRIMEVIDEO
- **Internal Name:** `[Calculation_1583578222017671175]`
- **Type:** string (dimension)
- **Formula Length:** 51 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC PRIMEVIDEO"
```

#### STC PRIMEVIDEO VISIBILITY
- **Internal Name:** `[Calculation_1583578222017843209]`
- **Type:** boolean (dimension)
- **Formula Length:** 87 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC PRIMEVIDEO"
```

#### STC SBS
- **Internal Name:** `[STC 7PLUS (copy)_1177691311255412745]`
- **Type:** string (dimension)
- **Formula Length:** 41 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC SBS"
```

#### STC SBS VISIBILITY
- **Internal Name:** `[STC SKYNEWS VISIBILITY (copy)_1177691311256162318]`
- **Type:** boolean (dimension)
- **Formula Length:** 113 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC SBS"
```

#### STC SEVENNETWORK
- **Internal Name:** `[STC 10PLAY (copy)_1177691311255609355]`
- **Type:** string (dimension)
- **Formula Length:** 50 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC SEVENNETWORK"
```

#### STC SEVENNETWORK VISIBILITY
- **Internal Name:** `[STC SKYNEWS VISIBILITY (copy)_1177691311293427736]`
- **Type:** boolean (dimension)
- **Formula Length:** 122 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC SEVENNETWORK"
```

#### STC SKYNEWS
- **Internal Name:** `[STC SEVENNETWORK (copy)_1177691311293579289]`
- **Type:** string (dimension)
- **Formula Length:** 45 chars
```tableau
//TV CHANNEL FOR SWAP CONTAINER
"STC SKYNEWS"
```

#### STC SKYNEWS VISIBILITY
- **Internal Name:** `[STC FOX NEWSVISIBILITY (copy)_1177691311255932941]`
- **Type:** boolean (dimension)
- **Formula Length:** 117 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC SKYNEWS"
```

#### STC YOUTUBE
- **Internal Name:** `[Calculation_1583578222016802819]`
- **Type:** string (dimension)
- **Formula Length:** 48 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC YOUTUBE"
```

#### STC YOUTUBE VISIBILITY
- **Internal Name:** `[Calculation_1583578222016921604]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC YOUTUBE"
```

#### STC YOUTUBEKIDS
- **Internal Name:** `[Calculation_1583578222018134028]`
- **Type:** string (dimension)
- **Formula Length:** 52 chars
```tableau
//STREAMING APP FOR SWAP CONTAINER
"STC YOUTUBEKIDS"
```

#### STC YOUTUBEKIDS VISIBILITY
- **Internal Name:** `[Calculation_1583578222018207757]`
- **Type:** boolean (dimension)
- **Formula Length:** 88 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC YOUTUBEKIDS"
```

#### Streaming App Brands
- **Internal Name:** `[Calculation_1056657070933176320]`
- **Type:** string (dimension)
- **Formula Length:** 410 chars
```tableau
CASE [brand]
    WHEN "binge" THEN "binge"
    WHEN "kayo" THEN "kayo"
    WHEN "lifestyle" THEN "lifestyle"
    WHEN "flash" THEN "flash"
    WHEN "youtube" THEN "youtube"
    WHEN "youtube kids" THEN "youtube kids"
    WHEN "netflix" THEN "netflix"
    WHEN "prime video" THEN "prime video"
    WHEN "apple tv" THEN "apple tv"
    WHEN "disney+" THEN "disney+"
    WHEN "paramount plus" THEN "paramount+"
END
```

#### Total Streaming Hours
- **Internal Name:** `[Calculation_1535164530997358592]`
- **Type:** real (measure)
- **Formula Length:** 66 chars
```tableau
DATEDIFF('second', [sitting_start_tstp], stitting_end_tstp)/3600.0
```

#### TV channels Brands
- **Internal Name:** `[Streaming App Brands (copy)_1056657070952464386]`
- **Type:** string (dimension)
- **Formula Length:** 2217 chars
```tableau
CASE [brand]
    WHEN "7plus" THEN "7plus"
    WHEN "9now" THEN "9now"
    WHEN "10play" THEN "10play"
    WHEN "a&e" THEN "a&e"
    WHEN "abc" THEN "abc"
    WHEN "arena" THEN "arena"
    WHEN "al jazeera english" THEN "al jazeera"
    WHEN "animal planet" THEN "animal planet"
    WHEN "ausbiz" THEN "ausbiz"
    WHEN "bbc" THEN "bbc"
    WHEN "bloomberg" THEN "bloomberg"
    WHEN "boomerang" THEN "boomerang"
    WHEN "boxsets" THEN "boxsets"
    WHEN "cartoon network" THEN "cartoon network"
    WHEN "cgtn" THEN "cgtn"
    WHEN "channel newsasia" THEN "newsasia"
    WHEN "cnbc" THEN "cnbc"
    WHEN "cnn" THEN "cnn"
    WHEN "crime" THEN "crime"
    WHEN "comedy" THEN "comedy"
    WHEN "crime & investigation network" THEN "crime & investigation"
    WHEN "discovery" THEN "discovery"
    WHEN "classics" THEN "classics"
    WHEN "dreamworks" THEN "dreamworks"
    WHEN "docos" THEN "docos"
    WHEN "espn" THEN "espn"
    WHEN "et now" THEN "et now"
    WHEN "fox8" THEN "fox8"
    WHEN "foxtel one" THEN "foxtel one"
    WHEN "fox news" THEN "fox news"
    WHEN "foxtel sports" THEN "foxtel sports"
    WHEN "france 24" THEN "france 24"
    WHEN "gb news" THEN "gb news"
    WHEN "history" THEN "history"
    WHEN "i24" THEN "i24"
    WHEN "ign" THEN "ign"
    WHEN "investigation discovery" THEN "investigation discovery"
    WHEN "lmn" THEN "lmn"
    WHEN "msnbc [australia]" THEN "msnbc"
    WHEN "main event" THEN "main event"
    WHEN "network 10" THEN "network 10"
    WHEN "newsmax" THEN "newsmax"
    WHEN "nhk world" THEN "nhk world"
    WHEN "nickelodeon" THEN "nickelodeon"
    WHEN "nine network" THEN "nine network"
    WHEN "racing.com (foxtel)" THEN "racing.com"
    WHEN "real.life" THEN "real.life"
    WHEN "sbs" THEN "sbs"
    WHEN "sea today" THEN "sea today"
    WHEN "seven network" THEN "seven network"
    WHEN "sky news" THEN "sky news"
    WHEN "sleuth" THEN "sleuth"
    WHEN "showcase" THEN "showcase"
    WHEN "ticker news" THEN "ticker news"
    WHEN "times now" THEN "times now"
    WHEN "tlc" THEN "tlc"
    WHEN "trt world" THEN "trt world"
    WHEN "uktv" THEN "uktv"
    WHEN "universal" THEN "universal"
    WHEN "usa today" THEN "usa today"
    WHEN "wwe" THEN "wwe"
END
```

#### Variance Header
- **Internal Name:** `[Calculation_3072440155327340548]`
- **Type:** string (dimension)
- **Formula Length:** 60 chars
```tableau
IF [Parameters].[Parameter 1 1]='Daily' 
THEN 'Variance'
END
```

#### Week Ending Date
- **Internal Name:** `[Calculation_1072982627158327313]`
- **Type:** date (dimension)
- **Formula Length:** 201 chars
```tableau
IF DATE(DATEADD( 'day', -1, DATEADD( 'week', 1, DATETRUNC( 'week', [sitting_start_date] )))) < TODAY()
THEN
DATE(DATEADD( 'day', -1, DATEADD( 'week', 1, DATETRUNC( 'week', [sitting_start_date] ))))
END
```

#### Week Starting Date
- **Internal Name:** `[Month Starting Date (copy)_944911518689443858]`
- **Type:** date (dimension)
- **Formula Length:** 107 chars
```tableau
IF [Parameters].[Parameter 1 1]='Weekly' THEN DATE(DATETRUNC('week',[Calculation_1072982627158327313])) END
```

#### Weekday Daypart Description
- **Internal Name:** `[Calculation_1072138186957189120]`
- **Type:** string (dimension)
- **Formula Length:** 910 chars
```tableau
IF DATEPART('weekday', [sitting_start_tstp]) >= 2 AND DATEPART('weekday', [sitting_start_tstp]) <= 6 THEN // Monday to Friday
    IF DATEPART('hour', [sitting_start_tstp]) >= 1 AND DATEPART('hour', [sitting_start_tstp]) < 6 THEN
        "Overnight: 1AM - 5AM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 6 AND DATEPART('hour', [sitting_start_tstp]) < 9 THEN
        "Breakfast: 6AM - 8AM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 9 AND DATEPART('hour', [sitting_start_tstp]) < 16 THEN
        "Daytime: 9AM - 3PM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 16 AND DATEPART('hour', [sitting_start_tstp]) < 18 THEN
        "Fringe: 4PM - 5PM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 18 AND DATEPART('hour', [sitting_start_tstp]) < 23 THEN
        "Prime Time: 6PM - 10PM"
    ELSE
        "Late Night: 11PM - 12AM"
    END
ELSE
    NULL // Return NULL for weekends
END
```

#### Weekday vs Weekend
- **Internal Name:** `[Calculation_643451797156360195]`
- **Type:** string (dimension)
- **Formula Length:** 142 chars
```tableau
IF DATEPART('weekday', [sitting_start_tstp]) >= 2 AND DATEPART('weekday', [sitting_start_tstp]) <= 6 THEN
    "Weekday"
ELSE
    "Weekend"
END
```

#### Weekend Daypart Description
- **Internal Name:** `[Calculation_1072138186959552513]`
- **Type:** string (dimension)
- **Formula Length:** 918 chars
```tableau
IF DATEPART('weekday', [sitting_start_tstp]) = 1 OR DATEPART('weekday', [sitting_start_tstp]) = 7 THEN // Sunday or Saturday
    IF DATEPART('hour', [sitting_start_tstp]) >= 1 AND DATEPART('hour', [sitting_start_tstp]) < 6 THEN
        "Overnight: 1AM - 5AM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 6 AND DATEPART('hour', [sitting_start_tstp]) < 9 THEN
        "Breakfast: 6AM - 8AM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 9 AND DATEPART('hour', [sitting_start_tstp]) < 12 THEN
        "Weekend AM: 9AM - 11AM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 12 AND DATEPART('hour', [sitting_start_tstp]) < 18 THEN
        "Weekend PM: 12PM - 5PM"
    ELSEIF DATEPART('hour', [sitting_start_tstp]) >= 18 AND DATEPART('hour', [sitting_start_tstp]) < 23 THEN
        "Prime Time: 6PM - 11PM"
    ELSE
        "Late Night: 11PM - 12AM"
    END
ELSE
    NULL // Return NULL for weekdays
END
```

#### Weekly Max Date - Dont Del
- **Internal Name:** `[Daily Max Date - Dont Del (copy)_1072982627159076884]`
- **Type:** date (dimension)
- **Formula Length:** 106 chars
```tableau
{ FIXED : MAX(IF [Calculation_1072982627158327313] < TODAY() THEN [Calculation_1072982627158327313] END) }
```

#### Weekly Min Date - Dont Del
- **Internal Name:** `[Weekly Max Date - Dont Del (copy)_1072982627164397594]`
- **Type:** date (dimension)
- **Formula Length:** 315 chars
```tableau
{MIN(
IF DATE(DATETRUNC('week',DATEADD('week',-7,[Daily Max Date - Dont Del (copy)_1072982627159076884])))>=[Calculation_1072982627165446171] 
THEN DATE(DATETRUNC('week',DATEADD('week',-7,[Daily Max Date - Dont Del (copy)_1072982627159076884])))
ELSE
DATE(DATETRUNC('week',[Calculation_1072982627158327313]))
END
)}
```

### Datasource: Hubbl App Usage Summary

#### Active Accounts
- **Internal Name:** `[Calculation_2936135895323336705]`
- **Type:** integer (measure)
- **Formula Length:** 24 chars
```tableau
ZN(COUNTD([martian_id]))
```

#### Active Accounts Comparison
- **Internal Name:** `[Calculation_67202197331529729]`
- **Type:** real (measure)
- **Formula Length:** 357 chars
```tableau
if [Parameters].[Parameter 1 1] <> 'Daily' then 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -1)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -1))
ELSE 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -7)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -7)) 
END
```

#### Active Accounts One Day Comparison
- **Internal Name:** `[Active Accounts Comparison (copy)_67202197375389710]`
- **Type:** real (measure)
- **Formula Length:** 200 chars
```tableau
if [Parameters].[Parameter 1 1] = 'Daily' then 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -1)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -1))
END
```

#### Average Duration One Day Comparison
- **Internal Name:** `[Active Accounts One Day Comparison (copy)_3072440155342606344]`
- **Type:** real (measure)
- **Formula Length:** 200 chars
```tableau
if [Parameters].[Parameter 1 1] = 'Daily' then 
(ZN([Calculation_1535164530998583297]) - LOOKUP(ZN([Calculation_1535164530998583297]), -1)) / ABS(LOOKUP(ZN([Calculation_1535164530998583297]), -1))
END
```

#### Average Streaming Hours
- **Internal Name:** `[Calculation_1535164530998583297]`
- **Type:** real (measure)
- **Formula Length:** 38 chars
```tableau
AVG([Calculation_1535164530997358592])
```

#### Custom Date Header For Explorer
- **Internal Name:** `[Calculation_117093635206918149]`
- **Type:** string (dimension)
- **Formula Length:** 1046 chars
```tableau
IF 
[Parameters].[Parameter 1 1] = 'Daily'
AND [event_start_date] >= [Parameters].[Parameter 10]
AND [event_start_date] <= [Parameters].[Parameter 11]
THEN
STR(LEFT(DATENAME('weekday',[event_start_date]),3))+' '+DATENAME('day',[event_start_date])+'-'+STR(LEFT(DATENAME('month',[event_start_date]),3)) 
ELSEIF 
[Parameters].[Parameter 1 1] = 'Weekly'
AND DATETRUNC('week',[event_start_date]) >= DATETRUNC('week',[Parameters].[Parameter 10])
AND DATETRUNC('week',[event_start_date]) <= DATETRUNC('week',DATEADD('week',-1,[Parameters].[Parameter 11]))
THEN 'wc '+RIGHT(LEFT(STR(DATETRUNC('week',[event_start_date])),10),2)+'-'+RIGHT(LEFT(STR(DATETRUNC('week',[event_start_date])),7),2)
ELSEIF
[Parameters].[Parameter 1 1] = 'Monthly'
AND DATETRUNC('month',[event_start_date]) >= DATETRUNC('month',[Parameters].[Parameter 10])
AND DATETRUNC('month',[event_start_date]) <= DATETRUNC('month',DATEADD('month',-1,[Parameters].[Parameter 11]))
THEN STR(LEFT(DATENAME('month',[event_start_date]),3))+'-'+(STR(DATEPART('year',[event_start_date])-2000)) 
END
```

#### DATE RANGE FOR ADVERTISER
- **Internal Name:** `[Calculation_74590871906861056]`
- **Type:** boolean (dimension)
- **Formula Length:** 151 chars
```tableau
[event_start_date] >= [Parameters].[Start Date (copy)_1103100435010695168] 
AND
[event_start_date]<= [Parameters].[End Date (copy)_1103100435010920449]
```

#### DATE RANGE FOR EXPLORER
- **Internal Name:** `[DATE RANGE FOR ADVERTISER (copy)_74590871924682755]`
- **Type:** boolean (dimension)
- **Formula Length:** 103 chars
```tableau
[event_start_date] >= [Parameters].[Parameter 10] 
AND
[event_start_date]<= [Parameters].[Parameter 11]
```

#### DATE RANGE FOR TV
- **Internal Name:** `[DATE RANGE FOR ADVERTISER (copy)_1056657070967832581]`
- **Type:** boolean (dimension)
- **Formula Length:** 182 chars
```tableau
[event_start_date] >= [Parameters].[Start Date for ADVERTISER (copy)_1056657070967611396] 
AND
[event_start_date] <= [Parameters].[End Date for ADVERTISER (copy)_1056657070967537667]
```

#### Dayparting Weekday 
- **Internal Name:** `[Calculation_643451797155831809]`
- **Type:** string (dimension)
- **Formula Length:** 819 chars
```tableau
IF DATEPART('weekday', [event_start_tstp]) >= 2 AND DATEPART('weekday', [event_start_tstp]) <= 6 THEN
    IF DATEPART('hour', [event_start_tstp]) >= 1 AND DATEPART('hour', [event_start_tstp]) < 6 THEN
        "Overnight"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 6 AND DATEPART('hour', [event_start_tstp]) < 9 THEN
        "Breakfast"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 9 AND DATEPART('hour', [event_start_tstp]) < 16 THEN
        "Daytime"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 16 AND DATEPART('hour', [event_start_tstp]) < 18 THEN
        "Fringe"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 18 AND DATEPART('hour', [event_start_tstp]) < 23 THEN
        "Prime Time"
    ELSE
        "Late Night"
    END
ELSE
    "Weekend" // Or you can leave this blank if you prefer
END
```

#### Dayparting Weekend 
- **Internal Name:** `[Calculation_643451797155966978]`
- **Type:** string (dimension)
- **Formula Length:** 823 chars
```tableau
IF DATEPART('weekday', [event_start_tstp]) = 1 OR DATEPART('weekday', [event_start_tstp]) = 7 THEN
    IF DATEPART('hour', [event_start_tstp]) >= 1 AND DATEPART('hour', [event_start_tstp]) < 6 THEN
        "Overnight"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 6 AND DATEPART('hour', [event_start_tstp]) < 9 THEN
        "Breakfast"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 9 AND DATEPART('hour', [event_start_tstp]) < 12 THEN
        "Weekend AM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 12 AND DATEPART('hour', [event_start_tstp]) < 18 THEN
        "Weekend PM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 18 AND DATEPART('hour', [event_start_tstp]) < 23 THEN
        "Prime Time"
    ELSE
        "Late Night"
    END
ELSE
    "Weekday" // Or you can leave this blank if you prefer
END
```

#### Duration In Hours
- **Internal Name:** `[Calculation_3072440155685609488]`
- **Type:** real (measure)
- **Formula Length:** 41 chars
```tableau
SUM([Calculation_2936135895652216842])/60
```

#### Duration Min
- **Internal Name:** `[Calculation_2936135895652216842]`
- **Type:** real (measure)
- **Formula Length:** 36 chars
```tableau
[Calculation_1535164530997358592]/60
```

#### End Date for ADVERTISER
- **Internal Name:** `[End Date (copy)_1103100435010920449]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-04-09#
```

#### End Date for Explorer
- **Internal Name:** `[Parameter 11]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-30#
```

#### End Date for TV
- **Internal Name:** `[End Date for ADVERTISER (copy)_1056657070967537667]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-04-09#
```

#### Granularity Matrix
- **Internal Name:** `[Parameter 1 1]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Daily"
```

#### Highlight Channel Name
- **Internal Name:** `[Calculation_1177691311300370458]`
- **Type:** boolean (dimension)
- **Formula Length:** 78 chars
```tableau
[Streaming App Brands (copy)_1056657070952464386] = [Parameters].[Parameter 4]
```

#### MAX(1)
- **Internal Name:** `[Calculation_523824996713066506]`
- **Type:** integer (measure)
- **Formula Length:** 6 chars
```tableau
MAX(1)
```

#### MAX(1) (1)
- **Internal Name:** `[Calculation_523824996713017352]`
- **Type:** integer (measure)
- **Formula Length:** 6 chars
```tableau
MAX(1)
```

#### p.STREAMING APP SWAP
- **Internal Name:** `[Parameter 1]`
- **Type:** string (measure)
- **Formula Length:** 13 chars
```tableau
"STC APPLETV"
```

#### p.TV CHANNEL SWAP
- **Internal Name:** `[p.STREAMING APP SWAP (copy)_1177691311244623872]`
- **Type:** string (measure)
- **Formula Length:** 9 chars
```tableau
"STC SBS"
```

#### Previous Day Header
- **Internal Name:** `[Variance Day Header (copy)_3072440155329392645]`
- **Type:** string (dimension)
- **Formula Length:** 67 chars
```tableau
IF [Parameters].[Parameter 1 1]='Daily' 
THEN '(Previous Day):'
END
```

#### Prior Period Value
- **Internal Name:** `[Calculation_67202197386854423]`
- **Type:** string (dimension)
- **Formula Length:** 210 chars
```tableau
IF [Parameters].[Parameter 1 1] = 'Daily'
THEN
'Same Day Last Week'
ELSEIF  [Parameters].[Parameter 1 1] = 'Weekly'
THEN
'Previous Week'
ELSEIF [Parameters].[Parameter 1 1] = 'Monthly'
THEN
'Previous Month'
END
```

#### Select TV Channel
- **Internal Name:** `[Parameter 4]`
- **Type:** string (measure)
- **Formula Length:** 15 chars
```tableau
"foxtel sports"
```

#### Start Date for ADVERTISER
- **Internal Name:** `[Start Date (copy)_1103100435010695168]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### Start Date for Explorer
- **Internal Name:** `[Parameter 10]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### Start Date for TV
- **Internal Name:** `[Start Date for ADVERTISER (copy)_1056657070967611396]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### STC 10PLAY VISIBILITY
- **Internal Name:** `[STC 7PLUS VISIBILITY (copy)_1177691311257321493]`
- **Type:** boolean (dimension)
- **Formula Length:** 116 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC 10PLAY"
```

#### STC 7PLUS VISIBILITY
- **Internal Name:** `[STC 9NOW VISIBILITY (copy)_1177691311257124883]`
- **Type:** boolean (dimension)
- **Formula Length:** 115 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC 7PLUS"
```

#### STC 9NOW VISIBILITY
- **Internal Name:** `[STC ABC VISIBILITY (copy)_1177691311256977426]`
- **Type:** boolean (dimension)
- **Formula Length:** 114 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC 9NOW"
```

#### STC ABC VISIBILITY
- **Internal Name:** `[STC FOX NEWS VISIBILITY (copy)_1177691311256662033]`
- **Type:** boolean (dimension)
- **Formula Length:** 113 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC ABC"
```

#### STC APPLETV VISIBILITY
- **Internal Name:** `[Calculation_1583578222018002955]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC APPLETV"
```

#### STC BINGE VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531066769416]`
- **Type:** boolean (dimension)
- **Formula Length:** 82 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC BINGE"
```

#### STC DISNEYPLUS VISIBILITY
- **Internal Name:** `[Calculation_1583578222017269766]`
- **Type:** boolean (dimension)
- **Formula Length:** 87 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC DISNEYPLUS"
```

#### STC FLASH VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531067940876]`
- **Type:** boolean (dimension)
- **Formula Length:** 82 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC FLASH"
```

#### STC FOX NEWS VISIBILITY
- **Internal Name:** `[STC FOXTELSPORT VISIBILITY (copy)_1177691311255769100]`
- **Type:** boolean (dimension)
- **Formula Length:** 118 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOX NEWS"
```

#### STC FOX8 VISIBILITY
- **Internal Name:** `[STC FOXTELONE VISIBILITY (copy)_1177691311256526864]`
- **Type:** boolean (dimension)
- **Formula Length:** 114 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOX8"
```

#### STC FOXTELONE VISIBILITY
- **Internal Name:** `[STC FOXTELSPORT VISIBILITY (copy)_1177691311256326159]`
- **Type:** boolean (dimension)
- **Formula Length:** 119 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOXTELONE"
```

#### STC FOXTELSPORT VISIBILITY
- **Internal Name:** `[STC APPLETV VISIBILITY (copy)_1177691311252885506]`
- **Type:** boolean (dimension)
- **Formula Length:** 121 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC FOXTELSPORT"
```

#### STC KAYO VISIBILITY
- **Internal Name:** `[STC PARAMOUNTPLUS VISIBILITY (copy)_1535164531066462214]`
- **Type:** boolean (dimension)
- **Formula Length:** 81 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC KAYO"
```

#### STC LIFESTYLE VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531067318282]`
- **Type:** boolean (dimension)
- **Formula Length:** 86 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC LIFESTYLE"
```

#### STC NETFLIX VISIBILITY
- **Internal Name:** `[Calculation_1583578222016532482]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC NETFLIX"
```

#### STC PARAMOUNTPLUS VISIBILITY
- **Internal Name:** `[Calculation_1583578222018736143]`
- **Type:** boolean (dimension)
- **Formula Length:** 90 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC PARAMOUNTPLUS"
```

#### STC PRIMEVIDEO VISIBILITY
- **Internal Name:** `[Calculation_1583578222017843209]`
- **Type:** boolean (dimension)
- **Formula Length:** 87 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC PRIMEVIDEO"
```

#### STC SBS VISIBILITY
- **Internal Name:** `[STC SKYNEWS VISIBILITY (copy)_1177691311256162318]`
- **Type:** boolean (dimension)
- **Formula Length:** 113 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC SBS"
```

#### STC SEVENNETWORK VISIBILITY
- **Internal Name:** `[STC SKYNEWS VISIBILITY (copy)_1177691311293427736]`
- **Type:** boolean (dimension)
- **Formula Length:** 122 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC SEVENNETWORK"
```

#### STC SKYNEWS VISIBILITY
- **Internal Name:** `[STC FOX NEWSVISIBILITY (copy)_1177691311255932941]`
- **Type:** boolean (dimension)
- **Formula Length:** 117 chars
```tableau
//TV CHANNEL SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872] = "STC SKYNEWS"
```

#### STC YOUTUBE VISIBILITY
- **Internal Name:** `[Calculation_1583578222016921604]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC YOUTUBE"
```

#### STC YOUTUBEKIDS VISIBILITY
- **Internal Name:** `[Calculation_1583578222018207757]`
- **Type:** boolean (dimension)
- **Formula Length:** 88 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1] = "STC YOUTUBEKIDS"
```

#### Streaming App Brands
- **Internal Name:** `[Calculation_1056657070933176320]`
- **Type:** string (dimension)
- **Formula Length:** 410 chars
```tableau
CASE [brand]
    WHEN "binge" THEN "binge"
    WHEN "kayo" THEN "kayo"
    WHEN "lifestyle" THEN "lifestyle"
    WHEN "flash" THEN "flash"
    WHEN "youtube" THEN "youtube"
    WHEN "youtube kids" THEN "youtube kids"
    WHEN "netflix" THEN "netflix"
    WHEN "prime video" THEN "prime video"
    WHEN "apple tv" THEN "apple tv"
    WHEN "disney+" THEN "disney+"
    WHEN "paramount plus" THEN "paramount+"
END
```

#### Total Streaming Hours
- **Internal Name:** `[Calculation_1535164530997358592]`
- **Type:** real (measure)
- **Formula Length:** 63 chars
```tableau
DATEDIFF('second', [event_start_tstp], [event_end_tstp])/3600.0
```

#### TV channels Brands
- **Internal Name:** `[Streaming App Brands (copy)_1056657070952464386]`
- **Type:** string (dimension)
- **Formula Length:** 2217 chars
```tableau
CASE [brand]
    WHEN "7plus" THEN "7plus"
    WHEN "9now" THEN "9now"
    WHEN "10play" THEN "10play"
    WHEN "a&e" THEN "a&e"
    WHEN "abc" THEN "abc"
    WHEN "arena" THEN "arena"
    WHEN "al jazeera english" THEN "al jazeera"
    WHEN "animal planet" THEN "animal planet"
    WHEN "ausbiz" THEN "ausbiz"
    WHEN "bbc" THEN "bbc"
    WHEN "bloomberg" THEN "bloomberg"
    WHEN "boomerang" THEN "boomerang"
    WHEN "boxsets" THEN "boxsets"
    WHEN "cartoon network" THEN "cartoon network"
    WHEN "cgtn" THEN "cgtn"
    WHEN "channel newsasia" THEN "newsasia"
    WHEN "cnbc" THEN "cnbc"
    WHEN "cnn" THEN "cnn"
    WHEN "crime" THEN "crime"
    WHEN "comedy" THEN "comedy"
    WHEN "crime & investigation network" THEN "crime & investigation"
    WHEN "discovery" THEN "discovery"
    WHEN "classics" THEN "classics"
    WHEN "dreamworks" THEN "dreamworks"
    WHEN "docos" THEN "docos"
    WHEN "espn" THEN "espn"
    WHEN "et now" THEN "et now"
    WHEN "fox8" THEN "fox8"
    WHEN "foxtel one" THEN "foxtel one"
    WHEN "fox news" THEN "fox news"
    WHEN "foxtel sports" THEN "foxtel sports"
    WHEN "france 24" THEN "france 24"
    WHEN "gb news" THEN "gb news"
    WHEN "history" THEN "history"
    WHEN "i24" THEN "i24"
    WHEN "ign" THEN "ign"
    WHEN "investigation discovery" THEN "investigation discovery"
    WHEN "lmn" THEN "lmn"
    WHEN "msnbc [australia]" THEN "msnbc"
    WHEN "main event" THEN "main event"
    WHEN "network 10" THEN "network 10"
    WHEN "newsmax" THEN "newsmax"
    WHEN "nhk world" THEN "nhk world"
    WHEN "nickelodeon" THEN "nickelodeon"
    WHEN "nine network" THEN "nine network"
    WHEN "racing.com (foxtel)" THEN "racing.com"
    WHEN "real.life" THEN "real.life"
    WHEN "sbs" THEN "sbs"
    WHEN "sea today" THEN "sea today"
    WHEN "seven network" THEN "seven network"
    WHEN "sky news" THEN "sky news"
    WHEN "sleuth" THEN "sleuth"
    WHEN "showcase" THEN "showcase"
    WHEN "ticker news" THEN "ticker news"
    WHEN "times now" THEN "times now"
    WHEN "tlc" THEN "tlc"
    WHEN "trt world" THEN "trt world"
    WHEN "uktv" THEN "uktv"
    WHEN "universal" THEN "universal"
    WHEN "usa today" THEN "usa today"
    WHEN "wwe" THEN "wwe"
END
```

#### Variance Header
- **Internal Name:** `[Calculation_3072440155327340548]`
- **Type:** string (dimension)
- **Formula Length:** 60 chars
```tableau
IF [Parameters].[Parameter 1 1]='Daily' 
THEN 'Variance'
END
```

#### Weekday Daypart Description
- **Internal Name:** `[Calculation_1072138186957189120]`
- **Type:** string (dimension)
- **Formula Length:** 886 chars
```tableau
IF DATEPART('weekday', [event_start_tstp]) >= 2 AND DATEPART('weekday', [event_start_tstp]) <= 6 THEN // Monday to Friday
    IF DATEPART('hour', [event_start_tstp]) >= 1 AND DATEPART('hour', [event_start_tstp]) < 6 THEN
        "Overnight: 1AM - 5AM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 6 AND DATEPART('hour', [event_start_tstp]) < 9 THEN
        "Breakfast: 6AM - 8AM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 9 AND DATEPART('hour', [event_start_tstp]) < 16 THEN
        "Daytime: 9AM - 3PM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 16 AND DATEPART('hour', [event_start_tstp]) < 18 THEN
        "Fringe: 4PM - 5PM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 18 AND DATEPART('hour', [event_start_tstp]) < 23 THEN
        "Prime Time: 6PM - 10PM"
    ELSE
        "Late Night: 11PM - 12AM"
    END
ELSE
    NULL // Return NULL for weekends
END
```

#### Weekend Daypart Description
- **Internal Name:** `[Calculation_1072138186959552513]`
- **Type:** string (dimension)
- **Formula Length:** 894 chars
```tableau
IF DATEPART('weekday', [event_start_tstp]) = 1 OR DATEPART('weekday', [event_start_tstp]) = 7 THEN // Sunday or Saturday
    IF DATEPART('hour', [event_start_tstp]) >= 1 AND DATEPART('hour', [event_start_tstp]) < 6 THEN
        "Overnight: 1AM - 5AM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 6 AND DATEPART('hour', [event_start_tstp]) < 9 THEN
        "Breakfast: 6AM - 8AM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 9 AND DATEPART('hour', [event_start_tstp]) < 12 THEN
        "Weekend AM: 9AM - 11AM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 12 AND DATEPART('hour', [event_start_tstp]) < 18 THEN
        "Weekend PM: 12PM - 5PM"
    ELSEIF DATEPART('hour', [event_start_tstp]) >= 18 AND DATEPART('hour', [event_start_tstp]) < 23 THEN
        "Prime Time: 6PM - 11PM"
    ELSE
        "Late Night: 11PM - 12AM"
    END
ELSE
    NULL // Return NULL for weekdays
END
```

---
## 6. Worksheets

| # | Name | Mark Type | Rows | Cols |
|---|------|-----------|------|------|
| 1 | ** Streaming App Saga** | Square | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bran... | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calc... |
| 2 | **01 YOUTUBE DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 3 | **010 PARAMOUNT DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 4 | **010 PARAMOUNT ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 5 | **011 FOR ADVERTISER** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Ca... | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitt... |
| 6 | **012 KAYO DAY ** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 7 | **012 KAYO ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 8 | **013 BINGE DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 9 | **013 BINGE ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 10 | **014 LIFESTYLE DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 11 | **014 LIFESTYLE ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 12 | **015 FLASH DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 13 | **015 FLASH ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 14 | **016 TV FOR CHANNELS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitt... |
| 15 | **017 FOXTEL SPORT DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 16 | **018 FOXTEL SPORT END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 17 | **019 FOXTELNEWS DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 18 | **02 YOUTUBE ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 19 | **020 FOXTELNEWS END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 20 | **021 SKYNEWS DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 21 | **022 SKYNEWS END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 22 | **023 FOXONE DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 23 | **024 FOXONE END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 24 | **025 FOX8 DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 25 | **026 FOX8 END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 26 | **027 ABC DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 27 | **028 ABC END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 28 | **029 7PLUS DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 29 | **03 YOUTUBEKIDS DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 30 | **030 7PLUS END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 31 | **031 9NOW DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 32 | **032 9NOW END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 33 | **033 SBS DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 34 | **034 SBS END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 35 | **035 10PLAY DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 36 | **036 10PLAY END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 37 | **037 SEVENN DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 38 | **038 SEVENN END** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:St... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 39 | **04 YOUTUBEKIDS ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 40 | **05 DISNEYPLUS DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 41 | **06 DISNEYPLUS ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 42 | **07 NETFLIX DAY ** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 43 | **07 NETFLIX ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 44 | **08 APPLETV DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 45 | **08 APPLETV ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 46 | **09 PRIME  ENDS** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 47 | **09 PRIME VIDEO DAY** | Square | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:br... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 48 | **Dayparting  Weekend** | Text |  | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Ca... |
| 49 | **Dayparting Weekday** | Text |  | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Ca... |
| 50 | **TV channel Day** | Line | [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calc... | [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitti... |
| 51 | **TV channel End** | Line | [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calc... | [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitti... |
| 52 | **WEEKDAYS VS WEEKEND** | Square | [federated.0npxhhf03mj1ab142e1i003zk0qb].[none:bra... | ([federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitt... |
| 53 | **Weekend wins** | Square | [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitti... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 54 | **When to advertise on weekdays** | Square | [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitti... | (([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:C... |
| 55 | **Zoom into Active Customers** | Bar | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bran... | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calcu... |
| 56 | **Zoom into Average Duration** | Bar | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bran... | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calcu... |

### 6.1  Streaming App Saga
- **Mark Type:** Square
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]`
- **Cols:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1295066368384970757:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1295066368385011718:qk])`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"binge"', '"disney"', '"flash"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1295066368385011718:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '87', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-align': 'center', 'vertical-align': 'center', 'text-format': 'n#,##0.0;-#,##0.0'}
  - pane: {'border-width': '0', 'border-style': 'solid'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '1.5712155103683472', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'mark-transparency': '170', 'has-stroke': 'true', 'stroke-color': '#71e9ae'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.88955801725387573', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '170', 'has-stroke': 'true'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.2 01 YOUTUBE DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTube"', '"youtube"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none', 'background-color': '#f5f7fa'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.3 010 PARAMOUNT DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"paramount plus"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.4 010 PARAMOUNT ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"paramount plus"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.5 011 FOR ADVERTISER
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_1056657070933176320:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok] * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_1056657070933176320:nk]` (class=categorical) values=['[union]', '"binge"', '"prime video"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_74590871906861056:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['6']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': 'Choose Your Streaming App'}
  - parameter-ctrl: {'title': 'Start Date for ADVERTISER'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.6 012 KAYO DAY 
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"kayo"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.7 012 KAYO ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"kayo"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.8 013 BINGE DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"binge"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.9 013 BINGE ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"binge"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.10 014 LIFESTYLE DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"lifestyle"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.11 014 LIFESTYLE ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"lifestyle"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.12 015 FLASH DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"flash"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.13 015 FLASH ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"flash"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.14 016 TV FOR CHANNELS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok] * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['[union]', '"10play"', '"7plus"', '"9now"', '"abc"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['6']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - parameter-ctrl: {'title': 'Start Date for ADVERTISER'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.15 017 FOXTEL SPORT DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel sports"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.16 018 FOXTEL SPORT END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel sports"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.17 019 FOXTELNEWS DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox news"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.18 02 YOUTUBE ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTube"', '"youtube"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.19 020 FOXTELNEWS END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox news"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.20 021 SKYNEWS DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sky news"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.21 022 SKYNEWS END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sky news"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.22 023 FOXONE DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel one"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.23 024 FOXONE END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel one"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.24 025 FOX8 DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox8"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.25 026 FOX8 END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox8"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.26 027 ABC DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"abc"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.27 028 ABC END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"abc"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.28 029 7PLUS DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"7plus"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.29 03 YOUTUBEKIDS DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTubeKids"', '"youtube kids"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.30 030 7PLUS END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"7plus"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.31 031 9NOW DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"9now"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.32 032 9NOW END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"9now"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.33 033 SBS DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sbs"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.34 034 SBS END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sbs"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.35 035 10PLAY DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"10play"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.36 036 10PLAY END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"10play"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.37 037 SEVENN DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"seven network"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "If it's Weekday "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.38 038 SEVENN END
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"seven network"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8', 'text-format': '*0.0%', 'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#fafafa'}
  - table: {'background-color': '#ffffff', 'band-level (scope=rows)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - quick-filter: {'title': "if it's Weekend "}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.39 04 YOUTUBEKIDS ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTubeKids"', '"youtube kids"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.40 05 DISNEYPLUS DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"DisneyPlus"', '"disney"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.41 06 DISNEYPLUS ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"DisneyPlus"', '"disney"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.42 07 NETFLIX DAY 
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"Netflix"', '"netflix"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.43 07 NETFLIX ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"Netflix"', '"netflix"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.44 08 APPLETV DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"apple.tv"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.45 08 APPLETV ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"apple.tv"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.46 09 PRIME  ENDS
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"prime video"', '"prime.video"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.47 09 PRIME VIDEO DAY
- **Mark Type:** Square
- **Rows:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok])`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"prime video"', '"prime.video"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '49', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'width': '128', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.48 Dayparting  Weekend
- **Mark Type:** Text
- **Cols:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok])`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
- **Styles:**
  - axis: {'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '52', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none', 'font-size': '9'}
  - header: {'height': '28', 'border-width': '0', 'border-style': 'none', 'background-color': '#f5f7fa'}
  - label: {'display': 'false', 'text-align': 'center', 'vertical-align': 'center', 'font-size': '9', 'font-size (scope=cols)': '8'}
  - pane: {'border-width': '0', 'border-style': 'none', 'background-color': '#00000000'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false', 'font-size': '20', 'font-weight': 'normal'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - cell: {'text-align': 'center'}
  - mark: {'size': '0.42779004573822021', 'mark-labels-cull': 'true', 'mark-labels-show': 'true', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '255'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.49 Dayparting Weekday
- **Mark Type:** Text
- **Cols:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok])`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[attr:Calculation_1072138186957189120:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[level-members]']
- **Styles:**
  - axis: {'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '69', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none', 'font-size': '8'}
  - header: {'height': '24', 'border-width': '0', 'border-style': 'none', 'background-color': '#f5f7fa'}
  - label: {'display': 'false', 'text-align': 'center', 'vertical-align': 'center', 'font-size': '9', 'font-size (scope=cols)': '8'}
  - pane: {'border-width': '0', 'border-style': 'none', 'background-color': '#00000000'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false', 'font-weight': 'normal', 'font-size': '20'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.0099999997764825821', 'mark-labels-show': 'true', 'mark-labels-cull': 'true', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '255'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.50 TV channel Day
- **Mark Type:** Line
- **Rows:** `[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_2936135895323336705:qk]`
- **Cols:** `[federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['"puck"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_tstp:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_2936135895323336705:qk]
- **Styles:**
  - axis: {'title (scope=rows)': '<Active Viewers>', 'tick-color': '#00000000', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'font-size': '8'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - label: {'font-size': '8'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=cols)': '0', 'band-level (scope=cols)': '1', 'band-size (scope=rows)': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'div-level (scope=cols)': '0'}
  - mark: {'size': '0.0099999997764825821', 'mark-labels-show': 'true', 'mark-labels-range-min': 'false', 'mark-labels-range-field': '[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_2936135895323336705:qk]', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.51 TV channel End
- **Mark Type:** Line
- **Rows:** `[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_2936135895323336705:qk]`
- **Cols:** `[federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['"puck"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_tstp:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_2936135895323336705:qk]
- **Styles:**
  - axis: {'title (scope=rows)': '<Active Users>', 'tick-color': '#00000000', 'stroke-size': '0', 'line-visibility': 'off', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=cols)': '0', 'band-level (scope=cols)': '1', 'band-size (scope=rows)': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'div-level (scope=cols)': '0'}
  - mark: {'size': '0.0099999997764825821', 'mark-labels-show': 'true', 'mark-labels-range-min': 'false', 'mark-labels-range-field': '[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_2936135895323336705:qk]', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.52 WEEKDAYS VS WEEKEND
- **Mark Type:** Square
- **Rows:** `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]`
- **Cols:** `([federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok] * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[Action (App Name,Device Type)]` (class=categorical) values=['[crossjoin]', '[level-members]', '[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[Action (Device Type)]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_117093635206918149:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"binge"', '"disney"', '"flash"']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[level-members]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'height': '69', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '83', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-style (scope=rows)': 'none', 'border-width': '0'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '165'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.53 Weekend wins
- **Mark Type:** Square
- **Rows:** `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155966978:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '65', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'height': '24', 'border-width': '0', 'border-style': 'none', 'background-color': '#f5f7fa'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.54 When to advertise on weekdays
- **Mark Type:** Square
- **Rows:** `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]`
- **Cols:** `(([federated.0npxhhf03mj1ab142e1i003zk0qb].[none:Calculation_643451797155831809:nk] / [federated.0npxhhf03mj1ab142e1i003zk0qb].[hr:sitting_start_tstp:ok]) * ([federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk] + [federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:brand:nk]` (class=categorical) values=['[level-members]']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[federated.0npxhhf03mj1ab142e1i003zk0qb].[wd:sitting_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[federated.0npxhhf03mj1ab142e1i003zk0qb].[usr:Calculation_523824996713017352:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '65', 'text-format': '*▲0.0%;▼0.0%;0.0%', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'height': '24', 'border-width': '0', 'border-style': 'none', 'background-color': '#f5f7fa'}
  - label: {'text-format': '*0.0%', 'font-size': '8', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'col-width': '80', 'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '129'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.55 Zoom into Active Customers
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]`
- **Cols:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_117093635206918149:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"binge"', '"disney"', '"flash"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '47', 'font-size': '9', 'text-format': 'n#,##0.00;-#,##0.00', 'border-color (scope=cols)': '#01013c', 'border-width (scope=cols)': '0', 'border-style (scope=cols)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=cols)': '#00000000', 'band-color (scope=rows)': '#00000000', 'background-color': '#f5f5f5'}
  - label: {'display': 'false', 'font-size': '8', 'text-format': 'n#,##0;-#,##0'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=cols)': '#00000000', 'band-color (scope=rows)': '#00000000', 'border-color (scope=cols)': '#01013c', 'border-width (scope=cols)': '1', 'border-style (scope=cols)': 'solid'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '1', 'line-visibility': 'on', 'fill-above': '#00000000', 'fill-below': '#00000000', 'line-pattern-only': 'dashed', 'text-format': 'n#,##0;-#,##0', 'stroke-color': '#898989'}
  - refband: {'reverse-palette': 'false'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '5', 'stroke-color (scope=cols)': '#01013c', 'div-level (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#ffffff', 'line-pattern-only (scope=cols)': 'solid', 'div-level (scope=cols)': '0', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'text-align': 'left'}
  - mark: {'size': '1.1314364671707153', 'mark-labels-show': 'true', 'mark-labels-range-max': 'true', 'mark-color': '#01013c', 'mark-transparency': '170', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-labels-range-min': 'true'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.56 Zoom into Average Duration
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]`
- **Cols:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1535164530998583297:qk]`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_117093635206918149:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"binge"', '"disney"', '"flash"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'height': '47', 'font-size': '9', 'border-color (scope=cols)': '#01013c', 'border-width (scope=cols)': '0', 'border-style (scope=cols)': 'none', 'color': '#01013e', 'text-format': 'n#,##0.00;-#,##0.00'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=cols)': '#00000000', 'band-color (scope=rows)': '#00000000', 'background-color': '#f5f5f5'}
  - label: {'display': 'false', 'font-size': '8', 'color': '#01013e', 'text-format': 'n#,##0.00;-#,##0.00'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=cols)': '#00000000', 'band-color (scope=rows)': '#00000000', 'border-color (scope=cols)': '#01013c', 'border-width (scope=cols)': '1', 'border-style (scope=cols)': 'solid'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=rows)': 'false', 'color': '#01013e'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '1', 'line-visibility': 'on', 'fill-above': '#00000000', 'fill-below': '#00000000', 'line-pattern-only': 'dashed', 'text-format': 'n#,##0"H";-#,##0"H"', 'stroke-color': '#8989894b'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '5', 'line-visibility': 'on', 'line-pattern-only': 'solid', 'stroke-color': '#333a43', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#01013e', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '5', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#01013e'}
  - table-div: {'stroke-size (scope=rows)': '5', 'stroke-color (scope=cols)': '#01013c', 'div-level (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#ffffff', 'line-pattern-only (scope=cols)': 'solid', 'div-level (scope=cols)': '0', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'text-align': 'left'}
  - mark: {'size': '1.626187801361084', 'mark-labels-range-max': 'true', 'mark-labels-show': 'true', 'mark-labels-range-scope': 'pane', 'mark-labels-range-min': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-labels-range-field': '[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1535164530998583297:qk]', 'mark-color': '#2ee2a0', 'mark-transparency': '170', 'has-stroke': 'false'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


---
## 7. Dashboards & Layout

### 7.1 Hubbl Universe Unveiled Season 1
- **Size:** 1400 x 8524 px
- **Min Size:** 1400 x 8524 px

#### Worksheet Placements
| Worksheet | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| ** Streaming App Saga** | (24355, 12412) | 24429 x 5161 |
| **Zoom into Active Customers** | (48784, 12412) | 19857 x 5161 |
| **Zoom into Average Duration** | (68641, 12412) | 19857 x 5161 |
| **WEEKDAYS VS WEEKEND** | (7214, 18477) | 85573 x 4785 |
| **Dayparting Weekday** | (23926, 26455) | 66217 x 1119 |
| **Dayparting  Weekend** | (23926, 27985) | 66217 x 1119 |
| **When to advertise on weekdays** | (7499, 30831) | 85002 x 4875 |
| **Weekend wins** | (7499, 37060) | 85002 x 4456 |
| **01 YOUTUBE DAY** | (7214, 47595) | 85572 x 2879 |
| **02 YOUTUBE ENDS** | (7214, 50756) | 85572 x 1433 |
| **012 KAYO DAY ** | (7214, 44163) | 85572 x 3070 |
| **012 KAYO ENDS** | (7214, 47533) | 85572 x 1528 |
| **013 BINGE DAY** | (7214, 47595) | 85572 x 2879 |
| **013 BINGE ENDS** | (7214, 50756) | 85572 x 1433 |
| **014 LIFESTYLE DAY** | (7214, 50560) | 85572 x 3059 |
| **014 LIFESTYLE ENDS** | (7214, 53918) | 85572 x 1523 |
| **015 FLASH DAY** | (7214, 50560) | 85572 x 3059 |
| **015 FLASH ENDS** | (7214, 53918) | 85572 x 1523 |
| **03 YOUTUBEKIDS DAY** | (7214, 47595) | 85572 x 2879 |
| **04 YOUTUBEKIDS ENDS** | (7214, 50756) | 85572 x 1433 |
| **05 DISNEYPLUS DAY** | (7214, 50460) | 85572 x 3134 |
| **06 DISNEYPLUS ENDS** | (7214, 53893) | 85572 x 1553 |
| **07 NETFLIX DAY ** | (7214, 50460) | 85572 x 3059 |
| **07 NETFLIX ENDS** | (7214, 53818) | 85572 x 1523 |
| **08 APPLETV DAY** | (7213, 47501) | 85574 x 2944 |
| **08 APPLETV ENDS** | (7213, 50727) | 85574 x 1459 |
| **09 PRIME VIDEO DAY** | (7213, 50460) | 85574 x 3134 |
| **09 PRIME  ENDS** | (7213, 53893) | 85574 x 1553 |
| **010 PARAMOUNT DAY** | (7214, 47501) | 85572 x 4303 |
| **010 PARAMOUNT ENDS** | (7214, 52086) | 85572 x 106 |
| **011 FOR ADVERTISER** | (11143, 54963) | 10572 x 2531 |
| **011 FOR ADVERTISER** | (27215, 55245) | 10572 x 516 |
| **011 FOR ADVERTISER** | (45144, 55409) | 10143 x 1897 |
| **011 FOR ADVERTISER** | (60787, 55409) | 10143 x 1897 |
| **011 FOR ADVERTISER** | (7213, 58258) | 85574 x 5465 |
| **TV channel Day** | (11071, 66729) | 37142 x 4104 |
| **TV channel End** | (50498, 66729) | 36428 x 4104 |
| **017 FOXTEL SPORT DAY** | (7214, 76337) | 85572 x 2879 |
| **018 FOXTEL SPORT END** | (7214, 79498) | 85572 x 1433 |
| **019 FOXTELNEWS DAY** | (7214, 65070) | 85572 x 2455 |
| **020 FOXTELNEWS END** | (7214, 67765) | 85572 x 1222 |
| **021 SKYNEWS DAY** | (7214, 65070) | 85572 x 2455 |
| **022 SKYNEWS END** | (7214, 67765) | 85572 x 1222 |
| **023 FOXONE DAY** | (7214, 65070) | 85572 x 2455 |
| **024 FOXONE END** | (7214, 67765) | 85572 x 1222 |
| **025 FOX8 DAY** | (7214, 65070) | 85572 x 2455 |
| **026 FOX8 END** | (7214, 67765) | 85572 x 1222 |
| **027 ABC DAY** | (7214, 65070) | 85572 x 2455 |
| **028 ABC END** | (7214, 67765) | 85572 x 1222 |
| **029 7PLUS DAY** | (7214, 65070) | 85572 x 2455 |
| **030 7PLUS END** | (7214, 67765) | 85572 x 1222 |
| **031 9NOW DAY** | (7214, 65070) | 85572 x 2455 |
| **032 9NOW END** | (7214, 67765) | 85572 x 1222 |
| **033 SBS DAY** | (7214, 76337) | 85572 x 2879 |
| **034 SBS END** | (7214, 79498) | 85572 x 1433 |
| **035 10PLAY DAY** | (7214, 76337) | 85572 x 2879 |
| **036 10PLAY END** | (7214, 79498) | 85572 x 1433 |
| **037 SEVENN DAY** | (7214, 78895) | 85572 x 1054 |
| **038 SEVENN END** | (7214, 80231) | 85572 x 703 |
| **016 TV FOR CHANNELS** | (11143, 83893) | 10572 x 2155 |
| **016 TV FOR CHANNELS** | (27215, 83893) | 10572 x 516 |
| **016 TV FOR CHANNELS** | (45144, 84151) | 10143 x 1897 |
| **016 TV FOR CHANNELS** | (60787, 84151) | 10143 x 1897 |
| **016 TV FOR CHANNELS** | (7213, 87000) | 85574 x 5461 |

#### Image Placements
| Image | Position (x,y) | Size (w x h) |
|-------|---------------|--------------|
| `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1173 |
| `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1173 |
| `Image/Hubbl_Diamond.png` | (7143, 1173) | 14285 x 704 |
| `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 4387) | 3571 x 1173 |
| `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 4387) | 3571 x 1173 |
| `Image/Andy.png` | (86142, 11766) | 3571 x 587 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 41928) | 3571 x 1173 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 41928) | 3571 x 1173 |
| `Image/Hamish PNG (1).png` | (68357, 53178) | 3571 x 704 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 64218) | 3571 x 1173 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 64218) | 3571 x 1173 |
| `Image/Andy.png` | (68357, 81920) | 3571 x 704 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 92960) | 3571 x 1173 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 92960) | 3571 x 1173 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 98826) | 3571 x 1173 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 98826) | 3571 x 1173 |

#### Parameter Controls
- **[Parameters].[Parameter 10]** at (51787, 3941) size 10714x446
- **[Parameters].[Parameter 11]** at (69643, 3941) size 11428x446
- **[Parameters].[Parameter 1 1]** at (59714, 11883) size 9286x399
- **[Parameters].[Parameter 1]** at (44714, 43618) size 10571x2485
- **[Parameters].[Start Date (copy)_1103100435010695168]** at (78286, 55151) size 10572x587
- **[Parameters].[End Date (copy)_1103100435010920449]** at (78286, 55832) size 10572x587
- **[Parameters].[Parameter 4]** at (67501, 65743) size 10714x610
- **[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872]** at (45070, 72313) size 10571x2487
- **[Parameters].[Start Date for ADVERTISER (copy)_1056657070967611396]** at (76500, 73100) size 10572x573
- **[Parameters].[End Date for ADVERTISER (copy)_1056657070967537667]** at (76500, 73861) size 10572x573
- **[Parameters].[Start Date for TV (copy)_1177691311264059414]** at (78286, 83893) size 10572x587
- **[Parameters].[End Date for TV (copy)_1177691311264149527]** at (78286, 84574) size 10572x587

#### Layout Structure
*563 layout zones (flow containers and spacers)*

| Direction | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| vert | (0, 0) | 100000 x 100000 |
| horz | (0, 0) | 100000 x 1173 |
| vert | (3571, 0) | 92858 x 1173 |
| horz | (0, 1173) | 100000 x 3214 |
| vert | (7143, 1173) | 85715 x 3214 |
| horz | (7143, 1173) | 85715 x 704 |
| horz | (7143, 2253) | 85715 x 1688 |
| horz | (7143, 3941) | 85715 x 446 |
| vert | (0, 4387) | 100000 x 37541 |
| horz | (0, 4387) | 100000 x 1173 |
| vert | (3571, 4387) | 92858 x 1173 |
| horz | (0, 5560) | 100000 x 5866 |
| vert | (10713, 5560) | 78574 x 5866 |
| horz | (10713, 6100) | 78574 x 1173 |
| horz | (10713, 7508) | 78574 x 3519 |
| vert | (13070, 7520) | 12857 x 3495 |
| horz | (13070, 8787) | 12857 x 1173 |
| vert | (28213, 7520) | 58717 x 3495 |
| horz | (28213, 7872) | 58717 x 1231 |
| horz | (28213, 9490) | 58717 x 1173 |
| horz | (10713, 11027) | 78574 x 352 |
| vert | (63573, 11027) | 12857 x 352 |
| vert | (76430, 11027) | 12857 x 352 |
| horz | (0, 11719) | 100000 x 5866 |
| vert | (7142, 11719) | 85143 x 5866 |
| horz | (7142, 11719) | 85143 x 681 |
| vert | (59714, 11766) | 9286 x 587 |
| horz | (7142, 12400) | 85143 x 5185 |
| horz | (24355, 12412) | 64143 x 5161 |
| horz | (0, 17878) | 100000 x 5866 |
| vert | (7143, 17878) | 85715 x 5866 |
| vert | (7143, 18465) | 85715 x 5279 |
| horz | (7214, 23262) | 85573 x 469 |
| horz | (0, 24037) | 100000 x 5866 |
| vert | (7142, 24037) | 85714 x 5866 |
| horz | (7142, 24624) | 85714 x 1173 |
| horz | (7142, 26032) | 85714 x 3496 |
| vert | (9784, 26091) | 11786 x 3378 |
| vert | (23855, 26091) | 66359 x 3378 |
| horz | (23855, 26443) | 66359 x 1143 |
| horz | (23855, 27973) | 66359 x 1143 |
| horz | (0, 29903) | 100000 x 5866 |
| vert | (7428, 29950) | 85144 x 5772 |
| horz | (7499, 30549) | 85002 x 282 |
| horz | (0, 36062) | 100000 x 5866 |
| vert | (7428, 36109) | 85144 x 5772 |
| horz | (7499, 36708) | 85002 x 352 |
| vert | (0, 41928) | 100000 x 22290 |
| horz | (0, 41928) | 100000 x 1173 |
| vert | (3571, 41928) | 92858 x 1173 |
| horz | (0, 43101) | 100000 x 3519 |
| vert | (7143, 43101) | 85714 x 3519 |
| horz | (7214, 43301) | 85572 x 3119 |
| horz | (42571, 43348) | 14857 x 3025 |
| vert | (44714, 43407) | 10571 x 2907 |
| horz | (0, 46620) | 100000 x 5866 |
| vert | (7143, 46620) | 85714 x 5866 |
| horz | (7214, 47219) | 85572 x 376 |
| horz | (0, 43125) | 100000 x 6249 |
| vert | (7143, 43125) | 85714 x 6249 |
| horz | (7214, 43763) | 85572 x 400 |
| horz | (0, 46620) | 100000 x 5866 |
| vert | (7143, 46620) | 85714 x 5866 |
| horz | (7214, 47219) | 85572 x 376 |
| horz | (0, 49526) | 100000 x 6231 |
| vert | (7143, 49526) | 85714 x 6231 |
| horz | (7214, 50161) | 85572 x 399 |
| horz | (0, 49526) | 100000 x 6231 |
| vert | (7143, 49526) | 85714 x 6231 |
| horz | (7214, 50161) | 85572 x 399 |
| horz | (0, 46620) | 100000 x 5866 |
| vert | (7143, 46620) | 85714 x 5866 |
| horz | (7214, 47219) | 85572 x 376 |
| horz | (0, 49526) | 100000 x 6231 |
| vert | (7143, 49526) | 85714 x 6231 |
| horz | (7214, 50161) | 85572 x 299 |
| horz | (0, 49526) | 100000 x 6132 |
| vert | (7143, 49526) | 85714 x 6132 |
| horz | (7214, 50161) | 85572 x 299 |
| horz | (0, 46620) | 100000 x 5866 |
| vert | (7142, 46620) | 85716 x 5866 |
| horz | (7213, 47219) | 85574 x 282 |
| horz | (0, 49526) | 100000 x 6231 |
| vert | (7142, 49526) | 85716 x 6231 |
| horz | (7213, 50161) | 85574 x 299 |
| horz | (0, 46620) | 100000 x 5866 |
| vert | (7143, 46620) | 85714 x 5866 |
| horz | (7214, 47219) | 85572 x 282 |
| horz | (0, 52779) | 100000 x 5279 |
| vert | (7143, 52779) | 85714 x 5279 |
| horz | (7214, 53178) | 85572 x 704 |
| horz | (7214, 53882) | 85572 x 376 |
| horz | (7214, 54258) | 85572 x 3495 |
| horz | (9286, 54305) | 14286 x 3401 |
| vert | (11143, 54317) | 10572 x 3377 |
| horz | (25358, 54305) | 14286 x 3401 |
| vert | (27215, 54317) | 10572 x 3377 |
| horz | (41430, 54305) | 33214 x 3401 |
| vert | (43287, 54317) | 29500 x 3377 |
| horz | (43287, 54951) | 29500 x 2555 |
| horz | (43287, 54951) | 13857 x 2555 |
| vert | (45144, 54963) | 10143 x 2531 |
| horz | (58930, 54951) | 13857 x 2555 |
| vert | (60787, 54963) | 10143 x 2531 |
| horz | (76429, 54305) | 14286 x 3401 |
| vert | (78286, 54317) | 10572 x 3377 |
| horz | (0, 58058) | 100000 x 5866 |
| vert | (7142, 58058) | 85716 x 5866 |
| vert | (0, 64218) | 100000 x 28742 |
| horz | (0, 64218) | 100000 x 1173 |
| vert | (3571, 64218) | 92858 x 1173 |
| horz | (0, 65684) | 100000 x 5866 |
| vert | (7143, 65684) | 85714 x 5866 |
| horz | (7214, 65696) | 85572 x 704 |
| horz | (7214, 66682) | 85572 x 4198 |
| horz | (7214, 70880) | 85572 x 376 |
| horz | (0, 71843) | 100000 x 3519 |
| vert | (7143, 71843) | 85714 x 3519 |
| horz | (7214, 72043) | 85572 x 3119 |
| horz | (43213, 72090) | 14286 x 3025 |
| vert | (45070, 72102) | 10571 x 3001 |
| horz | (74643, 72090) | 14286 x 3025 |
| vert | (76500, 72102) | 10572 x 3001 |
| horz | (0, 75362) | 100000 x 5866 |
| vert | (7143, 75362) | 85714 x 5866 |
| horz | (7214, 75961) | 85572 x 376 |
| horz | (0, 64240) | 100000 x 5000 |
| vert | (7143, 64240) | 85714 x 5000 |
| horz | (7214, 64750) | 85572 x 320 |
| horz | (0, 64240) | 100000 x 5000 |
| vert | (7143, 64240) | 85714 x 5000 |
| horz | (7214, 64750) | 85572 x 320 |
| horz | (0, 64240) | 100000 x 5000 |
| vert | (7143, 64240) | 85714 x 5000 |
| horz | (7214, 64750) | 85572 x 320 |
| horz | (0, 64240) | 100000 x 5000 |
| vert | (7143, 64240) | 85714 x 5000 |
| horz | (7214, 64750) | 85572 x 320 |
| horz | (0, 64240) | 100000 x 5000 |
| vert | (7143, 64240) | 85714 x 5000 |
| horz | (7214, 64750) | 85572 x 320 |
| horz | (0, 64240) | 100000 x 5000 |
| vert | (7143, 64240) | 85714 x 5000 |
| horz | (7214, 64750) | 85572 x 320 |
| horz | (0, 64240) | 100000 x 5000 |
| vert | (7143, 64240) | 85714 x 5000 |
| horz | (7214, 64750) | 85572 x 320 |
| horz | (0, 75362) | 100000 x 5866 |
| vert | (7143, 75362) | 85714 x 5866 |
| horz | (7214, 75961) | 85572 x 376 |
| horz | (0, 75362) | 100000 x 5866 |
| vert | (7143, 75362) | 85714 x 5866 |
| horz | (7214, 75961) | 85572 x 376 |
| horz | (0, 75362) | 100000 x 5866 |
| vert | (7143, 75362) | 85714 x 5866 |
| horz | (7214, 75961) | 85572 x 376 |
| vert | (7214, 76337) | 85572 x 1279 |
| vert | (7214, 77616) | 85572 x 1279 |
| horz | (0, 81521) | 100000 x 5279 |
| vert | (7143, 81521) | 85714 x 5279 |
| horz | (7214, 81920) | 85572 x 704 |
| horz | (7214, 82624) | 85572 x 376 |
| horz | (7214, 83000) | 85572 x 3495 |
| horz | (9286, 83047) | 14286 x 3401 |
| vert | (11143, 83059) | 10572 x 3377 |
| horz | (25358, 83047) | 14286 x 3401 |
| vert | (27215, 83059) | 10572 x 3377 |
| horz | (41430, 83047) | 33214 x 3401 |
| vert | (43287, 83059) | 29500 x 3377 |
| horz | (43287, 83693) | 29500 x 2555 |
| horz | (43287, 83693) | 13857 x 2555 |
| vert | (45144, 83705) | 10143 x 2531 |
| horz | (58930, 83693) | 13857 x 2555 |
| vert | (60787, 83705) | 10143 x 2531 |
| horz | (76429, 83047) | 14286 x 3401 |
| vert | (78286, 83059) | 10572 x 3377 |
| horz | (0, 86800) | 100000 x 5866 |
| vert | (7142, 86800) | 85716 x 5866 |
| vert | (0, 92960) | 100000 x 7039 |
| horz | (0, 92960) | 100000 x 1173 |
| vert | (3571, 92960) | 92858 x 1173 |
| horz | (3571, 92960) | 92858 x 586 |
| horz | (3571, 93546) | 92858 x 587 |
| horz | (0, 94133) | 100000 x 4693 |
| vert | (7143, 94133) | 85714 x 4693 |
| horz | (7143, 95307) | 85714 x 2345 |
| horz | (0, 98826) | 100000 x 1173 |
| vert | (3571, 98826) | 92858 x 1173 |
| horz | (3571, 98826) | 92858 x 586 |
| horz | (3571, 99412) | 92858 x 587 |

---
## 8. Dashboard Text Content

### Hubbl Universe Unveiled Season 1

**[bold=true, fontcolor=#2ee2a0, fontsize=22]**
> Universe Unveiled: Season 1: Through the Digital Lens

**[bold=true, fontcolor=#e6e6e6, fontsize=14]**
> Through the Digital Lens: An Analytical Voyage into Our Collective Screen Time

**[bold=true, fontcolor=#d4d4d4, fontsize=12]**
> Designed with Advertisers in Mind: Discovering the Ultimate Ad Placements

**[bold=true, fontcolor=#b4b4b4, fontsize=12]**
> Dive into the heart of our streaming culture, where data reveals the unfolding story of how our hubblers consume digital content.

**[bold=true, fontcolor=#b4b4b4, fontsize=12]**
> These visual narratives takes you on a journey through shifting patterns and emerging trends in our screen time, offering a lens into the collective rhythm of our digital lives.

**[fontalignment=2, fontcolor=#898989, fontsize=11]**
> Choose Your Timeline & Decode the Digital Narrative: Start date:

**[fontalignment=2, fontcolor=#898989, fontsize=11]**
> End date:

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=12]**
> An Analytical Voyage Guide:

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=12]**
> Dual

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=12]**
> Square Chart

**[bold=true, fontcolor=#000000, fontsize=10]**
> Dual Square Charts will guide Capture the Essence of Viewing Patterns

**[bold=true, fontcolor=#000000, fontsize=10]**
> These proportional squares enable an intuitive understanding of key metrics, illustrating the relative scale of viewing time and customer activity at a glance.

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=14]**
> HOW TO READ

**[bold=true, fontalignment=2, fontcolor=#000000, fontsize=14]**
> Hours Viewed

**[fontalignment=2, fontcolor=#000000, fontsize=10]**
> Size visually quantifies engagement

**[fontcolor=#000000, fontsize=10]**
> Larger squares =

**[fontcolor=#000000, fontsize=10]**
> More hours viewed.

**[fontcolor=#000000, fontsize=10]**
> Smaller squares = Fewer hours viewed, signaling lesser engagement.

**[bold=true, fontalignment=2, fontcolor=#000000, fontsize=14]**
> Active Customers:

**[fontalignment=2, fontcolor=#000000, fontsize=10]**
> Square size reflects customer counts

**[fontcolor=#000000, fontsize=10]**
> Bigger squares highlight greater activity.

**[fontcolor=#000000, fontsize=10]**
> Smaller squares indicate fewer active customers

**[fontalignment=2, fontcolor=#ffffff]**
> Choose Your Timeline & Decode the Digital Narrative

**[bold=true, fontalignment=2, fontcolor=#01013c, fontsize=12]**
> What Tales Does the Streaming App Saga Tell:

**[bold=true, fontalignment=2, fontcolor=#000000, fontsize=12]**
> Who Claims the Throne?

**[bold=true, fontcolor=#898989]**
> Select a filter & Unveil the story

**[bold=true, fontcolor=#898989, fontsize=11]**
> Which app

**[bold=true, fontcolor=#898989, fontsize=11]**
> truly rules

**[bold=true, fontcolor=#898989, fontsize=11]**
> our hearts and

**[bold=true, fontcolor=#898989, fontsize=11]**
> screens?

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Weekly Streaming Rhythms: Weekdays vs. Weekends – Where Does Viewer Engagement Peak?

**[fontcolor=#c0c0c0]**
> |_____________________________________________

**[bold=true, fontcolor=#b4b4b4]**
> Weekdays

**[fontcolor=#c0c0c0]**
> _____________________________________________|

**[fontalignment=1, fontcolor=#c0c0c0]**
> |________________

**[bold=true, fontalignment=1, fontcolor=#b4b4b4]**
> Weekends

**[fontalignment=1, fontcolor=#c0c0c0]**
> ________________|

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Decoding Prime Time: The Dayparting Puzzle

**[bold=true, fontcolor=#01013e, fontsize=10]**
> Dayparting Breakdown: 24 hours are categorized into periods like 'Breakfast', 'Daytime', and 'Prime Time', with distinct patterns for weekdays and weekends. Pay attention to unique segments like 'Weekend PM' and 'Last Night' for precise content scheduling.

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=10]**
> HOW TO READ

**[bold=true, fontalignment=2, fontcolor=#01013e]**
> Weekdays

**[bold=true, fontalignment=2, fontcolor=#01013e, fontsize=10]**
> Weekend

**[fontalignment=2, fontcolor=#000000, fontsize=8]**
> Click on 'Breakfast' to spotlight

**[fontalignment=1, fontcolor=#000000, fontsize=8]**
> Click on 'Prime Time' to spotlight 🠗

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> When to Advertise? Identifying the Optimal Hours from Monday to Friday

**[fontalignment=2, fontcolor=#898989, fontsize=7]**
> Tap 'Breakfast' 🠗

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Weekend Watch: When Are Your Ads Most Effective on Saturdays and Sundays?

**[fontalignment=2, fontcolor=#898989, fontname=arail, fontsize=7]**
> Tap 'Late Night' 🠗 to Target Night Owls

**[bold=true, fontalignment=2, fontcolor=#01013e, fontsize=14]**
> Capturing the Imagination of Your Audience

**[fontcolor=#000000, fontsize=10]**
> Choose Your Streaming App & Reveal the Narrative

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> What's the Secret to Captivating the YouTube Audience with Your Ads?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Hit Home with Kayo Sports Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> What Makes Ads Irresistible to BINGE Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> When Are Ads Most Effective on Lifestyle ?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> How to Grab the Flash News Audience's Attention with Your Ads?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Breakfast'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> What's the Key to Creating Ads That Spark Joy in the YouTube Kids Community?

**[fontalignment=1, fontcolor=#898989, fontsize=7]**
> Tap 'Daytime' 🠗

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> How Does the Magic of Disney+ Stack Up Against the Playful World of YouTube Kids?

**[fontalignment=2, fontcolor=#898989, fontsize=6]**
> Tap 'Breakfast' 🠗

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> What's the Formula for Winning Over the Netflix Crowd ?

**[fontalignment=2, fontcolor=#898989, fontsize=7]**
> Tap 'Breakfast' 🠗

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> What's the Strategy for Engaging the Apple TV Audience with Impactful Ads?

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Seizing Attention on Prime Video: How to Enchant Viewers Who Crave E-Commerce Efficiency and Quick Delivery?

**[fontalignment=1, fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Breakfast'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Have You Discovered Paramount+? Where Do Hidden Originals and Timeless Blockbusters Converge?

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Empower Your Analysis: Dive into Streaming App Usage and Unearth Hidden Gems

**[default]**
> Choose Filter & Hit Apply: Start Unveiling Insights

**[fontalignment=1]**
> 1. Choose Your App

**[fontalignment=1]**
> 2. Pick Your Day

**[fontalignment=1]**
> 3. Choose Your Daypart: Fine-Tuning Your Time Slot

**[fontalignment=1]**
> Daypart for Weekday

**[fontalignment=1]**
> Daypart for Weekend

**[fontalignment=1]**
> 4. Set Your Timeline

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Round-the-Clock Viewer Insights: Comparing TV Channel Activity Over 24 Hours?

**[bold=true, fontsize=8]**
> ← Select a Channel to Highlight

**[fontcolor=#c0c0c0, fontsize=8]**
> |_________

**[fontcolor=#c0c0c0, fontsize=8]**
> _______|________________PM________________|_______AM_______|

**[fontcolor=#c0c0c0, fontsize=8]**
> |_________

**[fontcolor=#c0c0c0, fontsize=8]**
> _______|___________________PM

**[fontcolor=#c0c0c0, fontsize=8]**
> ________

**[fontcolor=#c0c0c0, fontsize=8]**
> ___________|_______AM_______|

**[bold=true, fontalignment=2, fontcolor=#01013e, fontsize=14]**
> Unlock the Secrets of TV Audience Patterns

**[fontalignment=1, fontsize=10]**
> Choose Your TV channel

**[fontalignment=1, fontsize=10]**
> & Reveal the Narrative

**[fontalignment=1]**
> Tailor Your Channel Timeline

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Hit Home with Foxtel Sport Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with Fox News Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with Sky News Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with Foxtel One Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with Fox8 Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with ABC Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with 7PLUS Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with 9NOW Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with SBS Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with 10PLAY Channel Viewers??

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Which Ad Slots Resonate Most with Seven Network Channel Viewers?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Navigating the Depths of TV Channel Usage: Discover Hidden Viewing Treasures

**[default]**
> Choose Filter & Hit Apply: Start Unveiling Insights

**[fontalignment=1]**
> 1. Choose Your Channel

**[fontalignment=1]**
> 2. Pick Your Day

**[fontalignment=1]**
> 3. Choose Your Daypart: Fine-Tuning Your Time Slot

**[fontalignment=1]**
> Daypart for Weekday

**[fontalignment=1]**
> Daypart for Weekend

**[fontalignment=1]**
> 4. Set Your Timeline

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=20]**
> The End: Await the Unfolding in Season 2

**[bold=true, fontcolor=#01013e, fontsize=16]**
> Season 1's final credits roll, but the plot thickens. In the shadows of our data, mysteries linger, hinting at untold stories.

**[bold=true, fontcolor=#01013e, fontsize=16]**
> Brace yourselves—"Season 2" is on the horizon, promising twists, turns, and revelations.

**[bold=true, fontcolor=#01013e, fontsize=16]**
> The saga continues soon, exclusively on our Hubble universe.

**[bold=true, fontcolor=#01013e, fontsize=16]**
> Are you ready for the next binge-worthy installment?

**[bold=true, fontalignment=1, fontcolor=#2ee2a0, fontsize=18]**
> "The Hubble Chronicles Continue in Season 2" Coming Soon

---
## 9. Stories

*No stories found.*

---
## 10. Actions & Interactivity

### 01 SQUARE CHART FILTER
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:tsl-filter`
- **Source:** dashboard=Hubbl Universe Unveiled Season 1, worksheet= Streaming App Saga, type=sheet
- **Command Parameters:**
  - `exclude`: Weekend wins,TV channel End,Dayparting Weekday,021 SKYNEWS DAY,020 FOXTELNEWS END,04 YOUTUBEKIDS ENDS,01 YOUTUBE DAY,022 SKYNEWS END,03 YOUTUBEKIDS DA...
  - `special-fields`: all
  - `target`: Hubbl Universe Unveiled Season 1

---
## 11. Images & Assets

| # | Image Path | Position (x,y) | Size (w x h) |
|---|-----------|---------------|--------------|
| 1 | `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1173 |
| 2 | `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1173 |
| 3 | `Image/Hubbl_Diamond.png` | (7143, 1173) | 14285 x 704 |
| 4 | `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 4387) | 3571 x 1173 |
| 5 | `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 4387) | 3571 x 1173 |
| 6 | `Image/Andy.png` | (86142, 11766) | 3571 x 587 |
| 7 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 41928) | 3571 x 1173 |
| 8 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 41928) | 3571 x 1173 |
| 9 | `Image/Hamish PNG (1).png` | (68357, 53178) | 3571 x 704 |
| 10 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 64218) | 3571 x 1173 |
| 11 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 64218) | 3571 x 1173 |
| 12 | `Image/Andy.png` | (68357, 81920) | 3571 x 704 |
| 13 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 92960) | 3571 x 1173 |
| 14 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 92960) | 3571 x 1173 |
| 15 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 98826) | 3571 x 1173 |
| 16 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 98826) | 3571 x 1173 |


---
## 12. Extracted Files

| File | Size | Type |
|------|------|------|
| `Hubbl Universe Unveiled Season 01 Streaming & TV (PRODUCTION).twb` | 2.7 MB | .twb |
| `Image\Andy.png` | 6.6 KB | .png |
| `Image\Hamish PNG (1).png` | 6.4 KB | .png |
| `Image\Hubbl ICON LEFT BP NEW SMALL.png` | 1.5 KB | .png |
| `Image\Hubbl ICON LEFT BW NEW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl ICON LEFT TP NEW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl ICON LEFT TW NEW SMALL.png` | 1.5 KB | .png |
| `Image\Hubbl_Diamond.png` | 9.8 KB | .png |
| `Image\Hubbl_Diamond_Mint_RBW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_Mint_RTP SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_RBP SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_RTW SMALL.png` | 1.4 KB | .png |


---
## 13. Folder Context (Other Project Files)

| File | Size | Type |
|------|------|------|
| `Hubbl Universe Unveiled Season 01 (DEV).twbx` | 610.9 KB | .twbx |
| `Hubbl Universe Unveiled Season 01 Production (DEV).twbx` | 241.4 KB | .twbx |
| `Hubbl Universe Unveiled Season 01 Production 2 (DEV).twbx` | 254.1 KB | .twbx |
| `Hubbl Universe Unveiled Season 01 Streaming & TV (UAT).twbx` | 359.4 KB | .twbx |
| `Hubbl Universe Unveiled Season 01 Streaming & TV 01 (PRODUCTION).twbx` | 356.2 KB | .twbx |
| `Hubbl Universe Unveiled Season 01.twbx` | 776.8 KB | .twbx |


---
## 14. CSV/Data File Analysis

*No CSV/Excel files found in project folder.*

---
## 15. Recreation Checklist

To recreate this project from scratch:

1. **Set up data connections:** `redshift` -> `kayo-datalake-prod.cmnjllvlurbx.ap-southeast-2.redshift.amazonaws.com`
2. **Create Custom SQL** for datasource `fct_app_usage_summary` (see Section 2)
3. **Create 20 parameters** (see Section 4)
4. **Import 1 custom color palettes** (see Section 3)
5. **Create 175 calculated fields** (see Section 5)
6. **Build 56 worksheets** (see Section 6)
7. **Import 16 images/assets** (see Section 11)
8. **Assemble 1 dashboard(s)** following layout (see Section 7)
9. **Configure 1 actions** (see Section 10)
10. **Add dashboard text content** (see Section 8)
11. **Test parameter interactivity and zone visibility**


---
*Generated by Tableau Analyzer on 2026-03-31 16:12*
*Source: `Hubbl Universe Unveiled Season 01 Streaming & TV (PRODUCTION).twbx`*