# Tableau Deep Analysis: Hubbl Universe The Plot (DEV).twbx
## Complete Project Blueprint for AI Recreation

**Source File:** `C:\Users\batdorjb\Downloads\Hubbl_Universe_Complete\00_The_Plot\Original_Tableau_Files\Hubbl Universe The Plot (DEV).twbx`
**Tableau Version:** 2023.3.1 (20233.23.1227.1336)
**Platform:** win
**Server:** `https://prod.mytableau.foxtel.com.au`
**Site:** Hubbl
**Path:** /t/Hubbl/workbooks/TheBaseDEVv2_17096030412130
**Analysis Date:** 2026-03-31 16:08
**Worksheets:** 15 | **Dashboards:** 1 | **Calculated Fields:** 69 | **Parameters:** 16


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
| Datasources | 16 |
| Parameters | 16 |
| Calculated Fields | 69 |
| Worksheets | 15 |
| Dashboards | 1 |
| Stories | 0 |
| Actions | 0 |
| Images | 15 |


---
## 2. Data Sources & SQL

### 2.1 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:** true | **Has Connection:** 

#### Connections
- **Type:** redshift
  - Server: `kayo-datalake-prod.cmnjllvlurbx.ap-southeast-2.redshift.amazonaws.com`
  - Port: 5439
  - Database: `datalake`
  - Schema: `prst`
  - Username: `kayo_data_viewer`
  - SSL: require

#### Custom SQL Queries
**Custom SQL Query:**
```sql
SELECT  
    p."martian_id",
    p."account-summary-experian_gender", 
    p."account-summary-experian_property_type", 
    p."account-summary-experian_head_of_household_age", 
    p."account-summary-experian_state", 
    p."account-summary-experian_household_income", 
    p."account-summary-experian_household_composition", 
    p."account-summary-experian_mosaic_group", 
    p."account-summary-experian_mosaic_group_name",
    p."account-summary-experian_mosaic_type",
    p."account-summary-experian_mosaic_type_name",
    p."consumption-activity_by_play_duration-favourite_device_model",
    p."consumption-activity_by_play_count-favourite_device",
    p."account-summary-experian_segment_occupation_admin_worker_likely_flag", 
    p."account-summary-experian_segment_occupation_community_worker_likely_flag", 
    p."account-summary-experian_segment_occupation_labourer_likely_flag", 
    p."account-summary-experian_segment_occupation_machinery_operator_likely_flag", 
    p."account-summary-experian_segment_occupation_managers_likely_flag", 
    p."account-summary-experian_segment_occupation_professionals_likely_flag", 
    p."account-summary-experian_segment_occupation_tech_and_trade_likely_flag", 
    p."account-summary-experian_segment_financial_services_home_loans_first_home_buyers_likely_flag", 
    de."device_id",
    de."device_type", 
    de."device_type" AS "hubbl_Device_type", 
    de."device_mac_address",
    de."device_model",
    de."device_postal_code",
    de."sitting_start_tstp",
    de."stitting_end_tstp",  
    de."sitting_start_date",
    de."brand",
    de."sitting_duration",
    de."data_source"
FROM 
    prst."prst_audience_event_pivot" p
LEFT JOIN 
    "data"."fct_app_usage_summary" de ON p."martian_id" = de."martian_id"
WHERE de."sitting_start_date" >>= '2024-03-04'
```

#### Tables
- `[Extract].[Extract]` (name: Extract)

#### Columns (from metadata)
| Remote Name | Local Name | Type |
|-------------|------------|------|
| martian_id | [martian_id] | string |
| account-summary-experian_gender | [account-summary-experian_gender] | string |
| account-summary-experian_property_type | [account-summary-experian_property_type] | string |
| account-summary-experian_head_of_household_age | [account-summary-experian_head_of_household_age] | string |
| account-summary-experian_state | [account-summary-experian_state] | string |
| account-summary-experian_household_income | [account-summary-experian_household_income] | string |
| account-summary-experian_household_composition | [account-summary-experian_household_composition] | string |
| account-summary-experian_mosaic_group | [account-summary-experian_mosaic_group] | string |
| account-summary-experian_mosaic_group_name | [account-summary-experian_mosaic_group_name] | string |
| account-summary-experian_mosaic_type | [account-summary-experian_mosaic_type] | string |
| account-summary-experian_mosaic_type_name | [account-summary-experian_mosaic_type_name] | string |
| consumption-activity_by_play_duration-favourite_device_model | [consumption-activity_by_play_duration-favourite_device_model] | string |
| consumption-activity_by_play_count-favourite_device | [consumption-activity_by_play_count-favourite_device] | string |
| account-summary-experian_segment_occupation_admin_worker_likely_flag | [account-summary-experian_segment_occupation_admin_worker_likely_flag] | integer |
| account-summary-experian_segment_occupation_community_worker_likely_flag | [account-summary-experian_segment_occupation_community_worker_likely_flag] | integer |
| account-summary-experian_segment_occupation_labourer_likely_flag | [account-summary-experian_segment_occupation_labourer_likely_flag] | integer |
| account-summary-experian_segment_occupation_machinery_operator_likely_flag | [account-summary-experian_segment_occupation_machinery_operator_likely_flag] | integer |
| account-summary-experian_segment_occupation_managers_likely_flag | [account-summary-experian_segment_occupation_managers_likely_flag] | integer |
| account-summary-experian_segment_occupation_professionals_likely_flag | [account-summary-experian_segment_occupation_professionals_likely_flag] | integer |
| account-summary-experian_segment_occupation_tech_and_trade_likely_flag | [account-summary-experian_segment_occupation_tech_and_trade_likely_flag] | integer |
| account-summary-experian_segment_financial_services_home_loans_first_home_buyers_likely_flag | [account-summary-experian_segment_financial_services_home_loans_first_home_buyers_likely_flag] | integer |
| device_id | [device_id] | string |
| device_type | [device_type] | string |
| hubbl_device_type | [hubbl_device_type] | string |
| device_mac_address | [device_mac_address] | string |
| device_model | [device_model] | string |
| device_postal_code | [device_postal_code] | string |
| sitting_start_tstp | [sitting_start_tstp] | datetime |
| stitting_end_tstp | [stitting_end_tstp] | datetime |
| sitting_start_date | [sitting_start_date] | date |
| brand | [brand] | string |
| sitting_duration | [sitting_duration] | integer |
| data_source | [data_source] | string |
| martian_id | [martian_id] | string |
| account-summary-experian_gender | [account-summary-experian_gender] | string |
| account-summary-experian_property_type | [account-summary-experian_property_type] | string |
| account-summary-experian_head_of_household_age | [account-summary-experian_head_of_household_age] | string |
| account-summary-experian_state | [account-summary-experian_state] | string |
| account-summary-experian_household_income | [account-summary-experian_household_income] | string |
| account-summary-experian_household_composition | [account-summary-experian_household_composition] | string |
| account-summary-experian_mosaic_group | [account-summary-experian_mosaic_group] | string |
| account-summary-experian_mosaic_group_name | [account-summary-experian_mosaic_group_name] | string |
| account-summary-experian_mosaic_type | [account-summary-experian_mosaic_type] | string |
| account-summary-experian_mosaic_type_name | [account-summary-experian_mosaic_type_name] | string |
| consumption-activity_by_play_duration-favourite_device_model | [consumption-activity_by_play_duration-favourite_device_model] | string |
| consumption-activity_by_play_count-favourite_device | [consumption-activity_by_play_count-favourite_device] | string |
| account-summary-experian_segment_occupation_admin_worker_likely_flag | [account-summary-experian_segment_occupation_admin_worker_likely_flag] | integer |
| account-summary-experian_segment_occupation_community_worker_likely_flag | [account-summary-experian_segment_occupation_community_worker_likely_flag] | integer |
| account-summary-experian_segment_occupation_labourer_likely_flag | [account-summary-experian_segment_occupation_labourer_likely_flag] | integer |
| account-summary-experian_segment_occupation_machinery_operator_likely_flag | [account-summary-experian_segment_occupation_machinery_operator_likely_flag] | integer |
| account-summary-experian_segment_occupation_managers_likely_flag | [account-summary-experian_segment_occupation_managers_likely_flag] | integer |
| account-summary-experian_segment_occupation_professionals_likely_flag | [account-summary-experian_segment_occupation_professionals_likely_flag] | integer |
| account-summary-experian_segment_occupation_tech_and_trade_likely_flag | [account-summary-experian_segment_occupation_tech_and_trade_likely_flag] | integer |
| account-summary-experian_segment_financial_services_home_loans_first_home_buyers_likely_flag | [account-summary-experian_segment_financial_services_home_loans_first_home_buyers_likely_flag] | integer |
| device_id | [device_id] | string |
| device_type | [device_type] | string |
| hubbl_device_type | [hubbl_device_type] | string |
| device_mac_address | [device_mac_address] | string |
| device_model | [device_model] | string |
| device_postal_code | [device_postal_code] | string |
| sitting_start_tstp | [sitting_start_tstp] | datetime |
| stitting_end_tstp | [stitting_end_tstp] | datetime |
| sitting_start_date | [sitting_start_date] | date |
| brand | [brand] | string |
| sitting_duration | [sitting_duration] | integer |
| data_source | [data_source] | string |

#### Groups / Sets
- **Action (Age (group))** [[Action (Age (group))]]: [function=crossjoin], [function=level-members]
- **Action (Age)** [[Action (Age)]]: [function=crossjoin], [function=level-members]
- **Action (Business Engagement)** [[Action (Business Engagement)]]: [function=crossjoin], [function=level-members]
- **Action (Device Model)** [[Action (Device Model)]]: [function=crossjoin], [function=level-members]
- **Action (Device)** [[Action (Device)]]: [function=crossjoin], [function=level-members]
- **Action (Experian Household Income)** [[Action (Experian Household Income)]]: [function=crossjoin], [function=level-members]
- **Action (Experian Mosaic Group Name)** [[Action (Experian Mosaic Group Name)]]: [function=crossjoin], [function=level-members]
- **Action (Experian Mosaic Type Name)** [[Action (Experian Mosaic Type Name)]]: [function=crossjoin], [function=level-members]
- **Action (Experian State)** [[Action (Experian State)]]: [function=crossjoin], [function=level-members]
- **Action (Experian State,Status)** [[Action (Experian State,Status)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Family Status)** [[Action (Family Status)]]: [function=crossjoin], [function=level-members]
- **Action (Favourite (duration) Filter)** [[Action (Favourite (duration) Filter)]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Afl Team (By Play Duration))** [[Action (Favourite Afl Team (By Play Duration))]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Big Bash League Team (By Play Duration))** [[Action (Favourite Big Bash League Team (By Play Duration))]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Day (By Play Count),Favourite Hour (By Play Count))** [[Action (Favourite Day (By Play Count),Favourite Hour (By Play Count))]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Favourite Device (By Play Count) (group) 1)** [[Action (Favourite Device (By Play Count) (group) 1)]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Device (By Play Count) (group))** [[Action (Favourite Device (By Play Count) (group))]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Device (By Play Count))** [[Action (Favourite Device (By Play Count))]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Nrl Team (By Play Duration))** [[Action (Favourite Nrl Team (By Play Duration))]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Nrl Team (By Play Duration),Status)** [[Action (Favourite Nrl Team (By Play Duration),Status)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Favourite Sport (By Play Count))** [[Action (Favourite Sport (By Play Count))]]: [function=crossjoin], [function=level-members]
- **Action (Favourite Sport (By Play Duration))** [[Action (Favourite Sport (By Play Duration))]]: [function=crossjoin], [function=level-members]
- **Action (Gender)** [[Action (Gender)]]: [function=crossjoin], [function=level-members]
- **Action (Income)** [[Action (Income)]]: [function=crossjoin], [function=level-members]
- **Action (Monthly Mortgage Repayment)** [[Action (Monthly Mortgage Repayment)]]: [function=crossjoin], [function=level-members]
- **Action (Mosaic Type Description,Experian Mosaic Type Name)** [[Action (Mosaic Type Description,Experian Mosaic Type Name)]]: [function=crossjoin], [function=level-members], [function=level-members]
- **Action (Occupation)** [[Action (Occupation)]]: [function=crossjoin], [function=level-members]
- **Action (Other Automotive)** [[Action (Other Automotive)]]: [function=crossjoin], [function=level-members]
- **Action (Pie Filter)** [[Action (Pie Filter)]]: [function=crossjoin], [function=level-members]
- **Action (Property Type)** [[Action (Property Type)]]: [function=crossjoin], [function=level-members]
- **Action (STREAMING DEVICE)** [[Action (STREAMING DEVICE)]]: [function=crossjoin], [function=level-members]
- **Action (SUV Type)** [[Action (SUV Type)]]: [function=crossjoin], [function=level-members]
- **Action (Sold In Channel)** [[Action (Sold In Channel)]]: [function=crossjoin], [function=level-members]
- **Action (State)** [[Action (State)]]: [function=crossjoin], [function=level-members]
- **Action (Status)** [[Action (Status)]]: [function=crossjoin], [function=level-members]
- **Action (Subscription  Summary  Status)** [[Action (Subscription  Summary  Status)]]: [function=crossjoin], [function=level-members]
- **Action (Subscription Status)** [[Action (Subscription Status)]]: [function=crossjoin], [function=level-members]
- **Action (Tech Savvy, Aspiring, Curious and Optimistic - Text)** [[Action (Tech Savvy, Aspiring, Curious and Optimistic - Text)]]: [function=crossjoin], [function=level-members]
- **Action (Travel Intenders- Text)** [[Action (Travel Intenders- Text)]]: [function=crossjoin], [function=level-members]
- **Action (Travel Intenders?)** [[Action (Travel Intenders?)]]: [function=crossjoin], [function=level-members]
- **Action (Weekly Rent)** [[Action (Weekly Rent)]]: [function=crossjoin], [function=level-members]
- **Action (Work Commute)** [[Action (Work Commute)]]: [function=crossjoin], [function=level-members]
- **Action (device_type)** [[Action (device_type)]]: [function=crossjoin], [function=level-members]


### 2.2 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.3 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.4 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.5 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.6 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.7 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.8 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.9 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.10 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.11 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.12 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.13 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.14 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.15 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
- **Inline:**  | **Has Connection:** 


### 2.16 Device and Audience
- **Internal Name:** `federated.0jtjup8113hula1cs5pzd0c22jbj`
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

### Hubbl White to Green
- **Type:** ordered-sequential | **Custom:** true
- **Colors (20):**
```
  #ffffff, #f7fffb, #effff7, #e7fff2, #dfffee, #d7ffea, #cefee6, #c5fee2
  #bdfedd, #b3fed9, #aafdd5, #a0fdd1, #96fccd, #8cfcc9, #80fbc5, #74fbc0
  #67fabc, #57f9b8, #44f9b4, #2af8b0
```

---
## 4. Parameters

| # | Caption | Name | Type | Default | Domain | Values/Range |
|---|---------|------|------|---------|--------|--------------|
| 1 | **Brand** | `[Brand Parameter]` | string | "All" | list | "All"; "binge" = Binge; "flash" = Flash; "kayo" = Kayo |
| 2 | **Content Type** | `[Content Type Parameter]` | string | "All" | list | "All"; "movie" = Movie; "trailer" = Trailer; "tv_eps" = TV_eps |
| 3 | **Granularity 2** | `[Parameter 1 1 1]` | string | "Daily" | list | "Daily"; "Weekly"; "Monthly" |
| 4 | **Granularity 7** | `[Parameter 1 1 6]` | string | "Weekly" | list | "Daily"; "Weekly"; "Monthly" |
| 5 | **Granularity 8** | `[Parameter 1 1 7]` | string | "Weekly" | list | "Daily"; "Weekly"; "Monthly" |
| 6 | **Compare To?** | `[Parameter 1 1]` | string | "1" (Yesterday) | list | "1" = Yesterday; "2" = Same Day Last Week |
| 7 | **Start Date Hubbl** | `[Parameter 10]` | date | #2024-03-04# | any | any |
| 8 | **End Date Hubbl** | `[Parameter 11 1]` | date | #2024-04-16# | any | any |
| 9 | **Segment** | `[Parameter 1]` | string | "11" (Investment Intenders) | list | any |
| 10 | **Granularity** | `[Parameter 2 1]` | string | "Hour" | list | "5 Minute"; "15 Minute"; "30 Minute"; "Hour" |
| 11 | **@Columns** | `[Parameter 2]` | integer | 10 | any | any |
| 12 | **Device Type Parameter** | `[Parameter 3 1]` | string | "All" | list | "All"; "IpStb" = Puck; "IpTv" = TV |
| 13 | **Brand Highligher** | `[Parameter 4]` | string | "flash" | list | "binge"; "flash"; "kayo" |
| 14 | **Top N** | `[Parameter 5]` | integer | 5 | range | min=5, max=10, step=1 |
| 15 | **p.GENDER OR AGE** | `[Parameter 6]` | string | "W GENDER" (Gender) | list | "W GENDER" = Gender; "W AGE" = Age |
| 16 | **p.WAFFLE SWAP** | `[Parameter 7]` | string | "WC G&A" (Gender) | list | "WC G&A" = Gender; "WC FAMILY" = Family Status; "WC INCOME" = Income; "WC TRADE"... |

### Parameter Details

**Brand** (`[Brand Parameter]`)
  - `"All"`
  - `"binge"` -> **Binge**
  - `"flash"` -> **Flash**
  - `"kayo"` -> **Kayo**

**Content Type** (`[Content Type Parameter]`)
  - `"All"`
  - `"movie"` -> **Movie**
  - `"trailer"` -> **Trailer**
  - `"tv_eps"` -> **TV_eps**

**Granularity 2** (`[Parameter 1 1 1]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**Granularity 7** (`[Parameter 1 1 6]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**Granularity 8** (`[Parameter 1 1 7]`)
  - `"Daily"`
  - `"Weekly"`
  - `"Monthly"`

**Compare To?** (`[Parameter 1 1]`)
  - `"1"` -> **Yesterday**
  - `"2"` -> **Same Day Last Week**

**Granularity** (`[Parameter 2 1]`)
  - `"5 Minute"`
  - `"15 Minute"`
  - `"30 Minute"`
  - `"Hour"`

**Device Type Parameter** (`[Parameter 3 1]`)
  - `"All"`
  - `"IpStb"` -> **Puck**
  - `"IpTv"` -> **TV**

**Brand Highligher** (`[Parameter 4]`)
  - `"binge"`
  - `"flash"`
  - `"kayo"`

**p.GENDER OR AGE** (`[Parameter 6]`)
  - `"W GENDER"` -> **Gender**
  - `"W AGE"` -> **Age**

**p.WAFFLE SWAP** (`[Parameter 7]`)
  - `"WC G&A"` -> **Gender**
  - `"WC FAMILY"` -> **Family Status**
  - `"WC INCOME"` -> **Income**
  - `"WC TRADE"` -> **Occupation**
  - `"WC STATE"` -> **State**


---
## 5. Calculated Fields (All Formulas)

**Total: 69 calculated fields**

### Datasource: Device and Audience

#### -[Customers]
- **Internal Name:** `[Calculation_238972323275661314]`
- **Type:** integer (measure)
- **Formula Length:** 34 chars
```tableau
-[Calculation_4317333578385276929]
```

#### -[X TOP]
- **Internal Name:** `[Calculation_949978114291224581]`
- **Type:** real (measure)
- **Formula Length:** 30 chars
```tableau
-[X (copy)_949978114261782532]
```

#### Age
- **Internal Name:** `[Calculation_4317333578387161091]`
- **Type:** string (dimension)
- **Formula Length:** 132 chars
```tableau
IF ISNULL([account-summary-experian_head_of_household_age]) THEN 'Unknown' ELSE [account-summary-experian_head_of_household_age] END
```

#### AGE W (copy)
- **Internal Name:** `[AGE W (copy)_814870057827233804]`
- **Type:** string (dimension)
- **Formula Length:** 7 chars
```tableau
"W AGE"
```

#### Column_R
- **Internal Name:** `[Calculation_1027665206771679236]`
- **Type:** real (measure)
- **Formula Length:** 1687 chars
```tableau
IF  [Calculation_1027665206771843077] = 1 THEN
    [Calculation_1855201577775734784]
ELSEIF [Calculation_1027665206771843077] = 2 THEN
    [Calculation_1855201577775734784] -1.5
ELSEIF [Calculation_1027665206771843077] = 3 THEN
    [Calculation_1855201577775734784] -4
ELSEIF [Calculation_1027665206771843077] = 4 THEN
    [Calculation_1855201577775734784] -7.5
ELSEIF [Calculation_1027665206771843077] = 5 THEN
    [Calculation_1855201577775734784] -12
ELSEIF [Calculation_1027665206771843077] = 6 THEN
    [Calculation_1855201577775734784] -17.5
ELSEIF [Calculation_1027665206771843077] = 7 THEN
    [Calculation_1855201577775734784] -24
ELSEIF [Calculation_1027665206771843077] = 8 THEN
    [Calculation_1855201577775734784] -31.5
ELSEIF [Calculation_1027665206771843077] = 9 THEN
    [Calculation_1855201577775734784] -40
ELSEIF [Calculation_1027665206771843077] = 10 THEN
    [Calculation_1855201577775734784] -49.5
ELSEIF [Calculation_1027665206771843077] = 11 THEN
    [Calculation_1855201577775734784] -59
ELSEIF [Calculation_1027665206771843077] = 12 THEN
    [Calculation_1855201577775734784] -67.5
ELSEIF [Calculation_1027665206771843077] = 13 THEN
    [Calculation_1855201577775734784] -75
ELSEIF [Calculation_1027665206771843077] = 14 THEN
    [Calculation_1855201577775734784] -81.5
ELSEIF [Calculation_1027665206771843077] = 15 THEN
    [Calculation_1855201577775734784] -87
ELSEIF [Calculation_1027665206771843077] = 16 THEN
    [Calculation_1855201577775734784] -91.5
ELSEIF [Calculation_1027665206771843077] = 17 THEN
    [Calculation_1855201577775734784] -95
ELSEIF [Calculation_1027665206771843077] = 18 THEN
    [Calculation_1855201577775734784] -97.5
ELSE
    1
END
```

#### Columns
- **Internal Name:** `[Calculation_1883349135908089861]`
- **Type:** integer (measure)
- **Formula Length:** 60 chars
```tableau
[Calculation_1883349135907532803]%[Parameters].[Parameter 2]
```

#### Customers
- **Internal Name:** `[Calculation_4317333578385276929]`
- **Type:** integer (measure)
- **Formula Length:** 20 chars
```tableau
COUNTD([martian_id])
```

#### Date Range Filter
- **Internal Name:** `[Calculation_1503920808533086208]`
- **Type:** boolean (dimension)
- **Formula Length:** 109 chars
```tableau
[sitting_start_date] >= [Parameters].[Parameter 10] AND [sitting_start_date] <= [Parameters].[Parameter 11 1]
```

#### DEVICE & TV SIZE CATEGORY
- **Internal Name:** `[STB (copy)_948007728190328833]`
- **Type:** string (dimension)
- **Formula Length:** 17165 chars
```tableau
IF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "aft") OR
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "kindle") OR
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "aeohy") OR  
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "fire") THEN "AMAZON FIRE TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mbox") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mibox") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mitv") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mmc-b19") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "gtking") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "shield") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "4640x") OR 
       LEFT(LOWER([consumption-activity_by_play_duration-favourite_device_model]), 4) = "edge" OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "eko 2k android tv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "jbl link bar") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mxqpro") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "rk3318") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "leap-s") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vontar") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sek-") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "h96") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "katv10") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sv10") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sv11") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vodafone tv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "x96air") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tv box australia") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tvbox") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mdz22ab") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "asr002") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "dpofirs2vkabugqr9") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "t95zplus") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "‎homatics") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "eplay-6g") OR  
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tivo") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "dv8553") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "agt419") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "skystream") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sti6110") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "neo-u") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "blaupunkt ") THEN "ANDROID STB"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "apple tv") THEN "APPLE TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "chromecast") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "googletv") THEN "CHROMECAST"
ELSEIF LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3930eu" OR
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3960r" OR
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3941r2" OR   
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4200tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4700tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4701tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4800x" THEN "TELSTRA TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "foxtel") THEN "FOXTEL NOW BOX"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "iphone") THEN "IPHONE"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ipod") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ipad") THEN "IPAD"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "galaxy tab") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tab") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-t") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "kftrpwi") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-f") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "av-10nt310") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "lenovo") THEN "ANDROID TABLET"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "galaxy") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "pixel") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "p609") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "oneplus") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "alcatel") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "asus") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "cph1") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "cph2") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "motorola") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vivo 1904") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "btv-w09") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "a52") OR        
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "a5 ") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "f5 youth") OR 	
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "redmi note") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "rmx2111") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ta-1004") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "5002x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "8094x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "blade a") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "m2101k6g") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "m12n") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mate ") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mha-l") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "optus x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "huawei") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "v2111") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "moto g") THEN "ANDROID PHONE"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ps4") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ps5") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "playstation") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "xbox") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "nintendo") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "octopus") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "steam") THEN "GAMING DEVICE"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "intel") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "laptop") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "notebook") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "chromebook") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "workstation") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "macbook") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "asus") THEN "LAPTOP&PC"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "27") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "32") THEN "22-32 TV"
ELSEIF LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "40" OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "42") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "43") THEN "40-43 TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "48") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "49") OR
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "50" OR
       LEFT(RIGHT([consumption-activity_by_play_duration-favourite_device_model], LEN([consumption-activity_by_play_duration-favourite_device_model]) - 2), 2) = "50"  THEN "48-50 TV"
ELSEIF CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "55") AND 
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) <> "65" OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "58") OR  
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "60" THEN "55-60 TV"
ELSEIF CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "65") AND  
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha75" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha85" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "75" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "85" OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "68") AND 
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha75" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha85" OR  
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "70" THEN "65-70 TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "bravia") THEN "49-85 SONY TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "75") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "77") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "82") OR    
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "83") THEN "70-83 TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "85") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "86") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "97") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "98") OR    
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "100") THEN "85-100 TV"
ELSEIF CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "2k") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "4k") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "8k") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "ai") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "android") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "smart") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "aquos") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "atv") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "bauhn") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "beyondtv") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "blade") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "bp") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "eko") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "englaon") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "hat") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "hismart") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "hitachi") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "jvc") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "kogan") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "linsar") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "nesthub") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "netcast") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "percee") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "polaroid") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "realtek") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "svision") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "swtv") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "toshiba") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "tpm") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "beyondtv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "percee tv") OR 
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "key0") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "uniontv") THEN "MULTI SIZE TV"
ELSE "OTHER DEVICES"
END
```

#### Device Model
- **Internal Name:** `[Calculation_4925530636513341444]`
- **Type:** string (dimension)
- **Formula Length:** 69 chars
```tableau
UPPER([consumption-activity_by_play_duration-favourite_device_model])
```

#### Duration hh:mm;ss
- **Internal Name:** `[Calculation_1472958560903471104]`
- **Type:** string (dimension)
- **Formula Length:** 367 chars
```tableau
// Calculate Hours
STR(INT(DATEDIFF('second', [sitting_start_tstp], [stitting_end_tstp]) / 3600)) + " hours " +

// Calculate Remaining Minutes
STR(INT((DATEDIFF('second', [sitting_start_tstp], [stitting_end_tstp]) % 3600) / 60)) + " minutes " +

// Calculate Remaining Seconds
STR(INT(DATEDIFF('second', [sitting_start_tstp], [stitting_end_tstp]) % 60)) + " seconds"
```

#### End Date Hubbl
- **Internal Name:** `[Parameter 11 1]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-04-16#
```

#### Family Status
- **Internal Name:** `[Calculation_873979820372664322]`
- **Type:** string (dimension)
- **Formula Length:** 132 chars
```tableau
IF ISNULL([account-summary-experian_household_composition]) THEN 'Unknown' ELSE [account-summary-experian_household_composition] END
```

#### Gender
- **Internal Name:** `[Calculation_4317333578388586502]`
- **Type:** string (dimension)
- **Formula Length:** 134 chars
```tableau
IF [account-summary-experian_gender] = 'm' THEN 'Male'
ELSEIF [account-summary-experian_gender] = 'f' THEN 'Female'
ELSE 'Uknown'
 END
```

#### Income
- **Internal Name:** `[Calculation_873979820232425473]`
- **Type:** string (dimension)
- **Formula Length:** 122 chars
```tableau
IF ISNULL([account-summary-experian_household_income]) THEN 'Unknown' ELSE [account-summary-experian_household_income] END
```

#### Index
- **Internal Name:** `[Calculation_1855201577775734784]`
- **Type:** integer (measure)
- **Formula Length:** 7 chars
```tableau
INDEX()
```

#### Index2
- **Internal Name:** `[Calculation_1883349135907532803]`
- **Type:** integer (measure)
- **Formula Length:** 9 chars
```tableau
INDEX()-1
```

#### Male Percentage 
- **Internal Name:** `[Calculation_814870057790824450]`
- **Type:** integer (measure)
- **Formula Length:** 74 chars
```tableau
SUM(IF UPPER([Calculation_4317333578388586502])='MALE' THEN 1 ELSE -1 END)
```

#### MAX Sitting Start date
- **Internal Name:** `[Calculation_1503920808536793089]`
- **Type:** date (dimension)
- **Formula Length:** 27 chars
```tableau
{MAX([sitting_start_date])}
```

#### Occupation
- **Internal Name:** `[Calculation_873979820219740160]`
- **Type:** string (dimension)
- **Formula Length:** 883 chars
```tableau
STR(IF 
ISNULL([account-summary-experian_segment_occupation_admin_worker_likely_flag]) 
THEN ''
ELSE 'Admin Worker, ' END) 
+
STR(IF 
ISNULL([account-summary-experian_segment_occupation_community_worker_likely_flag]) 
THEN ''
ELSE 'Community Worker, ' END) 
+
STR(IF 
ISNULL([account-summary-experian_segment_occupation_labourer_likely_flag]) 
THEN ''
ELSE 'Labourer, ' END)
+
STR(IF 
ISNULL([account-summary-experian_segment_occupation_machinery_operator_likely_flag]) 
THEN ''
ELSE 'Machinery Operator, ' END)
+
STR(IF 
ISNULL([account-summary-experian_segment_occupation_managers_likely_flag]) 
THEN ''
ELSE 'Manager, ' END)
+
STR(IF 
ISNULL([account-summary-experian_segment_occupation_professionals_likely_flag]) 
THEN ''
ELSE 'Professionals, ' END)
+
STR(IF 
ISNULL([account-summary-experian_segment_occupation_tech_and_trade_likely_flag]) 
THEN ''
ELSE 'Tech And Trade, ' END)
```

#### p.GENDER OR AGE
- **Internal Name:** `[Parameter 6]`
- **Type:** string (measure)
- **Formula Length:** 10 chars
```tableau
"W GENDER"
```

#### p.WAFFLE SWAP
- **Internal Name:** `[Parameter 7]`
- **Type:** string (measure)
- **Formula Length:** 8 chars
```tableau
"WC G&A"
```

#### Path
- **Internal Name:** `[Calculation_1883349135906222080]`
- **Type:** integer (measure)
- **Formula Length:** 73 chars
```tableau
// 100 points
IIF([account-summary-experian_property_type]="house",1,100)
```

#### Path (bin)
- **Internal Name:** `[Path (bin)]`
- **Type:** integer (dimension)
- **Formula Length:** 33 chars
```tableau
[Calculation_1883349135906222080]
```

#### Path D
- **Internal Name:** `[Calculation_1027665206793166862]`
- **Type:** integer (measure)
- **Formula Length:** 59 chars
```tableau
IIF([account-summary-experian_property_type]="house",1,101)
```

#### Path D (bin)
- **Internal Name:** `[Path D (bin)]`
- **Type:** integer (dimension)
- **Formula Length:** 33 chars
```tableau
[Calculation_1027665206793166862]
```

#### Property Type
- **Internal Name:** `[Calculation_4925530636445622273]`
- **Type:** string (dimension)
- **Formula Length:** 317 chars
```tableau
IF CONTAINS([account-summary-experian_property_type],'FLAT') THEN 'Flat'
ELSEIF CONTAINS([account-summary-experian_property_type],'HOUSE') 
OR CONTAINS([account-summary-experian_property_type],'House_Phantom') 
THEN 'House'
ELSEIF CONTAINS([account-summary-experian_property_type],'LOT') THEN 'Lot'
ELSE 'Unknown' END
```

#### Rows
- **Internal Name:** `[Calculation_1883349135907676164]`
- **Type:** integer (measure)
- **Formula Length:** 65 chars
```tableau
INT([Calculation_1883349135907532803]/[Parameters].[Parameter 2])
```

#### Rows_R
- **Internal Name:** `[Calculation_1027665206771843077]`
- **Type:** integer (measure)
- **Formula Length:** 1044 chars
```tableau
IF [Calculation_1855201577775734784] = 1 THEN
    1
ELSEIF [Calculation_1855201577775734784] <=3 THEN
    2
ELSEIF [Calculation_1855201577775734784] <=6 THEN
    3
ELSEIF [Calculation_1855201577775734784] <=10 THEN
    4
ELSEIF [Calculation_1855201577775734784] <=15 THEN
    5
ELSEIF [Calculation_1855201577775734784] <=21 THEN
    6
ELSEIF [Calculation_1855201577775734784] <=28 THEN
    7
ELSEIF [Calculation_1855201577775734784] <=36 THEN
    8
ELSEIF [Calculation_1855201577775734784] <=45 THEN
    9
ELSEIF [Calculation_1855201577775734784] <=55 THEN
    10
ELSEIF [Calculation_1855201577775734784] <=64 THEN
    11
ELSEIF [Calculation_1855201577775734784] <=72 THEN
    12
ELSEIF [Calculation_1855201577775734784] <=79 THEN
    13
ELSEIF [Calculation_1855201577775734784] <=85 THEN
    14
ELSEIF [Calculation_1855201577775734784] <=90 THEN
    15
ELSEIF [Calculation_1855201577775734784] <=94 THEN
    16
ELSEIF [Calculation_1855201577775734784] <=97 THEN
    17
ELSEIF [Calculation_1855201577775734784] <=99 THEN
    18
ELSE 
    19
END
```

#### Start Date Hubbl
- **Internal Name:** `[Parameter 10]`
- **Type:** date (measure)
- **Formula Length:** 12 chars
```tableau
#2024-03-04#
```

#### State
- **Internal Name:** `[Calculation_4317333578393395213]`
- **Type:** string (dimension)
- **Formula Length:** 100 chars
```tableau
IF ISNULL([account-summary-experian_state]) THEN 'Unknown' ELSE [account-summary-experian_state] END
```

#### STB
- **Internal Name:** `[Calculation_229402112341487616]`
- **Type:** string (dimension)
- **Formula Length:** 5122 chars
```tableau
IF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "aft") OR
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "kindle") OR
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "aeohy") OR  
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "fire") THEN "AMAZON FIRE TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mbox") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mibox") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mitv") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mmc-b19") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "gtking") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "shield") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "4640x") OR 
       LEFT(LOWER([consumption-activity_by_play_duration-favourite_device_model]), 4) = "edge" OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "eko 2k android tv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "jbl link bar") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mxqpro") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "rk3318") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "leap-s") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vontar") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sek-") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "h96") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "katv10") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sv10") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sv11") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vodafone tv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "x96air") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tv box australia") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tvbox") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mdz22ab") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "asr002") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "dpofirs2vkabugqr9") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "t95zplus") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "‎homatics") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "eplay-6g") OR  
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tivo") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "dv8553") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "agt419") OR  
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "skystream") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sti6110") OR     
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "blaupunkt ") THEN "ANDROID STB"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "apple tv") THEN "APPLE TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "chromecast") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "googletv") THEN "CHROMECAST"
ELSEIF LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3930eu" OR
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3960r" OR
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3941r2" OR   
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4200tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4700tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4701tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4800x" THEN "TELSTRA TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "foxtel") THEN "FOXTEL NOW BOX"
ELSE "NOT_STREAM_STB"
END
```

#### STB and Others (copy)
- **Internal Name:** `[STB and Others (copy)_1015843198616621057]`
- **Type:** string (dimension)
- **Formula Length:** 17165 chars
```tableau
IF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "aft") OR
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "kindle") OR
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "aeohy") OR  
   CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "fire") THEN "AMAZON FIRE TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mbox") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mibox") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mitv") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mmc-b19") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "gtking") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "shield") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "4640x") OR 
       LEFT(LOWER([consumption-activity_by_play_duration-favourite_device_model]), 4) = "edge" OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "eko 2k android tv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "jbl link bar") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mxqpro") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "rk3318") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "leap-s") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vontar") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sek-") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "h96") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "katv10") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sv10") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sv11") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vodafone tv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "x96air") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tv box australia") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tvbox") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mdz22ab") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "asr002") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "dpofirs2vkabugqr9") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "t95zplus") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "‎homatics") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "eplay-6g") OR  
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tivo") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "dv8553") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "agt419") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "skystream") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sti6110") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "neo-u") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "blaupunkt ") THEN "ANDROID STB"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "apple tv") THEN "APPLE TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "chromecast") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "googletv") THEN "CHROMECAST"
ELSEIF LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3930eu" OR
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3960r" OR
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "3941r2" OR   
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4200tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4700tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4701tl" OR 
       LOWER([consumption-activity_by_play_duration-favourite_device_model]) = "4800x" THEN "TELSTRA TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "foxtel") THEN "FOXTEL NOW BOX"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "iphone") THEN "IPHONE"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ipod") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ipad") THEN "IPAD"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "galaxy tab") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "tab") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-t") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "kftrpwi") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-f") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "av-10nt310") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "lenovo") THEN "ANDROID TABLET"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "galaxy") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "pixel") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "p609") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "oneplus") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "alcatel") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "asus") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "cph1") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "cph2") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "sm-") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "motorola") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "vivo 1904") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "btv-w09") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "a52") OR        
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "a5 ") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "f5 youth") OR 	
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "redmi note") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "rmx2111") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ta-1004") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "5002x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "8094x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "blade a") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "m2101k6g") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "m12n") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mate ") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "mha-l") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "optus x") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "huawei") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "v2111") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "moto g") THEN "ANDROID PHONE"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ps4") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "ps5") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "playstation") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "xbox") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "nintendo") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "octopus") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "steam") THEN "GAMING DEVICE"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "intel") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "laptop") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "notebook") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "chromebook") OR   
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "workstation") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "macbook") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "asus") THEN "LAPTOP&PC"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "27") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "32") THEN "22-32 TV"
ELSEIF LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "40" OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "42") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "43") THEN "40-43 TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "48") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "49") OR
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "50" OR
       LEFT(RIGHT([consumption-activity_by_play_duration-favourite_device_model], LEN([consumption-activity_by_play_duration-favourite_device_model]) - 2), 2) = "50"  THEN "48-50 TV"
ELSEIF CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "55") AND 
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) <> "65" OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "58") OR  
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "60" THEN "55-60 TV"
ELSEIF CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "65") AND  
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha75" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha85" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "75" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "85" OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "68") AND 
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha75" AND
         NOT LEFT([consumption-activity_by_play_duration-favourite_device_model], 4) = "ha85" OR  
       LEFT([consumption-activity_by_play_duration-favourite_device_model], 2) = "70" THEN "65-70 TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "bravia") THEN "49-85 SONY TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "75") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "77") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "82") OR    
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "83") THEN "70-83 TV"
ELSEIF CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "85") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "86") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "97") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "98") OR    
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "100") THEN "85-100 TV"
ELSEIF CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "2k") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "4k") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "8k") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "ai") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "android") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "smart") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "aquos") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "atv") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "bauhn") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "beyondtv") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "blade") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "bp") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "eko") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "englaon") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "hat") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "hismart") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "hitachi") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "jvc") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "kogan") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "linsar") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "nesthub") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "netcast") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "percee") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "polaroid") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "realtek") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "svision") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "swtv") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "toshiba") OR
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "tpm") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "beyondtv") OR 
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "percee tv") OR 
       CONTAINS([consumption-activity_by_play_duration-favourite_device_model], "key0") OR
       CONTAINS(LOWER([consumption-activity_by_play_duration-favourite_device_model]), "uniontv") THEN "MULTI SIZE TV"
ELSE "OTHER DEVICES"
END
```

#### STREAMING DEVICE
- **Internal Name:** `[Device Category New (copy)_1015843198618800130]`
- **Type:** string (dimension)
- **Formula Length:** 263 chars
```tableau
CASE [STB (copy)_948007728190328833]
    WHEN "CHROMECAST" THEN "CHROMECAST"
    WHEN "APPLE TV" THEN "APPLE TV"
    WHEN "TELSTRA TV" THEN "TELSTRA TV"
    WHEN "AMAZON FIRE TV" THEN "AMAZON FIRE"
    WHEN "FOXTEL NOW BOX" THEN "FOXTEL NOW"  
    ELSE NULL  
END
```

#### TC_Color_Age
- **Internal Name:** `[TC_Color_State (copy)_1027665206747574272]`
- **Type:** string (measure)
- **Formula Length:** 198 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    WINDOW_MAX(MAX([Calculation_4317333578387161091]))
ELSE
    "Grey"
END
```

#### TC_Color_Family
- **Internal Name:** `[TC_Color_Occupation Group (copy)_1108448525992079364]`
- **Type:** string (measure)
- **Formula Length:** 197 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    WINDOW_MAX(MAX([Calculation_873979820372664322]))
ELSE
    "Grey"
END
```

#### TC_Color_Gender
- **Internal Name:** `[Calculation_1883349135910973449]`
- **Type:** string (measure)
- **Formula Length:** 198 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    WINDOW_MAX(MAX([Calculation_4317333578388586502]))
ELSE
    "Grey"
END
```

#### TC_Color_Income
- **Internal Name:** `[TC_Color_State (copy)_1027665206749757441]`
- **Type:** string (measure)
- **Formula Length:** 197 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    WINDOW_MAX(MAX([Calculation_873979820232425473]))
ELSE
    "Grey"
END
```

#### TC_Color_Occupation
- **Internal Name:** `[TC_Color_Income (copy)_1027665206755209218]`
- **Type:** string (measure)
- **Formula Length:** 197 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    WINDOW_MAX(MAX([Calculation_873979820219740160]))
ELSE
    "Grey"
END
```

#### TC_Color_Occupation Group
- **Internal Name:** `[TC_Color_Occupation (copy)_1027665206759018499]`
- **Type:** string (measure)
- **Formula Length:** 185 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    WINDOW_MAX(MAX([Occupation (group)]))
ELSE
    "Grey"
END
```

#### TC_Color_Percentage
- **Internal Name:** `[TC_Color_Age (copy)_1027665206775443462]`
- **Type:** string (measure)
- **Formula Length:** 155 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    "Color"
ELSE
    "Grey"
END
```

#### TC_Color_State
- **Internal Name:** `[TC_Color_Gender (copy)_1883349135915192330]`
- **Type:** string (measure)
- **Formula Length:** 198 chars
```tableau
IF [Calculation_1883349135907532803]/WINDOW_MAX([Calculation_1883349135907532803]) < [Calculation_1883349135910531080] THEN
    WINDOW_MAX(MAX([Calculation_4317333578393395213]))
ELSE
    "Grey"
END
```

#### TC_Customer
- **Internal Name:** `[Calculation_1883349135909826566]`
- **Type:** integer (measure)
- **Formula Length:** 45 chars
```tableau
WINDOW_SUM([Calculation_4317333578385276929])
```

#### TC_Customer_Percentage
- **Internal Name:** `[Calculation_1883349135910531080]`
- **Type:** real (measure)
- **Formula Length:** 74 chars
```tableau
[Calculation_1883349135909826566]/[TC_Customer (copy)_1883349135910285319]
```

#### TC_MAX_RANK
- **Internal Name:** `[Calculation_1027665206794514451]`
- **Type:** integer (measure)
- **Formula Length:** 45 chars
```tableau
WINDOW_MAX([Calculation_1027665206794354706])
```

#### TC_RANK2
- **Internal Name:** `[Calculation_1027665206794354706]`
- **Type:** integer (measure)
- **Formula Length:** 7 chars
```tableau
INDEX()
```

#### TC_Total_Customer
- **Internal Name:** `[TC_Customer (copy)_1883349135910285319]`
- **Type:** integer (measure)
- **Formula Length:** 45 chars
```tableau
WINDOW_SUM([Calculation_4317333578385276929])
```

#### Total Streaming Hours
- **Internal Name:** `[Calculation_1472958560904933377]`
- **Type:** real (measure)
- **Formula Length:** 70 chars
```tableau
DATEDIFF('second', [sitting_start_tstp], [stitting_end_tstp]) / 3600.0
```

#### TV SIZES
- **Internal Name:** `[Calculation_1015843198622568451]`
- **Type:** string (dimension)
- **Formula Length:** 398 chars
```tableau
CASE [STB (copy)_948007728190328833]
    WHEN "22-32 TV" THEN "32-22 TV"
    WHEN "40-43 TV" THEN "43-40 TV"
    WHEN "48-50 TV" THEN "50-48 TV"
    WHEN "55-60 TV" THEN "60-55 TV"
    WHEN "65-70 TV" THEN "70-65 TV"
    WHEN "70-83 TV" THEN "83-70 TV"
    WHEN "85-100 TV" THEN "100-85 TV"
    WHEN "49-85 SONY TV" THEN "SONY TV"  
    WHEN "MULTI SIZE TV" THEN "MULTI SIZE TV"
    ELSE NULL  
END
```

#### W AGE
- **Internal Name:** `[Calculation_814870057827078155]`
- **Type:** string (dimension)
- **Formula Length:** 7 chars
```tableau
"W AGE"
```

#### W AGE VISIBILITY
- **Internal Name:** `[Calculation_814870057827581966]`
- **Type:** boolean (dimension)
- **Formula Length:** 35 chars
```tableau
[Parameters].[Parameter 6]= "W AGE"
```

#### W GENDER
- **Internal Name:** `[W AGE (copy)_814870057827405837]`
- **Type:** string (dimension)
- **Formula Length:** 10 chars
```tableau
"W GENDER"
```

#### W GENDER VISIBILITY
- **Internal Name:** `[Calculation_814870057827778575]`
- **Type:** boolean (dimension)
- **Formula Length:** 38 chars
```tableau
[Parameters].[Parameter 6]= "W GENDER"
```

#### WC FAMILY
- **Internal Name:** `[W AGE (copy)_814870057839378456]`
- **Type:** string (dimension)
- **Formula Length:** 11 chars
```tableau
"WC FAMILY"
```

#### WC FAMILY VISIBILITY
- **Internal Name:** `[W FAMILY (copy)_814870057839583257]`
- **Type:** boolean (dimension)
- **Formula Length:** 66 chars
```tableau
//WAFFLE CONTAINER FAMILY
[Parameters].[Parameter 7] = "WC FAMILY"
```

#### WC G&A
- **Internal Name:** `[W AGE (copy)_814870057836109840]`
- **Type:** string (dimension)
- **Formula Length:** 41 chars
```tableau
//WAFFLE CONTAINER GENDER & AGE 
"WC G&A"
```

#### WC G&A VISIBILITY
- **Internal Name:** `[WC G&A (copy)_814870057837785108]`
- **Type:** boolean (dimension)
- **Formula Length:** 70 chars
```tableau
//WAFFLE CONTAINER GENDER & AGE 
[Parameters].[Parameter 7] = "WC G&A"
```

#### WC INCOME
- **Internal Name:** `[WC INCOME VISIBILITY (copy)_814870057838080022]`
- **Type:** string (dimension)
- **Formula Length:** 37 chars
```tableau
//WAFFLE CONTAINER INCOME
"WC INCOME"
```

#### WC INCOME VISIBILITY
- **Internal Name:** `[W STATE C (copy)_814870057837219858]`
- **Type:** boolean (dimension)
- **Formula Length:** 66 chars
```tableau
//WAFFLE CONTAINER INCOME
[Parameters].[Parameter 7] = "WC INCOME"
```

#### WC STATE
- **Internal Name:** `[W G&A C (copy)_814870057836589073]`
- **Type:** string (dimension)
- **Formula Length:** 36 chars
```tableau
//WAFFLE CONTAINER STATE 
"WC STATE"
```

#### WC STATE VISIBILITY
- **Internal Name:** `[WC STATE (copy)_814870057838030869]`
- **Type:** boolean (dimension)
- **Formula Length:** 63 chars
```tableau
//WAFFLE CONTAINER STATE 
[Parameters].[Parameter 7]="WC STATE"
```

#### WC TRADE
- **Internal Name:** `[WC G&A (copy)_814870057837522963]`
- **Type:** string (dimension)
- **Formula Length:** 40 chars
```tableau
//WAFFLE CONTAINER OCCUPATION
"WC TRADE"
```

#### WC TRADE VISIBILITY
- **Internal Name:** `[WC TRADE (copy)_814870057838313495]`
- **Type:** boolean (dimension)
- **Formula Length:** 69 chars
```tableau
//WAFFLE CONTAINER OCCUPATION
[Parameters].[Parameter 7] = "WC TRADE"
```

#### X
- **Internal Name:** `[Calculation_1027665206793588751]`
- **Type:** real (measure)
- **Formula Length:** 20 chars
```tableau
((INDEX()-1)*0.12)-6
```

#### X BOTTOM
- **Internal Name:** `[X TOP (copy)_1015843198643773445]`
- **Type:** real (measure)
- **Formula Length:** 20 chars
```tableau
((INDEX()-1)*0.12)-6
```

#### X TOP
- **Internal Name:** `[X (copy)_949978114261782532]`
- **Type:** real (measure)
- **Formula Length:** 20 chars
```tableau
((INDEX()-1)*0.12)-6
```

#### Y
- **Internal Name:** `[Calculation_1027665206793682961]`
- **Type:** real (measure)
- **Formula Length:** 183 chars
```tableau
//[TC_SIGMOID]*([TC_RANK]-(WINDOW_MAX([TC_RANK])+1)/2)/100

1/(1+EXP(-[Calculation_1027665206793588751])) * ([Calculation_1027665206794354706]-([Calculation_1027665206794514451]+2)/2)
```

#### Y BOTTOM
- **Internal Name:** `[Y TOP (copy)_1015843198643666948]`
- **Type:** real (measure)
- **Formula Length:** 184 chars
```tableau
//[TC_SIGMOID]*([TC_RANK]-(WINDOW_MAX([TC_RANK])+1)/2)/100

1/(1+EXP(-[X TOP (copy)_1015843198643773445])) * ([Calculation_1027665206794354706]-([Calculation_1027665206794514451]+5)/2)
```

#### Y TOP
- **Internal Name:** `[Y (copy)_949978114261635075]`
- **Type:** real (measure)
- **Formula Length:** 179 chars
```tableau
//[TC_SIGMOID]*([TC_RANK]-(WINDOW_MAX([TC_RANK])+1)/2)/100

1/(1+EXP(-[X (copy)_949978114261782532])) * ([Calculation_1027665206794354706]-([Calculation_1027665206794514451]+3)/2)
```

---
## 6. Worksheets

| # | Name | Mark Type | Rows | Cols |
|---|------|-----------|------|------|
| 1 | **Ages Text** | Text |  | [federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (gro... |
| 2 | **Average Viewing Hours** | Bar | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | [federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Cal... |
| 3 | **Family W** | Automatic | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Ca... |
| 4 | **Female Age Group** | Automatic | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Ca... | [federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (gro... |
| 5 | **Gender BAN** | Automatic | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Ca... |  |
| 6 | **Gender W** | Shape | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Ca... |
| 7 | **Hubbl Rhomnbus Fancy** | Shape | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... |
| 8 | **Income W ** | Automatic | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Ca... |
| 9 | **Male Age Group** | Automatic | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Ca... | [federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (gro... |
| 10 | **Occupation Group W** | Automatic | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[Occupat... |
| 11 | **STB BARCHART** | Automatic | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | [federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Dev... |
| 12 | **STREAMING DEVICES** | Line | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:X (c... | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Y (c... |
| 13 | **State W** | Automatic | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | ([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Ca... |
| 14 | **TV SIZE GROUP** | Line | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calc... | [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Y TO... |
| 15 | **TV SIZES** | Square |  | [federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Cal... |

### 6.1 Ages Text
- **Mark Type:** Text
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (group)]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (group)]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Unknown"', '"unknown"']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'stroke-size': '0', 'tick-color': '#00000000'}
  - cell: {'height': '124'}
  - label: {'display': 'false'}
  - table: {'background-color': '#f5f5f5'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-color (scope=rows)': '#01013c', 'div-level (scope=cols)': '1', 'stroke-color (scope=cols)': '#e9e9e9', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '2'}
  - cell: {'text-align': 'center'}
  - mark: {'mark-labels-cull': 'true', 'mark-labels-show': 'true'}
  - pane: {'minheight': '-1', 'maxheight': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.2 Average Viewing Hours
- **Mark Type:** Bar
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1472958560921907202:qk]`
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1015843198622568451:nk]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1015843198622568451:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - cell: {'text-format': 'n#,##0.0"H";-#,##0.0"H"'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '1', 'line-visibility': 'on', 'fill-above': '#00000000', 'fill-below': '#00000000', 'line-pattern-only': 'dashed', 'text-format': 'n#,##0.0"H";(#,##0.0"H")', 'background-color': '#ffffff32', 'color': '#d4d4d4'}
  - gridline: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - mark: {'size': '0.21889503300189972', 'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'mark-color': '#01013e', 'mark-transparency': '157'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.3 Family W
- **Mark Type:** Automatic
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135907676164:qk:3]`
- **Cols:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_873979820372664322:nk] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135908089861:qk:3])`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_873979820372664322:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Unknown"', '"unknown"']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'border-width': '0', 'border-style': 'none', 'text-align': 'center', 'vertical-align': 'center', 'text-format': 'p0%'}
  - header: {'border-width': '0', 'border-style': 'none', 'border-color': '#f5f5f5'}
  - label: {'display': 'false', 'text-align': 'center', 'vertical-align': 'center'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=rows)': '1', 'stroke-size (scope=cols)': '1', 'stroke-color (scope=cols)': '#d4d4d4', 'stroke-color (scope=rows)': '#d4d4d4'}
  - annotation: {'fill-color': '#00000000', 'body-type': 'none', 'border-width': '0', 'stroke-size': '0', 'line-visibility': 'off', 'line-end-size': 'smallest'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - mark: {'shape': 'Hubbl/Hubbl_Diamond_Icon.png', 'mark-transparency': '255'}
  - pane: {'minheight': '215', 'maxheight': '215', 'minwidth': '216', 'maxwidth': '216', 'aspect': '0'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.4 Female Age Group
- **Mark Type:** Automatic
- **Rows:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_814870057770037249:qk])`
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (group)]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (group)]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Unknown"', '"unknown"']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk]` (class=categorical) values=['"Female"']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-color (scope=cols)': '#01013e', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-format': 'p0.0%'}
  - label: {'display': 'false', 'text-format': 'p0%'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-pattern-only (scope=cols)': 'solid', 'line-visibility (scope=cols)': 'off', 'line-visibility (scope=rows)': 'off', 'stroke-size': '0'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#01013e', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - table-div: {'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'size': '0.48276242613792419', 'mark-labels-range-min': 'false', 'mark-labels-range-max': 'true', 'mark-color': '#b4b4b4'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.5 Gender BAN
- **Mark Type:** Automatic
- **Rows:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_814870057796976649:qk])`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Uknown"', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'height': '195', 'width': '218', 'text-format': 'p0%', 'border-width': '0'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'display': 'false'}
  - pane: {'border-style': 'none', 'border-width': '0'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=rows)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'div-level (scope=rows)': '0'}
  - header-div: {'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'true'}
  - pane: {'minheight': '-1', 'maxheight': '-1', 'minwidth': '-1', 'maxwidth': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.6 Gender W
- **Mark Type:** Shape
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135907676164:qk:3]`
- **Cols:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135908089861:qk:3])`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Uknown"', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'text-format': 'p0%', 'font-size': '48'}
  - header: {'height': '52'}
  - label: {'display': 'false', 'font-weight': 'bold', 'font-size': '22', 'color': '#71e9ae', 'text-format': 'p0%'}
  - pane: {'border-color': '#d4d4d4'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#d4d4d4', 'stroke-color (scope=rows)': '#d4d4d4'}
  - annotation: {'fill-color': '#00000000', 'body-type': 'none', 'border-width': '0', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - mark: {'size': '2', 'shape': 'Hubbl/Hubbl_Diamond_Icon.png'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.7 Hubbl Rhomnbus Fancy
- **Mark Type:** Shape
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1027665206771843077:qk:2]`
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1027665206771679236:qk:2]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Encodings:**
  - type=space, attr=space, field=[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1027665206771843077:qk:2]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'tick-color': '#00000000'}
  - header: {'height-header': '72'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off'}
  - annotation: {'fill-color': '#00000000', 'body-type': 'none', 'stroke-size': '0', 'line-visibility': 'off', 'line-end-size': 'medium'}
  - mark: {'shape': 'Hubbl/Hubbl_Diamond_Icon.png', 'size': '2', 'mark-color': '#71e9ae'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.8 Income W 
- **Mark Type:** Automatic
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135907676164:qk:3]`
- **Cols:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_873979820232425473:nk] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135908089861:qk:3])`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_873979820232425473:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Unknown"', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'text-format': 'p0%', 'border-width': '0', 'border-style': 'none', 'text-align': 'center', 'vertical-align': 'center'}
  - header: {'height': '52', 'border-width': '0', 'border-style': 'none', 'border-color': '#f5f5f5'}
  - label: {'display': 'false', 'font-size': '10', 'color': '#898989', 'text-align': 'center', 'vertical-align': 'center', 'font-weight': 'normal'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=rows)': '1', 'stroke-size (scope=cols)': '1', 'stroke-color (scope=cols)': '#d4d4d4', 'stroke-color (scope=rows)': '#d4d4d4'}
  - annotation: {'fill-color': '#00000000', 'body-type': 'none', 'border-width': '0', 'stroke-size': '0', 'line-visibility': 'off', 'line-end-size': 'smallest'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - mark: {'size': '1.263370156288147', 'shape': 'Hubbl/Hubbl_Diamond_Icon.png'}
  - pane: {'minwidth': '147', 'maxwidth': '147', 'minheight': '298', 'maxheight': '298', 'aspect': '0'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.9 Male Age Group
- **Mark Type:** Automatic
- **Rows:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[pcto:usr:Calculation_4317333578385276929:qk:2])`
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (group)]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[Age (group)]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Unknown"', '"unknown"']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578388586502:nk]` (class=categorical) values=['"Male"']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'tick-color': '#00000000', 'line-pattern-only': 'solid', 'stroke-color (scope=cols)': '#01013e', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-format': 'p0.0%'}
  - label: {'display': 'false', 'text-format': 'p0%'}
  - pane: {'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=cols)': '0', 'line-visibility (scope=cols)': 'off', 'stroke-size (scope=rows)': '0', 'line-visibility (scope=rows)': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-size (scope=cols)': '1', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'mark-labels-mode': 'range', 'size': '0.46077346801757812', 'mark-labels-range-min': 'false', 'mark-color': '#2ee2a0'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.10 Occupation Group W
- **Mark Type:** Automatic
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135907676164:qk:3]`
- **Cols:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[Occupation (group)] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135908089861:qk:3])`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[Occupation (group)]` (class=categorical) values=['[except]', '[level-members]', '[union]', '""', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'text-format': 'p0%'}
  - header: {'height': '32'}
  - label: {'display': 'false'}
  - pane: {'border-color': '#d4d4d4'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#d4d4d4', 'stroke-color (scope=rows)': '#d4d4d4'}
  - annotation: {'stroke-size': '0', 'line-visibility': 'off', 'fill-color': '#00000000', 'body-type': 'none', 'line-end-size': 'smallest'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - mark: {'size': '0.86756908893585205', 'shape': 'Hubbl/Hubbl_Diamond_Icon.png'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.11 STB BARCHART
- **Mark Type:** Automatic
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_4317333578385276929:qk]`
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Device Category New (copy)_1015843198618800130:nk]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Device Category New (copy)_1015843198618800130:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'band-color (scope=cols)': '#00000000', 'band-color (scope=rows)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'band-color (scope=rows)': '#00000000', 'band-color (scope=cols)': '#00000000'}
  - table: {'background-color': '#00000000', 'band-size (scope=cols)': '1', 'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-color': '#01013e4b', 'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0'}
  - zeroline: {'line-pattern-only': 'solid', 'stroke-size': '0', 'line-visibility': 'off'}
  - cell: {'text-align': 'center', 'vertical-align': 'top', 'wrap': 'off'}
  - mark: {'mark-labels-show': 'true', 'mark-labels-cull': 'false', 'size': '0.16392265260219574', 'mark-color': '#71e9ae'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.12 STREAMING DEVICES
- **Mark Type:** Line
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:X (copy)_949978114261782532:qk:2]`
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Y (copy)_949978114261635075:qk:12]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Device Category New (copy)_1015843198618800130:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Encodings:**
  - type=catsize, attr=size, field=[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Device Category New (copy)_1015843198618800130:nk]
- **Styles:**
  - axis: {'display (scope=rows)': 'false', 'display (scope=cols)': 'false', 'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000'}
  - header: {'band-color (scope=rows)': '#00000000', 'border-width': '0', 'border-style': 'none'}
  - pane: {'band-color (scope=rows)': '#00000000', 'border-width': '0', 'border-style': 'none'}
  - table: {'band-size (scope=rows)': '1', 'background-color': '#00000000'}
  - worksheet: {'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'size': '0.31784531474113464', 'mark-color': '#2ee2a0', 'mark-labels-show': 'false'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.13 State W
- **Mark Type:** Automatic
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135907676164:qk:3]`
- **Cols:** `([federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578393395213:nk] * [federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135908089861:qk:3])`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_4317333578393395213:nk]` (class=categorical) values=['[except]', '[level-members]', '[union]', '"Unknown"', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Encodings:**
  - type=space, attr=space, field=[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135908089861:qk:3]
  - type=space, attr=space, field=[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1883349135907676164:qk:3]
- **Styles:**
  - axis: {'display (scope=cols)': 'false', 'display (scope=rows)': 'false', 'tick-color': '#00000000'}
  - cell: {'text-format': 'p0%'}
  - header: {'height': '16', 'band-color (scope=rows)': '#00000000'}
  - label: {'display': 'false'}
  - pane: {'background-color': '#00000000', 'border-color': '#d4d4d4'}
  - table: {'band-size (scope=rows)': '1'}
  - worksheet: {'display-field-labels (scope=cols)': 'false', 'in-tooltip': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-color (scope=cols)': '#d4d4d4', 'stroke-color (scope=rows)': '#d4d4d4'}
  - annotation: {'stroke-size': '0', 'line-visibility': 'off', 'fill-color': '#00000000', 'body-type': 'none', 'line-end-size': 'smallest'}
  - cell: {'text-align': 'center', 'vertical-align': 'center'}
  - mark: {'size': '1', 'shape': 'Hubbl/Hubbl_Diamond_Icon.png'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.14 TV SIZE GROUP
- **Mark Type:** Line
- **Rows:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Calculation_1015843198644121606:qk:1]`
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[usr:Y TOP (copy)_1015843198643666948:qk:5]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1015843198622568451:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'stroke-size': '0', 'line-visibility': 'off', 'tick-color': '#00000000', 'display (scope=rows)': 'false', 'display (scope=cols)': 'false'}
  - header: {'band-color (scope=rows)': '#00000000', 'border-width': '0', 'border-style': 'none'}
  - pane: {'band-color (scope=rows)': '#00000000', 'border-width': '0', 'border-style': 'none'}
  - table: {'band-size (scope=rows)': '1', 'background-color': '#00000000'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'stroke-size': '0', 'line-visibility': 'off'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - mark: {'mark-labels-cull': 'true', 'size': '0.0099999997764825821', 'mark-color': '#01013e', 'mark-labels-show': 'false', 'mark-transparency': '167'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


### 6.15 TV SIZES
- **Mark Type:** Square
- **Cols:** `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1015843198622568451:nk]`
- **Filters:**
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1015843198622568451:nk]` (class=categorical) values=['[except]', '[level-members]', '%null%']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:Calculation_1503920808533086208:nk]` (class=categorical) values=['true']
  - `[federated.0jtjup8113hula1cs5pzd0c22jbj].[none:device_type:nk]` (class=categorical) values=['"puck"']
- **Styles:**
  - axis: {'tick-color': '#00000000'}
  - cell: {'height': '225'}
  - header: {'border-width': '0', 'border-style': 'none'}
  - label: {'font-size': '8'}
  - pane: {'border-color': '#2ee2a0', 'border-width': '0', 'border-style': 'none'}
  - table: {'background-color': '#00000000'}
  - worksheet: {'display-field-labels (scope=cols)': 'false'}
  - dropline: {'stroke-size': '0', 'line-visibility': 'off'}
  - refline: {'stroke-size': '0', 'line-visibility': 'off'}
  - gridline: {'line-visibility': 'on', 'line-pattern-only': 'solid', 'stroke-color': '#01013e'}
  - zeroline: {'stroke-size': '0', 'line-visibility': 'off'}
  - table-div: {'line-visibility (scope=cols)': 'on', 'line-pattern-only (scope=cols)': 'solid', 'stroke-size (scope=rows)': '1', 'line-visibility (scope=rows)': 'on', 'line-pattern-only (scope=rows)': 'solid', 'stroke-color (scope=rows)': '#01013e', 'stroke-color (scope=cols)': '#01013e'}
  - cell: {'wrap': 'off', 'text-align': 'center', 'text-orientation': '0', 'vertical-align': 'center'}
  - mark: {'mark-labels-cull': 'true', 'size': '1.3073480129241943', 'shape': ':filled/square', 'mark-labels-show': 'true', 'mark-color': '#01013e', 'mark-transparency': '231'}
  - pane: {'minheight': '-1', 'maxheight': '-1', 'minwidth': '-1', 'maxwidth': '-1'}
  - trendline: {'stroke-size': '0', 'line-visibility': 'off'}


---
## 7. Dashboards & Layout

### 7.1 Hubbl Universe: The Plot 
- **Size:** 1400 x 4420 px
- **Min Size:** 1400 x 4420 px

#### Worksheet Placements
| Worksheet | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| **Hubbl Rhomnbus Fancy** | (32142, 10633) | 35716 x 11312 |
| **Gender W** | (11285, 23437) | 77430 x 9640 |
| **Gender BAN** | (11285, 23437) | 8929 x 9640 |
| **Male Age Group** | (20214, 23437) | 68497 x 4345 |
| **Ages Text** | (20214, 27782) | 68497 x 950 |
| **Female Age Group** | (20214, 28732) | 68497 x 4345 |
| **State W** | (7143, 24207) | 85715 x 7919 |
| **Occupation Group W** | (7428, 24297) | 85144 x 7739 |
| **Income W ** | (7428, 24478) | 85144 x 7557 |
| **Family W** | (7428, 24478) | 85144 x 7557 |
| **STB BARCHART** | (7143, 37963) | 85710 x 8869 |
| **STREAMING DEVICES** | (12143, 46832) | 75714 x 9050 |
| **TV SIZE GROUP** | (10714, 60407) | 78572 x 9050 |
| **TV SIZES** | (10714, 69457) | 78570 x 3394 |
| **Average Viewing Hours** | (10714, 72851) | 78570 x 10181 |

#### Image Placements
| Image | Position (x,y) | Size (w x h) |
|-------|---------------|--------------|
| `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 2262 |
| `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 2262 |
| `Image/Hubbl_Diamond_Deep_Mint_USE_ON_WHITE.png` | (7143, 2262) | 14285 x 1357 |
| `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 8371) | 3571 x 2262 |
| `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 8371) | 3571 x 2262 |
| `Image/Hamish PNG (1).png` | (73713, 22215) | 3571 x 1132 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 33258) | 3571 x 2262 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 33258) | 3571 x 2262 |
| `Image/HUBLLE BOX 200.png` | (42570, 55882) | 14857 x 4525 |
| `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 84163) | 3571 x 2262 |
| `Image/HUBLLE BOX TOP 100 S.png` | (17285, 84163) | 7143 x 1131 |
| `Image/HUBLLE BOX BOTTOM 100 S.png` | (17285, 85294) | 7143 x 1131 |
| `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 84163) | 3571 x 2262 |
| `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 97737) | 3571 x 2262 |
| `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 97737) | 3571 x 2262 |

#### Parameter Controls
- **[Parameters].[Parameter 11 1]** at (54570, 4343) size 7857x769
- **[Parameters].[Parameter 7]** at (67858, 18597) size 14286x2353
- **[Parameters].[Parameter 6]** at (45856, 22441) size 9286x769

#### Layout Structure
*140 layout zones (flow containers and spacers)*

| Direction | Position (x,y) | Size (w x h) |
|-----------|---------------|--------------|
| vert | (0, 0) | 100000 x 100000 |
| horz | (0, 0) | 100000 x 2262 |
| vert | (3571, 0) | 92858 x 2262 |
| horz | (0, 2262) | 100000 x 6109 |
| vert | (7143, 2262) | 85715 x 6109 |
| horz | (7143, 2262) | 85715 x 1357 |
| horz | (7143, 4343) | 85715 x 3304 |
| vert | (10642, 4343) | 82216 x 3304 |
| horz | (10642, 4343) | 82216 x 769 |
| vert | (0, 8371) | 100000 x 24887 |
| horz | (0, 8371) | 100000 x 2262 |
| vert | (3571, 8371) | 92858 x 2262 |
| horz | (0, 10633) | 100000 x 11312 |
| vert | (7142, 10633) | 25000 x 11312 |
| vert | (67858, 10633) | 14286 x 11312 |
| horz | (0, 21945) | 100000 x 11312 |
| vert | (7428, 22035) | 85144 x 11132 |
| horz | (7714, 22125) | 84572 x 1312 |
| vert | (45856, 22215) | 9286 x 1132 |
| horz | (7714, 23437) | 84572 x 9640 |
| horz | (11285, 23437) | 77430 x 9640 |
| vert | (20214, 23437) | 68497 x 9640 |
| horz | (0, 21945) | 100000 x 11312 |
| vert | (7143, 21945) | 85715 x 11312 |
| horz | (7143, 32126) | 85715 x 1131 |
| horz | (0, 21945) | 100000 x 11312 |
| vert | (7428, 22035) | 85144 x 11132 |
| horz | (7428, 32036) | 85144 x 1131 |
| horz | (0, 21945) | 100000 x 11312 |
| vert | (7428, 22035) | 85144 x 11132 |
| horz | (7428, 32035) | 85144 x 1131 |
| horz | (0, 21945) | 100000 x 11312 |
| vert | (7428, 22035) | 85144 x 11132 |
| horz | (7428, 32035) | 85144 x 1131 |
| vert | (0, 33258) | 100000 x 50905 |
| horz | (0, 33258) | 100000 x 2262 |
| vert | (3571, 33258) | 92858 x 2262 |
| horz | (0, 35520) | 100000 x 11312 |
| vert | (7143, 35520) | 85710 x 11312 |
| horz | (7143, 36651) | 85710 x 1312 |
| horz | (0, 46832) | 100000 x 9050 |
| horz | (0, 55882) | 100000 x 4525 |
| horz | (0, 60407) | 100000 x 9050 |
| horz | (0, 69457) | 100000 x 3394 |
| horz | (0, 72851) | 100000 x 11312 |
| vert | (10714, 72851) | 78570 x 11312 |
| horz | (10714, 83032) | 78570 x 1131 |
| vert | (0, 84163) | 100000 x 15836 |
| horz | (0, 84163) | 100000 x 2262 |
| vert | (3571, 84163) | 92858 x 2262 |
| horz | (3571, 84163) | 92858 x 1131 |
| horz | (3571, 85294) | 92858 x 1131 |
| horz | (0, 86425) | 100000 x 11312 |
| vert | (7429, 86515) | 85142 x 11132 |
| horz | (7715, 89637) | 84570 x 4072 |
| horz | (0, 97737) | 100000 x 2262 |
| vert | (3571, 97737) | 92858 x 2262 |
| horz | (3571, 97737) | 92858 x 1131 |
| horz | (3571, 98868) | 92858 x 1131 |

---
## 8. Dashboard Text Content

### Hubbl Universe: The Plot 

**[bold=true, fontcolor=#2ee2a0, fontsize=22]**
> Universe Unveiled: Pioneering the Future

**[bold=true, fontcolor=#2ee2a0, fontsize=12]**
> Step into the heart of the Hubbl universe, illuminated by data from <[Parameters].[Parameter 10]> to

**[bold=true, fontcolor=#2ee2a0, fontsize=12]**
> painting a vivid picture of our audience's pulse.

**[bold=true, fontcolor=#2ee2a0, fontsize=12]**
> This dashboard invites you to explore the rich narratives behind user interactions and forward-looking innovations, even if the visuals might be new terrain. Each graph and chart is a window into the evolving preferences and dynamics of the Hubbl family, guiding us through the landscapes of digital engagement and future possibilities.

**[bold=true, fontalignment=2, fontcolor=#2ee2a0, fontsize=14]**
> 100 Stars Illuminate the Hubbl Universe

**[bold=true, fontalignment=2, fontcolor=#898989, fontsize=10]**
> Entertainment Chiefs: Who Holds the Remote?

**[bold=true, fontcolor=#898989]**
> Select a filter& Unveil the story

**[bold=true, fontalignment=1, fontcolor=#898989, fontsize=12]**
> Where Innovation Lands: Are Some States Outpacing Others in Adoption?

**[bold=true, fontalignment=1, fontcolor=#898989, fontsize=12]**
> What's Your Trade? Are Certain Professions More Prone to Innovate?

**[bold=true, fontalignment=1, fontcolor=#898989, fontsize=12]**
> Earning and Leading: Is Income a Predictor of Early Adoption?

**[bold=true, fontalignment=1, fontcolor=#898989, fontsize=12]**
> Tuning In Together: How Does Household Composition Shape Hubbl Puck Selections?

**[fontalignment=1, fontcolor=#01013e, fontsize=12]**
> Switching Streams

**[bold=true, fontalignment=1, fontcolor=#01013c, fontname=Segoe UI, fontsize=12]**
> A Deep Dive into Devices Users Are Trading for Hubble

**[fontalignment=1, fontcolor=#01013e, fontsize=10]**
> Exploring the Shift from Google Chromecast, Apple TV, Telstra TV. Amazon Fire and Others.

**[bold=true, fontalignment=1, fontcolor=#01013e, fontsize=16]**
> The End: Await the Unfolding in Season 1

**[bold=true, fontcolor=#01013e, fontsize=16]**
> As Plot Season draws to a close, we've journeyed through layers of audience insights and uncovered pivotal data revelations. Ready for more depth? Embark on Season 1 with a click and delve further into the unfolding saga of our data-driven exploration.

**[bold=true, fontalignment=1, fontcolor=#2ee2a0, fontsize=22]**
> Season 1: Through the Digital Lens

---
## 9. Stories

*No stories found.*

---
## 10. Actions & Interactivity

*No actions found.*

---
## 11. Images & Assets

| # | Image Path | Position (x,y) | Size (w x h) |
|---|-----------|---------------|--------------|
| 1 | `Image/Hubbl ICON LEFT BP NEW SMALL.png` | (0, 0) | 3571 x 2262 |
| 2 | `Image/Hubbl_Diamond_RBP SMALL.png` | (96429, 0) | 3571 x 2262 |
| 3 | `Image/Hubbl_Diamond_Deep_Mint_USE_ON_WHITE.png` | (7143, 2262) | 14285 x 1357 |
| 4 | `Image/Hubbl ICON LEFT TP NEW SMALL.png` | (0, 8371) | 3571 x 2262 |
| 5 | `Image/Hubbl_Diamond_Mint_RTP SMALL.png` | (96429, 8371) | 3571 x 2262 |
| 6 | `Image/Hamish PNG (1).png` | (73713, 22215) | 3571 x 1132 |
| 7 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 33258) | 3571 x 2262 |
| 8 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 33258) | 3571 x 2262 |
| 9 | `Image/HUBLLE BOX 200.png` | (42570, 55882) | 14857 x 4525 |
| 10 | `Image/Hubbl ICON LEFT TW NEW SMALL.png` | (0, 84163) | 3571 x 2262 |
| 11 | `Image/HUBLLE BOX TOP 100 S.png` | (17285, 84163) | 7143 x 1131 |
| 12 | `Image/HUBLLE BOX BOTTOM 100 S.png` | (17285, 85294) | 7143 x 1131 |
| 13 | `Image/Hubbl_Diamond_RTW SMALL.png` | (96429, 84163) | 3571 x 2262 |
| 14 | `Image/Hubbl ICON LEFT BW NEW SMALL.png` | (0, 97737) | 3571 x 2262 |
| 15 | `Image/Hubbl_Diamond_Mint_RBW SMALL.png` | (96429, 97737) | 3571 x 2262 |


---
## 12. Extracted Files

| File | Size | Type |
|------|------|------|
| `Data\The Base (DEV) v2.1 bold 10.35.twb Files\federated.hyper` | 49.6 MB | .hyper |
| `Hubbl Universe The Plot (DEV).twb` | 1.8 MB | .twb |
| `Image\HUBLLE BOX 200.png` | 70.8 KB | .png |
| `Image\HUBLLE BOX BOTTOM 100 S.png` | 11.5 KB | .png |
| `Image\HUBLLE BOX TOP 100 S.png` | 11.4 KB | .png |
| `Image\Hamish PNG (1).png` | 6.4 KB | .png |
| `Image\Hubbl ICON LEFT BP NEW SMALL.png` | 1.5 KB | .png |
| `Image\Hubbl ICON LEFT BW NEW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl ICON LEFT TP NEW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl ICON LEFT TW NEW SMALL.png` | 1.5 KB | .png |
| `Image\Hubbl_Diamond_Deep_Mint_USE_ON_WHITE.png` | 9.8 KB | .png |
| `Image\Hubbl_Diamond_Mint_RBW SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_Mint_RTP SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_RBP SMALL.png` | 1.4 KB | .png |
| `Image\Hubbl_Diamond_RTW SMALL.png` | 1.4 KB | .png |


---
## 13. Folder Context (Other Project Files)

| File | Size | Type |
|------|------|------|
| `Hubbl 100 Base Dashboard.twb` | 214.6 KB | .twb |
| `Hubbl Heartbeat (DEV) 1203.twbx` | 655.5 KB | .twbx |
| `Hubbl Universe The Plot (UAT).twbx` | 28.0 MB | .twbx |
| `Hubbl Universe The Plot Story (DEV).twbx` | 1.5 MB | .twbx |
| `Hubbl Universe The Plot V1.1(UAT).twbx` | 28.1 MB | .twbx |
| `Hubbl Universe The Plot V1.2 (UAT).twbx` | 304.0 KB | .twbx |
| `The Base (DEV) v2.5 Dynamic SQL 16 04 2024.twbx` | 28.0 MB | .twbx |
| `the plot datasource.twb` | 827.5 KB | .twb |
| `waffle chart version 1.twb` | 228.1 KB | .twb |


---
## 14. CSV/Data File Analysis

*No CSV/Excel files found in project folder.*

---
## 15. Recreation Checklist

To recreate this project from scratch:

1. **Set up data connections:** `redshift` -> `kayo-datalake-prod.cmnjllvlurbx.ap-southeast-2.redshift.amazonaws.com`
2. **Create Custom SQL** for datasource `Device and Audience` (see Section 2)
3. **Create 16 parameters** (see Section 4)
4. **Import 2 custom color palettes** (see Section 3)
5. **Create 69 calculated fields** (see Section 5)
6. **Build 15 worksheets** (see Section 6)
7. **Import 15 images/assets** (see Section 11)
8. **Assemble 1 dashboard(s)** following layout (see Section 7)
9. **Add dashboard text content** (see Section 8)
10. **Test parameter interactivity and zone visibility**


---
*Generated by Tableau Analyzer on 2026-03-31 16:08*
*Source: `Hubbl Universe The Plot (DEV).twbx`*