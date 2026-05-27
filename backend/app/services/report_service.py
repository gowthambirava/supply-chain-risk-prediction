from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from app.core.config import REPORT_DIR
from app.services.ml.risk_prediction import predict_risks
from app.services.ml.optimization import inventory_recommendations

def create_pdf_report():
    path=REPORT_DIR/'supply_chain_ai_report.pdf'
    c=canvas.Canvas(str(path), pagesize=letter); y=750
    c.setFont('Helvetica-Bold',16); c.drawString(40,y,'AI Supply Chain Risk & Inventory Optimization Report'); y-=35
    c.setFont('Helvetica',10); c.drawString(40,y,'Risk Alerts:'); y-=20
    for a in predict_risks()[:8]:
        c.drawString(50,y,f"[{a['level']}] {a['message'][:90]}"); y-=15
    y-=10; c.drawString(40,y,'Optimization Recommendations:'); y-=20
    for r in inventory_recommendations()[:8]:
        c.drawString(50,y,f"[{r['priority']}] {r['recommendation'][:90]}"); y-=15
    c.save(); return path
