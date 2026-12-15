"""Hooks do Behave para gerenciamento do ciclo de vida do WebDriver, sessão e relatórios."""

import os
import re
import time
from datetime import datetime

from src.config.settings import DEFAULT_BROWSER, GENERATE_REPORTS, HEADLESS
from src.drivers.driver_factory import create_driver, reset_window_size
from src.pages.login_page import LoginPage
from src.pages.open_account_page import OpenAccountPage
from src.pages.overview_page import OverviewPage
from src.pages.register_page import RegisterPage
from src.pages.transfer_page import TransferPage
from src.pages.update_contact_page import UpdateContactPage
from src.utils.report_generator import build_html_report, generate_pdf_from_html


def _parse_bool(value: str | None) -> bool | None:
    if value is None:
        return None
    return value.strip().lower() in ("1", "true", "yes", "sim")


def _status_name(status_obj) -> str:
    return getattr(status_obj, "name", str(status_obj)).lower()


def _extract_priority(tags: list[str]) -> str:
    lower_tags = {t.lower() for t in tags}
    if "tier1" in lower_tags:
        return "Tier1"
    if "tier2" in lower_tags:
        return "Tier2"
    if "tier3" in lower_tags:
        return "Tier3"
    return "Não definida"


def _resolve_test_type(scenarios: list[dict]) -> str:
    """Determina o tipo de teste executado com base nos Tiers presentes na execução."""
    tiers = sorted(
        {s.get("priority", "") for s in scenarios if s.get("priority") in ("Tier1", "Tier2", "Tier3")}
    )
    mapping = {
        ("Tier1",): "SmokeTest_Tier1",
        ("Tier2",): "SmokeSecundario_Tier2",
        ("Tier3",): "Regressao_Tier3",
        ("Tier1", "Tier2"): "SmokeTest_Tier1_Tier2",
        ("Tier1", "Tier2", "Tier3"): "RegressaoCompleta_Tier1_Tier2_Tier3",
    }
    if tuple(tiers) in mapping:
        return mapping[tuple(tiers)]
    if tiers:
        return "_".join(tiers)
    return "TesteAutomatizado"


def _resolve_feature_single(feature_name: str, tags: list[str]) -> tuple[str, str]:
    """Retorna (slug_arquivo, titulo_exibicao) para uma única feature."""
    fname_lower = (feature_name or "").lower()
    lower_tags = {t.lower() for t in tags}
    if "login" in lower_tags or "login" in fname_lower:
        return "Login", "Login de Usuário"
    if "registro" in lower_tags or "registro" in fname_lower:
        return "RegistroDeUsuario", "Registro de Usuário"
    if "transferencia" in lower_tags or "transferência" in fname_lower or "transferencia" in fname_lower:
        return "TransferenciaDeFundos", "Transferência de Fundos"
    slug = re.sub(r"[^a-zA-Z0-9]+", "", feature_name or "Suite") or "Suite"
    return slug, feature_name or "Suíte de Testes"


def _save_full_page_screenshot(driver, filepath: str, headless: bool | None) -> None:
    """Ajusta a janela para a dimensão total do documento e salva o screenshot completo."""
    width = driver.execute_script(
        "return Math.max(document.body.scrollWidth, document.documentElement.scrollWidth, 1920);"
    )
    height = driver.execute_script(
        "return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight, 1080);"
    )
    driver.set_window_size(int(width), int(height))
    driver.save_screenshot(filepath)
    reset_window_size(driver, headless)


def before_all(context):
    browser = context.config.userdata.get("browser") or DEFAULT_BROWSER
    parsed_headless = _parse_bool(context.config.userdata.get("headless"))
    headless = HEADLESS if parsed_headless is None else parsed_headless
    parsed_report = _parse_bool(context.config.userdata.get("report"))
    generate_reports = GENERATE_REPORTS if parsed_report is None else parsed_report

    context.browser_name = browser
    context.headless = headless
    context.generate_reports = generate_reports
    context.run_started_at = time.time()
    now = datetime.now()
    context.executed_at_str = now.strftime("%d/%m/%Y %H:%M:%S")
    context.run_timestamp_str = now.strftime("%d%m%Y%H%M")
    context.report_scenarios = []

    context.driver = create_driver(browser_name=browser, headless=headless)
    context.existing_user = None


def before_scenario(context, scenario):
    context.driver.delete_all_cookies()
    context.register_page = RegisterPage(context.driver)
    context.login_page = LoginPage(context.driver)
    context.update_contact_page = UpdateContactPage(context.driver)
    context.transfer_page = TransferPage(context.driver)
    context.overview_page = OverviewPage(context.driver)
    context.open_account_page = OpenAccountPage(context.driver)
    context.submitted_data = {}
    context.created_username = None
    context.created_password = None


def after_scenario(context, scenario):
    status_str = _status_name(scenario.status)
    feature_name = getattr(getattr(scenario, "feature", None), "name", "")
    combined_tags = list(scenario.tags) + list(getattr(getattr(scenario, "feature", None), "tags", []))
    feature_slug, feature_display = _resolve_feature_single(feature_name, combined_tags)
    screenshot_path = None

    if getattr(context, "generate_reports", False) and status_str in ("passed", "failed"):
        timestamp_str = getattr(
            context, "run_timestamp_str", datetime.now().strftime("%d%m%Y%H%M")
        )
        temp_screenshot_dir = os.path.join(
            "screenshots", f"{timestamp_str}_Automacao", f"{timestamp_str}_{feature_slug}"
        )
        os.makedirs(temp_screenshot_dir, exist_ok=True)
        idx = len(context.report_scenarios) + 1
        safe_name = re.sub(r"[^a-zA-Z0-9_-]+", "_", scenario.name)[:75]
        screenshot_path = os.path.join(temp_screenshot_dir, f"{idx:02d}_{safe_name}.png")
        _save_full_page_screenshot(
            context.driver,
            screenshot_path,
            getattr(context, "headless", None),
        )

    steps_data = []
    for step in scenario.steps:
        steps_data.append(
            {
                "keyword": step.keyword,
                "name": step.name,
                "status": _status_name(step.status),
                "duration": getattr(step, "duration", 0.0) or 0.0,
                "error_message": getattr(step, "error_message", None),
            }
        )

    context.report_scenarios.append(
        {
            "name": scenario.name,
            "feature_name": feature_name,
            "feature_slug": feature_slug,
            "feature_display": feature_display,
            "tags": combined_tags,
            "priority": _extract_priority(list(scenario.tags)),
            "status": status_str,
            "duration": getattr(scenario, "duration", 0.0) or 0.0,
            "steps": steps_data,
            "screenshot_path": screenshot_path,
        }
    )

    try:
        context.register_page.logout_if_logged_in()
    except Exception:
        pass


def after_all(context):
    try:
        if getattr(context, "generate_reports", False) and getattr(context, "report_scenarios", None):
            timestamp_str = getattr(
                context, "run_timestamp_str", datetime.now().strftime("%d%m%Y%H%M")
            )
            root_report_dir = os.path.join("reports", f"{timestamp_str}_Automacao")
            os.makedirs(root_report_dir, exist_ok=True)

            # Agrupa cenários por feature preservando a ordem de execução
            grouped: dict[tuple[str, str], list[dict]] = {}
            for sc in context.report_scenarios:
                key = (sc["feature_slug"], sc["feature_display"])
                grouped.setdefault(key, []).append(sc)

            print(f"\nRelatórios gerados na pasta principal: {root_report_dir}")
            for (feature_slug, feature_display), feature_scenarios in grouped.items():
                test_type = _resolve_test_type(feature_scenarios)
                feature_folder_name = f"{timestamp_str}_{feature_slug}_{test_type}"
                feature_dir = os.path.join(root_report_dir, feature_folder_name)
                os.makedirs(feature_dir, exist_ok=True)

                # Alinha o diretório de screenshots com a mesma hierarquia da pasta reports
                target_screenshot_dir = os.path.join(
                    "screenshots", f"{timestamp_str}_Automacao", feature_folder_name
                )
                temp_screenshot_dir = os.path.join(
                    "screenshots", f"{timestamp_str}_Automacao", f"{timestamp_str}_{feature_slug}"
                )
                for sc in feature_scenarios:
                    old_path = sc.get("screenshot_path")
                    if old_path and os.path.exists(old_path):
                        os.makedirs(target_screenshot_dir, exist_ok=True)
                        new_path = os.path.join(target_screenshot_dir, os.path.basename(old_path))
                        os.replace(old_path, new_path)
                        sc["screenshot_path"] = new_path
                if os.path.isdir(temp_screenshot_dir) and not os.listdir(temp_screenshot_dir):
                    os.rmdir(temp_screenshot_dir)

                summary = {
                    "executed_at": getattr(context, "executed_at_str", ""),
                    "browser": getattr(context, "browser_name", DEFAULT_BROWSER),
                    "feature_display": feature_display,
                    "total_duration": sum(sc["duration"] for sc in feature_scenarios),
                }
                html_path = os.path.join(feature_dir, f"{feature_folder_name}.html")
                pdf_path = os.path.join(feature_dir, f"{feature_folder_name}.pdf")
                build_html_report(summary, feature_scenarios, html_path)
                generate_pdf_from_html(html_path, pdf_path, driver=getattr(context, "driver", None))
                print(f"- [{feature_display}] HTML: {html_path} | PDF: {pdf_path}")
    finally:
        if getattr(context, "driver", None):
            context.driver.quit()
