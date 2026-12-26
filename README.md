# Zippto Night Owl: are late-night orders making or losing money?

**Live dashboard:** https://zippto-night-owl.streamlit.app

## Overview
Zippto launched midnight-to-4 AM delivery in 4 cities and waived the delivery fee for a random half of users. This project tests whether night orders make money.

## Key findings
- A night order loses ₹21.52, while a day order earns ₹97.17.
- Hyderabad and Gurugram have the largest night losses.
- Free delivery raised night orders per user by 14.85%, but lowered total margin per user.
- The free-delivery lift faded to zero by week 8.

## Recommendation
End the free-delivery waiver, pause nights in Hyderabad and Gurugram, and test Bengaluru and Mumbai for 6 weeks.

## Files
- `Zippto_Night_Owl_Analysis_fixed.ipynb`: cleaning, SQL queries and analysis
- `Zippto_Night_Owl_Report.pdf`: report and CFO memo
- `dashboard/`: Streamlit app and data

## Tools
Python, pandas, MySQL, Streamlit

## Run the dashboard
```
cd dashboard
pip install -r requirements.txt
streamlit run app.py
```
