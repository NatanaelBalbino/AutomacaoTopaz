"""Gerador de relatórios HTML e PDF para os resultados de execução do Behave."""

import base64
import html
import os
from pathlib import Path

from src.drivers.driver_factory import create_driver


def _encode_image_base64(image_path: str | None) -> str | None:
    if not image_path or not os.path.exists(image_path):
        return None
    with open(image_path, "rb") as img_file:
        encoded = base64.b64encode(img_file.read()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def _status_badge(status: str) -> str:
    normalized = status.lower()
    if normalized == "passed":
        return '<span class="badge badge-pass">PASSOU</span>'
    if normalized == "failed":
        return '<span class="badge badge-fail">FALHOU</span>'
    return f'<span class="badge badge-skip">{html.escape(status.upper())}</span>'


def _priority_badge(priority: str) -> str:
    normalized = (priority or "").strip().lower()
    if normalized == "tier1":
        return '<span class="priority-badge priority-tier1">TIER 1 • SMOKE CRÍTICO</span>'
    if normalized == "tier2":
        return '<span class="priority-badge priority-tier2">TIER 2 • SMOKE SECUNDÁRIO / REGRESSÃO</span>'
    if normalized == "tier3":
        return '<span class="priority-badge priority-tier3">TIER 3 • REGRESSÃO COMPLETA</span>'
    return f'<span class="priority-badge priority-other">{html.escape(priority or "N/A")}</span>'


def _build_priority_summary_html(scenarios: list[dict]) -> str:
    tiers = [
        ("Tier1", "Tier 1 — Smoke Crítico", "priority-tier1"),
        ("Tier2", "Tier 2 — Smoke Secundário / Regressão", "priority-tier2"),
        ("Tier3", "Tier 3 — Regressão Completa", "priority-tier3"),
    ]
    cards = []
    for tier_key, tier_title, css_class in tiers:
        items = [s for s in scenarios if s.get("priority") == tier_key]
        total_t = len(items)
        pass_t = sum(1 for s in items if s["status"] == "passed")
        fail_t = sum(1 for s in items if s["status"] == "failed")
        cards.append(
            f"""
            <div class="tier-card {css_class}-card">
                <div class="tier-card-title">{html.escape(tier_title)}</div>
                <div class="tier-card-stats">
                    <span>Executados: <strong>{total_t}</strong></span>
                    <span class="value-pass">Passaram: <strong>{pass_t}</strong></span>
                    <span class="value-fail">Falharam: <strong>{fail_t}</strong></span>
                </div>
            </div>
            """
        )
    return f'<div class="tier-grid">{"".join(cards)}</div>'


def _build_index_table_html(scenarios: list[dict]) -> str:
    rows = []
    for idx, sc in enumerate(scenarios, start=1):
        anchor_id = f"cenario{idx}"
        rows.append(
            f"""
            <tr>
                <td class="idx-col">#{idx}</td>
                <td><a class="index-link" href="#{anchor_id}">{html.escape(sc['name'])}</a></td>
                <td class="idx-prio">{_priority_badge(sc.get('priority', ''))}</td>
                <td class="idx-status">{_status_badge(sc['status'])}</td>
                <td class="idx-time">{sc['duration']:.2f}s</td>
            </tr>
            """
        )
    return f"""
    <section class="index-card">
        <h2 id="index"><a name="index"></a>Índice de Cenários Executados</h2>
        <table class="index-table">
            <thead>
                <tr>
                    <th>#</th>
                    <th>Cenário (clique para ir à evidência)</th>
                    <th>Prioridade</th>
                    <th>Status</th>
                    <th>Duração</th>
                </tr>
            </thead>
            <tbody>
                {''.join(rows)}
            </tbody>
        </table>
    </section>
    """


def build_html_report(summary: dict, scenarios: list[dict], output_path: str) -> str:
    """Gera um relatório HTML completo e portável com resumo, steps e screenshots."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    total = len(scenarios)
    passed = sum(1 for s in scenarios if s["status"] == "passed")
    failed = sum(1 for s in scenarios if s["status"] == "failed")
    skipped = total - passed - failed
    pass_rate = f"{(passed / total * 100):.1f}%" if total else "0.0%"

    scenario_blocks: list[str] = []
    for idx, sc in enumerate(scenarios, start=1):
        tags_html = " ".join(
            f'<span class="tag">@{html.escape(t)}</span>' for t in sc.get("tags", [])
        )
        steps_rows = []
        for step in sc.get("steps", []):
            err_html = ""
            if step.get("error_message"):
                err_html = (
                    f'<pre class="error-box">{html.escape(step["error_message"])}</pre>'
                )
            steps_rows.append(
                f"""
                <tr>
                    <td class="step-status">{_status_badge(step["status"])}</td>
                    <td><strong>{html.escape(step["keyword"])}</strong> {html.escape(step["name"])}{err_html}</td>
                    <td class="step-time">{step["duration"]:.2f}s</td>
                </tr>
                """
            )

        screenshot_html = ""
        img_data = _encode_image_base64(sc.get("screenshot_path"))
        if img_data:
            screenshot_html = f"""
            <div class="screenshot-block">
                <div class="screenshot-title">Evidência (Screenshot):</div>
                <img src="{img_data}" alt="Screenshot de {html.escape(sc['name'])}" />
            </div>
            """

        scenario_blocks.append(
            f"""
            <section class="scenario-card status-{html.escape(sc['status'])}">
                <div class="scenario-header">
                    <div>
                        <div class="priority-focus">{_priority_badge(sc.get('priority', ''))}</div>
                        <h2 id="cenario{idx}" class="scenario-heading"><a name="cenario{idx}"></a><span class="scenario-index">#{idx}</span><span class="scenario-name">{html.escape(sc['name'])}</span></h2>
                        <div class="tags-row">{tags_html}</div>
                    </div>
                    <div class="scenario-meta">
                        {_status_badge(sc['status'])}
                        <span class="duration">{sc['duration']:.2f}s</span>
                        <a class="back-to-top" href="#index">↑ Índice</a>
                    </div>
                </div>
                <table class="steps-table">
                    <tbody>
                        {''.join(steps_rows)}
                    </tbody>
                </table>
                {screenshot_html}
            </section>
            """
        )

    feature_title = summary.get("feature_display") or "Suíte de Testes"
    html_content = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Relatório de Testes Automatizados — {html.escape(feature_title)} (ParaBank)</title>
    <style>
        * {{ box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
            margin: 0;
            padding: 24px;
            background: #f4f6f9;
            color: #1f2937;
        }}
        .container {{
            max-width: 1120px;
            margin: 0 auto;
        }}
        header {{
            background: #111827;
            color: #ffffff;
            padding: 20px 24px;
            border-radius: 10px;
            margin-bottom: 20px;
        }}
        header h1 {{
            margin: 0 0 6px 0;
            font-size: 22px;
        }}
        header p {{
            margin: 0;
            font-size: 13px;
            color: #d1d5db;
        }}
        .summary-grid {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 12px;
            margin-bottom: 24px;
        }}
        .summary-card {{
            background: #ffffff;
            border-radius: 8px;
            padding: 14px 16px;
            border: 1px solid #e5e7eb;
            text-align: center;
        }}
        .summary-card .label {{
            font-size: 12px;
            color: #6b7280;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }}
        .summary-card .value {{
            font-size: 24px;
            font-weight: 700;
            margin-top: 4px;
        }}
        .value-pass {{ color: #15803d; }}
        .value-fail {{ color: #b91c1c; }}
        .scenario-card {{
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-left: 5px solid #9ca3af;
            border-radius: 8px;
            margin-bottom: 16px;
            padding: 16px;
            page-break-inside: avoid;
        }}
        .scenario-card.status-passed {{ border-left-color: #16a34a; }}
        .scenario-card.status-failed {{ border-left-color: #dc2626; }}
        .scenario-header {{
            display: flex;
            justify-content: space-between;
            align-items: flex-start;
            gap: 12px;
            margin-bottom: 12px;
        }}
        .scenario-index {{
            font-weight: 700;
            color: #6b7280;
            margin-right: 6px;
        }}
        .scenario-heading {{
            margin: 0;
            font-size: 16px;
            font-weight: 600;
            line-height: 1.35;
        }}
        .scenario-name {{
            font-size: 16px;
            font-weight: 600;
        }}
        .tags-row {{
            margin-top: 4px;
        }}
        .tag {{
            display: inline-block;
            background: #eff6ff;
            color: #1d4ed8;
            font-size: 11px;
            padding: 2px 6px;
            border-radius: 4px;
            margin-right: 4px;
        }}
        .scenario-meta {{
            display: flex;
            align-items: center;
            gap: 8px;
            white-space: nowrap;
        }}
        .duration {{
            font-size: 12px;
            color: #6b7280;
        }}
        .badge {{
            display: inline-block;
            font-size: 11px;
            font-weight: 700;
            padding: 3px 8px;
            border-radius: 999px;
        }}
        .badge-pass {{ background: #dcfce7; color: #166534; }}
        .badge-fail {{ background: #fee2e2; color: #991b1b; }}
        .badge-skip {{ background: #f3f4f6; color: #4b5563; }}
        .priority-focus {{
            margin-bottom: 6px;
        }}
        .priority-badge {{
            display: inline-block;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 0.04em;
            padding: 4px 10px;
            border-radius: 6px;
            text-transform: uppercase;
        }}
        .priority-tier1 {{ background: #fef2f2; color: #b91c1c; border: 1px solid #fca5a5; }}
        .priority-tier2 {{ background: #fffbeb; color: #b45309; border: 1px solid #fcd34d; }}
        .priority-tier3 {{ background: #eef2ff; color: #3730a3; border: 1px solid #c7d2fe; }}
        .priority-other {{ background: #f3f4f6; color: #374151; border: 1px solid #d1d5db; }}
        .tier-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin-bottom: 24px;
        }}
        .tier-card {{
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            padding: 12px 14px;
        }}
        .priority-tier1-card {{ border-top: 4px solid #dc2626; }}
        .priority-tier2-card {{ border-top: 4px solid #d97706; }}
        .priority-tier3-card {{ border-top: 4px solid #4f46e5; }}
        .tier-card-title {{
            font-size: 13px;
            font-weight: 700;
            margin-bottom: 6px;
            color: #111827;
        }}
        .tier-card-stats {{
            display: flex;
            justify-content: space-between;
            font-size: 12px;
            color: #4b5563;
        }}
        .index-card {{
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            padding: 16px;
            margin-bottom: 24px;
        }}
        .index-card h2 {{
            margin: 0 0 12px 0;
            font-size: 16px;
            color: #111827;
        }}
        .index-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }}
        .index-table th {{
            text-align: left;
            padding: 8px;
            border-bottom: 2px solid #e5e7eb;
            color: #4b5563;
            font-size: 12px;
            text-transform: uppercase;
        }}
        .index-table td {{
            padding: 8px;
            border-bottom: 1px solid #f3f4f6;
            vertical-align: middle;
        }}
        .idx-col {{ width: 42px; font-weight: 700; color: #6b7280; }}
        .idx-prio {{ width: 230px; }}
        .idx-status {{ width: 92px; }}
        .idx-time {{ width: 70px; text-align: right; color: #6b7280; }}
        .index-link {{
            color: #1d4ed8;
            text-decoration: none;
            font-weight: 600;
        }}
        .index-link:hover {{
            text-decoration: underline;
        }}
        .back-to-top {{
            font-size: 11px;
            color: #2563eb;
            text-decoration: none;
            margin-left: 6px;
        }}
        .back-to-top:hover {{
            text-decoration: underline;
        }}
        .steps-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
        }}
        .steps-table td {{
            padding: 6px 8px;
            border-top: 1px solid #f3f4f6;
            vertical-align: top;
        }}
        .step-status {{ width: 88px; }}
        .step-time {{ width: 64px; text-align: right; color: #6b7280; }}
        .error-box {{
            margin: 6px 0 0 0;
            padding: 8px 10px;
            background: #fef2f2;
            border: 1px solid #fecaca;
            border-radius: 6px;
            color: #991b1b;
            font-size: 12px;
            white-space: pre-wrap;
            word-break: break-word;
        }}
        .screenshot-block {{
            margin-top: 12px;
            padding-top: 10px;
            border-top: 1px dashed #e5e7eb;
        }}
        .screenshot-title {{
            font-size: 12px;
            font-weight: 600;
            color: #4b5563;
            margin-bottom: 6px;
        }}
        .screenshot-block img {{
            max-width: 100%;
            border: 1px solid #d1d5db;
            border-radius: 6px;
        }}
        @media print {{
            body {{ background: #ffffff; padding: 0; }}
            .container {{ max-width: 100%; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Relatório de Testes Automatizados — {html.escape(feature_title)} (ParaBank)</h1>
            <p>
                Execução: {html.escape(summary.get("executed_at", ""))} |
                Browser: {html.escape(summary.get("browser", ""))} |
                Duração Total: {summary.get("total_duration", 0.0):.2f}s
            </p>
        </header>

        <div class="summary-grid">
            <div class="summary-card">
                <div class="label">Total</div>
                <div class="value">{total}</div>
            </div>
            <div class="summary-card">
                <div class="label">Passaram</div>
                <div class="value value-pass">{passed}</div>
            </div>
            <div class="summary-card">
                <div class="label">Falharam</div>
                <div class="value value-fail">{failed}</div>
            </div>
            <div class="summary-card">
                <div class="label">Pulados</div>
                <div class="value">{skipped}</div>
            </div>
            <div class="summary-card">
                <div class="label">Taxa de Sucesso</div>
                <div class="value">{pass_rate}</div>
            </div>
        </div>

        {_build_priority_summary_html(scenarios)}

        {_build_index_table_html(scenarios)}

        {''.join(scenario_blocks)}
    </div>
</body>
</html>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    return output_path


def generate_pdf_from_html(html_path: str, pdf_path: str, driver=None) -> str:
    """Converte o relatório HTML em PDF usando Chromium/Edge CDP Page.printToPDF."""
    os.makedirs(os.path.dirname(pdf_path), exist_ok=True)
    file_uri = Path(html_path).resolve().as_uri()
    pdf_options = {
        "printBackground": True,
        "preferCSSPageSize": True,
        "paperWidth": 8.27,
        "paperHeight": 11.69,
        "marginTop": 0.4,
        "marginBottom": 0.4,
        "marginLeft": 0.4,
        "marginRight": 0.4,
    }

    temp_driver = None
    target_driver = driver
    try:
        if target_driver is None or not hasattr(target_driver, "execute_cdp_cmd"):
            try:
                temp_driver = create_driver(browser_name="chrome", headless=True)
            except Exception:
                temp_driver = create_driver(browser_name="edge", headless=True)
            target_driver = temp_driver

        target_driver.get(file_uri)
        result = target_driver.execute_cdp_cmd("Page.printToPDF", pdf_options)
        pdf_bytes = base64.b64decode(result["data"])
        with open(pdf_path, "wb") as f:
            f.write(pdf_bytes)
        return pdf_path
    except Exception:
        if temp_driver is None and driver is not None:
            # Fallback caso o driver atual (ex.: Chrome/Edge em modo headed) falhe no printToPDF
            try:
                temp_driver = create_driver(browser_name="chrome", headless=True)
            except Exception:
                temp_driver = create_driver(browser_name="edge", headless=True)
            temp_driver.get(file_uri)
            result = temp_driver.execute_cdp_cmd("Page.printToPDF", pdf_options)
            pdf_bytes = base64.b64decode(result["data"])
            with open(pdf_path, "wb") as f:
                f.write(pdf_bytes)
            return pdf_path
        raise
    finally:
        if temp_driver is not None:
            temp_driver.quit()
