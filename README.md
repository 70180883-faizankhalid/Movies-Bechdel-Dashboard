# Movies & the Bechdel Test Dashboard

An interactive data visualization dashboard developed using **Python, Streamlit, Pandas, Matplotlib, and Seaborn** for the Exploratory Data Analysis course.

**Student:** Faizan Khalid  
**Roll Number:** 70180883  
**Program:** BS Robotics and Artificial Intelligence (BSRAI)  
**University:** The University of Lahore  
**Instructor:** Sir Ali Hassan Sherazi

## Live Dashboard

[Open Movies & Bechdel Test Dashboard](https://movies-bechdel-dashboard-jxbu46jiqyz6f7samkcudm.streamlit.app/)

## GitHub Repository

[View Source Code on GitHub](https://github.com/70180883-faizankhalid/Movies-Bechdel-Dashboard)

## 1. Project Overview

The Movies & the Bechdel Test Dashboard is an interactive data analysis project that explores movie characteristics, financial performance, audience ratings, genres, and gender representation in films.

The dashboard provides two data modes: the original Movies & Bechdel Test dataset and an option to upload a custom CSV dataset. Users can explore data through interactive charts, filters, key performance indicators (KPIs), and downloadable filtered datasets.

The main objective is to identify patterns and relationships in movie data and understand how films perform financially and in terms of the Bechdel Test.

## 2. Dataset Information

- **Dataset:** Movies & Bechdel Test
- **Source:** TidyTuesday (March 9, 2021)
- **Original Dataset:** 1,794 rows and 34 columns
- **Cleaned Dataset:** 1,591 rows and 39 columns
- **Time Period:** 1970–2013

**Dataset Source:**  
https://github.com/rfordatascience/tidytuesday/tree/master/data/2021/2021-03-09

**Original Research:**  
FiveThirtyEight – The Dollars and Cents of the Bechdel Test.

## 3. Data Cleaning and Preparation

The dataset was cleaned and prepared using Pandas.

The following operations were performed:

- Standardized column names.
- Removed unnecessary ID, URL, and empty columns.
- Removed 202 records with missing IMDb rating or genre information.
- Removed 1 additional record with an invalid or missing release date.
- Converted runtime values into numeric format.
- Converted IMDb vote counts into numeric values.
- Converted release dates into datetime format.
- Fixed HTML-encoded text.
- Created additional columns, including primary genre, primary country, Bechdel result, decade, budget in millions, gross in millions, and profit.
- Filled remaining numeric missing values using median values.

After cleaning, the dataset contained **1,591 rows and 39 columns**.

## 4. Dashboard Features

### Interactive Filters

The dashboard includes six interactive filtering controls:

1. Release date range.
2. Category selection.
3. Multi-select filtering.
4. Numeric column selection and range slider.
5. Text-based movie search.
6. Reset All Filters functionality.

The reset functionality restores filters and chart selections to their default settings.

### Key Performance Indicators (KPIs)

The dashboard displays:

- Total number of movies.
- Average IMDb rating.
- Average movie budget.
- Bechdel Test pass percentage.
- Average worldwide gross earnings.
- Average movie runtime.

### Data Visualizations

The dashboard contains 10 required visualizations and one additional bonus visualization.

1. Pie Chart
2. Histogram
3. Line Chart
4. Bar Chart
5. Scatter Plot
6. Box Plot
7. Correlation Heatmap
8. Area Chart
9. Count Plot
10. Violin Plot
11. Bonus Bubble Chart

All visualizations update according to the selected filters.

### Additional Features

- Data cleaning report.
- Interactive filtered data table.
- CSV download functionality.
- Responsive Streamlit dashboard layout.
- Custom CSV dataset upload and automatic data cleaning.
- Automatic detection of date, categorical, and numeric columns.
- Reusable visualizations for uploaded datasets.

## 5. Key Insights

The analysis revealed several interesting findings:

- Approximately 44% of the movies pass the Bechdel Test, while around 56% fail.
- The Bechdel Test pass rate increased from approximately 28% in the 1970s–1980s to around 48% in the 2000s.
- Horror movies have a relatively high Bechdel Test pass rate of approximately 63%, while Action movies have a lower pass rate of approximately 29%.
- Movie budgets and worldwide gross earnings show a positive correlation of approximately 0.61.
- Movie budgets have very little relationship with IMDb ratings.
- Movies that pass the Bechdel Test have a lower median budget compared with movies that fail.

These findings provide an overview of financial performance and gender representation patterns in the selected movie dataset.

## 6. Technologies Used

- **Python:** Main programming language.
- **Streamlit:** Interactive dashboard development.
- **Pandas:** Data cleaning and manipulation.
- **Matplotlib:** Data visualization.
- **Seaborn:** Statistical visualization.
- **Jupyter Notebook:** Exploratory data analysis.
- **Git and GitHub:** Version control and source code hosting.
- **Streamlit Community Cloud:** Public dashboard deployment.

## 7. Project Structure

```text
Movies-Bechdel-Dashboard/
│
├── data/
│   └── movies.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── app.py                 # Original Movies dashboard
├── charts.py              # Original chart functions
├── app_upload.py          # Universal dashboard with CSV upload
├── charts_upload.py      # Reusable charts for uploaded datasets
├── filters.py             # Data loading, cleaning, and filtering
├── requirements.txt
└── README.md
```

## 8. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/70180883-faizankhalid/Movies-Bechdel-Dashboard.git
```

### Step 2: Open the Project Folder

```bash
cd Movies-Bechdel-Dashboard
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Dashboard

```bash
streamlit run app_upload.py
```

The dashboard will open in your default browser.

## 9. License and Data Attribution

The dataset is sourced from FiveThirtyEight through the TidyTuesday project.

FiveThirtyEight datasets are generally published under the Creative Commons Attribution 4.0 International (CC BY 4.0) license unless otherwise specified. Users should consult the original dataset source for applicable licensing and attribution details.

Dataset source:  
https://github.com/rfordatascience/tidytuesday/tree/master/data/2021/2021-03-09

## 10. Conclusion

This project demonstrates how exploratory data analysis and interactive visualization can be used to understand movie industry data.

By combining data cleaning, statistical analysis, interactive filters, and multiple visualization techniques, the dashboard provides an accessible way to explore movie performance and gender representation.

The project also demonstrates practical applications of Python-based data analysis and dashboard development.

---

**Developed by:** Faizan Khalid  
**Course:** Exploratory Data Analysis  
**University:** The University of Lahore