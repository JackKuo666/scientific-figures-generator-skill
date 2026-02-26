# Scientific Figures Generator

> **AI-Powered Data Visualization Tool** - Generate publication-quality scientific figures from data

## Description

Generate professional scientific figures (charts, graphs, plots) from your data using multiple AI models. This tool transforms CSV/JSON data into publication-quality, editable SVG visualizations suitable for scientific papers.

## Features

- **Multiple Chart Types**: Bar charts, line charts, scatter plots, pie charts, heatmaps, box plots, violin plots
- **Data-Driven**: Automatically create figures from CSV/JSON data files
- **Editable SVG Output**: Generate vector graphics editable in Inkscape, Illustrator, or any SVG editor
- **Multiple AI Models**: Support for Claude, GPT-4o, DeepSeek for intelligent figure generation
- **Customizable**: Adjust colors, fonts, labels, axes, styles to match journal requirements
- **Publication Ready**: High-quality output suitable for scientific journals
- **Statistical Charts**: Support for error bars, confidence intervals, regression lines

## Usage

```
/scientific-figures Generate a line chart from the data in results.csv showing temperature over time
/scientific-figures Create a bar chart comparing the means of three groups with error bars
/scientific-figures Generate a scatter plot showing the correlation between variables X and Y
/scientific-figures Create a heatmap visualization from the expression data
```

## Examples

### Generate Line Chart from CSV

```
/scientific-figures Create a line chart from time_series.csv with:
- X-axis: Time (hours)
- Y-axis: Concentration (mg/L)
- Title: Drug Concentration Over Time
- Color: Blue gradient
```

### Generate Bar Chart with Error Bars

```
/scientific-figures Generate a bar chart with:
Group A: 25 ± 3
Group B: 42 ± 5
Group C: 38 ± 4

Title: Treatment Effects
Y-axis: Response (%)
Include error bars
```

### Generate Scatter Plot

```
/scientific-figures Create a scatter plot from experimental_data.csv showing:
- X variable: Treatment_Dose
- Y variable: Response_Rate
- Add trend line
- Color by group
```

### Generate Heatmap

```
/scientific-figures Create a heatmap from expression_matrix.csv with:
- Color scheme: Blue (low) to Red (high)
- Add color scale legend
- Labels: Gene names and samples
```

## Command Reference

### generate

Generate a scientific figure from data.

| Option | Description |
|--------|-------------|
| `--data` | Data file (CSV/JSON) |
| `--type` | Chart type: bar, line, scatter, pie, heatmap, box, violin |
| `--x` | X-axis column name |
| `--y` | Y-axis column name |
| `--title` | Figure title |
| `--xlabel` | X-axis label |
| `--ylabel` | Y-axis label |
| `--color` | Color scheme |
| `--error` | Error column (for error bars) |
| `--output` | Output SVG file path |
| `--width` | Figure width (default: 800) |
| `--height` | Figure height (default: 600) |
| `--dpi` | Resolution for raster export (default: 300) |

### template

Use predefined templates for common figure types.

| Option | Description |
|--------|-------------|
| `--type` | Template type: time-series, comparison, distribution, correlation |
| `--data` | Data file |

## Chart Types

### Bar Chart
Compare categories or groups. Supports:
- Vertical/horizontal bars
- Grouped bars
- Stacked bars
- Error bars

### Line Chart
Show trends over time or continuous variables. Supports:
- Multiple lines
- Markers
- Confidence intervals
- Smooth curves

### Scatter Plot
Show correlation between two variables. Supports:
- Trend lines
- Color mapping
- Size encoding
- Multiple groups

### Pie Chart
Show proportions or percentages. Supports:
- Custom colors
- Labels
- Percentages

### Heatmap
Visualize matrix data. Supports:
- Custom color scales
- Dendrograms
- Annotations

### Box Plot
Show distributions and outliers. Supports:
- Multiple groups
- Violin overlay
- Individual points

### Violin Plot
Show probability density. Supports:
- Box plot overlay
- Split violins
- Multiple groups

## Supported Models

### Claude (Recommended)
- Best for: Complex visualizations with custom styling
- API: Anthropic Claude API

### GPT-4o
- Best for: Quick chart generation from data
- API: OpenAI API

### DeepSeek
- Best for: Cost-effective figure generation
- API: DeepSeek API

## Output Format

All outputs are in **SVG format**:
- **Editable**: Open in Inkscape, Illustrator, or text editor
- **Scalable**: Infinite resolution
- **Publication quality**: Meets journal requirements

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
  {"group": "Treatment", "value": 42.7, "error": 3.5}
]
```

## Notes

- CSV files should have headers in the first row
- JSON files should be an array of objects
- Error bars require an error column
- Color can be specified as hex code or color name
- SVG files can be edited after generation

## Related Skills

- [scientific-graphical-abstract-skill](../scientific-graphical-abstract-skill/) - Generate graphical abstracts
- [sci-data-extractor](../sci-data-extractor/) - Extract data from papers
- [pubmed-search-skill](../pubmed-search-skill/) - Search biomedical literature
