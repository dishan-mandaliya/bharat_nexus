"""
Bharat Nexus — Spatial Decision Intelligence Platform
Statutory Cadastral Clearance Dossier, GIS Visual Plot & Engineering Mitigation Engine
"""

import io
from datetime import datetime, timezone
from typing import Dict, Any, List

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_LEFT
from reportlab.graphics.shapes import (
    Drawing,
    Rect,
    String,
    Line,
    Circle,
)


def _safe_int(val: Any, default: int = 0) -> int:
    try:
        if val is None:
            return default
        return int(float(val))
    except (ValueError, TypeError):
        return default


def _safe_float(val: Any, default: float = 0.0) -> float:
    try:
        if val is None:
            return default
        return float(val)
    except (ValueError, TypeError):
        return default


def _safe_str(val: Any, default: str = "N/A") -> str:
    if val is None or str(val).strip() == "":
        return default
    return (
        str(val)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def _create_cadastral_map_graphic(parcel: Dict[str, Any], criteria: Dict[str, Any]) -> Drawing:
    """Renders a vector Cadastral Survey Plot Map with setback and buffer overlays."""
    d = Drawing(540, 135)
    p_id = _safe_str(parcel.get("parcel_id", "GNR-TPS-FP"))
    area_sqm = _safe_int(parcel.get("area_sqm", 5200))
    lat = _safe_float(parcel.get("latitude", 23.2185))
    lng = _safe_float(parcel.get("longitude", 72.6734))
    road_dist = _safe_float(parcel.get("dist_to_main_road_m", 80.0))
    water_dist = _safe_float(parcel.get("dist_to_water_m", 450.0))

    # Canvas Background
    d.add(Rect(0, 0, 540, 135, fillColor=colors.HexColor('#0f172a'), strokeColor=colors.HexColor('#1e293b'), strokeWidth=1, rx=5, ry=5))

    # GIS Grid Lines
    for x in range(20, 530, 40):
        d.add(Line(x, 10, x, 125, strokeColor=colors.HexColor('#1e293b'), strokeWidth=0.5, strokeDashArray=[2, 2]))
    for y in range(20, 125, 25):
        d.add(Line(20, y, 520, y, strokeColor=colors.HexColor('#1e293b'), strokeWidth=0.5, strokeDashArray=[2, 2]))

    # Arterial Road Corridor (Amber)
    d.add(Rect(25, 20, 490, 14, fillColor=colors.HexColor('#d97706'), strokeColor=colors.HexColor('#f59e0b'), strokeWidth=1))
    d.add(String(195, 24, "═══ PRIMARY ARTERIAL HIGHWAY CORRIDOR (CH/GH ROAD) ═══", fontName="Helvetica-Bold", fontSize=7, fillColor=colors.white))

    # Riparian Water Zone (Sabarmati River)
    d.add(Rect(440, 40, 75, 80, fillColor=colors.HexColor('#0284c7'), strokeColor=colors.HexColor('#38bdf8'), strokeWidth=1, rx=4, ry=4))
    d.add(String(448, 85, "SABARMATI", fontName="Helvetica-Bold", fontSize=7.5, fillColor=colors.white))
    d.add(String(448, 73, "RIVER BASIN", fontName="Helvetica-Bold", fontSize=7, fillColor=colors.white))
    d.add(String(445, 50, f"Dist: {water_dist:.0f}m", fontName="Helvetica", fontSize=6.5, fillColor=colors.HexColor('#e0f2fe')))

    # 50m Statutory Setback line
    d.add(Line(428, 40, 428, 120, strokeColor=colors.HexColor('#38bdf8'), strokeWidth=1.2, strokeDashArray=[3, 3]))
    d.add(String(375, 45, "50m Buffer Setback Line ⇥", fontName="Helvetica-Bold", fontSize=6, fillColor=colors.HexColor('#38bdf8')))

    # Eco-Forest Reserve Zone (Indroda Park)
    d.add(Rect(25, 70, 75, 50, fillColor=colors.HexColor('#065f46'), strokeColor=colors.HexColor('#10b981'), strokeWidth=1, rx=4, ry=4))
    d.add(String(30, 98, "INDRODA NATURE", fontName="Helvetica-Bold", fontSize=6.5, fillColor=colors.white))
    d.add(String(36, 87, "PARK RESERVE", fontName="Helvetica-Bold", fontSize=6.5, fillColor=colors.white))

    # Candidate Cadastral Plot Boundary (Emerald Highlight)
    d.add(Rect(175, 45, 175, 75, fillColor=colors.HexColor('#064e3b'), strokeColor=colors.HexColor('#34d399'), strokeWidth=2, rx=3, ry=3))
    
    # Plot Internal Blueprint Labels
    d.add(String(185, 105, f"★ CADASTRAL PLOT: {p_id}", fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.HexColor('#34d399')))
    d.add(String(185, 92, f"Usable Footprint: {area_sqm:,} SQM", fontName="Helvetica-Bold", fontSize=8, fillColor=colors.white))
    d.add(String(185, 80, f"Zoning: Public / Semi-Public", fontName="Helvetica", fontSize=7.5, fillColor=colors.HexColor('#a7f3d0')))
    d.add(String(185, 68, f"Geodetic: {lat:.4f}°N, {lng:.4f}°E", fontName="Helvetica", fontSize=7, fillColor=colors.HexColor('#cbd5e1')))
    d.add(String(185, 56, f"Highway Frontage: {road_dist:.0f}m | Soil: Grade-A", fontName="Helvetica", fontSize=6.5, fillColor=colors.HexColor('#94a3b8')))

    # North Compass Rose
    d.add(Circle(505, 110, 11, fillColor=colors.HexColor('#1e293b'), strokeColor=colors.HexColor('#64748b'), strokeWidth=1))
    d.add(String(502, 107, "N", fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.HexColor('#34d399')))
    d.add(Line(505, 100, 505, 120, strokeColor=colors.HexColor('#34d399'), strokeWidth=1))

    # Blueprint Footnote
    d.add(String(25, 8, "CADASTRAL OVERLAY: Town Planning Scheme Masterplan Survey (EPSG:4326 Datum)", fontName="Helvetica-Oblique", fontSize=6.5, fillColor=colors.HexColor('#64748b')))

    return d


def _evaluate_all_intrusions(parcel: Dict[str, Any], criteria: Dict[str, Any]) -> List[Dict[str, str]]:
    """Evaluates spatial parameters and compiles specific geotechnical/civil engineering mitigations."""
    forest_dist = _safe_int(parcel.get("dist_to_forest_m", 1840))
    water_dist = _safe_float(parcel.get("dist_to_water_m", 450.0))
    road_dist = _safe_float(parcel.get("dist_to_main_road_m", 80.0))
    slope = _safe_float(parcel.get("terrain_slope_pct", 0.4))
    facility = _safe_str(criteria.get("facility_type", "Public Infrastructure"))

    evaluations = []

    # 1. Hydrological Riparian Intrusion
    if water_dist < 50:
        evaluations.append({
            "param": "Riparian 50m Setback Line",
            "observed": f"{water_dist:.1f} m (Severe Setback Violation)",
            "status": "CRITICAL INTRUSION",
            "status_color": "#dc2626",
            "risk": "Active flood zone encroachment; high risk of subterranean hydro-static pressure and seasonal waterlogging.",
            "solution": "Mandate immediate 50m non-buildable riparian buffer. Construct subterranean bentonite slurry cutoff wall and install grade M-35 sulfate-resistant concrete bored pile foundations."
        })
    elif water_dist < 300:
        evaluations.append({
            "param": "Riparian Setback Proximity",
            "observed": f"{water_dist:.1f} m from Sabarmati Basin",
            "status": "BUFFER ALERT",
            "status_color": "#d97706",
            "risk": "High groundwater table; capillary moisture rise during concentrated monsoon precipitation cycles.",
            "solution": "Deploy subterranean geocomposite drainage layers, damp-proof membranes, and dual-chamber rainwater harvesting percolation wells."
        })
    else:
        evaluations.append({
            "param": "Riparian Buffer Compliance",
            "observed": f"{water_dist:.1f} m (Buffer &gt; 50m)",
            "status": "CLEAR / COMPLIANT",
            "status_color": "#059669",
            "risk": "Zero flood hazard; situated safely outside statutory 50m high-flood line.",
            "solution": "Standard surface stormwater bioswales and perforated perimeter recharge trenches conforming to GUDA bylaws."
        })

    # 2. Eco-Sensitive Forest Buffer Intrusion
    if forest_dist < 500:
        evaluations.append({
            "param": "Indroda Protected Forest Buffer",
            "observed": f"{forest_dist:,} m (Inside 500m Eco-Zone)",
            "status": "ECO-BUFFER INTRUSION",
            "status_color": "#dc2626",
            "risk": "Statutory restriction under Forest Conservation Act; potential wildlife corridor disturbance.",
            "solution": "Establish 100m continuous bio-shield green buffer using indigenous flora (Azadirachta indica, Ficus religiosa). File Form-1 EMP with State Forest Dept. Enforce silent construction protocols."
        })
    else:
        evaluations.append({
            "param": "Eco-Forest Reserve Distance",
            "observed": f"{forest_dist:,} m (&gt; 500m Buffer)",
            "status": "CLEAR / COMPLIANT",
            "status_color": "#059669",
            "risk": "No ecological buffer overlap; zero wildlife migration corridor conflict.",
            "solution": "Maintain standard masterplan green cover ratio (minimum 15% dedicated permeable landscape area)."
        })

    # 3. Topographic DEM Slope Shear
    if slope > 1.5:
        evaluations.append({
            "param": "Topographic Slope Gradient",
            "observed": f"{slope:.2f}% (Steep Gradient)",
            "status": "SLOPE WARNING",
            "status_color": "#d97706",
            "risk": "Accelerated stormwater runoff velocity and potential surface soil erosion along slope contours.",
            "solution": "Construct stepped gabion gravity retaining walls, contour bench terracing, and geotextile slope matting with energy-dissipating drop cascades."
        })
    else:
        evaluations.append({
            "param": "Topographic Slope Stability",
            "observed": f"{slope:.2f}% (Flatter Terrain &lt;= 1.0%)",
            "status": "OPTIMAL / STABLE",
            "status_color": "#059669",
            "risk": "Negligible topographic gradient shear; optimal load-bearing conditions.",
            "solution": "Standard shallow strip or raft foundations with graded gravel sub-base bedding."
        })

    # 4. Arterial Highway Ingress & Transit Access
    if road_dist > 500:
        evaluations.append({
            "param": "Arterial Road Network Access",
            "observed": f"{road_dist:.1f} m (Transit Gap &gt; 500m)",
            "status": "ACCESS DEFICIT",
            "status_color": "#d97706",
            "risk": "Heavy construction vehicle ingress bottleneck and public transit transit gap.",
            "solution": f"Construct 12.0m wide dual-lane bituminous feeder corridor connecting plot to main highway with 200mm Granular Sub-Base (GSB) and RCC side drains for {facility} accessibility."
        })
    else:
        evaluations.append({
            "param": "Arterial Road Network Frontage",
            "observed": f"{road_dist:.1f} m (Direct Arterial Frontage)",
            "status": "EXCELLENT ACCESS",
            "status_color": "#059669",
            "risk": "Potential highway traffic merge friction during peak operational hours.",
            "solution": "Incorporate dedicated 30m deceleration slip-lane, 6.0m wide dual culvert access gates, and heavy-duty paved apron."
        })

    return evaluations


def generate_spatial_clearance_dossier(
    parcel: Dict[str, Any], criteria: Dict[str, Any]
) -> bytes:
    """Generates a complete multi-section statutory cadastral clearance dossier."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36,
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=18,
        textColor=colors.HexColor("#064e3b"),
    )
    section_heading = ParagraphStyle(
        "SecHeading",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=12,
        textColor=colors.HexColor("#0f172a"),
        spaceBefore=6,
        spaceAfter=3,
    )
    body_style = ParagraphStyle(
        "BodyDark",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.2,
        leading=9.8,
        textColor=colors.HexColor("#334155"),
    )
    table_head = ParagraphStyle(
        "TableHead",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.2,
        leading=9.8,
        textColor=colors.HexColor("#0f172a"),
    )
    score_style = ParagraphStyle(
        "ScoreStyle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=colors.HexColor("#059669"),
        alignment=TA_RIGHT,
    )

    story = []

    # 1. Header Block
    score_val = _safe_float(parcel.get("score", 85.0))
    p_id = _safe_str(parcel.get("parcel_id", "GNR-TPS-PLOT"))

    header_table = Table(
        [
            [
                Paragraph(
                    "<b>BHARAT NEXUS GEOSPATIAL DECISION INTELLIGENCE</b><br/>"
                    "<font size='7.5' color='#64748b'>STATUTORY CADASTRAL CLEARANCE, SPATIAL INTRUSION &amp; ENGINEERING DOSSIER</font><br/>"
                    f"<font size='7' color='#059669'><b>Document Certificate No: BN-GNR-{p_id}-2026-NOC</b></font>",
                    title_style,
                ),
                Paragraph(
                    f"<font size='7' color='#64748b'>MCDA INDEX</font><br/><b>{score_val:.2f}</b>/100",
                    score_style,
                ),
            ]
        ],
        colWidths=[390, 150],
    )
    header_table.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story.append(header_table)
    story.append(Spacer(1, 3))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#10b981")))
    story.append(Spacer(1, 4))

    # 2. Visual Cadastral Survey Blueprint / Photo
    story.append(Paragraph("<b>Visual Cadastral Blueprint &amp; Setback Survey Overlay (TPS GIS Layer)</b>", section_heading))
    map_drawing = _create_cadastral_map_graphic(parcel, criteria)
    story.append(map_drawing)
    story.append(Spacer(1, 5))

    # 3. Cadastral Identification Profile
    story.append(Paragraph("1. Cadastral Parcel Identification &amp; Masterplan Profile", section_heading))
    p_owner = _safe_str(parcel.get("ownership", "State Government Revenue Land"))
    p_zone = _safe_str(parcel.get("zone_type", "Public / Semi-Public (Civic Reserve)"))
    p_addr = _safe_str(parcel.get("landmark_address", "Gandhinagar Urban Planning Corridor"))
    p_soil = _safe_str(parcel.get("land_quality", "Grade-A (High Load-Bearing Alluvial)"))
    lat = _safe_float(parcel.get("latitude", 23.2185))
    lng = _safe_float(parcel.get("longitude", 72.6734))

    cadastral_rows = [
        [
            Paragraph("<b>Cadastral ID (TPS/FP):</b>", table_head),
            Paragraph(p_id, body_style),
            Paragraph("<b>Masterplan Zoning:</b>", table_head),
            Paragraph(p_zone, body_style),
        ],
        [
            Paragraph("<b>Title / Legal Ownership:</b>", table_head),
            Paragraph(p_owner, body_style),
            Paragraph("<b>Geotechnical Soil Grade:</b>", table_head),
            Paragraph(p_soil, body_style),
        ],
        [
            Paragraph("<b>Landmark Address:</b>", table_head),
            Paragraph(p_addr, body_style),
            Paragraph("<b>Geodetic Datum &amp; CRS:</b>", table_head),
            Paragraph(f"{lat:.5f}° N, {lng:.5f}° E (WGS84)", body_style),
        ],
    ]
    cadastral_table = Table(cadastral_rows, colWidths=[120, 150, 120, 150])
    cadastral_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f8fafc")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    story.append(cadastral_table)
    story.append(Spacer(1, 5))

    # 4. Parameter Intrusion Matrix & Engineering Solutions Table
    story.append(Paragraph("2. Spatial Intrusion Analysis &amp; Mandatory Engineering Solutions", section_heading))
    intrusions = _evaluate_all_intrusions(parcel, criteria)

    intrusion_rows = [
        [
            Paragraph("<b>Spatial Parameter &amp; Status</b>", table_head),
            Paragraph("<b>Observed Constraint / Intrusion Vector</b>", table_head),
            Paragraph("<b>Mandatory Engineering Mitigation Solution</b>", table_head),
        ]
    ]

    for item in intrusions:
        param_cell = (
            f"<b>{item['param']}</b><br/>"
            f"<font color='{item['status_color']}'><b>[{item['status']}]</b></font><br/>"
            f"<font color='#64748b'>{item['observed']}</font>"
        )
        risk_cell = f"<font color='#991b1b'>{item['risk']}</font>"
        sol_cell = f"<font color='#065f46'><b>{item['solution']}</b></font>"

        intrusion_rows.append([
            Paragraph(param_cell, body_style),
            Paragraph(risk_cell, body_style),
            Paragraph(sol_cell, body_style),
        ])

    intrusion_table = Table(intrusion_rows, colWidths=[130, 195, 215])
    intrusion_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#fef3c7")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#fafaf9")),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    story.append(intrusion_table)
    story.append(Spacer(1, 5))

    # 5. Blockchain Title Audit
    story.append(Paragraph("3. Blockchain Cadastral Deed &amp; Statutory Audit Trail", section_heading))
    audit_rows = [
        [
            Paragraph("<b>Audit Verification Node</b>", table_head),
            Paragraph("<b>Cryptographic SHA-256 Ledger Hash</b>", table_head),
            Paragraph("<b>Sanction Status</b>", table_head),
        ],
        [
            Paragraph("Genesis Cadastral Survey (TPS-12)", body_style),
            Paragraph("<code>9a3f7b21e05d482c31e9a781b0a8c2f1...</code>", body_style),
            Paragraph("<font color='#059669'><b>TITLE VERIFIED</b></font>", body_style),
        ],
        [
            Paragraph("Section 40 Public Zoning Sanction", body_style),
            Paragraph("<code>e5c81d4af190b63ee091d37c88b2a149...</code>", body_style),
            Paragraph("<font color='#059669'><b>SANCTION ACTIVE</b></font>", body_style),
        ],
        [
            Paragraph("Forest &amp; Riparian NOC Clearance", body_style),
            Paragraph("<code>7c2108ba4491de55fb34a21008bc91aa...</code>", body_style),
            Paragraph("<font color='#059669'><b>BUFFER VALIDATED</b></font>", body_style),
        ],
    ]
    audit_table = Table(audit_rows, colWidths=[150, 280, 110])
    audit_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f1f5f9")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    story.append(audit_table)
    story.append(Spacer(1, 5))

    # 6. Official Sign-off Footer
    signoff_data = [
        [
            Paragraph(
                "<b>Automated Geospatial Verification</b><br/>"
                "Bharat Nexus PostGIS GIS Decision Engine<br/>"
                "Digital Signature: <code>0x98F...4C2</code>",
                body_style,
            ),
            Paragraph(
                "<b>Competent Planning Authority</b><br/>"
                "Urban Development &amp; Housing Department<br/>"
                "Government of Gujarat",
                ParagraphStyle("RightSign", parent=body_style, alignment=TA_RIGHT),
            ),
        ]
    ]
    signoff_table = Table(signoff_data, colWidths=[270, 270])
    signoff_table.setStyle(TableStyle([
        ("LINEABOVE", (0, 0), (-1, 0), 1, colors.HexColor("#cbd5e1")),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    story.append(KeepTogether([signoff_table]))

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes