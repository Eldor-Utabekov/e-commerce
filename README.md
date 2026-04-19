# 📊 E-commerce Sales Analysis & Dashboard
<img width="1316" height="720" alt="image" src="https://github.com/user-attachments/assets/4f17ec29-873f-4c99-959f-e2dc1cfbf3ba" />
<img width="1315" height="741" alt="image" src="https://github.com/user-attachments/assets/cc02b69b-c9f2-43f0-bb37-56f91033e2a1" />



This project analyzes e-commerce sales data using SQL and Python, and presents business insights through an interactive Power BI dashboard.

## Goals
- Analyze sales performance
- Identify top products and customer segments
- Track revenue trends
- Build an interactive dashboard for decision-making
### Core Finding

The analysis uncovered a critical business issue:

> **A “Retention–Logistics Gap” where delivery performance directly impacts customer satisfaction, retention, and ultimately revenue.**

Despite strong revenue performance (£16.87M), the business is heavily reliant on acquisition, with **~94% of customers making only one purchase**, indicating a structurally weak retention model.

---

## Business Problem

The business demonstrates strong top-line growth, but lacks visibility into:

- Drivers of **customer churn and low retention**
- Impact of **logistics performance on customer satisfaction**
- Sustainability of revenue given **low repeat purchase rates**
- Operational inefficiencies affecting **cost and delivery performance**

---

## Data & Modeling

### Data Sources

- Orders & Order Items  
- Customers  
- Products & Categories  
- Sellers  
- Payments  
- Reviews  
- Delivery & logistics data  

---

### Data Engineering Approach

A structured **multi-layer ETL pipeline** was implemented:

- **Bronze Layer:** Raw ingestion of 9 normalized tables  
- **Silver Layer:** Data cleaning, validation, feature engineering  
- **Gold Layer:** Business-ready star schema  

---

### Final Data Model (Star Schema)

- `fact_orders` (1 row per order, aggregated revenue)
- `dim_customers`
- `dim_products`
- `dim_sellers`
- `dim_date`

#### Key Transformations

- Aggregated multi-payment transactions into unified revenue  
- Engineered delivery KPIs (delivery time, delay flags)  
- Standardized categories and geography  
- Ensured consistent granularity and removed duplication  

---

## Dashboard Structure & Insights

### 📍 Page 1: Executive Overview — *Business Pulse*

**Key Insights:**
- Total Revenue reached **£16.87M**, with a clear growth trend  
- Noticeable **volatility** and recent decline (likely seasonality or incomplete data)  
- Revenue is highly concentrated in top categories (e.g., Health & Beauty, Home)

**Business Impact:**
- Growth is strong but **not diversified**, increasing risk exposure  
- Average review score (4.04) **masks underlying operational issues**

---

### 👥 Page 2: Customer Segmentation & Loyalty

**Key Insights:**
- **94% of customers are one-time buyers**
- Retention rate estimated at **~6%**
- LTV distribution is highly skewed (long-tail)
- High-value “whale” customers are often **single-purchase users**

**Business Impact:**
- Business operates as an **“acquisition treadmill”**
- Significant untapped opportunity in **retention and repeat purchases**

**Recommendations:**
- Launch loyalty programs for top spenders  
- Implement lifecycle marketing (email, CRM flows)  
- Incentivize second purchase (discount triggers, bundles)

---

### 🚚 Page 3: Operational Efficiency & Logistics

**Key Insights:**
- Strong correlation between **delivery delays and low review scores**
- Overall logistics performance improves over time, but:
  - A subset of sellers shows **chronic delays (up to 100%)**
- Geographic bottlenecks identified with delivery times exceeding **20 days**

**Business Impact:**
- Logistics is a **primary driver of customer dissatisfaction**
- Poor delivery performance directly reduces **LTV and retention**

**Recommendations:**
- Optimize or remove underperforming sellers  
- Renegotiate logistics in high-delay regions  
- Introduce delivery SLAs and monitoring

---

### 📦 Page 4: Product Portfolio Analysis

**Key Insights:**
- Identification of **High-Volume / Low-Satisfaction categories**
- Detection of **extreme freight outliers** (up to £1,000 per order)
- Products with ratings < 3.0 negatively impact overall performance

**Business Impact:**
- Margin leakage due to inefficient shipping  
- Poor product experience driving returns and churn  

**Recommendations:**
- Audit product dimension data (weight/size errors)  
- Remove or fix underperforming SKUs  
- Optimize shipping strategy for heavy/bulky items  

---

### 📈 Page 5: What-If Simulation (ROI Modeling)

**Key Insight:**
- Built a dynamic model to simulate impact of logistics improvements

**Business Impact:**
- A **50% reduction in delivery delays** could unlock:
  - ~**£1.7M additional annual revenue**
  - Higher retention and organic growth

**Value:**
- Transforms dashboard from descriptive → **decision-making tool**

---

## Key Metrics

- Total Revenue  
- Total Orders  
- Average Order Value (AOV)  
- Customer Lifetime Value (LTV)  
- Retention Rate  
- Delivery Time & Delay Rate  
- Review Score (CSAT proxy)  

---

## Strategic Recommendations

### 1. Shift from Acquisition to Retention

- Current model is unsustainable  
- Focus on increasing repeat purchase rate  

---

### 2. Fix Logistics as a Revenue Lever

- Delivery performance directly impacts:
  - Customer satisfaction  
  - Retention  
  - Revenue  

---

### 3. Prioritize High-Value Customers

- Identify top LTV segment  
- Build targeted retention strategies  

---

### 4. Optimize Product & Shipping Efficiency

- Eliminate cost outliers  
- Improve product quality signals  

---

### 5. Strengthen Seller & Regional Performance

- Remove or retrain underperforming sellers  
- Optimize logistics in high-delay regions  

---

## Technical Highlights

- Designed full **ETL pipeline (Python + SQL)**  
- Built **star schema** for scalable analytics  
- Developed advanced **DAX measures**:
  - LTV  
  - Retention  
  - What-if simulations  
- Created **interactive Power BI dashboard**:
  - 5-page structure  
  - Drill-down navigation  
  - Synchronized filters  
  - Business-focused UX  

---

## Tools Used
- SQL (data extraction & transformation)
- Python (pandas, analysis)
- Power BI (dashboard & visualization)

---
  

## Conclusion

This project demonstrates how to transform raw e-commerce data into a **strategic analytics product**.

### Final Insight:

> The business is not constrained by demand — it is constrained by retention and logistics.

Addressing these areas enables a transition from:

- ❌ One-time transactions  
- ✅ Long-term customer value  

---


