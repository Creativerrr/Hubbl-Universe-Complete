# Tableau Deep Analysis: Hubbl Universe Season 01 - 02 Production Finall.twbx
## Complete Project Blueprint for AI Recreation

**Source File:** `C:\Users\batdorjb\Downloads\Hubbl_Universe_Complete\02_Season_02\Original_Tableau_Files\Hubbl Universe Season 01 - 02 Production Finall.twbx`
**Tableau Version:** 2023.3.1 (20233.23.1227.1336)
**Platform:** win
**Server:** `https://prod.mytableau.foxtel.com.au`
**Site:** Hubbl
**Path:** /t/Hubbl/workbooks/HubblUniverseUnveiled
**Analysis Date:** 2026-03-31 16:13
**Worksheets:** 96 | **Dashboards:** 2 | **Calculated Fields:** 182 | **Parameters:** 36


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
| Datasources | 101 |
| Parameters | 36 |
| Calculated Fields | 182 |
| Worksheets | 96 |
| Dashboards | 2 |
| Stories | 0 |
| Actions | 4 |
| Images | 31 |


---
## 2. Data Sources & SQL

### 2.1 Hubbl App Usage Summary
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
- **Action (Brand)** [[Action (Brand)]]: [function=crossjoin], [function=level-members]
- **Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)** [[Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Variance Header,Prior Period Value,Previous Day Header)** [[Action (Custom Date Header,Variance Header,Prior Period Value,Previous Day Header)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Device Type)** [[Action (Device Type)]]: [function=crossjoin], [function=level-members]
- **Action (State)** [[Action (State)]]: [function=crossjoin], [function=level-members]


### 2.2 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:** true | **Has Connection:** 

#### Tables
- `[sqlproxy]` (name: sqlproxy)

#### Columns (from metadata)
| Remote Name | Local Name | Type |
|-------------|------------|------|
| audio_cache | [audio_cache] | string |
| audio_model | [audio_model] | string |
| codec | [codec] | string |
| detector_vendor | [detector_vendor] | string |
| device_account | [device_account] | string |
| device_id | [device_id] | string |
| device_mac_address | [device_mac_address] | string |
| device_make | [device_make] | string |
| device_model | [device_model] | string |
| device_partner | [device_partner] | string |
| device_postal_code | [device_postal_code] | string |
| device_receiver_id | [device_receiver_id] | string |
| device_source_id | [device_source_id] | string |
| device_sw_version | [device_sw_version] | string |
| device_type | [device_type] | string |
| dsp_processing | [dsp_processing] | string |
| event_date | [event_date] | date |
| event_id | [event_id] | string |
| event_tstp | [event_tstp] | datetime |
| execute_agent | [execute_agent] | string |
| intent | [intent] | string |
| martian_id | [martian_id] | string |
| meta_physical_partition_date | [meta_physical_partition_date] | string |
| meta_process | [meta_process] | string |
| meta_timestamp | [meta_timestamp] | datetime |
| meta_uuid | [meta_uuid] | string |
| nlp_source | [nlp_source] | string |
| rmt_type | [rmt_type] | string |
| status | [status] | string |
| status_code | [status_code] | string |
| sub_device_type | [sub_device_type] | string |
| transcription | [transcription] | string |
| triggered_by | [triggered_by] | string |
| trx | [trx] | string |
| wuw_status | [wuw_status] | string |

#### Groups / Sets
- **Action (CHOSEN WORD?,Intent Grouped)** [[Action (CHOSEN WORD?,Intent Grouped)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Custom Date Header)** [[Action (Custom Date Header)]]: [function=crossjoin], [function=level-members]
- **Action (Custom Date Header,New user status)** [[Action (Custom Date Header,New user status)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)** [[Action (Custom Date Header,Prior Period Value,Previous Day Header,Variance Header)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Status)** [[Action (Custom Date Header,Status)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Custom Date Header,Variance Header,Prior Period Value)** [[Action (Custom Date Header,Variance Header,Prior Period Value)]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members]
- **Action (Device Type)** [[Action (Device Type)]]: [function=crossjoin], [function=level-members]
- **Action (Device Type,Custom Date Header)** [[Action (Device Type,Custom Date Header)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Event Date)** [[Action (Event Date)]]: [function=crossjoin], [function=level-members]
- **Action (False)** [[Action (False)]]: [function=crossjoin], [function=level-members]
- **Action (Intent Grouped)** [[Action (Intent Grouped)]]: [function=crossjoin], [function=level-members]
- **Action (Intent)** [[Action (Intent)]]: [function=crossjoin], [function=level-members]
- **Action (Intent,Custom Date Header)** [[Action (Intent,Custom Date Header)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Status)** [[Action (Status)]]: [function=crossjoin], [function=level-members]
- **Action (Status,Event Date)** [[Action (Status,Event Date)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Transcription)** [[Action (Transcription)]]: [function=crossjoin], [function=level-members]
- **Tooltip (Device Type)** [[Tooltip (Device Type)]]: [function=crossjoin], [function=level-members]
- **Tooltip (Device Type,Event Date)** [[Tooltip (Device Type,Event Date)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Tooltip (Event Date)** [[Tooltip (Event Date)]]: [function=crossjoin], [function=level-members]
- **Tooltip (Status)** [[Tooltip (Status)]]: [function=crossjoin], [function=level-members]
- **Tooltip (Status,Event Date)** [[Tooltip (Status,Event Date)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Tooltip (Transcription)** [[Tooltip (Transcription)]]: [function=crossjoin], [function=level-members]
- **Tooltip (Transcription,Event Date)** [[Tooltip (Transcription,Event Date)]]: [function=crossjoin], [function=level-members], [function=level-members]


### 2.3 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.4 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.5 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.6 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.7 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.8 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.9 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.10 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.11 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.12 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.13 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.14 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.15 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.16 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.17 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.18 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.19 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.20 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.21 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.22 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.23 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.24 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.25 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.26 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.27 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.28 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.29 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.30 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.31 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.32 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.33 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.34 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.35 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.36 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.37 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.38 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.39 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.40 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.41 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.42 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.43 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.44 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.45 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.46 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.47 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.48 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.49 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.50 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.51 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.52 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.53 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.54 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.55 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.56 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.57 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.58 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.59 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.60 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.61 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.62 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.63 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.64 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.65 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.66 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.67 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.68 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.69 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.70 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.71 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.72 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.73 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.74 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.75 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.76 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.77 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.78 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.79 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.80 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.81 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.82 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.83 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.84 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.85 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.86 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.87 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.88 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.89 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.90 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.91 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.92 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.93 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.94 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.95 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.96 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.97 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.98 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.99 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


### 2.100 Hubbl Voice Remote Event
- **Internal Name:** `sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8`
- **Inline:**  | **Has Connection:** 


### 2.101 Hubbl App Usage Summary
- **Internal Name:** `sqlproxy.14vhs930fm5eg319ldnyo16p6s1u`
- **Inline:**  | **Has Connection:** 


---
## 3. Color Palettes

### Hubbl Blue to Green 2
- **Type:** regular | **Custom:** true
- **Colors (18):**
```
  #28f7b1, #24e1a7, #21ca9c, #1db492, #1a9e88, #16877d, #137173, #0f5a68
  #0c445e, #082e54, #051749, #01013f, #444459, #666666, #e6e6e6, #b3b3b3
  #dcfaef, #d7d5f4
```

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
| 1 | **Device Type Parameter Voice Explorer** | `[Device Type Parameter (copy)_1005710125646110725]` | string | "All" | list | "All"; "puck" = Puck; "tv" = TV |
| 2 | **Device Type Parameter TV** | `[Device Type Parameter Season 01 (copy)_1170654463391674369]` | string | "puck" (Puck) | list | "All"; "puck" = Puck; "tv" = TV |
| 3 | **End Date for ADVERTISER** | `[End Date (copy)_1103100435010920449 1]` | date | #2024-04-09# | any | any |
| 4 | **End Date for Remote** | `[End Date (copy)_1103100435010920449]` | date | #2024-04-06# | range | min=#2024-03-12#, max=, step= |
| 5 | **End Date for TV** | `[End Date for ADVERTISER (copy)_1056657070967537667]` | date | #2024-04-09# | any | any |
| 6 | **End Date for TV ADV** | `[End Date for TV (copy)_1177691311264149527]` | date | #2024-04-09# | any | any |
| 7 | **Choose Granularity ** | `[Granularity Matrix (copy)_1103100435012947970]` | string | "Daily" | list | any |
| 8 | **Granularity Matrix 1** | `[Parameter 1 1 1]` | string | "Daily" | list | "Daily"; "Weekly"; "Monthly" |
| 9 | **Granularity Matrix 2** | `[Parameter 1 1 2]` | string | "Daily" | list | "Daily"; "Weekly"; "Monthly" |
| 10 | **Granularity Matrix** | `[Parameter 1 1]` | string | "Weekly" | list | "Daily"; "Weekly" |
| 11 | **p.STREAMING APP SWAP1** | `[Parameter 1 2]` | string | "STC BINGE" (BINGE) | list | "STC BINGE" = BINGE; "STC KAYO" = Kayo; "STC LIFESTYLE" = LifeStyle; "STC FLASH"... |
| 12 | **Start Date for Voice Explorer** | `[Parameter 10 1]` | date | #2024-03-11# | range | min=#2024-03-11#, max=, step= |
| 13 | **Start Date for Explorer** | `[Parameter 10 2]` | date | #2024-03-04# | any | any |
| 14 | **Start Date** | `[Parameter 10]` | date | #2024-03-11# | range | any |
| 15 | **End Date for Voice Explorer 1** | `[Parameter 11 1 1]` | date | #2024-03-13# | range | any |
| 16 | **End Date for Voice Explorer 2** | `[Parameter 11 1 2]` | date | #2024-03-13# | range | any |
| 17 | **End Date for Voice Explorer** | `[Parameter 11 1]` | date | #2024-05-31# | range | any |
| 18 | **End Date for Explorer** | `[Parameter 11 2]` | date | #2024-03-30# | any | any |
| 19 | **End Date** | `[Parameter 11]` | date | #2024-04-08# | any | any |
| 20 | **p.STREAMING APP SWAP** | `[Parameter 1]` | string | "STC PARAMOUNTPLUS" (Paramount... | list | any |
| 21 | **Search Word** | `[Parameter 2]` | string | "" | any | any |
| 22 | **Device Type Parameter ADV** | `[Parameter 3 1]` | string | "puck" (Puck) | list | "All"; "puck" = Puck; "tv" = TV |
| 23 | **Device Type Parameter** | `[Parameter 3]` | string | "All" | list | "All"; "puck" = Puck; "tv" = TV |
| 24 | **Select TV Channel** | `[Parameter 4 1]` | string | "foxtel sports" | list | "7plus"; "9now"; "10play"; "a&e"; "abc"; "al jazeera"; "animal planet"; "arena";... |
| 25 | **Channel Name Parameter** | `[Parameter 4]` | string | "FOX CHANNELS" | list | "AL JAZEERA"; "ANIMAL PLANET"; "ARABIC"; "BBC"; "BLOOMBERG"; "CARTOON & NICKELOD... |
| 26 | **CHOSEN WORD** | `[Parameter 5]` | string | "PLAY SKY NEWS" | any | any |
| 27 | **Granularity 4** | `[Parameter 9 1 1]` | string | "Monthly" (Monthly) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 28 | **Granularity 1** | `[Parameter 9 1]` | string | "Monthly" (Monthly) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 29 | **Granularity 2** | `[Parameter 9 2]` | string | "Daily" (Daily) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 30 | **Granularity 3** | `[Parameter 9 3]` | string | "Daily" (Daily) | list | "Daily" = Daily; "Weekly" = Weekly; "Monthly" = Monthly |
| 31 | **Date Granularity** | `[Parameter 9]` | string | "week" (Weekly) | list | "day" = Daily; "week" = Weekly; "month" = Monthly; "quarter" = Quarterly; "year"... |
| 32 | **Start Date for ADVERTISER** | `[Start Date (copy)_1103100435010695168 1]` | date | #2024-03-04# | any | any |
| 33 | **Start Date for Remote** | `[Start Date (copy)_1103100435010695168]` | date | #2024-03-11# | range | min=#2024-03-11#, max=, step= |
| 34 | **Start Date for TV** | `[Start Date for ADVERTISER (copy)_1056657070967611396]` | date | #2024-03-04# | any | any |
| 35 | **Start Date for TV ADV** | `[Start Date for TV (copy)_1177691311264059414]` | date | #2024-03-04# | any | any |
| 36 | **p.TV CHANNEL SWAP** | `[p.STREAMING APP SWAP (copy)_1177691311244623872]` | string | "STC FOXTELSPORT" (FOXTEL SPOR... | list | "STC FOXTELSPORT" = FOXTEL SPORT; "STC FOX NEWS" = FOX NEWS; "STC SKYNEWS" = SKY... |

### Parameter Details

**Device Type Parameter Voice Explorer** (`[Device Type Parameter (copy)_1005710125646110725]`)
  - `"All"`
  - `"puck"` -> **Puck**
  - `"tv"` -> **TV**

**Device Type Parameter TV** (`[Device Type Parameter Season 01 (copy)_1170654463391674369]`)
  - `"All"`
  - `"puck"` -> **Puck**
  - `"tv"` -> **TV**

**Granularity Matrix 1** (`[Parameter 1 1 1]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**Granularity Matrix 2** (`[Parameter 1 1 2]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**Granularity Matrix** (`[Parameter 1 1]`)
  - `"Daily"`
  - `"Weekly"`

**p.STREAMING APP SWAP1** (`[Parameter 1 2]`)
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

**Device Type Parameter ADV** (`[Parameter 3 1]`)
  - `"All"`
  - `"puck"` -> **Puck**
  - `"tv"` -> **TV**

**Device Type Parameter** (`[Parameter 3]`)
  - `"All"`
  - `"puck"` -> **Puck**
  - `"tv"` -> **TV**

**Select TV Channel** (`[Parameter 4 1]`)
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

**Channel Name Parameter** (`[Parameter 4]`)
  - `"AL JAZEERA"`
  - `"ANIMAL PLANET"`
  - `"ARABIC"`
  - `"BBC"`
  - `"BLOOMBERG"`
  - `"CARTOON & NICKELODEON"`
  - `"CHANNEL 1"`
  - `"CHANNEL 2"`
  - `"CHANNEL 7"`
  - `"CHANNEL 9"`
  - `"CHANNEL 10"`
  - `"CHANNEL 998"`
  - `"CHANNEL ABC"`
  - `"CHANNEL NBC "`
  - `"CHANNEL SBS"`
  - `"CNN"`
  - `"COMEDY CHANNEL"`
  - `"CRIME CHANNEL"`
  - `"DISCOVERY CHANNEL"`
  - `"ESPN "`
  - `"FOOD CHANNEL"`
  - `"FOX CHANNELS"`
  - `"FRANCE 24"`
  - `"HISTORY CHANNEL"`
  - `"LIFESTYLE"`
  - `"MSN "`
  - `"NEWSMAX CHANNEL"`
  - `"NHK"`
  - `"OTHER CHANNELS COMBINED"`
  - `"REAL LIFE CHANNEL"`
  - `"SKY CHANNEL"`
  - `"THE CHANNEL 6"`
  - `"THE CHANNEL 50"`
  - `"TLC"`
  - `"UNIVERSAL TV"`
  - `"WEATHER CHANNEL"`
  - `"WWE CHANNEL"`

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

**Total: 182 calculated fields**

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
- **Formula Length:** 359 chars
```tableau
if [Parameters].[Parameter 1 1 2] <> 'Daily' then 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -1)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -1))
ELSE 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -7)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -7)) 
END
```

#### Active Accounts One Day Comparison
- **Internal Name:** `[Active Accounts Comparison (copy)_67202197375389710]`
- **Type:** real (measure)
- **Formula Length:** 202 chars
```tableau
if [Parameters].[Parameter 1 1 2] = 'Daily' then 
(ZN([Calculation_2936135895323336705]) - LOOKUP(ZN([Calculation_2936135895323336705]), -1)) / ABS(LOOKUP(ZN([Calculation_2936135895323336705]), -1))
END
```

#### Average Duration One Day Comparison
- **Internal Name:** `[Active Accounts One Day Comparison (copy)_3072440155342606344]`
- **Type:** real (measure)
- **Formula Length:** 202 chars
```tableau
if [Parameters].[Parameter 1 1 2] = 'Daily' then 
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
- **Formula Length:** 1064 chars
```tableau
IF 
[Parameters].[Parameter 1 1 2] = 'Daily'
AND [event_start_date] >= [Parameters].[Parameter 10 2]
AND [event_start_date] <= [Parameters].[Parameter 11 2]
THEN
STR(LEFT(DATENAME('weekday',[event_start_date]),3))+' '+DATENAME('day',[event_start_date])+'-'+STR(LEFT(DATENAME('month',[event_start_date]),3)) 
ELSEIF 
[Parameters].[Parameter 1 1 2] = 'Weekly'
AND DATETRUNC('week',[event_start_date]) >= DATETRUNC('week',[Parameters].[Parameter 10 2])
AND DATETRUNC('week',[event_start_date]) <= DATETRUNC('week',DATEADD('week',-1,[Parameters].[Parameter 11 2]))
THEN 'wc '+RIGHT(LEFT(STR(DATETRUNC('week',[event_start_date])),10),2)+'-'+RIGHT(LEFT(STR(DATETRUNC('week',[event_start_date])),7),2)
ELSEIF
[Parameters].[Parameter 1 1 2] = 'Monthly'
AND DATETRUNC('month',[event_start_date]) >= DATETRUNC('month',[Parameters].[Parameter 10 2])
AND DATETRUNC('month',[event_start_date]) <= DATETRUNC('month',DATEADD('month',-1,[Parameters].[Parameter 11 2]))
THEN STR(LEFT(DATENAME('month',[event_start_date]),3))+'-'+(STR(DATEPART('year',[event_start_date])-2000)) 
END
```

#### DATE RANGE FOR ADVERTISER
- **Internal Name:** `[Calculation_74590871906861056]`
- **Type:** boolean (dimension)
- **Formula Length:** 155 chars
```tableau
[event_start_date] >= [Parameters].[Start Date (copy)_1103100435010695168 1] 
AND
[event_start_date]<= [Parameters].[End Date (copy)_1103100435010920449 1]
```

#### DATE RANGE FOR EXPLORER
- **Internal Name:** `[DATE RANGE FOR ADVERTISER (copy)_74590871924682755]`
- **Type:** boolean (dimension)
- **Formula Length:** 107 chars
```tableau
[event_start_date] >= [Parameters].[Parameter 10 2] 
AND
[event_start_date]<= [Parameters].[Parameter 11 2]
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

#### Device Type Filter for Advert
- **Internal Name:** `[Calculation_1170654463391141888]`
- **Type:** boolean (dimension)
- **Formula Length:** 103 chars
```tableau
IF [Parameters].[Parameter 3 1] = 'All' THEN TRUE
ELSE [Parameters].[Parameter 3 1] = [device_type]
END
```

#### Device Type Filter for TV
- **Internal Name:** `[Device Type Filter for Advert (copy)_1170654463391883266]`
- **Type:** boolean (dimension)
- **Formula Length:** 193 chars
```tableau
IF [Parameters].[Device Type Parameter Season 01 (copy)_1170654463391674369] = 'All' THEN TRUE
ELSE [Parameters].[Device Type Parameter Season 01 (copy)_1170654463391674369] = [device_type]
END
```

#### Device Type Parameter ADV
- **Internal Name:** `[Parameter 3 1]`
- **Type:** string (measure)
- **Formula Length:** 6 chars
```tableau
"puck"
```

#### Device Type Parameter TV
- **Internal Name:** `[Device Type Parameter Season 01 (copy)_1170654463391674369]`
- **Type:** string (measure)
- **Formula Length:** 6 chars
```tableau
"puck"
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
- **Internal Name:** `[End Date (copy)_1103100435010920449 1]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-04-09#
```

#### End Date for Explorer
- **Internal Name:** `[Parameter 11 2]`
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

#### Granularity Matrix 2
- **Internal Name:** `[Parameter 1 1 2]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Daily"
```

#### Highlight Channel Name
- **Internal Name:** `[Calculation_1177691311300370458]`
- **Type:** boolean (dimension)
- **Formula Length:** 80 chars
```tableau
[Streaming App Brands (copy)_1056657070952464386] = [Parameters].[Parameter 4 1]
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

#### p.STREAMING APP SWAP1
- **Internal Name:** `[Parameter 1 2]`
- **Type:** string (measure)
- **Formula Length:** 11 chars
```tableau
"STC BINGE"
```

#### p.TV CHANNEL SWAP
- **Internal Name:** `[p.STREAMING APP SWAP (copy)_1177691311244623872]`
- **Type:** string (measure)
- **Formula Length:** 17 chars
```tableau
"STC FOXTELSPORT"
```

#### Previous Day Header
- **Internal Name:** `[Variance Day Header (copy)_3072440155329392645]`
- **Type:** string (dimension)
- **Formula Length:** 69 chars
```tableau
IF [Parameters].[Parameter 1 1 2]='Daily' 
THEN '(Previous Day):'
END
```

#### Prior Period Value
- **Internal Name:** `[Calculation_67202197386854423]`
- **Type:** string (dimension)
- **Formula Length:** 216 chars
```tableau
IF [Parameters].[Parameter 1 1 2] = 'Daily'
THEN
'Same Day Last Week'
ELSEIF  [Parameters].[Parameter 1 1 2] = 'Weekly'
THEN
'Previous Week'
ELSEIF [Parameters].[Parameter 1 1 2] = 'Monthly'
THEN
'Previous Month'
END
```

#### Select TV Channel
- **Internal Name:** `[Parameter 4 1]`
- **Type:** string (measure)
- **Formula Length:** 15 chars
```tableau
"foxtel sports"
```

#### Start Date for ADVERTISER
- **Internal Name:** `[Start Date (copy)_1103100435010695168 1]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### Start Date for Explorer
- **Internal Name:** `[Parameter 10 2]`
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
- **Formula Length:** 86 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC APPLETV"
```

#### STC BINGE VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531066769416]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC BINGE"
```

#### STC DISNEYPLUS VISIBILITY
- **Internal Name:** `[Calculation_1583578222017269766]`
- **Type:** boolean (dimension)
- **Formula Length:** 89 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC DISNEYPLUS"
```

#### STC FLASH VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531067940876]`
- **Type:** boolean (dimension)
- **Formula Length:** 84 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC FLASH"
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
- **Formula Length:** 83 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC KAYO"
```

#### STC LIFESTYLE VISIBILITY
- **Internal Name:** `[STC KAYO VISIBILITY (copy)_1535164531067318282]`
- **Type:** boolean (dimension)
- **Formula Length:** 88 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC LIFESTYLE"
```

#### STC NETFLIX VISIBILITY
- **Internal Name:** `[Calculation_1583578222016532482]`
- **Type:** boolean (dimension)
- **Formula Length:** 86 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC NETFLIX"
```

#### STC PARAMOUNTPLUS VISIBILITY
- **Internal Name:** `[Calculation_1583578222018736143]`
- **Type:** boolean (dimension)
- **Formula Length:** 92 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC PARAMOUNTPLUS"
```

#### STC PRIMEVIDEO VISIBILITY
- **Internal Name:** `[Calculation_1583578222017843209]`
- **Type:** boolean (dimension)
- **Formula Length:** 89 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC PRIMEVIDEO"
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
- **Formula Length:** 86 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC YOUTUBE"
```

#### STC YOUTUBEKIDS VISIBILITY
- **Internal Name:** `[Calculation_1583578222018207757]`
- **Type:** boolean (dimension)
- **Formula Length:** 90 chars
```tableau
//STREAMING APP SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 1 2] = "STC YOUTUBEKIDS"
```

#### Streaming App Brands
- **Internal Name:** `[Calculation_1056657070933176320]`
- **Type:** string (dimension)
- **Formula Length:** 438 chars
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
    WHEN "stan" THEN "stan"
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
- **Formula Length:** 62 chars
```tableau
IF [Parameters].[Parameter 1 1 2]='Daily' 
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

### Datasource: Hubbl Voice Remote Event

#### Channel Name Parameter
- **Internal Name:** `[Parameter 4]`
- **Type:** string (measure)
- **Formula Length:** 14 chars
```tableau
"FOX CHANNELS"
```

#### CHOSEN WORD
- **Internal Name:** `[Parameter 5]`
- **Type:** string (measure)
- **Formula Length:** 15 chars
```tableau
"PLAY SKY NEWS"
```

#### CHOSEN WORD?
- **Internal Name:** `[Calculation_901564355910742023]`
- **Type:** boolean (dimension)
- **Formula Length:** 90 chars
```tableau
// Is this the word specified in the parameter?
[transcription]=[Parameters].[Parameter 5]
```

#### Contains 0 Keypad Flag
- **Internal Name:** `[Contains 1 Keypad Flag (copy)_1278459347959726089]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "0") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 1 Keypad Flag
- **Internal Name:** `[Calculation_29273401051828280]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "1") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 2 Keypad Flag
- **Internal Name:** `[Contains 1 Keypad Flag (copy)_1278459347958788097]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "2") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 3 Keypad Flag
- **Internal Name:** `[Contains 2 Keypad Flag (copy)_1278459347958898690]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "3") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 4 Keypad Flag
- **Internal Name:** `[Contains 3 Keypad Flag (copy)_1278459347959021571]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "4") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 5 Keypad Flag
- **Internal Name:** `[Contains 4 Keypad Flag (copy)_1278459347959222276]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "5") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 6 Keypad Flag
- **Internal Name:** `[Contains 5 Keypad Flag (copy)_1278459347959296005]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "6") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 7 Keypad Flag
- **Internal Name:** `[Contains 6 Keypad Flag (copy)_1278459347959373830]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "7") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 8 Keypad Flag
- **Internal Name:** `[Contains 7 Keypad Flag (copy)_1278459347959468039]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "8") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains 9 Keypad Flag
- **Internal Name:** `[Contains 8 Keypad Flag (copy)_1278459347959590920]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NUMBER") AND 
   CONTAINS([transcription], "9") THEN
   [transcription]
ELSE
   NULL
END
```

#### Contains Back Button Flag
- **Internal Name:** `[Contains Rewind Button Flag (copy)_1278459347975610391]`
- **Type:** string (dimension)
- **Formula Length:** 76 chars
```tableau
IF CONTAINS([intent], "CMD_BACK") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains BINGE Flag
- **Internal Name:** `[Calculation_1195142756955430912]`
- **Type:** string (dimension)
- **Formula Length:** 76 chars
```tableau
IF CONTAINS([transcription], "BINGE") THEN [transcription]
ELSE
    NULL
END
```

#### Contains Channels Name Flag
- **Internal Name:** `[Contains Channels Flag (copy)_901564355992375313]`
- **Type:** string (dimension)
- **Formula Length:** 80 chars
```tableau
IF CONTAINS([intent], "CHANNEL_NAME") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Down Button Flag
- **Internal Name:** `[Contains Rewind Button Flag (copy)_29273401026347046]`
- **Type:** string (dimension)
- **Formula Length:** 84 chars
```tableau
IF CONTAINS([intent], "CMD_CHANNEL_DOWN") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Forward Button Flag
- **Internal Name:** `[Contains Power Button Flag (copy)_29273401020358690]`
- **Type:** string (dimension)
- **Formula Length:** 207 chars
```tableau
IF CONTAINS([intent], "CMD_SKIP_FORWARD") OR 
   CONTAINS([intent], "CMD_NEXT") OR 
   CONTAINS([intent], "CMD_JUMP") OR 
   CONTAINS([intent], "CMD_FAST_FORWARD")  THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Home Flag
- **Internal Name:** `[Contains Quick Settings Flag (copy)_29273401030361132]`
- **Type:** string (dimension)
- **Formula Length:** 82 chars
```tableau
IF CONTAINS([intent], "CMD_NAVIGATION") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains KAYO Flag
- **Internal Name:** `[Calculation_29273400978436098]`
- **Type:** string (dimension)
- **Formula Length:** 119 chars
```tableau
IF CONTAINS([transcription], "CAYO") OR
   CONTAINS([transcription], "KAYO") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains MUTE & UNMUTE Flag
- **Internal Name:** `[Contains KAYO Flag (copy)_29273401002098719]`
- **Type:** string (dimension)
- **Formula Length:** 415 chars
```tableau
IF CONTAINS([transcription], "MUTE") OR 
   CONTAINS([transcription], "UNMUTE") OR 
   CONTAINS([transcription], "VOLUME OFF") OR 
   CONTAINS([transcription], "VOLUME TO ZERO") OR
   CONTAINS([transcription], "VOLUME AT 0") OR 
   CONTAINS([transcription], "TURN THE SOUND ON") OR
   CONTAINS([transcription], "TURN SOUND ON") OR
   CONTAINS([transcription], "VOLUME ON") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains NETFLIX Flag
- **Internal Name:** `[Contains BINGE Flag (copy)_29273400981463047]`
- **Type:** string (dimension)
- **Formula Length:** 82 chars
```tableau
IF CONTAINS([transcription], "NETFLIX") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Play & Pause Flag
- **Internal Name:** `[Contains Power Button Flag (copy)_29273400997216285]`
- **Type:** string (dimension)
- **Formula Length:** 114 chars
```tableau
IF CONTAINS([intent], "CMD_PAUSE") OR
   CONTAINS([intent], "CMD_PLAY") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Power Button Flag
- **Internal Name:** `[Calculation_29273400989212694]`
- **Type:** string (dimension)
- **Formula Length:** 166 chars
```tableau
IF CONTAINS([intent], "CMD_POWER_ON") OR
    CONTAINS([transcription], "STANDBY") OR
   CONTAINS([intent], "CMD_POWER_OFF") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Quick Settings Flag
- **Internal Name:** `[Contains Down Button Flag (copy)_29273401027485738]`
- **Type:** string (dimension)
- **Formula Length:** 86 chars
```tableau
IF CONTAINS([intent], "CMD_NAVIGATION_QMS") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Rewind Button Flag
- **Internal Name:** `[Contains Forward Button Flag (copy)_29273401022623780]`
- **Type:** string (dimension)
- **Formula Length:** 159 chars
```tableau
IF CONTAINS([intent], "CMD_SKIP_BACK") OR 
   CONTAINS([intent], "CMD_REWIND") OR 
   CONTAINS([intent], "CMD_BACK") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Search Word Flag
- **Internal Name:** `[Contains KAYO Flag (copy)_29273400978935812]`
- **Type:** boolean (dimension)
- **Formula Length:** 88 chars
```tableau
IF CONTAINS([transcription], UPPER([Parameters].[Parameter 2])) THEN TRUE
ELSE FALSE
END
```

#### Contains Select Button Flag
- **Internal Name:** `[Contains Home Flag (copy)_1278459347974918166]`
- **Type:** string (dimension)
- **Formula Length:** 81 chars
```tableau
IF CONTAINS([transcription], "SELECT") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Settings Flag 
- **Internal Name:** `[Contains Tv Guide Flag (copy)_1195142756967178242]`
- **Type:** string (dimension)
- **Formula Length:** 127 chars
```tableau
IF CONTAINS([transcription], "SETTINGS") OR
   CONTAINS([transcription], "SETTING") THEN  
   [transcription]
ELSE
    NULL
END
```

#### Contains Tv Guide Flag
- **Internal Name:** `[Contains Watchlist Flag (copy)_1195142756962713601]`
- **Type:** string (dimension)
- **Formula Length:** 218 chars
```tableau
IF CONTAINS([transcription], "TVGUIDE") OR
   CONTAINS([transcription], "TV GUIDE") OR
   CONTAINS([transcription], "CHANNEL GUIDE") OR  
   CONTAINS([transcription], "GUIDE") THEN 
   [transcription]
ELSE
    NULL
END
```

#### Contains Up Button Flag
- **Internal Name:** `[Contains Down Button Flag (copy)_29273401037705261]`
- **Type:** string (dimension)
- **Formula Length:** 82 chars
```tableau
IF CONTAINS([intent], "CMD_CHANNEL_UP") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Volume Down Flag
- **Internal Name:** `[Calculation_29273401045340212]`
- **Type:** string (dimension)
- **Formula Length:** 121 chars
```tableau
IF NOT [Calculation_29273401045082163] AND 
   CONTAINS([intent], "TV_VOLUME") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Volume Up Flag
- **Internal Name:** `[Contains MUTE & UNMUTE Flag  (copy)_29273401040031790]`
- **Type:** string (dimension)
- **Formula Length:** 427 chars
```tableau
IF CONTAINS([transcription], "VOLUME UP") OR 
   CONTAINS([transcription], "INCREASE VOLUME") OR 
   CONTAINS([transcription], "INCREASE THE VOLUME") OR 
   CONTAINS([transcription], "UP THE VOLUME") OR
   CONTAINS([transcription], "TURN IT UP") OR 
   CONTAINS([transcription], "SOUND UP") OR
   CONTAINS([transcription], "TURN SOUND ON") OR
   CONTAINS([transcription], "VOLUME ON") THEN
    [transcription]
ELSE
    NULL
END
```

#### Contains Watchlist Flag
- **Internal Name:** `[Contains MUTE & UNMUTE Flag (copy)_29273401048412214]`
- **Type:** string (dimension)
- **Formula Length:** 176 chars
```tableau
IF CONTAINS([transcription], "WATCHLIST") OR 
   CONTAINS([transcription], "WATCH LIST") OR 
   CONTAINS([transcription], "PLAYLIST") THEN 
   [transcription]
ELSE
    NULL
END
```

#### Count of 0 Keypad
- **Internal Name:** `[Count of 1 Keypad (copy)_1278459347959984138]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 1 Keypad Flag (copy)_1278459347959726089]) THEN 1 ELSE 0 END)
```

#### Count of 1 Keypad
- **Internal Name:** `[Count of BINGE (copy)_1278459347958628352]`
- **Type:** integer (measure)
- **Formula Length:** 69 chars
```tableau
SUM(IF NOT ISNULL([Calculation_29273401051828280]) THEN 1 ELSE 0 END)
```

#### Count of 2 Keypad
- **Internal Name:** `[Count of 0 Keypad (copy)_1278459347960074251]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 1 Keypad Flag (copy)_1278459347958788097]) THEN 1 ELSE 0 END)
```

#### Count of 3 Keypad
- **Internal Name:** `[Count of 2 Keypad (copy)_1278459347960160268]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 2 Keypad Flag (copy)_1278459347958898690]) THEN 1 ELSE 0 END)
```

#### Count of 4 Keypad
- **Internal Name:** `[Count of 3 Keypad (copy)_1278459347960274957]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 3 Keypad Flag (copy)_1278459347959021571]) THEN 1 ELSE 0 END)
```

#### Count of 5 Keypad
- **Internal Name:** `[Count of 4 Keypad (copy)_1278459347960348686]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 4 Keypad Flag (copy)_1278459347959222276]) THEN 1 ELSE 0 END)
```

#### Count of 6 Keypad
- **Internal Name:** `[Count of 5 Keypad (copy)_1278459347960533007]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 5 Keypad Flag (copy)_1278459347959296005]) THEN 1 ELSE 0 END)
```

#### Count of 7 Keypad
- **Internal Name:** `[Count of 6 Keypad (copy)_1278459347960807440]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 6 Keypad Flag (copy)_1278459347959373830]) THEN 1 ELSE 0 END)
```

#### Count of 8 Keypad
- **Internal Name:** `[Count of 7 Keypad  (copy)_1278459347960893457]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 7 Keypad Flag (copy)_1278459347959468039]) THEN 1 ELSE 0 END)
```

#### Count of 9 Keypad
- **Internal Name:** `[Count of 8 Keypad (copy)_1278459347960975378]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains 8 Keypad Flag (copy)_1278459347959590920]) THEN 1 ELSE 0 END)
```

#### Count of Back Button
- **Internal Name:** `[Count of Rewind Button (copy)_1278459347975839768]`
- **Type:** integer (measure)
- **Formula Length:** 94 chars
```tableau
SUM(IF NOT ISNULL([Contains Rewind Button Flag (copy)_1278459347975610391]) THEN 1 ELSE 0 END)
```

#### Count of BINGE
- **Internal Name:** `[Count of KAYO (copy)_29273400979165190]`
- **Type:** integer (measure)
- **Formula Length:** 71 chars
```tableau
SUM(IF NOT ISNULL([Calculation_1195142756955430912]) THEN 1 ELSE 0 END)
```

#### Count of Channel Name
- **Internal Name:** `[Count of Channels (copy)_901564355992272912]`
- **Type:** integer (measure)
- **Formula Length:** 88 chars
```tableau
SUM(IF NOT ISNULL([Contains Channels Flag (copy)_901564355992375313]) THEN 1 ELSE 0 END)
```

#### Count of Channel Name (Group)
- **Internal Name:** `[Count of Channel Name (copy)_901564356025065491]`
- **Type:** integer (measure)
- **Formula Length:** 75 chars
```tableau
SUM(IF NOT ISNULL([Contains Channels Name Flag (group)]) THEN 1 ELSE 0 END)
```

#### Count of Down Button
- **Internal Name:** `[Count of Up Button (copy)_29273401026965544]`
- **Type:** integer (measure)
- **Formula Length:** 92 chars
```tableau
SUM(IF NOT ISNULL([Contains Rewind Button Flag (copy)_29273401026347046]) THEN 1 ELSE 0 END)
```

#### Count of Forward Button
- **Internal Name:** `[Count of Power Button (copy)_29273401021202467]`
- **Type:** integer (measure)
- **Formula Length:** 91 chars
```tableau
SUM(IF NOT ISNULL([Contains Power Button Flag (copy)_29273401020358690]) THEN 1 ELSE 0 END)
```

#### Count of Home Button
- **Internal Name:** `[Count of 1 Keypad (copy)_1278459348006817821]`
- **Type:** integer (measure)
- **Formula Length:** 93 chars
```tableau
SUM(IF NOT ISNULL([Contains Quick Settings Flag (copy)_29273401030361132]) THEN 1 ELSE 0 END)
```

#### Count of Intent Grouped
- **Internal Name:** `[Count of Intent (copy)_901564355908476934]`
- **Type:** integer (measure)
- **Formula Length:** 23 chars
```tableau
COUNT([Intent (group)])
```

#### Count of KAYO
- **Internal Name:** `[Calculation_29273400978583555]`
- **Type:** integer (measure)
- **Formula Length:** 69 chars
```tableau
SUM(IF NOT ISNULL([Calculation_29273400978436098]) THEN 1 ELSE 0 END)
```

#### Count of MUTE & UNMUTE
- **Internal Name:** `[Count of KAYO (copy)_29273401003241504]`
- **Type:** integer (measure)
- **Formula Length:** 83 chars
```tableau
SUM(IF NOT ISNULL([Contains KAYO Flag (copy)_29273401002098719]) THEN 1 ELSE 0 END)
```

#### Count of NETFLIX
- **Internal Name:** `[Count of BINGE (copy)_29273400981692424]`
- **Type:** integer (measure)
- **Formula Length:** 84 chars
```tableau
SUM(IF NOT ISNULL([Contains BINGE Flag (copy)_29273400981463047]) THEN 1 ELSE 0 END)
```

#### Count of PLAY & PAUSE
- **Internal Name:** `[Count of Power Button (copy)_29273400997482526]`
- **Type:** integer (measure)
- **Formula Length:** 91 chars
```tableau
SUM(IF NOT ISNULL([Contains Power Button Flag (copy)_29273400997216285]) THEN 1 ELSE 0 END)
```

#### Count of Power Button
- **Internal Name:** `[Count of KAYO (copy)_29273400996081690]`
- **Type:** integer (measure)
- **Formula Length:** 69 chars
```tableau
SUM(IF NOT ISNULL([Calculation_29273400989212694]) THEN 1 ELSE 0 END)
```

#### Count of Quick Settings
- **Internal Name:** `[Count of Up Button (copy)_29273401027969067]`
- **Type:** integer (measure)
- **Formula Length:** 90 chars
```tableau
SUM(IF NOT ISNULL([Contains Down Button Flag (copy)_29273401027485738]) THEN 1 ELSE 0 END)
```

#### Count of Rewind Button
- **Internal Name:** `[Count of Forward Button (copy)_29273401022914597]`
- **Type:** integer (measure)
- **Formula Length:** 93 chars
```tableau
SUM(IF NOT ISNULL([Contains Forward Button Flag (copy)_29273401022623780]) THEN 1 ELSE 0 END)
```

#### Count of Search Word
- **Internal Name:** `[Count of 0 Keypad (copy)_901564355921911818]`
- **Type:** integer (measure)
- **Formula Length:** 87 chars
```tableau
COUNTD(IF [Contains KAYO Flag (copy)_29273400978935812] THEN [device_id] ELSE NULL END)
```

#### Count of Select Button
- **Internal Name:** `[Count of 0 Keypad (copy)_1278459347976880154]`
- **Type:** integer (measure)
- **Formula Length:** 85 chars
```tableau
SUM(IF NOT ISNULL([Contains Home Flag (copy)_1278459347974918166]) THEN 1 ELSE 0 END)
```

#### Count of Settings
- **Internal Name:** `[Count of Quick Settings (copy)_1195142756967387139]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
SUM(IF NOT ISNULL([Contains Tv Guide Flag (copy)_1195142756967178242]) THEN 1 ELSE 0 END)
```

#### Count of Transcription
- **Internal Name:** `[Calculation_901564355903336452]`
- **Type:** integer (measure)
- **Formula Length:** 22 chars
```tableau
COUNT([transcription])
```

#### Count of TV guide
- **Internal Name:** `[Count of Quick Settings (copy)_1195142756967862276]`
- **Type:** integer (measure)
- **Formula Length:** 90 chars
```tableau
SUM(IF NOT ISNULL([Contains Watchlist Flag (copy)_1195142756962713601]) THEN 1 ELSE 0 END)
```

#### Count of Up Button
- **Internal Name:** `[Count of Rewind Button (copy)_29273401026895911]`
- **Type:** integer (measure)
- **Formula Length:** 90 chars
```tableau
SUM(IF NOT ISNULL([Contains Down Button Flag (copy)_29273401037705261]) THEN 1 ELSE 0 END)
```

#### Count of Volume Down Button
- **Internal Name:** `[Count of Volume Up Button  (copy)_29273401045975093]`
- **Type:** integer (measure)
- **Formula Length:** 69 chars
```tableau
SUM(IF NOT ISNULL([Calculation_29273401045340212]) THEN 1 ELSE 0 END)
```

#### Count of Volume Up Button
- **Internal Name:** `[Count of Down Button (copy)_29273401040797743]`
- **Type:** integer (measure)
- **Formula Length:** 93 chars
```tableau
SUM(IF NOT ISNULL([Contains MUTE & UNMUTE Flag  (copy)_29273401040031790]) THEN 1 ELSE 0 END)
```

#### Count of Watchlist Button
- **Internal Name:** `[Count of Up Button (copy)_29273401049468983]`
- **Type:** integer (measure)
- **Formula Length:** 92 chars
```tableau
SUM(IF NOT ISNULL([Contains MUTE & UNMUTE Flag (copy)_29273401048412214]) THEN 1 ELSE 0 END)
```

#### Data Range Remote
- **Internal Name:** `[Data Range Voice Explorer (copy)_1005710125655384071]`
- **Type:** boolean (dimension)
- **Formula Length:** 138 chars
```tableau
[event_date] >= [Parameters].[Start Date (copy)_1103100435010695168] AND [event_date] <=[Parameters].[End Date (copy)_1103100435010920449]
```

#### Data Range Voice Explorer
- **Internal Name:** `[Calculation_1005710125644128260]`
- **Type:** boolean (dimension)
- **Formula Length:** 94 chars
```tableau
[event_date] >= [Parameters].[Parameter 10 1] AND [event_date] <=[Parameters].[Parameter 11 1]
```

#### Date Joined
- **Internal Name:** `[Calculation_1329406368004452352]`
- **Type:** date (dimension)
- **Formula Length:** 40 chars
```tableau
{ FIXED [martian_id]: MIN([event_date])}
```

#### Device Type Filter
- **Internal Name:** `[Calculation_118852863018356742]`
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

#### Device Type Filter Explorer
- **Internal Name:** `[Device Type Filter (copy)_1005710125646356486]`
- **Type:** boolean (dimension)
- **Formula Length:** 197 chars
```tableau
IF [device_type] = [Parameters].[Device Type Parameter (copy)_1005710125646110725] 
THEN TRUE
ELSEIF [Parameters].[Device Type Parameter (copy)_1005710125646110725] = 'All'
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

#### Device Type Parameter Voice Explorer
- **Internal Name:** `[Device Type Parameter (copy)_1005710125646110725]`
- **Type:** string (measure)
- **Formula Length:** 5 chars
```tableau
"All"
```

#### End Date for Remote
- **Internal Name:** `[End Date (copy)_1103100435010920449]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-04-06#
```

#### End Date for Voice Explorer
- **Internal Name:** `[Parameter 11 1]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-05-31#
```

#### Exclude Volume Transcription Flag
- **Internal Name:** `[Calculation_29273401045082163]`
- **Type:** boolean (dimension)
- **Formula Length:** 168 chars
```tableau
IF NOT ISNULL([Contains KAYO Flag (copy)_29273401002098719]) OR 
   NOT ISNULL([Contains MUTE & UNMUTE Flag  (copy)_29273401040031790]) THEN
    TRUE
ELSE
    FALSE
END
```

#### False
- **Internal Name:** `[Calculation_731834974357807105]`
- **Type:** boolean (dimension)
- **Formula Length:** 5 chars
```tableau
FALSE
```

#### Highlight Channel Name
- **Internal Name:** `[Calculation_901564356021829650]`
- **Type:** boolean (dimension)
- **Formula Length:** 66 chars
```tableau
[Contains Channels Name Flag (group)] = [Parameters].[Parameter 4]
```

#### Index
- **Internal Name:** `[Calculation_1278459348063412257]`
- **Type:** integer (measure)
- **Formula Length:** 7 chars
```tableau
INDEX()
```

#### Keypads Filter 
- **Internal Name:** `[Scene Control filter (copy)_1653384018436382722]`
- **Type:** boolean (measure)
- **Formula Length:** 82 chars
```tableau
[Calculation_1278459348063412257] >= 1 AND [Calculation_1278459348063412257] <= 10
```

#### MAX(1)
- **Internal Name:** `[Calculation_793759439440347139]`
- **Type:** integer (measure)
- **Formula Length:** 6 chars
```tableau
MAX(1)
```

#### Measure 0 Keypad
- **Internal Name:** `[Measure 0 Keypad (copy)_1516024228652109835]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 1 THEN WINDOW_SUM([Count of 1 Keypad (copy)_1278459347959984138]) ELSE NULL END
```

#### Measure 1 Keypad
- **Internal Name:** `[Measure 1 Keypad (copy)_1516024228644495362]`
- **Type:** integer (measure)
- **Formula Length:** 115 chars
```tableau
IF [Calculation_1278459348063412257] = 2 THEN WINDOW_SUM([Count of BINGE (copy)_1278459347958628352]) ELSE NULL END
```

#### Measure 2 Keypad
- **Internal Name:** `[Measure 2 Keypad (copy)_1516024228649902086]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 3 THEN WINDOW_SUM([Count of 0 Keypad (copy)_1278459347960074251]) ELSE NULL END
```

#### Measure 3 Keypad
- **Internal Name:** `[Measure 3 Keypad  (copy)_1516024228650717191]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 4 THEN WINDOW_SUM([Count of 2 Keypad (copy)_1278459347960160268]) ELSE NULL END
```

#### Measure 4 Keypad
- **Internal Name:** `[Measure 4 Keypad  (copy)_1516024228654030861]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 5 THEN WINDOW_SUM([Count of 3 Keypad (copy)_1278459347960274957]) ELSE NULL END
```

#### Measure 5 Keypad
- **Internal Name:** `[Measure 4 Keypad  (copy)_1146166109073666062]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 6 THEN WINDOW_SUM([Count of 4 Keypad (copy)_1278459347960348686]) ELSE NULL END
```

#### Measure 6 Keypad
- **Internal Name:** `[Measure 5 Keypad (copy)_1146166109073764367]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 7 THEN WINDOW_SUM([Count of 5 Keypad (copy)_1278459347960533007]) ELSE NULL END
```

#### Measure 7 Keypad
- **Internal Name:** `[Measure 6 Keypad (copy)_1146166109073874960]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 8 THEN WINDOW_SUM([Count of 6 Keypad (copy)_1278459347960807440]) ELSE NULL END
```

#### Measure 8 Keypad
- **Internal Name:** `[Measure 7 Keypad (copy)_1146166109073993745]`
- **Type:** integer (measure)
- **Formula Length:** 119 chars
```tableau
IF [Calculation_1278459348063412257] = 9 THEN WINDOW_SUM([Count of 7 Keypad  (copy)_1278459347960893457]) ELSE NULL END
```

#### Measure 9 Keypad
- **Internal Name:** `[Measure 8 Keypad (copy)_1146166109074128914]`
- **Type:** integer (measure)
- **Formula Length:** 119 chars
```tableau
IF [Calculation_1278459348063412257] = 10 THEN WINDOW_SUM([Count of 8 Keypad (copy)_1278459347960975378]) ELSE NULL END
```

#### Measure Back Button 
- **Internal Name:** `[Measure Home Button (copy)_1146166109084229655]`
- **Type:** integer (measure)
- **Formula Length:** 124 chars
```tableau
IF [Calculation_1278459348063412257] = 15 THEN WINDOW_SUM([Count of Rewind Button (copy)_1278459347975839768]) ELSE NULL END
```

#### Measure Binge Button
- **Internal Name:** `[Measure Kayo Button (copy)_1146166109088440353]`
- **Type:** integer (measure)
- **Formula Length:** 113 chars
```tableau
IF [Calculation_1278459348063412257] = 25 THEN WINDOW_SUM([Count of KAYO (copy)_29273400979165190]) ELSE NULL END
```

#### Measure Down Button
- **Internal Name:** `[Measure Back Button  (copy)_1146166109084520472]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 16 THEN WINDOW_SUM([Count of Up Button (copy)_29273401026965544]) ELSE NULL END
```

#### Measure Forward Button
- **Internal Name:** `[Measure Up Button (copy)_1146166109085020186]`
- **Type:** integer (measure)
- **Formula Length:** 121 chars
```tableau
IF [Calculation_1278459348063412257] = 18 THEN WINDOW_SUM([Count of Power Button (copy)_29273401021202467]) ELSE NULL END
```

#### Measure Home Button
- **Internal Name:** `[Measure Volume Down Button (copy)_1146166109083942934]`
- **Type:** integer (measure)
- **Formula Length:** 119 chars
```tableau
IF [Calculation_1278459348063412257] = 14 THEN WINDOW_SUM([Count of 1 Keypad (copy)_1278459348006817821]) ELSE NULL END
```

#### Measure Kayo Button
- **Internal Name:** `[Measure Mute & Unmute Button (copy)_1146166109088251936]`
- **Type:** integer (measure)
- **Formula Length:** 104 chars
```tableau
IF [Calculation_1278459348063412257] = 24 THEN WINDOW_SUM([Calculation_29273400978583555]) ELSE NULL END
```

#### Measure Mute & Unmute Button
- **Internal Name:** `[Measure Play & Pause Button (copy)_1146166109087485983]`
- **Type:** integer (measure)
- **Formula Length:** 113 chars
```tableau
IF [Calculation_1278459348063412257] = 23 THEN WINDOW_SUM([Count of KAYO (copy)_29273401003241504]) ELSE NULL END
```

#### Measure Netflix Button
- **Internal Name:** `[Measure Binge Button (copy)_1146166109089341474]`
- **Type:** integer (measure)
- **Formula Length:** 114 chars
```tableau
IF [Calculation_1278459348063412257] = 26 THEN WINDOW_SUM([Count of BINGE (copy)_29273400981692424]) ELSE NULL END
```

#### Measure Play & Pause Button
- **Internal Name:** `[Measure Quick Settings Button (copy)_1146166109087031326]`
- **Type:** integer (measure)
- **Formula Length:** 121 chars
```tableau
IF [Calculation_1278459348063412257] = 22 THEN WINDOW_SUM([Count of Power Button (copy)_29273400997482526]) ELSE NULL END
```

#### Measure Power Button
- **Internal Name:** `[Measure Netflix Button (copy)_1146166109089554467]`
- **Type:** integer (measure)
- **Formula Length:** 113 chars
```tableau
IF [Calculation_1278459348063412257] = 27 THEN WINDOW_SUM([Count of KAYO (copy)_29273400996081690]) ELSE NULL END
```

#### Measure Quick Settings Button
- **Internal Name:** `[Measure Select Button (copy)_1146166109086797853]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 21 THEN WINDOW_SUM([Count of Up Button (copy)_29273401027969067]) ELSE NULL END
```

#### Measure Rewind Button
- **Internal Name:** `[Measure Forward Button (copy)_1146166109085200411]`
- **Type:** integer (measure)
- **Formula Length:** 123 chars
```tableau
IF [Calculation_1278459348063412257] = 19 THEN WINDOW_SUM([Count of Forward Button (copy)_29273401022914597]) ELSE NULL END
```

#### Measure Select Button
- **Internal Name:** `[Measure Rewind Button (copy)_1146166109085499420]`
- **Type:** integer (measure)
- **Formula Length:** 119 chars
```tableau
IF [Calculation_1278459348063412257] = 20 THEN WINDOW_SUM([Count of 0 Keypad (copy)_1278459347976880154]) ELSE NULL END
```

#### Measure Up Button
- **Internal Name:** `[Measure Down Button (copy)_1146166109084803097]`
- **Type:** integer (measure)
- **Formula Length:** 122 chars
```tableau
IF [Calculation_1278459348063412257] = 17 THEN WINDOW_SUM([Count of Rewind Button (copy)_29273401026895911]) ELSE NULL END
```

#### Measure Volume Down Button
- **Internal Name:** `[Measure Watchlist Button (copy)_1146166109083410452]`
- **Type:** integer (measure)
- **Formula Length:** 126 chars
```tableau
IF [Calculation_1278459348063412257] = 12 THEN WINDOW_SUM([Count of Volume Up Button  (copy)_29273401045975093]) ELSE NULL END
```

#### Measure Volume Up Button
- **Internal Name:** `[Measure Volume Down Button (copy)_1146166109083717653]`
- **Type:** integer (measure)
- **Formula Length:** 120 chars
```tableau
IF [Calculation_1278459348063412257] = 13 THEN WINDOW_SUM([Count of Down Button (copy)_29273401040797743]) ELSE NULL END
```

#### Measure Watchlist Button
- **Internal Name:** `[Measure 9 Keypad (copy)_1146166109083119635]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
IF [Calculation_1278459348063412257] = 11 THEN WINDOW_SUM([Count of Up Button (copy)_29273401049468983]) ELSE NULL END
```

#### New User
- **Internal Name:** `[Calculation_1329406368004743169]`
- **Type:** string (dimension)
- **Formula Length:** 72 chars
```tableau
If [Calculation_1329406368004452352]= [event_date] then [martian_id] end
```

#### New user status
- **Internal Name:** `[Calculation_1329406368005808130]`
- **Type:** string (dimension)
- **Formula Length:** 73 chars
```tableau
if isnull([Calculation_1329406368004743169]) then 'Active' else 'New' end
```

#### RX Coordinate 1
- **Internal Name:** `[RX Coordinate (copy)_1516024228687630357]`
- **Type:** integer (measure)
- **Formula Length:** 484 chars
```tableau
CASE [Calculation_1278459348063412257]
WHEN 1 THEN 70
WHEN 2 THEN 28
WHEN 3 THEN 70
WHEN 4 THEN 113
WHEN 5 THEN 28
WHEN 6 THEN 70
WHEN 7 THEN 113
WHEN 8 THEN 28
WHEN 9 THEN 70
WHEN 10 THEN 113
WHEN 11	THEN 28
WHEN 12	THEN 113
WHEN 13	THEN 113
WHEN 14	THEN 70
WHEN 15	THEN 28
WHEN 16	THEN 70
WHEN 17	THEN 70
WHEN 18	THEN 113
WHEN 19	THEN 28
WHEN 20	THEN 70
WHEN 21	THEN 28
WHEN 22	THEN 70
WHEN 23	THEN 113
WHEN 24	THEN 28
WHEN 25	THEN 70
WHEN 26	THEN 113
WHEN 27	THEN 28 
ELSE NULL
END
```

#### RY Coordinate 1
- **Internal Name:** `[RY Coordinate (copy)_1516024228687945750]`
- **Type:** integer (measure)
- **Formula Length:** 498 chars
```tableau
CASE [Calculation_1278459348063412257]
WHEN 1 THEN 37
WHEN 2 THEN 160
WHEN 3 THEN 160
WHEN 4 THEN 160
WHEN 5 THEN 119
WHEN 6 THEN 119
WHEN 7 THEN 119
WHEN 8 THEN 78
WHEN 9 THEN 78
WHEN 10 THEN 78
WHEN 11 THEN 204
WHEN 12 THEN 204
WHEN 13 THEN 245
WHEN 14 THEN 245
WHEN 15 THEN 245
WHEN 16 THEN 289
WHEN 17 THEN 372
WHEN 18 THEN 330
WHEN 19 THEN 330
WHEN 20 THEN 330
WHEN 21 THEN 416
WHEN 22 THEN 416
WHEN 23 THEN 416
WHEN 24 THEN 456
WHEN 25 THEN 456
WHEN 26 THEN 456
WHEN 27 THEN 495
ELSE NULL
END
```

#### Scene Control filter
- **Internal Name:** `[Sound filter (copy)_1653384018433798145]`
- **Type:** boolean (measure)
- **Formula Length:** 122 chars
```tableau
[Calculation_1278459348063412257] = 18 OR [Calculation_1278459348063412257] = 19 OR [Calculation_1278459348063412257] = 22
```

#### Size and Color Intensity 2
- **Internal Name:** `[Size and Color Intensity 2 (copy)_1516024228635381761]`
- **Type:** integer (measure)
- **Formula Length:** 1510 chars
```tableau
ZN([Measure 0 Keypad (copy)_1516024228652109835])
+ ZN([Measure 1 Keypad (copy)_1516024228644495362])
+ ZN([Measure 2 Keypad (copy)_1516024228649902086])
+ ZN([Measure 3 Keypad  (copy)_1516024228650717191])
+ ZN([Measure 4 Keypad  (copy)_1516024228654030861])
+ ZN([Measure 4 Keypad  (copy)_1146166109073666062])
+ ZN([Measure 5 Keypad (copy)_1146166109073764367])
+ ZN([Measure 6 Keypad (copy)_1146166109073874960])
+ ZN([Measure 7 Keypad (copy)_1146166109073993745])
+ ZN([Measure 8 Keypad (copy)_1146166109074128914])
+ ZN([Measure 9 Keypad (copy)_1146166109083119635])
+ ZN([Measure Watchlist Button (copy)_1146166109083410452]) 
+ ZN([Measure Volume Down Button (copy)_1146166109083717653]) 
+ ZN([Measure Volume Down Button (copy)_1146166109083942934])
+ ZN([Measure Home Button (copy)_1146166109084229655])
+ ZN([Measure Back Button  (copy)_1146166109084520472])
+ ZN([Measure Down Button (copy)_1146166109084803097])
+ ZN([Measure Up Button (copy)_1146166109085020186])
+ ZN([Measure Forward Button (copy)_1146166109085200411])
+ ZN([Measure Rewind Button (copy)_1146166109085499420])
+ ZN([Measure Select Button (copy)_1146166109086797853])
+ ZN([Measure Quick Settings Button (copy)_1146166109087031326])
+ ZN([Measure Play & Pause Button (copy)_1146166109087485983])
+ ZN([Measure Mute & Unmute Button (copy)_1146166109088251936])
+ ZN([Measure Kayo Button (copy)_1146166109088440353])
+ ZN([Measure Binge Button (copy)_1146166109089341474])
+ ZN([Measure Netflix Button (copy)_1146166109089554467])
```

#### Sound filter
- **Internal Name:** `[Calculation_1653384018431328256]`
- **Type:** boolean (measure)
- **Formula Length:** 122 chars
```tableau
[Calculation_1278459348063412257] = 12 OR [Calculation_1278459348063412257] = 13 OR [Calculation_1278459348063412257] = 23
```

#### Speed Dial App Filter
- **Internal Name:** `[Keypads Filter  (copy)_1653384018437083139]`
- **Type:** boolean (measure)
- **Formula Length:** 83 chars
```tableau
[Calculation_1278459348063412257] >= 24 AND [Calculation_1278459348063412257] <= 26
```

#### Start Date for Remote
- **Internal Name:** `[Start Date (copy)_1103100435010695168]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-11#
```

#### Start Date for Voice Explorer
- **Internal Name:** `[Parameter 10 1]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-11#
```

#### Tooltip Case 1
- **Internal Name:** `[Tooltip Case (copy)_1516024228674781199]`
- **Type:** string (measure)
- **Formula Length:** 724 chars
```tableau
CASE [Calculation_1278459348063412257]
    WHEN 1 THEN "0"
    WHEN 2 THEN "1"
    WHEN 3 THEN "2"
    WHEN 4 THEN "3"
    WHEN 5 THEN "4"
    WHEN 6 THEN "5"
    WHEN 7 THEN "6"
    WHEN 8 THEN "7"
    WHEN 9 THEN "8"
    WHEN 10 THEN "9"
    WHEN 11 THEN "Watchlist"
    WHEN 12 THEN "Volume Down"
    WHEN 13 THEN "Volume Up"
    WHEN 14 THEN "Home"
    WHEN 15 THEN "Back"
    WHEN 16 THEN "Down"
    WHEN 17 THEN "Up"
    WHEN 18 THEN "Forward"
    WHEN 19 THEN "Rewind"
    WHEN 20 THEN "Select"
    WHEN 21 THEN "Quick Settings"
    WHEN 22 THEN "Play & Pause"
    WHEN 23 THEN "Mute & Unmute"
    WHEN 24 THEN "Kayo"
    WHEN 25 THEN "Binge"
    WHEN 26 THEN "Netflix"
    WHEN 27 THEN "Power"
    ELSE "No data"
END
```

#### True
- **Internal Name:** `[Calculation_731834974357655552]`
- **Type:** boolean (dimension)
- **Formula Length:** 4 chars
```tableau
TRUE
```

---
## 6. Worksheets

| # | Name | Mark Type | Rows | Cols |
|---|------|-----------|------|------|
| 1 | ** Streaming App Saga** | Square | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calc... | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calc... |
| 2 | **01 YOUTUBE DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 3 | **010 PARAMOUNT DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 4 | **010 PARAMOUNT ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 5 | **011 FOR ADVERTISER** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Cal... | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event... |
| 6 | **012 KAYO DAY ** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 7 | **012 KAYO ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 8 | **013 BINGE DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 9 | **013 BINGE ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 10 | **014 LIFESTYLE DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 11 | **014 LIFESTYLE ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 12 | **015 FLASH DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 13 | **015 FLASH ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 14 | **016 TV FOR CHANNELS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event... |
| 15 | **017 FOXTEL SPORT DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 16 | **018 FOXTEL SPORT END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 17 | **019 FOXTELNEWS DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 18 | **02 YOUTUBE ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 19 | **020 FOXTELNEWS END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 20 | **021 SKYNEWS DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 21 | **022 SKYNEWS END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 22 | **023 FOXONE DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 23 | **024 FOXONE END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 24 | **025 FOX8 DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 25 | **026 FOX8 END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 26 | **027 ABC DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 27 | **028 ABC END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 28 | **029 7PLUS DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 29 | **03 YOUTUBEKIDS DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 30 | **030 7PLUS END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 31 | **031 9NOW DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 32 | **032 9NOW END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 33 | **033 SBS DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 34 | **034 SBS END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 35 | **035 10PLAY DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 36 | **036 10PLAY END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 37 | **037 SEVENN DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 38 | **038 SEVENN END** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Str... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 39 | **04 YOUTUBEKIDS ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 40 | **05 DISNEYPLUS DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 41 | **06 DISNEYPLUS ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 42 | **07 NETFLIX DAY ** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 43 | **07 NETFLIX ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 44 | **08 APPLETV DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 45 | **08 APPLETV ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 46 | **09 PRIME  ENDS** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 47 | **09 PRIME VIDEO DAY** | Square | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:bra... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 48 | **Binge** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 49 | **Binge Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 50 | **Channels Name Race** | Line | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[rank:usr:... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 51 | **Dayparting  Weekend** | Text |  | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Cal... |
| 52 | **Dayparting Weekday** | Text |  | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Cal... |
| 53 | **F & Rewind & Pause** | Heatmap | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Co... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Co... |
| 54 | **Forward** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 55 | **Forward Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 56 | **Home** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 57 | **Home Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 58 | **Kayo** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 59 | **Kayo & B & N** | Heatmap | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Co... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Co... |
| 60 | **Kayo Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 61 | **Keypads** | Heatmap | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Co... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Co... |
| 62 | **Mute & Unmute** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 63 | **Mute & Unmute  Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 64 | **Netflix** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 65 | **Netflix  Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 66 | **Play & Pause** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 67 | **Play & Pause  Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 68 | **Power** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 69 | **Power Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 70 | **QuickS** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 71 | **QuickS  Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 72 | **REMOTE Outline** | Heatmap | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Co... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Co... |
| 73 | **REMOTE TEST SIZE AND COLOR** | Heatmap | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Co... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Co... |
| 74 | **Rewind** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 75 | **Rewind Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 76 | **SETTINGS** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 77 | **SETTINGS Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 78 | **TV GUIDE** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 79 | **TV channel Day** | Line | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calcu... | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_... |
| 80 | **TV channel End** | Line | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calcu... | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_... |
| 81 | **TV guide Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 82 | **Transcription Lines** | Line | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calcu... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 83 | **Up & Down & Mute** | Heatmap | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Co... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Co... |
| 84 | **VOICE CATEGORY** | Bar | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Intent (g... |  |
| 85 | **VOICE COMMANDS** | Automatic | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Intent (g... |  |
| 86 | **Volume Down** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 87 | **Volume Down Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 88 | **Volume Up** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 89 | **Volume Up Lolipops** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 90 | **WEEKDAYS VS WEEKEND** | Square | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calc... | ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event... |
| 91 | **Watchlist** | Circle |  | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calc... |
| 92 | **Watchlist Lolipops ** | Automatic | ([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Coun... | [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_... |
| 93 | **Weekend wins** | Square | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 94 | **When to advertise on weekdays** | Square | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_... | (([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Ca... |
| 95 | **Zoom into Active Customers** | Bar | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calc... | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calcu... |
| 96 | **Zoom into Average Duration** | Bar | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calc... | [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calcu... |

### 6.1  Streaming App Saga
- **Mark Type:** Square
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]`
- **Cols:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1295066368384970757:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1295066368385011718:qk])`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1295066368385011718:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - header: {'border-width': '0', 'border-style': 'none', 'width': '100'}
  - label: {'font-size': '8', 'text-format': 'n#,##0.0;-#,##0.0'}
  - pane: {'border-width': '0', 'border-style': 'solid'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f5f5f562', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#f5f5f5', 'div-level (scope=cols)': '1', 'stroke-color (scope=rows)': '#f5f5f5', 'div-level (scope=rows)': '3'}
  - legend: {'font-size': '7'}
  - legend-title: {'font-size': '8'}
  - mark: {'size': '0.42779004573822021', 'line-interpolation': 'linear', 'mark-markers-mode': 'none'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '3.4806630611419678', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#2ee2a0', 'mark-transparency': '170', 'has-stroke': 'true', 'stroke-color': '#71e9ae'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '170', 'has-stroke': 'true'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.2 01 YOUTUBE DAY
- **Mark Type:** Square
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTube"', '"youtube"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"paramount plus"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"paramount plus"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok] * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]` (class=categorical) values=['[union]', '"binge"', '"netflix"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1170654463391141888:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_74590871906861056:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['6']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"kayo"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"kayo"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"binge"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"binge"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"lifestyle"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"lifestyle"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"flash"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"ParamountPlus"', '"flash"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok] * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Device Type Filter for Advert (copy)_1170654463391883266:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['[union]', '"10play"', '"7plus"', '"9now"', '"abc"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['6']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel sports"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel sports"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox news"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTube"', '"youtube"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox news"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sky news"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sky news"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel one"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"foxtel one"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox8"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"fox8"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"abc"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"abc"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"7plus"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTubeKids"', '"youtube kids"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"7plus"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"9now"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"9now"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sbs"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"sbs"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"10play"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"10play"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"seven network"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['"seven network"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"YouTubeKids"', '"youtube kids"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"DisneyPlus"', '"disney"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"DisneyPlus"', '"disney"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"Netflix"', '"netflix"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"Netflix"', '"netflix"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"apple.tv"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"apple tv"', '"apple.tv"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"prime video"', '"prime.video"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
- **Rows:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok])`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[union]', '"prime video"', '"prime.video"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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


### 6.48 Binge
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400979165190:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/BINGE.png', 'size': '0.42779004573822021', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.49 Binge Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400979165190:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400979165190:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400979165190:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400979165190:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.50 Channels Name Race
- **Mark Type:** Line
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[rank:usr:Count of Channel Name (copy)_901564356025065491:qk:4]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Contains Channels Name Flag (group)]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[rank:usr:Count of Channel Name (copy)_901564356025065491:qk:4]
- **Styles:**
  - axis: {'title (scope=rows)': '<Rankings>'}
  - cell: {'cell-w': '20', 'cell-h': '20', 'cell': '20', 'cell-q': '100', 'text-format': '*"#"0;"";"#"0'}
  - header: {'background-color': '#00000000', 'border-style (scope=cols)': 'dashed', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'text-align (scope=cols)': 'auto'}
  - label: {'text-align (scope=rows)': 'auto', 'text-align (scope=cols)': 'auto', 'vertical-align (scope=cols)': 'auto', 'wrap (scope=cols)': 'auto', 'text-format': '*"#"0;"";""', 'font-size': '8'}
  - pane: {'border-style (scope=cols)': 'dashed', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1', 'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - refline: {'text-orientation': '0', 'wrap': 'auto', 'text-align': 'left', 'background-color': '#ffffff00', 'stroke-color': '#0000004e', 'line-visibility': 'on', 'line-pattern-only': 'dotted', 'vertical-align': 'top'}
  - refband: {'reverse-palette': 'false', 'fill-color': '#ffffff', 'line-pattern-only': 'dotted', 'stroke-size': '1', 'stroke-color': '#ffffff', 'line-visibility': 'off'}
  - gridline: {'line-visibility': 'on', 'line-pattern-only': 'solid', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=rows)': '#ffffff', 'line-visibility (scope=rows)': 'off'}
  - table-div: {'stroke-size (scope=cols)': '5', 'line-pattern-only (scope=rows)': 'solid', 'div-level (scope=rows)': '1', 'stroke-color (scope=rows)': '#ffffff', 'stroke-size (scope=rows)': '2', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#000000', 'div-level (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - header-div: {'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '1'}
  - cell: {'text-align': 'right'}
  - datalabel: {'color-mode': 'match'}
  - mark: {'mark-labels-line-first': 'false', 'mark-labels-show': 'true', 'mark-labels-mode': 'line-ends', 'mark-color': '#d4d4d4', 'mark-markers-mode': 'none', 'size': '0.38381215929985046', 'mark-transparency': '255'}


### 6.51 Dayparting  Weekend
- **Mark Type:** Text
- **Cols:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok])`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekday"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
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


### 6.52 Dayparting Weekday
- **Mark Type:** Text
- **Cols:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok])`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[attr:Calculation_1072138186957189120:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Weekend"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[level-members]']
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


### 6.53 F & Rewind & Pause
- **Mark Type:** Heatmap
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Sound filter (copy)_1653384018433798145:nk:1]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mapped-image: {'enabled': 'false'}
  - mark: {'size': '2', 'density-kernel-size': '2.8176796436309814', 'density-intensity': '1.9861612319946289', 'has-stroke': 'false', 'mark-transparency': '173'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.54 Forward
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273401021202467:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/FORWARD.png', 'size': '0.2738673985004425', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.55 Forward Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273401021202467:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273401021202467:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273401021202467:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273401021202467:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.56 Home
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of 1 Keypad (copy)_1278459348006817821:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/HOME.png', 'size': '0.22988949716091156', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.57 Home Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of 1 Keypad (copy)_1278459348006817821:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of 1 Keypad (copy)_1278459348006817821:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of 1 Keypad (copy)_1278459348006817821:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of 1 Keypad (copy)_1278459348006817821:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.58 Kayo
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_29273400978583555:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/KAYO.png', 'size': '0.42779004573822021', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.59 Kayo & B & N
- **Mark Type:** Heatmap
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Keypads Filter  (copy)_1653384018437083139:nk:1]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mapped-image: {'enabled': 'false'}
  - mark: {'size': '2', 'density-kernel-size': '2.9944751262664795', 'density-intensity': '1.146082878112793', 'has-stroke': 'false', 'mark-transparency': '173'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.60 Kayo Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_29273400978583555:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_29273400978583555:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_29273400978583555:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_29273400978583555:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.61 Keypads
- **Mark Type:** Heatmap
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Scene Control filter (copy)_1653384018436382722:nk:1]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mapped-image: {'enabled': 'false'}
  - mark: {'size': '2', 'density-kernel-size': '2.8176796436309814', 'density-intensity': '0.64374065399169922', 'has-stroke': 'false', 'mark-transparency': '173'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.62 Mute & Unmute
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273401003241504:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/MUTE.png', 'size': '0.2738673985004425', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.63 Mute & Unmute  Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273401003241504:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273401003241504:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273401003241504:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273401003241504:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.64 Netflix
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of BINGE (copy)_29273400981692424:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/NETFLIX.png', 'size': '0.42779004573822021', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.65 Netflix  Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of BINGE (copy)_29273400981692424:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of BINGE (copy)_29273400981692424:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of BINGE (copy)_29273400981692424:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of BINGE (copy)_29273400981692424:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.66 Play & Pause
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273400997482526:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/Play & Pause.png', 'size': '0.25187844038009644', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.67 Play & Pause  Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273400997482526:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273400997482526:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273400997482526:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Power Button (copy)_29273400997482526:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.68 Power
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400996081690:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/POWER.png', 'size': '0.25187844038009644', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.69 Power Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400996081690:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400996081690:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400996081690:qk]
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400996081690:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of KAYO (copy)_29273400996081690:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - legend: {'border-width': '0', 'color': '#ffffff'}
  - legend-title: {'color': '#666666'}
  - legend-title-text: {'color': '     Color Legend'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.70 QuickS
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401027969067:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/QUICK.png', 'size': '0.29585635662078857', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.71 QuickS  Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401027969067:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401027969067:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401027969067:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of 1 Keypad (copy)_1278459348006817821:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.72 REMOTE Outline
- **Mark Type:** Heatmap
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mapped-image: {'enabled': 'false'}
  - mark: {'size': '2', 'density-kernel-size': '2.8176796436309814', 'density-intensity': '0.067577362060546875', 'has-stroke': 'false', 'mark-transparency': '173'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.73 REMOTE TEST SIZE AND COLOR
- **Mark Type:** Heatmap
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mapped-image: {'enabled': 'false'}
  - mark: {'size': '2', 'density-kernel-size': '2.3756906986236572', 'density-intensity': '0.067577362060546875', 'has-stroke': 'false', 'mark-transparency': '173'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.74 Rewind
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Forward Button (copy)_29273401022914597:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/REWIND.png', 'size': '0.2738673985004425', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.75 Rewind Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Forward Button (copy)_29273401022914597:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Forward Button (copy)_29273401022914597:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Forward Button (copy)_29273401022914597:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Forward Button (copy)_29273401022914597:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.76 SETTINGS
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967387139:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/Settings.png', 'size': '0.36182320117950439', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.77 SETTINGS Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967387139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967387139:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967387139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967387139:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#f5f7fa'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'shape': ':filled/square', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.78 TV GUIDE
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967862276:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/TV GUDE ICON.png', 'size': '0.36182320117950439', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.79 TV channel Day
- **Mark Type:** Line
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]`
- **Cols:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['"puck"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_tstp:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]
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
  - mark: {'size': '0.0099999997764825821', 'mark-labels-show': 'true', 'mark-labels-range-min': 'false', 'mark-labels-range-field': '[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.80 TV channel End
- **Mark Type:** Line
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]`
- **Cols:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_1056657070967832581:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Streaming App Brands (copy)_1056657070952464386:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['"puck"']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_tstp:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]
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
  - mark: {'size': '0.0099999997764825821', 'mark-labels-show': 'true', 'mark-labels-range-min': 'false', 'mark-labels-range-field': '[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.81 TV guide Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967862276:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967862276:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967862276:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Quick Settings (copy)_1195142756967862276:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#f5f7fa'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'shape': ':filled/square', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.82 Transcription Lines
- **Mark Type:** Line
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_901564355903336452:qk]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Action (CHOSEN WORD?,Intent Grouped)]` (class=categorical) values=['[crossjoin]', '[level-members]', '[level-members]']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Action (Intent Grouped)]` (class=categorical) values=['"APP_EXECUTION"']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_1005710125644128260:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_1329406368005808130:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Device Type Filter (copy)_1005710125646356486:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_901564355903336452:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#333a43', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.16392265260219574', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.83 Up & Down & Mute
- **Mark Type:** Heatmap
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_1653384018431328256:nk:1]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RX Coordinate (copy)_1516024228687630357:qk:1]
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:RY Coordinate (copy)_1516024228687945750:qk:1]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mapped-image: {'enabled': 'false'}
  - mark: {'size': '2', 'density-kernel-size': '2.8176796436309814', 'density-intensity': '2.7617225646972656', 'has-stroke': 'false', 'mark-transparency': '173'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.84 VOICE CATEGORY
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Intent (group)]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Intent (group)]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_1005710125644128260:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_1329406368005808130:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_901564355910742023:nk]` (class=categorical) values=['[union]', 'false', 'true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Device Type Filter (copy)_1005710125646356486:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'line-pattern-only': 'solid', 'stroke-color': '#01013c', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000', 'tick-color (scope=rows)': '#00000000', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#cbcbcb', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - cell: {'width': '866', 'height': '22'}
  - header: {'width': '464', 'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#01013e', 'line-visibility (scope=cols)': 'off', 'stroke-size': '0'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#01013e', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#01013e', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - table-div: {'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'text-align': 'left', 'wrap': 'off'}
  - mark: {'mark-labels-cull': 'true', 'size': '1.7801104784011841', 'mark-labels-mode': 'all', 'mark-labels-show': 'true', 'mark-color': '#d4d4d4'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1', 'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.85 VOICE COMMANDS
- **Mark Type:** Automatic
- **Rows:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Intent (group)]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Action (CHOSEN WORD?,Intent Grouped)]` (class=categorical) values=['[crossjoin]', '[level-members]', '[level-members]']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Action (False)]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Action (Intent Grouped)]` (class=categorical) values=['"APP_EXECUTION"']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Intent (group)]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_1005710125644128260:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_1329406368005808130:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Contains KAYO Flag (copy)_29273400978935812:nk]` (class=categorical) values=['[union]', 'false', 'true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Device Type Filter (copy)_1005710125646356486:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:transcription:nk]` (class=categorical) values=['[level-members]']
- **Styles:**
  - cell: {'width': '944'}
  - header: {'width': '16', 'border-width': '0', 'border-style': 'none'}
  - label: {'text-orientation': '-90', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'true'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}


### 6.86 Volume Down
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Volume Up Button  (copy)_29273401045975093:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/VOLUME DOWN.png', 'size': '0.2738673985004425', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.87 Volume Down Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Volume Up Button  (copy)_29273401045975093:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Volume Up Button  (copy)_29273401045975093:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Volume Up Button  (copy)_29273401045975093:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Volume Up Button  (copy)_29273401045975093:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.88 Volume Up
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Down Button (copy)_29273401040797743:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/VOLUME UP.png', 'size': '0.31784531474113464', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.89 Volume Up Lolipops
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Down Button (copy)_29273401040797743:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Down Button (copy)_29273401040797743:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Down Button (copy)_29273401040797743:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Down Button (copy)_29273401040797743:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3', 'display (scope=rows)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#ffffff'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.90 WEEKDAYS VS WEEKEND
- **Mark Type:** Square
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]`
- **Cols:** `([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok] * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[Action (App Name,Device Type)]` (class=categorical) values=['[crossjoin]', '[level-members]', '[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[Action (Device Type)]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_117093635206918149:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[level-members]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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
  - mark: {'size': '1', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#01013c', 'mark-transparency': '165'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '3.4806630611419678', 'line-interpolation': 'linear', 'mark-markers-mode': 'none', 'mark-color': '#71e9ae', 'has-stroke': 'true', 'stroke-color': '#71e9ae', 'mark-transparency': '170'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.91 Watchlist
- **Mark Type:** Circle
- **Cols:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk])`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Calculation_793759439440347139:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401049468983:qk]
- **Styles:**
  - axis: {'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - cell: {'height': '290'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - mark: {'size': '0.60370165109634399', 'has-stroke': 'true', 'stroke-color': '#01013c', 'mark-transparency': '144'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'shape': 'hubbl_Remote_Small_not grouped/WATCHLIST.png', 'size': '0.2738673985004425', 'has-stroke': 'true', 'stroke-color': '#01013c'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.92 Watchlist Lolipops 
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401049468983:qk] + [sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401049468983:qk])`
- **Cols:** `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[hr:event_tstp:ok]`
- **Filters:**
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Calculation_118852863018356742:nk]` (class=categorical) values=['true']
  - `[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[none:Data Range Voice Explorer (copy)_1005710125655384071:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401049468983:qk]
  - type=interpolated, attr=color, field=[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[usr:Count of Up Button (copy)_29273401049468983:qk]
  - type=interpolated, attr=density-color
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#333a43', 'stroke-size (scope=cols)': '3'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000', 'background-color': '#f5f7fa'}
  - label: {'display': 'true'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-color (scope=cols)': '#2ee2a0', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.0099999997764825821', 'mark-color': '#01013c', 'mark-transparency': '255', 'has-stroke': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4392818212509155', 'shape': ':filled/square', 'has-stroke': 'true', 'stroke-color': '#01013c', 'density-kernel-size': '14.547999382019043', 'density-intensity': '1.0152482986450195'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.93 Weekend wins
- **Mark Type:** Square
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155966978:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[union]', '1', '7']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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


### 6.94 When to advertise on weekdays
- **Mark Type:** Square
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]`
- **Cols:** `(([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_643451797155831809:nk] / [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[hr:event_start_tstp:ok]) * ([sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk] + [sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]))`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:DATE RANGE FOR ADVERTISER (copy)_74590871924682755:nk]` (class=categorical) values=['true']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:brand:nk]` (class=categorical) values=['[level-members]']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:device_type:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"tv"', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[wd:event_start_date:ok]` (class=categorical) values=['[range]']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713066506:qk]
  - type=space, attr=space, field=[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_523824996713017352:qk]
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


### 6.95 Zoom into Active Customers
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]`
- **Cols:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_2936135895323336705:qk]`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_117093635206918149:nk]` (class=categorical) values=['[level-members]']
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


### 6.96 Zoom into Average Duration
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]`
- **Cols:** `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[usr:Calculation_1535164530998583297:qk]`
- **Filters:**
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_1056657070933176320:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[sqlproxy.14vhs930fm5eg319ldnyo16p6s1u].[none:Calculation_117093635206918149:nk]` (class=categorical) values=['[level-members]']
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

### 7.1 Hubbl Universe Unveiled Season 02
- **Size:** 1400 x 6934 px
- **Min Size:** 1400 x 6934 px

#### Worksheet Placements
| Worksheet | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| **REMOTE TEST SIZE AND COLOR** | (44606, 8291) | 10214 x 8049 |
| **Power Lolipops** | (57176, 15691) | 31395 x 346 |
| **REMOTE Outline** | (10784, 18603) | 10429 x 8047 |
| **Power** | (26569, 18905) | 7152 x 1746 |
| **Power Lolipops** | (36301, 18617) | 51840 x 2467 |
| **Home** | (26569, 21688) | 7152 x 1616 |
| **Home Lolipops** | (36301, 21400) | 51840 x 2337 |
| **QuickS** | (26569, 24341) | 7152 x 1746 |
| **QuickS  Lolipops** | (36301, 24053) | 51840 x 2467 |
| **Kayo & B & N** | (10784, 28482) | 10429 x 8047 |
| **Kayo** | (26569, 28784) | 7143 x 1746 |
| **Kayo Lolipops** | (36302, 28496) | 51840 x 2467 |
| **Binge** | (26569, 31567) | 7143 x 1616 |
| **Binge Lolipops** | (36302, 31279) | 51840 x 2337 |
| **Netflix** | (26569, 34220) | 7143 x 1746 |
| **Netflix  Lolipops** | (36302, 33932) | 51840 x 2467 |
| **Up & Down & Mute** | (10784, 38361) | 10429 x 8049 |
| **Mute & Unmute** | (26569, 38663) | 7143 x 1746 |
| **Mute & Unmute  Lolipops** | (36302, 38375) | 51840 x 2467 |
| **Volume Up** | (26569, 41446) | 7143 x 1746 |
| **Volume Up Lolipops** | (36302, 41158) | 51840 x 2467 |
| **Volume Down** | (26569, 44229) | 7143 x 1616 |
| **Volume Down Lolipops** | (36302, 43941) | 51840 x 2337 |
| **F & Rewind & Pause** | (10784, 48240) | 10429 x 8049 |
| **Play & Pause** | (26569, 48542) | 7143 x 1746 |
| **Play & Pause  Lolipops** | (36302, 48254) | 51840 x 2467 |
| **Forward** | (26569, 51325) | 7143 x 1616 |
| **Forward Lolipops** | (36302, 51037) | 51840 x 2337 |
| **Rewind** | (26569, 53978) | 7143 x 1746 |
| **Rewind Lolipops** | (36302, 53690) | 51840 x 2467 |
| **Keypads** | (10784, 58118) | 10429 x 8049 |
| **Channels Name Race** | (26569, 58997) | 56130 x 7156 |
| **SETTINGS** | (16140, 71183) | 7143 x 1746 |
| **SETTINGS Lolipops** | (25873, 70895) | 51840 x 2467 |
| **TV GUIDE** | (16140, 73966) | 7143 x 1616 |
| **TV guide Lolipops** | (25873, 73678) | 51840 x 2337 |
| **Watchlist** | (16140, 76619) | 7143 x 1746 |
| **Watchlist Lolipops ** | (25873, 76331) | 51840 x 2467 |
| **VOICE CATEGORY** | (68782, 82101) | 7142 x 475 |
| **VOICE CATEGORY** | (8998, 82576) | 28000 x 3638 |
| **VOICE COMMANDS** | (38783, 82576) | 52217 x 3638 |
| **Transcription Lines** | (8998, 86877) | 81984 x 3605 |

#### Image Placements
| Image | Position (x,y) | Size (w x h) |
|-------|---------------|--------------|
| `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1442 |
| `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1442 |
| `Image/Hubbl_Diamond.png` | (7143, 1442) | 14285 x 865 |
| `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 5394) | 3571 x 1442 |
| `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 5394) | 3571 x 1442 |
| `Image/Andy.png` | (83572, 13613) | 3571 x 635 |
| `Image/Andy.png` | (84857, 47131) | 3571 x 749 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 66830) | 3571 x 1442 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 66830) | 3571 x 1442 |
| `Image/Andy.png` | (84857, 69772) | 3571 x 749 |
| `Image/Hamish PNG (1).png` | (69645, 80039) | 3571 x 839 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 91347) | 3571 x 1442 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 91347) | 3571 x 1442 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 98558) | 3571 x 1442 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 98558) | 3571 x 1442 |

#### Parameter Controls
- **[Parameters].[Parameter 3]** at (71461, 14248) size 7143x433
- **[Parameters].[Start Date (copy)_1103100435010695168]** at (71461, 14825) size 7143x433
- **[Parameters].[End Date (copy)_1103100435010920449]** at (81104, 14825) size 6429x433
- **[Parameters].[Parameter 4]** at (65855, 58320) size 13072x461
- **[Parameters].[Device Type Parameter (copy)_1005710125646110725]** at (22712, 81540) size 6571x359
- **[Parameters].[Parameter 10 1]** at (53210, 81540) size 7143x359
- **[Parameters].[Parameter 11 1]** at (66067, 81540) size 7143x359

#### Layout Structure
*448 layout zones (flow containers and spacers)*

| Direction | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| vert | (0, 0) | 100000 x 100000 |
| horz | (0, 0) | 100000 x 1442 |
| vert | (3571, 0) | 92858 x 1442 |
| horz | (0, 1442) | 100000 x 3952 |
| vert | (7143, 1442) | 85715 x 3952 |
| horz | (7143, 1442) | 85715 x 865 |
| horz | (7143, 2768) | 85715 x 2163 |
| vert | (0, 5394) | 100000 x 61436 |
| horz | (0, 5394) | 100000 x 1442 |
| vert | (3571, 5394) | 92858 x 1442 |
| horz | (0, 6836) | 100000 x 10239 |
| vert | (7142, 6836) | 85143 x 10239 |
| horz | (7142, 6836) | 85143 x 865 |
| horz | (7142, 7989) | 85143 x 8653 |
| vert | (10784, 8003) | 31537 x 8625 |
| vert | (44606, 8003) | 10214 x 8625 |
| vert | (57105, 8003) | 31537 x 8625 |
| vert | (57105, 13455) | 31537 x 3029 |
| horz | (57176, 13613) | 31395 x 635 |
| horz | (57176, 14248) | 31395 x 433 |
| horz | (57176, 14825) | 31395 x 433 |
| horz | (57176, 15258) | 31395 x 433 |
| horz | (57176, 16037) | 31395 x 433 |
| horz | (7142, 16642) | 85143 x 433 |
| vert | (66571, 16642) | 12857 x 433 |
| vert | (79428, 16642) | 12857 x 433 |
| horz | (0, 17436) | 100000 x 9518 |
| vert | (7142, 17436) | 85143 x 9518 |
| horz | (7142, 17436) | 85143 x 865 |
| vert | (10999, 17494) | 2143 x 749 |
| horz | (7142, 18301) | 85143 x 8653 |
| vert | (10784, 18315) | 10429 x 8625 |
| vert | (24784, 18315) | 65143 x 8625 |
| horz | (24784, 18603) | 65143 x 2495 |
| vert | (26569, 18617) | 7152 x 2467 |
| vert | (33721, 18617) | 2580 x 2467 |
| horz | (24784, 21386) | 65143 x 2365 |
| vert | (26569, 21400) | 7152 x 2337 |
| vert | (33721, 21400) | 2580 x 2337 |
| horz | (24784, 24039) | 65143 x 2495 |
| vert | (26569, 24053) | 7152 x 2467 |
| vert | (33721, 24053) | 2580 x 2467 |
| horz | (0, 27315) | 100000 x 9518 |
| vert | (7142, 27315) | 85143 x 9518 |
| horz | (7142, 27315) | 85143 x 865 |
| vert | (10999, 27373) | 2143 x 749 |
| horz | (7142, 28180) | 85143 x 8653 |
| vert | (10784, 28194) | 10429 x 8625 |
| vert | (24784, 28194) | 65143 x 8625 |
| horz | (24784, 28482) | 65143 x 2495 |
| vert | (26569, 28496) | 7143 x 2467 |
| vert | (33712, 28496) | 2590 x 2467 |
| horz | (24784, 31265) | 65143 x 2365 |
| vert | (26569, 31279) | 7143 x 2337 |
| vert | (33712, 31279) | 2590 x 2337 |
| horz | (24784, 33918) | 65143 x 2495 |
| vert | (26569, 33932) | 7143 x 2467 |
| vert | (33712, 33932) | 2590 x 2467 |
| horz | (0, 37194) | 100000 x 9518 |
| vert | (7142, 37194) | 85143 x 9518 |
| horz | (7142, 37194) | 85143 x 865 |
| horz | (7142, 38059) | 85143 x 8653 |
| vert | (10784, 38073) | 10429 x 8625 |
| vert | (24784, 38073) | 65143 x 8625 |
| horz | (24784, 38361) | 65143 x 2495 |
| vert | (26569, 38375) | 7143 x 2467 |
| vert | (33712, 38375) | 2590 x 2467 |
| horz | (24784, 41144) | 65143 x 2495 |
| vert | (26569, 41158) | 7143 x 2467 |
| vert | (33712, 41158) | 2590 x 2467 |
| horz | (24784, 43927) | 65143 x 2365 |
| vert | (26569, 43941) | 7143 x 2337 |
| vert | (33712, 43941) | 2590 x 2337 |
| horz | (0, 47073) | 100000 x 9518 |
| vert | (7142, 47073) | 85143 x 9518 |
| horz | (7142, 47073) | 85143 x 865 |
| vert | (10999, 47131) | 2143 x 749 |
| horz | (7142, 47938) | 85143 x 8653 |
| vert | (10784, 47952) | 10429 x 8625 |
| vert | (24784, 47952) | 65143 x 8625 |
| horz | (24784, 48240) | 65143 x 2495 |
| vert | (26569, 48254) | 7143 x 2467 |
| vert | (33712, 48254) | 2590 x 2467 |
| horz | (24784, 51023) | 65143 x 2365 |
| vert | (26569, 51037) | 7143 x 2337 |
| vert | (33712, 51037) | 2590 x 2337 |
| horz | (24784, 53676) | 65143 x 2495 |
| vert | (26569, 53690) | 7143 x 2467 |
| vert | (33712, 53690) | 2590 x 2467 |
| horz | (0, 56951) | 100000 x 9518 |
| vert | (7142, 56951) | 85143 x 9518 |
| horz | (7142, 56951) | 85143 x 865 |
| horz | (7142, 57816) | 85143 x 8653 |
| vert | (10784, 57830) | 10429 x 8625 |
| vert | (24784, 57830) | 65143 x 8625 |
| horz | (24784, 58118) | 65143 x 865 |
| vert | (65855, 58176) | 13072 x 749 |
| horz | (24784, 58983) | 65143 x 7184 |
| vert | (82699, 58997) | 7143 x 7156 |
| vert | (0, 66830) | 100000 x 24517 |
| horz | (0, 66830) | 100000 x 1442 |
| vert | (3571, 66830) | 92858 x 1442 |
| horz | (0, 68272) | 100000 x 1442 |
| vert | (7143, 68272) | 85714 x 1442 |
| horz | (7214, 68647) | 85572 x 692 |
| horz | (0, 69714) | 100000 x 9518 |
| vert | (7142, 69714) | 85143 x 9518 |
| horz | (7142, 69714) | 85143 x 865 |
| vert | (7428, 69772) | 2143 x 749 |
| horz | (7142, 70579) | 85143 x 8653 |
| vert | (14355, 70593) | 65143 x 8625 |
| horz | (14355, 70881) | 65143 x 2495 |
| vert | (16140, 70895) | 7143 x 2467 |
| vert | (23283, 70895) | 2590 x 2467 |
| horz | (14355, 73664) | 65143 x 2365 |
| vert | (16140, 73678) | 7143 x 2337 |
| vert | (23283, 73678) | 2590 x 2337 |
| horz | (14355, 76317) | 65143 x 2495 |
| vert | (16140, 76331) | 7143 x 2467 |
| vert | (23283, 76331) | 2590 x 2467 |
| horz | (0, 65139) | 100000 x 8300 |
| vert | (7143, 65139) | 85714 x 8300 |
| horz | (7214, 65986) | 85572 x 531 |
| horz | (0, 65139) | 100000 x 8300 |
| vert | (7143, 65139) | 85714 x 8300 |
| horz | (7214, 65986) | 85572 x 531 |
| horz | (0, 65139) | 100000 x 8300 |
| vert | (7143, 65139) | 85714 x 8300 |
| horz | (7214, 65986) | 85572 x 399 |
| horz | (0, 65139) | 100000 x 8167 |
| vert | (7143, 65139) | 85714 x 8167 |
| horz | (7214, 65986) | 85572 x 398 |
| horz | (0, 65139) | 100000 x 8300 |
| vert | (7142, 65139) | 85716 x 8300 |
| horz | (7213, 65986) | 85574 x 398 |
| horz | (0, 65139) | 100000 x 8300 |
| vert | (7142, 65139) | 85716 x 8300 |
| horz | (7213, 65986) | 85574 x 398 |
| horz | (0, 79593) | 100000 x 1731 |
| vert | (7143, 79593) | 85714 x 1731 |
| horz | (7214, 80039) | 85572 x 839 |
| horz | (0, 81324) | 100000 x 9518 |
| vert | (7142, 81324) | 85714 x 9518 |
| horz | (7213, 81482) | 85572 x 475 |
| horz | (7213, 82101) | 85572 x 475 |
| horz | (7213, 82576) | 85572 x 3638 |
| horz | (7213, 86444) | 85572 x 433 |
| horz | (7213, 86877) | 85572 x 3605 |
| vert | (0, 91347) | 100000 x 8653 |
| horz | (0, 91347) | 100000 x 1442 |
| vert | (3571, 91347) | 92858 x 1442 |
| horz | (3571, 91347) | 92858 x 721 |
| horz | (3571, 92068) | 92858 x 721 |
| horz | (0, 92789) | 100000 x 5769 |
| vert | (7143, 92789) | 85714 x 5769 |
| horz | (7143, 94231) | 85714 x 2078 |
| horz | (7143, 97722) | 85714 x 836 |
| horz | (0, 98558) | 100000 x 1442 |
| vert | (3571, 98558) | 92858 x 1442 |
| horz | (3571, 98558) | 92858 x 721 |
| horz | (3571, 99279) | 92858 x 721 |

### 7.2 Hubbl Universe Unveiled Season 1
- **Size:** 1400 x 8524 px
- **Min Size:** 1400 x 8524 px

#### Worksheet Placements
| Worksheet | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| ** Streaming App Saga** | (24355, 12314) | 24429 x 5063 |
| **Zoom into Active Customers** | (48784, 12314) | 19857 x 5063 |
| **Zoom into Average Duration** | (68641, 12314) | 19857 x 5063 |
| **WEEKDAYS VS WEEKEND** | (7214, 18281) | 85573 x 4679 |
| **Dayparting Weekday** | (23926, 26161) | 66217 x 1070 |
| **Dayparting  Weekend** | (23926, 27642) | 66217 x 1070 |
| **When to advertise on weekdays** | (7499, 30439) | 85002 x 4780 |
| **Weekend wins** | (7499, 36570) | 85002 x 4360 |
| **01 YOUTUBE DAY** | (7214, 47596) | 85572 x 2879 |
| **02 YOUTUBE ENDS** | (7214, 50757) | 85572 x 1433 |
| **012 KAYO DAY ** | (71, 47596) | 92715 x 2879 |
| **012 KAYO ENDS** | (71, 50757) | 92715 x 1433 |
| **013 BINGE DAY** | (7214, 47596) | 85572 x 2879 |
| **013 BINGE ENDS** | (7214, 50757) | 85572 x 1433 |
| **014 LIFESTYLE DAY** | (7214, 47596) | 85572 x 2879 |
| **014 LIFESTYLE ENDS** | (7214, 50757) | 85572 x 1433 |
| **015 FLASH DAY** | (7214, 47596) | 85572 x 2879 |
| **015 FLASH ENDS** | (7214, 50757) | 85572 x 1433 |
| **03 YOUTUBEKIDS DAY** | (7214, 47596) | 85572 x 2879 |
| **04 YOUTUBEKIDS ENDS** | (7214, 50757) | 85572 x 1433 |
| **05 DISNEYPLUS DAY** | (7214, 47502) | 85572 x 2944 |
| **06 DISNEYPLUS ENDS** | (7214, 50728) | 85572 x 1459 |
| **07 NETFLIX DAY ** | (7214, 47502) | 85572 x 2879 |
| **07 NETFLIX ENDS** | (7214, 50663) | 85572 x 1433 |
| **08 APPLETV DAY** | (7213, 47502) | 85574 x 2944 |
| **08 APPLETV ENDS** | (7213, 50728) | 85574 x 1459 |
| **09 PRIME VIDEO DAY** | (7213, 47502) | 85574 x 2944 |
| **09 PRIME  ENDS** | (7213, 50728) | 85574 x 1459 |
| **010 PARAMOUNT DAY** | (7214, 47502) | 85572 x 4303 |
| **010 PARAMOUNT ENDS** | (7214, 52087) | 85572 x 106 |
| **011 FOR ADVERTISER** | (11143, 54964) | 10572 x 2531 |
| **011 FOR ADVERTISER** | (27215, 55246) | 10572 x 1780 |
| **011 FOR ADVERTISER** | (45144, 55410) | 10143 x 1678 |
| **011 FOR ADVERTISER** | (60787, 55410) | 10143 x 1864 |
| **011 FOR ADVERTISER** | (7213, 58259) | 85574 x 5465 |
| **TV channel Day** | (11071, 66730) | 37142 x 4104 |
| **TV channel End** | (50498, 66730) | 36428 x 4104 |
| **017 FOXTEL SPORT DAY** | (7214, 76338) | 85572 x 2879 |
| **018 FOXTEL SPORT END** | (7214, 79499) | 85572 x 1433 |
| **019 FOXTELNEWS DAY** | (7214, 76337) | 85572 x 2879 |
| **020 FOXTELNEWS END** | (7214, 79498) | 85572 x 1433 |
| **021 SKYNEWS DAY** | (7214, 76337) | 85572 x 2879 |
| **022 SKYNEWS END** | (7214, 79498) | 85572 x 1433 |
| **023 FOXONE DAY** | (7214, 76337) | 85572 x 2879 |
| **024 FOXONE END** | (7214, 79498) | 85572 x 1433 |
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
| **016 TV FOR CHANNELS** | (11143, 83894) | 10572 x 2155 |
| **016 TV FOR CHANNELS** | (27215, 83894) | 10572 x 1795 |
| **016 TV FOR CHANNELS** | (45144, 84152) | 10143 x 1770 |
| **016 TV FOR CHANNELS** | (60787, 84152) | 10143 x 1770 |
| **016 TV FOR CHANNELS** | (7213, 87001) | 85574 x 5461 |

#### Image Placements
| Image | Position (x,y) | Size (w x h) |
|-------|---------------|--------------|
| `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1173 |
| `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1173 |
| `Image/Hubbl_Diamond.png` | (7143, 1173) | 14285 x 704 |
| `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 4387) | 3571 x 1173 |
| `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 4387) | 3571 x 1173 |
| `Image/Andy.png` | (86142, 11668) | 3571 x 587 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 41342) | 3571 x 1173 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 41342) | 3571 x 1173 |
| `Image/Hamish PNG (1).png` | (68357, 53179) | 3571 x 704 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 64219) | 3571 x 1173 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 64219) | 3571 x 1173 |
| `Image/Andy.png` | (68357, 81921) | 3571 x 704 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 92961) | 3571 x 1173 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 92961) | 3571 x 1173 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 98827) | 3571 x 1173 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 98827) | 3571 x 1173 |

#### Parameter Controls
- **[Parameters].[Parameter 10 2]** at (51787, 3941) size 10714x446
- **[Parameters].[Parameter 11 2]** at (69643, 3941) size 11428x446
- **[Parameters].[Parameter 1 1 2]** at (59714, 11785) size 9286x399
- **[Parameters].[Parameter 1 2]** at (46857, 43231) size 10571x2487
- **[Parameters].[Start Date (copy)_1103100435010695168 1]** at (78286, 55152) size 10572x562
- **[Parameters].[End Date (copy)_1103100435010920449 1]** at (78286, 55808) size 10572x562
- **[Parameters].[Parameter 3 1]** at (78286, 56839) size 10572x562
- **[Parameters].[Parameter 4 1]** at (67501, 65744) size 10714x610
- **[Parameters].[p.STREAMING APP SWAP (copy)_1177691311244623872]** at (45070, 72314) size 10571x2487
- **[Parameters].[Start Date for ADVERTISER (copy)_1056657070967611396]** at (76500, 73101) size 10572x573
- **[Parameters].[End Date for ADVERTISER (copy)_1056657070967537667]** at (76500, 73862) size 10572x573
- **[Parameters].[Start Date for TV (copy)_1177691311264059414]** at (78286, 83894) size 10572x563
- **[Parameters].[End Date for TV (copy)_1177691311264149527]** at (78286, 84551) size 10572x563
- **[Parameters].[Device Type Parameter Season 01 (copy)_1170654463391674369]** at (78286, 85580) size 10572x563

#### Layout Structure
*565 layout zones (flow containers and spacers)*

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
| vert | (0, 4387) | 100000 x 36955 |
| horz | (0, 4387) | 100000 x 1173 |
| vert | (3571, 4387) | 92858 x 1173 |
| horz | (0, 5560) | 100000 x 5768 |
| vert | (10713, 5560) | 78574 x 5768 |
| horz | (10713, 6100) | 78574 x 1173 |
| horz | (10713, 7508) | 78574 x 3375 |
| vert | (13070, 7520) | 12857 x 3351 |
| horz | (13070, 8787) | 12857 x 1173 |
| vert | (28213, 7520) | 58717 x 3351 |
| horz | (28213, 7872) | 58717 x 1130 |
| horz | (28213, 9389) | 58717 x 1130 |
| horz | (10713, 10883) | 78574 x 445 |
| vert | (63573, 10883) | 12857 x 445 |
| vert | (76430, 10883) | 12857 x 445 |
| horz | (0, 11621) | 100000 x 5768 |
| vert | (7142, 11621) | 85143 x 5768 |
| horz | (7142, 11621) | 85143 x 681 |
| vert | (59714, 11668) | 9286 x 587 |
| horz | (7142, 12302) | 85143 x 5087 |
| horz | (24355, 12314) | 64143 x 5063 |
| horz | (0, 17682) | 100000 x 5768 |
| vert | (7143, 17682) | 85715 x 5768 |
| vert | (7143, 18269) | 85715 x 5181 |
| horz | (7214, 22960) | 85573 x 469 |
| horz | (0, 23743) | 100000 x 5768 |
| vert | (7142, 23743) | 85714 x 5768 |
| horz | (7142, 24330) | 85714 x 1173 |
| horz | (7142, 25738) | 85714 x 3398 |
| vert | (9784, 25797) | 11786 x 3280 |
| vert | (23855, 25797) | 66359 x 3280 |
| horz | (23855, 26149) | 66359 x 1094 |
| horz | (23855, 27630) | 66359 x 1094 |
| horz | (0, 29511) | 100000 x 5768 |
| vert | (7428, 29558) | 85144 x 5674 |
| horz | (7499, 30157) | 85002 x 282 |
| horz | (0, 35572) | 100000 x 5770 |
| vert | (7428, 35619) | 85144 x 5676 |
| horz | (7499, 36218) | 85002 x 352 |
| vert | (0, 41342) | 100000 x 22877 |
| horz | (0, 41342) | 100000 x 1173 |
| vert | (3571, 41342) | 92858 x 1173 |
| horz | (0, 42515) | 100000 x 4106 |
| vert | (7143, 42515) | 85714 x 4106 |
| horz | (7214, 42715) | 85572 x 3519 |
| horz | (44714, 42762) | 14857 x 3425 |
| vert | (46857, 42821) | 10571 x 3307 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7143, 46621) | 85714 x 5866 |
| horz | (7214, 47220) | 85572 x 376 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (0, 46621) | 92857 x 5866 |
| horz | (71, 47220) | 92715 x 376 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7143, 46621) | 85714 x 5866 |
| horz | (7214, 47220) | 85572 x 376 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7143, 46621) | 85714 x 5866 |
| horz | (7214, 47220) | 85572 x 376 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7143, 46621) | 85714 x 5866 |
| horz | (7214, 47220) | 85572 x 376 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7143, 46621) | 85714 x 5866 |
| horz | (7214, 47220) | 85572 x 376 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7143, 46621) | 85714 x 5866 |
| horz | (7214, 47220) | 85572 x 282 |
| horz | (0, 46621) | 100000 x 5772 |
| vert | (7143, 46621) | 85714 x 5772 |
| horz | (7214, 47220) | 85572 x 282 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7142, 46621) | 85716 x 5866 |
| horz | (7213, 47220) | 85574 x 282 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7142, 46621) | 85716 x 5866 |
| horz | (7213, 47220) | 85574 x 282 |
| horz | (0, 46621) | 100000 x 5866 |
| vert | (7143, 46621) | 85714 x 5866 |
| horz | (7214, 47220) | 85572 x 282 |
| horz | (0, 52780) | 100000 x 5279 |
| vert | (7143, 52780) | 85714 x 5279 |
| horz | (7214, 53179) | 85572 x 704 |
| horz | (7214, 53883) | 85572 x 376 |
| horz | (7214, 54259) | 85572 x 3495 |
| horz | (9286, 54306) | 14286 x 3401 |
| vert | (11143, 54318) | 10572 x 3377 |
| horz | (25358, 54306) | 14286 x 3401 |
| vert | (27215, 54318) | 10572 x 3377 |
| horz | (41430, 54306) | 33214 x 3401 |
| vert | (43287, 54318) | 29500 x 3377 |
| horz | (43287, 54952) | 29500 x 2522 |
| horz | (43287, 54952) | 13857 x 2522 |
| vert | (45144, 54964) | 10143 x 2498 |
| horz | (58930, 54952) | 13857 x 2522 |
| vert | (60787, 54964) | 10143 x 2498 |
| horz | (76429, 54306) | 14286 x 3401 |
| vert | (78286, 54318) | 10572 x 3377 |
| horz | (0, 58059) | 100000 x 5866 |
| vert | (7142, 58059) | 85716 x 5866 |
| vert | (0, 64219) | 100000 x 28742 |
| horz | (0, 64219) | 100000 x 1173 |
| vert | (3571, 64219) | 92858 x 1173 |
| horz | (0, 65685) | 100000 x 5866 |
| vert | (7143, 65685) | 85714 x 5866 |
| horz | (7214, 65697) | 85572 x 704 |
| horz | (7214, 66683) | 85572 x 4198 |
| horz | (7214, 70881) | 85572 x 376 |
| horz | (0, 71844) | 100000 x 3519 |
| vert | (7143, 71844) | 85714 x 3519 |
| horz | (7214, 72044) | 85572 x 3119 |
| horz | (43213, 72091) | 14286 x 3025 |
| vert | (45070, 72103) | 10571 x 3001 |
| horz | (74643, 72091) | 14286 x 3025 |
| vert | (76500, 72103) | 10572 x 3001 |
| horz | (0, 75363) | 100000 x 5866 |
| vert | (7143, 75363) | 85714 x 5866 |
| horz | (7214, 75962) | 85572 x 376 |
| horz | (0, 75362) | 100000 x 5866 |
| vert | (7143, 75362) | 85714 x 5866 |
| horz | (7214, 75961) | 85572 x 376 |
| horz | (0, 75362) | 100000 x 5866 |
| vert | (7143, 75362) | 85714 x 5866 |
| horz | (7214, 75961) | 85572 x 376 |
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
| horz | (0, 81522) | 100000 x 5279 |
| vert | (7143, 81522) | 85714 x 5279 |
| horz | (7214, 81921) | 85572 x 704 |
| horz | (7214, 82625) | 85572 x 376 |
| horz | (7214, 83001) | 85572 x 3495 |
| horz | (9286, 83048) | 14286 x 3401 |
| vert | (11143, 83060) | 10572 x 3377 |
| horz | (25358, 83048) | 14286 x 3401 |
| vert | (27215, 83060) | 10572 x 3377 |
| horz | (41430, 83048) | 33214 x 3401 |
| vert | (43287, 83060) | 29500 x 3377 |
| horz | (43287, 83694) | 29500 x 2428 |
| horz | (43287, 83694) | 13857 x 2428 |
| vert | (45144, 83706) | 10143 x 2404 |
| horz | (58930, 83694) | 13857 x 2428 |
| vert | (60787, 83706) | 10143 x 2404 |
| horz | (76429, 83048) | 14286 x 3401 |
| vert | (78286, 83060) | 10572 x 3377 |
| horz | (0, 86801) | 100000 x 5866 |
| vert | (7142, 86801) | 85716 x 5866 |
| vert | (0, 92961) | 100000 x 7039 |
| horz | (0, 92961) | 100000 x 1173 |
| vert | (3571, 92961) | 92858 x 1173 |
| horz | (3571, 92961) | 92858 x 586 |
| horz | (3571, 93547) | 92858 x 587 |
| horz | (0, 94134) | 100000 x 4693 |
| vert | (7143, 94134) | 85714 x 4693 |
| horz | (7143, 95308) | 85714 x 1760 |
| horz | (7143, 97350) | 85714 x 680 |
| horz | (0, 98827) | 100000 x 1173 |
| vert | (3571, 98827) | 92858 x 1173 |
| horz | (3571, 98827) | 92858 x 586 |
| horz | (3571, 99413) | 92858 x 587 |

---
## 8. Dashboard Text Content

### Hubbl Universe Unveiled Season 02

**[bold=true, fontcolor=#2ee2a0, fontsize=18]**
> Universe Unveiled: Season 2: Voice Patterns

**[bold=true, fontcolor=#d4d4d4, fontsize=14]**
> Welcome to Season 02 of the Hubbl Universe, where we navigate the deeper currents of Hubble's voice data. With three mesmerizing chapters ahead, we'll explore the rich tapestry of interactions that animate the Hubbl universe. Prepare to uncover the intricate dance of connectivity in this next chapter of discovery.

**[bold=true, fontcolor=#01013e, fontsize=14]**
> Voice Patterns: Mapping the Hubble Voice Remote's "Most Loved Buttons"

**[fontcolor=#01013e, fontsize=12]**
> Dive into the captivating universe of Hubbl's voice data, where we don't merely listen to what users say, but we follow their commands to their final destinations. This odyssey takes us beyond the voice, into the realm of touch and interaction with the Hubbl Voice Remote and our User Interface (UI). It's here, in the mapping of each command as press , that we uncover the true essence of user engagement, needs, desire, and usage patterns.

**[fontcolor=#01013e, fontsize=12]**
> Introducing our "Most Loved Buttons" visualization within a self-exploratory dashboard, designed to illuminate the intricate narrative of user interaction with the Hubbl Puck. This isn't just about identifying button preferences; it's an immersive dive into the user's daily rhythm, offering you the reins to navigate through the data. From the routine flick of the power button to the purposeful quest for new content or the comforting routine through the TV guide, every choice enriches the broader narrative of user habits and preferences.

**[fontcolor=#01013e, fontsize=12]**
> Our deep dive transcends conventional voice command analytics, uncovering the nuanced dimensions of user behavior across a 24-hour timeline. From uncovering new content to adjusting the evening's ambiance with volume controls, and maneuvering through the UI, our analysis captures the essence of daily user engagement. By aligning these insights with Hubbl's offerings, we highlight not just the popular but also the absent, the desired, and the possible enhancements to the Hubbl experience.

**[fontcolor=#01013e, fontsize=12]**
> Join us on this self-guided exploration, where every interaction, whether a button press or a spoken word, contributes to the evolving narrative of user needs. This dashboard is more than a tool for product refinement; it's a canvas for crafting an experience that resonates deeply with users' lifestyles, making every Hubbl interaction not just intuitive but a seamless part of their everyday life.

**[fontalignment=1, fontcolor=#01013c]**
> Prepare to Explore the Universe of Hubbl's Voice Data

**[default]**
> 1. Select Your Preferred Device

**[default]**
> 2. Choose Date Range: Start:

**[default]**
> End

**[default]**
> Color Legend

**[default]**
> Low  =   Green

**[fontalignment=2]**
> High = Red

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Most Loved Buttons

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=12]**
> Is the Home Button the Unrivaled Champion of First Command?

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Power

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Home

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Quick

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=12]**
> Speed Dial Showdown: Is Netflix Leading the Race Against Kayo and BINGE?

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Kayo

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> BINGE

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Netflix

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=12]**
> Sound Choices: Unveiling Peak Times for Volume Up, Down, and Mute

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> – What's the Trend?

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Mute

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Down

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=12]**
> Scene Selectors: Forward, Rewind, or Play – Which Button Steals the Show?

**[fontalignment=1, fontcolor=#333a43, fontsize=7]**
> Play & Pause

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Forward

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Rewind

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Digit by Digit: Tale of 1, 0, and 9 – Are Viewers Keying Their Way to 'Channel 9 Metro' ?

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=10]**
> Voice-Activated TV <Rankings>

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=10]**
> The Prime Time Channel Standings

**[bold=true, fontcolor=#898989, fontsize=8]**
> 🠔 Choose Channel Name

**[fontcolor=#01013e, fontsize=8]**
> Who's Seizing the Crown? The 20:00-22:00 Prime Time Slot's Top Contender Unveiled

**[bold=true, fontcolor=#898989, fontsize=8]**
> 🠔 Prime #Rank

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=14]**
> UI Maneuvers: Navigating from Home to Settings – But How?

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=11]**
> Beyond Home: How Do Users Shift from Settings to TV Guide &  Watchlist?

**[fontalignment=1, fontcolor=#333a43, fontsize=7]**
> Settings

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> TV Guide

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[fontalignment=1, fontcolor=#333a43, fontsize=8]**
> Watchlist

**[fontcolor=#b4b4b4, fontsize=8]**
> time:

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> What's the Secret to Captivating the YouTube Audience with Your Ads?

**[fontcolor=#898989, fontsize=7]**
> 🠗 Tap 'Prime'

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

**[bold=true, fontalignment=1, fontcolor=#000000, fontsize=12]**
> Voice Insight Treasure Hunt: Uncover Hidden Gems with Deep Analysis

**[default]**
> - Pick a Command Category  
- Choose a Specific Word
- Start Unveiling Insights

**[fontcolor=#000000]**
> . Select Your Preferred Device

**[fontcolor=#000000]**
> Choose Date Range: Start date

**[fontalignment=2, fontcolor=#000000]**
> End date

**[fontcolor=#000000]**
> Pick a Command Category

**[fontcolor=#000000]**
> 4. Choose a Specific Word

**[fontcolor=#000000, fontsize=8]**
> What-If Analysis: Active Users vs. New Users

**[fontcolor=#000000]**
> Discover the Voice Command's 24-Hour Rhythm

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=20]**
> Closing Season 02: The Saga Continues in Season 3

**[bold=true, fontcolor=#01013c, fontsize=14]**
> As we conclude Season 02, the narrative deepens, beckoning us to explore uncharted data territories. "Season 3" awaits with richer insights and more complex user stories, promising to unravel the intricate tapestry of Hubbl interactions further.

**[bold=true, fontalignment=1, fontcolor=#2ee2a0, fontsize=18]**
> "Season 3 of the Hubbl Chronicles" Coming Soon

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
> The End: Season 1

**[bold=true, fontcolor=#01013e, fontsize=16]**
> Season 1's final credits roll, but the plot thickens. In the shadows of our data, mysteries linger, hinting at untold stories.

---
## 9. Stories

*No stories found.*

---
## 10. Actions & Interactivity

### VOICE CATEGORY FILTER
- **Activation:** on-select
- **Command:** `tsc:tsl-filter`
- **Source:** dashboard=Hubbl Universe Unveiled Season 02, worksheet=VOICE CATEGORY, type=sheet
- **Command Parameters:**
  - `exclude`: VOICE CATEGORY,Channels Name Race,Home Lolipops,Play & Pause,Binge,Binge Lolipops,Home,F & Rewind & Pause,Forward,Forward Lolipops,Volume Down,QuickS,...
  - `special-fields`: all
  - `target`: Hubbl Universe Unveiled Season 02

### Remove Highlight
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:tsl-filter`
- **Source:** dashboard=Hubbl Universe Unveiled Season 02, worksheet=VOICE COMMANDS, type=sheet
- **Command Parameters:**
  - `target`: VOICE COMMANDS
- **Field Links:**
  - **Remove Highlight**
  - Expression: `tsl:VOICE%20COMMANDS?%5Bsqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8%5D.%5BCalculation_731834974357807105%5D~s0=<[sqlproxy.01zf0zf1x1ag811dtbz0h1o59tj8].[Cal...`

### Highlight Line
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 02, worksheet=VOICE COMMANDS, type=sheet
- **Command Parameters:**
  - `exclude`: VOICE CATEGORY,Channels Name Race,Home Lolipops,Play & Pause,Binge,Binge Lolipops,Home,F & Rewind & Pause,Forward,Forward Lolipops,Volume Down,QuickS,...
  - `field-captions`: Transcription
  - `target`: Hubbl Universe Unveiled Season 02

### Highlight Brand
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 1, type=sheet
- **Command Parameters:**
  - `exclude`: 010 PARAMOUNT ENDS,012 KAYO DAY ,07 NETFLIX ENDS,010 PARAMOUNT DAY,TV channel Day, Streaming App Saga,013 BINGE DAY,01 YOUTUBE DAY,011 FOR ADVERTISER,...
  - `field-captions`: Streaming App Brands
  - `target`: Hubbl Universe Unveiled Season 1
- **Excluded Sheets (52):** 013 BINGE DAY, 01 YOUTUBE DAY, 010 PARAMOUNT ENDS, 012 KAYO DAY , 07 NETFLIX ENDS, 010 PARAMOUNT DAY, 03 YOUTUBEKIDS DAY, 013 BINGE ENDS, 011 FOR ADVERTISER, 012 KAYO ENDS
  ... and 42 more

---
## 11. Images & Assets

| # | Image Path | Position (x,y) | Size (w x h) |
|---|-----------|---------------|--------------|
| 1 | `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1442 |
| 2 | `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1442 |
| 3 | `Image/Hubbl_Diamond.png` | (7143, 1442) | 14285 x 865 |
| 4 | `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 5394) | 3571 x 1442 |
| 5 | `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 5394) | 3571 x 1442 |
| 6 | `Image/Andy.png` | (83572, 13613) | 3571 x 635 |
| 7 | `Image/Andy.png` | (84857, 47131) | 3571 x 749 |
| 8 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 66830) | 3571 x 1442 |
| 9 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 66830) | 3571 x 1442 |
| 10 | `Image/Andy.png` | (84857, 69772) | 3571 x 749 |
| 11 | `Image/Hamish PNG (1).png` | (69645, 80039) | 3571 x 839 |
| 12 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 91347) | 3571 x 1442 |
| 13 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 91347) | 3571 x 1442 |
| 14 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 98558) | 3571 x 1442 |
| 15 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 98558) | 3571 x 1442 |
| 16 | `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1173 |
| 17 | `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1173 |
| 18 | `Image/Hubbl_Diamond.png` | (7143, 1173) | 14285 x 704 |
| 19 | `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 4387) | 3571 x 1173 |
| 20 | `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 4387) | 3571 x 1173 |
| 21 | `Image/Andy.png` | (86142, 11668) | 3571 x 587 |
| 22 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 41342) | 3571 x 1173 |
| 23 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 41342) | 3571 x 1173 |
| 24 | `Image/Hamish PNG (1).png` | (68357, 53179) | 3571 x 704 |
| 25 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 64219) | 3571 x 1173 |
| 26 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 64219) | 3571 x 1173 |
| 27 | `Image/Andy.png` | (68357, 81921) | 3571 x 704 |
| 28 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 92961) | 3571 x 1173 |
| 29 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 92961) | 3571 x 1173 |
| 30 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 98827) | 3571 x 1173 |
| 31 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 98827) | 3571 x 1173 |


---
## 12. Extracted Files

| File | Size | Type |
|------|------|------|
| `Hubbl Universe Season 01 - 02 Production Finall.twb` | 5.2 MB | .twb |
| `Image\02 plot.png` | 2.2 KB | .png |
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
| `Image\S01.png` | 3.3 KB | .png |
| `Image\S012.png` | 3.4 KB | .png |
| `Image\S02.png` | 3.4 KB | .png |
| `Image\S02W.png` | 3.5 KB | .png |
| `Image\hubbl_Remote_Small.png` | 66.4 KB | .png |
| `Image\hubbl_Remote_outlined.png` | 15.9 KB | .png |


---
## 13. Folder Context (Other Project Files)

| File | Size | Type |
|------|------|------|
| `Hubbl Universe Season 02 (DEV) BETA Finall.twbx` | 986.6 KB | .twbx |
| `Hubbl Universe Season 02 (DEV).twbx` | 986.6 KB | .twbx |
| `Hubbl Universe Season 02 Production (DEV).twbx` | 7.1 MB | .twbx |
| `Hubbl Universe Season 02 Production 2 (DEV).twbx` | 680.0 KB | .twbx |
| `Hubbl Universe Unveiled (Finall).twbx` | 1.3 MB | .twbx |


---
## 14. CSV/Data File Analysis

*No CSV/Excel files found in project folder.*

---
## 15. Recreation Checklist

To recreate this project from scratch:

1. **Create 36 parameters** (see Section 4)
2. **Import 2 custom color palettes** (see Section 3)
3. **Create 182 calculated fields** (see Section 5)
4. **Build 96 worksheets** (see Section 6)
5. **Import 31 images/assets** (see Section 11)
6. **Assemble 2 dashboard(s)** following layout (see Section 7)
7. **Configure 4 actions** (see Section 10)
8. **Add dashboard text content** (see Section 8)
9. **Test parameter interactivity and zone visibility**


---
*Generated by Tableau Analyzer on 2026-03-31 16:13*
*Source: `Hubbl Universe Season 01 - 02 Production Finall.twbx`*