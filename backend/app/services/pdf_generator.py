from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from datetime import datetime
import io
import re
import json
from xml.sax.saxutils import escape

class PDFGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        
        # Custom Header Style
        self.styles.add(ParagraphStyle(
            name='ReportHeader',
            parent=self.styles['Heading1'],
            fontSize=24,
            spaceAfter=20,
            textColor=colors.black
        ))
        
        # Custom Section Title Style
        self.styles.add(ParagraphStyle(
            name='SectionTitle',
            parent=self.styles['Heading2'],
            fontSize=16,
            spaceBefore=15,
            spaceAfter=10,
            textColor=colors.black,
            fontName='Helvetica-Bold'
        ))
        
        # Body Text
        self.styles.add(ParagraphStyle(
            name='ReportBody',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6,
            leading=14
        ))
        self.styles.add(ParagraphStyle(
            name='ReportH3',
            parent=self.styles['Heading3'],
            fontSize=12,
            spaceBefore=8,
            spaceAfter=6,
            textColor=colors.black,
            fontName='Helvetica-Bold'
        ))
        self.styles.add(ParagraphStyle(
            name='ReportList',
            parent=self.styles['ReportBody'],
            leftIndent=12,
            leading=14,
            spaceAfter=4
        ))

    def _parse_markdown_table(self, markdown_text):
        """
        Parses a Markdown table string into a list of lists for ReportLab.
        Handles the "| Col | Col |" format.
        """
        rows = []
        lines = [ln for ln in markdown_text.strip().split('\n') if "|" in ln]

        for line in lines:
            cells = [c.strip() for c in line.strip('|').split('|')]
            if not cells:
                continue
            # Skip separator rows like |---|:---:|
            if all(re.fullmatch(r'[:\-\s]+', c or '') for c in cells):
                continue

            formatted_cells = [
                Paragraph(self._inline_markdown_to_html(cell), self.styles['ReportBody'])
                for cell in cells
            ]
            rows.append(formatted_cells)

        return rows

    def _inline_markdown_to_html(self, text: str) -> str:
        """Convert simple inline markdown to ReportLab paragraph HTML."""
        if text is None:
            return ""
        safe = escape(str(text))
        # Bold: **text**
        safe = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', safe)
        # Italic: *text*
        safe = re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', r'<i>\1</i>', safe)
        # Inline code: `code`
        safe = re.sub(r'`(.+?)`', r'<font face="Courier">\1</font>', safe)
        return safe

    def _render_markdown_content(self, text: str, story):
        """
        Render markdown-like content into clean report sections:
        headings, paragraphs, lists, and tables with spacing.
        """
        lines = text.split('\n')
        i = 0

        while i < len(lines):
            raw = lines[i]
            line = raw.strip()

            if not line:
                story.append(Spacer(1, 6))
                i += 1
                continue

            # Collect markdown table block
            if "|" in line and i + 1 < len(lines) and "|" in lines[i + 1]:
                table_lines = [line]
                i += 1
                while i < len(lines):
                    candidate = lines[i].strip()
                    if not candidate:
                        break
                    if "|" not in candidate:
                        break
                    table_lines.append(candidate)
                    i += 1

                table_data = self._parse_markdown_table('\n'.join(table_lines))
                if table_data:
                    num_cols = max(1, len(table_data[0]))
                    col_width = 450 / num_cols
                    table = Table(table_data, colWidths=[col_width] * num_cols, repeatRows=1)
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e9f5f1')),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, -1), 9),
                        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#c7d9d3')),
                        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8fbfa')]),
                        ('LEFTPADDING', (0, 0), (-1, -1), 6),
                        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                        ('TOPPADDING', (0, 0), (-1, -1), 6),
                        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                    ]))
                    story.append(table)
                    story.append(Spacer(1, 10))
                else:
                    story.append(Paragraph(self._inline_markdown_to_html(line), self.styles['ReportBody']))
                continue

            # Headings
            if line.startswith('### '):
                story.append(Paragraph(self._inline_markdown_to_html(line[4:]), self.styles['ReportH3']))
                i += 1
                continue
            if line.startswith('## '):
                story.append(Paragraph(self._inline_markdown_to_html(line[3:]), self.styles['SectionTitle']))
                i += 1
                continue
            if line.startswith('# '):
                story.append(Paragraph(self._inline_markdown_to_html(line[2:]), self.styles['SectionTitle']))
                i += 1
                continue

            # Bullet list
            if line.startswith('- ') or line.startswith('* '):
                story.append(Paragraph(f"• {self._inline_markdown_to_html(line[2:])}", self.styles['ReportList']))
                i += 1
                continue

            # Numbered list
            if re.match(r'^\d+\.\s+', line):
                content = re.sub(r'^\d+\.\s+', '', line)
                story.append(Paragraph(self._inline_markdown_to_html(content), self.styles['ReportList']))
                i += 1
                continue

            # Standard paragraph
            story.append(Paragraph(self._inline_markdown_to_html(line), self.styles['ReportBody']))
            i += 1

    def _extract_plan_markdown(self, plan_content):
        """
        Normalize saved adaptive plan content into a printable markdown/text blob.
        Supports multiple payload shapes so report rendering is resilient.
        """
        if not plan_content:
            return ""

        if isinstance(plan_content, str):
            return plan_content.strip()

        if isinstance(plan_content, dict):
            preferred_keys = [
                "raw_markdown",
                "markdown",
                "plan_markdown",
                "plan",
                "content",
                "text",
            ]
            for key in preferred_keys:
                value = plan_content.get(key)
                if isinstance(value, str) and value.strip():
                    return value.strip()

            # Fallback: render dict content as structured text instead of dropping it.
            pretty_lines = []
            for key, value in plan_content.items():
                if isinstance(value, (dict, list)):
                    pretty_value = json.dumps(value, ensure_ascii=True, indent=2)
                else:
                    pretty_value = str(value)
                pretty_lines.append(f"{key}: {pretty_value}")
            return "\n".join(pretty_lines).strip()

        return str(plan_content).strip()

    def create_report(self, user, session, plan, weekly_stats) -> bytes:
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
        story = []

        # --- 1. Header ---
        date_str = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
        story.append(Paragraph("PhysioGuru Progress Report", self.styles['ReportHeader']))
        story.append(Paragraph(f"<b>Report for:</b> {user.full_name}", self.styles['ReportBody']))
        story.append(Paragraph(f"Generated on: {date_str}", self.styles['ReportBody']))
        story.append(Spacer(1, 20))

        # --- 2. User Profile (UPDATED) ---
        story.append(Paragraph("User Profile", self.styles['SectionTitle']))
        
        # Expanded list to include ALL profile fields
        profile_data = [
            f"<b>Name:</b> {user.full_name}",
            f"<b>Email:</b> {user.email}",
            f"<b>Age:</b> {user.age} | <b>Gender:</b> {user.gender}",
            f"<b>Height:</b> {user.height} cm | <b>Weight:</b> {user.weight} kg",
            f"<b>BMI:</b> {user.bmi if user.bmi else 'N/A'}",
            f"<b>Diet Preference:</b> {user.diet_type}",
            f"<b>Rehabilitation Goal:</b> {user.rehab_goal}",
            f"<b>Medical Condition:</b> {user.medical_condition}",
            f"<b>Current Pain Level:</b> {user.injury_level}/10"
        ]
        
        for line in profile_data:
            story.append(Paragraph(line, self.styles['ReportBody']))
        story.append(Spacer(1, 20))

        # --- 3. Weekly Progress ---
        story.append(Paragraph("Weekly Progress Summary (Last 7 Days)", self.styles['SectionTitle']))
        if weekly_stats:
            acc_list = [d['accuracy'] for d in weekly_stats.get('accuracy_trend', []) if d['accuracy'] > 0]
            avg_acc = sum(acc_list)/len(acc_list) if acc_list else 0
            
            stats_data = [
                f"<b>Average Accuracy:</b> {avg_acc:.1f}%",
                f"<b>Total Reps:</b> {weekly_stats.get('total_reps', 0)}",
                f"<b>Active Days:</b> {weekly_stats.get('active_days', 0)}"
            ]
            for line in stats_data:
                story.append(Paragraph(line, self.styles['ReportBody']))
        else:
            story.append(Paragraph("No weekly data available.", self.styles['ReportBody']))
        story.append(Spacer(1, 20))

        # --- 4. Recent Session ---
        story.append(Paragraph("Most Recent Session Details", self.styles['SectionTitle']))
        if session:
            duration_str = f"{session.duration_seconds // 60}m {session.duration_seconds % 60}s"
            session_data = [
                f"<b>Date:</b> {session.date.strftime('%Y-%m-%d')}",
                f"<b>Duration:</b> {duration_str}",
                f"<b>Total Reps:</b> {session.total_reps}",
                f"<b>Average Accuracy:</b> {int(session.avg_accuracy)}%",
                f"<b>Calories Burned:</b> {session.calories_burned} kcal"
            ]
            for line in session_data:
                story.append(Paragraph(line, self.styles['ReportBody']))
        else:
            story.append(Paragraph("No recent session data found.", self.styles['ReportBody']))
        story.append(Spacer(1, 20))

        # --- 5. Adaptive Plan ---
        story.append(Paragraph("Latest Adaptive Plan", self.styles['SectionTitle']))
        
        if plan and plan.plan_content:
            raw_content = self._extract_plan_markdown(plan.plan_content)

            if not raw_content:
                story.append(Paragraph("Plan content is empty.", self.styles['ReportBody']))
            else:
                # Split Table vs Tips
                split_match = re.search(r'(Tips|### Tips|\*\*Tips)', raw_content, re.IGNORECASE)
                
                if split_match:
                    split_idx = split_match.start()
                    table_part = raw_content[:split_idx]
                    tips_part = raw_content[split_idx:]
                else:
                    table_part = raw_content
                    tips_part = ""

                # A. Render Table
                self._render_markdown_content(table_part, story)

                # B. Render Tips / Nutrition
                if tips_part:
                    self._render_markdown_content(tips_part, story)

        else:
            story.append(Paragraph("No adaptive plan generated yet. Chat with the AI Assistant to create one.", self.styles['ReportBody']))

        doc.build(story)
        return buffer.getvalue()