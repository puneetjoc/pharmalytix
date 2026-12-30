"""
PharmaDesk — Quantitative Analytical & Formulation Workbench
============================================================
Multi-page Streamlit hub designed for Render (https://pharmadesk.onrender.com).
Palette: Deep Navy (#0B2C52) & Medical Teal (#0D9488 / #2DD4BF).
"""

from __future__ import annotations

import base64
from pathlib import Path
from typing import Dict, List, Optional

import streamlit as st

# ---------------------------------------------------------------------------
# Brand Metadata, Citation & Acknowledgements (PharmaDesk)
# ---------------------------------------------------------------------------
APP_NAME = "PharmaDesk"
APP_SUBTITLE = "Quantitative Analytical & Formulation Workbench for Pharmaceutical Research"
APP_URL = "https://pharmadesk.onrender.com"

DEVELOPER_NAME = "Puneet Joshi"
GUIDE_NAME = "Dr. Rajeshwar Kamal Kant Arya"
COAUTHOR_NAME = "Saksham Verma"

AUTHOR_EMAIL = "puneetjoc@gmail.com"
AUTHOR_LINKEDIN = "https://www.linkedin.com/in/puneetjoc/"

APA_CITATION = (
    "Joshi, P., Arya, R. K. K., & Verma, S. (2026). PharmaDesk: Quantitative Analytical "
    "& Formulation Workbench for Pharmaceutical Research (Version 1.0) [Computer software]. "
    f"{APP_URL}"
)

ACK_TEXT = (
    "With gratitude to Almighty God, we thank the Department of Pharmaceutical Sciences "
    "(KUDOPS), Kumaun University, Bhimtal, and Dr. Rajeshwar Kamal Kant Arya for their "
    "guidance and academic support in developing this tool."
)

COPYRIGHT_LINE = f"© 2026 {APP_NAME} · {DEVELOPER_NAME}, {GUIDE_NAME} & {COAUTHOR_NAME}"

# Crisp Inline SVG Icons (Email & LinkedIn)
EMAIL_SVG_ICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" '
    'fill="none" stroke="#0B2C52" stroke-width="2.1" stroke-linecap="round" '
    'stroke-linejoin="round" style="vertical-align:middle;margin-right:6px;">'
    '<rect x="2" y="4" width="20" height="16" rx="2.5"></rect>'
    '<path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path>'
    "</svg>"
)

LINKEDIN_SVG_ICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" '
    'style="vertical-align:middle;margin-right:6px;">'
    '<rect width="24" height="24" rx="4" fill="#0A66C2"/>'
    '<path fill="#FFFFFF" d="M6.94 8.5a1.56 1.56 0 1 1 0-3.12 1.56 1.56 0 0 1 0 3.12z'
    'M5.56 9.85h2.76V18.5H5.56V9.85zm4.49 0h2.64v1.18h.04c.37-.7 1.27-1.43 2.61-1.43 '
    '2.79 0 3.31 1.84 3.31 4.23v4.67h-2.76v-4.14c0-.99-.02-2.26-1.38-2.26-1.38 0-1.59 '
    '1.08-1.59 2.19v4.21H10.05V9.85z"/>'
    "</svg>"
)

BASE_DIR = Path(__file__).resolve().parent
PAGES_DIR = BASE_DIR / "pages"


# ---------------------------------------------------------------------------
# Brand Logo Helper (Local pharmadesk_logo.png or Crisp Inline Erlenmeyer SVG)
# ---------------------------------------------------------------------------
def get_pharmadesk_logo_html() -> str:
    for fname in ("pharmadesk_logo.png", "pharmadesk_logo.jpg", "pharmadesk_logo.jpeg"):
        p = BASE_DIR / fname
        if p.exists():
            mime = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            return (
                f'<img class="pd-logo-img" src="data:{mime};base64,{b64}" '
                f'alt="PharmaDesk Logo" />'
            )

    svg = """
    <svg xmlns="http://www.w3.org/2000/svg" width="84" height="84" viewBox="0 0 96 96">
      <rect x="4" y="4" width="88" height="88" rx="18" fill="#0F3A68" stroke="#2DD4BF" stroke-width="2.4"/>
      <path d="M38 18 H58 M41 18 V34 L22 70 C19.5 74.5 22.8 79 27.8 79 H68.2 C73.2 79 76.5 74.5 74 70 L55 34 V18"
            fill="#0B2C52" stroke="#E2E8F0" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M29 59 L67 59 L73 70 C74.8 73.5 72.3 77 68.2 77 H27.8 C23.7 77 21.2 73.5 23 70 Z"
            fill="#0D9488" opacity="0.28"/>
      <line x1="30" y1="69" x2="65" y2="48" stroke="#2DD4BF" stroke-width="2.8" stroke-linecap="round"/>
      <circle cx="34" cy="66.5" r="3.4" fill="#FFFFFF" stroke="#0D9488" stroke-width="1.6"/>
      <circle cx="48" cy="58.2" r="3.4" fill="#FFFFFF" stroke="#0D9488" stroke-width="1.6"/>
      <circle cx="62" cy="49.8" r="3.4" fill="#FFFFFF" stroke="#0D9488" stroke-width="1.6"/>
    </svg>
    """
    b64_svg = base64.b64encode(svg.strip().encode("utf-8")).decode("ascii")
    return f'<img class="pd-logo-img" src="data:image/svg+xml;base64,{b64_svg}" alt="PharmaDesk Flask Logo" />'


# ---------------------------------------------------------------------------
# Global Unbranded PharmaDesk Theme & Mobile-Responsive CSS
# ---------------------------------------------------------------------------
def inject_hub_css() -> None:
    st.markdown(
        """
        <style>
            /* Hide default Streamlit chrome cleanly while preserving top st.navigation bar if rendered in stHeader */
            #MainMenu,
            [data-testid="stToolbar"],
            [data-testid="stDecoration"],
            [data-testid="stStatusWidget"],
            footer {
                visibility: hidden !important;
                display: none !important;
            }
            header[data-testid="stHeader"]:not(:has([data-testid="stTopNavSection"])):not(:has(nav)) {
                visibility: hidden !important;
                display: none !important;
            }
            header[data-testid="stHeader"] {
                background-color: #FFFFFF !important;
                border-bottom: 1px solid #E2E8F0 !important;
            }
            /* Prevent opacity dimming / white flicker during reruns */
            [data-stale="true"],
            [data-stale="true"] * {
                opacity: 1 !important;
                transition: none !important;
            }
            .stApp {
                background-color: #FFFFFF;
                color: #0F172A;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            }
            .block-container {
                padding-top: 1.4rem !important;
                padding-bottom: 2.5rem !important;
                max-width: 1220px !important;
            }
            /* PharmaDesk Deep Navy & Medical Teal Brand Header */
            .pd-header {
                background: linear-gradient(135deg, #0B2C52 0%, #0F3966 100%);
                color: #FFFFFF;
                padding: 1.35rem 1.75rem;
                border-radius: 12px;
                border-bottom: 4px solid #0D9488;
                margin-bottom: 1.15rem;
                box-shadow: 0 8px 24px rgba(11, 44, 82, 0.16);
                display: grid;
                grid-template-columns: 84px 1fr 84px;
                grid-template-rows: auto auto auto;
                column-gap: 1.15rem;
                row-gap: 0.18rem;
                align-items: center;
                width: 100%;
                box-sizing: border-box;
            }
            .pd-logo-wrap {
                grid-column: 1;
                grid-row: 1 / span 3;
                align-self: center;
            }
            .pd-logo-img {
                width: 82px;
                height: 82px;
                display: block;
                object-fit: contain;
            }
            .pd-title {
                grid-column: 2;
                grid-row: 1;
                text-align: center;
                font-size: clamp(1.65rem, 4.2vw, 2.35rem);
                font-weight: 800;
                letter-spacing: -0.02em;
                line-height: 1.12;
                margin: 0;
            }
            .pd-title-pharma {
                color: #FFFFFF;
            }
            .pd-title-desk {
                color: #2DD4BF;
            }
            .pd-subtitle {
                grid-column: 2;
                grid-row: 2;
                text-align: center;
                font-size: clamp(0.84rem, 1.9vw, 1.0rem);
                color: #CBD5E1;
                font-weight: 500;
                line-height: 1.35;
                margin-top: 0.12rem;
            }
            .pd-credits {
                grid-column: 2;
                grid-row: 3;
                text-align: center;
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                align-items: center;
                gap: 0.25rem 0.5rem;
                margin-top: 0.42rem;
                padding-top: 0.42rem;
                border-top: 1px solid rgba(255, 255, 255, 0.16);
                font-size: clamp(0.76rem, 1.6vw, 0.88rem);
                color: #E2E8F0;
                line-height: 1.4;
            }
            .pd-credits strong {
                color: #FFFFFF;
            }
            .pd-sep {
                color: #2DD4BF;
                font-weight: 700;
            }
            /* Workbench Section Heading */
            .pd-sec-heading {
                background-color: #F0FDFA;
                border-left: 4px solid #0D9488;
                color: #0B2C52;
                padding: 0.48rem 0.9rem;
                border-radius: 6px;
                font-size: 1.02rem;
                font-weight: 700;
                margin: 0.35rem 0 0.85rem 0;
            }
            /* Module Cards */
            .pd-card {
                background-color: #F8FAFC;
                border: 1px solid #CBD5E1;
                border-top: 4px solid #0B2C52;
                border-radius: 10px;
                padding: 1.05rem 1.15rem 0.95rem 1.15rem;
                min-height: 192px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                margin-bottom: 0.6rem;
                box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
            }
            .pd-card-active {
                border-top-color: #0D9488;
                background-color: #FFFFFF;
            }
            .pd-card-top {
                display: flex;
                justify-content: space-between;
                align-items: flex-start;
                gap: 0.5rem;
                margin-bottom: 0.55rem;
            }
            .pd-card-icon {
                font-size: 1.45rem;
                line-height: 1;
            }
            .pd-badge {
                display: inline-block;
                padding: 0.2rem 0.62rem;
                border-radius: 999px;
                font-size: 0.72rem;
                font-weight: 700;
                letter-spacing: 0.02em;
                white-space: nowrap;
            }
            .pd-badge-active {
                background-color: #CCFBF1;
                color: #0F766E;
                border: 1px solid #5EEAD4;
            }
            .pd-badge-planned {
                background-color: #F1F5F9;
                color: #475569;
                border: 1px solid #CBD5E1;
            }
            .pd-card h3 {
                margin: 0 0 0.4rem 0;
                font-size: 1.05rem;
                font-weight: 700;
                color: #0B2C52;
                line-height: 1.28;
            }
            .pd-card p {
                margin: 0;
                font-size: 0.86rem;
                color: #475569;
                line-height: 1.5;
            }
            /* Style st.page_link buttons on Home */
            [data-testid="stPageLink-NavLink"] {
                background-color: #0B2C52 !important;
                color: #FFFFFF !important;
                border: 1px solid #0B2C52 !important;
                border-radius: 8px !important;
                padding: 0.52rem 0.9rem !important;
                font-weight: 600 !important;
                justify-content: center !important;
                transition: background-color 0.15s ease !important;
            }
            [data-testid="stPageLink-NavLink"]:hover {
                background-color: #0D9488 !important;
                border-color: #0D9488 !important;
                color: #FFFFFF !important;
            }
            [data-testid="stPageLink-NavLink"] p {
                color: #FFFFFF !important;
                font-weight: 600 !important;
            }
            /* Citation & Acknowledgements Cards */
            .pd-cite-header {
                margin-top: 1.6rem;
                background-color: #0B2C52;
                color: #FFFFFF;
                padding: 0.55rem 1.05rem;
                border-radius: 8px 8px 0 0;
                border-bottom: 2px solid #0D9488;
                font-size: 0.94rem;
                font-weight: 700;
            }
            .pd-ack-box {
                margin-top: 0.95rem;
                background-color: #F8FAFC;
                border: 1px solid #CBD5E1;
                border-left: 4px solid #0D9488;
                border-radius: 8px;
                padding: 0.65rem 1.0rem;
            }
            .pd-ack-box h4 {
                margin: 0 0 0.18rem 0;
                color: #0B2C52;
                font-size: 0.86rem;
                font-weight: 700;
                line-height: 1.2;
            }
            .pd-ack-box p {
                margin: 0;
                color: #334155;
                font-size: 0.85rem;
                line-height: 1.48;
                text-align: justify;
            }
            .pd-ack-contact {
                margin-top: 0.5rem;
                padding-top: 0.45rem;
                border-top: 1px dashed #CBD5E1;
                font-size: 0.83rem;
                color: #1E293B;
                display: flex;
                flex-wrap: wrap;
                gap: 0.4rem 1.05rem;
                align-items: center;
            }
            .pd-ack-links {
                display: inline-flex;
                flex-wrap: wrap;
                align-items: center;
                gap: 0.4rem 0.95rem;
            }
            .pd-ack-contact a {
                color: #0B2C52;
                font-weight: 600;
                text-decoration: none;
                display: inline-flex;
                align-items: center;
            }
            .pd-ack-contact a:hover {
                color: #0D9488;
                text-decoration: underline;
            }
            .pd-footer {
                margin-top: 1.15rem;
                padding-top: 0.7rem;
                border-top: 1px solid #CBD5E1;
                text-align: center;
                color: #475569;
                font-size: 0.80rem;
            }
            /* Android & Mobile Responsive Rules (<= 768px) */
            @media (max-width: 768px) {
                .block-container {
                    padding-top: 1.1rem !important;
                    padding-bottom: 3.5rem !important;
                    padding-left: 0.7rem !important;
                    padding-right: 0.7rem !important;
                }
                .pd-header {
                    grid-template-columns: 52px 1fr 52px !important;
                    column-gap: 0.35rem !important;
                    padding: 0.85rem 0.75rem !important;
                }
                .pd-logo-img {
                    width: 48px !important;
                    height: 48px !important;
                }
                .pd-title {
                    font-size: 1.48rem !important;
                }
                .pd-subtitle {
                    grid-column: 1 / -1 !important;
                    font-size: 0.76rem !important;
                    margin-top: 0.25rem !important;
                }
                .pd-credits {
                    grid-column: 1 / -1 !important;
                    font-size: 0.68rem !important;
                    gap: 0.15rem 0.35rem !important;
                }
                [data-testid="stHorizontalBlock"] {
                    flex-direction: column !important;
                    gap: 0.8rem !important;
                }
                [data-testid="stHorizontalBlock"] > [data-testid="stColumn"],
                [data-testid="stHorizontalBlock"] > [data-testid="column"] {
                    width: 100% !important;
                    flex: 1 1 100% !important;
                    min-width: 100% !important;
                }
                .pd-card {
                    min-height: auto !important;
                }
                [data-testid="stCode"] pre,
                [data-testid="stCode"] code {
                    white-space: pre-wrap !important;
                    word-break: break-word !important;
                    font-size: 0.76rem !important;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Module Registry (Auto-Detects Planned Modules Once Added to pages/)
# ---------------------------------------------------------------------------
def get_module_specs() -> List[Dict[str, object]]:
    return [
        {
            "filename": "1_uv_calibrator.py",
            "title": "UV-Vis Calibrator",
            "icon": "📈",
            "description": (
                "Build publication-ready GraphPad Prism-style calibration curves, "
                "run point-by-point linearity diagnostics, predict absorbances, and "
                "calculate unknown sample concentrations with instant 300 DPI PNG & A4 PDF exports."
            ),
            "cta": "Open UV-Vis Calibrator →",
        },
        {
            "filename": "2_release_kinetics.py",
            "title": "Drug Release Kinetics & Korsmeyer–Peppas",
            "icon": "💊",
            "description": (
                "Fit in-vitro dissolution profiles across Zero-Order, First-Order, "
                "Higuchi, Hixson–Crowell, and Korsmeyer–Peppas models with automatic "
                "release mechanism classification (n-value) and similarity factor (f2)."
            ),
            "cta": "Open Release Kinetics →",
        },
        {
            "filename": "3_ternary_diagram.py",
            "title": "Pseudo-Ternary Phase Diagram",
            "icon": "🔺",
            "description": (
                "Construct publication-grade pseudo-ternary phase diagrams for SNEDDS, "
                "SMEDDS, and microemulsion optimization across Oil, Smix, and Water "
                "ratios with shaded nanoemulsion region area calculations."
            ),
            "cta": "Open Ternary Diagram →",
        },
    ]


# ---------------------------------------------------------------------------
# Home Page Renderer
# ---------------------------------------------------------------------------
def render_home_page() -> None:
    logo_html = get_pharmadesk_logo_html()
    st.markdown(
        f"""
        <div class="pd-header">
            <div class="pd-logo-wrap">{logo_html}</div>
            <div class="pd-title">
                <span class="pd-title-pharma">Pharma</span><span class="pd-title-desk">Desk</span>
            </div>
            <div class="pd-subtitle">{APP_SUBTITLE}</div>
            <div class="pd-credits">
                <span><strong>Developed by:</strong> {DEVELOPER_NAME}</span>
                <span class="pd-sep">|</span>
                <span><strong>Guide:</strong> {GUIDE_NAME}</span>
                <span class="pd-sep">|</span>
                <span><strong>Co-Author:</strong> {COAUTHOR_NAME}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="pd-sec-heading">Research Modules</div>', unsafe_allow_html=True)

    modules = get_module_specs()
    cols = st.columns(3, gap="medium")
    for col, mod in zip(cols, modules):
        page_path = PAGES_DIR / str(mod["filename"])
        is_active = page_path.exists()
        badge_cls = "pd-badge-active" if is_active else "pd-badge-planned"
        badge_txt = "Active Module" if is_active else "Planned Module"
        card_cls = "pd-card pd-card-active" if is_active else "pd-card"

        with col:
            st.markdown(
                f"""
                <div class="{card_cls}">
                    <div>
                        <div class="pd-card-top">
                            <span class="pd-card-icon">{mod["icon"]}</span>
                            <span class="pd-badge {badge_cls}">{badge_txt}</span>
                        </div>
                        <h3>{mod["title"]}</h3>
                        <p>{mod["description"]}</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if is_active:
                st.page_link(
                    f"pages/{mod['filename']}",
                    label=str(mod["cta"]),
                    use_container_width=True,
                )
            else:
                st.button(
                    "Planned Module · Coming Soon",
                    disabled=True,
                    use_container_width=True,
                    key=f"planned_{mod['filename']}",
                )

    # --- APA 7th Edition Citation ---
    st.markdown(
        '<div class="pd-cite-header">How to Cite PharmaDesk (APA 7th Edition)</div>',
        unsafe_allow_html=True,
    )
    st.code(APA_CITATION, language=None)

    # --- Acknowledgements & Exclusive Author Contact ---
    st.markdown(
        f"""
        <div class="pd-ack-box">
            <h4>Acknowledgements</h4>
            <p>{ACK_TEXT}</p>
            <div class="pd-ack-contact">
                <span><strong>Author Contact:</strong> {DEVELOPER_NAME}</span>
                <div class="pd-ack-links">
                    <a href="mailto:{AUTHOR_EMAIL}">{EMAIL_SVG_ICON}{AUTHOR_EMAIL}</a>
                    <a href="{AUTHOR_LINKEDIN}" target="_blank">{LINKEDIN_SVG_ICON}LinkedIn</a>
                </div>
            </div>
        </div>
        <div class="pd-footer">{COPYRIGHT_LINE}</div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Multi-Page Hub Entrypoint (st.navigation with position="top")
# ---------------------------------------------------------------------------
def main() -> None:
    st.set_page_config(
        page_title="PharmaDesk | Analytical & Formulation Workbench",
        page_icon="🧪",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    inject_hub_css()

    nav_pages: List[st.Page] = [
        st.Page(render_home_page, title="Home", icon="🏠", default=True),
    ]
    for mod in get_module_specs():
        mod_path = PAGES_DIR / str(mod["filename"])
        if mod_path.exists():
            nav_pages.append(
                st.Page(
                    str(mod_path),
                    title=str(mod["title"]),
                    icon=str(mod["icon"]),
                )
            )

    pg = st.navigation(nav_pages, position="top")
    pg.run()


if __name__ == "__main__":
    main()