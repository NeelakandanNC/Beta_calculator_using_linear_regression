# CAPM Beta Calculator: Linear Regression Analysis for Systematic Risk Assessment

## 📊 Project Overview

This project demonstrates advanced financial analysis skills by implementing the **Capital Asset Pricing Model (CAPM)** to calculate stock beta values using **linear regression**. The application combines statistical modeling, financial theory, and data science to provide systematic risk assessment for equity portfolios.

## 🎯 Key Skills Demonstrated

### 1. **Financial Mathematics & Theory**
- **CAPM Implementation**: Practical application of Modern Portfolio Theory
- **Beta Calculation**: Measuring systematic risk and market sensitivity
- **Risk Assessment**: Interpreting beta values for investment decisions
- **Time Series Analysis**: Working with financial time series data

### 2. **Statistical Analysis & Machine Learning**
- **Linear Regression Modeling**: Using scikit-learn for robust statistical analysis
- **Goodness of Fit Analysis**: R² evaluation for model reliability
- **Log Returns Calculation**: Proper financial returns methodology
- **Data Resampling**: Converting daily to monthly frequency for statistical stability

### 3. **Data Engineering & Processing**
- **API Integration**: Real-time financial data fetching via yfinance
- **MultiIndex DataFrame Handling**: Complex pandas data structure manipulation
- **Data Cleaning**: Missing value handling and data validation
- **Time Series Resampling**: Monthly aggregation from daily data

### 4. **Software Engineering Best Practices**
- **Modular Design**: Clean, reusable function architecture
- **Error Handling**: Robust exception management
- **User Interface**: Interactive CLI with input validation
- **Code Documentation**: Clear docstrings and comments

## 📈 Mathematical Foundation

### CAPM Beta Formula
The beta coefficient is calculated using linear regression where:

```
R_stock = α + β × R_market + ε
```

Where:
- **R_stock**: Stock returns (dependent variable)
- **R_market**: Market index returns (independent variable)  
- **β (Beta)**: Slope coefficient representing systematic risk
- **α (Alpha)**: Intercept representing excess return
- **ε**: Error term (unsystematic risk)

### Log Returns Calculation
```python
monthly_returns = np.log(monthly_prices / monthly_prices.shift(1))
```

**Advantages of Log Returns:**
- **Additive over time**: log(1+r₁) + log(1+r₂) = log((1+r₁)(1+r₂))
- **Normally distributed**: Better for statistical analysis
- **Symmetric**: Equal treatment of gains and losses
- **Continuous compounding**: More mathematically elegant

## 🔬 Technical Implementation

### 1. Data Collection & Processing
```python
def fetch_price_data(tickers, period="1y"):
    """
    Sophisticated data fetching with MultiIndex handling
    - Handles both single and multiple ticker scenarios
    - Robust column structure detection
    - Automatic fallback mechanisms
    """
```

**Key Features:**
- **MultiIndex DataFrame handling** for complex data structures
- **Automatic data validation** and missing value treatment
- **Flexible time period selection** (1y, 3y, 5y, 10y)

### 2. Statistical Modeling
```python
def calculate_beta(stock_returns, market_returns):
    """
    Linear regression implementation for beta calculation
    - Uses scikit-learn's LinearRegression for robust fitting
    - Returns both beta coefficient and R² goodness of fit
    - Handles data alignment and missing values
    """
```

**Statistical Rigor:**
- **Ordinary Least Squares (OLS)** regression via scikit-learn
- **R² coefficient determination** for model reliability assessment
- **Data alignment** ensuring matched time periods
- **Outlier-resistant monthly sampling**

### 3. Visualization & Interpretation
```python
def plot_beta_chart(beta_results, output_file='beta_chart.png'):
    """
    Professional-grade financial visualization
    - Color-coded risk classification
    - Market beta reference line
    - High-resolution export capability
    """
```

**Visualization Features:**
- **Risk-based color coding**: Green (β<1), Red (β>1), Blue (β≈1)
- **Reference line at β=1** for market comparison
- **High-resolution PNG export** for professional reporting
- **Interactive matplotlib interface**

## 📊 Beta Interpretation Framework

| Beta Range | Risk Classification | Market Relationship | Investment Implication |
|------------|-------------------|-------------------|----------------------|
| **β < 0.5** | **Low Risk** | Defensive stock | Less volatile than market |
| **0.5 ≤ β < 1.0** | **Moderate Risk** | Conservative stock | Moves with market but dampened |
| **β ≈ 1.0** | **Market Risk** | Market neutral | Mirrors market movements |
| **1.0 < β ≤ 1.5** | **Moderate High Risk** | Growth stock | Amplifies market movements |
| **β > 1.5** | **High Risk** | Aggressive stock | Highly volatile vs market |
| **β < 0** | **Negative Beta** | Hedge instrument | Inverse market correlation |

## 🎯 Model Validation & Quality Metrics

### R² Goodness of Fit Assessment
```python
r2 = model.score(X, y)  # Coefficient of Determination
```

**Interpretation Guidelines:**
- **R² > 0.7**: Excellent model fit - Beta highly reliable
- **0.5 ≤ R² ≤ 0.7**: Good fit - Beta moderately reliable  
- **0.3 ≤ R² < 0.5**: Fair fit - Beta with caution
- **R² < 0.3**: Poor fit - Beta unreliable, high idiosyncratic risk

## 🚀 Usage Examples

### Example 1: Tech Stock Portfolio Analysis
```bash
python linear_regression_beta_finder.py
# Input: AAPL, MSFT, GOOGL vs ^GSPC (S&P 500)
# Output: Beta values and risk classification
```

### Example 2: Sector-Specific Analysis
```bash
# Financial Sector vs Market
# Input: JPM, BAC, WFC vs ^GSPC
# Expected: Beta ≈ 1.2-1.5 (financials typically high-beta)
```

### Example 3: Defensive Portfolio Assessment
```bash
# Utilities Sector Analysis  
# Input: NEE, DUK, SO vs ^GSPC
# Expected: Beta < 1.0 (utilities are defensive)
```

## 📈 Sample Output Analysis

```
AAPL: Beta = 1.285, R² = 0.574
MSFT: Beta = 0.965, R² = 0.691  
GOOGL: Beta = 1.049, R² = 0.413
```

**Professional Interpretation:**
- **AAPL (β=1.285)**: 28.5% more volatile than market, aggressive growth stock
- **MSFT (β=0.965)**: Closely tracks market, high-quality R² suggests reliability
- **GOOGL (β=1.049)**: Market-neutral with moderate correlation (R²=0.413)

## 🛠️ Technical Stack

**Core Technologies:**
- **Python 3.7+**: Primary programming language
- **pandas**: Advanced data manipulation and time series analysis
- **numpy**: Numerical computing and mathematical operations
- **scikit-learn**: Machine learning and statistical modeling
- **matplotlib**: Professional financial visualization
- **yfinance**: Real-time financial data API integration

**Advanced Features:**
- **Exception handling**: Robust error management
- **Input validation**: User input sanitization
- **Memory optimization**: Efficient data structure usage
- **Cross-platform compatibility**: Windows/Mac/Linux support

## 📚 Financial Theory Context

### Modern Portfolio Theory Integration
This implementation directly supports **Modern Portfolio Theory (MPT)** by:
- **Quantifying systematic risk** through beta calculation
- **Enabling portfolio optimization** via risk-return analysis  
- **Supporting asset allocation decisions** through beta-based classification
- **Facilitating diversification strategies** by identifying correlation patterns

### CAPM Applications
- **Cost of Equity Calculation**: r_e = r_f + β(r_m - r_f)
- **Portfolio Risk Assessment**: Weighted average portfolio beta
- **Performance Attribution**: Separating systematic vs idiosyncratic risk
- **Investment Strategy Development**: Beta-based stock selection

## 🎓 Learning Outcomes Demonstrated

1. **Quantitative Finance**: Practical application of financial models
2. **Statistical Modeling**: Linear regression implementation and validation
3. **Data Science**: End-to-end data pipeline development
4. **Software Engineering**: Clean, maintainable code architecture
5. **Financial Analysis**: Professional risk assessment capabilities

## 🔧 Installation & Setup

```bash
# Install required packages
pip install yfinance pandas numpy matplotlib scikit-learn

# Run the application
python linear_regression_beta_finder.py
```

## 📄 License

This project is developed for educational and professional demonstration purposes, showcasing advanced skills in quantitative finance, statistical modeling, and financial data analysis.

---

**Author**: Financial Data Scientist | Quantitative Analyst | Python Developer
**Skills**: CAPM, Linear Regression, Time Series Analysis, Financial Modeling, Risk Management
