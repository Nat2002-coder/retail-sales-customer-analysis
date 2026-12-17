Retail Sales \& Customer Behaviour Analysis



Project Overview



This project analyses simulated retail transaction data to identify sales trends, understand customer purchasing behaviour, segment customers, and discover product associations.



The project demonstrates practical data analytics skills using Python and its data analysis and visualisation libraries.



Objectives



\* Analyse retail sales performance.

\* Identify top-performing products and categories.

\* Examine monthly sales trends.

\* Segment customers using RFM analysis.

\* Discover frequently purchased product combinations using Market Basket Analysis.



Tools \& Technologies



\* Python

\* Pandas

\* NumPy

\* Matplotlib

\* Seaborn

\* Mlxtend

\* Git and GitHub



Analysis Performed



1\. Sales Analysis



\* Dataset inspection and data quality checks.

\* Revenue analysis by product and category.

\* Identification of top-selling products.

\* Monthly sales trend analysis.



2\. Customer Analysis



\* Customer purchasing behaviour.

\* Revenue contribution by customer.

\* Recency, Frequency and Monetary (RFM) analysis.

\* Customer segmentation into High Value, Potential Loyal, Needs Attention and At Risk groups.



3\. Market Basket Analysis



\* Transaction-product matrix creation.

\* Frequent itemset identification using the Apriori algorithm.

\* Association rule generation.

\* Interpretation of support, confidence and lift.



Key Findings



\* Electronics generated the highest revenue in the simulated sales dataset.

\* The Monitor was the highest-revenue product.

\* RFM analysis identified different customer segments, including high-value and at-risk customers.

\* The strongest displayed positive product association was Toaster → Blender, with a lift of approximately 1.36.



These findings are illustrative and relate only to the simulated datasets used in this project.



Visualisations



The project includes charts showing:



\* Sales by category.

\* Top 10 products by revenue.

\* Monthly sales trends.

\* Customer segments.

\* Top product associations by lift.



Project Structure



\* sales\_data.csv – simulated retail sales dataset.

\* basket\_sales\_data.csv – simulated basket transaction dataset.

\* analyse.py – sales and customer analysis.

\* market\_basket\_analysis.py – association rule analysis.

\* generate\_data.py – sales dataset generator.

\* generate\_basket\_data.py – basket dataset generator.

\* PNG files – generated visualisations.



How to Run



1\. Clone this repository.

2\. Install the required libraries:

&#x20;   pip install -r requirements.txt

3\. Run the sales analysis:

&#x20;   python analyse.py

4\. Run market basket analysis:

&#x20;   python market\_basket\_analysis.py



Data Limitations



The datasets in this project are synthetically generated and do not represent actual retailer transactions or real customers. The associations discovered are exploratory and should not be treated as evidence of real-world purchasing behaviour or causation.



Author



Nat2002-coder

