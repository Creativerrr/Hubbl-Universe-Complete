# Hubbl Universe - Complete Project Archive
## Tableau Data Storytelling Series by Foxtel/Hubbl BI Team

This archive contains all production Tableau workbooks, deep AI analyses, assets, and concept/story documents for the Hubbl Universe data visualization series.

**Generated:** 2026-03-31

---

## Project Overview

| Season | Dashboard Name | Worksheets | Calc Fields | Parameters | Dashboards |
|--------|---------------|------------|-------------|------------|------------|
| **00 The Plot** | Hubbl Universe: The Plot | 15 | 69 | 16 | 1 |
| **01 Season 01** | Hubbl Universe Unveiled S01 | 56 | 175 | 20 | 1 |
| **02 Season 02** | Hubbl Universe Unveiled S01-02 | 96 | 182 | 36 | 2 |
| **03 Season 03** | Houses of Hubblos | 47 | 368 | 55 | 1 |

---

## Folder Structure

```
Hubbl_Universe_Complete/
|
|-- 00_The_Plot/
|   |-- Original_Tableau_Files/     # 10 .twbx/.twb files (DEV, UAT, Story, Base)
|   |-- Analysis/
|   |   |-- 00_The_Plot_DEV_ANALYSIS.md           # 123 KB deep analysis
|   |-- Assets/
|   |   |-- Datasets/               # HUBBLE 100 POINTS.csv, icon datasets
|   |   |-- Icons/                  # Hubbl diamond icons, box images
|   |   |-- Wireframes/             # Age, Gender, Income, State wireframes
|   |   |-- FILTER SAMPLE.png
|   |   |-- Hamish and Andy Hubbl Carousel.png
|   |-- Concept_Story_Docs/
|       |-- hubbl universe unveiled Pioneering.txt
|       |-- The Rise of 100 Hubblers version 1.docx
|       |-- The Rise of Hubblers.docx (+ versions)
|
|-- 01_Season_01/
|   |-- Original_Tableau_Files/     # 7 production .twbx files
|   |-- Analysis/
|   |   |-- 01_Season_01_Production_ANALYSIS.md    # 324 KB deep analysis
|   |-- Concept_Story_Docs/
|       |-- STREAMING APP SWAP DYNAMIC ZONE.txt
|       |-- tooltip.txt
|       |-- TV-Viewing reference images
|
|-- 02_Season_02/
|   |-- Original_Tableau_Files/     # 6 production .twbx files
|   |-- Analysis/
|   |   |-- 02_Season_01_02_Production_Final_ANALYSIS.md  # 451 KB deep analysis
|   |-- Assets/
|   |   |-- Hubbl Remote coordinates, heatmaps, UI data
|   |-- Concept_Story_Docs/
|       |-- sql.txt, tv size.txt, word analysis.txt
|
|-- 03_Season_03/
|   |-- Original_Tableau_Files/     # 4 key .twbx files (Production + Night's Watch + What to Watch)
|   |-- Analysis/
|   |   |-- 03_Season_03_Houses_of_Hubblos_PRODUCTION_ANALYSIS.md  # 310 KB deep analysis
|   |-- Assets/
|   |   |-- Icons_Materials/        # 100+ brand/app icons (SVG, PNG), GOT-themed assets
|   |   |-- .hyper extract files
|   |-- Concept_Story_Docs/
|       |-- Hubbl Universe Season 03 - Storyline - The Great Houses of Hubblos.docx
|       |-- Hubbl Universe Season 03 - Storyline Nightwatch.docx
|       |-- datasource.txt, partner pack notes, top 100 list, etc.
|
|-- Shared_Assets/
|   |-- Brand_Icons/                # Hubbl diamond icons, glass effects, punch icons
|
|-- Tools/
|   |-- tableau_analyzer.py         # Reusable analysis tool for any .twbx/.twb
|
|-- README.md                       # This file
```

---

## How to Use the Analysis Files

Each `*_ANALYSIS.md` file contains 15 sections that fully document the Tableau workbook:

1. **Project Overview** - Version, server, component counts
2. **Data Sources & SQL** - Connection details, full custom SQL queries
3. **Color Palettes** - All custom palettes with hex codes
4. **Parameters** - Every parameter with types, defaults, values
5. **Calculated Fields** - Every formula verbatim
6. **Worksheets** - Mark types, shelves, filters, encodings
7. **Dashboards & Layout** - Worksheet placements with coordinates
8. **Dashboard Text Content** - All narrative text with formatting
9. **Stories** - Story points
10. **Actions & Interactivity** - Filter/highlight actions with full config
11. **Images & Assets** - All images with positions
12. **Extracted Files** - Contents of the .twbx archive
13. **Folder Context** - Related files
14. **CSV/Data Analysis** - Dataset previews
15. **Recreation Checklist** - Step-by-step rebuild guide

---

## How to Run the Analyzer on New Projects

```bash
# Single file
python Tools/tableau_analyzer.py "path/to/workbook.twbx"

# Custom output
python Tools/tableau_analyzer.py "workbook.twbx" --output "analysis.md"

# All files in a folder
python Tools/tableau_analyzer.py "./folder" --all

# Keep extracted images/hyper files
python Tools/tableau_analyzer.py "workbook.twbx" --extract-to "./extracted"
```

Requirements: Python 3.x (no external packages needed)

---

## Series Evolution

### The Plot (Season 0) - March 2024
- **Theme:** "Universe Unveiled: Pioneering the Future"
- **Key Innovation:** Branded waffle charts using 100 Hubbl-diamond-shaped data points
- **Data:** Audience demographics (Gender, Age, Income, State, Occupation, Family)
- **Viz Types:** Diamond waffle charts, dendrogram (sigmoid curves), rhombus KPI

### Season 01 - April 2024
- **Theme:** "Hubbl Universe Unveiled"
- **Key Innovation:** Streaming vs TV comparison, dynamic zone swapping
- **Data:** Expanded app usage with streaming hours, time-of-day patterns
- **Viz Types:** Built on The Plot foundation + streaming/TV toggle dashboards

### Season 02 - May-July 2024
- **Theme:** "Hubbl Universe Unveiled S01-02" (combined)
- **Key Innovation:** Remote control heatmap, voice commands analysis
- **Data:** Remote button usage coordinates, voice transcriptions, brand comparison
- **Viz Types:** Remote heatmap, word cloud/analysis, brand highlighting actions

### Season 03 - 2024
- **Theme:** "The Great Houses of Hubblos" (Game of Thrones inspired)
- **Key Innovation:** 368 calculated fields, network/partner analysis, GOT theming
- **Data:** Partner pack analysis, content streaming by network/brand
- **Viz Types:** House-themed sections, network comparison, segment analysis

---

## Data Sources (Across All Seasons)

| Source | Type | Tables |
|--------|------|--------|
| Kayo Datalake (Redshift) | `prst.prst_audience_event_pivot` | Audience demographics (Experian) |
| Kayo Datalake (Redshift) | `data.fct_app_usage_summary` | App usage sessions |
| Kayo Datalake (Redshift) | `prst.prst_hubbl_app_usage_summary` | Hubbl-specific usage |
| Kayo Datalake (Redshift) | `prst.prst_tableau_asset_stream_lite` | Content streaming data |
| Local Extracts | `.hyper` files | Packaged data extracts |

**Server:** `kayo-datalake-prod.cmnjllvlurbx.ap-southeast-2.redshift.amazonaws.com:5439`

---

*Archive organized by tableau_analyzer.py v1.0 | 2026-03-31*
