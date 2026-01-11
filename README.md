# 📊 AdWords Data Analysis Pipeline

[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0+-green.svg)](https://pandas.pydata.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive data analysis project demonstrating real-world AdWords campaign data processing, analysis, and visualization. This end-to-end pipeline showcases ETL workflows, data transformation, and business intelligence capabilities perfect for marketing analytics.

![Traffic Distribution](traffic_distribution.png)

## 🎯 Project Overview

This project analyzes Google AdWords traffic data to uncover:
- **Performance Trends**: Track keyword effectiveness over time
- **Cost Optimization**: Identify high-ROI and underperforming keywords
- **Strategic Insights**: Discover expansion opportunities and budget allocation recommendations

**Key Stats from Analysis:**
- 📈 18,672 total visitors analyzed
- 💰 $64,838 total campaign spend
- 🎯 Position 2.53 average (excellent visibility)
- 🔍 10 unique keywords tracked

---

## 🚀 Features

✅ **Data Processing Pipeline**
- Excel data extraction and transformation
- Python-based data cleaning with Pandas
- Automated keyword ID generation and mapping

✅ **Advanced Analytics**
- ROI and efficiency calculations
- Position trend analysis
- Competition vs. difficulty correlation
- Traffic cost optimization insights

✅ **Professional Visualizations**
- 7 publication-ready charts and graphs
- Interactive data exploration
- Trend analysis and distributions

✅ **Strategic Recommendations**
- Budget optimization opportunities
- Position improvement targets
- Market expansion strategies

---

## 📁 Project Structure

```
├── Raw_data.xlsx                           # Source AdWords export data
├── Keyword_Script.ipynb                    # Data processing notebook
├── data_analysis_visualizations.py         # Complete analysis script
├── ANALYSIS_SUMMARY.md                     # Executive summary report
├── keyword.csv                             # Lookup table: Keywords
├── search_volume.csv                       # Lookup table: Search volumes
├── keyword_difficulty.csv                  # Lookup table: Difficulty scores
├── website_traffic_data.csv                # Main fact table
├── Traffic Data SQL script.sql             # Database schema
├── LICENSE                                 # MIT License
└── *.png                                   # Generated visualizations
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.13** | Core programming language |
| **Pandas** | Data manipulation and analysis |
| **NumPy** | Numerical computations |
| **Matplotlib** | Data visualization |
| **Seaborn** | Statistical graphics |
| **Jupyter** | Interactive development |
| **Excel** | Data formulas (VLOOKUP, SUMIF, AVERAGEIF) |

---

## 📊 Key Insights

### Top Performers
- **Best Traffic**: PMP certification keyword (4,253 visitors)
- **Most Efficient**: Brand keywords showing infinite ROI (zero-cost traffic)
- **Best Position**: Average 2.53 (top 3 results)

### Opportunities Identified
1. **Optimization**: 4 keywords with position >5 generating high traffic
2. **Budget Review**: 5 keywords with high cost but low performance
3. **Expansion**: 59 low-competition keywords with high search volume

### Strategic Recommendations
- Diversify beyond PMP keyword concentration
- Increase bids on high-position, high-traffic keywords
- Reallocate budget from underperforming variations

---

## 🎨 Visualizations Generated

1. **traffic_vs_cpc.png** - Traffic vs CPC scatter plot (colored by competition)
2. **top_keywords_traffic.png** - Top 15 keywords by traffic volume
3. **top_keywords_cost.png** - Top 15 keywords by campaign cost
4. **position_analysis.png** - Position distribution and trend analysis
5. **competition_difficulty_analysis.png** - Competition vs difficulty matrix
6. **traffic_distribution.png** - Traffic share pie chart
7. **cpc_traffic_by_position.png** - CPC and traffic by position range

---

## 🚦 Getting Started

### Prerequisites

```bash
Python 3.9+
pip (Python package manager)
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/ayushgurjar13/Adword-Data-Analysis.git
cd Adword-Data-Analysis
```

2. **Create virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
# or
source .venv/bin/activate  # On Linux/Mac
```

3. **Install dependencies**
```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

### Running the Analysis

**Option 1: Run Complete Analysis**
```bash
python data_analysis_visualizations.py
```

This will:
- Load and process all data files
- Generate comprehensive metrics
- Create 7 visualization files
- Display key insights in terminal

**Option 2: Interactive Jupyter Notebook**
```bash
jupyter notebook Keyword_Script.ipynb
```

Run cells sequentially to:
- Load raw data from Excel
- Process and transform data
- Generate keyword mappings
- Export clean CSV files

---

## 📈 Analysis Workflow

```mermaid
graph LR
    A[Raw Excel Data] --> B[Python Processing]
    B --> C[Clean CSV Tables]
    C --> D[Data Analysis]
    D --> E[Visualizations]
    D --> F[Insights Report]
```

### Step-by-Step Process

1. **Data Extraction**: Load Raw_data.xlsx with pandas
2. **Transformation**: Create keyword IDs, normalize columns
3. **Enrichment**: Calculate aggregates (SUMIF, AVERAGEIF logic)
4. **Analysis**: Compute ROI, efficiency, trends
5. **Visualization**: Generate publication-ready charts
6. **Reporting**: Create executive summary with recommendations

---

## 📊 Data Schema

### Fact Table: `website_traffic_data.csv`
Contains all AdWords metrics per keyword-date combination

| Column | Description |
|--------|-------------|
| Title | Campaign title |
| Keyword | Search keyword |
| Keyword ID | Foreign key to keyword table |
| Position | Current ranking position |
| Search Volume | Monthly search volume |
| CPC | Cost per click ($) |
| Traffic | Visitor count |
| Traffic Cost | Total cost ($) |
| Competition | Competition score (0-1) |
| Keyword Difficulty | SEO difficulty score |

### Lookup Tables
- **keyword.csv**: Unique keywords with IDs
- **search_volume.csv**: Aggregated search volumes
- **keyword_difficulty.csv**: Average difficulty scores

---

## 💼 Business Value

This project demonstrates:

✅ **For Data Analysts**: ETL pipeline design, data modeling, and visualization skills

✅ **For Marketing Teams**: Campaign optimization, ROI analysis, budget allocation

✅ **For Stakeholders**: Clear insights, actionable recommendations, visual storytelling

✅ **For Students**: Real-world data analytics workflow from raw data to insights

---

## 📝 Key Metrics Calculated

```python
# Sample calculations from the analysis
Total Traffic = SUM(Traffic)
Average CPC = AVERAGE(CPC)
ROI = (Traffic - Traffic_Cost) / Traffic_Cost * 100
Efficiency = Traffic / (Traffic_Cost + 1)
Position Change = Previous_Position - Current_Position
```

---

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Ayush Gurjar**

[![GitHub](https://img.shields.io/badge/GitHub-ayushgurjar13-black?style=flat&logo=github)](https://github.com/ayushgurjar13)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat&logo=linkedin)](https://linkedin.com/in/ayushgurjar13)

---

## 🌟 Acknowledgments

- Original dataset inspired by real AdWords campaigns
- Built as part of data analytics portfolio
- Uses industry-standard tools and best practices

---

## 📞 Contact

For questions or collaboration opportunities:
- 📧 Email: [Your Email]
- 💼 LinkedIn: [Your Profile]
- 🐙 GitHub Issues: [Report Here](https://github.com/ayushgurjar13/Adword-Data-Analysis/issues)

---

<div align="center">

**⭐ Star this repo if you found it helpful!**

Made with ❤️ by Ayush Gurjar

</div>
