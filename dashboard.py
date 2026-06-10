import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path

# Shared Plotly theme helper
def apply_plotly_theme(fig, height=450, showlegend=True):
    fig.update_layout(
        font=dict(color='#000000', family='Arial, sans-serif'),
        title_font_color='#6E2121',
        title_font_size=18,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        legend=dict(font=dict(color='#000000')),
        height=height,
        showlegend=showlegend,
        margin=dict(l=20, r=20, t=50, b=30)
    )
    fig.update_xaxes(
        tickfont=dict(color='#000000'),
        title_font=dict(color='#000000'),
        gridcolor='rgba(0,0,0,0.08)',
        zerolinecolor='rgba(0,0,0,0.12)'
    )
    fig.update_yaxes(
        tickfont=dict(color='#000000'),
        title_font=dict(color='#000000'),
        gridcolor='rgba(0,0,0,0.08)',
        zerolinecolor='rgba(0,0,0,0.12)'
    )
    return fig

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="SDG 11 Analysis Dashboard",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS FOR LIGHT PINK THEME
# ============================================================================

st.markdown("""
<style>
    /* Main background and base text */
    .stApp {
        background-color: #FFF5F5;
        color: #333333;
        font-family: system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial;
        line-height: 1.45;
    }

    /* Header styling */
    .main-header {
        background: linear-gradient(135deg, #FF8A8A 0%, #FF6F6F 100%);
        padding: 1.6rem 1rem;
        border-radius: 14px;
        text-align: center;
        margin-bottom: 1.6rem;
        box-shadow: 0 6px 18px rgba(255, 111, 111, 0.12);
    }

    .main-header h1 {
        color: #FFFFFF;
        font-size: 1.9rem;
        margin: 0;
        font-weight: 700;
    }

    .main-header p {
        color: rgba(255,255,255,0.95);
        font-size: 0.98rem;
        margin-top: 0.4rem;
    }

    /* Card styling */
    .metric-card {
        background: #FFFFFF;
        border-radius: 12px;
        padding: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
        border: 1px solid rgba(0,0,0,0.06);
        text-align: center;
        transition: transform 0.22s ease;
    }

    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 24px rgba(0,0,0,0.08);
    }

    .metric-value {
        font-size: 1.9rem;
        font-weight: 700;
        color: #7A1F1F;
    }

    .metric-label {
        font-size: 0.92rem;
        color: #5A3A3A;
        margin-top: 0.4rem;
    }

    /* Insight box */
    .insight-box {
        background: linear-gradient(135deg, #FFF2F2 0%, #FFECEC 100%);
        border-left: 4px solid #D95A5A;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.8rem 0;
    }

    .insight-box h4 {
        color: #6E2121;
        margin-bottom: 0.4rem;
        font-weight: 700;
    }

    /* Section headers */
    .section-header {
        color: #6E2121;
        border-bottom: 2px solid rgba(255,111,111,0.18);
        padding-bottom: 0.45rem;
        margin: 1.1rem 0 0.8rem 0;
        font-weight: 700;
    }

    /* Sidebar styling - safer selectors */
    [data-testid="stSidebar"] {
        background-color: #FFF3F3 !important;
        color: #000000 !important;
    }

    [data-testid="stSidebar"] * {
        color: #000000 !important;
        background-color: transparent !important;
    }

    [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stSidebar"] .stMarkdown p,
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3,
    [data-testid="stSidebar"] .stMarkdown span,
    [data-testid="stSidebar"] .stMarkdown label,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] option,
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] select,
    [data-testid="stSidebar"] textarea {
        color: #000000 !important;
    }

    [data-testid="stSidebar"] .stSelectbox > div > div,
    [data-testid="stSidebar"] .stMultiSelect > div > div,
    [data-testid="stSidebar"] .stTextInput > div > div,
    [data-testid="stSidebar"] .stNumberInput > div > div,
    [data-testid="stSidebar"] .stSlider > div > div,
    [data-testid="stSidebar"] .stCheckbox > label,
    [data-testid="stSidebar"] .stRadio > div > label {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        border: 1px solid rgba(0,0,0,0.12) !important;
        border-radius: 8px !important;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .css-1wy0on6,
    [data-testid="stSidebar"] .css-1w1n5v5 {
        color: #000000 !important;
        font-weight: 600;
    }

    [data-testid="stSidebar"] input::placeholder {
        color: rgba(0,0,0,0.65) !important;
    }

    /* Button styling */
    .stButton > button {
        background-color: #FF7B7B;
        color: #FFFFFF;
        border-radius: 20px;
        border: none;
        padding: 0.45rem 1.2rem;
        font-weight: 700;
    }

    .stButton > button:hover {
        background-color: #FF6060;
        color: #FFFFFF;
    }

    /* Select box styling */
    .stSelectbox > div > div {
        background-color: #FFFFFF;
        border-radius: 8px;
        border: 1px solid rgba(0,0,0,0.06);
    }

    /* Slider styling */
    .stSlider > div > div > div {
        background-color: #FF8A8A;
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 1.25rem 0;
        color: #5A3A3A;
        font-size: 0.86rem;
        border-top: 1px solid rgba(0,0,0,0.04);
        margin-top: 1.5rem;
    }

    /* Ensure sidebar controls and labels are readable */
    div[data-testid="stSidebar"] {
        background-color: #FFF3F3 !important;
        color: #333333 !important;
    }

    div[data-testid="stSidebar"] * {
        color: #333333 !important;
    }

    div[data-testid="stSidebar"] .stSelectbox > div > div,
    div[data-testid="stSidebar"] .stMultiSelect > div > div,
    div[data-testid="stSidebar"] .stTextInput > div > div,
    div[data-testid="stSidebar"] .stNumberInput > div > div,
    div[data-testid="stSidebar"] .stDateInput > div > div {
        background-color: #FFFFFF !important;
        border: 1px solid rgba(0,0,0,0.06) !important;
        border-radius: 8px !important;
    }

    div[data-testid="stSidebar"] label,
    div[data-testid="stSidebar"] .css-1wy0on6 { /* select label fallback */
        color: #333333 !important;
        font-weight: 600;
    }

    /* Metric grid spacing */
    .metric-grid {
        display: flex;
        gap: 12px;
        align-items: stretch;
        flex-wrap: wrap;
    }
    /* Force pure black for sidebar text and form controls for maximum contrast */
    div[data-testid="stSidebar"] {
        color: #000000 !important;
    }

    div[data-testid="stSidebar"] * {
        color: #000000 !important;
        fill: #000000 !important; /* SVG icons/text */
    }

    div[data-testid="stSidebar"] input::placeholder {
        color: rgba(0,0,0,0.6) !important;
    }

    /* Dropdown option fallback */
    div[data-testid="stSidebar"] option {
        color: #000000 !important;
        background: #ffffff !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# HEADER
# ============================================================================

st.markdown("""
<div class="main-header">
    <h1>🌸 SDG 11: Sustainable Cities & Communities</h1>
    <p>Urban Slum Population Analysis | Regression Insights | Global Trends</p>
    <p style="font-size: 0.9rem; margin-top: 0.5rem;">Based on ALA3.ipynb Analysis</p>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING FUNCTION
# ============================================================================

@st.cache_data
def load_data():
    """Load and prepare data from workspace folders (archive (2) and slums folder)"""
    base = Path(__file__).resolve().parent
    archive_dir = base / 'archive (2)'
    slums_dir = base / 'share-of-urban-population-living-in-slums'

    try:
        # Load datasets (paths adjusted to current workspace)
        slums = pd.read_csv(slums_dir / 'share-of-urban-population-living-in-slums.csv')
        gdp = pd.read_csv(archive_dir / 'gdp_economy.csv')
        health = pd.read_csv(archive_dir / 'population_health.csv')
        countries = pd.read_csv(archive_dir / 'countries.csv')
        
        # Clean slum data
        slums = slums.rename(columns={
            'Entity': 'country',
            'Code': 'country_code',
            'Year': 'year',
            'Proportion of urban population living in slums (%)': 'slum_pct'
        })
        
        # Remove aggregates
        aggregates = [
            'World', 'Africa', 'Asia', 'Europe', 'Americas',
            'Least Developed Countries (LDCs)', 'Small Island Developing States (SIDS)',
            'Sub-Saharan Africa (UN SDG)', 'Latin America and the Caribbean (UN SDG)'
        ]
        slums = slums[~slums['country'].isin(aggregates)]
        slums = slums.dropna(subset=['slum_pct', 'year'])
        slums = slums[['country', 'country_code', 'year', 'slum_pct']]
        
        # Clean GDP data
        gdp = gdp.rename(columns={'country_id': 'country_code', 'year': 'year'})
        gdp_cols = ['country_code', 'year', 'gdp_per_capita_usd', 'unemployment_pct']
        gdp = gdp[[c for c in gdp_cols if c in gdp.columns]]
        gdp = gdp.dropna(subset=['gdp_per_capita_usd'])
        
        # Clean health data
        health = health.rename(columns={'country_id': 'country_code', 'year': 'year'})
        health_cols = ['country_code', 'year', 'urban_population_pct', 
                       'fertility_rate', 'life_expectancy_years']
        health = health[[c for c in health_cols if c in health.columns]]
        health = health.dropna(subset=['urban_population_pct'])
        
        # Clean countries data
        countries = countries[['country_id', 'region', 'income_level']].rename(
            columns={'country_id': 'country_code'}
        )
        
        # Merge datasets
        df = slums.merge(gdp, on=['country_code', 'year'], how='inner')
        df = df.merge(health, on=['country_code', 'year'], how='inner')
        df = df.merge(countries, on='country_code', how='left')
        
        # Add derived columns
        df['year'] = df['year'].astype(int)
        df['log_gdp'] = np.log1p(df['gdp_per_capita_usd'])
        
        return df
        
    except Exception as e:
        st.error(f"Error loading data: {e}")
        st.info("Make sure your data files are present under the workspace folders 'archive (2)' and 'share-of-urban-population-living-in-slums'")
        return pd.DataFrame()

# ============================================================================
# LOAD DATA
# ============================================================================

with st.spinner('🌸 Loading your data...'):
    df = load_data()

if df.empty:
    st.stop()

# Get available years and countries
years = sorted(df['year'].unique())
countries_list = sorted(df['country'].unique())
regions = ['All Regions'] + sorted(df['region'].dropna().unique().tolist())

# ============================================================================
# SIDEBAR FILTERS
# ============================================================================

with st.sidebar:
    st.markdown("## 🎀 Dashboard Filters")
    st.markdown("---")
    
    selected_year = st.select_slider(
        "📅 Select Year",
        options=years,
        value=years[-1]
    )
    
    selected_region = st.selectbox(
        "🌍 Select Region",
        options=regions
    )
    
    selected_country = st.selectbox(
        "🇺🇳 Select Country for Detail",
        options=countries_list
    )
    
    st.markdown("---")
    # About moved to footer for cleaner layout

# ============================================================================
# FILTER DATA
# ============================================================================

filtered_df = df[df['year'] == selected_year].copy()
if selected_region != 'All Regions':
    filtered_df = filtered_df[filtered_df['region'] == selected_region]

# ============================================================================
# KPI CARDS
# ============================================================================

st.markdown('<h2 class="section-header">✨ Key Performance Indicators</h2>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_slum = filtered_df['slum_pct'].mean() if not filtered_df.empty else 0
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{avg_slum:.1f}%</div>
        <div class="metric-label">🌆 Global Avg Slum Population</div>
        <div class="metric-label" style="font-size:0.7rem">{selected_year}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    avg_gdp = filtered_df['gdp_per_capita_usd'].mean() if not filtered_df.empty else 0
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">${avg_gdp:,.0f}</div>
        <div class="metric-label">💰 Avg GDP per Capita</div>
        <div class="metric-label" style="font-size:0.7rem">{selected_year}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    avg_fertility = filtered_df['fertility_rate'].mean() if not filtered_df.empty else 0
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{avg_fertility:.2f}</div>
        <div class="metric-label">👶 Avg Fertility Rate</div>
        <div class="metric-label" style="font-size:0.7rem">Births per woman</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    country_count = filtered_df['country'].nunique() if not filtered_df.empty else 0
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{country_count}</div>
        <div class="metric-label">📍 Countries Analyzed</div>
        <div class="metric-label" style="font-size:0.7rem">With complete data</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# GRAPH 1: WORLD MAP
# ============================================================================

st.markdown('<h2 class="section-header">🗺️ Global Distribution of Slum Populations</h2>', unsafe_allow_html=True)

if not filtered_df.empty:
    fig_map = px.choropleth(
        filtered_df,
        locations='country_code',
        color='slum_pct',
        hover_name='country',
        hover_data={
            'slum_pct': ':.1f%',
            'gdp_per_capita_usd': '$.0f',
            'fertility_rate': ':.2f',
            'urban_population_pct': ':.1f%'
        },
        locationmode='ISO-3',
        color_continuous_scale='RdYlGn_r',
        range_color=[0, 80],
        title=f'Urban Population Living in Slums ({selected_year})'
    )
    fig_map.update_geos(showframe=False, projection_type='equirectangular')
    fig_map = apply_plotly_theme(fig_map, height=550)
    fig_map.update_layout(margin=dict(l=0, r=0, t=40, b=0))
    st.plotly_chart(fig_map, use_container_width=True)
else:
    st.warning("No data available for the selected filters.")

# ============================================================================
# GRAPH 2 & 3: TOP/BOTTOM COUNTRIES
# ============================================================================

st.markdown('<h2 class="section-header">📊 Country Rankings</h2>', unsafe_allow_html=True)

if not filtered_df.empty:
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.markdown("#### 🔴 Highest Slum Rates")
        top10 = filtered_df.nlargest(10, 'slum_pct')
        fig_top = px.bar(
            top10,
            x='slum_pct',
            y='country',
            orientation='h',
            text='slum_pct',
            color='slum_pct',
            color_continuous_scale='Reds',
            labels={'slum_pct': 'Slum Population (%)', 'country': ''},
            title='Top 10 Countries'
        )
        fig_top.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig_top = apply_plotly_theme(fig_top, height=450)
        st.plotly_chart(fig_top, use_container_width=True)
    
    with col_right:
        st.markdown("#### 🟢 Lowest Slum Rates")
        bottom10 = filtered_df.nsmallest(10, 'slum_pct')
        fig_bot = px.bar(
            bottom10,
            x='slum_pct',
            y='country',
            orientation='h',
            text='slum_pct',
            color='slum_pct',
            color_continuous_scale='Greens',
            labels={'slum_pct': 'Slum Population (%)', 'country': ''},
            title='Bottom 10 Countries'
        )
        fig_bot.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig_bot = apply_plotly_theme(fig_bot, height=450)
        st.plotly_chart(fig_bot, use_container_width=True)

st.markdown("---")

# ============================================================================
# GRAPH 4 & 5: SCATTER PLOTS (Key Drivers)
# ============================================================================

st.markdown('<h2 class="section-header">📈 Key Drivers Analysis (From Regression)</h2>', unsafe_allow_html=True)

col_scat1, col_scat2 = st.columns(2)

with col_scat1:
    # GDP vs Slum Scatter
    fig_gdp = px.scatter(
        filtered_df,
        x='gdp_per_capita_usd',
        y='slum_pct',
        hover_name='country',
        log_x=True,
        size='fertility_rate',
        color='region',
        title='💰 GDP per Capita vs Slum Population',
        labels={
            'gdp_per_capita_usd': 'GDP per Capita (USD, log scale)',
            'slum_pct': 'Slum Population (%)',
            'fertility_rate': 'Fertility Rate'
        },
        trendline='ols'
    )
    fig_gdp = apply_plotly_theme(fig_gdp, height=450)
    st.plotly_chart(fig_gdp, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
        <h4>💡 Insight</h4>
        <p>Countries with higher GDP per capita have significantly lower slum populations. 
        The negative correlation (coef: -5.73, p<0.001) shows economic development is key to reducing slums.</p>
    </div>
    """, unsafe_allow_html=True)

with col_scat2:
    # Fertility vs Slum Scatter
    fig_fert = px.scatter(
        filtered_df,
        x='fertility_rate',
        y='slum_pct',
        hover_name='country',
        size='gdp_per_capita_usd',
        color='region',
        title='👶 Fertility Rate vs Slum Population',
        labels={
            'fertility_rate': 'Fertility Rate (births per woman)',
            'slum_pct': 'Slum Population (%)',
            'gdp_per_capita_usd': 'GDP per Capita'
        },
        trendline='ols'
    )
    fig_fert = apply_plotly_theme(fig_fert, height=450)
    st.plotly_chart(fig_fert, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
        <h4>💡 Insight</h4>
        <p>Fertility rate is the strongest positive driver of slum populations 
        (coef: +9.31, p<0.001). Higher birth rates create demographic pressure on housing.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# GRAPH 6: REGIONAL COMPARISON
# ============================================================================

st.markdown('<h2 class="section-header">🌏 Regional Analysis</h2>', unsafe_allow_html=True)

if not filtered_df.empty:
    # Regional box plot
    fig_regional = px.box(
        filtered_df,
        x='region',
        y='slum_pct',
        color='region',
        title=f'Distribution of Slum Rates by Region ({selected_year})',
        labels={'slum_pct': 'Slum Population (%)', 'region': 'Region'},
        color_discrete_sequence=px.colors.sequential.Pinkyl
    )
    fig_regional = apply_plotly_theme(fig_regional, height=500)
    fig_regional.update_layout(showlegend=False)
    st.plotly_chart(fig_regional, use_container_width=True)
    
    # Regional stats table
    regional_stats = filtered_df.groupby('region').agg({
        'slum_pct': ['mean', 'median', 'count'],
        'gdp_per_capita_usd': 'mean',
        'fertility_rate': 'mean'
    }).round(1)
    
    regional_stats.columns = ['Avg Slum %', 'Median Slum %', 'Countries', 'Avg GDP', 'Avg Fertility']
    regional_stats = regional_stats.sort_values('Avg Slum %', ascending=False)
    
    st.dataframe(regional_stats, use_container_width=True)

st.markdown("---")

# ============================================================================
# GRAPH 7: TREND ANALYSIS FOR SELECTED COUNTRY
# ============================================================================

st.markdown('<h2 class="section-header">📉 Country Trend Analysis</h2>', unsafe_allow_html=True)

if selected_country and selected_country in df['country'].values:
    country_history = df[df['country'] == selected_country].sort_values('year')
    
    if not country_history.empty:
        # Create subplot with multiple metrics
        fig_trend = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Slum Population Trend', 'GDP per Capita Trend', 
                           'Fertility Rate Trend', 'Urban Population Trend'),
            vertical_spacing=0.12,
            horizontal_spacing=0.1
        )
        
        # Slum trend
        fig_trend.add_trace(
            go.Scatter(x=country_history['year'], y=country_history['slum_pct'],
                      mode='lines+markers', name='Slum %',
                      line=dict(color='#E87878', width=3),
                      marker=dict(size=8, color='#FFB7B2')),
            row=1, col=1
        )
        
        # GDP trend
        fig_trend.add_trace(
            go.Scatter(x=country_history['year'], y=country_history['gdp_per_capita_usd'],
                      mode='lines+markers', name='GDP',
                      line=dict(color='#6B9E6B', width=3),
                      marker=dict(size=8, color='#9EC89E')),
            row=1, col=2
        )
        
        # Fertility trend
        fig_trend.add_trace(
            go.Scatter(x=country_history['year'], y=country_history['fertility_rate'],
                      mode='lines+markers', name='Fertility',
                      line=dict(color='#E8A87C', width=3),
                      marker=dict(size=8, color='#FFD4A8')),
            row=2, col=1
        )
        
        # Urban population trend
        fig_trend.add_trace(
            go.Scatter(x=country_history['year'], y=country_history['urban_population_pct'],
                      mode='lines+markers', name='Urban %',
                      line=dict(color='#8B9DC3', width=3),
                      marker=dict(size=8, color='#B8C5E0')),
            row=2, col=2
        )
        
        fig_trend = apply_plotly_theme(fig_trend, height=600)
        fig_trend.update_layout(title_text=f"{selected_country} - Historical Trends", showlegend=True)
        
        fig_trend.update_xaxes(title_text="Year", row=2, col=1)
        fig_trend.update_xaxes(title_text="Year", row=2, col=2)
        fig_trend.update_yaxes(title_text="Slum (%)", row=1, col=1)
        fig_trend.update_yaxes(title_text="GDP (USD)", row=1, col=2)
        fig_trend.update_yaxes(title_text="Fertility Rate", row=2, col=1)
        fig_trend.update_yaxes(title_text="Urban (%)", row=2, col=2)
        
        st.plotly_chart(fig_trend, use_container_width=True)
        
        # Current metrics for selected country
        current_data = country_history[country_history['year'] == selected_year]
        if not current_data.empty:
            current = current_data.iloc[0]
            
            st.markdown("#### 📍 Current Metrics")
            cols = st.columns(5)
            
            with cols[0]:
                st.metric("Slum Population", f"{current['slum_pct']:.1f}%")
            with cols[1]:
                st.metric("GDP per Capita", f"${current['gdp_per_capita_usd']:,.0f}")
            with cols[2]:
                st.metric("Fertility Rate", f"{current['fertility_rate']:.2f}")
            with cols[3]:
                st.metric("Urban Population", f"{current['urban_population_pct']:.1f}%")
            with cols[4]:
                le_val = current.get('life_expectancy_years', 0)
                st.metric("Life Expectancy", f"{le_val:.1f} yrs" if le_val else "N/A")
    else:
        st.warning(f"No historical data available for {selected_country}")

st.markdown("---")

# ============================================================================
# GRAPH 8: CORRELATION HEATMAP
# ============================================================================

st.markdown('<h2 class="section-header">🔗 Correlation Analysis</h2>', unsafe_allow_html=True)

if not filtered_df.empty:
    # Calculate correlations
    corr_cols = ['slum_pct', 'gdp_per_capita_usd', 'urban_population_pct', 
                 'fertility_rate', 'life_expectancy_years', 'unemployment_pct']
    available_cols = [c for c in corr_cols if c in filtered_df.columns]
    corr_matrix = filtered_df[available_cols].corr()
    
    # Create heatmap
    fig_corr = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.index,
        colorscale='RdBu',
        zmid=0,
        text=corr_matrix.values.round(2),
        texttemplate='%{text}',
        textfont={"size": 10}
    ))
    
    fig_corr = apply_plotly_theme(fig_corr, height=500)
    fig_corr.update_layout(title='Correlation Between Variables')
    
    st.plotly_chart(fig_corr, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
        <h4>📊 Correlation Insights</h4>
        <ul>
            <li><strong>Fertility Rate</strong> has the strongest positive correlation with slum populations</li>
            <li><strong>GDP per Capita</strong> shows strong negative correlation - wealthier countries have fewer slums</li>
            <li><strong>Life Expectancy</strong> is negatively correlated with slum rates</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# REGRESSION RESULTS SUMMARY
# ============================================================================

st.markdown('<h2 class="section-header">📐 Regression Results (From ALA3.ipynb)</h2>', unsafe_allow_html=True)

# Display regression coefficients from your analysis
coef_data = pd.DataFrame({
    'Variable': ['Fertility Rate', 'log(GDP per Capita)', 'Urban Population %', 
                 'Life Expectancy', 'Unemployment Rate'],
    'Coefficient': [9.31, -5.73, 0.033, -0.316, -0.161],
    'Std Error': [1.42, 1.37, 0.065, 0.229, 0.172],
    'P-value': ['<0.001', '<0.001', '0.605', '0.167', '0.352'],
    'Significant': ['✅ Yes', '✅ Yes', '❌ No', '❌ No', '❌ No']
})

st.dataframe(coef_data, use_container_width=True)

col_reg1, col_reg2 = st.columns(2)

with col_reg1:
    st.markdown("""
    <div class="insight-box">
        <h4>📈 Model Performance</h4>
        <ul>
            <li><strong>R-squared:</strong> 0.658 (65.8% explained)</li>
            <li><strong>Adjusted R-squared:</strong> 0.648</li>
            <li><strong>F-statistic:</strong> 67.23 (p<0.001)</li>
            <li><strong>Cross-validation R²:</strong> 0.617 ± 0.199</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_reg2:
    st.markdown("""
    <div class="insight-box">
        <h4>💡 Key Takeaways</h4>
        <ul>
            <li>Fertility rate is the <strong>strongest positive driver</strong> of slum growth</li>
            <li>Economic development (<strong>GDP per capita</strong>) is the strongest negative driver</li>
            <li>Urbanization alone <strong>does not predict</strong> slum prevalence</li>
            <li>Quality of urbanization matters more than speed</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================================
# DATA EXPORT
# ============================================================================

st.markdown('<h2 class="section-header">📥 Export Data</h2>', unsafe_allow_html=True)

export_cols = ['country', 'year', 'slum_pct', 'gdp_per_capita_usd',
               'urban_population_pct', 'fertility_rate', 'life_expectancy_years',
               'region', 'income_level']

available_export = [c for c in export_cols if c in filtered_df.columns]

if not filtered_df.empty:
    csv_data = filtered_df[available_export].to_csv(index=False).encode('utf-8')
    
    st.download_button(
        label="🌸 Download Filtered Data as CSV",
        data=csv_data,
        file_name=f'sdg11_slum_data_{selected_year}.csv',
        mime='text/csv'
    )

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("""
<div class="footer">
    <p>🌸 Data Source: Our World in Data | World Bank Development Indicators</p>
    <p>📊 Analysis Based On: ALA3.ipynb - SDG 11 Regression Analysis</p>
    <p>💡 Dashboard created with Streamlit & Plotly | Light Pink Theme</p>
    <hr style="border:none; border-top:1px solid rgba(0,0,0,0.06); margin:8px 0;">
    <div style="text-align:left; font-size:0.95rem; color:#333; max-width:900px; margin:0 auto;">
        <strong>About:</strong>
        <p style="margin:6px 0;">This dashboard visualizes the key drivers of urban slum populations based on regression analysis from ALA3.ipynb.</p>
        <p style="margin:4px 0;"><strong>Key Findings:</strong></p>
        <ul style="margin:4px 0 0 18px; padding:0 0 6px 0; color:#333;">
            <li>💰 GDP per Capita (negative driver)</li>
            <li>👶 Fertility Rate (positive driver)</li>
            <li>🏙️ Urbanization (not significant alone)</li>
        </ul>
    </div>
</div>
""", unsafe_allow_html=True)