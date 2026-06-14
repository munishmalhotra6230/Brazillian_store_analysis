# 🛒 Brazilian E-Commerce Analysis

A complete end-to-end data analysis project on 100K+ real orders from Olist,
Brazil's largest e-commerce platform. Built with PostgreSQL, Python, and Streamlit.

## 📊 Dashboard Preview
![alt text](<Screenshot 2026-06-14 150301.png>) ![alt text](<Screenshot 2026-06-14 150243.png>) ![alt text](<Screenshot 2026-06-14 150249.png>) ![alt text](<Screenshot 2026-06-14 150256.png>)

## 🔍 Key Business Insights

- **SP State dominates** — São Paulo alone drives 37% of total revenue, 
  creating significant geographic concentration risk
- **Critical retention problem** — Only 3.12% of customers place repeat orders,
  far below the 20-30% industry benchmark
- **November peak** — 7,544 orders in November 2017, confirming Black Friday
  as the single biggest sales opportunity
- **Delivery vs Reviews correlation** — States with slowest delivery times
  consistently show lower review scores
- **Top seller concentration** — #1 seller generates R$507,166 vs #10 at R$185,134,
  indicating heavy dependence on few sellers

## 🛠️ Tech Stack

- **Database** — PostgreSQL
- **Analysis** — Python, Pandas, SQLAlchemy
- **Visualization** — Streamlit, Plotly
- **SQL Concepts** — JOINs, Window Functions, Subqueries, RANK(), HAVING,
  DATE functions, CASE WHEN

## 📁 Dataset

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

9 tables — 100K+ orders, 96K customers, 3K sellers

## 🗄️ Database Schema
Customers ──── Order_dataset ──── Order_items ──── Products

│                                   │

Order_payments                  Product_category

│

Order_reviews
## 📈 Queries Covered

| Query | SQL Concepts Used |
|---|---|
| Monthly orders trend | DATE functions, GROUP BY |
| Revenue by state | Window Functions, SUM() OVER() |
| Customer retention | Subquery, CASE WHEN |
| Top sellers ranking | RANK() OVER(), Subquery |
| Low rated categories | 4-table JOIN |
| Delivery time by state | EXTRACT, date arithmetic |
| Revenue by order status | CASE WHEN, GROUP BY |
| Avg order value by state | AVG, GROUP BY |

## 🚀 How to Run

**1. Clone the repo**
```bash
git clone https://github.com/yourusername/ecommerce-analysis
cd ecommerce-analysis
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Setup PostgreSQL**
- Create database `ecommerce`
- Run `load_data.py` to load all 9 CSV files

**4. Configure connection**
```python
# queries.py mein apna password daalo
engine = create_engine("postgresql://postgres:YOUR_PASSWORD@localhost:5432/ecommerce")
```

**5. Run dashboard**
```bash
streamlit run dashboard.py
```

## 📋 Requirements
pandas

sqlalchemy

streamlit

plotly

psycopg2-binary