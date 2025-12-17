# Project Overview 
Made an automated AI-analytics pipeline to address the critical order management inefficiencies and inventory shortages for AtliQ Mart , a growing organic food manufacturer operating in Gujarat and New Jersey, calculated useful metrics (OTIF,Line fill rate) to identify the root cause of customer dissatisfaction resulting from an immature supply chain 

## Technical Architecture:
The pipeline simulates a "live" data environment rather than static file analysis:
Vendor Emails (Gmail) ➡ N8N (AI Agent) ➡ PostgreSQL (Supabase) ➡ Quadratic (AI Analysis)
• Data Source: Daily sales files (CSV) sent via email (Transactions & Line Items).
• ETL Agent: N8N monitors the inbox, parses attachments, cleans data, and ingests it into the database.
• Storage: Supabase (PostgreSQL) stores data in a Star Schema format.
• Analytics: Quadratic (AI-Powered Spreadsheet) connects to the DB to run SQL queries and generate Python code for KPI calculation

##  Key Performance Indicators (KPIs):
Using domain knowledge, the following metrics were calculated to assess supply chain reliability:
1. OTIF (On-Time In-Full): A strict reliability metric tracking the percentage of orders delivered perfectly on the agreed date with the exact quantity. Note: If even one line item fails, the whole order fails OTIF.
2. Line Fill Rate: The ratio of order lines delivered successfully vs. total lines ordered.
3. Volume Fill Rate: The ratio of total quantity delivered vs. total quantity ordered.
4. On-Time Delivery: Tracks warehouse and distribution performance based on delivery dates

## Implementation details :
1. AI Agentic Workflow (N8N)
• Configured a Gmail Trigger to filter emails with the subject daily sales.
• Built a parser to handle inconsistent date formats (converting ddmm to standard ISO format) before database insertion.
• Implemented automated insertion into Fact Tables (fact_orders_aggregate, fact_order_lines).
2. Data Engineering (PostgreSQL)
• Designed a Star Schema optimized for analytics:
    ◦ Fact Tables: Transactional data (Orders, Order Lines).
    ◦ Dimension Tables: Static data (dim_customers, dim_products).
3. AI-Driven Analysis (Quadratic)
• Text-to-Code: Used natural language prompts to generate a Date Table (Python) for time-series analysis.
• API Integration: Automated the retrieval of live exchange rates to standardize sales figures across India (INR) and USA (USD) regions.
• Validation: Manually validated AI-generated Python code against domain concepts to ensure calculation accuracy (preventing AI hallucinations).

## Project Insights :
• The AI Mindset: Moved beyond manual work to building automated "agents" that handle repetitive tasks.
• AI Validation: Learned that AI models can "hallucinate" code; having fundamental Python and Domain knowledge is essential to audit AI outputs.
• Supply Chain Domain: Gained deep understanding of B2B supply chain metrics.

datasource : codebasics
