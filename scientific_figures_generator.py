#!/usr/bin/env python3
"""
Scientific Figures Generator

Generate publication-quality scientific figures from data using matplotlib/plotly
Output as editable SVG files
"""

import argparse
import json
import sys
import os
import csv
from typing import Dict, Any, List, Optional, Tuple
import re


class Config:
    """Configuration management for AI models."""
    def __init__(self, model: str = "auto"):
        self.model = model
        self.api_keys = self._load_api_keys()

    def _load_api_keys(self) -> Dict[str, Optional[str]]:
        """Load API keys from environment variables."""
        return {
            "claude": os.getenv("ANTHROPIC_API_KEY"),
            "gpt4o": os.getenv("OPENAI_API_KEY"),
            "deepseek": os.getenv("DEEPSEEK_API_KEY"),
        }


class FigureGenerator:
    """Generate scientific figures from data."""

    def __init__(self, config: Config):
        self.config = config
        self.fig_size = (8, 6)  # Default figure size in inches
        self.dpi = 100  # Default DPI

    def load_data(self, filepath: str) -> Tuple[List[str], List[Dict[str, Any]]]:
        """Load data from CSV or JSON file."""
        if filepath.endswith('.json'):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            if data:
                headers = list(data[0].keys())
            else:
                headers = []
            return headers, data
        else:
            # CSV file
            data = []
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                headers = reader.fieldnames or []
                for row in reader:
                    # Convert numeric values
                    processed_row = {}
                    for key, value in row.items():
                        try:
                            processed_row[key] = float(value)
                        except (ValueError, TypeError):
                            processed_row[key] = value
                    data.append(processed_row)
            return headers, data

    def generate_svg_from_data(self, data: List[Dict[str, Any]],
                               headers: List[str],
                               chart_type: str,
                               x_col: Optional[str] = None,
                               y_col: Optional[str] = None,
                               error_col: Optional[str] = None,
                               title: str = "Figure",
                               xlabel: str = "",
                               ylabel: str = "",
                               color: str = "#4A90E2",
                               width: int = 800,
                               height: int = 600) -> str:
        """Generate SVG figure from data using matplotlib."""

        try:
            import matplotlib
            matplotlib.use('Agg')  # Use non-interactive backend
            import matplotlib.pyplot as plt
            import numpy as np
        except ImportError:
            return self._generate_svg_without_matplotlib(data, chart_type, title)

        # Set figure size
        fig_width = width / 100
        fig_height = height / 100

        fig, ax = plt.subplots(figsize=(fig_width, fig_height))

        # Extract data
        if x_col and y_col:
            x_data = [row.get(x_col, i) for i, row in enumerate(data)]
            y_data = [float(row.get(y_col, 0)) for row in data]
            error_data = [float(row.get(error_col, 0)) for row in data] if error_col else None
        else:
            # Use first two columns
            if len(headers) >= 2:
                x_col = headers[0]
                y_col = headers[1]
                x_data = [row.get(x_col, i) for i, row in enumerate(data)]
                y_data = [float(row.get(y_col, 0)) for row in data]
            else:
                x_data = list(range(len(data)))
                y_data = [float(row.get(headers[0], 0)) if headers else 0 for row in data]
            error_data = None

        # Generate chart based on type
        if chart_type == "bar":
            if error_data:
                ax.bar(x_data, y_data, yerr=error_data, color=color,
                      capsize=5, alpha=0.8, edgecolor='black')
            else:
                ax.bar(x_data, y_data, color=color, alpha=0.8, edgecolor='black')

        elif chart_type == "line":
            ax.plot(x_data, y_data, marker='o', color=color,
                   linewidth=2, markersize=8, linestyle='-')

            if error_data:
                ax.fill_between(range(len(y_data)),
                               [y - e for y, e in zip(y_data, error_data)],
                               [y + e for y, e in zip(y_data, error_data)],
                               alpha=0.3, color=color)

        elif chart_type == "scatter":
            ax.scatter(x_data, y_data, color=color, s=100, alpha=0.7, edgecolors='black')

            # Add trend line if numeric x data
            try:
                x_numeric = [float(x) for x in x_data]
                z = np.polyfit(x_numeric, y_data, 1)
                p = np.poly1d(z)
                x_trend = np.linspace(min(x_numeric), max(x_numeric), 100)
                ax.plot(x_trend, p(x_trend), "r--", alpha=0.8, linewidth=2, label='Trend')
                ax.legend()
            except (ValueError, TypeError):
                pass

        elif chart_type == "pie":
            # For pie charts, use labels and values
            labels = [str(row.get(x_col or headers[0], f"Item {i}")) for i, row in enumerate(data)]
            sizes = y_data
            colors = plt.cm.Set3(range(len(labels)))

            wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                             colors=colors, startangle=90)
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')

        elif chart_type == "box":
            # Prepare data for box plot
            groups = {}
            for row in data:
                group = row.get(x_col or headers[0], "All")
                value = float(row.get(y_col or headers[1] if len(headers) > 1 else 0, 0))
                if group not in groups:
                    groups[group] = []
                groups[group].append(value)

            data_for_box = list(groups.values())
            box_plot = ax.boxplot(data_for_box, labels=list(groups.keys()), patch_artist=True)

            for patch in box_plot['boxes']:
                patch.set_facecolor(color)
                patch.set_alpha(0.7)

        elif chart_type == "heatmap":
            # Create heatmap matrix
            # Assume data is already in matrix form or convert
            try:
                import numpy as np

                # Try to create matrix from data
                matrix_data = []
                for row in data:
                    row_data = [float(row.get(h, 0)) for h in headers[1:]]
                    matrix_data.append(row_data)

                matrix = np.array(matrix_data)

                im = ax.imshow(matrix, cmap='RdBu_r', aspect='auto')

                # Add colorbar
                cbar = plt.colorbar(im, ax=ax)
                cbar.set_label('Value', rotation=270, labelpad=20)

                # Set ticks
                ax.set_xticks(range(len(headers) - 1))
                ax.set_yticks(range(len(data)))
                ax.set_xticklabels(headers[1:], rotation=45, ha='right')
                ax.set_yticklabels([row.get(headers[0], str(i)) for i, row in enumerate(data)])

            except Exception as e:
                ax.text(0.5, 0.5, f"Error creating heatmap:\n{str(e)}",
                       ha='center', va='center', transform=ax.transAxes)

        # Set labels and title
        if chart_type != "pie":
            if xlabel:
                ax.set_xlabel(xlabel, fontsize=12)
            elif x_col and chart_type != "box":
                ax.set_xlabel(x_col, fontsize=12)

            if ylabel:
                ax.set_ylabel(ylabel, fontsize=12)
            elif y_col and chart_type != "box":
                ax.set_ylabel(y_col, fontsize=12)

        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)

        if chart_type != "pie" and chart_type != "heatmap":
            ax.grid(True, alpha=0.3, linestyle='--')

        plt.tight_layout()

        # Save as SVG
        import io
        from matplotlib.backends.backend_svg import FigureCanvasSVG

        output = io.BytesIO()
        canvas = FigureCanvasSVG(fig)
        canvas.print_svg(output)

        svg_content = output.getvalue().decode('utf-8')

        plt.close(fig)

        return svg_content

    def _generate_svg_without_matplotlib(self, data: List[Dict[str, Any]],
                                         chart_type: str,
                                         title: str) -> str:
        """Generate SVG without matplotlib (fallback)."""
        width, height = 800, 600

        svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 {width} {height}"
     width="{width}" height="{height}">
  <style>
    text {{ font-family: Arial, sans-serif; }}
  </style>
  <rect width="{width}" height="{height}" fill="white"/>
  <text x="{width//2}" y="50" text-anchor="middle" font-size="24" font-weight="bold">
    {title}
  </text>
  <text x="{width//2}" y="{height//2}" text-anchor="middle" font-size="16" fill="#666">
    Install matplotlib for figure generation:
  </text>
  <text x="{width//2}" y="{height//2 + 30}" text-anchor="middle" font-size="14" fill="#666">
    pip install matplotlib
  </text>
</svg>'''
        return svg


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description='Generate publication-quality scientific figures from data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate bar chart from CSV
  %(prog)s generate --data results.csv --type bar --x group --y value --title "Treatment Effects" --output figure.svg

  # Generate line chart with error bars
  %(prog)s generate --data time_series.csv --type line --x time --y concentration --error std --output line.svg

  # Generate scatter plot
  %(prog)s generate --data experiment.csv --type scatter --x dose --y response --output scatter.svg

  # Generate heatmap
  %(prog)s generate --data expression.csv --type heatmap --title "Expression Heatmap" --output heatmap.svg

  # Use specific dimensions
  %(prog)s generate --data results.csv --type bar --width 1200 --height 800 --output large.svg
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Generate command
    generate_parser = subparsers.add_parser('generate', help='Generate a scientific figure')
    generate_parser.add_argument('--data', required=True, help='Data file (CSV/JSON)')
    generate_parser.add_argument('--type', choices=['bar', 'line', 'scatter', 'pie', 'heatmap', 'box', 'violin'],
                                 default='bar', help='Chart type')
    generate_parser.add_argument('--x', help='X-axis column name')
    generate_parser.add_argument('--y', help='Y-axis column name')
    generate_parser.add_argument('--error', help='Error column name (for error bars)')
    generate_parser.add_argument('--title', default='Figure', help='Figure title')
    generate_parser.add_argument('--xlabel', help='X-axis label')
    generate_parser.add_argument('--ylabel', help='Y-axis label')
    generate_parser.add_argument('--color', default='#4A90E2', help='Color (hex code or name)')
    generate_parser.add_argument('--output', required=True, help='Output SVG file path')
    generate_parser.add_argument('--width', type=int, default=800, help='Figure width (pixels)')
    generate_parser.add_argument('--height', type=int, default=600, help='Figure height (pixels)')
    generate_parser.add_argument('--dpi', type=int, default=100, help='DPI for raster elements')

    # Template command
    template_parser = subparsers.add_parser('template', help='Use predefined templates')
    template_parser.add_argument('--type', choices=['time-series', 'comparison', 'distribution', 'correlation'],
                                 required=True, help='Template type')
    template_parser.add_argument('--data', required=True, help='Data file (CSV/JSON)')
    template_parser.add_argument('--output', required=True, help='Output SVG file path')
    template_parser.add_argument('--title', help='Figure title')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Initialize
    config = Config()
    generator = FigureGenerator(config)

    # Execute command
    if args.command == 'generate':
        try:
            # Load data
            headers, data = generator.load_data(args.data)

            if not data:
                print(f"Error: No data found in {args.data}", file=sys.stderr)
                sys.exit(1)

            # Generate SVG
            svg_content = generator.generate_svg_from_data(
                data=data,
                headers=headers,
                chart_type=args.type,
                x_col=args.x,
                y_col=args.y,
                error_col=args.error,
                title=args.title,
                xlabel=args.xlabel,
                ylabel=args.ylabel,
                color=args.color,
                width=args.width,
                height=args.height
            )

            # Save SVG
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(svg_content)

            print(f"Figure generated successfully: {args.output}")
            print(f"Chart type: {args.type}")
            print(f"Data points: {len(data)}")
            print(f"You can edit this file in Inkscape, Adobe Illustrator, or any text editor.")

        except Exception as e:
            print(f"Error generating figure: {str(e)}", file=sys.stderr)
            import traceback
            traceback.print_exc()
            sys.exit(1)

    elif args.command == 'template':
        try:
            headers, data = generator.load_data(args.data)

            # Determine chart type from template
            template_chart_types = {
                'time-series': 'line',
                'comparison': 'bar',
                'distribution': 'box',
                'correlation': 'scatter'
            }

            chart_type = template_chart_types.get(args.type, 'bar')
            title = args.title or f"{args.type.replace('-', ' ').title()} Plot"

            # Auto-detect columns if not specified
            x_col = headers[0] if len(headers) > 0 else None
            y_col = headers[1] if len(headers) > 1 else None

            # Generate SVG
            svg_content = generator.generate_svg_from_data(
                data=data,
                headers=headers,
                chart_type=chart_type,
                x_col=x_col,
                y_col=y_col,
                title=title,
                width=800,
                height=600
            )

            # Save SVG
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(svg_content)

            print(f"Template figure generated successfully: {args.output}")
            print(f"Template: {args.type}")
            print(f"Chart type: {chart_type}")

        except Exception as e:
            print(f"Error generating figure: {str(e)}", file=sys.stderr)
            import traceback
            traceback.print_exc()
            sys.exit(1)


if __name__ == "__main__":
    main()
