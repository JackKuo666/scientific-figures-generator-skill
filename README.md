# Scientific Figures Generator

> **AI-Powered Data Visualization Tool** - Generate publication-quality scientific figures from data

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview

**Scientific Figures Generator** is a Claude Code Skill designed to help researchers create professional, publication-quality scientific figures from their data. It transforms CSV/JSON data into editable SVG visualizations suitable for scientific papers.

### Key Features

- **Multiple Chart Types**: Bar charts, line charts, scatter plots, pie charts, heatmaps, box plots, violin plots
- **Data-Driven**: Automatically create figures from CSV/JSON data files
- **Editable SVG Output**: Generate vector graphics editable in Inkscape, Illustrator, or any SVG editor
- **Error Bars**: Support for error bars and confidence intervals
- **Trend Lines**: Automatic trend line calculation for scatter plots
- **Statistical Charts**: Box plots, violin plots for distribution visualization
- **Customizable**: Adjust colors, fonts, labels, axes, styles to match journal requirements
- **Publication Ready**: High-quality output suitable for scientific journals

## Installation

### Method 1: One-Click Installation via npx (Recommended)

```bash
npx skills add https://github.com/JackKuo666/scientific-figures-generator-skill.git
```

### Method 2: Git Clone

```bash
# Clone to Claude Code skills directory
git clone https://github.com/JackKuo666/scientific-figures-generator-skill.git ~/.claude/skills/scientific-figures-generator-skill
```

### Method 3: Manual Installation

1. Download the project ZIP or clone to local
2. Copy the `scientific-figures-generator-skill` folder to Claude Code skills directory:
   - **macOS/Linux**: `~/.claude/skills/`
   - **Windows**: `%USERPROFILE%\.claude\skills\`
3. Ensure the folder structure is:

```
~/.claude/skills/scientific-figures-generator-skill/
├── SKILL.md                           # Skill definition file
├── scientific_figures_generator.py    # Core generator script
├── README.md                          # Documentation
├── requirements.txt                   # Python dependencies
└── .env.example                       # Environment variable examples
```

### Install Python Dependencies

**Option 1: Using uv (Recommended - Fastest)**

```bash
# Install uv (if not already installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment and install dependencies
cd ~/.claude/skills/scientific-figures-generator-skill
uv venv
source .venv/bin/activate  # Linux/macOS
# or .venv\Scripts\activate  # Windows
uv pip install -r requirements.txt
```

**Option 2: Using conda (Best for scientific/research users)**

```bash
cd ~/.claude/skills/scientific-figures-generator-skill
conda create -n scientific-figures python=3.11 -y
conda activate scientific-figures
pip install -r requirements.txt
```

**Option 3: Using venv (Built-in)**

```bash
cd ~/.claude/skills/scientific-figures-generator-skill
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or .venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Verify Installation

Restart Claude Code or reload skills, then enter in conversation:

```
/scientific-figures
```

If installed successfully, the skill will be activated.

## Configuration

### Environment Variables (Optional)

The skill works without any configuration. API keys are optional for advanced AI-powered generation.

Create a `.env` file or set the following environment variables:

```bash
# Optional: Anthropic Claude API Key
ANTHROPIC_API_KEY="your-anthropic-api-key"

# Optional: OpenAI API Key (for GPT-4o)
OPENAI_API_KEY="your-openai-api-key"

# Optional: DeepSeek API Key
DEEPSEEK_API_KEY="your-deepseek-api-key"
```

## Usage

### Using in Claude Code

#### 1. Generate Bar Chart

```
/scientific-figures Generate a bar chart from the data:
Group A: 25 ± 3
Group B: 42 ± 5
Group C: 38 ± 4

Title: Treatment Effects
Y-axis: Response (%)
Include error bars
```

#### 2. Generate Line Chart

```
/scientific-figures Create a line chart from time_series.csv showing temperature over time
```

#### 3. Generate Scatter Plot

```
/scientific-figures Generate a scatter plot from experimental_data.csv
X variable: Treatment_Dose
Y variable: Response_Rate
Add trend line
```

#### 4. Generate Heatmap

```
/scientific-figures Create a heatmap from expression_matrix.csv
Color scheme: Blue to Red
```

### Direct Command Line Usage

#### Generate Bar Chart

```bash
# From CSV file
python scientific_figures_generator.py generate \
  --data results.csv \
  --type bar \
  --x group \
  --y value \
  --title "Treatment Effects" \
  --ylabel "Response (%)" \
  --output bar_chart.svg

# With error bars
python scientific_figures_generator.py generate \
  --data results.csv \
  --type bar \
  --x group \
  --y value \
  --error std \
  --title "Treatment Effects with Error Bars" \
  --output bar_error.svg
```

#### Generate Line Chart

```bash
# Simple line chart
python scientific_figures_generator.py generate \
  --data time_series.csv \
  --type line \
  --x time \
  --y concentration \
  --title "Drug Concentration Over Time" \
  --xlabel "Time (hours)" \
  --ylabel "Concentration (mg/L)" \
  --output line_chart.svg

# With confidence intervals
python scientific_figures_generator.py generate \
  --data time_series.csv \
  --type line \
  --x time \
  --y concentration \
  --error ci \
  --title "Concentration with 95% CI" \
  --output line_ci.svg
```

#### Generate Scatter Plot

```bash
# Scatter plot with trend line
python scientific_figures_generator.py generate \
  --data experiment.csv \
  --type scatter \
  --x dose \
  --y response \
  --title "Dose-Response Relationship" \
  --xlabel "Treatment Dose (mg/kg)" \
  --ylabel "Response Rate (%)" \
  --output scatter.svg
```

#### Generate Heatmap

```bash
python scientific_figures_generator.py generate \
  --data expression.csv \
  --type heatmap \
  --title "Gene Expression Heatmap" \
  --output heatmap.svg
```

#### Generate Box Plot

```bash
python scientific_figures_generator.py generate \
  --data distribution.csv \
  --type box \
  --x group \
  --y measurement \
  --title "Distribution by Group" \
  --output boxplot.svg
```

#### Use Templates

```bash
# Time-series template
python scientific_figures_generator.py template \
  --type time-series \
  --data time_data.csv \
  --title "Temperature Over Time" \
  --output time_series.svg

# Comparison template
python scientific_figures_generator.py template \
  --type comparison \
  --data groups.csv \
  --title "Group Comparison" \
  --output comparison.svg

# Distribution template
python scientific_figures_generator.py template \
  --type distribution \
  --data measurements.csv \
  --title "Measurement Distribution" \
  --output distribution.svg

# Correlation template
python scientific_figures_generator.py template \
  --type correlation \
  --data correlation.csv \
  --title "Variable Correlation" \
  --output correlation.svg
```

## Command Reference

### generate
Generate a scientific figure from data.

| Option | Description |
|--------|-------------|
| `--data` | Data file (CSV/JSON) (required) |
| `--type` | Chart type: bar, line, scatter, pie, heatmap, box, violin |
| `--x` | X-axis column name |
| `--y` | Y-axis column name |
| `--error` | Error column name (for error bars/confidence intervals) |
| `--title` | Figure title (default: "Figure") |
| `--xlabel` | X-axis label |
| `--ylabel` | Y-axis label |
| `--color` | Color scheme (default: "#4A90E2") |
| `--output` | Output SVG file path (required) |
| `--width` | Figure width in pixels (default: 800) |
| `--height` | Figure height in pixels (default: 600) |
| `--dpi` | DPI for raster elements (default: 100) |

### template
Use predefined templates for common figure types.

| Option | Description |
|--------|-------------|
| `--type` | Template type: time-series, comparison, distribution, correlation (required) |
| `--data` | Data file (CSV/JSON) (required) |
| `--title` | Figure title |
| `--output` | Output SVG file path (required) |

## Data Format

### CSV Format

```csv
group,value,error
Control,25.3,2.1
Treatment,42.7,3.5
Treatment2,38.2,2.8
```

### JSON Format

```json
[
  {"group": "Control", "value": 25.3, "error": 2.1},
  {"group": "Treatment", "value": 42.7, "error": 3.5},
  {"group": "Treatment2", "value": 38.2, "error": 2.8}
]
```

### Time-Series CSV

```csv
time,temperature,std
0,20.5,1.2
2,22.3,1.5
4,25.1,1.8
6,28.7,2.1
8,31.2,2.3
```

### Scatter Plot CSV

```csv
dose,response
1,15
2,28
3,45
4,62
5,78
6,85
```

## Chart Types

### Bar Chart
Compare categories or groups.

**Features:**
- Vertical bars
- Error bars support
- Multiple colors
- Custom labels

**Best for:**
- Comparing group means
- Showing categorical data
- Displaying treatment effects

### Line Chart
Show trends over time or continuous variables.

**Features:**
- Multiple lines
- Markers
- Confidence intervals (shaded areas)
- Smooth curves

**Best for:**
- Time-series data
- Continuous variables
- Trends over time

### Scatter Plot
Show correlation between two variables.

**Features:**
- Automatic trend line
- Color mapping
- Size encoding
- Multiple groups

**Best for:**
- Correlation analysis
- Dose-response relationships
- Bivariate data

### Heatmap
Visualize matrix data.

**Features:**
- Custom color scales
- Color bar legend
- Labels and annotations

**Best for:**
- Gene expression data
- Correlation matrices
- 2D density plots

### Box Plot
Show distributions and outliers.

**Features:**
- Multiple groups
- Custom colors
- Outlier detection

**Best for:**
- Distribution comparison
- Outlier identification
- Statistical summaries

### Pie Chart
Show proportions or percentages.

**Features:**
- Auto-calculated percentages
- Custom colors
- Labels and legends

**Best for:**
- Composition data
- Proportional relationships
- Simple distributions

## Output Format

All outputs are in **SVG format**:

### Benefits of SVG

- **Editable**: Open in Inkscape, Adobe Illustrator, or any text editor
- **Scalable**: Infinite resolution without quality loss
- **Publication quality**: Meets most journal requirements
- **Web-ready**: Can be embedded directly in websites

### Editing SVG

You can edit the generated SVG files in:

- **Inkscape** (Free, open-source) - Recommended
- **Adobe Illustrator** (Commercial)
- **Figma** (Web-based)
- **Any text editor** (for direct XML editing)

## Use Cases

### Case 1: Treatment Comparison

```bash
python scientific_figures_generator.py generate \
  --data clinical_trial.csv \
  --type bar \
  --x treatment_group \
  --y response_rate \
  --error std_error \
  --title "Treatment Efficacy" \
  --ylabel "Response Rate (%)" \
  --output figure1.svg
```

### Case 2: Time Course Experiment

```bash
python scientific_figures_generator.py generate \
  --data time_course.csv \
  --type line \
  --x time_point \
  --y protein_level \
  --error sem \
  --title "Protein Expression Over Time" \
  --output figure2.svg
```

### Case 3: Dose Response

```bash
python scientific_figures_generator.py generate \
  --data dose_response.csv \
  --type scatter \
  --x concentration \
  --y viability \
  --title "Cell Viability vs Drug Concentration" \
  --output figure3.svg
```

### Case 4: Gene Expression Heatmap

```bash
python scientific_figures_generator.py generate \
  --data expression_matrix.csv \
  --type heatmap \
  --title "Differential Gene Expression" \
  --output figure4.svg
```

## Project Structure

```
scientific-figures-generator-skill/
├── SKILL.md                            # Claude Code skill definition
├── scientific_figures_generator.py     # Core generator script
├── README.md                           # Documentation
├── requirements.txt                    # Python dependencies
└── .env.example                        # Environment variable examples
```

## Dependencies

- **Python 3.8+**
- **matplotlib**: Core plotting library
- **numpy**: Numerical computing
- **pandas**: Data manipulation
- **seaborn**: Advanced visualization (optional)
- **plotly**: Interactive plotting (optional)
- **scipy**: Statistical functions (optional)

## FAQ

### Q: Do I need API keys to use this skill?

**A:** No, matplotlib-based figure generation works without API keys. API keys are optional and only needed for advanced AI-powered generation.

### Q: Can I edit the generated SVG?

**A:** Yes! All SVG files are fully editable. You can open them in Inkscape, Adobe Illustrator, or any text editor.

### Q: What formats can I convert the SVG to?

**A:** SVG can be converted to PNG, PDF, EPS, and other formats using tools like Inkscape, cairosvg, or online converters.

### Q: How do I add error bars?

**A:** Include an error column in your data and use the `--error` parameter.

### Q: Can I use this for publication?

**A:** Yes, the SVG output is publication-quality. You may need to adjust fonts and colors to match journal requirements.

### Q: How do I create a multi-panel figure?

**A:** Generate individual figures and combine them in Inkscape or Illustrator.

## Troubleshooting

### Issue: "Module not found: matplotlib"

**Solution:** Install matplotlib:
```bash
pip install matplotlib
```

### Issue: "Column not found"

**Solution:** Check your column names match the CSV headers. Use `--x` and `--y` to specify column names.

### Issue: "Error parsing data"

**Solution:** Ensure your CSV has headers and consistent formatting. Check for missing values.

## Tips for Best Results

1. **Use consistent data formats**: Ensure all numeric columns contain numbers
2. **Include error values**: Add error bars for statistical rigor
3. **Specify column names**: Use `--x` and `--y` for clarity
4. **Customize labels**: Use `--xlabel` and `--ylabel` for professional appearance
5. **Choose appropriate chart types**: Match chart type to your data
6. **Edit after generation**: SVG files are fully editable, so refine as needed

## Related Projects

- [LLM-Scientific-Figures-Generator](https://github.com/JackKuo666/LLM-Scientific-Figures-Generator): Original concept project
- [scientific-graphical-abstract-skill](https://github.com/JackKuo666/scientific-graphical-abstract-skill): Generate graphical abstracts
- [sci-data-extractor](https://github.com/JackKuo666/sci-data-extractor): Extract data from scientific papers

## Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## Contact

- GitHub: [JackKuo666/scientific-figures-generator-skill](https://github.com/JackKuo666/scientific-figures-generator-skill)
- GitHub Issues: [Submit Issues](https://github.com/JackKuo666/scientific-figures-generator-skill/issues)

## License

This project is licensed under the **MIT License**.

## Acknowledgments

- Built based on the [LLM-Scientific-Figures-Generator](https://github.com/JackKuo666/LLM-Scientific-Figures-Generator) concept
- Built based on the [sci-data-extractor](https://github.com/JackKuo666/sci-data-extractor) skill template
- Figure generation powered by matplotlib
