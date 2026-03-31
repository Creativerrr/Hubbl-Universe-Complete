#!/usr/bin/env python
"""
Tableau Workbook Deep Analyzer
===============================
Extracts every detail from a .twbx/.twb file and generates a comprehensive
Markdown analysis that a future AI can use to recreate the project.

Usage:
    python tableau_analyzer.py "path/to/workbook.twbx"
    python tableau_analyzer.py "path/to/workbook.twbx" --output "custom_output.md"
    python tableau_analyzer.py "path/to/workbook.twbx" --extract-to "./extracted"
    python tableau_analyzer.py "path/to/folder"  (analyzes all .twbx/.twb in folder)
"""

import argparse
import csv
import io
import json
import os
import re
import shutil
import sys
import tempfile
import textwrap
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict, OrderedDict
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def safe_print(text):
    """Print handling encoding issues on Windows."""
    try:
        print(text)
    except UnicodeEncodeError:
        # Fallback: strip non-ASCII
        print(text.encode('ascii', errors='replace').decode('ascii'))


def xml_unescape(s):
    """Decode common XML/HTML entities and control chars."""
    if not s:
        return ""
    s = s.replace("&#13;", "").replace("&#10;", "\n").replace("&#9;", "\t")
    s = s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    s = s.replace("&quot;", '"').replace("&apos;", "'")
    s = s.replace(chr(13), "").replace(chr(10), "\n")
    return s


def truncate(s, max_len=200):
    if not s:
        return ""
    s = str(s)
    return s[:max_len] + "..." if len(s) > max_len else s


def format_size(size_bytes):
    for unit in ['B', 'KB', 'MB', 'GB']:
        if abs(size_bytes) < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"


# ---------------------------------------------------------------------------
# Core Analyzer
# ---------------------------------------------------------------------------

class TableauAnalyzer:
    """Parses a Tableau workbook and extracts all structural information."""

    def __init__(self, twb_path, extract_dir=None, twbx_path=None):
        self.twb_path = twb_path
        self.extract_dir = extract_dir
        self.twbx_path = twbx_path
        self.tree = ET.parse(twb_path)
        self.root = self.tree.getroot()

        # Collected data
        self.meta = {}
        self.color_palettes = []
        self.global_styles = []
        self.datasources = []
        self.parameters = []
        self.calculated_fields = []
        self.column_aliases = []
        self.worksheets = []
        self.dashboards = []
        self.stories = []
        self.actions = []
        self.images = []
        self.csv_files = []
        self.extracted_files = []

    # -- Extraction entry point --
    def analyze(self):
        self._extract_meta()
        self._extract_color_palettes()
        self._extract_global_styles()
        self._extract_datasources()
        self._extract_parameters()
        self._extract_calculated_fields()
        self._extract_worksheets()
        self._extract_dashboards()
        self._extract_stories()
        self._extract_actions()
        self._extract_images()
        if self.extract_dir:
            self._catalog_extracted_files()
        return self

    # -- Metadata --
    def _extract_meta(self):
        r = self.root
        self.meta = {
            'version': r.get('version', ''),
            'source_build': r.get('source-build', ''),
            'source_platform': r.get('source-platform', ''),
            'original_version': r.get('original-version', ''),
            'xml_base': r.get('xml:base', r.get('{http://www.w3.org/XML/1998/namespace}base', '')),
        }
        repo = r.find('.//repository-location')
        if repo is not None:
            self.meta['repository'] = {
                'id': repo.get('id', ''),
                'path': repo.get('path', ''),
                'site': repo.get('site', ''),
                'derived_from': repo.get('derived-from', ''),
            }

    # -- Color Palettes --
    def _extract_color_palettes(self):
        for pal in self.root.findall('.//color-palette'):
            colors = [c.text for c in pal.findall('color') if c.text]
            self.color_palettes.append({
                'name': pal.get('name', ''),
                'type': pal.get('type', ''),
                'custom': pal.get('custom', 'false'),
                'colors': colors,
            })

    # -- Global Styles --
    def _extract_global_styles(self):
        for rule in self.root.findall('./style/style-rule'):
            element = rule.get('element', '')
            formats = {}
            for fmt in rule.findall('format'):
                formats[fmt.get('attr', '')] = fmt.get('value', '')
            if formats:
                self.global_styles.append({'element': element, 'formats': formats})
        # Also check for animation rules
        for rule in self.root.findall('./style/{*}style-rule'):
            element = rule.get('element', rule.tag.split('}')[-1] if '}' in rule.tag else rule.tag)
            formats = {}
            for fmt in rule.findall('format'):
                formats[fmt.get('attr', '')] = fmt.get('value', '')
            if formats:
                self.global_styles.append({'element': element, 'formats': formats})

    # -- Datasources --
    def _extract_datasources(self):
        for ds in self.root.findall('.//datasource'):
            ds_name = ds.get('name', '')
            ds_caption = ds.get('caption', ds_name)
            if ds_name == 'Parameters':
                continue  # handled separately

            info = {
                'name': ds_name,
                'caption': ds_caption,
                'inline': ds.get('inline', ''),
                'has_connection': ds.get('hasconnection', ''),
                'connections': [],
                'custom_sql': [],
                'tables': [],
                'metadata_columns': [],
                'groups': [],
            }

            # Named connections
            for nc in ds.findall('.//named-connection'):
                conn = nc.find('connection')
                if conn is not None:
                    info['connections'].append({
                        'caption': nc.get('caption', ''),
                        'class': conn.get('class', ''),
                        'server': conn.get('server', ''),
                        'port': conn.get('port', ''),
                        'dbname': conn.get('dbname', ''),
                        'schema': conn.get('schema', ''),
                        'username': conn.get('username', ''),
                        'sslmode': conn.get('sslmode', ''),
                        'filename': conn.get('filename', ''),
                        'directory': conn.get('directory', ''),
                    })

            # Custom SQL / Relations
            for rel in ds.findall('.//{*}relation'):
                rel_type = rel.get('type', '')
                rel_name = rel.get('name', '')
                if rel_type == 'text' and rel.text:
                    sql_text = xml_unescape(rel.text.strip())
                    if sql_text and len(sql_text) > 10:
                        info['custom_sql'].append({
                            'name': rel_name,
                            'sql': sql_text,
                        })
                elif rel_type == 'table':
                    info['tables'].append({
                        'name': rel_name,
                        'table': rel.get('table', ''),
                        'connection': rel.get('connection', ''),
                    })

            # Metadata columns
            for mr in ds.findall('.//metadata-record[@class="column"]'):
                remote = mr.find('remote-name')
                local = mr.find('local-name')
                local_type = mr.find('local-type')
                info['metadata_columns'].append({
                    'remote_name': remote.text if remote is not None else '',
                    'local_name': local.text if local is not None else '',
                    'local_type': local_type.text if local_type is not None else '',
                })

            # Groups / Sets
            for grp in ds.findall('.//group'):
                g = {
                    'name': grp.get('name', ''),
                    'caption': grp.get('caption', ''),
                    'members': [],
                }
                for gf in grp.findall('.//groupfilter'):
                    member = gf.get('member', '')
                    if member:
                        g['members'].append(member)
                    fn = gf.get('function', '')
                    if fn:
                        g['members'].append(f"[function={fn}]")
                info['groups'].append(g)

            # Deduplicate SQL (TWB often has legacy + new version)
            seen_sql = set()
            unique_sql = []
            for sq in info['custom_sql']:
                normalized = sq['sql'].replace(' ', '')[:200]
                if normalized not in seen_sql:
                    seen_sql.add(normalized)
                    unique_sql.append(sq)
            info['custom_sql'] = unique_sql

            self.datasources.append(info)

    # -- Parameters --
    def _extract_parameters(self):
        params_ds = self.root.find('.//datasource[@name="Parameters"]')
        if params_ds is None:
            return
        for col in params_ds.findall('column'):
            p = {
                'name': col.get('name', ''),
                'caption': col.get('caption', ''),
                'datatype': col.get('datatype', ''),
                'type': col.get('type', ''),
                'domain_type': col.get('param-domain-type', ''),
                'role': col.get('role', ''),
                'default_value': col.get('value', ''),
                'alias': col.get('alias', ''),
                'members': [],
                'range': {},
            }
            # Default formula
            calc = col.find('calculation')
            if calc is not None:
                p['formula'] = xml_unescape(calc.get('formula', ''))

            # List members
            for m in col.findall('.//member'):
                p['members'].append({
                    'value': xml_unescape(m.get('value', '')),
                    'alias': m.get('alias', ''),
                })

            # Range
            rng = col.find('range')
            if rng is not None:
                p['range'] = {
                    'min': rng.get('min', ''),
                    'max': rng.get('max', ''),
                    'granularity': rng.get('granularity', ''),
                }

            # Aliases
            alias_map = {}
            for a in col.findall('.//alias'):
                alias_map[xml_unescape(a.get('key', ''))] = a.get('value', '')
            p['aliases'] = alias_map

            self.parameters.append(p)

    # -- Calculated Fields --
    def _extract_calculated_fields(self):
        for ds in self.root.findall('.//datasource'):
            ds_name = ds.get('caption', ds.get('name', 'unknown'))
            for col in ds.findall('.//column'):
                calc = col.find('calculation')
                if calc is None:
                    continue
                formula = calc.get('formula', '')
                if not formula or len(formula) < 3:
                    continue

                # Skip simple parameter defaults (just a quoted string or date)
                if ds.get('name') == 'Parameters':
                    continue

                decoded = xml_unescape(formula)
                caption = col.get('caption', col.get('name', 'unknown'))
                name = col.get('name', '')
                datatype = col.get('datatype', '')
                role = col.get('role', '')

                self.calculated_fields.append({
                    'caption': caption,
                    'name': name,
                    'datasource': ds_name,
                    'datatype': datatype,
                    'role': role,
                    'formula': decoded,
                    'formula_length': len(decoded),
                })

    # -- Worksheets --
    def _extract_worksheets(self):
        for ws in self.root.findall('.//worksheet'):
            name = ws.get('name', '')
            info = {
                'name': name,
                'rows': '',
                'cols': '',
                'mark_class': '',
                'filters': [],
                'encodings': [],
                'sorts': [],
                'tooltip': '',
                'panes': [],
                'style_rules': [],
                'datasource': '',
            }

            # Table / datasource ref
            table = ws.find('.//table')
            if table is not None:
                info['datasource'] = table.get('id', '')

            # Rows & Cols
            rows_el = ws.find('.//rows')
            cols_el = ws.find('.//cols')
            if rows_el is not None and rows_el.text:
                info['rows'] = rows_el.text.strip()
            if cols_el is not None and cols_el.text:
                info['cols'] = cols_el.text.strip()

            # Mark type
            for mark in ws.findall('.//mark'):
                mc = mark.get('class', '')
                if mc:
                    info['mark_class'] = mc
                    break

            # Encodings (color, size, shape, text, tooltip, detail, etc.)
            for enc in ws.findall('.//encoding'):
                enc_info = {
                    'type': enc.get('type', ''),
                    'column': enc.get('column', ''),
                    'attr': enc.get('attr', ''),
                    'field': enc.get('field', ''),
                }
                if any(v for v in enc_info.values()):
                    info['encodings'].append(enc_info)

            # Filters
            for f in ws.findall('.//filter'):
                col = f.get('column', '')
                fclass = f.get('class', '')
                f_info = {'column': col, 'class': fclass, 'values': []}

                # Grouped values
                for gf in f.findall('.//groupfilter'):
                    member = gf.get('member', '')
                    fn = gf.get('function', '')
                    if member:
                        f_info['values'].append(xml_unescape(member))
                    elif fn:
                        f_info['values'].append(f"[{fn}]")

                info['filters'].append(f_info)

            # Sorts
            for s in ws.findall('.//sort'):
                info['sorts'].append({
                    'column': s.get('column', ''),
                    'direction': s.get('direction', ''),
                    'using': s.get('using', ''),
                })

            # Tooltip
            for tt in ws.findall('.//tooltip'):
                for ft in tt.findall('.//formatted-text'):
                    parts = []
                    for run in ft.findall('.//run'):
                        if run.text:
                            parts.append(run.text)
                    if parts:
                        info['tooltip'] = ' '.join(parts)

            # Pane configurations
            for pane in ws.findall('.//pane'):
                pane_info = {}
                for child in pane:
                    tag = child.tag.split('}')[-1] if '}' in child.tag else child.tag
                    if child.text:
                        pane_info[tag] = child.text
                    for k, v in child.attrib.items():
                        pane_info[f'{tag}.{k}'] = v
                if pane_info:
                    info['panes'].append(pane_info)

            # Style rules within worksheet
            for rule in ws.findall('.//style-rule'):
                element = rule.get('element', '')
                formats = {}
                for fmt in rule.findall('format'):
                    attr = fmt.get('attr', '')
                    value = fmt.get('value', '')
                    scope = fmt.get('scope', '')
                    key = f"{attr}" + (f" (scope={scope})" if scope else "")
                    formats[key] = value
                if formats:
                    info['style_rules'].append({'element': element, 'formats': formats})

            self.worksheets.append(info)

    # -- Dashboards --
    def _extract_dashboards(self):
        for db in self.root.findall('.//dashboard'):
            name = db.get('name', '')
            info = {
                'name': name,
                'size': {},
                'zones': [],
                'text_elements': [],
                'param_controls': [],
                'filter_controls': [],
            }

            # Size
            size = db.find('.//size')
            if size is not None:
                info['size'] = {
                    'maxwidth': size.get('maxwidth', ''),
                    'maxheight': size.get('maxheight', ''),
                    'minwidth': size.get('minwidth', ''),
                    'minheight': size.get('minheight', ''),
                }

            # Zones
            for zone in db.findall('.//zone'):
                z_name = zone.get('name', '')
                z_type = zone.get('type-v2', zone.get('type', ''))
                z = {
                    'name': z_name,
                    'type': z_type,
                    'x': zone.get('x', ''),
                    'y': zone.get('y', ''),
                    'w': zone.get('w', ''),
                    'h': zone.get('h', ''),
                    'param': zone.get('param', ''),
                    'is_fixed': zone.get('fixed-len', ''),
                    'border_style': zone.get('border-style', ''),
                    'border_color': zone.get('border-color', ''),
                    'margin': zone.get('margin', ''),
                }

                # Get text content
                if z_type == 'text':
                    text_parts = []
                    for run in zone.findall('.//run'):
                        attrs = dict(run.attrib)
                        text_parts.append({
                            'text': run.text or '',
                            'style': attrs,
                        })
                    z['text_content'] = text_parts

                # Visibility condition
                for vis in zone.findall('.//{*}visibility-rule'):
                    for cond in vis.findall('.//{*}condition'):
                        z['visibility_field'] = cond.get('column', '')

                info['zones'].append(z)

            # Collect all text elements
            for zone in db.findall('.//zone'):
                z_type = zone.get('type-v2', zone.get('type', ''))
                if z_type == 'text':
                    for run in zone.findall('.//run'):
                        if run.text and len(run.text.strip()) > 2:
                            info['text_elements'].append({
                                'text': run.text,
                                'style': dict(run.attrib),
                                'zone_x': zone.get('x', ''),
                                'zone_y': zone.get('y', ''),
                            })

            # Parameter controls
            for zone in db.findall('.//zone'):
                if zone.get('param', '') and 'param' in (zone.get('type-v2', '') or zone.get('type', '') or ''):
                    info['param_controls'].append({
                        'param': zone.get('param', ''),
                        'x': zone.get('x', ''),
                        'y': zone.get('y', ''),
                        'w': zone.get('w', ''),
                        'h': zone.get('h', ''),
                    })

            self.dashboards.append(info)

    # -- Stories --
    def _extract_stories(self):
        for story in self.root.findall('.//story'):
            info = {
                'name': story.get('name', ''),
                'points': [],
            }
            for pt in story.findall('.//story-point'):
                info['points'].append({
                    'caption': pt.get('caption', ''),
                    'captured_sheet': pt.get('captured-sheet', ''),
                })
            self.stories.append(info)

    # -- Actions --
    def _extract_actions(self):
        for action in self.root.findall('.//action'):
            info = {
                'name': action.get('caption', action.get('name', '')),
                'type': action.get('type', ''),
                'activation': '',
                'sources': [],
                'targets': [],
                'links': [],
                'command': '',
                'command_params': {},
                'excluded_sheets': [],
            }
            # Activation
            act = action.find('activation')
            if act is not None:
                info['activation'] = act.get('type', '')
                if act.get('auto-clear'):
                    info['activation'] += f" (auto-clear={act.get('auto-clear')})"

            # Source
            for src in action.findall('source'):
                src_info = {
                    'dashboard': src.get('dashboard', ''),
                    'worksheet': src.get('worksheet', ''),
                    'type': src.get('type', ''),
                }
                info['sources'].append(src_info)
                # Excluded sheets within source
                for exc in src.findall('exclude-sheet'):
                    info['excluded_sheets'].append(exc.get('name', ''))

            # Command
            cmd = action.find('command')
            if cmd is not None:
                info['command'] = cmd.get('command', '')
                for p in cmd.findall('param'):
                    info['command_params'][p.get('name', '')] = p.get('value', '')

            # Target (old-style)
            for tgt in action.findall('target'):
                info['targets'].append(tgt.get('name', tgt.get('dashboard', '')))

            # Link
            for link in action.findall('link'):
                info['links'].append({
                    'caption': link.get('caption', ''),
                    'expression': link.get('expression', ''),
                    'source_field': link.get('source-field', ''),
                    'target_field': link.get('target-field', ''),
                })

            self.actions.append(info)

    # -- Images --
    def _extract_images(self):
        for zone in self.root.findall('.//zone'):
            z_type = zone.get('type-v2', zone.get('type', ''))
            param = zone.get('param', '')
            if z_type == 'bitmap' and param:
                self.images.append({
                    'path': param,
                    'x': zone.get('x', ''),
                    'y': zone.get('y', ''),
                    'w': zone.get('w', ''),
                    'h': zone.get('h', ''),
                })

    # -- Extracted files catalog --
    def _catalog_extracted_files(self):
        if not self.extract_dir or not os.path.exists(self.extract_dir):
            return
        for root_dir, dirs, files in os.walk(self.extract_dir):
            for f in files:
                full = os.path.join(root_dir, f)
                rel = os.path.relpath(full, self.extract_dir)
                size = os.path.getsize(full)
                self.extracted_files.append({
                    'path': rel,
                    'size': size,
                    'size_human': format_size(size),
                    'ext': os.path.splitext(f)[1].lower(),
                })


# ---------------------------------------------------------------------------
# Markdown Report Generator
# ---------------------------------------------------------------------------

class ReportGenerator:
    """Generates a comprehensive Markdown analysis from analyzer results."""

    def __init__(self, analyzer: TableauAnalyzer, source_path: str, folder_context=None):
        self.a = analyzer
        self.source_path = source_path
        self.folder_context = folder_context  # other files in the same folder
        self.lines = []

    def _w(self, text=""):
        self.lines.append(text)

    def _wn(self, text=""):
        """Write with newline after."""
        self.lines.append(text)
        self.lines.append("")

    def generate(self) -> str:
        self._header()
        self._toc()
        self._section_overview()
        self._section_datasources()
        self._section_color_palettes()
        self._section_parameters()
        self._section_calculated_fields()
        self._section_worksheets()
        self._section_dashboards()
        self._section_dashboard_text()
        self._section_stories()
        self._section_actions()
        self._section_images()
        self._section_extracted_files()
        self._section_folder_context()
        self._section_csv_analysis()
        self._section_recreation_checklist()
        self._footer()
        return "\n".join(self.lines)

    def _header(self):
        name = os.path.basename(self.source_path)
        self._w(f"# Tableau Deep Analysis: {name}")
        self._w(f"## Complete Project Blueprint for AI Recreation")
        self._w("")
        self._w(f"**Source File:** `{self.source_path}`")
        self._w(f"**Tableau Version:** {self.a.meta.get('source_build', 'N/A')}")
        self._w(f"**Platform:** {self.a.meta.get('source_platform', 'N/A')}")
        if self.a.meta.get('repository'):
            repo = self.a.meta['repository']
            self._w(f"**Server:** `{self.a.meta.get('xml_base', '')}`")
            self._w(f"**Site:** {repo.get('site', '')}")
            self._w(f"**Path:** {repo.get('path', '')}/{repo.get('id', '')}")
        self._w(f"**Analysis Date:** {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        self._w(f"**Worksheets:** {len(self.a.worksheets)} | **Dashboards:** {len(self.a.dashboards)} | **Calculated Fields:** {len(self.a.calculated_fields)} | **Parameters:** {len(self.a.parameters)}")
        self._wn("")
        self._w("---")
        self._w("")

    def _toc(self):
        self._w("## Table of Contents")
        sections = [
            "1. Project Overview",
            "2. Data Sources & SQL",
            "3. Color Palettes",
            "4. Parameters",
            "5. Calculated Fields (All Formulas)",
            "6. Worksheets",
            "7. Dashboards & Layout",
            "8. Dashboard Text Content",
            "9. Stories",
            "10. Actions & Interactivity",
            "11. Images & Assets",
            "12. Extracted Files",
            "13. Folder Context (Other Project Files)",
            "14. CSV/Data File Analysis",
            "15. Recreation Checklist",
        ]
        for s in sections:
            anchor = s.split(". ", 1)[1].lower().replace(" ", "-").replace("&", "").replace("(", "").replace(")", "").replace("/", "-")
            self._w(f"- [{s}](#{anchor})")
        self._wn("")

    def _section_overview(self):
        self._w("---")
        self._w("## 1. Project Overview")
        self._w("")
        self._w(f"- **Workbook Version:** {self.a.meta.get('version', 'N/A')}")
        self._w(f"- **Build:** {self.a.meta.get('source_build', 'N/A')}")

        # Global styles
        if self.a.global_styles:
            self._w("")
            self._w("### Global Styles")
            for gs in self.a.global_styles:
                self._w(f"- **{gs['element']}:** {gs['formats']}")

        # Summary counts
        self._w("")
        self._w("### Component Summary")
        self._w(f"| Component | Count |")
        self._w(f"|-----------|-------|")
        self._w(f"| Datasources | {len(self.a.datasources)} |")
        self._w(f"| Parameters | {len(self.a.parameters)} |")
        self._w(f"| Calculated Fields | {len(self.a.calculated_fields)} |")
        self._w(f"| Worksheets | {len(self.a.worksheets)} |")
        self._w(f"| Dashboards | {len(self.a.dashboards)} |")
        self._w(f"| Stories | {len(self.a.stories)} |")
        self._w(f"| Actions | {len(self.a.actions)} |")
        self._w(f"| Images | {len(self.a.images)} |")
        self._wn("")

    def _section_datasources(self):
        self._w("---")
        self._w("## 2. Data Sources & SQL")
        self._w("")
        if not self.a.datasources:
            self._wn("*No datasources found.*")
            return

        for i, ds in enumerate(self.a.datasources, 1):
            self._w(f"### 2.{i} {ds['caption']}")
            self._w(f"- **Internal Name:** `{ds['name']}`")
            self._w(f"- **Inline:** {ds['inline']} | **Has Connection:** {ds['has_connection']}")

            # Connections
            if ds['connections']:
                self._w("")
                self._w("#### Connections")
                for conn in ds['connections']:
                    self._w(f"- **Type:** {conn['class']}")
                    if conn['server']:
                        self._w(f"  - Server: `{conn['server']}`")
                    if conn['port']:
                        self._w(f"  - Port: {conn['port']}")
                    if conn['dbname']:
                        self._w(f"  - Database: `{conn['dbname']}`")
                    if conn['schema']:
                        self._w(f"  - Schema: `{conn['schema']}`")
                    if conn['username']:
                        self._w(f"  - Username: `{conn['username']}`")
                    if conn['sslmode']:
                        self._w(f"  - SSL: {conn['sslmode']}")
                    if conn['filename']:
                        self._w(f"  - File: `{conn['filename']}`")

            # Custom SQL
            if ds['custom_sql']:
                self._w("")
                self._w("#### Custom SQL Queries")
                for sq in ds['custom_sql']:
                    self._w(f"**{sq['name']}:**")
                    self._w("```sql")
                    self._w(sq['sql'])
                    self._w("```")

            # Tables
            if ds['tables']:
                self._w("")
                self._w("#### Tables")
                for t in ds['tables']:
                    self._w(f"- `{t['table']}` (name: {t['name']})")

            # Metadata columns
            if ds['metadata_columns']:
                self._w("")
                self._w("#### Columns (from metadata)")
                self._w("| Remote Name | Local Name | Type |")
                self._w("|-------------|------------|------|")
                for mc in ds['metadata_columns']:
                    self._w(f"| {mc['remote_name']} | {mc['local_name']} | {mc['local_type']} |")

            # Groups
            if ds['groups']:
                self._w("")
                self._w("#### Groups / Sets")
                for g in ds['groups']:
                    members_str = ", ".join(g['members'][:10])
                    if len(g['members']) > 10:
                        members_str += f"... (+{len(g['members'])-10} more)"
                    self._w(f"- **{g.get('caption', g['name'])}** [{g['name']}]: {members_str}")

            self._wn("")

    def _section_color_palettes(self):
        self._w("---")
        self._w("## 3. Color Palettes")
        self._w("")
        if not self.a.color_palettes:
            self._wn("*No custom color palettes found.*")
            return

        for pal in self.a.color_palettes:
            self._w(f"### {pal['name']}")
            self._w(f"- **Type:** {pal['type']} | **Custom:** {pal['custom']}")
            self._w(f"- **Colors ({len(pal['colors'])}):**")
            self._w("```")
            # Print in rows of 8
            for i in range(0, len(pal['colors']), 8):
                chunk = pal['colors'][i:i+8]
                self._w("  " + ", ".join(chunk))
            self._w("```")
            self._w("")

    def _section_parameters(self):
        self._w("---")
        self._w("## 4. Parameters")
        self._w("")
        if not self.a.parameters:
            self._wn("*No parameters found.*")
            return

        self._w("| # | Caption | Name | Type | Default | Domain | Values/Range |")
        self._w("|---|---------|------|------|---------|--------|--------------|")
        for i, p in enumerate(self.a.parameters, 1):
            default = xml_unescape(p['default_value'])
            if p['alias']:
                default = f"{default} ({p['alias']})"
            domain = p['domain_type']
            if p['members']:
                vals = []
                for m in p['members']:
                    v = m['value']
                    if m['alias']:
                        vals.append(f"{v} = {m['alias']}")
                    else:
                        vals.append(v)
                val_str = "; ".join(vals)
            elif p['range']:
                r = p['range']
                val_str = f"min={r['min']}, max={r['max']}, step={r['granularity']}"
            else:
                val_str = "any"
            self._w(f"| {i} | **{p['caption']}** | `{p['name']}` | {p['datatype']} | {truncate(default, 30)} | {domain} | {truncate(val_str, 80)} |")

        # Detailed parameter info
        self._w("")
        self._w("### Parameter Details")
        for p in self.a.parameters:
            if p['members'] or p['aliases']:
                self._w(f"\n**{p['caption']}** (`{p['name']}`)")
                if p['members']:
                    for m in p['members']:
                        alias = f" -> **{m['alias']}**" if m['alias'] else ""
                        self._w(f"  - `{m['value']}`{alias}")
        self._wn("")

    def _section_calculated_fields(self):
        self._w("---")
        self._w("## 5. Calculated Fields (All Formulas)")
        self._w("")
        self._w(f"**Total: {len(self.a.calculated_fields)} calculated fields**")
        self._w("")

        if not self.a.calculated_fields:
            self._wn("*No calculated fields found.*")
            return

        # Group by datasource
        by_ds = defaultdict(list)
        for cf in self.a.calculated_fields:
            by_ds[cf['datasource']].append(cf)

        for ds_name, fields in by_ds.items():
            self._w(f"### Datasource: {ds_name}")
            self._w("")

            # Sort: complex (longer) formulas first
            fields.sort(key=lambda x: x['caption'].lower())

            for cf in fields:
                self._w(f"#### {cf['caption']}")
                self._w(f"- **Internal Name:** `{cf['name']}`")
                if cf['datatype']:
                    self._w(f"- **Type:** {cf['datatype']} ({cf['role']})")
                self._w(f"- **Formula Length:** {cf['formula_length']} chars")
                self._w("```tableau")
                self._w(cf['formula'])
                self._w("```")
                self._w("")

    def _section_worksheets(self):
        self._w("---")
        self._w("## 6. Worksheets")
        self._w("")

        if not self.a.worksheets:
            self._wn("*No worksheets found.*")
            return

        # Summary table
        self._w("| # | Name | Mark Type | Rows | Cols |")
        self._w("|---|------|-----------|------|------|")
        for i, ws in enumerate(self.a.worksheets, 1):
            rows_short = truncate(ws['rows'], 50)
            cols_short = truncate(ws['cols'], 50)
            self._w(f"| {i} | **{ws['name']}** | {ws['mark_class']} | {rows_short} | {cols_short} |")
        self._w("")

        # Detailed info
        for i, ws in enumerate(self.a.worksheets, 1):
            self._w(f"### 6.{i} {ws['name']}")
            self._w(f"- **Mark Type:** {ws['mark_class'] or 'Automatic'}")
            if ws['rows']:
                self._w(f"- **Rows:** `{ws['rows']}`")
            if ws['cols']:
                self._w(f"- **Cols:** `{ws['cols']}`")

            if ws['filters']:
                self._w("- **Filters:**")
                for f in ws['filters']:
                    vals = ""
                    if f['values']:
                        vals = f" values={f['values'][:5]}"
                    self._w(f"  - `{f['column']}` (class={f['class']}){vals}")

            if ws['encodings']:
                self._w("- **Encodings:**")
                for e in ws['encodings']:
                    parts = [f"{k}={v}" for k, v in e.items() if v]
                    self._w(f"  - {', '.join(parts)}")

            if ws['sorts']:
                self._w("- **Sorts:**")
                for s in ws['sorts']:
                    self._w(f"  - `{s['column']}` {s['direction']} (using: {s['using']})")

            if ws['tooltip']:
                self._w(f"- **Tooltip:** {truncate(ws['tooltip'], 200)}")

            if ws['style_rules']:
                self._w("- **Styles:**")
                for sr in ws['style_rules']:
                    self._w(f"  - {sr['element']}: {sr['formats']}")

            self._wn("")

    def _section_dashboards(self):
        self._w("---")
        self._w("## 7. Dashboards & Layout")
        self._w("")

        if not self.a.dashboards:
            self._wn("*No dashboards found.*")
            return

        for i, db in enumerate(self.a.dashboards, 1):
            self._w(f"### 7.{i} {db['name']}")
            sz = db['size']
            if sz:
                self._w(f"- **Size:** {sz.get('maxwidth', '?')} x {sz.get('maxheight', '?')} px")
                self._w(f"- **Min Size:** {sz.get('minwidth', '?')} x {sz.get('minheight', '?')} px")
            self._w("")

            # Zones - organize by type
            worksheet_zones = []
            image_zones = []
            text_zones = []
            param_zones = []
            layout_zones = []
            other_zones = []

            for z in db['zones']:
                if not z['w'] or not z['h']:
                    continue
                zt = z['type']
                if z['name'] and zt not in ('text', 'bitmap', 'paramctrl', 'layout-flow', 'empty'):
                    worksheet_zones.append(z)
                elif zt == 'bitmap':
                    image_zones.append(z)
                elif zt == 'text' and z.get('text_content'):
                    text_zones.append(z)
                elif 'param' in zt:
                    param_zones.append(z)
                elif zt in ('layout-flow', 'empty'):
                    layout_zones.append(z)
                else:
                    other_zones.append(z)

            # Worksheet placements
            if worksheet_zones:
                self._w("#### Worksheet Placements")
                self._w("| Worksheet | Position (x,y) | Size (w x h) |")
                self._w("|-----------|---------------|--------------|")
                for z in worksheet_zones:
                    self._w(f"| **{z['name']}** | ({z['x']}, {z['y']}) | {z['w']} x {z['h']} |")
                self._w("")

            # Image placements
            if image_zones:
                self._w("#### Image Placements")
                self._w("| Image | Position (x,y) | Size (w x h) |")
                self._w("|-------|---------------|--------------|")
                for z in image_zones:
                    self._w(f"| `{z['param']}` | ({z['x']}, {z['y']}) | {z['w']} x {z['h']} |")
                self._w("")

            # Parameter controls
            if param_zones:
                self._w("#### Parameter Controls")
                for z in param_zones:
                    self._w(f"- **{z['param']}** at ({z['x']}, {z['y']}) size {z['w']}x{z['h']}")
                self._w("")

            # Layout structure
            if layout_zones:
                self._w("#### Layout Structure")
                self._w(f"*{len(layout_zones)} layout zones (flow containers and spacers)*")
                self._w("")
                flow_zones = [z for z in layout_zones if z['type'] == 'layout-flow']
                if flow_zones:
                    self._w("| Direction | Position (x,y) | Size (w x h) |")
                    self._w("|-----------|---------------|--------------|")
                    for z in flow_zones:
                        self._w(f"| {z['param']} | ({z['x']}, {z['y']}) | {z['w']} x {z['h']} |")
                self._w("")

    def _section_dashboard_text(self):
        self._w("---")
        self._w("## 8. Dashboard Text Content")
        self._w("")

        found = False
        for db in self.a.dashboards:
            if db['text_elements']:
                found = True
                self._w(f"### {db['name']}")
                self._w("")
                for te in db['text_elements']:
                    style_parts = []
                    for k, v in te['style'].items():
                        style_parts.append(f"{k}={v}")
                    style_str = ", ".join(style_parts) if style_parts else "default"
                    text = te['text'].strip()
                    if text:
                        self._w(f"**[{style_str}]**")
                        self._w(f"> {text}")
                        self._w("")

        if not found:
            self._wn("*No text elements found in dashboards.*")

    def _section_stories(self):
        self._w("---")
        self._w("## 9. Stories")
        self._w("")
        if not self.a.stories:
            self._wn("*No stories found.*")
            return
        for story in self.a.stories:
            self._w(f"### {story['name']}")
            for pt in story['points']:
                self._w(f"- **{pt['caption']}** -> Sheet: {pt['captured_sheet']}")
            self._w("")

    def _section_actions(self):
        self._w("---")
        self._w("## 10. Actions & Interactivity")
        self._w("")
        if not self.a.actions:
            self._wn("*No actions found.*")
            return
        for action in self.a.actions:
            self._w(f"### {action['name']}")
            if action['activation']:
                self._w(f"- **Activation:** {action['activation']}")
            if action['command']:
                self._w(f"- **Command:** `{action['command']}`")
            if action['sources']:
                for src in action['sources']:
                    if isinstance(src, dict):
                        parts = [f"{k}={v}" for k, v in src.items() if v]
                        self._w(f"- **Source:** {', '.join(parts)}")
                    else:
                        self._w(f"- **Source:** {src}")
            if action['targets']:
                self._w(f"- **Targets:** {', '.join(str(t) for t in action['targets'])}")
            if action['command_params']:
                self._w("- **Command Parameters:**")
                for k, v in action['command_params'].items():
                    self._w(f"  - `{k}`: {truncate(v, 150)}")
            if action['links']:
                self._w("- **Field Links:**")
                for l in action['links']:
                    caption = l.get('caption', '')
                    expr = l.get('expression', '')
                    sf = l.get('source_field', '')
                    tf = l.get('target_field', '')
                    if caption:
                        self._w(f"  - **{caption}**")
                    if sf or tf:
                        self._w(f"  - `{sf}` -> `{tf}`")
                    if expr:
                        self._w(f"  - Expression: `{truncate(expr, 150)}`")
            if action['excluded_sheets']:
                self._w(f"- **Excluded Sheets ({len(action['excluded_sheets'])}):** {', '.join(action['excluded_sheets'][:10])}")
                if len(action['excluded_sheets']) > 10:
                    self._w(f"  ... and {len(action['excluded_sheets']) - 10} more")
            self._w("")

    def _section_images(self):
        self._w("---")
        self._w("## 11. Images & Assets")
        self._w("")
        if not self.a.images:
            self._wn("*No images found in dashboard.*")
            return
        self._w("| # | Image Path | Position (x,y) | Size (w x h) |")
        self._w("|---|-----------|---------------|--------------|")
        for i, img in enumerate(self.a.images, 1):
            self._w(f"| {i} | `{img['path']}` | ({img['x']}, {img['y']}) | {img['w']} x {img['h']} |")
        self._wn("")

    def _section_extracted_files(self):
        self._w("---")
        self._w("## 12. Extracted Files")
        self._w("")
        if not self.a.extracted_files:
            self._wn("*No extracted files (source was .twb, not .twbx).*")
            return

        self._w("| File | Size | Type |")
        self._w("|------|------|------|")
        for f in sorted(self.a.extracted_files, key=lambda x: x['path']):
            self._w(f"| `{f['path']}` | {f['size_human']} | {f['ext']} |")
        self._wn("")

    def _section_folder_context(self):
        self._w("---")
        self._w("## 13. Folder Context (Other Project Files)")
        self._w("")
        if not self.folder_context:
            self._wn("*No folder context available.*")
            return

        self._w("| File | Size | Type |")
        self._w("|------|------|------|")
        for f in self.folder_context:
            self._w(f"| `{f['name']}` | {f['size_human']} | {f['ext']} |")
        self._wn("")

    def _section_csv_analysis(self):
        self._w("---")
        self._w("## 14. CSV/Data File Analysis")
        self._w("")
        if not self.folder_context:
            self._wn("*No folder context for CSV analysis.*")
            return

        csv_files = [f for f in self.folder_context if f['ext'] in ('.csv', '.xlsx', '.xls')]
        if not csv_files:
            self._wn("*No CSV/Excel files found in project folder.*")
            return

        for cf in csv_files:
            self._w(f"### {cf['name']}")
            self._w(f"- **Size:** {cf['size_human']}")
            full_path = cf.get('full_path', '')
            if full_path and cf['ext'] == '.csv':
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='replace') as fh:
                        lines = fh.readlines()
                    self._w(f"- **Total Lines:** {len(lines)}")
                    if lines:
                        # Check if first line is header
                        first = lines[0].strip()
                        self._w(f"- **Header/First Line:** `{first}`")
                        # Show first 5 data lines
                        self._w("- **Sample Data:**")
                        self._w("```")
                        for line in lines[:6]:
                            self._w(line.rstrip())
                        if len(lines) > 6:
                            self._w(f"... ({len(lines) - 6} more lines)")
                        self._w("```")
                except Exception as e:
                    self._w(f"- *Error reading: {e}*")
            self._w("")

    def _section_recreation_checklist(self):
        self._w("---")
        self._w("## 15. Recreation Checklist")
        self._w("")
        self._w("To recreate this project from scratch:")
        self._w("")

        step = 1
        if self.a.datasources:
            conns = []
            for ds in self.a.datasources:
                for c in ds['connections']:
                    conns.append(f"`{c['class']}` -> `{c.get('server', '') or c.get('filename', '')}`")
            if conns:
                self._w(f"{step}. **Set up data connections:** {', '.join(set(conns))}")
                step += 1
            for ds in self.a.datasources:
                if ds['custom_sql']:
                    self._w(f"{step}. **Create Custom SQL** for datasource `{ds['caption']}` (see Section 2)")
                    step += 1

        if self.a.parameters:
            self._w(f"{step}. **Create {len(self.a.parameters)} parameters** (see Section 4)")
            step += 1

        if self.a.color_palettes:
            self._w(f"{step}. **Import {len(self.a.color_palettes)} custom color palettes** (see Section 3)")
            step += 1

        if self.a.calculated_fields:
            self._w(f"{step}. **Create {len(self.a.calculated_fields)} calculated fields** (see Section 5)")
            step += 1

        if self.a.worksheets:
            self._w(f"{step}. **Build {len(self.a.worksheets)} worksheets** (see Section 6)")
            step += 1

        if self.a.images:
            self._w(f"{step}. **Import {len(self.a.images)} images/assets** (see Section 11)")
            step += 1

        if self.a.dashboards:
            self._w(f"{step}. **Assemble {len(self.a.dashboards)} dashboard(s)** following layout (see Section 7)")
            step += 1

        if self.a.actions:
            self._w(f"{step}. **Configure {len(self.a.actions)} actions** (see Section 10)")
            step += 1

        if self.a.stories:
            self._w(f"{step}. **Build {len(self.a.stories)} story/stories** (see Section 9)")
            step += 1

        self._w(f"{step}. **Add dashboard text content** (see Section 8)")
        step += 1
        self._w(f"{step}. **Test parameter interactivity and zone visibility**")
        self._wn("")

    def _footer(self):
        self._w("---")
        self._w(f"*Generated by Tableau Analyzer on {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
        self._w(f"*Source: `{os.path.basename(self.source_path)}`*")


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def analyze_single(twbx_path, output_path=None, extract_to=None):
    """Analyze a single .twbx or .twb file."""
    source_path = os.path.abspath(twbx_path)
    ext = os.path.splitext(source_path)[1].lower()

    safe_print(f"\n{'='*60}")
    safe_print(f"  Analyzing: {os.path.basename(source_path)}")
    safe_print(f"{'='*60}")

    extract_dir = None
    twb_path = None

    if ext == '.twbx':
        # Extract the zip
        extract_dir = extract_to or tempfile.mkdtemp(prefix='tableau_analysis_')
        safe_print(f"  Extracting to: {extract_dir}")
        try:
            with zipfile.ZipFile(source_path, 'r') as zf:
                zf.extractall(extract_dir)
        except zipfile.BadZipFile:
            safe_print(f"  ERROR: Not a valid zip/twbx file: {source_path}")
            return None

        # Find the .twb inside
        for root_dir, dirs, files in os.walk(extract_dir):
            for f in files:
                if f.lower().endswith('.twb'):
                    twb_path = os.path.join(root_dir, f)
                    break
            if twb_path:
                break

        if not twb_path:
            safe_print(f"  ERROR: No .twb found inside {source_path}")
            return None

    elif ext == '.twb':
        twb_path = source_path
    else:
        safe_print(f"  ERROR: Unsupported file type: {ext}")
        return None

    safe_print(f"  Parsing: {os.path.basename(twb_path)} ...")

    # Parse and analyze
    analyzer = TableauAnalyzer(twb_path, extract_dir, source_path)
    analyzer.analyze()

    safe_print(f"  Found: {len(analyzer.worksheets)} worksheets, "
               f"{len(analyzer.dashboards)} dashboards, "
               f"{len(analyzer.calculated_fields)} calc fields, "
               f"{len(analyzer.parameters)} parameters")

    # Gather folder context
    folder = os.path.dirname(source_path)
    folder_context = []
    try:
        for item in os.listdir(folder):
            full = os.path.join(folder, item)
            if os.path.isfile(full) and full != source_path:
                size = os.path.getsize(full)
                folder_context.append({
                    'name': item,
                    'full_path': full,
                    'size': size,
                    'size_human': format_size(size),
                    'ext': os.path.splitext(item)[1].lower(),
                })
        # Also scan subdirectories (1 level deep)
        for item in os.listdir(folder):
            sub = os.path.join(folder, item)
            if os.path.isdir(sub):
                for sub_item in os.listdir(sub):
                    sub_full = os.path.join(sub, sub_item)
                    if os.path.isfile(sub_full):
                        size = os.path.getsize(sub_full)
                        folder_context.append({
                            'name': f"{item}/{sub_item}",
                            'full_path': sub_full,
                            'size': size,
                            'size_human': format_size(size),
                            'ext': os.path.splitext(sub_item)[1].lower(),
                        })
    except PermissionError:
        pass

    # Generate report
    safe_print(f"  Generating report ...")
    report = ReportGenerator(analyzer, source_path, folder_context)
    markdown = report.generate()

    # Determine output path
    if not output_path:
        base = os.path.splitext(os.path.basename(source_path))[0]
        # Clean filename
        base = re.sub(r'[^\w\s-]', '', base).strip()
        output_path = os.path.join(folder, f"{base}_DEEP_ANALYSIS.md")

    # Write output
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(markdown)

    safe_print(f"  Output: {output_path}")
    safe_print(f"  Size: {format_size(os.path.getsize(output_path))}")

    # Clean up temp extract if not user-specified
    if extract_dir and not extract_to and extract_dir.startswith(tempfile.gettempdir()):
        shutil.rmtree(extract_dir, ignore_errors=True)

    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Tableau Workbook Deep Analyzer - Extracts every detail for AI recreation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""
        Examples:
          python tableau_analyzer.py "workbook.twbx"
          python tableau_analyzer.py "workbook.twbx" --output "analysis.md"
          python tableau_analyzer.py "workbook.twbx" --extract-to "./extracted"
          python tableau_analyzer.py "./project_folder"   (all .twbx/.twb files)
        """)
    )
    parser.add_argument('path', help='Path to .twbx, .twb file, or folder containing them')
    parser.add_argument('--output', '-o', help='Output markdown file path (default: auto-named next to source)')
    parser.add_argument('--extract-to', '-e', help='Directory to extract .twbx contents to (default: temp)')
    parser.add_argument('--all', '-a', action='store_true', help='Analyze ALL .twbx/.twb files in folder')

    args = parser.parse_args()
    path = os.path.abspath(args.path)

    safe_print("")
    safe_print("  ================================================")
    safe_print("    Tableau Workbook Deep Analyzer v1.0")
    safe_print("    Complete Project Blueprint Generator")
    safe_print("  ================================================")
    safe_print("")

    if os.path.isdir(path):
        # Analyze all Tableau files in the folder
        files = []
        for f in os.listdir(path):
            ext = os.path.splitext(f)[1].lower()
            if ext in ('.twbx', '.twb'):
                files.append(os.path.join(path, f))

        if not files:
            safe_print(f"No .twbx or .twb files found in: {path}")
            sys.exit(1)

        if not args.all and len(files) > 1:
            safe_print(f"Found {len(files)} Tableau files in folder:")
            for i, f in enumerate(files, 1):
                safe_print(f"  {i}. {os.path.basename(f)}")
            safe_print(f"\nUse --all to analyze all, or specify a single file.")

            try:
                choice = input(f"\nEnter number (1-{len(files)}) or 'all': ").strip()
                if choice.lower() == 'all':
                    pass  # analyze all
                else:
                    idx = int(choice) - 1
                    files = [files[idx]]
            except (ValueError, IndexError, EOFError):
                safe_print("Invalid choice.")
                sys.exit(1)

        outputs = []
        for f in files:
            result = analyze_single(f, extract_to=args.extract_to)
            if result:
                outputs.append(result)

        safe_print(f"\n{'='*60}")
        safe_print(f"  Done! Analyzed {len(outputs)}/{len(files)} files.")
        for o in outputs:
            safe_print(f"  -> {o}")
        safe_print(f"{'='*60}")

    elif os.path.isfile(path):
        result = analyze_single(path, output_path=args.output, extract_to=args.extract_to)
        if result:
            safe_print(f"\n  Done! Analysis saved to: {result}")
        else:
            safe_print("\n  Analysis failed.")
            sys.exit(1)
    else:
        safe_print(f"Path not found: {path}")
        sys.exit(1)


if __name__ == '__main__':
    main()
