# Movies & the Bechdel Test Dashboard

An interactive data visualization dashboard developed using Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit for the Exploratory Data Analysis course.

**Course:** Exploratory Data Analysis  
**Instructor:** Ali Hassan Sherazi  
**Student:** Faizan Khalid  
**Roll Number:** 70180883  
**Project Type:** Individual Project

---

## 1. Dataset Information

- **Dataset Name:** Movies & Bechdel Test
- **Original File:** `movies.csv`
- **File Location:** `data/movies.csv`
- **Original Source:** FiveThirtyEight
- **Dataset Collection:** TidyTuesday (March 9, 2021)
- **Original Dataset:** 1,794 rows and 34 columns
- **Time Period:** 1970–2013

### Dataset Source Links

- **FiveThirtyEight Repository:** https://github.com/fivethirtyeight/data
- **TidyTuesday Dataset:** https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-03-09

### License and Attribution

The dataset originates from FiveThirtyEight and was shared through TidyTuesday. FiveThirtyEight states that its datasets are available under the Creative Commons Attribution 4.0 International License (CC BY 4.0), unless otherwise noted.

The dataset is used for educational and exploratory data analysis purposes with attribution to its original source.

---

## 2. Data Cleaning and Preprocessing

Data cleaning and preprocessing were performed using Pandas.

The following operations were completed:

- Standardised column names.
- Removed empty, unnecessary ID, and URL columns.
- Removed 202 rows with missing IMDb details.
- Corrected HTML text encoding issues, such as `&amp;`.
- Converted runtime values into numeric format.
- Converted IMDb vote counts into numeric format.
- Converted the release date column into datetime format.
- Created additional columns:
  - `primary_genre`
  - `primary_country`
  - `bechdel_result`
  - `decade`
  - Budget and gross revenue in millions.
  - `profit_m`
- Filled remaining numeric missing values using median values.

**Final cleaned dataset:**
- Records: 1,591
- Columns: 39
- Missing values after cleaning: 0

---

## 3. Technologies Used

- Python 3.13.9
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook

---

## 4. Dashboard Features

### Interactive Filters

The dashboard includes six interactive filters:

1. Date range filter.
2. Genre/category dropdown.
3. Numeric range slider.
4. Rating multi-select filter.
5. Text search for movie titles, directors, and actors.
6. Reset button to restore the default dashboard view.

All filters are connected to the dashboard visualizations.

### Key Performance Indicators (KPIs)

The dashboard displays six KPI cards:

- Total number of movies.
- Average IMDb rating.
- Average movie budget.
- Bechdel Test pass rate.
- Highest-grossing movie.
- Lowest-rated movie.

### Data Visualizations

The dashboard contains all ten required visualizations:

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

**Bonus Visualization:** Bubble Chart.

### Additional Features

- Consistent purple/mako color theme.
- Organized visualization sections.
- Cleaning report.
- Interactive filtered data table.
- CSV download functionality.
- Responsive Streamlit layout.

---

## 5. Project Folder Structure

```text
dashboard_project/
│
├── data/
│   └── movies.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── app.py
├── charts.py
├── filters.py
├── requirements.txt
└── README.md
```

---

## 6. Installation and Execution

### Step 1: Open the Project Folder

Open Anaconda Prompt and navigate to the project directory.

```bash
cd "C:\Users\Mateen Khalid\Documents\dashboard_project"
```

### Step 2: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 3: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in the default web browser.

**Note:** The project was developed and tested using Anaconda on Windows.

---

## 7. Main Exploratory Data Analysis Findings

The following findings were identified through the exploratory data analysis:

1. Approximately 44% of the movies in the cleaned dataset pass the Bechdel Test, while around 56% fail.

2. The Bechdel Test pass rate increased over the decades, from approximately 28% during the 1970s–1980s to around 48% in the 2000s.

3. Horror movies show the highest Bechdel Test pass rate at approximately 63%, while Action movies have the lowest rate at approximately 29%.

4. Movie budgets and worldwide gross revenue show a positive correlation of approximately 0.61. However, movie budgets have very little relationship with IMDb ratings.

5. Movies passing the Bechdel Test have a lower median budget (approximately $32 million) compared with movies that fail (approximately $46 million).

These findings are based on the cleaned dataset and the visualizations developed in the project.

---

## 8. Project Objective

The main objective of this project is to explore movie industry data, identify patterns and relationships, perform data cleaning, and communicate meaningful findings through an interactive dashboard.

The project demonstrates practical applications of Exploratory Data Analysis and interactive data visualization using Python.

---

**Developed by:** Faizan Khalid  
**Roll Number:** 70180883  
**Course:** Exploratory Data Analysis  
**University:** The University of Lahore