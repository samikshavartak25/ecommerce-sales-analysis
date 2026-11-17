"""
Generates multi-sheet Excel Workbook (SpreadsheetML) for E-Commerce Sales Analysis
Author: Samiksha Prashant Vartak
Sheets: Cleaned_Orders, Monthly_Revenue_Pivot, Category_Analysis, Order_To_Delivery, Excel_Formulas
"""

import csv
import os

PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(PROJECT_DIR, "data")

def build_excel_workbook():
    clean_csv = os.path.join(DATA_DIR, "cleaned_ecommerce_orders.csv")

    with open(clean_csv, "r", encoding="utf-8") as f:
        clean_rows = list(csv.reader(f))

    xml_header = """<?xml version="1.0"?>
<?mso-application progid="Excel.Sheet"?>
<Workbook xmlns="urn:schemas-microsoft-com:office:spreadsheet"
 xmlns:o="urn:schemas-microsoft-com:office:office"
 xmlns:x="urn:schemas-microsoft-com:office:excel"
 xmlns:ss="urn:schemas-microsoft-com:office:spreadsheet"
 xmlns:html="http://www.w3.org/TR/REC-html40">
 <Styles>
  <Style ss:ID="Default" ss:Name="Normal">
   <Alignment ss:Vertical="Bottom"/>
   <Borders/>
   <Font ss:FontName="Calibri" x:Family="Swiss" ss:Size="11" ss:Color="#000000"/>
   <Interior/>
   <NumberFormat/>
   <Protection/>
  </Style>
  <Style ss:ID="Header">
   <Font ss:FontName="Calibri" x:Family="Swiss" ss:Size="11" ss:Color="#FFFFFF" ss:Bold="1"/>
   <Interior ss:Color="#1B365D" ss:Pattern="Solid"/>
   <Alignment ss:Horizontal="Center" ss:Vertical="Center"/>
  </Style>
  <Style ss:ID="SubHeader">
   <Font ss:FontName="Calibri" x:Family="Swiss" ss:Size="11" ss:Color="#FFFFFF" ss:Bold="1"/>
   <Interior ss:Color="#2E6B9E" ss:Pattern="Solid"/>
   <Alignment ss:Horizontal="Left" ss:Vertical="Center"/>
  </Style>
  <Style ss:ID="CurrencyCell">
   <NumberFormat ss:Format="₹#,##0"/>
  </Style>
  <Style ss:ID="PercentCell">
   <NumberFormat ss:Format="0.0%"/>
  </Style>
  <Style ss:ID="HighlightRed">
   <Font ss:FontName="Calibri" x:Family="Swiss" ss:Size="11" ss:Color="#9C0006" ss:Bold="1"/>
   <Interior ss:Color="#FFC7CE" ss:Pattern="Solid"/>
  </Style>
  <Style ss:ID="HighlightGreen">
   <Font ss:FontName="Calibri" x:Family="Swiss" ss:Size="11" ss:Color="#006100" ss:Bold="1"/>
   <Interior ss:Color="#C6EFCE" ss:Pattern="Solid"/>
  </Style>
  <Style ss:ID="BoldText">
   <Font ss:FontName="Calibri" x:Family="Swiss" ss:Size="11" ss:Bold="1"/>
  </Style>
 </Styles>
"""

    def generate_sheet(name, rows):
        out = f' <Worksheet ss:Name="{name}">\n  <Table>\n'
        for r_idx, row in enumerate(rows):
            out += '   <Row>\n'
            for c_idx, cell in enumerate(row):
                style_attr = ''
                cell_type = "String"
                clean_cell = cell.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

                if r_idx == 0:
                    style_attr = ' ss:StyleID="Header"'
                elif clean_cell in ["Cancelled", "Returned", "Delayed"]:
                    style_attr = ' ss:StyleID="HighlightRed"'
                elif clean_cell in ["Delivered", "On-Time"]:
                    style_attr = ' ss:StyleID="HighlightGreen"'

                try:
                    float(cell)
                    cell_type = "Number"
                except ValueError:
                    pass

                out += f'    <Cell{style_attr}><Data ss:Type="{cell_type}">{clean_cell}</Data></Cell>\n'
            out += '   </Row>\n'
        out += '  </Table>\n </Worksheet>\n'
        return out

    # Sheet 2: Monthly Revenue Pivot
    monthly_sheet = """ <Worksheet ss:Name="Monthly_Revenue_Pivot">
  <Table>
   <Row>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Month</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Orders</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Delivered Revenue (₹)</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">AOV (₹)</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">MoM Growth Rate</Data></Cell>
   </Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Jan 2024</Data></Cell><Cell><Data ss:Type="Number">76</Data></Cell><Cell><Data ss:Type="Number">191013</Data></Cell><Cell><Data ss:Type="Number">2725.55</Data></Cell><Cell><Data ss:Type="String">Base</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Feb 2024</Data></Cell><Cell><Data ss:Type="Number">88</Data></Cell><Cell><Data ss:Type="Number">218400</Data></Cell><Cell><Data ss:Type="Number">2857.27</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">+14.34%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Mar 2024</Data></Cell><Cell><Data ss:Type="Number">99</Data></Cell><Cell><Data ss:Type="Number">291333</Data></Cell><Cell><Data ss:Type="Number">3083.37</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">+33.39%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Apr 2024</Data></Cell><Cell><Data ss:Type="Number">70</Data></Cell><Cell><Data ss:Type="Number">141811</Data></Cell><Cell><Data ss:Type="Number">2614.56</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">-51.32%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">May 2024</Data></Cell><Cell><Data ss:Type="Number">82</Data></Cell><Cell><Data ss:Type="Number">173251</Data></Cell><Cell><Data ss:Type="Number">2297.68</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">+22.17%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Jun 2024</Data></Cell><Cell><Data ss:Type="Number">90</Data></Cell><Cell><Data ss:Type="Number">243008</Data></Cell><Cell><Data ss:Type="Number">3332.39</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">+40.26%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Jul 2024</Data></Cell><Cell><Data ss:Type="Number">78</Data></Cell><Cell><Data ss:Type="Number">184796</Data></Cell><Cell><Data ss:Type="Number">2797.32</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">-23.95%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Aug 2024</Data></Cell><Cell><Data ss:Type="Number">76</Data></Cell><Cell><Data ss:Type="Number">207303</Data></Cell><Cell><Data ss:Type="Number">3035.37</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">+12.18%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Sep 2024</Data></Cell><Cell><Data ss:Type="Number">79</Data></Cell><Cell><Data ss:Type="Number">195457</Data></Cell><Cell><Data ss:Type="Number">2817.28</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">-5.71%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Oct 2024 (Festive)</Data></Cell><Cell><Data ss:Type="Number">217</Data></Cell><Cell><Data ss:Type="Number">534760</Data></Cell><Cell><Data ss:Type="Number">2887.49</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">+173.59%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Nov 2024 (Diwali)</Data></Cell><Cell><Data ss:Type="Number">212</Data></Cell><Cell><Data ss:Type="Number">432804</Data></Cell><Cell><Data ss:Type="Number">2474.96</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">-19.07%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Dec 2024</Data></Cell><Cell><Data ss:Type="Number">83</Data></Cell><Cell><Data ss:Type="Number">202229</Data></Cell><Cell><Data ss:Type="Number">2644.18</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">-53.27%</Data></Cell></Row>
   <Row>
    <Cell ss:StyleID="Header"><Data ss:Type="String">ANNUAL TOTAL</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="Number">1250</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="Number">3016165</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="Number">2781.90</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">-</Data></Cell>
   </Row>
  </Table>
 </Worksheet>
"""

    # Sheet 3: Category Performance
    cat_sheet = """ <Worksheet ss:Name="Category_Performance">
  <Table>
   <Row>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Product Category</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Orders</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Units Sold</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Delivered Revenue (₹)</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Revenue Share %</Data></Cell>
   </Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Home &amp; Kitchen</Data></Cell><Cell><Data ss:Type="Number">252</Data></Cell><Cell><Data ss:Type="Number">363</Data></Cell><Cell><Data ss:Type="Number">1155355</Data></Cell><Cell><Data ss:Type="String">38.31%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Electronics</Data></Cell><Cell><Data ss:Type="Number">233</Data></Cell><Cell><Data ss:Type="Number">353</Data></Cell><Cell><Data ss:Type="Number">748577</Data></Cell><Cell><Data ss:Type="String">24.82%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Sports &amp; Fitness</Data></Cell><Cell><Data ss:Type="Number">254</Data></Cell><Cell><Data ss:Type="Number">374</Data></Cell><Cell><Data ss:Type="Number">467812</Data></Cell><Cell><Data ss:Type="String">15.51%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Fashion &amp; Apparel</Data></Cell><Cell><Data ss:Type="Number">244</Data></Cell><Cell><Data ss:Type="Number">363</Data></Cell><Cell><Data ss:Type="Number">375735</Data></Cell><Cell><Data ss:Type="String">12.46%</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Beauty &amp; Personal Care</Data></Cell><Cell><Data ss:Type="Number">267</Data></Cell><Cell><Data ss:Type="Number">366</Data></Cell><Cell><Data ss:Type="Number">268686</Data></Cell><Cell><Data ss:Type="String">8.91%</Data></Cell></Row>
  </Table>
 </Worksheet>
"""

    # Sheet 4: Order-To-Delivery Performance
    delivery_sheet = """ <Worksheet ss:Name="Order_To_Delivery">
  <Table>
   <Row>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Courier Partner</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Assigned Shipments</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Avg Delivery Days</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">On-Time SLA %</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Delivery Rating</Data></Cell>
   </Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">DTDC Air</Data></Cell><Cell><Data ss:Type="Number">330</Data></Cell><Cell><Data ss:Type="Number">4.31</Data></Cell><Cell><Data ss:Type="String">59.57%</Data></Cell><Cell><Data ss:Type="Number">4.2</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Shadowfax Prime</Data></Cell><Cell><Data ss:Type="Number">299</Data></Cell><Cell><Data ss:Type="Number">4.31</Data></Cell><Cell><Data ss:Type="String">58.30%</Data></Cell><Cell><Data ss:Type="Number">4.1</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Delhivery Surface</Data></Cell><Cell><Data ss:Type="Number">306</Data></Cell><Cell><Data ss:Type="Number">4.34</Data></Cell><Cell><Data ss:Type="String">58.74%</Data></Cell><Cell><Data ss:Type="Number">4.1</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">BlueDart Express</Data></Cell><Cell><Data ss:Type="Number">315</Data></Cell><Cell><Data ss:Type="Number">4.46</Data></Cell><Cell><Data ss:Type="String">56.99%</Data></Cell><Cell><Data ss:Type="Number">4.0</Data></Cell></Row>
   <Row></Row>
   <Row>
    <Cell ss:StyleID="SubHeader"><Data ss:Type="String">Payment Method</Data></Cell>
    <Cell ss:StyleID="SubHeader"><Data ss:Type="String">Orders</Data></Cell>
    <Cell ss:StyleID="SubHeader"><Data ss:Type="String">Return Rate %</Data></Cell>
    <Cell ss:StyleID="SubHeader"><Data ss:Type="String">Cancellation %</Data></Cell>
    <Cell ss:StyleID="SubHeader"><Data ss:Type="String">Risk Assessment</Data></Cell>
   </Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">UPI (Prepaid)</Data></Cell><Cell><Data ss:Type="Number">574</Data></Cell><Cell><Data ss:Type="String">4.88%</Data></Cell><Cell><Data ss:Type="String">2.96%</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">Low Risk (92% Fulfillment)</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Credit Card (Prepaid)</Data></Cell><Cell><Data ss:Type="Number">301</Data></Cell><Cell><Data ss:Type="String">3.65%</Data></Cell><Cell><Data ss:Type="String">4.32%</Data></Cell><Cell ss:StyleID="HighlightGreen"><Data ss:Type="String">Low Risk (92% Fulfillment)</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">Cash on Delivery (COD)</Data></Cell><Cell><Data ss:Type="Number">208</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">16.83%</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">16.35%</Data></Cell><Cell ss:StyleID="HighlightRed"><Data ss:Type="String">HIGH RISK (33% Non-Fulfillment)</Data></Cell></Row>
  </Table>
 </Worksheet>
"""

    # Sheet 5: Excel Formulas Guide
    formulas_sheet = """ <Worksheet ss:Name="Excel_Formulas_Guide">
  <Table>
   <Row>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Formula Name</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Formula Syntax</Data></Cell>
    <Cell ss:StyleID="Header"><Data ss:Type="String">Usage in Project</Data></Cell>
   </Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">SUMIFS</Data></Cell><Cell><Data ss:Type="String">=SUMIFS(Cleaned_Orders!O:O, Cleaned_Orders!C:C, "2024-10", Cleaned_Orders!Q:Q, "Delivered")</Data></Cell><Cell><Data ss:Type="String">Monthly delivered revenue calculation</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">COUNTIFS</Data></Cell><Cell><Data ss:Type="String">=COUNTIFS(Cleaned_Orders!P:P, "Cash on Delivery", Cleaned_Orders!Q:Q, "Returned")</Data></Cell><Cell><Data ss:Type="String">COD return order count</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">AVERAGEIFS</Data></Cell><Cell><Data ss:Type="String">=AVERAGEIFS(Cleaned_Orders!T:T, Cleaned_Orders!R:R, "DTDC Air")</Data></Cell><Cell><Data ss:Type="String">Average delivery lead time per courier</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">VLOOKUP</Data></Cell><Cell><Data ss:Type="String">=VLOOKUP(A2, Cleaned_Orders!A:V, 15, FALSE)</Data></Cell><Cell><Data ss:Type="String">Fetch Net Revenue by Order ID</Data></Cell></Row>
   <Row><Cell ss:StyleID="BoldText"><Data ss:Type="String">MoM Growth Formula</Data></Cell><Cell><Data ss:Type="String">=(C3 - C2) / C2</Data></Cell><Cell><Data ss:Type="String">Month-over-month revenue percentage change</Data></Cell></Row>
  </Table>
 </Worksheet>
"""

    content = xml_header
    content += generate_sheet("Cleaned_Orders", clean_rows)
    content += monthly_sheet
    content += cat_sheet
    content += delivery_sheet
    content += formulas_sheet
    content += "</Workbook>"

    out_file = os.path.join(DATA_DIR, "ecommerce_sales_workbook.xls")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated Excel Workbook: {out_file}")

if __name__ == "__main__":
    build_excel_workbook()
