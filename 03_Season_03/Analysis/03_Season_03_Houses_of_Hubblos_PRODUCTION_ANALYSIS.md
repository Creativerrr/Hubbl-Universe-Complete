# Tableau Deep Analysis: 02 Hubbl Universe_ Season 03 The Houses of Hubblos 6.9 PRODUCTION (DEV).twbx
## Complete Project Blueprint for AI Recreation

**Source File:** `C:\Users\batdorjb\Downloads\Hubbl_Universe_Complete\03_Season_03\Original_Tableau_Files\02 Hubbl Universe_ Season 03 The Houses of Hubblos 6.9 PRODUCTION (DEV).twbx`
**Tableau Version:** 2023.3.1 (20233.23.1227.1336)
**Platform:** win
**Server:** `https://prod.mytableau.foxtel.com.au`
**Site:** Hubbl
**Path:** /t/Hubbl/workbooks/02HubblUniverseSeason03TheHousesofHubblosDEV
**Analysis Date:** 2026-03-31 16:13
**Worksheets:** 47 | **Dashboards:** 1 | **Calculated Fields:** 368 | **Parameters:** 55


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

### Component Summary
| Component | Count |
|-----------|-------|
| Datasources | 52 |
| Parameters | 55 |
| Calculated Fields | 368 |
| Worksheets | 47 |
| Dashboards | 1 |
| Stories | 0 |
| Actions | 8 |
| Images | 27 |


---
## 2. Data Sources & SQL

### 2.1 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:** true | **Has Connection:** 

#### Tables
- `[sqlproxy]` (name: sqlproxy)

#### Columns (from metadata)
| Remote Name | Local Name | Type |
|-------------|------------|------|
| Calculation_5684879741228298245 | [Calculation_5684879741228298245] | boolean |
| brand | [brand] | string |
| device_firmware_version | [device_firmware_version] | string |
| device_id | [device_id] | string |
| device_mac_address | [device_mac_address] | string |
| device_make | [device_make] | string |
| device_model | [device_model] | string |
| device_partner | [device_partner] | string |
| device_postal_code | [device_postal_code] | string |
| device_receiver_id | [device_receiver_id] | string |
| device_type | [device_type] | string |
| martian_id | [martian_id] | string |
| os_version | [os_version] | string |
| sitting_session_id | [sitting_session_id] | string |
| sitting_start_date | [sitting_start_date] | date |
| sitting_start_tstp | [sitting_start_tstp] | datetime |
| stitting_end_tstp | [stitting_end_tstp] | datetime |

#### Groups / Sets
- **Action (Brand)** [[Action (Brand)]]: [function=crossjoin], [function=level-members]
- **Action (Customer Group (Most Recent Period) (Sitting Duration) (%age))** [[Action (Customer Group (Most Recent Period) (Sitting Duration) (%age))]]: [function=crossjoin], [function=level-members]
- **Action (Customer Group,Customer Favourite Brand (Most Recent Period))** [[Action (Customer Group,Customer Favourite Brand (Most Recent Period))]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Customer Group,Customer Favourite Brand Group (Most Recent Period))** [[Action (Customer Group,Customer Favourite Brand Group (Most Recent Period))]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Frequency Group,Recency Group)** [[Action (Frequency Group,Recency Group)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Product Name)** [[Action (Product Name)]]: [function=crossjoin], [function=level-members]
- **Action (Refresh Button)** [[Action (Refresh Button)]]: [function=crossjoin], [function=level-members]
- **Action (Sale Source (Clean))** [[Action (Sale Source (Clean))]]: [function=crossjoin], [function=level-members]
- **Customers with 3 Applications** [[Customers with 3 Applications]]: [function=filter], [function=level-members]
- **New Top 1k customers 8/19** [[Martian Id Set 2]]: [function=union], "auth0|5be41d946294c46562088fda", [function=member], "auth0|5be528581a9f59480888d42e", [function=member], "auth0|5be576a1a8cd6135ccd9c0cb", [function=member], "auth0|5be7d0dc46c5cd3a9460927a", [function=member], "auth0|5be7d3bc97822d406ff95bf4"... (+1991 more)
- **Top 1K Martian Id Set** [[Martian Id Set]]: [function=union], "auth0|5be41d946294c46562088fda", [function=member], "auth0|5be528581a9f59480888d42e", [function=member], "auth0|5be576a1a8cd6135ccd9c0cb", [function=member], "auth0|5bee63709231953004d347f7", [function=member], "auth0|5befca873f2b08147926925f"... (+1991 more)


### 2.2 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:** true | **Has Connection:** 

#### Tables
- `[sqlproxy]` (name: sqlproxy)

#### Columns (from metadata)
| Remote Name | Local Name | Type |
|-------------|------------|------|
| asset_id | [asset_id] | integer |
| asset_stream_id | [asset_stream_id] | string |
| asset_title | [asset_title] | string |
| brand | [brand] | string |
| contracted_resolution | [contracted_resolution] | string |
| country_code | [country_code] | string |
| dashboard_status | [dashboard_status] | string |
| device_name | [device_name] | string |
| device_type | [device_type] | string |
| device_type_group | [device_type_group] | string |
| device_vendor | [device_vendor] | string |
| distributor | [distributor] | string |
| episode_number | [episode_number] | integer |
| kayo_fixture_id | [kayo_fixture_id] | integer |
| martian_id | [martian_id] | string |
| os | [os] | string |
| player | [player] | string |
| product_custom | [product_custom] | string |
| profile_id | [profile_id] | string |
| season_number | [season_number] | integer |
| series_title | [series_title] | string |
| session_id | [session_id] | string |
| stream_asset_class | [stream_asset_class] | string |
| stream_asset_type | [stream_asset_type] | string |
| stream_asset_type_group | [stream_asset_type_group] | string |
| stream_partner_code | [stream_partner_code] | string |
| stream_series | [stream_series] | string |
| stream_start_date | [stream_start_date] | date |
| stream_start_tstp | [stream_start_tstp] | datetime |
| stream_title | [stream_title] | string |
| stream_viewer_id | [stream_viewer_id] | string |
| subscription_name | [subscription_name] | string |
| user_type | [user_type] | string |
| vimond_asset_id | [vimond_asset_id] | integer |
| vimond_category_id | [vimond_category_id] | integer |

#### Groups / Sets
- **Action (Asset Stream Id)** [[Action (Asset Stream Id)]]: [function=crossjoin], [function=level-members]
- **Action (Asset Stream Id,Brand,Stream Asset Class,DAY(Stream Start Date),WEEKDAY(Stream Start Date),WEEK(Stream Start Date))** [[Action (Asset Stream Id,Brand,Stream Asset Class,DAY(Stream Start Date),WEEKDAY(Stream Start Date),WEEK(Stream Start Date))]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Asset Stream Id,Brand,Stream Asset Class,WEEKDAY(Stream Start Date),WEEK(Stream Start Date))** [[Action (Asset Stream Id,Brand,Stream Asset Class,WEEKDAY(Stream Start Date),WEEK(Stream Start Date))]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members], [function=level-members], [function=level-members]
- **Action (Asset Stream Id,Series Title)** [[Action (Asset Stream Id,Series Title)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Asset Stream Id,Stream Asset Class)** [[Action (Asset Stream Id,Stream Asset Class)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Brand,Stream Asset Class,YEAR(Stream Start Date))** [[Action (Brand,Stream Asset Class,YEAR(Stream Start Date))]]: [function=crossjoin], [function=level-members], [function=level-members], [function=level-members]
- **** [[Inclusions (DAY(Stream Start Date),Stream Asset Class)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **kayo set test** [[Set 2]]: [function=union], "auth0|5be6120d01233e518c76fb4d", [function=member], "auth0|5bf50e8e73d3e03d79555984", [function=member], "auth0|5bf51937fbf5da2e7591ad3f", [function=member], "auth0|5bf53b57c31c3b3807226c3f", [function=member], "auth0|5bf7ae208a7cdb26e23b5032"... (+683 more)


### 2.3 Top 1K nodes+
- **Internal Name:** `federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)`
- **Inline:** true | **Has Connection:** 

#### Connections
- **Type:** textscan
  - File: `nodes.csv`

#### Tables
- `[nodes#csv]` (name: nodes.csv)
- `[links#csv]` (name: links.csv)
- `[links#csv]` (name: links.csv)
- `[nodes#csv]` (name: nodes.csv)

#### Columns (from metadata)
| Remote Name | Local Name | Type |
|-------------|------------|------|
| id | [id] | string |
| Houses | [Houses] | integer |
| Rank | [Rank] | integer |
| Loyal House | [Loyal House] | string |
| index | [index] | integer |
| x | [x] | real |
| y | [y] | real |
| vy | [vy] | real |
| vx | [vx] | real |
| size | [size] | integer |
| index | [index (links.csv)] | integer |
| id | [id (links.csv)] | string |
| x | [x (links.csv)] | real |
| y | [y (links.csv)] | real |
| type | [type] | string |

#### Groups / Sets
- **TOP 100 Id Set** [[Id Set]]: [function=union], "ABC", [function=member], "Apple Tv", [function=member], "auth0|5be41d946294c46562088fda", [function=member], "auth0|5bf8e97ba63f0244d38f3cf9", [function=member], "auth0|5c7717919b54db2dadae21c8"... (+225 more)
- **TOP 10 Id Set** [[TOP 100 Id Set (copy 2)]]: [function=union], "ABC", [function=member], "Apple Tv", [function=member], "auth0|5ecb2c1cc699200cd3e90889", [function=member], "auth0|5f6e3a6ebce436006a730368", [function=member], "auth0|5fdf0dd9f3e187006f9d90a2"... (+43 more)
- **TOP 100 Id Set only** [[TOP 100 Id Set (copy)]]: [function=union], "auth0|5be41d946294c46562088fda", [function=member], "auth0|5bf8e97ba63f0244d38f3cf9", [function=member], "auth0|5c7717919b54db2dadae21c8", [function=member], "auth0|5c7a23f09b54db2dadae66b5", [function=member], "auth0|5c84fa4ea17ba2505a9c0e9e"... (+191 more)


### 2.4 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.5 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.6 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.7 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.8 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.9 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.10 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.11 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.12 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.13 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.14 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.15 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.16 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.17 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.18 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.19 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.20 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.21 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.22 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.23 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.24 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.25 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.26 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.27 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.28 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.29 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.30 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.31 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.32 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.33 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.34 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.35 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.36 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.37 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.38 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.39 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.40 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.41 Tableau Asset Stream Summary (30 Weeks)
- **Internal Name:** `sqlproxy.1v07an4178dn7a1019nmg06mkdxc`
- **Inline:**  | **Has Connection:** 


### 2.42 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.43 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.44 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.45 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.46 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.47 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.48 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.49 App Usage Details (Last 8 Months)
- **Internal Name:** `sqlproxy.1z0l0150hqpblq1665wn51st176n`
- **Inline:**  | **Has Connection:** 


### 2.50 Top 1K nodes+
- **Internal Name:** `federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)`
- **Inline:**  | **Has Connection:** 


### 2.51 Top 1K nodes+
- **Internal Name:** `federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)`
- **Inline:**  | **Has Connection:** 


### 2.52 Top 1K nodes+
- **Internal Name:** `federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)`
- **Inline:**  | **Has Connection:** 


---
## 3. Color Palettes

### Hubbl Blue to Green
- **Type:** ordered-sequential | **Custom:** true
- **Colors (20):**
```
  #1203ba, #002acd, #003fde, #0050eb, #005ef5, #006cfd, #0078ff, #0084ff
  #008fff, #009aff, #00a5f9, #00aff3, #00b9eb, #00c3e2, #00ccd9, #00d6d0
  #00dfc7, #00e8be, #00f0b6, #2af8b0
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
| 1 | **S5.App1** | `[Application 1 (copy) (copy)_511158602920865809]` | string | "Binge" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 2 | **Application 3** | `[Application 1 (copy) (copy)_929148943113916452]` | string | "Channel 7 Group" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 3 | **S4.App1** | `[Application 1 (copy)_511158602920685584]` | string | "Channel 7 Group" (Channel 7) | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group" = Channel 7; "Channel 9 Group" = C... |
| 4 | **S3.App1** | `[Application 1 (copy)_511158602932961324]` | string | "Disney" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 5 | **Application 2** | `[Application 1 (copy)_929148943113908259]` | string | "Apple Tv" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 6 | **S5.App2** | `[Application 2 (copy) (copy)_511158602920865810]` | string | "Kayo" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 7 | **S4.App2** | `[Application 2 (copy)_511158602920685583]` | string | "Flash" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group" = Channel 7; "Channel 9 Group" = C... |
| 8 | **S3.App2** | `[Application 2 (copy)_511158602932961323]` | string | "Binge" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 9 | **S5.App3** | `[Application 3 (copy) (copy)_511158602920865811]` | string | "Flash" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 10 | **S4.App3** | `[Application 3 (copy)_511158602920685582]` | string | "Disney" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group" = Channel 7; "Channel 9 Group" = C... |
| 11 | **S3.App3** | `[Application 3 (copy)_511158602932961322]` | string | "Kayo" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 12 | **Application Group Calc** | `[Application Group (copy)_217298725824434176]` | string | "All" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 13 | **Top N Citizens S3 ** | `[Binge Top N Series Title S3 (copy)_904660627464331275]` | integer | 20 | range | min=5, max=20, step=5 |
| 14 | **Date Granularity S3** | `[Date Granularity (copy)_883831477289508864]` | string | "Daily" | list | "Daily"; "Weekly"; "Monthly" |
| 15 | **End Date for TV ADV** | `[End Date for TV (copy)_1177691311264149527]` | date | #2024-04-09# | any | any |
| 16 | **End Date for S3 THE SIGHT** | `[End Date for TV ADV (copy)_1434396527230488578]` | date | #2024-08-19# | any | any |
| 17 | **ID** | `[Handle (Source) Parameter]` | string | "" | any | any |
| 18 | **Application Group** | `[Parameter 1 1]` | string | "All" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 19 | **Custom Date?** | `[Parameter 1 2 1]` | string | "No" | list | "No"; "Yes" |
| 20 | **Brand 1** | `[Parameter 1 2]` | string | "All" | list | "Binge"; "Kayo"; "All" |
| 21 | **Daily Comparison 1** | `[Parameter 1 3 1]` | string | "Prior Day" | list | "Prior Day"; "SDLW" |
| 22 | **Daily Comparison 2** | `[Parameter 1 3 2]` | string | "Prior Day" | list | "Prior Day"; "SDLW" |
| 23 | **Date Granularity** | `[Parameter 1 3]` | string | "Daily" | list | "Daily"; "Weekly"; "Monthly" |
| 24 | **Hubbl Heroes** | `[Parameter 1 4]` | real | 0.75 | any | any |
| 25 | **p.STREAMING APP SWAP** | `[Parameter 1 5]` | string | "STC YOUTUBE" (tenure) | list | "STC BINGE" = provider type; "STC KAYO" = asset type; "STC LIFESTYLE" = title; "... |
| 26 | **Start Date for S3 THE INTRO** | `[Parameter 10]` | date | #2024-03-04# | any | any |
| 27 | **End Date for S3 THE INTRO** | `[Parameter 11]` | date | #2024-08-19# | any | any |
| 28 | **Top ** | `[Parameter 12]` | integer | 10 | list | 10; 100; 1000 |
| 29 | **TOTAL CUSTOMERS for S3 THE INTRO** | `[Parameter 13]` | real | 53383.0 | any | any |
| 30 | **THE SIGHT ID PARAMETER ** | `[Parameter 14]` | string | "auth0|6014a976b68af9006a1e0ca... | any | any |
| 31 | **p.Top N & N** | `[Parameter 15]` | string | "STC BINGE & KAYO" (BINGE & KA... | list | "STC BINGE & KAYO" = BINGE & KAYO; "STC FLASH & LIFESTYLE" = FLASH & LIFESTYLE |
| 32 | **THE CITIZENS PARAMETER** | `[Parameter 16]` | string | "STC NOCITIZENS" (SHOW THE CIT... | list | "STC NOCITIZENS" = SHOW THE CITIZENS; "STC CITIZENS" = HIDE THE CITIZENS |
| 33 | **S3 Network Top N Selection** | `[Parameter 17]` | string | "Top 10" | list | "Top 10"; "Top 100"; "Top 1000" |
| 34 | **Sort by Metric S3** | `[Parameter 19]` | string | "Play Duration Hours" | list | "Play Duration Hours"; "Number of Plays" |
| 35 | **Daily Comparison** | `[Parameter 1]` | string | "Yesterday" | list | "Yesterday"; "SDLW" |
| 36 | **Compare To** | `[Parameter 2 1]` | string | "1" (Yesterday) | list | "1" = Yesterday; "2" = SDLW |
| 37 | **Date Granularity 1** | `[Parameter 2 2 1]` | string | "Monthly" | list | "Daily"; "Weekly"; "Monthly"; "YTD" |
| 38 | **Trend Chart Granularity** | `[Parameter 2 2]` | string | "Weekly" | list | "Daily"; "Weekly"; "Monthly"; "YTD" |
| 39 | **Weekly Comparison** | `[Parameter 2]` | string | "Prior Week" | list | "Prior Week" |
| 40 | **Date Bin** | `[Parameter 3 1]` | string | "10" (10 Minutes) | list | "5" = 5 Minutes; "10" = 10 Minutes; "30" = 30 Minutes |
| 41 | **Date Selector** | `[Parameter 3]` | date | #2023-02-18# | any | any |
| 42 | **Hubbl Horizoners** | `[Parameter 4 1]` | real | 0.6 | any | any |
| 43 | **Monthly Comparison** | `[Parameter 4]` | string | "Prior Month" | list | "Prior Month" |
| 44 | **# of Columns** | `[Parameter 5]` | integer | 8 | any | any |
| 45 | **Hubbl Harminozers** | `[Parameter 6]` | real | 0.5 | any | any |
| 46 | **# of Rows** | `[Parameter 7]` | integer | 2 | any | any |
| 47 | **% of Streaming Hours Input** | `[Parameter 8]` | real | 0.8 | any | any |
| 48 | **Application 1** | `[Parameter 9]` | string | "Binge" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 49 | **S4.App4** | `[S4.App3 (copy)_511158602921807892]` | string | "Apple Tv" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group" = Channel 7; "Channel 9 Group" = C... |
| 50 | **S5.App4** | `[S5.App3 (copy)_511158602922057749]` | string | "Lifestyle" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 51 | **S5.App5** | `[S5.App4 (copy)_511158602922127382]` | string | "Youtube" | list | "ABC"; "Apple Tv"; "Binge"; "Channel 7 Group"; "Channel 9 Group"; "Channel 10 Gr... |
| 52 | **Start Date for TV ADV** | `[Start Date for TV (copy)_1177691311264059414]` | date | #2024-03-04# | any | any |
| 53 | **Start Date for S3 THE SIGHT** | `[Start Date for TV ADV (copy)_1434396527230349313]` | date | #2024-06-11# | any | any |
| 54 | **Top N Series Title S3** | `[Top N Asset Classes (copy)_55169146041806859]` | integer | 10 | range | min=5, max=20, step=5 |
| 55 | **p.THE NOBLE HOUSES SWAP** | `[p.STREAMING APP SWAP (copy)_1536008995235618818]` | string | "STC GOLDHOUSES" (The Paid Nob... | list | "STC GOLDHOUSES" = The Paid Noble Houses; "STC FREEHOUSES" = The Free Noble Hous... |

### Parameter Details

**S5.App1** (`[Application 1 (copy) (copy)_511158602920865809]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"` -> **Stan**

**Application 3** (`[Application 1 (copy) (copy)_929148943113916452]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Other"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`

**S4.App1** (`[Application 1 (copy)_511158602920685584]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"` -> **Channel 7**
  - `"Channel 9 Group"` -> **Channel 9**
  - `"Channel 10 Group"` -> **Channel 10**
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Stan"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`

**S3.App1** (`[Application 1 (copy)_511158602932961324]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Other"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`

**Application 2** (`[Application 1 (copy)_929148943113908259]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Other"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`

**S5.App2** (`[Application 2 (copy) (copy)_511158602920865810]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"`

**S4.App2** (`[Application 2 (copy)_511158602920685583]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"` -> **Channel 7**
  - `"Channel 9 Group"` -> **Channel 9**
  - `"Channel 10 Group"` -> **Channel 10**
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"`

**S3.App2** (`[Application 2 (copy)_511158602932961323]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Other"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`

**S5.App3** (`[Application 3 (copy) (copy)_511158602920865811]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"`

**S4.App3** (`[Application 3 (copy)_511158602920685582]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"` -> **Channel 7**
  - `"Channel 9 Group"` -> **Channel 9**
  - `"Channel 10 Group"` -> **Channel 10**
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"`

**S3.App3** (`[Application 3 (copy)_511158602932961322]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Other"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`

**Application Group Calc** (`[Application Group (copy)_217298725824434176]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle & Real.Life"`
  - `"Netflix"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`
  - `"Other"`
  - `"All"`

**Date Granularity S3** (`[Date Granularity (copy)_883831477289508864]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**Application Group** (`[Parameter 1 1]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle & Real.Life"`
  - `"Netflix"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`
  - `"Other"`
  - `"All"`

**Custom Date?** (`[Parameter 1 2 1]`)
  - `"No"`
  - `"Yes"`

**Brand 1** (`[Parameter 1 2]`)
  - `"Binge"`
  - `"Kayo"`
  - `"All"`

**Daily Comparison 1** (`[Parameter 1 3 1]`)
  - `"Prior Day"`
  - `"SDLW"`

**Daily Comparison 2** (`[Parameter 1 3 2]`)
  - `"Prior Day"`
  - `"SDLW"`

**Date Granularity** (`[Parameter 1 3]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**p.STREAMING APP SWAP** (`[Parameter 1 5]`)
  - `"STC BINGE"` -> **provider type**
  - `"STC KAYO"` -> **asset type**
  - `"STC LIFESTYLE"` -> **title**
  - `"STC FLASH"` -> **genre**
  - `"STC YOUTUBE"` -> **tenure**
  - `"STC YOUTUBEKIDS"` -> **viewing format**
  - `"STC NETFLIX"` -> **frequency**
  - `"STC PRIMEVIDEO"` -> **SVOD holdings**

**Top ** (`[Parameter 12]`)
  - `10`
  - `100`
  - `1000`

**p.Top N & N** (`[Parameter 15]`)
  - `"STC BINGE & KAYO"` -> **BINGE & KAYO**
  - `"STC FLASH & LIFESTYLE"` -> **FLASH & LIFESTYLE**

**THE CITIZENS PARAMETER** (`[Parameter 16]`)
  - `"STC NOCITIZENS"` -> **SHOW THE CITIZENS**
  - `"STC CITIZENS"` -> **HIDE THE CITIZENS**

**S3 Network Top N Selection** (`[Parameter 17]`)
  - `"Top 10"`
  - `"Top 100"`
  - `"Top 1000"`

**Sort by Metric S3** (`[Parameter 19]`)
  - `"Play Duration Hours"`
  - `"Number of Plays"`

**Daily Comparison** (`[Parameter 1]`)
  - `"Yesterday"`
  - `"SDLW"`

**Compare To** (`[Parameter 2 1]`)
  - `"1"` -> **Yesterday**
  - `"2"` -> **SDLW**

**Date Granularity 1** (`[Parameter 2 2 1]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`
  - `"YTD"`

**Trend Chart Granularity** (`[Parameter 2 2]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`
  - `"YTD"`

**Weekly Comparison** (`[Parameter 2]`)
  - `"Prior Week"`

**Date Bin** (`[Parameter 3 1]`)
  - `"5"` -> **5 Minutes**
  - `"10"` -> **10 Minutes**
  - `"30"` -> **30 Minutes**

**Monthly Comparison** (`[Parameter 4]`)
  - `"Prior Month"`

**Application 1** (`[Parameter 9]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Other"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Youtube Kids"`

**S4.App4** (`[S4.App3 (copy)_511158602921807892]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"` -> **Channel 7**
  - `"Channel 9 Group"` -> **Channel 9**
  - `"Channel 10 Group"` -> **Channel 10**
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"`

**S5.App4** (`[S5.App3 (copy)_511158602922057749]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"`

**S5.App5** (`[S5.App4 (copy)_511158602922127382]`)
  - `"ABC"`
  - `"Apple Tv"`
  - `"Binge"`
  - `"Channel 7 Group"`
  - `"Channel 9 Group"`
  - `"Channel 10 Group"`
  - `"Disney"`
  - `"Flash"`
  - `"Kayo"`
  - `"Lifestyle"`
  - `"Netflix"`
  - `"Optussport"`
  - `"Prime Video"`
  - `"SBS"`
  - `"Youtube"`
  - `"Stan"`

**p.THE NOBLE HOUSES SWAP** (`[p.STREAMING APP SWAP (copy)_1536008995235618818]`)
  - `"STC GOLDHOUSES"` -> **The Paid Noble Houses**
  - `"STC FREEHOUSES"` -> **The Free Noble Houses**


---
## 5. Calculated Fields (All Formulas)

**Total: 368 calculated fields**

### Datasource: App Usage Details (Last 8 Months)

#### % of Streaming Hours Input
- **Internal Name:** `[Parameter 8]`
- **Type:** real (measure)
- **Formula Length:** 3 chars
```tableau
0.8
```

#### % of Using bundle
- **Internal Name:** `[Calculation_511158602882539528]`
- **Type:** real (measure)
- **Formula Length:** 109 chars
```tableau
[Calculation_906067995148365829]/SUM([Applications Groups Per Customer (Distinct) (copy)_920141741492146180])
```

#### % of Using Bundle S3
- **Internal Name:** `[% of Using Bundle S4 (copy)_511158602934722610]`
- **Type:** real (measure)
- **Formula Length:** 136 chars
```tableau
[Total Customers Using Bundle S4 (copy)_511158602934054960]/SUM([Applications Groups Per Customer (Distinct) (copy)_920141741492146180])
```

#### % of Using Bundle S4
- **Internal Name:** `[% of Using bundle (copy)_511158602924888092]`
- **Type:** real (measure)
- **Formula Length:** 133 chars
```tableau
[Total Customers Using Bundle (copy)_511158602924486683]/SUM([Applications Groups Per Customer (Distinct) (copy)_920141741492146180])
```

#### % of Using Bundle S5
- **Internal Name:** `[% of Using Bundle S4 (copy)_511158602931728423]`
- **Type:** real (measure)
- **Formula Length:** 136 chars
```tableau
[Total Customers Using Bundle S4 (copy)_511158602929782820]/SUM([Applications Groups Per Customer (Distinct) (copy)_920141741492146180])
```

#### % of Using Bundle S5 active
- **Internal Name:** `[% of Using Bundle S5 (copy)_1022035690586181632]`
- **Type:** real (measure)
- **Formula Length:** 93 chars
```tableau
[Total Customers Using Bundle S4 (copy)_511158602929782820]/[Calculation_3053862763989266432]
```

#### [Calculation1]
- **Internal Name:** `[Calculation1]`
- **Type:** real (measure)
- **Formula Length:** 76 chars
```tableau
[Calculation_3053862763989266432] / TOTAL([Calculation_3053862763989266432])
```

#### [Calculation2]
- **Internal Name:** `[Calculation2]`
- **Type:** real (measure)
- **Formula Length:** 76 chars
```tableau
[Calculation_3053862763989266432] / TOTAL([Calculation_3053862763989266432])
```

#### [Count of Customers Using Only Paid Apps]/SUM([Number of Cust...
- **Internal Name:** `[Calculation_1154047452174966789]`
- **Type:** real (measure)
- **Formula Length:** 143 chars
```tableau
[Count of Customers Using Only FTA Apps (copy)_304274494706876434]/SUM([Applications Groups Per Customer (Distinct) (copy)_920141741492146180])
```

#### Application 1
- **Internal Name:** `[Parameter 9]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Binge"
```

#### Application 2
- **Internal Name:** `[Application 1 (copy)_929148943113908259]`
- **Type:** string (measure)
- **Formula Length:** 10 chars
```tableau
"Apple Tv"
```

#### Application 3
- **Internal Name:** `[Application 1 (copy) (copy)_929148943113916452]`
- **Type:** string (measure)
- **Formula Length:** 17 chars
```tableau
"Channel 7 Group"
```

#### Application Category Calc
- **Internal Name:** `[Calculation_760545428355715073]`
- **Type:** string (dimension)
- **Formula Length:** 2777 chars
```tableau
//Application Category Calc
CASE [brand]
    WHEN "youtube" THEN "Application"
    WHEN "sbs" THEN "Application"
    WHEN "prime video" THEN "Application"
    WHEN "netflix" THEN "Application"
    WHEN "disney" THEN "Application"
    WHEN "apple tv" THEN "Application"
    WHEN "abc" THEN "Application"
    WHEN "10play" THEN "Application"
    WHEN "9now" THEN "Application"
    WHEN "7plus" THEN "Application"
    WHEN "youtube kids" THEN "Linear"
    WHEN "wwe" THEN "Linear"
    WHEN "usa today" THEN "Linear"
    WHEN "unknown" THEN "Linear"
    WHEN "universal" THEN "Linear"
    WHEN "uktv" THEN "Linear"
    WHEN "trt world" THEN "Linear"
    WHEN "tlc" THEN "Linear"
    WHEN "times now" THEN "Linear"
    WHEN "ticker news" THEN "Linear"
    WHEN "sleuth" THEN "Linear"
    WHEN "sky news" THEN "Linear"
    WHEN "showcase" THEN "Linear"
    WHEN "seven network" THEN "Linear"
    WHEN "sea today" THEN "Linear"
    WHEN "real.life" THEN "Linear"
    WHEN "racing.com (foxtel)" THEN "Linear"
    WHEN "optussport" THEN "Linear"
    WHEN "nine network" THEN "Linear"
    WHEN "nickelodeon" THEN "Linear"
    WHEN "nhk world" THEN "Linear"
    WHEN "newsmax" THEN "Linear"
    WHEN "network 10" THEN "Linear"
    WHEN "negativesyskeytestapp" THEN "Linear"
    WHEN "msnbc [australia]" THEN "Linear"
    WHEN "main event" THEN "Linear"
    WHEN "lmn" THEN "Linear"
    WHEN "lifestyle" THEN "Linear"
    WHEN "kayo" THEN "Linear"
    WHEN "investigation discovery" THEN "Linear"
    WHEN "ign" THEN "Linear"
    WHEN "i24" THEN "Linear"
    WHEN "history" THEN "Linear"
    WHEN "gb news" THEN "Linear"
    WHEN "france 24" THEN "Linear"
    WHEN "foxtel sports" THEN "Linear"
    WHEN "foxtel one" THEN "Linear"
    WHEN "fox8" THEN "Linear"
    WHEN "fox news" THEN "Linear"
    WHEN "flash" THEN "Linear"
    WHEN "et now" THEN "Linear"
    WHEN "espn" THEN "Linear"
    WHEN "dreamworks" THEN "Linear"
    WHEN "docos" THEN "Linear"
    WHEN "discovery" THEN "Linear"
    WHEN "crime & investigation network" THEN "Linear"
    WHEN "crime" THEN "Linear"
    WHEN "comedy" THEN "Linear"
    WHEN "cnn" THEN "Linear"
    WHEN "cnbc" THEN "Linear"
    WHEN "classics" THEN "Linear"
    WHEN "channel newsasia" THEN "Linear"
    WHEN "cgtn" THEN "Linear"
    WHEN "cartoon network" THEN "Linear"
    WHEN "boxsets" THEN "Linear"
    WHEN "boomerang" THEN "Linear"
    WHEN "bloomberg" THEN "Linear"
    WHEN "binge" THEN "Linear"
    WHEN "bbc" THEN "Linear"
    WHEN "ausbiz" THEN "Linear"
    WHEN "arena" THEN "Linear"
    WHEN "animal planet" THEN "Linear"
    WHEN "al jazeera english" THEN "Linear"
    WHEN "a&e" THEN "Linear"
    WHEN "stan" THEN "Application"
    WHEN "stan-local" THEN "Application"
    WHEN "optussport" THEN "Application"
    ELSE "Other"
END
```

#### Application Group
- **Internal Name:** `[Parameter 1 1]`
- **Type:** string (measure)
- **Formula Length:** 5 chars
```tableau
"All"
```

#### Application Group Calc
- **Internal Name:** `[Calculation_760545428354056192]`
- **Type:** string (dimension)
- **Formula Length:** 2597 chars
```tableau
//Application Group Calc
CASE [brand]
    WHEN "abc" THEN "ABC"
    WHEN "apple tv" THEN "Apple Tv"
    WHEN "wwe" THEN "Binge"
    WHEN "universal" THEN "Binge"
    WHEN "uktv" THEN "Binge"
    WHEN "tlc" THEN "Binge"
    WHEN "sleuth" THEN "Binge"
    WHEN "showcase" THEN "Binge"
    WHEN "investigation discovery" THEN "Binge"
    WHEN "history" THEN "Binge"
    WHEN "foxtel one" THEN "Binge"
    WHEN "fox8" THEN "Binge"
    WHEN "dreamworks" THEN "Binge"
    WHEN "docos" THEN "Binge"
    WHEN "discovery" THEN "Binge"
    WHEN "crime & investigation network" THEN "Binge"
    WHEN "crime" THEN "Binge"
    WHEN "comedy" THEN "Binge"
    WHEN "classics" THEN "Binge"
    WHEN "cartoon network" THEN "Binge"
    WHEN "boxsets" THEN "Binge"
    WHEN "boomerang" THEN "Binge"
    WHEN "binge" THEN "Binge"
    WHEN "bbc" THEN "Binge"
    WHEN "arena" THEN "Binge"
    WHEN "animal planet" THEN "Binge"
    WHEN "a&e" THEN "Binge"
    WHEN "seven network" THEN "Channel 7 Group"
    WHEN "7plus" THEN "Channel 7 Group"
    WHEN "nine network" THEN "Channel 9 Group"
    WHEN "9now" THEN "Channel 9 Group"
    WHEN "nickelodeon" THEN "Channel 10 Group"
    WHEN "network 10" THEN "Channel 10 Group"
    WHEN "10play" THEN "Channel 10 Group"
    WHEN "disney" THEN "Disney"
    WHEN "usa today" THEN "Flash"
    WHEN "trt world" THEN "Flash"
    WHEN "times now" THEN "Flash"
    WHEN "ticker news" THEN "Flash"
    WHEN "sky news" THEN "Flash"
    WHEN "sea today" THEN "Flash"
    WHEN "nhk world" THEN "Flash"
    WHEN "newsmax" THEN "Flash"
    WHEN "msnbc [australia]" THEN "Flash"
    WHEN "ign" THEN "Flash"
    WHEN "i24" THEN "Flash"
    WHEN "gb news" THEN "Flash"
    WHEN "france 24" THEN "Flash"
    WHEN "fox news" THEN "Flash"
    WHEN "flash" THEN "Flash"
    WHEN "et now" THEN "Flash"
    WHEN "cnn" THEN "Flash"
    WHEN "cnbc" THEN "Flash"
    WHEN "channel newsasia" THEN "Flash"
    WHEN "cgtn" THEN "Flash"
    WHEN "bloomberg" THEN "Flash"
    WHEN "ausbiz" THEN "Flash"
    WHEN "al jazeera english" THEN "Flash"
    WHEN "racing.com (foxtel)" THEN "Kayo"
    WHEN "main event" THEN "Kayo"
    WHEN "kayo" THEN "Kayo"
    WHEN "foxtel sports" THEN "Kayo"
    WHEN "espn" THEN "Kayo"
    WHEN "real.life" THEN "Lifestyle"
    WHEN "lifestyle" THEN "Lifestyle"
    WHEN "netflix" THEN "Netflix"
    WHEN "prime video" THEN "Prime Video"
    WHEN "sbs" THEN "SBS"
    WHEN "youtube" THEN "Youtube"
    WHEN "youtube kids" THEN "Youtube"
    WHEN "lmn" THEN "Lifestyle"
    WHEN "optussport" THEN "Optussport"
    WHEN "stan" THEN "Stan"
    WHEN "stan-local" THEN "Stan"
END
```

#### Application Group Calc
- **Internal Name:** `[Application Group (copy)_217298725824434176]`
- **Type:** string (measure)
- **Formula Length:** 5 chars
```tableau
"All"
```

#### Application Group Calc Customers
- **Internal Name:** `[Application Group Customers (copy)_1385138403869069320]`
- **Type:** integer (measure)
- **Formula Length:** 476 chars
```tableau
//Application Group Customers
//COUNTD(IF [Application Group] = [Parameters].[Application Group] THEN [Martian Id] END)
// This calculation counts the distinct customers who are associated with a particular application group, based on a parameter.

COUNTD(
    IF [Parameters].[Application Group (copy)_217298725824434176] = "All" OR [Calculation_760545428354056192] = [Parameters].[Application Group (copy)_217298725824434176] 
    THEN [martian_id] 
    ELSE NULL 
    END
)
```

#### Application Group Category Count
- **Internal Name:** `[Calculation_984599510886834189]`
- **Type:** string (measure)
- **Formula Length:** 140 chars
```tableau
IF COUNTD([Calculation_760545428355715073]) <=4 THEN 'Low'
ELSEIF COUNTD([Calculation_760545428355715073]) <=8 THEN 'Medium'
ELSE 'High'
END
```

#### Application Group Count
- **Internal Name:** `[Brand Count (copy)_984599510882664457]`
- **Type:** integer (measure)
- **Formula Length:** 39 chars
```tableau
COUNT([Calculation_760545428355715073])
```

#### Application Group Customers
- **Internal Name:** `[Calculation_3571847113529237504]`
- **Type:** integer (measure)
- **Formula Length:** 308 chars
```tableau
//Application Group Customers
//COUNTD(IF [Application Group] = [Parameters].[Application Group] THEN [Martian Id] END)
//Application Group Customers
COUNTD(
    IF [Parameters].[Parameter 1 1] = "All" OR [Brand (Clean) (group)] = [Parameters].[Parameter 1 1] 
    THEN [martian_id] 
    ELSE NULL 
    END
)
```

#### Application Group Customers % (Of Base)
- **Internal Name:** `[Calculation_3571847113529720834]`
- **Type:** real (measure)
- **Formula Length:** 228 chars
```tableau
//Application Group Customers % (Of Base)
//[Application Group Customers]/SUM([Total Customer by Date Trunc])

// Application Group Customers % (Of Base)
[Calculation_3571847113529237504] / SUM([Calculation_3571847113529511937])
```

#### Application Group Customers (Fixed)
- **Internal Name:** `[Application Group Customers (copy)_193373349612081156]`
- **Type:** integer (measure)
- **Formula Length:** 310 chars
```tableau
//Application Group Customers
//COUNTD(IF [Application Group] = [Parameters].[Application Group] THEN [Martian Id] END)
//Application Group Customers
{COUNTD(
    IF [Parameters].[Parameter 1 1] = "All" OR [Brand (Clean) (group)] = [Parameters].[Parameter 1 1] 
    THEN [martian_id] 
    ELSE NULL 
    END
)}
```

#### Application Group Parameter Filter
- **Internal Name:** `[Calculation_3571847113853181955]`
- **Type:** boolean (dimension)
- **Formula Length:** 224 chars
```tableau
//Application Group Parameter Filter
//[Application Group]=[Parameters].[Application Group]

//Application Group Parameter Filter
[Brand (Clean) (group)] = [Parameters].[Parameter 1 1]
OR [Parameters].[Parameter 1 1] = "All"
```

#### Application Group Parameter Tooltip
- **Internal Name:** `[Calculation_697213555078778882]`
- **Type:** string (dimension)
- **Formula Length:** 579 chars
```tableau
CASE [Parameters].[Parameter 1 1] 
    WHEN 'ABC' THEN 'ABC'
    WHEN 'Apple Tv' THEN 'Apple Tv'
    WHEN 'Binge' THEN 'Binge'
    WHEN 'Disney' THEN 'Disney'
    WHEN 'Channel 7 Group' THEN 'Channel 7'
    WHEN 'Channel 9 Group' THEN 'Channel 9'
    WHEN 'Channel 10 Group' THEN 'Channel 10'
    WHEN 'Kayo' THEN 'Kayo'
    WHEN 'Flash' THEN 'Flash'
    WHEN 'Netflix' THEN 'Netflix'
    WHEN 'Prime Video' THEN 'Prime Video'
    WHEN 'SBS' THEN 'SBS'
    WHEN 'Youtube' THEN 'Youtube'
    WHEN 'Youtube Kids' THEN 'Youtube Kids'
    WHEN 'Other' THEN 'Other'
    ELSE 'ALL'
END
```

#### Application Group Segmentation
- **Internal Name:** `[Calculation_1040894508872986624]`
- **Type:** string (dimension)
- **Formula Length:** 1101 chars
```tableau
//Application Group Segmentation
IF [Calculation_929148943073755154] = 1 THEN "1 Application"
ELSEIF [Calculation_929148943073755154] = 2 THEN "2 Applications"
ELSEIF [Calculation_929148943073755154] = 3 THEN "3 Applications"
ELSEIF [Calculation_929148943073755154] = 4 THEN "4 Applications"
ELSEIF [Calculation_929148943073755154] = 5 THEN "5 Applications"
ELSEIF [Calculation_929148943073755154] = 6 THEN "6 Applications"
ELSEIF [Calculation_929148943073755154] = 7 THEN "7 Applications"
ELSEIF [Calculation_929148943073755154] = 8 THEN "8 Applications"
ELSEIF [Calculation_929148943073755154] = 9 THEN "9 Applications"
ELSEIF [Calculation_929148943073755154] = 10 THEN "10 Applications"
ELSEIF [Calculation_929148943073755154] = 11 THEN "11 Applications"
ELSEIF [Calculation_929148943073755154] = 12 THEN "12 Applications"
ELSEIF [Calculation_929148943073755154] = 13 THEN "13 Applications"
ELSEIF [Calculation_929148943073755154] = 14 THEN "14 Applications"
ELSEIF [Calculation_929148943073755154] = 15 THEN "15 Applications"
ELSEIF [Calculation_929148943073755154] = 16 THEN "16 Applications"
END
```

#### Application Launch Type
- **Internal Name:** `[Calculation_395472387097305088]`
- **Type:** string (dimension)
- **Formula Length:** 655 chars
```tableau
//Application Launch type
CASE [Calculation_760545428354056192]
    WHEN "ABC" THEN "Application"
    WHEN "Apple Tv" THEN "Application"
    WHEN "Channel 7 Group" THEN "Application"
    WHEN "Channel 9 Group" THEN "Application"
    WHEN "Channel 10 Group" THEN "Application"
    WHEN "Disney" THEN "Application"
    WHEN "Flash" THEN "Linear"
    WHEN "Kayo" THEN "Linear"
    WHEN "Lifestyle" THEN "Linear"
    WHEN "Netflix" THEN "Application"
    WHEN "Prime Video" THEN "Application"
    WHEN "SBS" THEN "Application"
    WHEN "Youtube" THEN "Application"
    WHEN "Youtube Kids" THEN "Application"
    WHEN "Binge" THEN "Linear"
    ELSE "Other"
END
```

#### Application Name
- **Internal Name:** `[Calculation_2353271548781260810]`
- **Type:** string (dimension)
- **Formula Length:** 73 chars
```tableau
IF PROPER([brand]) = 'Foxtel Sports' THEN 'Kayo' ELSE PROPER([brand]) END
```

#### Application Type Calc
- **Internal Name:** `[Calculation_760545428357292034]`
- **Type:** string (dimension)
- **Formula Length:** 2482 chars
```tableau
//Old Application Type Calc
CASE [brand]
    WHEN "youtube kids" THEN "FTA"
    WHEN "youtube" THEN "FTA"
    WHEN "seven network" THEN "FTA"
    WHEN "sbs" THEN "FTA"
    WHEN "nine network" THEN "FTA"
    WHEN "nickelodeon" THEN "FTA"
    WHEN "network 10" THEN "FTA"
    WHEN "abc" THEN "FTA"
    WHEN "10play" THEN "FTA"
    WHEN "9now" THEN "FTA"
    WHEN "7plus" THEN "FTA"
    WHEN "wwe" THEN "Paid"
    WHEN "usa today" THEN "Paid"
    WHEN "universal" THEN "Paid"
    WHEN "uktv" THEN "Paid"
    WHEN "trt world" THEN "Paid"
    WHEN "tlc" THEN "Paid"
    WHEN "times now" THEN "Paid"
    WHEN "ticker news" THEN "Paid"
    WHEN "sleuth" THEN "Paid"
    WHEN "sky news" THEN "Paid"
    WHEN "showcase" THEN "Paid"
    WHEN "sea today" THEN "Paid"
    WHEN "real.life" THEN "Paid"
    WHEN "racing.com (foxtel)" THEN "Paid"
    WHEN "prime video" THEN "Paid"
    WHEN "optussport" THEN "Paid"
    WHEN "nhk world" THEN "Paid"
    WHEN "newsmax" THEN "Paid"
    WHEN "netflix" THEN "Paid"
    WHEN "negativesyskeytestapp" THEN "Paid"
    WHEN "msnbc [australia]" THEN "Paid"
    WHEN "main event" THEN "Paid"
    WHEN "lmn" THEN "Paid"
    WHEN "lifestyle" THEN "Paid"
    WHEN "kayo" THEN "Paid"
    WHEN "investigation discovery" THEN "Paid"
    WHEN "ign" THEN "Paid"
    WHEN "i24" THEN "Paid"
    WHEN "history" THEN "Paid"
    WHEN "gb news" THEN "Paid"
    WHEN "france 24" THEN "Paid"
    WHEN "foxtel sports" THEN "Paid"
    WHEN "foxtel one" THEN "Paid"
    WHEN "fox8" THEN "Paid"
    WHEN "fox news" THEN "Paid"
    WHEN "flash" THEN "Paid"
    WHEN "et now" THEN "Paid"
    WHEN "espn" THEN "Paid"
    WHEN "dreamworks" THEN "Paid"
    WHEN "docos" THEN "Paid"
    WHEN "disney" THEN "Paid"
    WHEN "discovery" THEN "Paid"
    WHEN "crime & investigation network" THEN "Paid"
    WHEN "crime" THEN "Paid"
    WHEN "comedy" THEN "Paid"
    WHEN "cnn" THEN "Paid"
    WHEN "cnbc" THEN "Paid"
    WHEN "classics" THEN "Paid"
    WHEN "channel newsasia" THEN "Paid"
    WHEN "cgtn" THEN "Paid"
    WHEN "cartoon network" THEN "Paid"
    WHEN "boxsets" THEN "Paid"
    WHEN "boomerang" THEN "Paid"
    WHEN "bloomberg" THEN "Paid"
    WHEN "binge" THEN "Paid"
    WHEN "bbc" THEN "Paid"
    WHEN "ausbiz" THEN "Paid"
    WHEN "arena" THEN "Paid"
    WHEN "apple tv" THEN "Paid"
    WHEN "animal planet" THEN "Paid"
    WHEN "al jazeera english" THEN "Paid"
    WHEN "a&e" THEN "Paid"
    WHEN "stan" THEN "Paid"
    WHEN "stan-local" THEN "Paid"
    ELSE "Other"
END
```

#### Application Type Calc New
- **Internal Name:** `[Application Type Calc (copy)_1385138403834327040]`
- **Type:** string (dimension)
- **Formula Length:** 648 chars
```tableau
// Categorize Application Type Calc based on Application Group Calc
CASE [Calculation_760545428354056192]
    WHEN "ABC" THEN "FTA"
    WHEN "Apple Tv" THEN "Paid"
    WHEN "Binge" THEN "Paid"
    WHEN "Channel 7 Group" THEN "FTA"
    WHEN "Channel 9 Group" THEN "FTA"
    WHEN "Channel 10 Group" THEN "FTA"
    WHEN "Disney" THEN "Paid"
    WHEN "Flash" THEN "Paid"
    WHEN "Kayo" THEN "Paid"
    WHEN "Lifestyle" THEN "Paid"
    WHEN "Netflix" THEN "Paid"
    WHEN "Prime Video" THEN "Paid"
    WHEN "SBS" THEN "FTA"
    WHEN "Youtube" THEN "FTA"
    WHEN "Stan" THEN "Paid"
    WHEN "Optussport" THEN "Paid"
    WHEN "Paramount" THEN "Paid"
END
```

#### Application Usage Type for Each Customer
- **Internal Name:** `[Calculation_304274494704730127]`
- **Type:** string (dimension)
- **Formula Length:** 279 chars
```tableau
// Application Usage Type for Each Customer
{ FIXED [martian_id] : 
    IF MIN([Application Type Calc (copy)_1385138403834327040]) = MAX([Application Type Calc (copy)_1385138403834327040])
    THEN MIN([Application Type Calc (copy)_1385138403834327040])
    ELSE "Both"
    END
}
```

#### Applications Groups Per Customer (Distinct)
- **Internal Name:** `[Brands Per Customer (copy)_984599510882832394]`
- **Type:** integer (dimension)
- **Formula Length:** 288 chars
```tableau
//Count Distinct Application Groups Per Customer
// for example 
// 2k customer who use distinct 1 application group 
// 1k customer who use distinct 2 application group
// 72 customer who use distinct 16 application group

{ FIXED [martian_id]: COUNTD([Calculation_760545428354056192]) }
```

#### Average Application Groups Per Customer
- **Internal Name:** `[Applications Groups Per Customer (Distinct) (copy)_920141741488771074]`
- **Type:** real (measure)
- **Formula Length:** 111 chars
```tableau
//Average Application Groups Per Customer:
AVG({FIXED [martian_id]: COUNTD([Calculation_760545428354056192]) })
```

#### Brand Count
- **Internal Name:** `[Calculation_2353271548773625859]`
- **Type:** integer (measure)
- **Formula Length:** 14 chars
```tableau
COUNT([brand])
```

#### Brands Per Customer
- **Internal Name:** `[Calculation_2353271548773715972]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_2353271548773625859]/[Calculation_3053862763989266432]
```

#### Brands/Customer
- **Internal Name:** `[Calculation_3053862764000747525]`
- **Type:** real (measure)
- **Formula Length:** 74 chars
```tableau
SUM([Calculation_3053862764000956422])/([Calculation_3053862763989266432])
```

#### Columns
- **Internal Name:** `[Calculation_707909602407350283]`
- **Type:** integer (measure)
- **Formula Length:** 171 chars
```tableau
IF [Calculation_707909602407251978] % [Parameters].[Parameter 5] = 0
THEN [Parameters].[Parameter 5]
ELSE [Calculation_707909602407251978] % [Parameters].[Parameter 5]
END
```

#### Count of Customers Using Mixed Apps
- **Internal Name:** `[Calculation_304274494706995219]`
- **Type:** integer (measure)
- **Formula Length:** 142 chars
```tableau
// Count of Customers Using Mixed Apps
COUNTD(
    IF [Calculation_304274494704730127] = "Mixed"
    THEN [martian_id]
    ELSE NULL
    END
)
```

#### Count of Customers Using Only FTA Apps
- **Internal Name:** `[Calculation_304274494706012176]`
- **Type:** integer (measure)
- **Formula Length:** 143 chars
```tableau
// Count of Customers Using Only FTA Apps
COUNTD(
    IF [Calculation_304274494704730127] = "FTA"
    THEN [martian_id]
    ELSE NULL
    END
)
```

#### Count of Customers Using Only Paid Apps
- **Internal Name:** `[Count of Customers Using Only FTA Apps (copy)_304274494706876434]`
- **Type:** integer (measure)
- **Formula Length:** 145 chars
```tableau
// Count of Customers Using Only Paid Apps
COUNTD(
    IF [Calculation_304274494704730127] = "Paid"
    THEN [martian_id]
    ELSE NULL
    END
)
```

#### Count of Loyal Customers by Application Group
- **Internal Name:** `[Calculation_217298725827448836]`
- **Type:** integer (measure)
- **Formula Length:** 177 chars
```tableau
// Count of Loyal Customers by Application Group
COUNTD(
    IF [Calculation_217298725825982466] = [Calculation_760545428354056192]
    THEN [martian_id]
    ELSE NULL
    END
)
```

#### Custom Date
- **Internal Name:** `[Custom Date (For Tables) (copy)_596727010713600002]`
- **Type:** string (dimension)
- **Formula Length:** 275 chars
```tableau
IF 
[Parameters].[Parameter 2 2] = 'Daily' 
THEN 
[Calculation_939985748829548562]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly' 
THEN [Calculation_939985748829052944]

ELSEIF
[Parameters].[Parameter 2 2] = 'Monthly' 

THEN [Calculation_939985748829437969]


ELSE NULL
 END
```

#### Custom Date - Filter for Story (Most Recent Period)
- **Internal Name:** `[Custom Date - Last 8 - Filter for Tables (copy)_2252222030209613825]`
- **Type:** boolean (dimension)
- **Formula Length:** 277 chars
```tableau
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]

OR
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_2136395117564108806] = TRUE

OR
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_2136395117555425280] = TRUE
```

#### Custom Date - Filter for Story (Trend)
- **Internal Name:** `[Custom Date - Filter for Story (copy)_2252222030216724483]`
- **Type:** boolean (dimension)
- **Formula Length:** 3504 chars
```tableau
IF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Daily' 
THEN [sitting_start_date] <= DATEADD('day',-1,TODAY()) 
AND [sitting_start_date] >= DATEADD('day',-6,DATEADD('day',-1,TODAY()))

ELSEIF 
[Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Daily'
THEN [sitting_start_date] <= [Parameters].[Parameter 3] 
AND [sitting_start_date] >= DATEADD('day',-6,[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
THEN DATETRUNC('week',[sitting_start_date]) < DATETRUNC('week',TODAY())
AND (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-6,TODAY()))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-6,DATEADD('day',-1,TODAY()))))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
AND DATETRUNC('week',[Parameters].[Parameter 3]) = DATETRUNC('week',TODAY())
THEN DATETRUNC('week',[sitting_start_date]) < DATEADD('week',-1,[Parameters].[Parameter 3])
AND (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-6,[Parameters].[Parameter 3]))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-6,[Parameters].[Parameter 3])))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
AND DATETRUNC('week',[Parameters].[Parameter 3]) != DATETRUNC('week',TODAY())
THEN (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-6,[Parameters].[Parameter 3]))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-6,[Parameters].[Parameter 3])))
AND DATETRUNC('week',[sitting_start_date]) <= DATETRUNC('week',[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
THEN DATETRUNC('month',[sitting_start_date]) < DATETRUNC('month',TODAY())
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-3,TODAY()))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
AND DATETRUNC('month',[Parameters].[Parameter 3]) = DATETRUNC('month',TODAY())
THEN DATETRUNC('month',[sitting_start_date]) <= DATEADD('month',-1,[Parameters].[Parameter 3])
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-3,[Parameters].[Parameter 3]))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
AND DATETRUNC('month',[Parameters].[Parameter 3]) != DATETRUNC('month',TODAY())
THEN DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',[Parameters].[Parameter 3])
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-2,[Parameters].[Parameter 3]))
AND DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'WoW' 
THEN DATENAME('weekday',[sitting_start_date]) = DATENAME('weekday',DATEADD('day',-1,TODAY()))
AND [sitting_start_date] <= DATEADD('day',-1,TODAY()) 
AND [sitting_start_date] >= DATEADD('day',-56,DATEADD('day',-1,TODAY()))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'WoW' 
THEN DATENAME('weekday',[sitting_start_date]) = DATENAME('weekday',[Parameters].[Parameter 3])
AND [sitting_start_date] <= [Parameters].[Parameter 3]
AND [sitting_start_date] >= DATEADD('day',-56,[Parameters].[Parameter 3])


END
```

#### Custom Date - Last 30 - Filter for Spark Lines
- **Internal Name:** `[Custom Date - Last 8 - Filter for Tables (copy)_5177943305325146112]`
- **Type:** boolean (dimension)
- **Formula Length:** 3517 chars
```tableau
IF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Daily' 
THEN [sitting_start_date] <= DATEADD('day',-1,TODAY()) 
AND [sitting_start_date] >= DATEADD('day',-30,DATEADD('day',-1,TODAY()))

ELSEIF 
[Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Daily'
THEN [sitting_start_date] <= [Parameters].[Parameter 3] 
AND [sitting_start_date] >= DATEADD('day',-30,[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
THEN DATETRUNC('week',[sitting_start_date]) < DATETRUNC('week',TODAY())
AND (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-26,TODAY()))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-26,DATEADD('day',-1,TODAY()))))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
AND DATETRUNC('week',[Parameters].[Parameter 3]) = DATETRUNC('week',TODAY())
THEN DATETRUNC('week',[sitting_start_date]) <= DATEADD('week',-1,[Parameters].[Parameter 3])
AND (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-26,[Parameters].[Parameter 3]))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-26,[Parameters].[Parameter 3])))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
AND DATETRUNC('week',[Parameters].[Parameter 3]) != DATETRUNC('week',TODAY())
THEN (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-26,[Parameters].[Parameter 3]))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-26,[Parameters].[Parameter 3])))
AND DATETRUNC('week',[sitting_start_date]) <= DATETRUNC('week',[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
THEN DATETRUNC('month',[sitting_start_date]) < DATETRUNC('month',TODAY())
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-24,TODAY()))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
AND DATETRUNC('month',[Parameters].[Parameter 3]) = DATETRUNC('month',TODAY())
THEN DATETRUNC('month',[sitting_start_date]) <= DATEADD('month',-24,[Parameters].[Parameter 3])
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-24,[Parameters].[Parameter 3]))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
AND DATETRUNC('month',[Parameters].[Parameter 3]) != DATETRUNC('month',TODAY())
THEN DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',[Parameters].[Parameter 3])
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-24,[Parameters].[Parameter 3]))
AND DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'WoW' 
THEN DATENAME('weekday',[sitting_start_date]) = DATENAME('weekday',DATEADD('day',-1,TODAY()))
AND [sitting_start_date] <= DATEADD('day',-1,TODAY()) 
AND [sitting_start_date] >= DATEADD('day',-56,DATEADD('day',-1,TODAY()))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'WoW' 
THEN DATENAME('weekday',[sitting_start_date]) = DATENAME('weekday',[Parameters].[Parameter 3])
AND [sitting_start_date] <= [Parameters].[Parameter 3]
AND [sitting_start_date] >= DATEADD('day',-56,[Parameters].[Parameter 3])


END
```

#### Custom Date - Last 8 - Filter for Tables
- **Internal Name:** `[Custom Date - Last 15 - Filter (copy)_1418352439071039556]`
- **Type:** boolean (dimension)
- **Formula Length:** 3505 chars
```tableau
IF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Daily' 
THEN [sitting_start_date] <= DATEADD('day',-1,TODAY()) 
AND [sitting_start_date] >= DATEADD('day',-7,DATEADD('day',-1,TODAY()))

ELSEIF 
[Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Daily'
THEN [sitting_start_date] <= [Parameters].[Parameter 3] 
AND [sitting_start_date] >= DATEADD('day',-7,[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
THEN DATETRUNC('week',[sitting_start_date]) < DATETRUNC('week',TODAY())
AND (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-8,TODAY()))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-8,DATEADD('day',-1,TODAY()))))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
AND DATETRUNC('week',[Parameters].[Parameter 3]) = DATETRUNC('week',TODAY())
THEN DATETRUNC('week',[sitting_start_date]) <= DATEADD('week',-1,[Parameters].[Parameter 3])
AND (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-8,[Parameters].[Parameter 3]))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-8,[Parameters].[Parameter 3])))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Weekly' 
AND DATETRUNC('week',[Parameters].[Parameter 3]) != DATETRUNC('week',TODAY())
THEN (DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-7,[Parameters].[Parameter 3]))
AND DATEPART('year',[sitting_start_date]) >= DATEPART('year',DATEADD('week',-7,[Parameters].[Parameter 3])))
AND DATETRUNC('week',[sitting_start_date]) <= DATETRUNC('week',[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
THEN DATETRUNC('month',[sitting_start_date]) < DATETRUNC('month',TODAY())
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-8,TODAY()))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
AND DATETRUNC('month',[Parameters].[Parameter 3]) = DATETRUNC('month',TODAY())
THEN DATETRUNC('month',[sitting_start_date]) <= DATEADD('month',-1,[Parameters].[Parameter 3])
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-8,[Parameters].[Parameter 3]))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'Monthly' 
AND DATETRUNC('month',[Parameters].[Parameter 3]) != DATETRUNC('month',TODAY())
THEN DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',[Parameters].[Parameter 3])
AND DATETRUNC('month',[sitting_start_date]) >= DATETRUNC('month',DATEADD('month',-7,[Parameters].[Parameter 3]))
AND DATETRUNC('month',[sitting_start_date]) <= DATETRUNC('month',[Parameters].[Parameter 3])


ELSEIF [Parameters].[Parameter 1 2 1] = 'No'
AND [Parameters].[Parameter 2 2] = 'WoW' 
THEN DATENAME('weekday',[sitting_start_date]) = DATENAME('weekday',DATEADD('day',-1,TODAY()))
AND [sitting_start_date] <= DATEADD('day',-1,TODAY()) 
AND [sitting_start_date] >= DATEADD('day',-56,DATEADD('day',-1,TODAY()))

ELSEIF [Parameters].[Parameter 1 2 1] = 'Yes'
AND [Parameters].[Parameter 2 2] = 'WoW' 
THEN DATENAME('weekday',[sitting_start_date]) = DATENAME('weekday',[Parameters].[Parameter 3])
AND [sitting_start_date] <= [Parameters].[Parameter 3]
AND [sitting_start_date] >= DATEADD('day',-56,[Parameters].[Parameter 3])


END
```

#### Custom Date?
- **Internal Name:** `[Parameter 1 2 1]`
- **Type:** string (measure)
- **Formula Length:** 4 chars
```tableau
"No"
```

#### Customer Application Groups
- **Internal Name:** `[Customer Brands (copy)_984599510883258379]`
- **Type:** integer (measure)
- **Formula Length:** 63 chars
```tableau
{ FIXED [martian_id] :COUNTD([Calculation_760545428355715073])}
```

#### Customer Brands
- **Internal Name:** `[Calculation_3053862764000956422]`
- **Type:** integer (measure)
- **Formula Length:** 38 chars
```tableau
{ FIXED [martian_id] :COUNTD([brand])}
```

#### Customer Favourite Application Group
- **Internal Name:** `[Device Favourite Brand Group (Most Recent Period) (copy)_1872934503204601860]`
- **Type:** string (dimension)
- **Formula Length:** 249 chars
```tableau
{ FIXED 
[martian_id]
:MAX(IF [Device Sitting Duration by Brand (Most Recent Period, Fixed) (copy)_1872934503204818950]=[Device Sitting Duration by Brand (Most Recent Period, Fixed, Max) (copy)_1872934503205310471]
THEN [Brand (Clean) (group)] END)}
```

#### Customer Favourite Application Group = Parameter Filter
- **Internal Name:** `[Application Group Parameter Filter (copy)_292734004012969985]`
- **Type:** boolean (dimension)
- **Formula Length:** 212 chars
```tableau
//Customer Favourite Application Group Parameter Filter with All
[Device Favourite Brand Group (Most Recent Period) (copy)_1872934503204601860]=[Parameters].[Parameter 1 1] OR [Parameters].[Parameter 1 1] = "All"
```

#### Customer First Sitting Date
- **Internal Name:** `[Calculation_2594917818720419841]`
- **Type:** date (dimension)
- **Formula Length:** 49 chars
```tableau
{ FIXED [martian_id] : MIN([sitting_start_date])}
```

#### Customer First Sitting Date Month
- **Internal Name:** `[Customer First Sitting Date (copy)_984599510868598785]`
- **Type:** datetime (dimension)
- **Formula Length:** 70 chars
```tableau
{ FIXED [martian_id] : MIN(DATETRUNC('month', [sitting_start_date])) }
```

#### Customer First Sitting Date Week
- **Internal Name:** `[Customer First Sitting Date Month (copy)_984599510874345477]`
- **Type:** datetime (dimension)
- **Formula Length:** 69 chars
```tableau
{ FIXED [martian_id] : MIN(DATETRUNC('week', [sitting_start_date])) }
```

#### Customer Group
- **Internal Name:** `[Calculation_1872934503202254851]`
- **Type:** string (dimension)
- **Formula Length:** 596 chars
```tableau
IF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 1 4]
THEN 'Hubbl Heroes'

ELSEIF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} < [Parameters].[Parameter 1 4]
AND { FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 4 1]
THEN 'Hubbl Horizoners'

ELSEIF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} < [Parameters].[Parameter 4 1]
AND { FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 6]
THEN 'Hubbl Harmonizers'

ELSE 'Hubbl Hunters'

END
```

#### Customer Group (Label)
- **Internal Name:** `[Customer Group (copy)_1291970179499020291]`
- **Type:** string (dimension)
- **Formula Length:** 572 chars
```tableau
IF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 1 4]
THEN 'Heroes'

ELSEIF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} < [Parameters].[Parameter 1 4]
AND { FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 4 1]
THEN 'Horizoners'

ELSEIF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} < [Parameters].[Parameter 4 1]
AND { FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 6]
THEN 'Harmonizers'

ELSE 'Hunters'

END
```

#### Customer Group S3
- **Internal Name:** `[Customer Group (copy)_616711717014380547]`
- **Type:** string (dimension)
- **Formula Length:** 596 chars
```tableau
IF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 1 4]
THEN 'Hubbl Heroes'

ELSEIF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} < [Parameters].[Parameter 1 4]
AND { FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 4 1]
THEN 'Hubbl Horizoners'

ELSEIF 
{ FIXED [martian_id] : MAX([Calculation_1872934503201951746])} < [Parameters].[Parameter 4 1]
AND { FIXED [martian_id] : MAX([Calculation_1872934503201951746])} >= [Parameters].[Parameter 6]
THEN 'Hubbl Harmonizers'

ELSE 'Hubbl Hunters'

END
```

#### Customer Last Sitting Date
- **Internal Name:** `[Customer First Sitting Date (copy)_2594917818722140162]`
- **Type:** date (dimension)
- **Formula Length:** 49 chars
```tableau
{ FIXED [martian_id] : MAX([sitting_start_date])}
```

#### Customer Loyal Application Group
- **Internal Name:** `[Customer Favourite Application Group (copy)_1385138403864780804]`
- **Type:** string (dimension)
- **Formula Length:** 288 chars
```tableau
//Loyal Customers in each Application Group Calc
{ FIXED 
[martian_id]
:MAX(IF [Customer Sitting Duration by Application Group (Fixed) (copy)_1385138403867353094]=[Customer Sitting Duration by Application Group (Max) (copy)_1385138403867889671]
THEN [Calculation_760545428354056192] END)}
```

#### Customer Loyal Application Group = Parameter Filter (copy)
- **Internal Name:** `[Customer Favourite Application Group = Parameter Filter (copy)_1385138403865378821]`
- **Type:** boolean (dimension)
- **Formula Length:** 260 chars
```tableau
//Customer Favourite Application Group Parameter Filter with All
[Customer Favourite Application Group (copy)_1385138403864780804] =[Parameters].[Application Group (copy)_217298725824434176] OR [Parameters].[Application Group (copy)_217298725824434176] = "All"
```

#### Customer Segment Tooltip
- **Internal Name:** `[Calculation_853150694265978881]`
- **Type:** string (dimension)
- **Formula Length:** 1179 chars
```tableau
CASE [Calculation_1872934503202254851]
    WHEN 'Hubbl Hunters' THEN 
        'Hubbl Hunters: A Customer who has watched less than ' 
        + STR([Parameters].[Parameter 6] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    WHEN 'Hubbl Harmonizers' THEN 
        'Hubbl Harmonizer: A Customer who has watched between ' 
        + STR([Parameters].[Parameter 6] * 100) + '%' 
        + ' and ' 
        + STR([Parameters].[Parameter 4 1] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    WHEN 'Hubbl Horizoners' THEN 
        'Hubbl Horizoners: A Customer who has watched between ' 
        + STR([Parameters].[Parameter 4 1] * 100) + '%' 
        + ' and ' 
        + STR([Parameters].[Parameter 1 4] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    WHEN 'Hubbl Heroes' THEN 
        'Hubbl Hero: A Customer who has spent more than ' 
        + STR([Parameters].[Parameter 1 4] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    ELSE
        'No Customer Group Selected'
END
```

#### Customer Segment Tooltip (copy)
- **Internal Name:** `[Customer Segment Tooltip (copy)_217017246906535936]`
- **Type:** string (dimension)
- **Formula Length:** 1342 chars
```tableau
CASE [Calculation_1872934503202254851]
    WHEN 'Hubbl Hunters' THEN 
        '<b><span style="color: red;">Hubbl Hunters</span>:</b> A Customer who has watched less than ' 
        + STR([Parameters].[Parameter 6] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    WHEN 'Hubbl Harmonizers' THEN 
        '<b><span style="color: blue;">Hubbl Harmonizer</span>:</b> A Customer who has watched between ' 
        + STR([Parameters].[Parameter 6] * 100) + '%' 
        + ' and ' 
        + STR([Parameters].[Parameter 4 1] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    WHEN 'Hubbl Horizoners' THEN 
        '<b><span style="color: green;">Hubbl Horizoner</span>:</b> A Customer who has watched between ' 
        + STR([Parameters].[Parameter 4 1] * 100) + '%' 
        + ' and ' 
        + STR([Parameters].[Parameter 1 4] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    WHEN 'Hubbl Heroes' THEN 
        '<b><span style="color: gold;">Hubbl Hero</span>:</b> A Customer who has spent more than ' 
        + STR([Parameters].[Parameter 1 4] * 100) + '%' 
        + ' of their total time watching ' 
        + [Parameters].[Parameter 1 1]
    ELSE
        'No Customer Group Selected'
END
```

#### Customer Sitting Days
- **Internal Name:** `[Calculation_2594917818719834112]`
- **Type:** integer (dimension)
- **Formula Length:** 52 chars
```tableau
{ FIXED [martian_id] : COUNTD([sitting_start_date])}
```

#### Customer Sitting Duration by Application Group (Fixed)
- **Internal Name:** `[Device Sitting Duration by Brand (Most Recent Period, Fixed) (copy)_1872934503204818950]`
- **Type:** real (measure)
- **Formula Length:** 82 chars
```tableau
{ FIXED [martian_id], [Brand (Clean) (group)] : [Calculation_3053862763991289858]}
```

#### Customer Sitting Duration by Application Group (Max)
- **Internal Name:** `[Device Sitting Duration by Brand (Most Recent Period, Fixed, Max) (copy)_1872934503205310471]`
- **Type:** real (measure)
- **Formula Length:** 118 chars
```tableau
{ FIXED [martian_id] : MAX([Device Sitting Duration by Brand (Most Recent Period, Fixed) (copy)_1872934503204818950])}
```

#### Customer Sitting Duration by Application Group Calc (Fixed)
- **Internal Name:** `[Customer Sitting Duration by Application Group (Fixed) (copy)_1385138403867353094]`
- **Type:** real (measure)
- **Formula Length:** 153 chars
```tableau
//Customer Sitting Duration by Application Group Calc (Fixed)
{ FIXED [martian_id], [Calculation_760545428354056192] : [Calculation_3053862763991289858]}
```

#### Customer Sitting Duration by Application Group Calc (Max)
- **Internal Name:** `[Customer Sitting Duration by Application Group (Max) (copy)_1385138403867889671]`
- **Type:** real (measure)
- **Formula Length:** 112 chars
```tableau
{ FIXED [martian_id] : MAX([Customer Sitting Duration by Application Group (Fixed) (copy)_1385138403867353094])}
```

#### Customer Sitting Duration by Application Name (Fixed)
- **Internal Name:** `[Device Sitting Duration by Brand Group (Most Recent Period, Fixed) (copy)_1872934503205584904]`
- **Type:** real (measure)
- **Formula Length:** 92 chars
```tableau
{ FIXED [martian_id], [Calculation_2353271548781260810] : [Calculation_3053862763991289858]}
```

#### Customer Uses Selected Bundle
- **Internal Name:** `[Calculation_906067995146158080]`
- **Type:** integer (measure)
- **Formula Length:** 2395 chars
```tableau
// Check if a customer uses all selected applications
//IF [Uses Application 1] = 1 AND [Uses Application 2] = 1 AND [Uses Application 3] = 1 THEN 1 ELSE 0 END

//IF [Application 1] = [Application 2] AND [Application 1] = [Application 3] THEN
//    IF { FIXED [Martian Id] : COUNTD(IF [Application Group Calc] = [Application 1] THEN [Application Group Calc] END) } >= 3 THEN 1 ELSE 0 END
//ELSE
//    IF [Uses Application 1] = 1 AND [Uses Application 2] = 1 AND [Uses Application 3] = 1 THEN 1 ELSE 0 END
//END

IF [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy)_929148943113908259] AND [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] THEN
    // All three applications are the same
    IF { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] THEN [Calculation_760545428354056192] END) } >= 3 THEN 1 ELSE 0 END
ELSEIF [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy)_929148943113908259] THEN
    // Application 1 and Application 2 are the same, Application 3 is different
    IF { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] THEN [Calculation_760545428354056192] END) } >= 2 AND [Uses Application 2 (copy)_906067995148156932] = 1 THEN 1 ELSE 0 END
ELSEIF [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] THEN
    // Application 1 and Application 3 are the same, Application 2 is different
    IF { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] THEN [Calculation_760545428354056192] END) } >= 2 AND [Uses Application 1 (copy)_906067995148075011] = 1 THEN 1 ELSE 0 END
ELSEIF [Parameters].[Application 1 (copy)_929148943113908259] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] THEN
    // Application 2 and Application 3 are the same, Application 1 is different
    IF { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_929148943113908259] THEN [Calculation_760545428354056192] END) } >= 2 AND [Calculation_906067995147890690] = 1 THEN 1 ELSE 0 END
ELSE
    // All three applications are different
    IF [Calculation_906067995147890690] = 1 AND [Uses Application 1 (copy)_906067995148075011] = 1 AND [Uses Application 2 (copy)_906067995148156932] = 1 THEN 1 ELSE 0 END
END
```

#### Customer Uses Selected Bundle and in Set
- **Internal Name:** `[Customer Uses Selected Bundle (copy)_511158602867851267]`
- **Type:** integer (measure)
- **Formula Length:** 2143 chars
```tableau
IF [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy)_929148943113908259] AND [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] THEN
    // All three applications are the same
    IF { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] THEN [Calculation_760545428354056192] END) } >= 3 AND [Customers with 3 Applications] THEN 1 ELSE 0 END
ELSEIF [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy)_929148943113908259] OR [Parameters].[Parameter 9] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] OR [Parameters].[Application 1 (copy)_929148943113908259] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] THEN
    // Two applications are the same and one is different
    IF ([Parameters].[Parameter 9] = [Parameters].[Application 1 (copy)_929148943113908259] AND { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] THEN [Calculation_760545428354056192] END) } >= 2 AND [Uses Application 2 (copy)_906067995148156932] = 1 AND [Customers with 3 Applications])
    OR ([Parameters].[Parameter 9] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] AND { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] THEN [Calculation_760545428354056192] END) } >= 2 AND [Uses Application 1 (copy)_906067995148075011] = 1 AND [Customers with 3 Applications])
    OR ([Parameters].[Application 1 (copy)_929148943113908259] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] AND { FIXED [martian_id] : COUNTD(IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_929148943113908259] THEN [Calculation_760545428354056192] END) } >= 2 AND [Calculation_906067995147890690] = 1 AND [Customers with 3 Applications])
    THEN 1 ELSE 0 END
ELSE
    // All three applications are different
    IF [Calculation_906067995147890690] = 1 AND [Uses Application 1 (copy)_906067995148075011] = 1 AND [Uses Application 2 (copy)_906067995148156932] = 1 AND [Customers with 3 Applications] THEN 1 ELSE 0 END
END
```

#### Customer Uses Selected Bundle S3
- **Internal Name:** `[Customer Uses Selected Bundle S4 (copy)_511158602934132785]`
- **Type:** integer (measure)
- **Formula Length:** 641 chars
```tableau
// Customer Uses Selected Bundle S3
IF [Parameters].[Application 1 (copy)_511158602932961324] != [Parameters].[Application 2 (copy)_511158602932961323] AND 
   [Parameters].[Application 1 (copy)_511158602932961324] != [Parameters].[Application 3 (copy)_511158602932961322] AND 
   [Parameters].[Application 2 (copy)_511158602932961323] != [Parameters].[Application 3 (copy)_511158602932961322] THEN
    // All three applications are different
    IF [Uses S3.App2 (copy)_511158602933739567] = 1 AND 
       [Uses S3.App3 (copy)_511158602933694510] = 1 AND 
       [Uses S4.App4 (copy)_511158602933411885] = 1 THEN 1 ELSE 0 END
ELSE
    0
END
```

#### Customer Uses Selected Bundle S4
- **Internal Name:** `[Uses S4.App4 (copy)_511158602923159578]`
- **Type:** integer (measure)
- **Formula Length:** 1084 chars
```tableau
//Customer Uses Selected Bundle (4)
// Customer Uses Selected Bundle S4
IF [Parameters].[Application 1 (copy)_511158602920685584] != [Parameters].[Application 2 (copy)_511158602920685583] AND 
   [Parameters].[Application 1 (copy)_511158602920685584] != [Parameters].[Application 3 (copy)_511158602920685582] AND 
   [Parameters].[Application 1 (copy)_511158602920685584] != [Parameters].[S4.App3 (copy)_511158602921807892] AND 
   [Parameters].[Application 2 (copy)_511158602920685583] != [Parameters].[Application 3 (copy)_511158602920685582] AND 
   [Parameters].[Application 2 (copy)_511158602920685583] != [Parameters].[S4.App3 (copy)_511158602921807892] AND 
   [Parameters].[Application 3 (copy)_511158602920685582] != [Parameters].[S4.App3 (copy)_511158602921807892] THEN
    // All four applications are different
    IF [Uses Application 3 (copy)_511158602919596045] = 1 AND 
       [Uses S4.App1 (copy)_511158602922721303] = 1 AND 
       [Uses S4.App2 (copy)_511158602922758168] = 1 AND 
       [Uses S4.App3 (copy)_511158602922790937] = 1 THEN 1 ELSE 0 END
ELSE
    0
END
```

#### Customer Uses Selected Bundle S5
- **Internal Name:** `[Customer Uses Selected Bundle S4 (copy)_511158602929885221]`
- **Type:** integer (measure)
- **Formula Length:** 1672 chars
```tableau
//Customer Uses Selected Bundle S%
// Customer Uses Selected Bundle S5
IF [Parameters].[Application 1 (copy) (copy)_511158602920865809] != [Parameters].[Application 2 (copy) (copy)_511158602920865810] AND 
   [Parameters].[Application 1 (copy) (copy)_511158602920865809] != [Parameters].[Application 3 (copy) (copy)_511158602920865811] AND 
   [Parameters].[Application 1 (copy) (copy)_511158602920865809] != [Parameters].[S5.App3 (copy)_511158602922057749] AND 
   [Parameters].[Application 1 (copy) (copy)_511158602920865809] != [Parameters].[S5.App4 (copy)_511158602922127382] AND 
   [Parameters].[Application 2 (copy) (copy)_511158602920865810] != [Parameters].[Application 3 (copy) (copy)_511158602920865811] AND 
   [Parameters].[Application 2 (copy) (copy)_511158602920865810] != [Parameters].[S5.App3 (copy)_511158602922057749] AND 
   [Parameters].[Application 2 (copy) (copy)_511158602920865810] != [Parameters].[S5.App4 (copy)_511158602922127382] AND 
   [Parameters].[Application 3 (copy) (copy)_511158602920865811] != [Parameters].[S5.App3 (copy)_511158602922057749] AND 
   [Parameters].[Application 3 (copy) (copy)_511158602920865811] != [Parameters].[S5.App4 (copy)_511158602922127382] AND 
   [Parameters].[S5.App3 (copy)_511158602922057749] != [Parameters].[S5.App4 (copy)_511158602922127382] THEN
    // All five applications are different
    IF [Uses S5.App2 (copy)_511158602929483811] = 1 AND 
       [Uses S5.App3 (copy)_511158602929438754] = 1 AND 
       [Uses S5.App4 (copy)_511158602929340449] = 1 AND 
       [Uses S4.App4 (copy)_511158602928762911] = 1 AND 
       [Uses S5.App4 (copy)_511158602929229856] = 1 THEN 1 ELSE 0 END
ELSE
    0
END
```

#### Customer Viewing %age
- **Internal Name:** `[Calculation_292734004027678724]`
- **Type:** real (measure)
- **Formula Length:** 46 chars
```tableau
ROUND([Calculation_1872934503201951746],2)*100
```

#### Customers
- **Internal Name:** `[Calculation_3053862763989266432]`
- **Type:** integer (measure)
- **Formula Length:** 20 chars
```tableau
COUNTD([martian_id])
```

#### Customers (copy)
- **Internal Name:** `[Customers (copy)_410109085989806081]`
- **Type:** integer (measure)
- **Formula Length:** 32 chars
```tableau
//Customers
COUNTD([martian_id])
```

#### Customers (Fixed Most Recent Period) 
- **Internal Name:** `[Customers (Most Recent Period) (copy)_1040894504158257153]`
- **Type:** integer (measure)
- **Formula Length:** 359 chars
```tableau
{COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [martian_id]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [martian_id]

END)}
```

#### Customers (Most Recent Period)
- **Internal Name:** `[Devices (Most Recent Period) (copy)_5684879741231845385]`
- **Type:** integer (measure)
- **Formula Length:** 357 chars
```tableau
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [martian_id]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [martian_id]

END)
```

#### Customers (Most Recent Period, Comparison)
- **Internal Name:** `[Devices (Most Recent Period, Comparison) (copy)_5684879741231845382]`
- **Type:** integer (measure)
- **Formula Length:** 667 chars
```tableau
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [martian_id]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [martian_id]


END)
```

#### Customers (Most Recent Period, Variance #)
- **Internal Name:** `[Devices (Most Recent Period, Variance #) (copy)_5684879741231845383]`
- **Type:** integer (measure)
- **Formula Length:** 135 chars
```tableau
ZN([Devices (Most Recent Period) (copy)_5684879741231845385])-ZN([Devices (Most Recent Period, Comparison) (copy)_5684879741231845382])
```

#### Customers (Most Recent Period, Variance %)
- **Internal Name:** `[Devices (Most Recent Period, Variance %) (copy)_5684879741231845384]`
- **Type:** real (measure)
- **Formula Length:** 141 chars
```tableau
ZN(([Devices (Most Recent Period) (copy)_5684879741231845385]))/ZN(([Devices (Most Recent Period, Comparison) (copy)_5684879741231845382]))-1
```

#### Customers per First Month
- **Internal Name:** `[Calculation_984599510869839874]`
- **Type:** integer (dimension)
- **Formula Length:** 86 chars
```tableau
{FIXED [Customer First Sitting Date (copy)_984599510868598785] : COUNTD([martian_id])}
```

#### Customers per First Week
- **Internal Name:** `[Customers per First Month (copy)_984599510874435590]`
- **Type:** integer (dimension)
- **Formula Length:** 92 chars
```tableau
{FIXED [Customer First Sitting Date Month (copy)_984599510874345477] : COUNTD([martian_id])}
```

#### Daily Comparison 1
- **Internal Name:** `[Parameter 1 3 1]`
- **Type:** string (measure)
- **Formula Length:** 11 chars
```tableau
"Prior Day"
```

#### Date
- **Internal Name:** `[Calculation_1527001805187719175]`
- **Type:** datetime (dimension)
- **Formula Length:** 223 chars
```tableau
DATEADD('minute', int(DATEPART('minute',[datetime_5min (live_subscription_new_test)])/[Calculation_1527001805187608582])*[Calculation_1527001805187608582],
    datetrunc('hour',[datetime_5min (live_subscription_new_test)]))
```

#### Date Bin
- **Internal Name:** `[Calculation_1527001805187608582]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
CASE [Parameters].[Parameter 3 1]
WHEN '5' THEN 5
WHEN '10' THEN 10
WHEN '30' THEN 30
END
```

#### Date Bin
- **Internal Name:** `[Parameter 3 1]`
- **Type:** string (measure)
- **Formula Length:** 4 chars
```tableau
"10"
```

#### Date Granularity S3
- **Internal Name:** `[Date Granularity (copy)_883831477289508864]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Daily"
```

#### Date Range for S3 THE INTRO
- **Internal Name:** `[Date Range for S3 THE SIGHT (copy)_995295565280477184]`
- **Type:** boolean (dimension)
- **Formula Length:** 136 chars
```tableau
//Date Range for S3 THE SIGHT
[sitting_start_date] >= [Parameters].[Parameter 10] AND [sitting_start_date] <=[Parameters].[Parameter 11]
```

#### Date Range for S3 THE SIGHT
- **Internal Name:** `[Calculation_1434396527230038016]`
- **Type:** boolean (dimension)
- **Formula Length:** 206 chars
```tableau
//Date Range for S3 THE SIGHT
[sitting_start_date] >= [Parameters].[Start Date for TV ADV (copy)_1434396527230349313] AND [sitting_start_date] <=[Parameters].[End Date for TV ADV (copy)_1434396527230488578]
```

#### Date Selector
- **Internal Name:** `[Parameter 3]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2023-02-18#
```

#### Datename (Day)
- **Internal Name:** `[Calculation_939985748829548562]`
- **Type:** string (dimension)
- **Formula Length:** 150 chars
```tableau
STR(LEFT(DATENAME('weekday',[sitting_start_date]),3))+' '+DATENAME('day',[sitting_start_date])+'-'+STR(LEFT(DATENAME('month',[sitting_start_date]),3))
```

#### Datename (Month)
- **Internal Name:** `[Calculation_939985748829437969]`
- **Type:** string (dimension)
- **Formula Length:** 105 chars
```tableau
STR(LEFT(DATENAME('month',[sitting_start_date]),3))+'-'+(STR(DATEPART('year',[sitting_start_date])-2000))
```

#### Datename (Week)
- **Internal Name:** `[Calculation_939985748829052944]`
- **Type:** string (dimension)
- **Formula Length:** 186 chars
```tableau
'wc '+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),10),2)+'-'+RIGHT(LEFT(STR(DATETRUNC('week',[sitting_start_date])),7),2)+'-'+(STR(DATEPART('year',[sitting_start_date])-2000))
```

#### Days betwen First and Last Sitting
- **Internal Name:** `[Calculation_2594917818722385923]`
- **Type:** integer (dimension)
- **Formula Length:** 108 chars
```tableau
DATEDIFF('day',[Calculation_2594917818720419841],[Customer First Sitting Date (copy)_2594917818722140162])+1
```

#### Days Since Last Use (Customer Fixed)
- **Internal Name:** `[Calculation_1227019800923635715]`
- **Type:** integer (dimension)
- **Formula Length:** 104 chars
```tableau
DATEDIFF('day',[Customer First Sitting Date (copy)_2594917818722140162],[Calculation_67624394623176705])
```

#### Days Since Last Used (#)
- **Internal Name:** `[Days Since Last Used (%) (copy)_1227019800928325639]`
- **Type:** real (dimension)
- **Formula Length:** 37 chars
```tableau
[Calculation_1227019800924835845]*100
```

#### Days Since Last Used (%)
- **Internal Name:** `[Calculation_1227019800924835845]`
- **Type:** real (dimension)
- **Formula Length:** 83 chars
```tableau
(100-(100/[Calculation_1227019800924581892]*[Calculation_1227019800923635715]))/100
```

#### Device Favourite Brand (Most Recent Period)
- **Internal Name:** `[Device Favourite Brand Group (Most Recent Period) (copy)_2353271548845637657]`
- **Type:** string (dimension)
- **Formula Length:** 279 chars
```tableau
{ FIXED 
[device_mac_address]
:MAX(IF [Device Sitting Duration by Brand Group (Most Recent Period, Fixed) (copy)_2353271548845359127]=[Device Sitting Duration by Brand Group (Most Recent Period, Fixed, Max) (copy)_2353271548845359128]
THEN [Calculation_2353271548781260810] END)}
```

#### Device Favourite Brand Group % (Most Recent Period)
- **Internal Name:** `[Calculation_2353271548854444062]`
- **Type:** real (measure)
- **Formula Length:** 115 chars
```tableau
([New Direct Sales Count (Most Recent Period) (copy)_4588394028576686083 1])/SUM([Calculation_2353271548855771168])
```

#### Device Favourite Brand Group (Most Recent Period)
- **Internal Name:** `[Calculation_2353271548843372565]`
- **Type:** string (dimension)
- **Formula Length:** 269 chars
```tableau
{ FIXED 
[device_mac_address]
:MAX(IF [Device Sitting Duration by Brand Group (Most Recent Period, Fixed) (copy)_2353271548845359127]=[Device Sitting Duration by Brand Group (Most Recent Period, Fixed, Max) (copy)_2353271548845359128]
THEN [Brand (Clean) (group)] END)}
```

#### Device Hours (Most Recent Period)
- **Internal Name:** `[Martian Hours (Most Recent Period) (copy)_1053701581013004296]`
- **Type:** real (dimension)
- **Formula Length:** 99 chars
```tableau
ROUND({ FIXED [device_mac_address] : [Customers (Most Recent Period) (copy)_287878538023673856]},1)
```

#### Device Sitting Duration by Brand (Most Recent Period, Fixed)
- **Internal Name:** `[Device Sitting Duration by Brand Group (Most Recent Period, Fixed) (copy)_2353271548845359127]`
- **Type:** real (measure)
- **Formula Length:** 125 chars
```tableau
{ FIXED [device_mac_address], [Calculation_2353271548781260810] : [Customers (Most Recent Period) (copy)_287878538023673856]}
```

#### Device Sitting Duration by Brand (Most Recent Period, Fixed, Max)
- **Internal Name:** `[Device Sitting Duration by Brand Group (Most Recent Period, Fixed, Max) (copy)_2353271548845359128]`
- **Type:** real (measure)
- **Formula Length:** 70 chars
```tableau
{ FIXED [device_mac_address] : MAX([Calculation_2353271548842975252])}
```

#### Device Sitting Duration by Brand Group (Most Recent Period, Fixed)
- **Internal Name:** `[Calculation_2353271548842975252]`
- **Type:** real (measure)
- **Formula Length:** 115 chars
```tableau
{ FIXED [device_mac_address], [Brand (Clean) (group)] : [Customers (Most Recent Period) (copy)_287878538023673856]}
```

#### Device Sitting Duration by Brand Group (Most Recent Period, Fixed, Max)
- **Internal Name:** `[Device Sitting Duration by Brand (Most Recent Period, Fixed) (copy)_2353271548844732438]`
- **Type:** real (measure)
- **Formula Length:** 70 chars
```tableau
{ FIXED [device_mac_address] : MAX([Calculation_2353271548842975252])}
```

#### Device Type (Clean)
- **Internal Name:** `[Calculation_1438055659907940362]`
- **Type:** string (dimension)
- **Formula Length:** 21 chars
```tableau
PROPER([device_type])
```

#### Devices
- **Internal Name:** `[Calculation_3053862763989721089]`
- **Type:** integer (measure)
- **Formula Length:** 28 chars
```tableau
COUNTD([device_mac_address])
```

#### Devices (Most Recent Period)
- **Internal Name:** `[New Direct Sales Count (Most Recent Period) (copy)_4588394028576686083 1]`
- **Type:** integer (measure)
- **Formula Length:** 381 chars
```tableau
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [device_mac_address]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [device_mac_address]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [device_mac_address]

END)
```

#### Devices (Most Recent Period, Comparison)
- **Internal Name:** `[Calculation_4588394028588380166 1]`
- **Type:** integer (measure)
- **Formula Length:** 699 chars
```tableau
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [device_mac_address]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [device_mac_address]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [device_mac_address]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [device_mac_address]


END)
```

#### Devices (Most Recent Period, Variance #)
- **Internal Name:** `[Calculation_4588394028601434122 1]`
- **Type:** integer (measure)
- **Formula Length:** 118 chars
```tableau
ZN([New Direct Sales Count (Most Recent Period) (copy)_4588394028576686083 1])-ZN([Calculation_4588394028588380166 1])
```

#### Devices (Most Recent Period, Variance %)
- **Internal Name:** `[Direct Sales -(Most Recent Period, Variance #) (copy)_4588394028602232843 1]`
- **Type:** real (measure)
- **Formula Length:** 124 chars
```tableau
ZN(([New Direct Sales Count (Most Recent Period) (copy)_4588394028576686083 1]))/ZN(([Calculation_4588394028588380166 1]))-1
```

#### Devices Favourite Brand Group (Most Recent Period, Total Fixed)
- **Internal Name:** `[Calculation_2353271548855771168]`
- **Type:** integer (measure)
- **Formula Length:** 119 chars
```tableau
{ FIXED [Calculation_2353271548843372565] : [New Direct Sales Count (Most Recent Period) (copy)_4588394028576686083 1]}
```

#### Distinct Application Groups
- **Internal Name:** `[Calculation_929148943073755154]`
- **Type:** integer (measure)
- **Formula Length:** 94 chars
```tableau
//Distinct Application Groups
{ FIXED [martian_id]: COUNTD([Calculation_760545428354056192]) }
```

#### Elapsed Months
- **Internal Name:** `[Calculation_984599510871846916]`
- **Type:** integer (dimension)
- **Formula Length:** 116 chars
```tableau
DATEDIFF('month', [Customer First Sitting Date (copy)_984599510868598785], DATETRUNC('month', [sitting_start_date]))
```

#### Elapsed Weeks
- **Internal Name:** `[Elapsed Months (copy)_984599510874775559]`
- **Type:** integer (dimension)
- **Formula Length:** 120 chars
```tableau
DATEDIFF('week', [Customer First Sitting Date Month (copy)_984599510874345477], DATETRUNC('week', [sitting_start_date]))
```

#### End Date for S3 THE INTRO
- **Internal Name:** `[Parameter 11]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-08-19#
```

#### End Date for S3 THE SIGHT
- **Internal Name:** `[End Date for TV ADV (copy)_1434396527230488578]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-08-19#
```

#### Frequency
- **Internal Name:** `[Calculation_2594917818722979844]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_2594917818719834112]/[Calculation_2594917818722385923]
```

#### Frequency #
- **Internal Name:** `[Calculation_1227019800904818688]`
- **Type:** real (dimension)
- **Formula Length:** 46 chars
```tableau
ROUND([Calculation_2594917818722979844]*100,0)
```

#### Frequency Group
- **Internal Name:** `[Calculation_1227019800926031878]`
- **Type:** string (dimension)
- **Formula Length:** 513 chars
```tableau
IF [Calculation_1227019800904818688] <=10
THEN '1'
ELSEIF
[Calculation_1227019800904818688] <= 20
THEN '2'
ELSEIF
[Calculation_1227019800904818688] <= 30
THEN '3'
ELSEIF
[Calculation_1227019800904818688] <= 40
THEN '4'
ELSEIF
[Calculation_1227019800904818688] <= 50
THEN '5'
ELSEIF
[Calculation_1227019800904818688] <= 60
THEN '6'
ELSEIF
[Calculation_1227019800904818688] <= 70
THEN '7'
ELSEIF
[Calculation_1227019800904818688] <= 80
THEN '8'
ELSEIF
[Calculation_1227019800904818688] <= 90
THEN '9'

ELSE '10'
END
```

#### Half Mark
- **Internal Name:** `[Calculation_1011339627307839492]`
- **Type:** real (measure)
- **Formula Length:** 99 chars
```tableau
IF  [Calculation_707909602407251978] = INT(SIZE()/2)
THEN [Calculation_3571847113529720834]+0.1
END
```

#### Half Mark on 100
- **Internal Name:** `[Half Mark (copy)_1011339627314307081]`
- **Type:** integer (measure)
- **Formula Length:** 63 chars
```tableau
IF  [Calculation_707909602407251978] = INT(SIZE()/2)
THEN 1
END
```

#### Hours per Customer
- **Internal Name:** `[Hours per Device (copy)_3053862764002668551]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_3053862763991289858]/[Calculation_3053862763989266432]
```

#### Hours per Customer (copy 2)
- **Internal Name:** `[Hours per Customer (copy 2)_902408825742340096]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_3053862763991289858]/[Calculation_3053862763989266432]
```

#### Hours per Customer (copy)
- **Internal Name:** `[Hours per Customer (copy)_395472387108667394]`
- **Type:** real (measure)
- **Formula Length:** 89 chars
```tableau
//Hours per Customer 
[Calculation_3053862763991289858]/[Calculation_3053862763989266432]
```

#### Hours Per Customer (Most Recent Period)
- **Internal Name:** `[Sitting Duration (Hours) (Most Recent Period) (copy)_810718307357732865]`
- **Type:** real (measure)
- **Formula Length:** 738 chars
```tableau
(SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [sitting_duration]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [sitting_duration]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [sitting_duration]
END)/60/60)
/
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [martian_id]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [martian_id]

END)
```

#### Hours Per Customer (Most Recent Period, Comparison)
- **Internal Name:** `[Calculation_810718307358842882]`
- **Type:** real (measure)
- **Formula Length:** 1364 chars
```tableau
(SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [sitting_duration]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [sitting_duration]
END)/60/60)
/
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [martian_id]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [martian_id]


END)
```

#### Hours Per Customer (Most Recent Period, Variance #)
- **Internal Name:** `[Sitting Duration (Hours) (Most Recent Period, Variance #) (copy)_1053701581007265792]`
- **Type:** real (measure)
- **Formula Length:** 114 chars
```tableau
ZN([Sitting Duration (Hours) (Most Recent Period) (copy)_810718307357732865])-ZN([Calculation_810718307358842882])
```

#### Hours Per Customer (Most Recent Period, Variance %)
- **Internal Name:** `[Sitting Duration (Hours) (Most Recent Period, Variance %) (copy)_1053701581007265793]`
- **Type:** real (measure)
- **Formula Length:** 120 chars
```tableau
ZN(([Sitting Duration (Hours) (Most Recent Period) (copy)_810718307357732865]))/ZN(([Calculation_810718307358842882]))-1
```

#### Hours per Customer in Application Group Customers
- **Internal Name:** `[Calculation_304274494673506309]`
- **Type:** real (measure)
- **Formula Length:** 193 chars
```tableau
// Average Hours per Customer in Application Group Customers
IF [Calculation_304274494673010692] != 0 THEN
    [Calculation_304274494672719875] / [Calculation_304274494673010692]
ELSE
    0
END
```

#### Hours per Customer in Application Group Customers (Matrix)
- **Internal Name:** `[Hours per Customer in Application Group Customers (copy)_883831477292949505]`
- **Type:** real (measure)
- **Formula Length:** 1456 chars
```tableau
// Average Hours per Customer in Loyal Customers
// Average Hours per Customer in Application Group Customers
IF [Calculation_304274494673010692] != 0 THEN
    (SUM(
        IF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Daily' 
           AND [sitting_start_date] = [Parameters].[Parameter 11]
        THEN 
            [sitting_duration]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Weekly' 
           AND [Max Week Condition (Full Week) (copy)_883831477294800899] = TRUE
        THEN 
            [sitting_duration]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Monthly' 
           AND [Max Month Condition (Full Month) (copy)_883831477294899204] = TRUE
        THEN 
            [sitting_duration]
        END
    ) / 60 / 60) / 
    COUNTD(
        IF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Daily' 
           AND [sitting_start_date] = [Parameters].[Parameter 11]
        THEN 
            [martian_id]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Weekly' 
           AND [Max Week Condition (Full Week) (copy)_883831477294800899] = TRUE
        THEN 
            [martian_id]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Monthly' 
           AND [Max Month Condition (Full Month) (copy)_883831477294899204] = TRUE
        THEN 
            [martian_id]
        END
    )
ELSE
    0
END
```

#### Hours per Customer in Loyal Customers
- **Internal Name:** `[Calculation_304274494674182152]`
- **Type:** real (measure)
- **Formula Length:** 181 chars
```tableau
// Average Hours per Customer in Loyal Customers
IF [Calculation_304274494674010119] != 0 THEN
    [Calculation_304274494673891334] / [Calculation_304274494674010119]
ELSE
    0
END
```

#### Hours per Customer in Loyal Customers (Matrix)
- **Internal Name:** `[Hours per Customer in Loyal Customers (copy)_883831477293191170]`
- **Type:** real (measure)
- **Formula Length:** 1395 chars
```tableau
// Average Hours per Customer in Loyal Customers
IF [Calculation_304274494674010119] != 0 THEN
    (SUM(
        IF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Daily' 
           AND [sitting_start_date] = [Parameters].[Parameter 11]
        THEN 
            [sitting_duration]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Weekly' 
           AND [Max Week Condition (Full Week) (copy)_883831477294800899] = TRUE
        THEN 
            [sitting_duration]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Monthly' 
           AND [Max Month Condition (Full Month) (copy)_883831477294899204] = TRUE
        THEN 
            [sitting_duration]
        END
    ) / 60 / 60) / 
    COUNTD(
        IF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Daily' 
           AND [sitting_start_date] = [Parameters].[Parameter 11]
        THEN 
            [martian_id]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Weekly' 
           AND [Max Week Condition (Full Week) (copy)_883831477294800899] = TRUE
        THEN 
            [martian_id]
        ELSEIF [Parameters].[Date Granularity (copy)_883831477289508864] = 'Monthly' 
           AND [Max Month Condition (Full Month) (copy)_883831477294899204] = TRUE
        THEN 
            [martian_id]
        END
    )
ELSE
    0
END
```

#### Hours per Device
- **Internal Name:** `[Calculation_3053862763991588867]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_3053862763991289858]/[Calculation_3053862763989721089]
```

#### Hours Per Device (Most Recent Period)
- **Internal Name:** `[Hours Per Customer (Most Recent Period) (copy)_1053701581007577091]`
- **Type:** real (measure)
- **Formula Length:** 762 chars
```tableau
(SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [sitting_duration]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [sitting_duration]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [sitting_duration]
END)/60/60)
/
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [device_mac_address]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [device_mac_address]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [device_mac_address]

END)
```

#### Hours Per Device (Most Recent Period, Comparison)
- **Internal Name:** `[Hours Per Customer (Most Recent Period, Comparison) (copy)_1053701581007577090]`
- **Type:** real (measure)
- **Formula Length:** 1388 chars
```tableau
(SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [sitting_duration]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [sitting_duration]
END)/60/60)
/
COUNTD(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [device_mac_address]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [device_mac_address]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [martian_id]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [device_mac_address]


END)
```

#### Hours Per Device (Most Recent Period, Variance #)
- **Internal Name:** `[Hours Per Customer (Most Recent Period, Variance #) (copy)_1053701581007577092]`
- **Type:** real (measure)
- **Formula Length:** 157 chars
```tableau
ZN([Hours Per Customer (Most Recent Period) (copy)_1053701581007577091])-ZN([Hours Per Customer (Most Recent Period, Comparison) (copy)_1053701581007577090])
```

#### Hours Per Device (Most Recent Period, Variance %)
- **Internal Name:** `[Hours Per Customer (Most Recent Period, Variance %) (copy)_1053701581007577093]`
- **Type:** real (measure)
- **Formula Length:** 163 chars
```tableau
ZN(([Hours Per Customer (Most Recent Period) (copy)_1053701581007577091]))/ZN(([Hours Per Customer (Most Recent Period, Comparison) (copy)_1053701581007577090]))-1
```

#### Hours per Loyal  vs Hours per Average 
- **Internal Name:** `[Calculation_304274494694125581]`
- **Type:** real (measure)
- **Formula Length:** 65 chars
```tableau
[Calculation_304274494674182152]/[Calculation_304274494673506309]
```

#### Hubbl Harminozers
- **Internal Name:** `[Parameter 6]`
- **Type:** real (measure)
- **Formula Length:** 3 chars
```tableau
0.5
```

#### Hubbl Harmoniser %age
- **Internal Name:** `[Hubbl Hero %age (copy)_292734004031107079]`
- **Type:** real (measure)
- **Formula Length:** 30 chars
```tableau
[Parameters].[Parameter 6]*100
```

#### Hubbl Harmonizer Tooltip
- **Internal Name:** `[Calculation_217017246907187202]`
- **Type:** string (dimension)
- **Formula Length:** 350 chars
```tableau
// Hubbl Harmonizer Tooltip
IF [Calculation_1872934503202254851] = 'Hubbl Harmonizers' THEN
    'Hubbl Harmonizer: A Customer who has watched between ' 
    + STR([Parameters].[Parameter 6] * 100) + '%' 
    + ' and ' 
    + STR([Parameters].[Parameter 4 1] * 100) + '%' 
    + ' of their total time watching ' 
    + [Parameters].[Parameter 1 1]
END
```

#### Hubbl Hero %age
- **Internal Name:** `[Calculation_292734004031045638]`
- **Type:** real (measure)
- **Formula Length:** 32 chars
```tableau
[Parameters].[Parameter 1 4]*100
```

#### Hubbl Hero Tooltip
- **Internal Name:** `[Calculation_217017246907346948]`
- **Type:** string (dimension)
- **Formula Length:** 267 chars
```tableau
// Hubbl Hero Tooltip
IF [Calculation_1872934503202254851] = 'Hubbl Heroes' THEN
    'Hubbl Hero: A Customer who has spent more than ' 
    + STR([Parameters].[Parameter 1 4] * 100) + '%' 
    + ' of their total time watching ' 
    + [Parameters].[Parameter 1 1]
END
```

#### Hubbl Heroes
- **Internal Name:** `[Parameter 1 4]`
- **Type:** real (measure)
- **Formula Length:** 4 chars
```tableau
0.75
```

#### Hubbl Horizoner %age
- **Internal Name:** `[Hubbl Harmoniser %age (copy)_292734004031246344]`
- **Type:** real (measure)
- **Formula Length:** 32 chars
```tableau
[Parameters].[Parameter 4 1]*100
```

#### Hubbl Horizoner Tooltip
- **Internal Name:** `[Calculation_217017246907265027]`
- **Type:** string (dimension)
- **Formula Length:** 349 chars
```tableau
// Hubbl Horizoner Tooltip
IF [Calculation_1872934503202254851] = 'Hubbl Horizoners' THEN
    'Hubbl Horizoner: A Customer who has watched between ' 
    + STR([Parameters].[Parameter 4 1] * 100) + '%' 
    + ' and ' 
    + STR([Parameters].[Parameter 1 4] * 100) + '%' 
    + ' of their total time watching ' 
    + [Parameters].[Parameter 1 1]
END
```

#### Hubbl Horizoners
- **Internal Name:** `[Parameter 4 1]`
- **Type:** real (measure)
- **Formula Length:** 3 chars
```tableau
0.6
```

#### Hubbl Hunters Tooltip
- **Internal Name:** `[Calculation_217017246907052033]`
- **Type:** string (dimension)
- **Formula Length:** 274 chars
```tableau
// Hubbl Hunters Tooltip
IF [Calculation_1872934503202254851] = 'Hubbl Hunters' THEN
    'Hubbl Hunters: A Customer who has watched less than ' 
    + STR([Parameters].[Parameter 6] * 100) + '%' 
    + ' of their total time watching ' 
    + [Parameters].[Parameter 1 1]
END
```

#### In Set - Customers with 3 Applications
- **Internal Name:** `[Calculation_511158602869104645]`
- **Type:** integer (measure)
- **Formula Length:** 93 chars
```tableau
//In Set - Customers with 3 Applications
IF [Customers with 3 Applications] THEN 1 ELSE 0 END
```

#### Index
- **Internal Name:** `[Calculation_707909602407251978]`
- **Type:** integer (measure)
- **Formula Length:** 7 chars
```tableau
INDEX()
```

#### Jitter
- **Internal Name:** `[Calculation_624311541034962949]`
- **Type:** real (measure)
- **Formula Length:** 13 chars
```tableau
AVG(RANDOM())
```

#### Last Day of Month
- **Internal Name:** `[Calculation_2136395117555425280]`
- **Type:** boolean (dimension)
- **Formula Length:** 591 chars
```tableau
IF (DATEPART('month',[sitting_start_date]) = DATEPART('month',[Calculation_67624394623176705])
AND DATEPART('year',[sitting_start_date]) = DATEPART('year',[Calculation_67624394623176705]))
THEN [sitting_start_date] = [Calculation_67624394623176705]

//ELSEIF (DATEPART('month',[Summary Date]) = DATEPART('month',[Date Selector])    ///--> Makes it non-static while using custom dates (will change to mid-month etc)///
//AND DATEPART('year',[Summary Date]) = DATEPART('year',[Date Selector]))
//THEN [Summary Date] = [Date Selector]

ELSE DAY(DATEADD('day', 1, [sitting_start_date])) = 1

END
```

#### Last Day of Week
- **Internal Name:** `[Calculation_2136395117564108806]`
- **Type:** boolean (dimension)
- **Formula Length:** 497 chars
```tableau
IF DATEPART('week',[sitting_start_date]) = DATEPART('week',[Calculation_67624394623176705])
THEN DATEPART('weekday',[sitting_start_date]) = DATEPART('weekday',[Calculation_67624394623176705])

///ELSEIF DATEPART('week',[Summary Date]) = DATEPART('week',[Date Selector])        ///--> Makes it non-static while using custom dates (will change to midweek etc)///
///THEN DATEPART('weekday',[Summary Date]) = DATEPART('weekday',[Date Selector])

ELSE DatePart('weekday',[sitting_start_date]) = 1

END
```

#### Less Than Today?
- **Internal Name:** `[Calculation_5684879741228298245]`
- **Type:** boolean (dimension)
- **Formula Length:** 29 chars
```tableau
[sitting_start_date]< TODAY()
```

#### Loyal Customers in Each Application Group Calc
- **Internal Name:** `[Calculation_217298725825982466]`
- **Type:** string (dimension)
- **Formula Length:** 304 chars
```tableau
// Loyal Customers in Each Application Group Calc
{ FIXED [martian_id] : 
MAX(
    IF [Customer Sitting Duration by Application Group (Fixed) (copy)_1385138403867353094] = [Customer Sitting Duration by Application Group (Max) (copy)_1385138403867889671]
    THEN [Calculation_760545428354056192] 
END
) }
```

#### MAGIC FILTER FOR THE SIGHT 
- **Internal Name:** `[Calculation_728457287732604928]`
- **Type:** boolean (dimension)
- **Formula Length:** 58 chars
```tableau
//MAGIC FILTER 
[martian_id] = [Parameters].[Parameter 14]
```

#### Martian Hours (Most Recent Period)
- **Internal Name:** `[Calculation_1053701581012385799]`
- **Type:** real (dimension)
- **Formula Length:** 91 chars
```tableau
ROUND({ FIXED [martian_id] : [Customers (Most Recent Period) (copy)_287878538023673856]},1)
```

#### Max %
- **Internal Name:** `[Calculation_1011339627307401219]`
- **Type:** real (measure)
- **Formula Length:** 45 chars
```tableau
WINDOW_MAX([Calculation_3571847113529720834])
```

#### Max Date
- **Internal Name:** `[Calculation_67624394623176705]`
- **Type:** date (dimension)
- **Formula Length:** 132 chars
```tableau
{FIXED :MAX(IF [sitting_start_date] <= TODAY() THEN [sitting_start_date] END)}

/*{FIXED :MAX(IF [Date] <= NOW() THEN [Date] END)}*/
```

#### Max Date Prior Day Condition
- **Internal Name:** `[SDLW Condition (copy)_939985748831957014 1]`
- **Type:** boolean (dimension)
- **Formula Length:** 72 chars
```tableau
[sitting_start_date] = DATEADD('day',-1,[Calculation_67624394623176705])
```

#### Max Date SDLW Condition
- **Internal Name:** `[Max Day Condition (copy)_939985748831682581]`
- **Type:** boolean (dimension)
- **Formula Length:** 72 chars
```tableau
[sitting_start_date] = DATEADD('day',-7,[Calculation_67624394623176705])
```

#### Max Date Yesterday Condition
- **Internal Name:** `[SDLW Condition (copy)_939985748831957014]`
- **Type:** boolean (dimension)
- **Formula Length:** 72 chars
```tableau
[sitting_start_date] = DATEADD('day',-1,[Calculation_67624394623176705])
```

#### Max Days Since Last Used
- **Internal Name:** `[Calculation_1227019800924581892]`
- **Type:** integer (measure)
- **Formula Length:** 49 chars
```tableau
{ FIXED : MAX([Calculation_1227019800923635715])}
```

#### Max Month Condition (Full Month)
- **Internal Name:** `[Calculation_4588394028455895042]`
- **Type:** boolean (dimension)
- **Formula Length:** 228 chars
```tableau
DATETRUNC('month',[sitting_start_date]) < DATETRUNC('month',DATEADD('day',-1,[Calculation_67624394623176705])) 
AND DATETRUNC('month',[sitting_start_date]) > DATETRUNC('month',DATEADD('month',-2,[Calculation_67624394623176705]))
```

#### Max Month Condition (Full Month) S3
- **Internal Name:** `[Max Month Condition (Full Month) (copy)_883831477294899204]`
- **Type:** boolean (dimension)
- **Formula Length:** 220 chars
```tableau
DATETRUNC('month',[sitting_start_date]) < DATETRUNC('month',DATEADD('day',-1,[Parameters].[Parameter 11])) 
AND DATETRUNC('month',[sitting_start_date]) > DATETRUNC('month',DATEADD('month',-2,[Parameters].[Parameter 11]))
```

#### Max Month Condition (Prior Full Month)
- **Internal Name:** `[Calculation_4588394028586532869]`
- **Type:** boolean (dimension)
- **Formula Length:** 230 chars
```tableau
DATETRUNC('month',[sitting_start_date]) < DATETRUNC('month',DATEADD('month',-1,[Calculation_67624394623176705])) 
AND DATETRUNC('month',[sitting_start_date]) > DATETRUNC('month',DATEADD('month',-3,[Calculation_67624394623176705]))
```

#### Max Week Condition (Full Week)
- **Internal Name:** `[Calculation_4588394028454006784]`
- **Type:** boolean (dimension)
- **Formula Length:** 240 chars
```tableau
DATETRUNC('week',[sitting_start_date]) < DATETRUNC('week',DATEADD('day',1,[Calculation_67624394623176705])) 
AND DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-1,DATEADD('day',1,[Calculation_67624394623176705])))
```

#### Max Week Condition (Full Week) S3
- **Internal Name:** `[Max Week Condition (Full Week) (copy)_883831477294800899]`
- **Type:** boolean (dimension)
- **Formula Length:** 232 chars
```tableau
DATETRUNC('week',[sitting_start_date]) < DATETRUNC('week',DATEADD('day',1,[Parameters].[Parameter 11])) 
AND DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-1,DATEADD('day',1,[Parameters].[Parameter 11])))
```

#### Max Week Condition (Prior Full Week)
- **Internal Name:** `[Calculation_4588394028582166532]`
- **Type:** boolean (dimension)
- **Formula Length:** 258 chars
```tableau
DATETRUNC('week',[sitting_start_date]) < DATETRUNC('week',DATEADD('week',-1,DATEADD('day',1,[Calculation_67624394623176705])))
AND DATETRUNC('week',[sitting_start_date]) >= DATETRUNC('week',DATEADD('week',-2,DATEADD('day',1,[Calculation_67624394623176705])))
```

#### Min Application Group % (Of Base)
- **Internal Name:** `[Calculation_707909602382761993]`
- **Type:** real (measure)
- **Formula Length:** 47 chars
```tableau
WINDOW_MIN(([Calculation_3571847113529720834]))
```

#### MIN(0.0)
- **Internal Name:** `[Calculation_616711716993359873]`
- **Type:** real (measure)
- **Formula Length:** 8 chars
```tableau
MIN(0.0)
```

#### Monthly Comparison
- **Internal Name:** `[Parameter 4]`
- **Type:** string (measure)
- **Formula Length:** 13 chars
```tableau
"Prior Month"
```

#### Most Recent
- **Internal Name:** `[Calculation_1527001805187780616]`
- **Type:** datetime (dimension)
- **Formula Length:** 130 chars
```tableau
{ FIXED :max( if [most_recent_5min_flag (live_subscription_new_test)] = 1 then [datetime_5min (live_subscription_new_test)] END) }
```

#### node links
- **Internal Name:** `[node subcategories (copy)_472315056751288322]`
- **Type:** string (measure)
- **Formula Length:** 93 chars
```tableau
'{ "source": "'+min([Calculation_760545428354056192])+'", "target":"'+min([martian_id])+'"},'
```

#### node manufacturer
- **Internal Name:** `[Calculation_1098596879908593666]`
- **Type:** string (measure)
- **Formula Length:** 203 chars
```tableau
'{ "Martian Id": "'+min([martian_id])+'", "Houses":"'+STR(min([Brands Per Customer (copy)_984599510882832394]))+'", "Rank":"'+STR(INDEX())+'", "Loyal House":"'+min([Calculation_217298725825982466])+'"},'
```

#### node subcategories
- **Internal Name:** `[node manufacturer (copy)_472315056748961792]`
- **Type:** string (measure)
- **Formula Length:** 193 chars
```tableau
'{ "Martian Id": "'+min([Calculation_760545428354056192])+'", "Houses":"'+STR((COUNTD([martian_id])))+'", "Rank":"'+STR(INDEX())+'", "Loyal House":"'+min([Calculation_760545428354056192])+'"},'
```

#### Number of Customers for AP Group count
- **Internal Name:** `[Applications Groups Per Customer (Distinct) (copy)_920141741492146180]`
- **Type:** integer (measure)
- **Formula Length:** 117 chars
```tableau
//Number of Customers for Each Group

{ FIXED [Brands Per Customer (copy)_984599510882832394]: COUNTD([martian_id]) }
```

#### Number of Customers for AP Group count (THE INTRO)
- **Internal Name:** `[Number of Customers for AP Group count (copy)_797700131675668480]`
- **Type:** integer (measure)
- **Formula Length:** 174 chars
```tableau
//Number of Customers for Each Group

{ FIXED [Brands Per Customer (copy)_984599510882832394], [Date Range for S3 THE SIGHT (copy)_995295565280477184]: COUNTD([martian_id]) }
```

#### Numeric Application Group Sort
- **Internal Name:** `[Calculation_1385138403844911107]`
- **Type:** integer (measure)
- **Formula Length:** 560 chars
```tableau
// Numeric Application Group Sort
CASE [Calculation_760545428354056192]
    WHEN "Binge" THEN 1
    WHEN "Kayo" THEN 2
    WHEN "Lifestyle" THEN 3
    WHEN "Flash" THEN 4
    WHEN "Netflix" THEN 5
    WHEN "Apple Tv" THEN 6
    WHEN "Disney" THEN 7
    WHEN "Prime Video" THEN 8
    WHEN "Stan" THEN 9
    WHEN "Optussport" THEN 10
    WHEN "ABC" THEN 11
    WHEN "Channel 7 Group" THEN 12
    WHEN "Channel 9 Group" THEN 13
    WHEN "Channel 10 Group" THEN 14
    WHEN "SBS" THEN 15
    WHEN "Youtube" THEN 16
    ELSE 17  // Handles any groups not listed
END
```

#### Numeric Application Type Calc
- **Internal Name:** `[Calculation_1385138403838164993]`
- **Type:** integer (measure)
- **Formula Length:** 179 chars
```tableau
// Numeric Application Type Calc used for Sort by Field Min Max
CASE [Application Type Calc (copy)_1385138403834327040]
    WHEN "FTA" THEN 2
    WHEN "Paid" THEN 1
    ELSE 3
END
```

#### p.THE NOBLE HOUSES SWAP
- **Internal Name:** `[p.STREAMING APP SWAP (copy)_1536008995235618818]`
- **Type:** string (measure)
- **Formula Length:** 16 chars
```tableau
"STC GOLDHOUSES"
```

#### Percentage of Loyal Customers by Application Group:
- **Internal Name:** `[Calculation_217298725852897291]`
- **Type:** real (measure)
- **Formula Length:** 120 chars
```tableau
//Percentage of Loyal Customers by Application Group:
[Calculation_217298725827448836] /[Calculation_217298725856624653]
```

#### Period Title
- **Internal Name:** `[Calculation_2321042662112776195 1]`
- **Type:** string (dimension)
- **Formula Length:** 1303 chars
```tableau
'For Period: '
+
{ FIXED  : MAX(
IF [Parameters].[Parameter 2 2] = 'Daily'
AND [Calculation_67624394623176705] = [sitting_start_date] 
THEN [Custom Date (For Tables) (copy)_596727010713600002]
ELSEIF [Parameters].[Parameter 2 2] = 'Weekly' 
AND [Calculation_4588394028454006784] = TRUE 
THEN [Custom Date (For Tables) (copy)_596727010713600002]

ELSEIF [Parameters].[Parameter 2 2] = 'Monthly' 
AND [Calculation_4588394028455895042] = TRUE 
THEN [Custom Date (For Tables) (copy)_596727010713600002]
END)}
+
' vs '
+
{ FIXED : MAX(
IF [Parameters].[Parameter 2 2] = 'Daily'
AND [Parameters].[Parameter 1 3 1] = 'Prior Day' 
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [Custom Date (For Tables) (copy)_596727010713600002]

ELSEIF [Parameters].[Parameter 2 2] = 'Daily'
AND [Parameters].[Parameter 1 3 1] = 'SDLW' 
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [Custom Date (For Tables) (copy)_596727010713600002]

ELSEIF [Parameters].[Parameter 2 2] = 'Weekly' 
AND [Parameters].[Parameter 2] = 'Prior Week'
AND [Calculation_4588394028582166532] = TRUE 
THEN [Custom Date (For Tables) (copy)_596727010713600002]

ELSEIF [Parameters].[Parameter 2 2] = 'Monthly' 
AND [Calculation_4588394028586532869] = TRUE 
THEN [Custom Date (For Tables) (copy)_596727010713600002]

END)}
```

#### Rank
- **Internal Name:** `[Calculation_2353271548777369608]`
- **Type:** integer (measure)
- **Formula Length:** 7 chars
```tableau
INDEX()
```

#### Rank mid
- **Internal Name:** `[Calculation_944067124119777287]`
- **Type:** integer (measure)
- **Formula Length:** 47 chars
```tableau
RANK([Calculation_3053862763991289858], 'desc')
```

#### Rank Table
- **Internal Name:** `[Calculation_2353271548777603081]`
- **Type:** string (measure)
- **Formula Length:** 102 chars
```tableau
IF [Calculation_2353271548777369608] > 10 THEN 'Other'
ELSE STR([Calculation_2353271548777369608]) END
```

#### Recency Group
- **Internal Name:** `[Calculation_1227019800928563208]`
- **Type:** string (dimension)
- **Formula Length:** 685 chars
```tableau
IF 
[Days Since Last Used (%) (copy)_1227019800928325639] <=10
THEN '1'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=20
THEN '2'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=30
THEN '3'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=40
THEN '4'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=50
THEN '5'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=60
THEN '6'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=70
THEN '7'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=80
THEN '8'
ELSEIF
[Days Since Last Used (%) (copy)_1227019800928325639] <=90
THEN '9'
ELSE '10'
END
```

#### Refresh Button
- **Internal Name:** `[Calculation_3268135590308151299]`
- **Type:** string (dimension)
- **Formula Length:** 15 chars
```tableau
'Refresh Story'
```

#### Retention Rate by Month
- **Internal Name:** `[Calculation_984599510870401027]`
- **Type:** real (measure)
- **Formula Length:** 59 chars
```tableau
COUNTD([martian_id])/ SUM([Calculation_984599510869839874])
```

#### Retention Rate by Week
- **Internal Name:** `[Retention Rate by Month (copy)_984599510876610568]`
- **Type:** real (measure)
- **Formula Length:** 80 chars
```tableau
COUNTD([martian_id])/ SUM([Customers per First Month (copy)_984599510874435590])
```

#### Rows
- **Internal Name:** `[Calculation_707909602407514124]`
- **Type:** integer (measure)
- **Formula Length:** 68 chars
```tableau
INT(([Calculation_707909602407251978]-1)/[Parameters].[Parameter 5])
```

#### S3.App1
- **Internal Name:** `[Application 1 (copy)_511158602932961324]`
- **Type:** string (measure)
- **Formula Length:** 8 chars
```tableau
"Disney"
```

#### S3.App2
- **Internal Name:** `[Application 2 (copy)_511158602932961323]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Binge"
```

#### S3.App3
- **Internal Name:** `[Application 3 (copy)_511158602932961322]`
- **Type:** string (measure)
- **Formula Length:** 6 chars
```tableau
"Kayo"
```

#### S4.App1
- **Internal Name:** `[Application 1 (copy)_511158602920685584]`
- **Type:** string (measure)
- **Formula Length:** 17 chars
```tableau
"Channel 7 Group"
```

#### S4.App2
- **Internal Name:** `[Application 2 (copy)_511158602920685583]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Flash"
```

#### S4.App3
- **Internal Name:** `[Application 3 (copy)_511158602920685582]`
- **Type:** string (measure)
- **Formula Length:** 8 chars
```tableau
"Disney"
```

#### S4.App4
- **Internal Name:** `[S4.App3 (copy)_511158602921807892]`
- **Type:** string (measure)
- **Formula Length:** 10 chars
```tableau
"Apple Tv"
```

#### S5.App1
- **Internal Name:** `[Application 1 (copy) (copy)_511158602920865809]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Binge"
```

#### S5.App2
- **Internal Name:** `[Application 2 (copy) (copy)_511158602920865810]`
- **Type:** string (measure)
- **Formula Length:** 6 chars
```tableau
"Kayo"
```

#### S5.App3
- **Internal Name:** `[Application 3 (copy) (copy)_511158602920865811]`
- **Type:** string (measure)
- **Formula Length:** 7 chars
```tableau
"Flash"
```

#### S5.App4
- **Internal Name:** `[S5.App3 (copy)_511158602922057749]`
- **Type:** string (measure)
- **Formula Length:** 11 chars
```tableau
"Lifestyle"
```

#### S5.App5
- **Internal Name:** `[S5.App4 (copy)_511158602922127382]`
- **Type:** string (measure)
- **Formula Length:** 9 chars
```tableau
"Youtube"
```

#### Selected Bundle Filter
- **Internal Name:** `[Calculation_511158602912018444]`
- **Type:** string (dimension)
- **Formula Length:** 342 chars
```tableau
//Selected Bundle Filter
IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] OR [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_929148943113908259] OR [Calculation_760545428354056192] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] THEN
    [Calculation_760545428354056192]
ELSE
    NULL
END
```

#### Selected Bundle Names
- **Internal Name:** `[Calculation_511158602900013065]`
- **Type:** string (dimension)
- **Formula Length:** 185 chars
```tableau
//Selected Bundle Names
[Parameters].[Parameter 9] + ", " + [Parameters].[Application 1 (copy)_929148943113908259] + ", " + [Parameters].[Application 1 (copy) (copy)_929148943113916452]
```

#### Selected Bundle S3 Filter
- **Internal Name:** `[Selected Bundle S4 Filter (copy)_511158602935144500]`
- **Type:** string (dimension)
- **Formula Length:** 366 chars
```tableau
//Selected Bundle S3 Filter
IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_511158602932961324] OR [Calculation_760545428354056192] = [Parameters].[Application 2 (copy)_511158602932961323] OR [Calculation_760545428354056192] = [Parameters].[Application 3 (copy)_511158602932961322] THEN
    [Calculation_760545428354056192]
ELSE
    NULL
END
```

#### Selected Bundle S3 Names
- **Internal Name:** `[Selected Bundle S4 Names (copy)_511158602934882355]`
- **Type:** string (dimension)
- **Formula Length:** 209 chars
```tableau
//Selected Bundle S3 Names
[Parameters].[Application 1 (copy)_511158602932961324] + ", " + [Parameters].[Application 2 (copy)_511158602932961323] + ", " + [Parameters].[Application 3 (copy)_511158602932961322]
```

#### Selected Bundle S4 Filter
- **Internal Name:** `[Selected Bundle Filter (copy)_511158602926710814]`
- **Type:** string (dimension)
- **Formula Length:** 453 chars
```tableau
//Selected Bundle S4 Filter
IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_511158602920685584] OR [Calculation_760545428354056192] = [Parameters].[Application 2 (copy)_511158602920685583] OR [Calculation_760545428354056192] = [Parameters].[Application 3 (copy)_511158602920685582] OR [Calculation_760545428354056192] = [Parameters].[S4.App3 (copy)_511158602921807892] THEN
    [Calculation_760545428354056192]
ELSE
    NULL
END
```

#### Selected Bundle S4 Names
- **Internal Name:** `[Selected Bundle Names (copy)_511158602925420573]`
- **Type:** string (dimension)
- **Formula Length:** 267 chars
```tableau
//Selected Bundle S4 Names
[Parameters].[Application 1 (copy)_511158602920685584] + ", " + [Parameters].[Application 2 (copy)_511158602920685583] + ", " + [Parameters].[Application 3 (copy)_511158602920685582] + ", " + [Parameters].[S4.App3 (copy)_511158602921807892]
```

#### Selected Bundle S5 Filter
- **Internal Name:** `[Selected Bundle S4 Filter (copy)_511158602932420649]`
- **Type:** string (dimension)
- **Formula Length:** 561 chars
```tableau
//Selected Bundle S5 Filter
IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy) (copy)_511158602920865809] OR [Calculation_760545428354056192] = [Parameters].[Application 2 (copy) (copy)_511158602920865810] OR [Calculation_760545428354056192] = [Parameters].[Application 3 (copy) (copy)_511158602920865811] OR [Calculation_760545428354056192] = [Parameters].[S5.App3 (copy)_511158602922057749] OR [Calculation_760545428354056192] = [Parameters].[S5.App4 (copy)_511158602922127382] THEN
    [Calculation_760545428354056192]
ELSE
    NULL
END
```

#### Selected Bundle S5 Names
- **Internal Name:** `[Selected Bundle S4 Names (copy)_511158602931871784]`
- **Type:** string (dimension)
- **Formula Length:** 346 chars
```tableau
//Selected Bundle S5 Names
[Parameters].[Application 1 (copy) (copy)_511158602920865809] + ", " + [Parameters].[Application 2 (copy) (copy)_511158602920865810] + ", " + [Parameters].[Application 3 (copy) (copy)_511158602920865811] + ", " + [Parameters].[S5.App3 (copy)_511158602922057749] + ", " + [Parameters].[S5.App4 (copy)_511158602922127382]
```

#### Sitting Duration (Hours)
- **Internal Name:** `[Calculation_3053862763991289858]`
- **Type:** real (measure)
- **Formula Length:** 29 chars
```tableau
SUM([sitting_duration])/60/60
```

#### Sitting Duration (Hours) (copy)
- **Internal Name:** `[Sitting Duration (Hours) (copy)_304274494672273410]`
- **Type:** real (measure)
- **Formula Length:** 56 chars
```tableau
//Sitting Duration (Hours)
SUM([sitting_duration])/60/60
```

#### Sitting Duration (Hours) (Fixed Custom Date)
- **Internal Name:** `[Calculation_2353271548838129675]`
- **Type:** real (measure)
- **Formula Length:** 97 chars
```tableau
{ FIXED [Custom Date (For Tables) (copy)_596727010713600002] : [Calculation_3053862763991289858]}
```

#### Sitting Duration (Hours) (Most Recent Period)
- **Internal Name:** `[Customers (Most Recent Period) (copy)_287878538023673856]`
- **Type:** real (measure)
- **Formula Length:** 378 chars
```tableau
SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [sitting_duration]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [sitting_duration]

END)/60/60
```

#### Sitting Duration (Hours) (Most Recent Period, Comparison)
- **Internal Name:** `[Customers (Most Recent Period, Comparison) (copy)_287878538023673857]`
- **Type:** real (measure)
- **Formula Length:** 694 chars
```tableau
SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [sitting_duration]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [sitting_duration]


END)/60/60
```

#### Sitting Duration (Hours) (Most Recent Period, Comparison, Fixed Brand)
- **Internal Name:** `[Sitting Duration (Hours) (Most Recent Period, Comparison) (copy)_2353271548838887437]`
- **Type:** real (measure)
- **Formula Length:** 730 chars
```tableau
{ FIXED [Brand (Clean) (group)] :

SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [sitting_duration]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [sitting_duration]


END)/60/60}
```

#### Sitting Duration (Hours) (Most Recent Period, Comparison, Fixed)
- **Internal Name:** `[Sitting Duration (Hours) (Most Recent Period, Comparison) (copy)_2353271548839661584]`
- **Type:** real (measure)
- **Formula Length:** 706 chars
```tableau
{ FIXED :

SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'Prior Day'
AND [SDLW Condition (copy)_939985748831957014 1] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [Parameters].[Parameter 1 3 1] = 'SDLW'
AND [Max Day Condition (copy)_939985748831682581] = TRUE
THEN [sitting_duration]

ELSEIF
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Parameters].[Parameter 2] = 'Prior Week'
AND  [Calculation_4588394028582166532] = TRUE
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Parameters].[Parameter 4] = 'Prior Month'
AND  [Calculation_4588394028586532869] = TRUE
THEN [sitting_duration]


END)/60/60}
```

#### Sitting Duration (Hours) (Most Recent Period, Fixed Brand)
- **Internal Name:** `[Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548838469644]`
- **Type:** real (measure)
- **Formula Length:** 414 chars
```tableau
{FIXED [Brand (Clean) (group)] : 

SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [sitting_duration]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [sitting_duration]

END)/60/60}
```

#### Sitting Duration (Hours) (Most Recent Period, Fixed)
- **Internal Name:** `[Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548839510031]`
- **Type:** real (measure)
- **Formula Length:** 390 chars
```tableau
{ FIXED :

SUM(IF 
[Parameters].[Parameter 2 2] = 'Daily' 
AND [sitting_start_date] = [Calculation_67624394623176705]
THEN [sitting_duration]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
AND [Calculation_4588394028454006784] = TRUE
THEN [sitting_duration]
ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
AND [Calculation_4588394028455895042] = TRUE
THEN [sitting_duration]

END)/60/60}
```

#### Sitting Duration (Hours) (Most Recent Period, Variance #)
- **Internal Name:** `[Customers (Most Recent Period, Variance #) (copy)_287878538023673858]`
- **Type:** real (measure)
- **Formula Length:** 137 chars
```tableau
ZN([Customers (Most Recent Period) (copy)_287878538023673856])-ZN([Customers (Most Recent Period, Comparison) (copy)_287878538023673857])
```

#### Sitting Duration (Hours) (Most Recent Period, Variance %)
- **Internal Name:** `[Customers (Most Recent Period, Variance %) (copy)_287878538023673859]`
- **Type:** real (measure)
- **Formula Length:** 143 chars
```tableau
ZN(([Customers (Most Recent Period) (copy)_287878538023673856]))/ZN(([Customers (Most Recent Period, Comparison) (copy)_287878538023673857]))-1
```

#### Sitting Duration by Brand % (Comparison Period)
- **Internal Name:** `[Sitting Duration by Brand % (Most Recent Period) (copy)_2353271548840435730]`
- **Type:** real (measure)
- **Formula Length:** 174 chars
```tableau
[Sitting Duration (Hours) (Most Recent Period, Comparison) (copy)_2353271548838887437]
/[Sitting Duration (Hours) (Most Recent Period, Comparison) (copy)_2353271548839661584]
```

#### Sitting Duration by Brand % (Most Recent Period)
- **Internal Name:** `[Calculation_2353271548839841809]`
- **Type:** real (measure)
- **Formula Length:** 149 chars
```tableau
[Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548838469644]/[Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548839510031]
```

#### Sitting Duration by Brand (Most Recent Period, Variance pp)
- **Internal Name:** `[Calculation_2353271548840804371]`
- **Type:** real (measure)
- **Formula Length:** 117 chars
```tableau
([Calculation_2353271548839841809]-[Sitting Duration by Brand % (Most Recent Period) (copy)_2353271548840435730])*100
```

#### Sitting Hours (Customer Fixed)
- **Internal Name:** `[Calculation_1872934503201411072]`
- **Type:** real (measure)
- **Formula Length:** 57 chars
```tableau
{ FIXED [martian_id] : [Calculation_3053862763991289858]}
```

#### Sitting Hours (Customer, Brand %age)
- **Internal Name:** `[Calculation_1872934503201951746]`
- **Type:** real (dimension)
- **Formula Length:** 93 chars
```tableau
[Sitting Hours (Customer Fixed) (copy)_1872934503201812481]/[Calculation_1872934503201411072]
```

#### Sitting Hours (Customer, Brand %age) (bin)
- **Internal Name:** `[Sitting Hours (Customer, Brand %age) (bin)]`
- **Type:** integer (dimension)
- **Formula Length:** 33 chars
```tableau
[Calculation_1872934503201951746]
```

#### Sitting Hours (Most Recent Period) (Customer, Application Group, Fixed)
- **Internal Name:** `[Sitting Hours (Customer Fixed) (copy)_1872934503201812481]`
- **Type:** real (measure)
- **Formula Length:** 150 chars
```tableau
{ FIXED [martian_id], [Brand (Clean) (group)],[Calculation_1434396527230038016], [Calculation_728457287732604928] : [Calculation_3053862763991289858]}
```

#### Sittings
- **Internal Name:** `[Calculation_1053701581014433802]`
- **Type:** integer (measure)
- **Formula Length:** 27 chars
```tableau
COUNT([sitting_session_id])
```

#### Sittings Per Customer
- **Internal Name:** `[Calculation_1597792711200227329]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_1053701581014433802]/[Calculation_3053862763989266432]
```

#### Start Date for S3 THE INTRO
- **Internal Name:** `[Parameter 10]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### Start Date for S3 THE SIGHT
- **Internal Name:** `[Start Date for TV ADV (copy)_1434396527230349313]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-06-11#
```

#### STC FREE HOUSES VISIBILITY
- **Internal Name:** `[STC PAID HOUSES VISIBILITY (copy)_528610056035504129]`
- **Type:** boolean (dimension)
- **Formula Length:** 149 chars
```tableau
//STC FREE HOUSES VISIBILITY
//FREE CHART SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1536008995235618818] = "STC FREEHOUSES"
```

#### STC HIDE THE CITIZENS
- **Internal Name:** `[STC SHOW THE CITIZENS (copy)_388998465762250759]`
- **Type:** boolean (dimension)
- **Formula Length:** 91 chars
```tableau
//NETWORK CHART SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 16] = "HIDE THE CITIZENS"
```

#### STC PAID HOUSES VISIBILITY
- **Internal Name:** `[Calculation_528610056034926592]`
- **Type:** boolean (dimension)
- **Formula Length:** 149 chars
```tableau
//STC PAID HOUSES VISIBILITY
//PAID CHART SWAP CONTAINER VISIBILITY
[Parameters].[p.STREAMING APP SWAP (copy)_1536008995235618818] = "STC GOLDHOUSES"
```

#### STC SHOW THE CITIZENS
- **Internal Name:** `[Calculation_388998465761812486]`
- **Type:** boolean (dimension)
- **Formula Length:** 91 chars
```tableau
//NETWORK CHART SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 16] = "SHOW THE CITIZENS"
```

#### Subscription Comparison
- **Internal Name:** `[Calculation_1527001805187248131]`
- **Type:** integer (measure)
- **Formula Length:** 178 chars
```tableau
CASE [Parameters].[Parameter 2 1]
WHEN '1' THEN [new_subscriptions_yesterday (live_subscription_new_test)]
WHEN '2' THEN [new_subscriptions_sdlw (live_subscription_new_test)]
END
```

#### Subscription Comparison Running Total
- **Internal Name:** `[Subscription Comparison (copy)_1527001805187342340]`
- **Type:** integer (measure)
- **Formula Length:** 206 chars
```tableau
CASE [Parameters].[Parameter 2 1]
WHEN '1' THEN [new_subscriptions_yesterday_running_total (live_subscription_new_test)]
WHEN '2' THEN [new_subscriptions_sdlw_running_total (live_subscription_new_test)]
END
```

#### Summary Date - Date Trunc
- **Internal Name:** `[Calculation_3835307665889861634]`
- **Type:** date (dimension)
- **Formula Length:** 267 chars
```tableau
DATE(IF 
[Parameters].[Parameter 2 2] = 'Daily'
THEN [sitting_start_date]

ELSEIF 
[Parameters].[Parameter 2 2] = 'Weekly'
THEN DATETRUNC('week',[sitting_start_date])

ELSEIF 
[Parameters].[Parameter 2 2] = 'Monthly'
THEN DATETRUNC('month',[sitting_start_date])

END)
```

#### Target Streaming Amount (Fixed)
- **Internal Name:** `[Calculation_1040894504156344320]`
- **Type:** real (measure)
- **Formula Length:** 101 chars
```tableau
[Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548839510031]*[Parameters].[Parameter 8]
```

#### Target Streaming Amount (Fixed) (Application Group)
- **Internal Name:** `[Target Streaming Amount (Fixed) (copy)_193373349589168130]`
- **Type:** real (measure)
- **Formula Length:** 101 chars
```tableau
[Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548838469644]*[Parameters].[Parameter 8]
```

#### THE CITIZENS PARAMETER
- **Internal Name:** `[Parameter 16]`
- **Type:** string (measure)
- **Formula Length:** 16 chars
```tableau
"STC NOCITIZENS"
```

#### the SIGHT FILTER 
- **Internal Name:** `[Calculation_388998465766498313]`
- **Type:** boolean (dimension)
- **Formula Length:** 79 chars
```tableau
//Application Group Parameter Filter
[martian_id] = [Parameters].[Parameter 14]
```

#### THE SIGHT ID PARAMETER 
- **Internal Name:** `[Parameter 14]`
- **Type:** string (measure)
- **Formula Length:** 32 chars
```tableau
"auth0|6014a976b68af9006a1e0cac"
```

#### Total Customer by Date Range S3 INTRO
- **Internal Name:** `[Calculation_995295565289398274]`
- **Type:** integer (measure)
- **Formula Length:** 100 chars
```tableau
{ FIXED : COUNTD(IF [Date Range for S3 THE SIGHT (copy)_995295565280477184] THEN [martian_id] END) }
```

#### Total Customer by Date Trunc
- **Internal Name:** `[Calculation_3571847113529511937]`
- **Type:** integer (measure)
- **Formula Length:** 78 chars
```tableau
{ FIXED [Calculation_3835307665889861634] : [Calculation_3053862763989266432]}
```

#### Total Customer by Fixed
- **Internal Name:** `[Total Customer by Date Trunc (copy)_193373349625212937]`
- **Type:** integer (measure)
- **Formula Length:** 44 chars
```tableau
{ FIXED : [Calculation_3053862763989266432]}
```

#### Total Customers by Application Group Calc
- **Internal Name:** `[Calculation_217298725856624653]`
- **Type:** integer (measure)
- **Formula Length:** 269 chars
```tableau
// Total Customers by Application Group
COUNTD(
    IF [Parameters].[Application Group (copy)_217298725824434176] = "All" 
    OR [Calculation_760545428354056192] = [Parameters].[Application Group (copy)_217298725824434176]
    THEN [martian_id]
    ELSE NULL
    END
)
```

#### Total Customers in Application Group
- **Internal Name:** `[Calculation_304274494673010692]`
- **Type:** integer (measure)
- **Formula Length:** 269 chars
```tableau
// Total Customers in Application Group Calc
COUNTD(
    IF [Parameters].[Application Group (copy)_217298725824434176] = "All" OR [Calculation_760545428354056192] = [Parameters].[Application Group (copy)_217298725824434176]
    THEN [martian_id]
    ELSE NULL
    END
)
```

#### Total Customers Using Bundle
- **Internal Name:** `[Calculation_906067995148365829]`
- **Type:** integer (measure)
- **Formula Length:** 89 chars
```tableau
// Sum the number of customers meeting the criteria
SUM([Calculation_906067995146158080])
```

#### Total Customers Using Bundle and in Set
- **Internal Name:** `[Total Customers Using Bundle (copy)_511158602868367364]`
- **Type:** integer (measure)
- **Formula Length:** 212 chars
```tableau
// Sum the number of customers meeting the criteria
// Use an LOD expression to ensure the count is not affected by additional dimensions
{ FIXED : SUM([Customer Uses Selected Bundle (copy)_511158602867851267]) }
```

#### Total Customers Using Bundle S3
- **Internal Name:** `[Total Customers Using Bundle S4 (copy)_511158602934054960]`
- **Type:** integer (measure)
- **Formula Length:** 117 chars
```tableau
// Sum the number of customers meeting the criteria
SUM([Customer Uses Selected Bundle S4 (copy)_511158602934132785])
```

#### Total Customers Using Bundle S4
- **Internal Name:** `[Total Customers Using Bundle (copy)_511158602924486683]`
- **Type:** integer (measure)
- **Formula Length:** 97 chars
```tableau
// Sum the number of customers meeting the criteria
SUM([Uses S4.App4 (copy)_511158602923159578])
```

#### Total Customers Using Bundle S5
- **Internal Name:** `[Total Customers Using Bundle S4 (copy)_511158602929782820]`
- **Type:** integer (measure)
- **Formula Length:** 117 chars
```tableau
// Sum the number of customers meeting the criteria
SUM([Customer Uses Selected Bundle S4 (copy)_511158602929885221])
```

#### Total Loyal Customers in Application Group
- **Internal Name:** `[Calculation_304274494674010119]`
- **Type:** integer (measure)
- **Formula Length:** 348 chars
```tableau
// Total Loyal Customers in Application Group
COUNTD(
    IF [Calculation_217298725825982466] = [Calculation_760545428354056192]
    AND ([Parameters].[Application Group (copy)_217298725824434176] = "All" OR [Calculation_760545428354056192] = [Parameters].[Application Group (copy)_217298725824434176])
    THEN [martian_id]
    ELSE NULL
    END
)
```

#### Total Sitting Duration in Application Group
- **Internal Name:** `[Calculation_304274494672719875]`
- **Type:** real (measure)
- **Formula Length:** 278 chars
```tableau
// Total Sitting Duration in Application Group
SUM(
    IF [Parameters].[Application Group (copy)_217298725824434176] = "All" OR [Calculation_760545428354056192] = [Parameters].[Application Group (copy)_217298725824434176]
    THEN [sitting_duration]
    ELSE 0
    END
) / 3600
```

#### Total Sitting Duration in Hours within Date Range
- **Internal Name:** `[Calculation_883831477300621320]`
- **Type:** real (measure)
- **Formula Length:** 332 chars
```tableau
// Total Sitting Duration in Hours within Date Range
SUM(
    IF [sitting_start_date] >= [Parameters].[Start Date for TV ADV (copy)_1434396527230349313] 
       AND [sitting_start_date] <= [Parameters].[End Date for TV ADV (copy)_1434396527230488578]
    THEN 
        [Calculation_3053862763991289858]
    ELSE 
        0
    END
)
```

#### Total Sitting Duration in Loyal Customers
- **Internal Name:** `[Calculation_304274494673891334]`
- **Type:** real (measure)
- **Formula Length:** 354 chars
```tableau
// Total Sitting Duration in Loyal Customers
SUM(
    IF [Calculation_217298725825982466] = [Calculation_760545428354056192]
    AND ([Parameters].[Application Group (copy)_217298725824434176] = "All" OR [Calculation_760545428354056192] = [Parameters].[Application Group (copy)_217298725824434176])
    THEN [sitting_duration]
    ELSE 0
    END
) / 3600
```

#### Total Unique Customers in Set
- **Internal Name:** `[Unique Customers in Set (copy)_511158602870554631]`
- **Type:** integer (measure)
- **Formula Length:** 69 chars
```tableau
//Total Unique Customers in Set
SUM([Calculation_511158602869268486])
```

#### Trend Chart Granularity
- **Internal Name:** `[Parameter 2 2]`
- **Type:** string (measure)
- **Formula Length:** 8 chars
```tableau
"Weekly"
```

#### Unique Customers in Set
- **Internal Name:** `[Calculation_511158602869268486]`
- **Type:** integer (measure)
- **Formula Length:** 88 chars
```tableau
//Unique Customers in Set
{ FIXED [martian_id] : MAX([Calculation_511158602869104645]) }
```

#### Up to Most Recent Time
- **Internal Name:** `[Calculation_1527001805188055050]`
- **Type:** boolean (dimension)
- **Formula Length:** 81 chars
```tableau
[datetime_5min (live_subscription_new_test)] <= [Calculation_1527001805187780616]
```

#### Uses Application 1
- **Internal Name:** `[Calculation_906067995147890690]`
- **Type:** integer (measure)
- **Formula Length:** 154 chars
```tableau
// Check if a customer uses Application 1
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Parameter 9] THEN 1 ELSE 0 END) }
```

#### Uses Application 2
- **Internal Name:** `[Uses Application 1 (copy)_906067995148075011]`
- **Type:** integer (measure)
- **Formula Length:** 182 chars
```tableau
// Check if a customer uses Application 2
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_929148943113908259] THEN 1 ELSE 0 END) }
```

#### Uses Application 3
- **Internal Name:** `[Uses Application 2 (copy)_906067995148156932]`
- **Type:** integer (measure)
- **Formula Length:** 189 chars
```tableau
// Check if a customer uses Application 3
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy) (copy)_929148943113916452] THEN 1 ELSE 0 END) }
```

#### Uses S3.App1
- **Internal Name:** `[Uses S3.App2 (copy)_511158602933739567]`
- **Type:** integer (measure)
- **Formula Length:** 198 chars
```tableau
// Check if a customer uses Application 4
// Uses S3.App1
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_511158602932961324] THEN 1 ELSE 0 END) }
```

#### Uses S3.App2
- **Internal Name:** `[Uses S3.App3 (copy)_511158602933694510]`
- **Type:** integer (measure)
- **Formula Length:** 198 chars
```tableau
// Check if a customer uses Application 4
// Uses S3.App2
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 2 (copy)_511158602932961323] THEN 1 ELSE 0 END) }
```

#### Uses S3.App3
- **Internal Name:** `[Uses S4.App4 (copy)_511158602933411885]`
- **Type:** integer (measure)
- **Formula Length:** 198 chars
```tableau
// Check if a customer uses Application 4
// Uses S3.App3
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 3 (copy)_511158602932961322] THEN 1 ELSE 0 END) }
```

#### Uses S4.App1
- **Internal Name:** `[Uses Application 3 (copy)_511158602919596045]`
- **Type:** integer (measure)
- **Formula Length:** 198 chars
```tableau
// Check if a customer uses Application 1
// Uses S4.App1
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy)_511158602920685584] THEN 1 ELSE 0 END) }
```

#### Uses S4.App2
- **Internal Name:** `[Uses S4.App1 (copy)_511158602922721303]`
- **Type:** integer (measure)
- **Formula Length:** 198 chars
```tableau
// Check if a customer uses Application 3
// Uses S4.App2
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 2 (copy)_511158602920685583] THEN 1 ELSE 0 END) }
```

#### Uses S4.App3
- **Internal Name:** `[Uses S4.App2 (copy)_511158602922758168]`
- **Type:** integer (measure)
- **Formula Length:** 198 chars
```tableau
// Check if a customer uses Application 3
// Uses S4.App3
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 3 (copy)_511158602920685582] THEN 1 ELSE 0 END) }
```

#### Uses S4.App4
- **Internal Name:** `[Uses S4.App3 (copy)_511158602922790937]`
- **Type:** integer (measure)
- **Formula Length:** 192 chars
```tableau
// Check if a customer uses Application 4
// Uses S4.App4
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[S4.App3 (copy)_511158602921807892] THEN 1 ELSE 0 END) }
```

#### Uses S5.App1
- **Internal Name:** `[Uses S5.App2 (copy)_511158602929483811]`
- **Type:** integer (measure)
- **Formula Length:** 205 chars
```tableau
// Check if a customer uses Application 1
// Uses S5.App1
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 1 (copy) (copy)_511158602920865809] THEN 1 ELSE 0 END) }
```

#### Uses S5.App2
- **Internal Name:** `[Uses S5.App3 (copy)_511158602929438754]`
- **Type:** integer (measure)
- **Formula Length:** 205 chars
```tableau
// Check if a customer uses Application 3
// Uses S5.App3
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 2 (copy) (copy)_511158602920865810] THEN 1 ELSE 0 END) }
```

#### Uses S5.App3
- **Internal Name:** `[Uses S5.App4 (copy)_511158602929340449]`
- **Type:** integer (measure)
- **Formula Length:** 205 chars
```tableau
// Check if a customer uses Application 3
// Uses S5.App3
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[Application 3 (copy) (copy)_511158602920865811] THEN 1 ELSE 0 END) }
```

#### Uses S5.App4
- **Internal Name:** `[Uses S4.App4 (copy)_511158602928762911]`
- **Type:** integer (measure)
- **Formula Length:** 192 chars
```tableau
// Check if a customer uses Application 4
// Uses S5.App4
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[S5.App3 (copy)_511158602922057749] THEN 1 ELSE 0 END) }
```

#### Uses S5.App5
- **Internal Name:** `[Uses S5.App4 (copy)_511158602929229856]`
- **Type:** integer (measure)
- **Formula Length:** 192 chars
```tableau
// Check if a customer uses Application 5
// Uses S5.App5
{ FIXED [martian_id] : MAX(IF [Calculation_760545428354056192] = [Parameters].[S5.App4 (copy)_511158602922127382] THEN 1 ELSE 0 END) }
```

#### Variance
- **Internal Name:** `[Calculation_1527001805186641920]`
- **Type:** integer (measure)
- **Formula Length:** 124 chars
```tableau
sum([new_subscriptions_today (live_subscription_new_test)]) -sum([new_subscriptions_yesterday (live_subscription_new_test)])
```

#### Variance %
- **Internal Name:** `[Calculation_1527001805186727937]`
- **Type:** real (measure)
- **Formula Length:** 204 chars
```tableau
IF sum([Calculation_1527001805187248131]) = 0 THEN 1 ELSE 
(sum([new_subscriptions_today (live_subscription_new_test)])-sum([Calculation_1527001805187248131])) / sum([Calculation_1527001805187248131]) END
```

#### Variance % Running Total
- **Internal Name:** `[Variance % (copy)_1527001805216870417]`
- **Type:** real (measure)
- **Formula Length:** 275 chars
```tableau
IF sum([Subscription Comparison (copy)_1527001805187342340]) = 0 THEN 1 ELSE 
(sum([new_subscriptions_today_running_total (live_subscription_new_test)])-sum([Subscription Comparison (copy)_1527001805187342340])) / sum([Subscription Comparison (copy)_1527001805187342340]) END
```

#### Variance Running Total
- **Internal Name:** `[Calculation_1527001805188194316]`
- **Type:** integer (measure)
- **Formula Length:** 132 chars
```tableau
sum([new_subscriptions_today_running_total (live_subscription_new_test)]) -sum([Subscription Comparison (copy)_1527001805187342340])
```

#### Weekday and Hour
- **Internal Name:** `[Calculation_6943776597385625600]`
- **Type:** string (dimension)
- **Formula Length:** 102 chars
```tableau
LEFT(STR(DATENAME('weekday',[sitting_start_tstp])),3)+' - '+STR(DATEPART('hour',[sitting_start_tstp]))
```

#### Weekly Comparison
- **Internal Name:** `[Parameter 2]`
- **Type:** string (measure)
- **Formula Length:** 12 chars
```tableau
"Prior Week"
```

#### Within Range
- **Internal Name:** `[Calculation_1040894504163758085]`
- **Type:** boolean (measure)
- **Formula Length:** 181 chars
```tableau
RUNNING_SUM([Customers (Most Recent Period) (copy)_287878538023673856])/SUM([Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548839510031]) <= [Parameters].[Parameter 8]
```

#### Within Range (AP)
- **Internal Name:** `[Within Range (copy)_193373349616742405]`
- **Type:** boolean (measure)
- **Formula Length:** 181 chars
```tableau
RUNNING_SUM([Customers (Most Recent Period) (copy)_287878538023673856])/SUM([Sitting Duration (Hours) (Most Recent Period) (copy)_2353271548838469644]) <= [Parameters].[Parameter 8]
```

#### Within Range - # of Customers
- **Internal Name:** `[Calculation_193373349576015872]`
- **Type:** integer (measure)
- **Formula Length:** 79 chars
```tableau
WINDOW_COUNT(
IF [Calculation_1040894504163758085]
THEN MAX([martian_id])
END
)
```

#### Within Range - % of Customers 
- **Internal Name:** `[Within Range - # of Customers (copy)_193373349576863745]`
- **Type:** real (measure)
- **Formula Length:** 97 chars
```tableau
[Calculation_193373349576015872]/SUM([Customers (Most Recent Period) (copy)_1040894504158257153])
```

#### Within Range(AP) - # of Customers
- **Internal Name:** `[Within Range - # of Customers (copy)_193373349617684486]`
- **Type:** integer (measure)
- **Formula Length:** 86 chars
```tableau
WINDOW_COUNT(
IF [Within Range (copy)_193373349616742405]
THEN MAX([martian_id])
END
)
```

#### Within Range(AP) - % of Customers
- **Internal Name:** `[Within Range - % of Customers  (copy)_193373349617790983]`
- **Type:** real (measure)
- **Formula Length:** 118 chars
```tableau
[Within Range - # of Customers (copy)_193373349617684486]/SUM([Application Group Customers (copy)_193373349612081156])
```

### Datasource: Tableau Asset Stream Summary (30 Weeks)

#### Citizen Binge Profile Short
- **Internal Name:** `[Citizen Profile summary (copy)_207165631549497347]`
- **Type:** string (measure)
- **Formula Length:** 118 chars
```tableau
IF ISNULL([Calculation_1170935951747080194]) THEN 
    "" 
ELSE 
    [Calculation_1170935951747080194] + " binger"
END
```

#### Citizen Flash Profile Short
- **Internal Name:** `[Citizen Profile summary (copy)_207165631550201861]`
- **Type:** string (measure)
- **Formula Length:** 144 chars
```tableau
IF ISNULL([Profile Lifestyle (copy)_1170935951747977221]) THEN 
    "" 
ELSE 
    [Profile Lifestyle (copy)_1170935951747977221] + " seeker"
END
```

#### Citizen Kayo Profile Short
- **Internal Name:** `[Citizen Profile summary (copy)_207165631549972484]`
- **Type:** string (measure)
- **Formula Length:** 137 chars
```tableau
IF ISNULL([Profile Binge (copy)_1170935951747850243]) THEN 
    "" 
ELSE 
    [Profile Binge (copy)_1170935951747850243] + " warrior"
END
```

#### Citizen Lifestyle Profile Short
- **Internal Name:** `[Citizen Profile summary (copy)_207165631550435334]`
- **Type:** string (measure)
- **Formula Length:** 139 chars
```tableau
IF ISNULL([Profile Kayo (copy)_1170935951747899396]) THEN 
    "" 
ELSE 
    [Profile Kayo (copy)_1170935951747899396] + " connoisseur"
END
```

#### Citizen Profile summary
- **Internal Name:** `[Calculation_207165631546118144]`
- **Type:** string (measure)
- **Formula Length:** 1181 chars
```tableau
"The Three-Eyed Raven Sees the Profile of Citizen " + ATTR([martian_id]) + ":" + CHAR(10) + CHAR(10) +

IF ISNULL([Calculation_1170935951747080194]) THEN 
    "" 
ELSE 
    "• " + PROPER([Calculation_1170935951747080194]) + " Binger in the House of Binge" + CHAR(10) + CHAR(10)
END +

IF ISNULL([Profile Binge (copy)_1170935951747850243]) THEN 
    "" 
ELSE 
    "• " + PROPER([Profile Binge (copy)_1170935951747850243]) + " Warrior in the House of Kayo" + CHAR(10) + CHAR(10)
END +

IF ISNULL([Profile Lifestyle (copy)_1170935951747977221]) THEN 
    "" 
ELSE 
    "• " + PROPER([Profile Lifestyle (copy)_1170935951747977221]) + " Seeker in the House of Flash" + CHAR(10) + CHAR(10)
END +

IF ISNULL([Profile Kayo (copy)_1170935951747899396]) THEN 
    "" 
ELSE 
    "• " + PROPER([Profile Kayo (copy)_1170935951747899396]) + " Connoisseur in the House of Lifestyle" + CHAR(10) + CHAR(10)
END +

IF ISNULL([Calculation_1170935951747080194]) AND ISNULL([Profile Binge (copy)_1170935951747850243]) AND ISNULL([Profile Lifestyle (copy)_1170935951747977221]) AND ISNULL([Profile Kayo (copy)_1170935951747899396]) THEN
    "Yet to choose their allegiance in any House."
ELSE
    ""
END
```

#### Citizen Profile Summary short
- **Internal Name:** `[Citizen Profile summary (copy)_207165631553261576]`
- **Type:** string (measure)
- **Formula Length:** 966 chars
```tableau
"this citizen " + " is a " +

IF ISNULL([Calculation_1170935951747080194]) THEN 
    "" 
ELSE 
    [Calculation_1170935951747080194] + " binger in the House of Binge, "
END +

IF ISNULL([Profile Binge (copy)_1170935951747850243]) THEN 
    "" 
ELSE 
    [Profile Binge (copy)_1170935951747850243] + " warrior in the House of Kayo, "
END +

IF ISNULL([Profile Lifestyle (copy)_1170935951747977221]) THEN 
    "" 
ELSE 
    [Profile Lifestyle (copy)_1170935951747977221] + " seeker in the House of Flash, "
END +

IF ISNULL([Profile Kayo (copy)_1170935951747899396]) THEN 
    "" 
ELSE 
    [Profile Kayo (copy)_1170935951747899396] + " connoisseur in the House of Lifestyle."
END +

IF ISNULL([Calculation_1170935951747080194]) AND ISNULL([Profile Binge (copy)_1170935951747850243]) AND ISNULL([Profile Lifestyle (copy)_1170935951747977221]) AND ISNULL([Profile Kayo (copy)_1170935951747899396]) THEN
    "yet to choose their allegiance in any House."
ELSE
    ""
END
```

#### Date Range for S3 THE SIGHT Asset
- **Internal Name:** `[Calculation_1268326295230828544]`
- **Type:** boolean (dimension)
- **Formula Length:** 204 chars
```tableau
//Date Range for S3 THE SIGHT
[stream_start_date] >= [Parameters].[Start Date for TV ADV (copy)_1434396527230349313] AND [stream_start_date] <=[Parameters].[End Date for TV ADV (copy)_1434396527230488578]
```

#### Effective Play Duration (Hours)
- **Internal Name:** `[Calculation_239042682600017920]`
- **Type:** real (measure)
- **Formula Length:** 31 chars
```tableau
[effective_play_duration]/3.6e6
```

#### Effective Play Duration (Minutes)
- **Internal Name:** `[Effective Play Duration (Hours) (copy)_239042682600337409]`
- **Type:** real (measure)
- **Formula Length:** 31 chars
```tableau
[effective_play_duration]/60000
```

#### Effective Play Duration/Unique Users (Initiated) (Hours) 
- **Internal Name:** `[Calculation_5718164174991589385]`
- **Type:** real (measure)
- **Formula Length:** 71 chars
```tableau
SUM([Calculation_239042682600017920])/[Calculation_4418594211761602564]
```

#### Effective Play Duration/Unique Users (Initiated) (Minutes)
- **Internal Name:** `[Calculation_6635702234156560388]`
- **Type:** real (measure)
- **Formula Length:** 98 chars
```tableau
SUM([Effective Play Duration (Hours) (copy)_239042682600337409])/[Calculation_4418594211761602564]
```

#### Effective Play Duration/Viewers (Initiated) (Hours)
- **Internal Name:** `[Calculation_4760727037153947651]`
- **Type:** real (measure)
- **Formula Length:** 71 chars
```tableau
SUM([Calculation_239042682600017920])/[Calculation_4760727037153341441]
```

#### Effective Play Duration/Viewers (Initiated) (Minutes)
- **Internal Name:** `[Calculation_4760727037154095108]`
- **Type:** real (measure)
- **Formula Length:** 98 chars
```tableau
SUM([Effective Play Duration (Hours) (copy)_239042682600337409])/[Calculation_4760727037153341441]
```

#### End Date for S3 THE SIGHT
- **Internal Name:** `[End Date for TV ADV (copy)_1434396527230488578]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-08-19#
```

#### Index
- **Internal Name:** `[Calculation_1023724512812355589]`
- **Type:** integer (measure)
- **Formula Length:** 9 chars
```tableau
INDEX()-1
```

#### INDEX()
- **Internal Name:** `[Calculation_904660627456212994]`
- **Type:** integer (measure)
- **Formula Length:** 7 chars
```tableau
INDEX()
```

#### MAGIC FILTER
- **Internal Name:** `[Calculation_388998465767145482]`
- **Type:** boolean (dimension)
- **Formula Length:** 58 chars
```tableau
//MAGIC FILTER 
[martian_id] = [Parameters].[Parameter 14]
```

#### Max Date S3 Sight
- **Internal Name:** `[Min Date S3 Sight (copy)_1268326295237115907]`
- **Type:** date (measure)
- **Formula Length:** 44 chars
```tableau
//Max Date S3 Sight
MAX([stream_start_date])
```

#### Max Play Duration by Class and Brand
- **Internal Name:** `[Calculation_161285210115543042]`
- **Type:** real (measure)
- **Formula Length:** 132 chars
```tableau
//Max Play Duration by Class and Brand
{ FIXED [martian_id], [stream_asset_class], [brand]: MAX([Calculation_1267763315916341251]) }
```

#### Min Date S3 Sight
- **Internal Name:** `[Calculation_1268326295236657154]`
- **Type:** date (measure)
- **Formula Length:** 44 chars
```tableau
//Min Date S3 Sight
MIN([stream_start_date])
```

#### MIN(0.0)
- **Internal Name:** `[Calculation_689332251093139457]`
- **Type:** real (measure)
- **Formula Length:** 8 chars
```tableau
MIN(0.0)
```

#### p.Top N & N
- **Internal Name:** `[Parameter 15]`
- **Type:** string (measure)
- **Formula Length:** 18 chars
```tableau
"STC BINGE & KAYO"
```

#### Play Duration Hours
- **Internal Name:** `[Calculation_1267763315916341251]`
- **Type:** real (measure)
- **Formula Length:** 23 chars
```tableau
[play_duration]/3600000
```

#### Preferred Asset Class by Brand
- **Internal Name:** `[Calculation_161285210121142276]`
- **Type:** string (dimension)
- **Formula Length:** 188 chars
```tableau
//Max Duration Asset Class by Brand
//Preferred Asset Class by Brand
IF [Calculation_1267763315916341251] = [Calculation_161285210115543042] THEN
    [stream_asset_class]
ELSE
    NULL
END
```

#### Profile Binge Asset Class
- **Internal Name:** `[Calculation_1170935951747080194]`
- **Type:** string (measure)
- **Formula Length:** 152 chars
```tableau
//Citizen Profile Binge
MAX(IF [brand] = "binge" AND [Calculation_1267763315916341251] = [Calculation_161285210115543042] THEN [stream_asset_class] END)
```

#### Profile Flash Asset Class
- **Internal Name:** `[Profile Lifestyle (copy)_1170935951747977221]`
- **Type:** string (measure)
- **Formula Length:** 152 chars
```tableau
//Citizen Profile Binge
MAX(IF [brand] = "flash" AND [Calculation_1267763315916341251] = [Calculation_161285210115543042] THEN [stream_asset_class] END)
```

#### Profile Kayo Asset Class
- **Internal Name:** `[Profile Binge (copy)_1170935951747850243]`
- **Type:** string (measure)
- **Formula Length:** 151 chars
```tableau
//Citizen Profile Binge
MAX(IF [brand] = "kayo" AND [Calculation_1267763315916341251] = [Calculation_161285210115543042] THEN [stream_asset_class] END)
```

#### Profile Lifestyle Class
- **Internal Name:** `[Profile Kayo (copy)_1170935951747899396]`
- **Type:** string (measure)
- **Formula Length:** 160 chars
```tableau
//Citizen Profile lifestyle
MAX(IF [brand] = "lifestyle" AND [Calculation_1267763315916341251] = [Calculation_161285210115543042] THEN [stream_asset_class] END)
```

#### Rank by Martian ID
- **Internal Name:** `[Rank by Play Duration (copy)_1194298376652718081]`
- **Type:** integer (measure)
- **Formula Length:** 83 chars
```tableau
//Rank by Martian ID
RANK(
    SUM([Calculation_1267763315916341251]),
    'desc'
)
```

#### Rank by Play Duration (Asset Class)
- **Internal Name:** `[Calculation_883831477298061319]`
- **Type:** integer (measure)
- **Formula Length:** 195 chars
```tableau
RANK(
    CASE [Parameters].[Parameter 19]
        WHEN 'Play Duration Hours' THEN SUM([Calculation_1267763315916341251])
        WHEN 'Number of Plays' THEN COUNT([martian_id])
    END, 'desc'
)
```

#### Rank by Selected Metric
- **Internal Name:** `[Calculation_883831477296820229]`
- **Type:** integer (measure)
- **Formula Length:** 195 chars
```tableau
RANK(
    CASE [Parameters].[Parameter 19]
        WHEN 'Play Duration Hours' THEN SUM([Calculation_1267763315916341251])
        WHEN 'Number of Plays' THEN COUNT([martian_id])
    END, 'desc'
)
```

#### Sort by Metric S3
- **Internal Name:** `[Parameter 19]`
- **Type:** string (measure)
- **Formula Length:** 21 chars
```tableau
"Play Duration Hours"
```

#### Start Date for S3 THE SIGHT
- **Internal Name:** `[Start Date for TV ADV (copy)_1434396527230349313]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-06-11#
```

#### StartTime for S3 The Sight Tooltip
- **Internal Name:** `[Calculation_161285210096959489]`
- **Type:** string (dimension)
- **Formula Length:** 129 chars
```tableau
RIGHT("00" + STR(DATEPART('hour', [stream_start_tstp])), 2) + ":" +
RIGHT("00" + STR(DATEPART('minute', [stream_start_tstp])), 2)
```

#### STC BINGE & KAYO
- **Internal Name:** `[STC BINGE & KAYO VISIBILITY (copy)_297519102970281984]`
- **Type:** string (dimension)
- **Formula Length:** 48 chars
```tableau
//STC BINGE & KAYO VISIBILITY
"STC BINGE & KAYO"
```

#### STC BINGE & KAYO VISIBILITY
- **Internal Name:** `[Calculation_357191798028115972]`
- **Type:** boolean (dimension)
- **Formula Length:** 123 chars
```tableau
//STC BINGE & KAYO VISIBILITY
//TOP BINGE & KAYO SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 15] = "STC BINGE & KAYO"
```

#### STC FLASH & LIFESTYLE
- **Internal Name:** `[STC FLASH & LIFESTYLE VISIBILITY (copy)_297519102970421249]`
- **Type:** string (dimension)
- **Formula Length:** 47 chars
```tableau
//STC FLASH & LIFESTYLE
"STC FLASH & LIFESTYLE"
```

#### STC FLASH & LIFESTYLE VISIBILITY
- **Internal Name:** `[STC BINGE & KAYO VISIBILITY (copy)_357191798028644357]`
- **Type:** boolean (dimension)
- **Formula Length:** 138 chars
```tableau
//STC FLASH & LIFESTYLE VISIBILITY
//TOP FLASH & LIFESTYLE SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 15] = "STC FLASH & LIFESTYLE"
```

#### Streams
- **Internal Name:** `[Calculation_4760727037154349061]`
- **Type:** integer (measure)
- **Formula Length:** 20 chars
```tableau
COUNTD([session_id])
```

#### Streams Initiated
- **Internal Name:** `[Calculation_5718164174985375749]`
- **Type:** integer (measure)
- **Formula Length:** 74 chars
```tableau
SUM(IF [dashboard_status] = 'Play Initiated' THEN [Number of Records] END)
```

#### Streams Initiated > 2 Seconds
- **Internal Name:** `[Calculation_6635702234160037896]`
- **Type:** integer (measure)
- **Formula Length:** 111 chars
```tableau
SUM(IF [dashboard_status] = 'Play Initiated' AND [effective_play_duration] > 2000 THEN [Number of Records] END)
```

#### Streams Initiated > 30 Seconds
- **Internal Name:** `[Calculation_6635702234159382535]`
- **Type:** integer (measure)
- **Formula Length:** 112 chars
```tableau
SUM(IF [dashboard_status] = 'Play Initiated' AND [effective_play_duration] > 30000 THEN [Number of Records] END)
```

#### Streams Initiated > 60 Seconds
- **Internal Name:** `[Calculation_6635702234160160777]`
- **Type:** integer (measure)
- **Formula Length:** 112 chars
```tableau
SUM(IF [dashboard_status] = 'Play Initiated' AND [effective_play_duration] > 60000 THEN [Number of Records] END)
```

#### Streams Initiated > 60 Seconds %age
- **Internal Name:** `[Calculation_6635702234160496650]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_6635702234160160777]/[Calculation_5718164174985375749]
```

#### Streams/Unique Users (Initiated)
- **Internal Name:** `[Calculation_5718164174992441356]`
- **Type:** real (measure)
- **Formula Length:** 67 chars
```tableau
[Calculation_5718164174985375749]/[Calculation_4418594211761602564]
```

#### Summed Play Duration by Class and Brand
- **Internal Name:** `[Calculation_1148136478728024066]`
- **Type:** real (measure)
- **Formula Length:** 94 chars
```tableau
{ FIXED [martian_id], [stream_asset_class], [brand] : SUM([Calculation_1267763315916341251]) }
```

#### THE SIGHT ID PARAMETER 
- **Internal Name:** `[Parameter 14]`
- **Type:** string (measure)
- **Formula Length:** 32 chars
```tableau
"auth0|6014a976b68af9006a1e0cac"
```

#### Top N  Citizens Filter 
- **Internal Name:** `[Top N  Series Title Filter (copy)_904660627464302602]`
- **Type:** boolean (measure)
- **Formula Length:** 125 chars
```tableau
//Top N Series Title
[Calculation_883831477296820229] <= [Parameters].[Binge Top N Series Title S3 (copy)_904660627464331275]
```

#### Top N  Series Title Filter
- **Internal Name:** `[Top N Asset Classes (copy)_55169146041921548]`
- **Type:** boolean (measure)
- **Formula Length:** 116 chars
```tableau
//Top N Series Title
[Calculation_883831477296820229] <= [Parameters].[Top N Asset Classes (copy)_55169146041806859]
```

#### Top N Series Titles Names
- **Internal Name:** `[Calculation_904660627467067406]`
- **Type:** string (measure)
- **Formula Length:** 128 chars
```tableau
IF [Calculation_883831477296820229] <= [Parameters].[Top N Asset Classes (copy)_55169146041806859] THEN ATTR([series_title]) END
```

#### Unique Users
- **Internal Name:** `[Calculation_4418594211757748227]`
- **Type:** integer (measure)
- **Formula Length:** 26 chars
```tableau
COUNTD([stream_viewer_id])
```

#### Unique Users - Stream Initated
- **Internal Name:** `[Calculation_4418594211761602564]`
- **Type:** integer (measure)
- **Formula Length:** 76 chars
```tableau
COUNTD(IF [dashboard_status] = 'Play Initiated'
THEN [stream_viewer_id]
END)
```

#### Unique Videos
- **Internal Name:** `[Unique Videos (copy)]`
- **Type:** integer (measure)
- **Formula Length:** 25 chars
```tableau
COUNTD([asset_stream_id])
```

#### Unique Videos/Viewer
- **Internal Name:** `[Calculation_4760727037154742278]`
- **Type:** real (measure)
- **Formula Length:** 56 chars
```tableau
[Unique Videos (copy)]/[Calculation_4760727037152686080]
```

#### Video Viewers
- **Internal Name:** `[Calculation_4760727037152686080]`
- **Type:** integer (measure)
- **Formula Length:** 20 chars
```tableau
COUNTD([martian_id])
```

#### Video Viewers - Plays Initiated
- **Internal Name:** `[Calculation_4760727037153341441]`
- **Type:** integer (measure)
- **Formula Length:** 70 chars
```tableau
COUNTD(IF [dashboard_status] = 'Play Initiated' THEN [martian_id] END)
```

#### Videos/Unique Users
- **Internal Name:** `[Calculation_5718164174992642061]`
- **Type:** real (measure)
- **Formula Length:** 56 chars
```tableau
[Unique Videos (copy)]/[Calculation_4418594211757748227]
```

### Datasource: Top 1K nodes+

#### Calculation1
- **Internal Name:** `[Calculation_266556848796196868]`
- **Type:** string (dimension)
- **Formula Length:** 13 chars
```tableau
[Loyal House]
```

#### Citizens or Houses Tooltip
- **Internal Name:** `[Calculation_266556848795123715]`
- **Type:** string (measure)
- **Formula Length:** 125 chars
```tableau
IF SUM([size]) > 16 THEN
    "Total Citizens: " + STR(SUM([size]))
ELSE
    "Connected Noble Houses: " + STR(SUM([size]))
END
```

#### Citizens or Houses Tooltip 100
- **Internal Name:** `[Citizens or Houses Tooltip (copy)_388998465757925379]`
- **Type:** string (measure)
- **Formula Length:** 90 chars
```tableau
IF SUM([size]) > 16 THEN
    ""
ELSE
    "Connected Noble Houses: " + STR(SUM([size]))
END
```

#### Highlight
- **Internal Name:** `[Calculation_913808546379988992]`
- **Type:** boolean (dimension)
- **Formula Length:** 177 chars
```tableau
{ FIXED [index (links.csv)] : max( if [id (links.csv)] = [Parameters].[Handle (Source) Parameter] then 1 else 0 end)} = 1 
    or [Parameters].[Handle (Source) Parameter]='None'
```

#### House or Citizen ID
- **Internal Name:** `[Calculation_266556848793489410]`
- **Type:** string (dimension)
- **Formula Length:** 769 chars
```tableau
CASE [id]
    WHEN "ABC" THEN "House of ABC"
    WHEN "Apple Tv" THEN "House of Apple Tv"
    WHEN "Binge" THEN "House of Binge"
    WHEN "Channel 7 Group" THEN "House of Channel 7 Group"
    WHEN "Channel 9 Group" THEN "House of Channel 9 Group"
    WHEN "Channel 10 Group" THEN "House of Channel 10 Group"
    WHEN "Disney" THEN "House of Disney"
    WHEN "Flash" THEN "House of Flash"
    WHEN "Kayo" THEN "House of Kayo"
    WHEN "Lifestyle" THEN "House of Lifestyle"
    WHEN "Netflix" THEN "House of Netflix"
    WHEN "Optussport" THEN "House of Optussport"
    WHEN "Prime Video" THEN "House of Prime Video"
    WHEN "SBS" THEN "House of SBS"
    WHEN "Youtube" THEN "House of Youtube"
    WHEN "Stan" THEN "House of Stan"
    ELSE "Citizen ID: " + STR([id])
END
```

#### House Shapes
- **Internal Name:** `[Calculation_266556848805093384]`
- **Type:** string (dimension)
- **Formula Length:** 753 chars
```tableau
CASE [id]
    WHEN "ABC" THEN "House of ABC"
    WHEN "Apple Tv" THEN "House of Apple Tv"
    WHEN "Binge" THEN "House of Binge"
    WHEN "Channel 7 Group" THEN "House of Channel 7 Group"
    WHEN "Channel 9 Group" THEN "House of Channel 9 Group"
    WHEN "Channel 10 Group" THEN "House of Channel 10 Group"
    WHEN "Disney" THEN "House of Disney"
    WHEN "Flash" THEN "House of Flash"
    WHEN "Kayo" THEN "House of Kayo"
    WHEN "Lifestyle" THEN "House of Lifestyle"
    WHEN "Netflix" THEN "House of Netflix"
    WHEN "Optussport" THEN "House of Optussport"
    WHEN "Prime Video" THEN "House of Prime Video"
    WHEN "SBS" THEN "House of SBS"
    WHEN "Youtube" THEN "House of Youtube"
    WHEN "Stan" THEN "House of Stan"
    ELSE "Citizens"
END
```

#### Loya to House Tooltip
- **Internal Name:** `[Calculation_266556848796430341]`
- **Type:** string (measure)
- **Formula Length:** 104 chars
```tableau
//Loyal House Toolp
IF SUM([size]) < 16 THEN
    "Loyal to House: " + MIN([Loyal House])
ELSE
    ""
END
```

#### Nodes border
- **Internal Name:** `[Nodes Point (copy)_1966454583563022336]`
- **Type:** spatial (measure)
- **Formula Length:** 112 chars
```tableau
if [index] < 0 then 
MAKEPOINT(-[X Normalized (copy)_1744441189486952453],[Calculation_1744441189486841860])
END
```

#### Nodes Point
- **Internal Name:** `[Calculation_2472828067474419715]`
- **Type:** spatial (measure)
- **Formula Length:** 113 chars
```tableau
if [index] >= 0 then 
MAKEPOINT(-[X Normalized (copy)_1744441189486952453],[Calculation_1744441189486841860])
END
```

#### p.Top N & N
- **Internal Name:** `[Parameter 15]`
- **Type:** string (measure)
- **Formula Length:** 18 chars
```tableau
"STC BINGE & KAYO"
```

#### S3 Network Top N Filter
- **Internal Name:** `[Calculation_834573356149358592]`
- **Type:** boolean (dimension)
- **Formula Length:** 218 chars
```tableau
CASE [Parameters].[Parameter 17]
    WHEN "Top 10" THEN [id] IN [TOP 100 Id Set (copy 2)]
    WHEN "Top 100" THEN [id] IN [Id Set]
    WHEN "Top 1000" THEN TRUE  // Assuming you want to show all 1000
    ELSE FALSE
END
```

#### S3 Network Top N Selection
- **Internal Name:** `[Parameter 17]`
- **Type:** string (measure)
- **Formula Length:** 8 chars
```tableau
"Top 10"
```

#### Selected Links
- **Internal Name:** `[Calculation1 (copy)]`
- **Type:** boolean (measure)
- **Formula Length:** 99 chars
```tableau
attr({ FIXED [index] :
max(if [id]=[Parameters].[Handle (Source) Parameter] then [id] END)}=

[id])
```

#### Selected Node
- **Internal Name:** `[Calculation_6889029749933768713]`
- **Type:** boolean (measure)
- **Formula Length:** 51 chars
```tableau
attr([id]=[Parameters].[Handle (Source) Parameter])
```

#### Size (copy)
- **Internal Name:** `[Size (copy)_266556848788791296]`
- **Type:** integer (dimension)
- **Formula Length:** 6 chars
```tableau
[size]
```

#### STC TOP 100 VISIBILITY
- **Internal Name:** `[STC TOP 1000 VISIBILITY (copy)_388998465740242945]`
- **Type:** boolean (dimension)
- **Formula Length:** 110 chars
```tableau
//STC TOP 100 VISIBILITY
//NETWORK CHART SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 15] = "STC TOP 100"
```

#### STC TOP 1000 VISIBILITY
- **Internal Name:** `[Calculation_388998465740099584]`
- **Type:** boolean (dimension)
- **Formula Length:** 86 chars
```tableau
//NETWORK CHART SWAP CONTAINER VISIBILITY
[Parameters].[Parameter 15] = "STC TOP 1000"
```

#### test size
- **Internal Name:** `[Calculation_388998465757691906]`
- **Type:** integer (measure)
- **Formula Length:** 11 chars
```tableau
COUNT([id])
```

#### X Normalized
- **Internal Name:** `[Calculation_1744441189486841860]`
- **Type:** real (measure)
- **Formula Length:** 15 chars
```tableau
[x]/ {MAX([x])}
```

#### Y Normalized
- **Internal Name:** `[X Normalized (copy)_1744441189486952453]`
- **Type:** real (measure)
- **Formula Length:** 15 chars
```tableau
[y]/ {MAX([y])}
```

---
## 6. Worksheets

| # | Name | Mark Type | Rows | Cols |
|---|------|-----------|------|------|
| 1 | **02 S3 Citizens (2)** | Circle | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calc... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[tmn:sitti... |
| 2 | **03 S3 Houses ** | Shape | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calc... |
| 3 | **04 Binge top N & N Rank** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:seri... | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calcu... |
| 4 | **04 Binge top N & N citizens** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:seri... |  |
| 5 | **04 Flash top N & N Rank** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stre... | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calcu... |
| 6 | **04 Flash top N & N citizens** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stre... |  |
| 7 | **04 Kayo top N & N Rank** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stre... | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calcu... |
| 8 | **04 Kayo top N & N citizens** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stre... |  |
| 9 | **04 Lifestyle top N series & N Rank** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stre... | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calcu... |
| 10 | **04 Lifestyle top N series & N citizens (2)** | Circle | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stre... |  |
| 11 | **04 S3 Brands per Customer ** | Bar | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[sum:Numbe... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Bran... |
| 12 | **05 S3 Fee Paid Both** | Automatic | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Bran... |
| 13 | **05 S3 Fee Paid Both Perference** | Automatic | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[pcto:usr:... |
| 14 | **06 S3 Houses Free** | Shape | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calc... |
| 15 | **06 S3 Houses Free % ** | Shape | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Cal... |
| 16 | **06 S3 Houses Paid** | Shape | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calc... |
| 17 | **06 S3 Houses Paid %** | Shape | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Cal... |
| 18 | **08 %  Loyalty Free** | Bar | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Cal... |
| 19 | **08 %  Loyalty Paid** | Bar | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Cal... |
| 20 | **08 Customer Loyalty APC FREE** | Bar | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calc... | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Cal... |
| 21 | **08 Customer Loyalty APC Paid** | Bar | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calc... | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Cal... |
| 22 | **08 Loyal VS Average Free** | Line | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[Multiple ... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[:Measure ... |
| 23 | **08 Loyal VS Average Paid** | Line | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[Multiple ... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[:Measure ... |
| 24 | **Max Date S3 Sight** | Shape |  |  |
| 25 | **Min Date S3 Sight** | Shape |  |  |
| 26 | **S3 00 Citizen Profile** | Shape | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calcu... |  |
| 27 | **S3 00 Vivan sitting ours by brand** | Automatic | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calc... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calc... |
| 28 | **S3 01 vivan profile** | Shape |  | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calcu... |
| 29 | **S3 03 Trend by brand** | Area | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[sum:Calcu... | ([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:bra... |
| 30 | **S3 04 Vierwhip by device** | Bar | ([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calc... | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:devi... |
| 31 | **S3 05 Vierwhip by class** | Bar | ([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[sum:Calc... | ([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[yr:strea... |
| 32 | **S3 06  Titles list** | Shape | ([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:ser... |  |
| 33 | **S3 06 Citizen User type** | Bar | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calcu... | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:bran... |
| 34 | **S3 06 YR Calendar (Min Week label) ** | Text |  |  |
| 35 | **S3 07 Watch history Year Calendar** | Shape | ([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[twk:stre... | [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[wd:stream... |
| 36 | **S3 07 YR Calendar (Max Week label) ** | Text |  |  |
| 37 | **S3 Data Sources** | Shape |  |  |
| 38 | **S3 INTRO AVERAGE HOUSES ** | Shape |  |  |
| 39 | **S3 INTRO HOUSES** | Shape |  |  |
| 40 | **S3 INTRO TOTAL CITIZENS** | Shape |  |  |
| 41 | **SS5 Bundle 5 Active ** | Bar |  | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calc... |
| 42 | **SS5 Bundle 5 Apps** | Bar | ([sqlproxy.1z0l0150hqpblq1665wn51st176n].[sum:Numb... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Bran... |
| 43 | **SS5 Bundle Names ** | Shape |  |  |
| 44 | **SS5 Stack 5 Apps** | Shape | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calc... | [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calcu... |
| 45 | **Top 10 Network** | Automatic | [federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[L... | [federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[L... |
| 46 | **Top 1K Network  Graph** | Automatic | [federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[L... | [federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[L... |
| 47 | **Top 1k Number of Houses** | Shape |  | [federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[n... |

### 6.1 02 S3 Citizens (2)
- **Mark Type:** Circle
- **Rows:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk] + [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk])`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[tmn:sitting_start_date:qk]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'title (scope=cols)': '', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'text-format': 'n#,##0,.0K;-#,##0,.0K'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-visibility (scope=rows)': 'off', 'stroke-size': '0'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'vertical-align': 'top', 'wrap': 'off', 'text-align': 'center'}
  - mark: {'size': '3.7900552749633789', 'mark-labels-show': 'true', 'mark-labels-cull': 'true', 'mark-color': '#01013c'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'vertical-align': 'top', 'wrap': 'off', 'text-align': 'center'}
  - datalabel: {'color-mode': 'auto', 'font-weight': 'bold'}
  - mark: {'size': '1.6151933670043945', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-color': '#01013c'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'vertical-align': 'top', 'wrap': 'off', 'text-align': 'center'}
  - mark: {'size': '0.0099999997764825821', 'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'mark-color': '#898989'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.2 03 S3 Houses 
- **Mark Type:** Shape
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_616711716993359873:qk]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - label: {'display': 'false'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'mark-color': '#666666', 'size': '1.3293370008468628'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.3 04 Binge top N & N Rank
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:series_title:nk]`
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"binge"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:series_title:nk]` (class=categorical) values=['[end]', '[order]', '[except]', '[level-members]', '[union]']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'tick-color': '#00000000', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'height': '30'}
  - header: {'width': '156', 'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false', 'vertical-align': 'top', 'color': '#01013c'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'div-level (scope=rows)': '1', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - header-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - datalabel: {'color-mode': 'auto', 'font-size': '6'}
  - mark: {'mark-labels-cull': 'true', 'size': '0.71364641189575195', 'mark-labels-show': 'true', 'mark-color': '#e6e6e6'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.4 04 Binge top N & N citizens
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:series_title:nk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"binge"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:series_title:nk]` (class=categorical) values=['[end]', '[order]', '[except]', '[level-members]', '[union]']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Top N  Series Title Filter (copy)_904660627464302602:nk:12]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'tick-color': '#00000000'}
  - cell: {'height': '30'}
  - header: {'width': '156', 'border-width': '0', 'border-style': 'none'}
  - label: {'color': '#01013c', 'vertical-align': 'auto'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'div-level (scope=rows)': '1', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - header-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.75762432813644409'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.5 04 Flash top N & N Rank
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]`
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"flash"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]` (class=categorical) values=['[end]', '[order]', '[union]', '"al jazeera"', '"australias border story"']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'tick-color': '#00000000', 'stroke-size': '0', 'line-visibility': 'off'}
  - header: {'width': '132', 'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'div-level (scope=rows)': '1', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - header-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - datalabel: {'color-mode': 'auto', 'font-size': '6'}
  - mark: {'mark-labels-cull': 'true', 'size': '0.75762432813644409', 'mark-labels-show': 'true', 'mark-color': '#e6e6e6'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.6 04 Flash top N & N citizens
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"flash"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]` (class=categorical) values=['[end]', '[order]', '[union]', '"al jazeera"', '"australias border story"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Top N  Series Title Filter (copy)_904660627464302602:nk:12]` (class=categorical) values=['true']
- **Styles:**
  - header: {'width': '132'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.75762432813644409'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.7 04 Kayo top N & N Rank
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]`
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"kayo"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]` (class=categorical) values=['[end]', '[order]', '[union]', '"\\"the office: fox league\\" - 2022"', '"\\"there is a pig at full forward\\""']
- **Styles:**
  - axis: {'tick-color': '#00000000', 'stroke-size': '0', 'line-visibility': 'off', 'display (scope=cols)': 'false'}
  - header: {'width': '160', 'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'div-level (scope=rows)': '1', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - header-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - datalabel: {'color-mode': 'auto', 'font-size': '6'}
  - mark: {'mark-labels-cull': 'true', 'size': '0.73563534021377563', 'mark-labels-show': 'true', 'mark-color': '#e6e6e6'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.8 04 Kayo top N & N citizens
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"kayo"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]` (class=categorical) values=['[end]', '[order]', '[union]', '"\\"the office: fox league\\" - 2022"', '"\\"there is a pig at full forward\\""']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Top N  Series Title Filter (copy)_904660627464302602:nk:12]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'tick-color': '#00000000'}
  - header: {'width': '160', 'border-width': '0', 'border-style': 'none'}
  - label: {'color': '#01013c'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'div-level (scope=rows)': '1', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - header-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.73563534021377563'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.9 04 Lifestyle top N series & N Rank
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]`
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"lifestyle"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]` (class=categorical) values=['[end]', '[order]', '[union]', '"bear - koala hero"', '"camilla\'s country life"']
- **Styles:**
  - axis: {'tick-color': '#00000000', 'stroke-size': '0', 'line-visibility': 'off', 'display (scope=cols)': 'false'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'div-level (scope=rows)': '1', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - header-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#e6e6e6'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - datalabel: {'color-mode': 'auto', 'font-size': '6'}
  - mark: {'mark-labels-cull': 'true', 'size': '0.75762432813644409', 'mark-labels-show': 'true', 'mark-color': '#e6e6e6'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.10 04 Lifestyle top N series & N citizens (2)
- **Mark Type:** Circle
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]` (class=categorical) values=['"lifestyle"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_title:nk]` (class=categorical) values=['[end]', '[order]', '[union]', '"bear - koala hero"', '"camilla\'s country life"']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Top N  Series Title Filter (copy)_904660627464302602:nk:12]` (class=categorical) values=['true']
- **Styles:**
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '0.75762432813644409'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}


### 6.11 04 S3 Brands per Customer 
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[sum:Number of Customers for AP Group count (copy)_797700131675668480:qk]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Brands Per Customer (copy)_984599510882832394:ok]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false'}
  - cell: {'border-width': '0', 'text-format': 'p0.0%'}
  - pane: {'border-width': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - refline: {'fill-above': '#00000000', 'fill-below': '#00000000'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'vertical-align': 'top', 'text-align': 'center', 'wrap': 'off'}
  - mark: {'size': '0.41679558157920837', 'mark-color': '#bbbbbb', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range'}


### 6.12 05 S3 Fee Paid Both
- **Mark Type:** Automatic
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Brands Per Customer (copy)_984599510882832394:ok]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_304274494704730127:nk]` (class=categorical) values=['[except]', '[level-members]', '"Other"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false'}
  - cell: {'border-width': '0', 'text-format': 'p0%'}
  - label: {'text-format': '* #,##0; -#,##0.;""'}
  - pane: {'border-width': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - legend: {'col-width': '140'}
  - legend-title-text: {'color': 'Citizens Preference'}
  - cell: {'vertical-align': 'top', 'wrap': 'off', 'text-align': 'center'}
  - mark: {'size': '0.44977900385856628', 'mark-color': '#63cb97', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection'}


### 6.13 05 S3 Fee Paid Both Perference
- **Mark Type:** Automatic
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_616711716993359873:ok]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[pcto:usr:Calculation_3053862763989266432:qk]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_304274494704730127:nk]` (class=categorical) values=['[except]', '[level-members]', '"Other"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=cols)': 'false'}
  - cell: {'border-width': '0', 'text-format': 'p0.0%'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - legend-title-text: {'color': 'Citizens Preference'}
  - mark: {'size': '0.44977900385856628', 'mark-labels-show': 'true', 'mark-labels-cull': 'true', 'mark-color': '#63cb97'}


### 6.14 06 S3 Houses Free
- **Mark Type:** Shape
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_616711716993359873:qk]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"FTA"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1', 'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-color (scope=rows)': '#efefef', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'div-level (scope=cols)': '1', 'stroke-color (scope=cols)': '#efefef'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1', 'mark-color': '#01013c'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.15 06 S3 Houses Free % 
- **Mark Type:** Shape
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_616711716993359873:qk]`
- **Cols:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk] / [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_707909602407251978:ok])`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"FTA"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1', 'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-color (scope=cols)': '#efefef'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1', 'mark-color': '#01013c'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.16 06 S3 Houses Paid
- **Mark Type:** Shape
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_616711716993359873:qk]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"Paid"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1', 'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-color (scope=rows)': '#efefef', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'div-level (scope=cols)': '1', 'stroke-color (scope=cols)': '#efefef'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1', 'mark-color': '#01013c'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.17 06 S3 Houses Paid %
- **Mark Type:** Shape
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_616711716993359873:qk]`
- **Cols:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk] / [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_707909602407251978:ok])`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"Paid"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1', 'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-color (scope=cols)': '#efefef'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1', 'mark-color': '#01013c'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.18 08 %  Loyalty Free
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725852897291:qk]`
- **Cols:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk] / [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_707909602407251978:ok])`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"FTA"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#01013c', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#efefef'}
  - header-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - mark: {'shape': 'Calendar_icons/calendar_button_s1.png', 'size': '0.25187844038009644', 'mark-color': '#2af8b0', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-labels-range-field': '[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725852897291:qk]', 'mark-labels-range-scope': 'table'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.19 08 %  Loyalty Paid
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725852897291:qk]`
- **Cols:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk] / [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_707909602407251978:ok])`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"Paid"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#01013c', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#efefef'}
  - header-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - mark: {'shape': 'Calendar_icons/calendar_button_s1.png', 'size': '0.25187844038009644', 'mark-color': '#2af8b0', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-labels-range-field': '[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725852897291:qk]', 'mark-labels-range-scope': 'table'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.20 08 Customer Loyalty APC FREE
- **Mark Type:** Bar
- **Rows:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk] + [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725827448836:qk])`
- **Cols:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk] / [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_707909602407251978:ok])`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"FTA"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725827448836:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-format': 'n#,##0,K;-#,##0,K'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#01013c', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#efefef'}
  - header-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'mark-color': '#63cb97'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.25187844038009644', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-labels-range-scope': 'table', 'mark-labels-show': 'true', 'mark-labels-range-field': '[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk]'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'shape': 'Calendar_icons/calendar_button_s1.png', 'size': '0.25187844038009644'}


### 6.21 08 Customer Loyalty APC Paid
- **Mark Type:** Bar
- **Rows:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk] + [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725827448836:qk])`
- **Cols:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk] / [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_707909602407251978:ok])`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"Paid"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_217298725827448836:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-format': 'n#,##0,K;-#,##0,K'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#01013c', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#efefef'}
  - header-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'mark-color': '#63cb97'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.25187844038009644', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-labels-range-scope': 'table', 'mark-labels-show': 'true', 'mark-labels-range-field': '[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk]'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'shape': 'Calendar_icons/calendar_button_s1.png', 'size': '0.25187844038009644'}


### 6.22 08 Loyal VS Average Free
- **Mark Type:** Line
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[Multiple Values]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[:Measure Names]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[:Measure Names]` (class=categorical) values=['[union]', '"[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_304274494673506309:qk]"', '"[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_304274494674182152:qk]"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"FTA"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'title (scope=rows)': '< Hours >', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'width': '195'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false', 'color': '#01013c'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#01013c', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#efefef', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - header-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - mark: {'size': '0.07596684992313385', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'line-ends', 'mark-markers-mode': 'all', 'mark-labels-line-first': 'false'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.23 08 Loyal VS Average Paid
- **Mark Type:** Line
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[Multiple Values]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[:Measure Names]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[:Measure Names]` (class=categorical) values=['[union]', '"[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_304274494673506309:qk]"', '"[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_304274494674182152:qk]"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Application Type Calc (copy)_1385138403834327040:nk]` (class=categorical) values=['"Paid"']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'title (scope=rows)': '< Hours >', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'width': '195'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false', 'color': '#01013c'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#01013c', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#efefef', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - header-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - mark: {'size': '0.07596684992313385', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'line-ends', 'mark-markers-mode': 'all', 'mark-labels-line-first': 'false'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.24 Max Date S3 Sight
- **Mark Type:** Shape
- **Styles:**
  - cell: {'width': '77'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'true', 'shape': 'Transparent/Transparent ONE PIXEL.png'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}


### 6.25 Min Date S3 Sight
- **Mark Type:** Shape
- **Styles:**
  - cell: {'width': '77'}
  - cell: {'wrap': 'off'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'true', 'shape': 'Transparent/Transparent ONE PIXEL.png'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}


### 6.26 S3 00 Citizen Profile
- **Mark Type:** Shape
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'border-width': '0'}
  - header: {'border-width': '0', 'border-style': 'none', 'band-color (scope=cols)': '#00000000'}
  - pane: {'border-style': 'none', 'border-width': '0', 'band-color (scope=cols)': '#00000000'}
  - table: {'band-size (scope=cols)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'off', 'stroke-size': '0'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#f5f5f5', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'size': '1.6811602115631104', 'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'shape': 'Device Type/citizen ID_40.png', 'mark-color': '#787878'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.27 S3 00 Vivan sitting ours by brand
- **Mark Type:** Automatic
- **Rows:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763991289858:qk] + [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_266556848414228491:qk])`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_1434396527230038016:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_728457287732604928:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_266556848414228491:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '1', 'line-visibility': 'on', 'line-pattern-only': 'solid', 'stroke-color': '#f8f8f8'}
  - table-div: {'div-level (scope=rows)': '1', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#f8f8f8'}
  - title: {'border-color': '#d4d4d4', 'border-width': '0', 'border-style': 'none'}
  - mark: {'mark-color': '#c5c5c5'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.62569057941436768', 'mark-color': '#c5c5c5'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '1.5052486658096313', 'mark-color': '#c5c5c5'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.28 S3 01 vivan profile
- **Mark Type:** Shape
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000', 'display (scope=cols)': 'false'}
  - table: {'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-align': 'center', 'vertical-align': 'bottom'}
  - datalabel: {'color-mode': 'auto', 'font-size': '7'}
  - mark: {'size': '8.0265865325927734', 'mark-labels-mode': 'range', 'shape': 'circle', 'mark-labels-cull': 'true', 'mark-color': '#71e9ae', 'mark-labels-show': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.29 S3 03 Trend by brand
- **Mark Type:** Area
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[sum:Calculation_1267763315916341251:qk]`
- **Cols:** `([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk] * [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_start_date:qk])`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'tick-color': '#00000000'}
  - header: {'height': '16', 'border-width': '0', 'border-style': 'none', 'height-header': '10'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.30 S3 04 Vierwhip by device
- **Mark Type:** Bar
- **Rows:** `([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_728457287750049804:qk] + [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk])`
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:device_name:nk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'border-width': '0'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-style': 'none', 'border-width': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-color': '#f5f5f5', 'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'size': '0.60370165109634399', 'mark-color': '#01013c'}
  - mark: {'size': '1.6811602115631104', 'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'mark-color': '#999999'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '1.7911050319671631', 'mark-color': '#f5f5f5', 'mark-transparency': '255'}


### 6.31 S3 05 Vierwhip by class
- **Mark Type:** Bar
- **Rows:** `([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[sum:Calculation_1267763315916341251:qk] + [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_277815847522971653:qk])`
- **Cols:** `([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[yr:stream_start_date:ok] / ([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk] / [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_asset_class:nk]))`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_277815847522971653:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'border-width': '0'}
  - header: {'height': '10', 'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-style': 'none', 'border-width': '0', 'border-color (scope=rows)': '#e6e6e6', 'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0'}
  - zeroline: {'stroke-size': '1', 'line-visibility': 'on', 'line-pattern-only': 'solid', 'stroke-color': '#e6e6e6'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'div-level (scope=rows)': '0', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'div-level (scope=cols)': '2', 'stroke-color (scope=cols)': '#f8f8f8', 'stroke-color (scope=rows)': '#f8f8f8'}
  - header-div: {'stroke-color (scope=cols)': '#ffffff', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '0.33983424305915833'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '1.5272375345230103', 'mark-labels-cull': 'true', 'mark-labels-show': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.32 S3 06  Titles list
- **Mark Type:** Shape
- **Rows:** `([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:series_title:nk] / [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:asset_stream_id:nk])`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[Action (Brand,Stream Asset Class,YEAR(Stream Start Date))]` (class=categorical) values=['[crossjoin]', '[level-members]', '[level-members]', '[level-members]']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'width': '176', 'band-color (scope=rows)': '#00000000'}
  - label: {'display': 'true', 'vertical-align': 'center', 'text-align': 'left'}
  - pane: {'band-color (scope=cols)': '#f5f5f5', 'band-color (scope=rows)': '#00000000', 'background-color': '#00000000'}
  - table: {'band-size (scope=cols)': '1', 'band-size (scope=rows)': '1', 'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-align': 'left', 'vertical-align': 'center'}
  - mark: {'size': '1.5272375345230103', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-labels-range-min': 'true', 'mark-labels-range-max': 'true', 'mark-labels-show': 'false', 'mark-color': '#ffffff', 'shape': 'Calendar_icons/calendar_button4.png', 'mark-transparency': '237'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.33 S3 06 Citizen User type
- **Mark Type:** Bar
- **Rows:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk]`
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:brand:nk]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'vertical-align': 'top', 'wrap': 'off', 'text-align': 'center'}
  - datalabel: {'color-mode': 'auto', 'font-size': '8'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'true', 'size': '1.0544751882553101'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.34 S3 06 YR Calendar (Min Week label) 
- **Mark Type:** Text
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - cell: {'width': '76'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'true'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}


### 6.35 S3 07 Watch history Year Calendar
- **Mark Type:** Shape
- **Rows:** `([sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[twk:stream_start_date:ok] * [sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[usr:Calculation_689332251093139457:qk])`
- **Cols:** `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[wd:stream_start_date:ok]`
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'border-color': '#b0b0b0', 'border-width': '1', 'hnaxis': 'false', 'tick-color (scope=cols)': '#00000000', 'tick-color (scope=rows)': '#00000000'}
  - cell: {'color': '#333333'}
  - label: {'display': 'true'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'font-family': 'Arial'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - table-div: {'div-level (scope=rows)': '1', 'div-level (scope=cols)': '1', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=cols)': '#d4d4d4', 'stroke-color (scope=rows)': '#d4d4d4'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'vertical-align': 'center', 'text-orientation': '0', 'text-align': 'center'}
  - datalabel: {'color-mode': 'user', 'color': '#000000', 'font-weight': 'normal', 'font-size': '11'}
  - mark: {'size': '2.1546962261199951', 'shape': 'circle', 'mark-labels-range-min': 'false', 'mark-labels-range-field': '[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:stream_asset_class:nk]', 'mark-labels-range-max': 'true', 'mark-labels-mode': 'range', 'mark-labels-cull': 'false', 'mark-labels-show': 'false', 'mark-transparency': '255'}


### 6.36 S3 07 YR Calendar (Max Week label) 
- **Mark Type:** Text
- **Filters:**
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_1268326295230828544:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1v07an4178dn7a1019nmg06mkdxc].[none:Calculation_388998465767145482:nk]` (class=categorical) values=['true']
- **Styles:**
  - cell: {'width': '76'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'true'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}


### 6.37 S3 Data Sources
- **Mark Type:** Shape
- **Styles:**
  - axis: {'tick-color': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000', 'border-width': '0', 'border-style': 'none'}
  - pane: {'band-color (scope=rows)': '#00000000', 'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'false', 'size': '1.4172928333282471'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.38 S3 INTRO AVERAGE HOUSES 
- **Mark Type:** Shape
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'tick-color (scope=rows)': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000'}
  - pane: {'band-color (scope=rows)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1'}
  - dropline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - refline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'vertical-align': 'center', 'text-align': 'center', 'wrap': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'true', 'shape': 'Transparent/Transparent ONE PIXEL.png'}


### 6.39 S3 INTRO HOUSES
- **Mark Type:** Shape
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'tick-color (scope=rows)': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000'}
  - pane: {'band-color (scope=rows)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1'}
  - dropline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - refline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'true', 'shape': 'Transparent/Transparent ONE PIXEL.png', 'size': '1'}


### 6.40 S3 INTRO TOTAL CITIZENS
- **Mark Type:** Shape
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Styles:**
  - axis: {'tick-color (scope=rows)': '#00000000'}
  - cell: {'font-size': '12', 'text-format': 'n#,##0,.0K;-#,##0,.0K'}
  - header: {'band-color (scope=rows)': '#00000000'}
  - pane: {'band-color (scope=rows)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1'}
  - dropline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - refline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - cell: {'text-align': 'center', 'vertical-align': 'center', 'wrap': 'off'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'true', 'shape': 'Transparent/Transparent ONE PIXEL.png', 'size': '1'}


### 6.41 SS5 Bundle 5 Active 
- **Mark Type:** Bar
- **Cols:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_3053862763989266432:qk] + [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Total Customers Using Bundle S4 (copy)_511158602929782820:qk])`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Brands Per Customer (copy)_984599510882832394:ok]` (class=categorical) values=['[range]']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Total Customers Using Bundle S4 (copy)_511158602929782820:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false'}
  - cell: {'border-width': '0'}
  - pane: {'border-width': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'vertical-align': 'top', 'wrap': 'off', 'text-align': 'center'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection', 'mark-color': '#63cb97'}
  - cell: {'wrap': 'off', 'vertical-align': 'center', 'text-align': 'right'}
  - datalabel: {'color-mode': 'auto', 'font-size': '10'}
  - mark: {'mark-labels-show': 'true', 'size': '0.72464090585708618', 'mark-labels-cull': 'true', 'mark-labels-mode': 'all'}
  - cell: {'vertical-align': 'center', 'wrap': 'off', 'text-align': 'right'}
  - datalabel: {'color-mode': 'auto', 'font-weight': 'bold', 'font-family': 'Tableau Bold', 'font-size': '10'}
  - mark: {'mark-labels-show': 'true', 'size': '0.72464090585708618', 'mark-labels-cull': 'true', 'mark-labels-mode': 'all'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.42 SS5 Bundle 5 Apps
- **Mark Type:** Bar
- **Rows:** `([sqlproxy.1z0l0150hqpblq1665wn51st176n].[sum:Number of Customers for AP Group count (copy)_797700131675668480:qk] + [sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Total Customers Using Bundle S4 (copy)_511158602929782820:qk])`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Brands Per Customer (copy)_984599510882832394:ok]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Brands Per Customer (copy)_984599510882832394:ok]` (class=categorical) values=['[range]']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Total Customers Using Bundle S4 (copy)_511158602929782820:qk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false'}
  - cell: {'width': '179', 'border-width': '0'}
  - pane: {'border-width': '0'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'vertical-align': 'top', 'wrap': 'off', 'text-align': 'center'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection', 'mark-color': '#63cb97'}
  - pane: {'minwidth': '-1', 'maxwidth': '-1'}
  - cell: {'wrap': 'off', 'vertical-align': 'top', 'text-align': 'center'}
  - mark: {'mark-labels-show': 'true', 'size': '0.42779004573822021', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection'}
  - mark: {'mark-labels-show': 'true', 'size': '0.42779004573822021', 'mark-labels-cull': 'false', 'mark-labels-mode': 'selection'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.43 SS5 Bundle Names 
- **Mark Type:** Shape
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Selected Bundle S4 Filter (copy)_511158602932420649:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
- **Styles:**
  - table: {'background-color': '#00000000'}
  - cell: {'text-align': 'left', 'vertical-align': 'center', 'wrap': 'off'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'true', 'shape': 'Transparent/Transparent.png'}


### 6.44 SS5 Stack 5 Apps
- **Mark Type:** Shape
- **Rows:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Calculation_760545428354056192:nk]`
- **Cols:** `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[usr:Calculation_616711716993359873:qk]`
- **Filters:**
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Date Range for S3 THE SIGHT (copy)_995295565280477184:nk]` (class=categorical) values=['true']
  - `[sqlproxy.1z0l0150hqpblq1665wn51st176n].[none:Selected Bundle S4 Filter (copy)_511158602932420649:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'border-width (scope=cols)': '0', 'border-width (scope=rows)': '0'}
  - header: {'border-width (scope=rows)': '0', 'border-style (scope=rows)': 'none', 'border-width (scope=cols)': '0', 'border-style (scope=cols)': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none', 'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=rows)': '1', 'band-size (scope=cols)': '1'}
  - worksheet: {'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'size': '4.798032283782959', 'mark-labels-show': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.45 Top 10 Network
- **Mark Type:** Automatic
- **Rows:** `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Latitude (generated)]`
- **Cols:** `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Longitude (generated)]`
- **Filters:**
  - `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[none:id:nk]` (class=categorical) values=['[union]', '"ABC"', '"auth0|66615f02517b9184fb8bafbc"', '"Flash"', '"Netflix"']
- **Encodings:**
  - type=space, attr=space, field=[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Latitude (generated)]
  - type=space, attr=space, field=[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Longitude (generated)]
  - type=rangesize, attr=size, field=[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[sum:size:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - map: {'washout': '0'}
  - mark: {'size': '0.0099999997764825821', 'mark-color': '#c0c0c0', 'mark-transparency': '121'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '1.6811602115631104', 'mark-color': '#000000'}
  - mark: {'size': '0.0099999997764825821', 'mark-transparency': '0'}


### 6.46 Top 1K Network  Graph
- **Mark Type:** Automatic
- **Rows:** `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Latitude (generated)]`
- **Cols:** `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Longitude (generated)]`
- **Filters:**
  - `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[none:Calculation_834573356149358592:nk]` (class=categorical) values=['true']
- **Encodings:**
  - type=space, attr=space, field=[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Latitude (generated)]
  - type=space, attr=space, field=[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[Longitude (generated)]
  - type=rangesize, attr=size, field=[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[sum:size:qk]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'show-null-value-warning': 'false', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - legend: {'col-width': '140'}
  - legend-title-text: {'shape': 'Legend'}
  - map: {'washout': '0'}
  - mark: {'size': '0.0099999997764825821', 'mark-color': '#c0c0c0', 'mark-transparency': '65'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'size': '2.6408839225769043', 'mark-color': '#000000'}
  - mark: {'size': '0.0099999997764825821', 'mark-transparency': '0'}


### 6.47 Top 1k Number of Houses
- **Mark Type:** Shape
- **Cols:** `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[none:size:ok]`
- **Filters:**
  - `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[none:Calculation_834573356149358592:nk]` (class=categorical) values=['true']
  - `[federated.1b5hgdw0c475h8139kbn00lzacx5 (copy)].[none:size:ok]` (class=categorical) values=['[union]', '3', '4', '5', '6']
- **Styles:**
  - label: {'font-weight': 'bold', 'color': '#01013c'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - legend: {'col-width': '160'}
  - legend-title-text: {'color': 'Loyal to House'}
  - mark: {'shape': ':filled/circle'}


---
## 7. Dashboards & Layout

### 7.1 Hubbl Universe Unveiled Season 3 House Of Hubblos
- **Size:** 1400 x 8924 px
- **Min Size:** 1400 x 8924 px

#### Worksheet Placements
| Worksheet | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| **S3 INTRO HOUSES** | (23142, 2489) | 2142 x 336 |
| **S3 INTRO TOTAL CITIZENS** | (17427, 3274) | 4285 x 314 |
| **S3 INTRO AVERAGE HOUSES ** | (58854, 3274) | 1428 x 314 |
| **S3 Data Sources** | (7143, 4304) | 3571 x 448 |
| **02 S3 Citizens (2)** | (14569, 6871) | 74354 x 2117 |
| **03 S3 Houses ** | (14569, 10457) | 74354 x 1121 |
| **04 S3 Brands per Customer ** | (14569, 13258) | 74354 x 2274 |
| **08 Customer Loyalty APC Paid** | (48213, 21214) | 21428 x 336 |
| **08 Customer Loyalty APC Paid** | (12640, 21550) | 57001 x 2449 |
| **06 S3 Houses Paid** | (12640, 23999) | 57001 x 560 |
| **08 %  Loyalty Paid** | (12640, 24906) | 57001 x 2538 |
| **06 S3 Houses Paid %** | (12640, 27444) | 57001 x 471 |
| **08 Loyal VS Average Paid** | (71568, 21551) | 17004 x 6364 |
| **08 Customer Loyalty APC FREE** | (48213, 22210) | 21428 x 352 |
| **08 Customer Loyalty APC FREE** | (12640, 22562) | 57001 x 2656 |
| **06 S3 Houses Free** | (12640, 25218) | 57001 x 493 |
| **08 %  Loyalty Free** | (12640, 26075) | 57001 x 2656 |
| **06 S3 Houses Free % ** | (12640, 28731) | 57001 x 493 |
| **08 Loyal VS Average Free** | (71497, 22550) | 17143 x 6686 |
| **05 S3 Fee Paid Both** | (46499, 34011) | 39285 x 560 |
| **05 S3 Fee Paid Both Perference** | (10785, 34571) | 78431 x 785 |
| **05 S3 Fee Paid Both** | (10785, 35692) | 78431 x 2218 |
| **Top 10 Network** | (64567, 39031) | 22864 x 37 |
| **SS5 Stack 5 Apps** | (22926, 40935) | 4286 x 3305 |
| **SS5 Bundle Names ** | (46855, 39837) | 35714 x 584 |
| **SS5 Bundle 5 Active ** | (30427, 40421) | 58789 x 560 |
| **SS5 Bundle 5 Apps** | (30427, 40981) | 58789 x 3272 |
| **Top 1K Network  Graph** | (11071, 52468) | 14285 x 336 |
| **Top 1K Network  Graph** | (11143, 53106) | 77712 x 10140 |
| **Top 1k Number of Houses** | (11143, 63538) | 77712 x 897 |
| **Top 1k Number of Houses** | (11143, 64828) | 77712 x 3362 |
| **Min Date S3 Sight** | (7571, 78869) | 3571 x 359 |
| **Max Date S3 Sight** | (11142, 78869) | 3571 x 359 |
| **S3 00 Citizen Profile** | (14356, 79911) | 4286 x 448 |
| **S3 01 vivan profile** | (10499, 80751) | 12000 x 1569 |
| **S3 06 Citizen User type** | (10499, 82320) | 12000 x 617 |
| **S3 03 Trend by brand** | (10570, 83228) | 11858 x 1479 |
| **S3 04 Vierwhip by device** | (10570, 85188) | 11858 x 1491 |
| **S3 05 Vierwhip by class** | (27357, 79766) | 35572 x 2532 |
| **S3 00 Vivan sitting ours by brand** | (64856, 79766) | 23353 x 2532 |
| **S3 07 YR Calendar (Max Week label) ** | (27357, 83216) | 3571 x 336 |
| **S3 06 YR Calendar (Min Week label) ** | (27357, 86411) | 3571 x 336 |
| **S3 07 Watch history Year Calendar** | (30928, 82936) | 32142 x 3811 |
| **S3 06  Titles list** | (64855, 82936) | 21647 x 3811 |
| **04 Binge top N & N Rank** | (17926, 88807) | 1428 x 3901 |
| **04 Binge top N & N citizens** | (19354, 88807) | 29285 x 3901 |
| **04 Kayo top N & N Rank** | (59993, 88807) | 1428 x 3901 |
| **04 Kayo top N & N citizens** | (61421, 88807) | 29285 x 3901 |
| **04 Flash top N & N Rank** | (17926, 92974) | 1428 x 4081 |
| **04 Flash top N & N citizens** | (19354, 92974) | 29285 x 4081 |
| **04 Lifestyle top N series & N Rank** | (59993, 92974) | 1428 x 4081 |
| **04 Lifestyle top N series & N citizens (2)** | (61421, 92974) | 29285 x 4081 |

#### Image Placements
| Image | Position (x,y) | Size (w x h) |
|-------|---------------|--------------|
| `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1121 |
| `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1121 |
| `Image/Hubbl_Diamond_Deep_Mint_USE_ON_WHITE.png` | (7143, 1121) | 14285 x 672 |
| `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 4752) | 3571 x 1121 |
| `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 4752) | 3571 x 1121 |
| `Image/Night watch.png` | (11784, 5873) | 2286 x 381 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 17079) | 3571 x 1121 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 17079) | 3571 x 1121 |
| `Image/jonsnow.png` | (49356, 20363) | 3571 x 560 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 30526) | 3571 x 1121 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 30526) | 3571 x 1121 |
| `Image/single house.png` | (12570, 39031) | 25571 x 37 |
| `Image/two house.png` | (38783, 39031) | 25142 x 37 |
| `Image/icon_stack5.svg` | (10785, 39893) | 3571 x 560 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 45094) | 3571 x 1121 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 45094) | 3571 x 1121 |
| `Image/jonsnow.png` | (68357, 50182) | 3571 x 672 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 71988) | 3571 x 1121 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 71988) | 3571 x 1121 |
| `Image/3eyed.png` | (9070, 74263) | 25000 x 2667 |
| `Image/bran_40.png` | (67619, 77546) | 3571 x 560 |
| `Image/S03E4_-_Bran_%26_Jojen 1.png` | (10784, 87687) | 5714 x 874 |
| `Image/Three-Eyed_Raven_Down.png` | (72208, 87911) | 4285 x 650 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 87676) | 3571 x 1121 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 87676) | 3571 x 1121 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 93278) | 3571 x 1121 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 93278) | 3571 x 1121 |

#### Parameter Controls
- **[Parameters].[Parameter 10]** at (61071, 4360) size 7143x381
- **[Parameters].[Parameter 11]** at (74642, 4360) size 7143x381
- **[Parameters].[p.STREAMING APP SWAP (copy)_1536008995235618818]** at (35071, 20363) size 14285x560
- **[Parameters].[Application 1 (copy) (copy)_511158602920865809]** at (11498, 41036) size 10714x560
- **[Parameters].[Application 2 (copy) (copy)_511158602920865810]** at (11498, 41697) size 10714x560
- **[Parameters].[Application 3 (copy) (copy)_511158602920865811]** at (11498, 42358) size 10714x560
- **[Parameters].[S5.App3 (copy)_511158602922057749]** at (11498, 43019) size 10714x560
- **[Parameters].[S5.App4 (copy)_511158602922127382]** at (11498, 43680) size 10714x561
- **[Parameters].[Parameter 17]** at (41784, 52468) size 7142x336
- **[Parameters].[Start Date for TV ADV (copy)_1434396527230349313]** at (61140, 78869) size 7857x359
- **[Parameters].[End Date for TV ADV (copy)_1434396527230488578]** at (76139, 78869) size 7857x359
- **[Parameters].[Parameter 14]** at (10499, 80359) size 12000x381
- **[Parameters].[Parameter 15]** at (23640, 87911) size 10714x650
- **[Parameters].[Top N Asset Classes (copy)_55169146041806859]** at (37925, 87911) size 7142x650
- **[Parameters].[Binge Top N Series Title S3 (copy)_904660627464331275]** at (52209, 87911) size 7142x650

#### Layout Structure
*373 layout zones (flow containers and spacers)*

| Direction | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| vert | (0, 0) | 100000 x 117316 |
| horz | (0, 0) | 100000 x 1121 |
| vert | (3571, 0) | 92858 x 1121 |
| horz | (0, 1121) | 100000 x 3631 |
| vert | (7143, 1121) | 85715 x 3631 |
| horz | (7143, 1121) | 85715 x 672 |
| horz | (7143, 2152) | 85715 x 2152 |
| vert | (10642, 2152) | 82216 x 2152 |
| horz | (10642, 2489) | 82216 x 336 |
| horz | (10642, 3274) | 82216 x 314 |
| horz | (7143, 4304) | 85715 x 448 |
| vert | (61071, 4304) | 7143 x 448 |
| vert | (74642, 4304) | 7143 x 448 |
| horz | (0, 4752) | 100000 x 1121 |
| vert | (3571, 4752) | 92858 x 1121 |
| horz | (0, 5873) | 100000 x 11206 |
| vert | (10713, 5873) | 78574 x 11206 |
| horz | (10713, 5873) | 78574 x 381 |
| horz | (10713, 6478) | 78574 x 10377 |
| vert | (14498, 6523) | 74496 x 10287 |
| vert | (14498, 6523) | 74496 x 3586 |
| vert | (14498, 10109) | 74496 x 2801 |
| horz | (14569, 11578) | 74354 x 224 |
| vert | (14498, 12910) | 74496 x 3900 |
| horz | (0, 17079) | 100000 x 1121 |
| vert | (3571, 17079) | 92858 x 1121 |
| horz | (3571, 17639) | 92858 x 560 |
| vert | (43393, 17639) | 13214 x 560 |
| horz | (0, 18200) | 100000 x 12326 |
| vert | (7142, 18200) | 85143 x 12326 |
| horz | (7213, 18211) | 85001 x 650 |
| vert | (71784, 18256) | 2143 x 560 |
| horz | (7213, 18861) | 85001 x 11587 |
| vert | (10784, 18861) | 77859 x 11587 |
| horz | (10784, 19130) | 77859 x 1233 |
| horz | (10784, 20363) | 77859 x 560 |
| horz | (10784, 21203) | 77859 x 6723 |
| vert | (12569, 21203) | 57143 x 6723 |
| vert | (12640, 21214) | 57001 x 3345 |
| horz | (12640, 21214) | 57001 x 336 |
| vert | (12640, 24570) | 57001 x 3345 |
| horz | (12640, 24570) | 57001 x 336 |
| vert | (71497, 21203) | 17146 x 6723 |
| horz | (10784, 22198) | 77859 x 7038 |
| vert | (12569, 22198) | 57143 x 7038 |
| vert | (12640, 22210) | 57001 x 3501 |
| horz | (12640, 22210) | 57001 x 352 |
| vert | (12640, 25723) | 57001 x 3501 |
| horz | (12640, 25723) | 57001 x 352 |
| vert | (71497, 22198) | 17143 x 7038 |
| horz | (10784, 28206) | 77859 x 2241 |
| vert | (12570, 28206) | 74287 x 2241 |
| horz | (0, 30526) | 100000 x 1121 |
| vert | (3571, 30526) | 92858 x 1121 |
| horz | (3571, 31086) | 92858 x 560 |
| vert | (42143, 31086) | 15714 x 560 |
| horz | (0, 31647) | 100000 x 13447 |
| vert | (7143, 31647) | 85715 x 13447 |
| vert | (7143, 32319) | 85715 x 6835 |
| horz | (7214, 32330) | 85573 x 6813 |
| vert | (10785, 32330) | 78431 x 6813 |
| horz | (10785, 32330) | 78431 x 1681 |
| vert | (10785, 34011) | 78431 x 1345 |
| horz | (10785, 34011) | 78431 x 560 |
| horz | (10785, 35356) | 78431 x 336 |
| horz | (10785, 35692) | 78431 x 2218 |
| horz | (10785, 37910) | 78431 x 1121 |
| horz | (10785, 39031) | 78431 x 112 |
| vert | (12570, 39031) | 74861 x 112 |
| horz | (12570, 39031) | 74861 x 37 |
| horz | (12570, 39068) | 74861 x 38 |
| horz | (7143, 39154) | 85715 x 448 |
| horz | (7143, 39602) | 85715 x 5043 |
| horz | (10785, 39613) | 17857 x 5021 |
| vert | (10785, 39613) | 17857 x 5021 |
| horz | (10785, 39893) | 17857 x 560 |
| horz | (10785, 40924) | 17857 x 3328 |
| vert | (11498, 40935) | 10714 x 3306 |
| vert | (22926, 40935) | 4286 x 3306 |
| vert | (30427, 39613) | 58789 x 5021 |
| horz | (30427, 39837) | 58789 x 584 |
| horz | (0, 45094) | 100000 x 1121 |
| vert | (3571, 45094) | 92858 x 1121 |
| horz | (3571, 45654) | 92858 x 560 |
| vert | (42857, 45654) | 14286 x 560 |
| vert | (0, 46215) | 100000 x 25773 |
| horz | (0, 46215) | 100000 x 3586 |
| vert | (7143, 46215) | 85714 x 3586 |
| vert | (7214, 46226) | 85572 x 3564 |
| horz | (7285, 47403) | 85430 x 2152 |
| horz | (0, 49801) | 100000 x 19050 |
| vert | (7143, 49801) | 85714 x 19050 |
| horz | (7214, 50182) | 85572 x 672 |
| horz | (7214, 50854) | 85572 x 2017 |
| vert | (11071, 50899) | 77858 x 1927 |
| horz | (11071, 52468) | 77858 x 336 |
| horz | (7214, 52871) | 85572 x 15688 |
| horz | (9286, 52916) | 81429 x 15598 |
| vert | (11143, 52927) | 77712 x 15576 |
| horz | (0, 68851) | 100000 x 2857 |
| vert | (7143, 68851) | 85714 x 2857 |
| horz | (7214, 69041) | 85572 x 2185 |
| horz | (7214, 71226) | 85572 x 112 |
| horz | (42571, 71271) | 14857 x 22 |
| vert | (44714, 69504) | 10571 x 2065 |
| horz | (0, 71988) | 100000 x 1121 |
| vert | (3571, 71988) | 92858 x 1121 |
| vert | (0, 73109) | 100000 x 14567 |
| horz | (0, 73389) | 100000 x 14007 |
| vert | (7143, 73389) | 85714 x 14007 |
| horz | (7214, 73400) | 85572 x 673 |
| vert | (7214, 74073) | 85572 x 3047 |
| horz | (7285, 74263) | 85430 x 2667 |
| vert | (7214, 77120) | 85572 x 10265 |
| horz | (7285, 77501) | 85430 x 650 |
| horz | (7285, 78151) | 85430 x 673 |
| horz | (7285, 78824) | 85430 x 449 |
| horz | (7285, 79273) | 85430 x 7821 |
| horz | (9357, 79318) | 14286 x 7731 |
| vert | (10499, 79329) | 12000 x 7709 |
| horz | (10499, 79911) | 12000 x 448 |
| vert | (10499, 82937) | 12000 x 1960 |
| horz | (10499, 84897) | 12000 x 1793 |
| vert | (10570, 84908) | 11858 x 1771 |
| horz | (25429, 79318) | 65215 x 7731 |
| vert | (27286, 79329) | 61001 x 7709 |
| horz | (27286, 79508) | 61001 x 2801 |
| horz | (27286, 79508) | 35714 x 2801 |
| vert | (27286, 79508) | 35714 x 2801 |
| horz | (63000, 79508) | 25287 x 2801 |
| vert | (64785, 79508) | 23495 x 2801 |
| horz | (27286, 82645) | 61001 x 280 |
| horz | (27286, 82925) | 61001 x 3833 |
| vert | (27357, 82936) | 3571 x 3811 |
| vert | (0, 87676) | 100000 x 5603 |
| horz | (0, 87676) | 100000 x 896 |
| horz | (7142, 87676) | 85714 x 896 |
| vert | (16498, 87687) | 70714 x 874 |
| horz | (16498, 87911) | 70714 x 650 |
| horz | (0, 88796) | 100000 x 3923 |
| horz | (7142, 88796) | 85714 x 3923 |
| horz | (7142, 92962) | 85714 x 4105 |
| horz | (0, 92719) | 100000 x 560 |
| vert | (0, 87676) | 100000 x 6723 |
| horz | (0, 87676) | 100000 x 1121 |
| vert | (3571, 87676) | 92858 x 1121 |
| horz | (3571, 87676) | 92858 x 560 |
| vert | (42857, 87676) | 14286 x 560 |
| horz | (3571, 88236) | 92858 x 560 |
| horz | (0, 88797) | 100000 x 4481 |
| vert | (7143, 88797) | 85714 x 4481 |
| horz | (7143, 89918) | 85714 x 1589 |
| horz | (7143, 92628) | 85714 x 650 |
| horz | (0, 93278) | 100000 x 1121 |
| vert | (3571, 93278) | 92858 x 1121 |
| horz | (3571, 93278) | 92858 x 560 |
| horz | (3571, 93838) | 92858 x 560 |

---
## 8. Dashboard Text Content

### Hubbl Universe Unveiled Season 3 House Of Hubblos

**[bold=true, fontcolor=#2ee2a0, fontsize=22]**
> Universe Unveiled Season 3: The Houses of Hubblos

**[bold=true, fontcolor=#d4d4d4, fontsize=14]**
> Welcome to Hubblos, a mystical streaming universe inspired by the epic tales of Game of Thrones and House of Dragons.

**[bold=true, fontcolor=#d4d4d4, fontsize=14]**
> In this vast realm,

**[bold=true, fontcolor=#d4d4d4, fontsize=14]**
> noble houses represent the various streaming apps that rule the entertainment world.

**[bold=true, fontcolor=#d4d4d4, fontsize=14]**
> Each house boasts unique strengths and appeals to the citizens of Hubblos, who are the dedicated customers.

**[bold=true, fontcolor=#d4d4d4, fontsize=12]**
> In Hubblos,

**[bold=true, fontcolor=#d4d4d4, fontsize=12]**
> citizens navigate their allegiances, each connected to an average of

**[bold=true, fontcolor=#d4d4d4, fontsize=12]**
> houses. These allegiances are not just superficial;

**[bold=true, fontcolor=#d4d4d4, fontsize=12]**
> they reflect deep engagement and commitment. The average streaming hours per citizen serve as a testament to their devotion to their chosen houses, showcasing the rich tapestry of preferences that define this unique universe.

**[fontalignment=2, fontcolor=#898989, fontsize=10]**
> To tailor your journey through Hubblos, please select your desired start date

**[fontcolor=#898989, fontsize=10]**
> and end date

**[bold=true, fontcolor=#01013c, fontsize=14]**
> Hubbl: Characters and Houses Explanation

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Citizens of Hubblos

**[bold=true, fontcolor=#01013c, fontsize=12]**
> •        Citizens (Customers): The lifeblood of Hubblos, representing total users. Each citizen has unique viewing habits and allegiances, reflecting their diverse tastes and preferences. Citizen audiences range from the casual binger to the devoted cinephile, from sports enthusiasts to those who traverse varied genres.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Houses (Streaming Apps):

**[fontcolor=#c0c0c0, fontname=Arial]**
> |_____________________________________________

**[bold=true, fontcolor=#898989, fontname=Arial, fontsize=10]**
> Paid

**[fontcolor=#c0c0c0, fontname=Arial]**
> _______________________________________|

**[fontcolor=#c0c0c0, fontname=Arial]**
> |_______________________

**[bold=true, fontcolor=#898989, fontname=Arial, fontsize=10]**
> Free

**[fontcolor=#c0c0c0, fontname=Arial]**
> ________________________|

**[bold=true, fontcolor=#01013c, fontsize=12]**
> •        Houses (Streaming Apps): The 16 noble houses are the pillars of Hubblos, each offering distinct content that captivates the citizens. Whether it's thrilling dramas, live sports, blockbuster movies, or enchanting children's content, each house has its own unique allure that draws in loyal viewers and shapes the cultural landscape of Hubblos.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Alliances: Between Citizens to Houses:

**[bold=true, fontcolor=#01013c, fontsize=12]**
> •        Alliances: Much like the shifting loyalties in Westeros, the citizens of Hubblos form intricate networks of allegiance. Alliances are created through individual customer co-usage, reflecting the total streaming hours across multiple apps. The average citizen spends 67 hours streaming and uses 3-8 different apps. While some prefer to remain loyal to a single app, others spread their time across up to 16 apps. These diverse viewing patterns create a complex network of co-usage, defining the intricate social structure of Hubblos.

**[bold=true, fontalignment=1, fontcolor=#0d0d0d, fontname=Arial, fontsize=14]**
> The Noble Houses of Hubblos:

**[fontalignment=1, fontcolor=#0d0d0d, fontname=Arial, fontsize=14]**
> Exploring the Key Players

**[bold=true, fontcolor=#898989]**
> Select a filter & Unveil the story

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Hubblos

**[fontcolor=#01013c, fontsize=12]**
> is home to

**[bold=true, fontcolor=#01013c, fontsize=12]**
> 16 noble houses

**[fontcolor=#01013c, fontsize=12]**
> , each with its unique charm and loyal followers. Here are the main houses and their characteristics, along with the number of active customers per house and the percentage of customer loyalty, represented by customers who spend  spend

**[fontcolor=#000000, fontname=Benton Sans Book, fontsize=12]**
> the

**[bold=true, fontcolor=#000000, fontname=Benton Sans Book, fontsize=12]**
> maximum

**[bold=true, fontcolor=#01013c, fontname=Arial, fontsize=12]**
> percentage of their

**[fontcolor=#01013c, fontsize=12]**
> viewing time on each house.

**[fontname=Arial]**
> Choose House Type: Begin Unveiling Insights

**[bold=true, fontcolor=#01013c, fontname=Tableau Bold, fontsize=12]**
> The Gold-Crowned Houses Ranked by Active Citizens

**[bold=true, fontcolor=#01013c, fontname=Tableau Bold, fontsize=12]**
> Alternative View: Ranked by Percentage of Loyal Citizens

**[bold=true, fontalignment=1, fontcolor=#01013c, fontname=Tableau Bold, fontsize=12]**
> Hours per Loyal Citizen

**[bold=true, fontcolor=#01013c, fontname=Tableau Bold, fontsize=12]**
> The Free Houses Ranked by Active Citizens

**[bold=true, fontcolor=#01013c, fontname=Tableau Bold, fontsize=12]**
> Alternative View: Ranked by Percentage of Loyal Citizens

**[bold=true, fontalignment=1, fontcolor=#01013c, fontname=Tableau Bold, fontsize=12]**
> Hours per Loyal Citizen

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Understanding Citizen Loyalty

**[bold=true, fontcolor=#01013c, fontsize=12]**
> to Houses in Hubblos

**[fontcolor=#01013c, fontsize=12]**
> The percentage of customer loyalty reflects the portion of customers who spend

**[fontcolor=#000000, fontname=Benton Sans Book, fontsize=12]**
> the

**[bold=true, fontcolor=#000000, fontname=Benton Sans Book, fontsize=12]**
> maximum

**[bold=true, fontcolor=#01013c, fontname=Arial, fontsize=12]**
> percentage of their

**[fontcolor=#01013c, fontsize=12]**
> viewing time on a particular house.

**[fontcolor=#01013c, fontsize=12]**
> This metric highlights the houses that have successfully captivated their audience, creating strong bonds and dedicated followings. By exploring the allegiances and viewing habits of the citizens of Hubblos, we can gain a deeper understanding of the intricate web of preferences that define this unique universe. This data story not only paints a vivid picture of the streaming landscape but also offers valuable insights into the dynamics of customer engagement and loyalty.

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=14]**
> The Citizens of Hubblos:

**[fontalignment=1, fontcolor=#01013c, fontname=Arial, fontsize=14]**
> Connected Houses and Living Locations

**[fontcolor=#01013c, fontsize=12]**
> The citizens of Hubblos are as diverse in their connections as they are in their preferences. While some pledge allegiance to a single house, others navigate the complex web of multiple houses. Here’s a breakdown of their loyalties and allegiances, visually representing the intricate connections within Hubblos. Visualize the citizens by how many unique streaming apps they use, which translates to how many houses they connected and where they live.

**[bold=true, fontcolor=#000000, fontname=Tableau Bold, fontsize=12]**
> Which

**[bold=true, fontcolor=#01013c, fontname=Tableau Bold, fontsize=12]**
> House Type Do Citizens Prefe

**[bold=true, fontcolor=#4e79a7, fontname=Arial, fontsize=12]**
> Free

**[bold=true, fontcolor=#7cbbc5, fontname=Arial, fontsize=12]**
> Paid

**[bold=true, fontcolor=#999999, fontname=Arial, fontsize=12]**
> or Both?

**[bold=true, fontcolor=#01013c, fontname=Tableau Bold, fontsize=14]**
> Citizens Grouped by # of Connected Noble Houses

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Key Insights:

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Single-App Citizens:

**[fontcolor=#01013c, fontsize=12]**
> Approximately 4% of citizens pledge loyalty to just one house, forming strong but isolated connections.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Dual-App Citizens:

**[fontcolor=#01013c, fontsize=12]**
> Around 5% of citizens connect with two houses, showing a balance between dedicated and diverse viewing.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Multi-App Citizens:

**[fontcolor=#01013c, fontsize=12]**
> The majority, using between 3 to 8 apps, create a dense network in the center of Hubblos, showcasing high engagement and varied interests.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Single House Loyalty:

**[fontcolor=#01013c, fontsize=12]**
> A citizen who only uses Netflix, for instance, will reside near the Netflix house, represented by a single line connecting them to it.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Two House Allegiances:

**[fontcolor=#01013c, fontsize=12]**
> Citizens using multiple apps, say 2, will live between the houses they frequent. For example, a person using both Netflix and Binge will be positioned between these two houses, with lines connecting them to each.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Central Citizens:

**[fontcolor=#01013c, fontsize=12]**
> Those using many apps, such as 7, will be situated more centrally in the Hubblos universe. They will have multiple lines connecting them to the various houses they use, illustrating their central role in the network.

**[fontcolor=#01013c, fontname=Arial, fontsize=14]**
> The living locations of citizens within Hubblos vary based on their streaming habits:

**[fontcolor=#01013c, fontname=Tableau Bold, fontsize=14]**
> Which Alliances of Houses Rule Over the Citizen Groups?

**[bold=true, fontcolor=#01013c, fontsize=14]**
> Forge Your Alliances

**[bold=true, fontalignment=1, fontcolor=#01013c]**
> Test the Strength of Your  Alliances

**[bold=true, fontalignment=1, fontcolor=#01013c]**
> Among Citizen Groups

**[bold=true, fontcolor=#01013c, fontsize=12]**
> How Do the Your Alliances of

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=14]**
> The Map of Hubblos: The Network of Connections

**[fontalignment=1, fontcolor=#01013c, fontsize=12]**
> Interconnections and Alliances

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Interconnections

**[fontcolor=#01013c, fontsize=12]**
> The true strength of Hubblos lies in its interconnected houses and citizens. Citizens often align with multiple houses, creating a web of alliances. Let's explore these connections through the grand map of Hubblos.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Alliances

**[fontcolor=#01013c, fontsize=12]**
> The map of Hubblos, much like the map of Westeros, reveals the intricate connections and alliances between the noble houses and citizens. Each house and citizen is represented by a node, and the lines connecting them illustrate the number of shared citizens. Thicker lines indicate stronger alliances, where more citizens pledge loyalty to both houses.

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=14]**
> Unveil the Mystical Map of Hubblos

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=12]**
> Explanation of the Visualization

**[default]**
> Choose Filter : Start Unveiling Insights

**[fontcolor=#01013c, fontsize=12]**
> The map of Hubblos, akin to a network map, reveals the living locations and connections of citizens based on their streaming habits.

**[fontcolor=#01013c, fontsize=12]**
> Each house is represented by a node, and citizens are shown as points connected to these nodes by lines:

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Strong Connections:

**[fontcolor=#01013c, fontsize=12]**
> Amount lines indicate a higher number of shared citizens between houses, showing stronger connections.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Central and Peripheral Positions:

**[fontcolor=#01013c, fontsize=12]**
> Citizens positioned centrally use more apps and thus have more connections, while those on the periphery use fewer apps and have fewer connections.

**[default]**
> Choose Filter : Start Unveiling Insights

**[fontcolor=#01013c, fontname=Arial, fontsize=12]**
> Loyal to House: Reveal Your House Allegiance!

**[fontcolor=#01013c, fontname=Arial, fontsize=12]**
> Top 1000 Citizens Grouped by Connected Noble Houses:

**[fontcolor=#000000, fontname=Arial, fontsize=12]**
> Select to Highlight Citizens

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Key Insights into Alliances:

**[fontcolor=#01013c, fontsize=12]**
> 1.        Strongest Alliances: The map shows that House A and House B share the most citizens, creating a powerful bond. This indicates a high level of content crossover and shared audience interests between these houses.

**[fontcolor=#01013c, fontsize=12]**
> 2.        Central Houses: Houses that appear at the center of the map, such as Neflix, are key players with numerous connections. Their centrality suggests they are popular among a diverse audience, acting as hubs in the network.

**[fontcolor=#01013c, fontsize=12]**
> 3.        Peripheral Houses: Houses on the outskirts, like House Flash, have fewer connections but still hold strategic importance. These houses may cater to niche audiences or offer specialized content that attracts dedicated viewers.

**[bold=true, fontalignment=2, fontcolor=#01013c, fontsize=14]**
> Baseline Viewing Analysis

**[bold=true, fontcolor=#01013c, fontsize=12]**
> This comprehensive analysis provides a deep dive into viewing and session data across multiple dimensions, including provider type, asset type, title, viewing format, genre, frequency, tenure, and SVOD holdings.

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=14]**
> The Magic of the Sight

**[bold=true, fontcolor=#f5f7fa, fontsize=8]**
> ← Select a Channel to Highlight

**[bold=true, fontcolor=#01013c, fontsize=12, italic=true]**
> "I have been watching you. All of you. All of your lives, with a thousand eyes and one."

**[bold=true, fontcolor=#01013c, fontsize=12, italic=true]**
> ―Three-Eyed Raven

**[bold=true, fontcolor=#01013c, fontsize=12]**
> Welcome, Seer. As the Three-Eyed Raven, Bran Stark, you now possess the ability to perceive the past and present of the citizens of Hubblos. Through the magic of the Sight, delve into the intricacies of customer behavior and uncover the hidden patterns that shape their engagement.

**[bold=true, fontcolor=#01013c, fontsize=12]**
> As the Three-Eyed Raven, you can filter by Citizen ID to explore and reveal the true nature of citizen behavior. From login frequencies to streaming durations and preferred asset titles, let's delve into these patterns with the power of the Sight.

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=12]**
> The Sight - Customer Usage Analytical Dashboard

**[default]**
> Click on Citizen ID: Begin Unveiling the Sights

**[fontalignment=1, fontcolor=#01013c, fontsize=11]**
> Harnessing the mystical powers of the Three-Eyed Raven,  you can now explore the lives of Hubblos' citizens of

**[bold=true, fontalignment=1, fontcolor=#01013c, fontsize=11]**
> Binge, Kayo, Flash, Lifestyle

**[fontalignment=1, fontcolor=#01013c, fontsize=11]**
> with unparalleled clarity. This analytical dashboard provides insights that are both profound and actionable.

**[fontalignment=2, fontcolor=#898989, fontsize=10]**
> To tailor your magic journey through the sight, please select your desired start date

**[fontcolor=#898989, fontsize=10]**
> and end date

**[default]**
> 1. Choose Your Citizen ID

**[default]**
> Watch Trend

**[fontname=Arial]**
> Arsenal of the Watch

**[fontcolor=#555555, fontname=Arial]**
> Understanding Citizen Behavior

**[fontcolor=#555555, fontname=Arial]**
> Usage Across the Realm of Hubblos

**[fontcolor=#555555, fontname=Arial]**
> Weekly Waypoints of the Watch

**[fontcolor=#555555, fontname=Arial]**
> Earned Titles: Lords of 'Stream Asset Title'

**[default]**
> WK #

**[fontcolor=#01013c]**
> Let's Explore

**[fontcolor=#01013c]**
> 's Top

**[fontcolor=#01013c]**
> Titles and Top

**[fontcolor=#01013c]**
> Citizens of Each Title

**[default]**
> Click on circle Citizen ID: Begin Unveiling the Sights

**[fontalignment=1]**
> House of Binge

**[default]**
> House of Kayo

**[fontcolor=#01013c]**
> House of Flash

**[fontcolor=#01013c]**
> House of Lifestyle

**[bold=true, fontalignment=1, fontcolor=#01013e, fontname=Arial, fontsize=20]**
> The End: Await the Unfolding in Season 4

**[bold=true, fontcolor=#01013e, fontname=Arial, fontsize=16]**
> Season 3's final credits roll, but the plot thickens. In the shadows of our data, mysteries linger, hinting at untold stories.

**[bold=true, fontcolor=#01013e, fontname=Arial, fontsize=16]**
> Brace yourselves—"Season 4" is on the horizon, promising twists, turns, and revelations.

**[bold=true, fontcolor=#01013e, fontname=Arial, fontsize=16]**
> The saga continues soon, exclusively on our Hubble universe.

**[bold=true, fontcolor=#01013e, fontname=Arial, fontsize=16]**
> Are you ready for the next binge-worthy installment?

**[bold=true, fontalignment=1, fontcolor=#2ee2a0, fontsize=18]**
> "The Hubble Chronicles To Be Continued"

---
## 9. Stories

*No stories found.*

---
## 10. Actions & Interactivity

### Highlight N house to 1k Network
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=Top 1k Number of Houses, type=sheet
- **Command Parameters:**
  - `exclude`: S3 06  Titles list,02 S3 Citizens (2),03 S3 Houses ,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Binge top N & N citizens,04 Kayo top N & N Rank,0...
  - `field-captions`: COLLECT(Nodes Point),Highlight,Loyal House,Size
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos

### Highlight Network to House
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=Top 1K Network  Graph, type=sheet
- **Command Parameters:**
  - `exclude`: S3 06  Titles list,02 S3 Citizens (2),Top 1K Network  Graph,03 S3 Houses ,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Binge top N & N citizens,04...
  - `field-captions`: COLLECT(Nodes Point),Highlight,Loyal House
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos

### Highlight1 Network to  Network
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=Top 1K Network  Graph, type=sheet
- **Command Parameters:**
  - `exclude`: S3 06  Titles list,02 S3 Citizens (2),03 S3 Houses ,Top 1k Number of Houses,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Binge top N & N citizens,...
  - `field-captions`: Highlight
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos

### S3 Highlight From Asset Class
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=S3 05 Vierwhip by class, type=sheet
- **Command Parameters:**
  - `exclude`: 02 S3 Citizens (2),Top 1K Network  Graph,03 S3 Houses ,Top 1k Number of Houses,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Binge top N & N citize...
  - `special-fields`: all
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos

### S3 Title
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=S3 06  Titles list, type=sheet
- **Command Parameters:**
  - `exclude`: S3 06  Titles list,02 S3 Citizens (2),Top 1K Network  Graph,03 S3 Houses ,Top 1k Number of Houses,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Bin...
  - `special-fields`: all
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos

### S3 Highlight from Calendar 
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:brush`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=S3 07 Watch history Year Calendar, type=sheet
- **Command Parameters:**
  - `exclude`: 02 S3 Citizens (2),Top 1K Network  Graph,03 S3 Houses ,Top 1k Number of Houses,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Binge top N & N citize...
  - `special-fields`: all
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos

### Filter 07  Calendar to 06 Titles
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:tsl-filter`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=S3 07 Watch history Year Calendar, type=sheet
- **Command Parameters:**
  - `exclude`: 02 S3 Citizens (2),Top 1K Network  Graph,03 S3 Houses ,Top 1k Number of Houses,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Binge top N & N citize...
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos
- **Field Links:**
  - **Filter 07  Calendar to 06 Titles**
  - Expression: `tsl:Hubbl%20Universe%20Unveiled%20Season%203%20House%20Of%20Hubblos?%5Bsqlproxy.1v07an4178dn7a1019nmg06mkdxc%5D.%5Basset_stream_id%5D~s0=<[sqlproxy.1v...`

### Filter From Class to Titles
- **Activation:** on-select (auto-clear=true)
- **Command:** `tsc:tsl-filter`
- **Source:** dashboard=Hubbl Universe Unveiled Season 3 House Of Hubblos, worksheet=S3 05 Vierwhip by class, type=sheet
- **Command Parameters:**
  - `exclude`: 02 S3 Citizens (2),Top 1K Network  Graph,03 S3 Houses ,Top 1k Number of Houses,04 Flash top N & N Rank,S3 00 Citizen Profile,04 Binge top N & N citize...
  - `special-fields`: all
  - `target`: Hubbl Universe Unveiled Season 3 House Of Hubblos

---
## 11. Images & Assets

| # | Image Path | Position (x,y) | Size (w x h) |
|---|-----------|---------------|--------------|
| 1 | `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 1121 |
| 2 | `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 1121 |
| 3 | `Image/Hubbl_Diamond_Deep_Mint_USE_ON_WHITE.png` | (7143, 1121) | 14285 x 672 |
| 4 | `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 4752) | 3571 x 1121 |
| 5 | `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 4752) | 3571 x 1121 |
| 6 | `Image/Night watch.png` | (11784, 5873) | 2286 x 381 |
| 7 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 17079) | 3571 x 1121 |
| 8 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 17079) | 3571 x 1121 |
| 9 | `Image/jonsnow.png` | (49356, 20363) | 3571 x 560 |
| 10 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 30526) | 3571 x 1121 |
| 11 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 30526) | 3571 x 1121 |
| 12 | `Image/single house.png` | (12570, 39031) | 25571 x 37 |
| 13 | `Image/two house.png` | (38783, 39031) | 25142 x 37 |
| 14 | `Image/icon_stack5.svg` | (10785, 39893) | 3571 x 560 |
| 15 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 45094) | 3571 x 1121 |
| 16 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 45094) | 3571 x 1121 |
| 17 | `Image/jonsnow.png` | (68357, 50182) | 3571 x 672 |
| 18 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 71988) | 3571 x 1121 |
| 19 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 71988) | 3571 x 1121 |
| 20 | `Image/3eyed.png` | (9070, 74263) | 25000 x 2667 |
| 21 | `Image/bran_40.png` | (67619, 77546) | 3571 x 560 |
| 22 | `Image/S03E4_-_Bran_%26_Jojen 1.png` | (10784, 87687) | 5714 x 874 |
| 23 | `Image/Three-Eyed_Raven_Down.png` | (72208, 87911) | 4285 x 650 |
| 24 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 87676) | 3571 x 1121 |
| 25 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 87676) | 3571 x 1121 |
| 26 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 93278) | 3571 x 1121 |
| 27 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 93278) | 3571 x 1121 |


---
## 12. Extracted Files

| File | Size | Type |
|------|------|------|
| `02 Hubbl Universe_ Season 03 The Houses of Hubblos 6.9 PRODUCTION (DEV).twb` | 5.5 MB | .twb |
| `Data\Top_1k_Network_819_datasource\links.csv` | 1.6 MB | .csv |
| `Data\Top_1k_Network_819_datasource\nodes.csv` | 128.1 KB | .csv |
| `Image\02 plot.png` | 2.2 KB | .png |
| `Image\3eyed.png` | 320.0 KB | .png |
| `Image\Down.png` | 279.0 B | .png |
| `Image\Hide Map.png` | 2.0 KB | .png |
| `Image\Hide The Noble.png` | 1.8 KB | .png |
| `Image\Hide The Titles.png` | 1.4 KB | .png |
| `Image\Hide citizens.png` | 2.3 KB | .png |
| `Image\Hubbl ICON LEFT BP NEW SMALL.png` | 1.5 KB | .png |
| `Image\Hubbl ICON LEFT BW NEW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl ICON LEFT TP NEW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl ICON LEFT TW NEW SMALL.png` | 1.5 KB | .png |
| `Image\Hubbl_Diamond_Deep_Mint_USE_ON_WHITE.png` | 9.8 KB | .png |
| `Image\Hubbl_Diamond_Mint_RBW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_Mint_RTP SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_RBP SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_RTW SMALL.png` | 1.4 KB | .png |
| `Image\Night watch.png` | 742.0 B | .png |
| `Image\S012.png` | 3.4 KB | .png |
| `Image\S02W.png` | 3.5 KB | .png |
| `Image\S03.png` | 3.5 KB | .png |
| `Image\S03E4_-_Bran_%26_Jojen 1.png` | 22.4 KB | .png |
| `Image\Show Map.png` | 1.9 KB | .png |
| `Image\Show Noble.png` | 1.8 KB | .png |
| `Image\Show Titles.png` | 1.5 KB | .png |
| `Image\Show citizens.png` | 2.3 KB | .png |
| `Image\Three-Eyed_Raven_Down.png` | 15.5 KB | .png |
| `Image\Up.png` | 225.0 B | .png |
| `Image\bran_40.png` | 4.0 KB | .png |
| `Image\icon_stack5.svg` | 1.4 KB | .svg |
| `Image\jonsnow.png` | 5.0 KB | .png |
| `Image\single house.png` | 45.1 KB | .png |
| `Image\two house.png` | 48.9 KB | .png |


---
## 13. Folder Context (Other Project Files)

| File | Size | Type |
|------|------|------|
| `01 Hubbl Universe Unveiled Season 03 (DEV) THE NIGHT'S WATCH 03.twbx` | 223.7 KB | .twbx |
| `01 Hubbl Universe Unveiled Season 03 (DEV) WHAT TO WATCH.twbx` | 506.7 KB | .twbx |
| `Hubbl Universe Unveiled From The Plot to S03.twbx` | 3.3 MB | .twbx |


---
## 14. CSV/Data File Analysis

*No CSV/Excel files found in project folder.*

---
## 15. Recreation Checklist

To recreate this project from scratch:

1. **Set up data connections:** `textscan` -> `nodes.csv`
2. **Create 55 parameters** (see Section 4)
3. **Import 2 custom color palettes** (see Section 3)
4. **Create 368 calculated fields** (see Section 5)
5. **Build 47 worksheets** (see Section 6)
6. **Import 27 images/assets** (see Section 11)
7. **Assemble 1 dashboard(s)** following layout (see Section 7)
8. **Configure 8 actions** (see Section 10)
9. **Add dashboard text content** (see Section 8)
10. **Test parameter interactivity and zone visibility**


---
*Generated by Tableau Analyzer on 2026-03-31 16:13*
*Source: `02 Hubbl Universe_ Season 03 The Houses of Hubblos 6.9 PRODUCTION (DEV).twbx`*