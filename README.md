# Real-Time Sales Analytics System

## Project Overview

This project demonstrates a complete real-time sales analytics pipeline that simulates live business data and converts it into meaningful insights through an interactive dashboard.

The system continuously generates sales data using Python, stores it in a SQLite database, and visualizes it in Power BI with near real-time updates. It reflects real-world business scenarios where continuous data monitoring is essential for decision-making.

---

## Objectives

* Build a real-time data simulation system
* Store and manage data using a database
* Develop an interactive dashboard for analysis
* Track key performance indicators (KPIs)

---

## Tech Stack

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Data generation and automation |
| SQLite     | Data storage                   |
| Pandas     | Data processing                |
| Power BI   | Data visualization             |

---

## Key Features

* Continuous real-time data generation
* Automated database updates
* Interactive Power BI dashboard
* KPI tracking (sales, revenue, trends)
* Near real-time data visualization

---

## System Architecture

```text
Python Script → SQLite Database → Power BI Dashboard
```

---

## Project Structure

```text
real-time-sales-analytics/
│── data_generator.py
│── sales.db
│── dashboard.pbix
│── README.md
```

---

## Dashboard Insights

* Sales trends over time
* Revenue analysis
* Product or category performance
* Dynamic KPI tracking

---

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/real-time-sales-analytics.git
cd real-time-sales-analytics
```

### 2. Install Dependencies

```bash
pip install pandas
```

### 3. Run the Data Generator

```bash
python data_generator.py
```

### 4. Open Power BI Dashboard

* Open the `dashboard.pbix` file
* Refresh the dataset to view updated data

---

## Screenshots

<img width="1307" height="729" alt="image" src="https://github.com/user-attachments/assets/e626e493-92c5-42c4-aaa9-9ae9215fbf11" />
<img width="1354" height="807" alt="image" src="https://github.com/user-attachments/assets/f5b8dbe8-529a-4c6f-a5fa-ec07b489603c" />


## Use Cases

* Business intelligence projects
* Real-time monitoring systems
* Data analytics learning
* Dashboard development practice

## Future Enhancements

* Cloud integration (AWS or Azure)
* Web-based dashboard deployment
* Machine learning for sales prediction
* Real-time alert system

## Conclusion

This project demonstrates how real-time data can be generated, stored, and visualized effectively. It provides a strong foundation for building scalable analytics solutions and supports data-driven decision-making.
