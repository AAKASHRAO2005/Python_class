import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
import os
#--------
CSV_PATH = "data.csv"
OUTPUT_PDF = "output/report.pdf"
CHART_PATH = "output/chart.png"

# Create output folder if missing
os.makedirs("output", exist_ok=True)

# ---------- STEP 1: READ CSV ----------
df = pd.read_csv(CSV_PATH)

# ---------- STEP 2: COMPUTE STATS ----------
total_sales = df['Sales'].sum()
avg_sales = df['Sales'].mean()
max_sales = df['Sales'].max()
min_sales = df['Sales'].min()
best_month = df.loc[df['Sales'].idxmax(), 'Month']
worst_month = df.loc[df['Sales'].idxmin(), 'Month']

# ---------- STEP 3: PLOT GRAPH ----------
plt.figure()
plt.plot(df['Month'], df['Sales'], marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.savefig(CHART_PATH, bbox_inches='tight')
plt.close()

# ---------- STEP 4: BUILD PDF ----------
doc = SimpleDocTemplate(OUTPUT_PDF, pagesize=A4)
styles = getSampleStyleSheet()
story = []

# Title
story.append(Paragraph("Sales Report", styles['Title']))
story.append(Spacer(1, 12))

# Summary section
summary_text = f"""
<b>Summary Statistics</b><br/>
Total Sales: {total_sales}<br/>
Average Sales: {avg_sales:.2f}<br/>
Highest Sales: {max_sales} ({best_month})<br/>
Lowest Sales: {min_sales} ({worst_month})<br/>
"""
story.append(Paragraph(summary_text, styles['Normal']))
story.append(Spacer(1, 20))

# Add chart
story.append(Paragraph("<b>Sales Trend Chart</b>", styles['Heading2']))
story.append(Spacer(1, 12))
story.append(Image(CHART_PATH, width=400, height=250))

# Build the PDF
doc.build(story)

print("Report generated successfully:", OUTPUT_PDF)