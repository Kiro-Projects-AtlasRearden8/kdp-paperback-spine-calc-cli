#!/usr/bin/env python3
"""
KDP Paperback Spine Width Calculator - CLI

Usage:
    spine_calc_cli.py --pages N --paper TYPE --width W --height H [--json]
    spine_calc_cli.py --list-papers
    spine_calc_cli.py --help

Examples:
    spine_calc_cli.py --pages 300 --paper "60# white" --width 6 --height 9
    spine_calc_cli.py --pages 500 --paper cream --width 6.5 --height 9.5 --json
    spine_calc_cli.py --list-papers
"""

import argparse
import json
import sys

from spine_calc import calculate, get_paper_types, get_paper_info


def format_result(result: dict, json_output: bool = False) -> str:
    """Format calculation result for CLI output."""
    if json_output:
        return json.dumps(result, indent=2)
    
    lines = [
        f"Book: {result['pages']} pages",
        f"Paper: {result['paper_description']} ({result['paper_type']})",
        f"",
        f"Spine Width:",
        f"  {result['spine_width_in']:.4f} inches",
        f"  {result['spine_width_px']} pixels (300 DPI)",
        f"",
        f"Cover Dimensions (with 0.125\" bleed on all sides):",
        f"  Total Width:  {result['cover_dimensions']['total_width_in']:.4f} in ({result['cover_dimensions']['total_width_px']} px)",
        f"  Total Height: {result['cover_dimensions']['total_height_in']:.4f} in ({result['cover_dimensions']['total_height_px']} px)",
        f"  Bleed: 0.125 inches (top, bottom, left, right)",
        f"",
        f"Cover Layout:",
        f"  [Back Cover] [Spine] [Front Cover]",
        f"    {result['cover_dimensions']['cover_width_in']:.2f}\"   +  {result['spine_width_in']:.4f}\"   +  {result['cover_dimensions']['cover_width_in']:.2f}\"",
    ]
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="KDP Paperback Spine Width Calculator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  spine_calc_cli.py --pages 300 --paper "60# white" --width 6 --height 9
  spine_calc_cli.py --pages 500 --paper cream --width 6.5 --height 9.5 --json
  spine_calc_cli.py --list-papers
        """,
    )
    
    parser.add_argument(
        "--pages",
        type=int,
        help="Total number of pages (including front/back matter)",
    )
    parser.add_argument(
        "--paper",
        type=str,
        help="Paper type (e.g., '60# white', 'cream', 'kraft')",
    )
    parser.add_argument(
        "--width",
        type=float,
        help="Finished cover width in inches",
    )
    parser.add_argument(
        "--height",
        type=float,
        help="Cover height in inches",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output in JSON format",
    )
    parser.add_argument(
        "--list-papers",
        action="store_true",
        help="List available paper types",
    )
    parser.add_argument(
        "--paper-info",
        type=str,
        metavar="TYPE",
        help="Show detailed info for a paper type",
    )
    
    args = parser.parse_args()
    
    # Handle list-papers
    if args.list_papers:
        papers = get_paper_types()
        print("Available paper types:")
        for p in papers:
            info = get_paper_info(p)
            print(f"  {p:15s} - {info['description']}")
        sys.exit(0)
    
    # Handle paper-info
    if args.paper_info:
        try:
            info = get_paper_info(args.paper_info)
            print(f"Paper: {args.paper_info}")
            print(f"  Description: {info['description']}")
            print(f"  Pages per inch: {info['pages_per_inch']}")
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        sys.exit(0)
    
    # Validate required args for calculation
    if not all([args.pages, args.paper, args.width, args.height]):
        parser.print_help()
        print("\nError: --pages, --paper, --width, and --height are required", file=sys.stderr)
        sys.exit(1)
    
    # Run calculation
    try:
        result = calculate(
            pages=args.pages,
            paper_type=args.paper,
            cover_width=args.width,
            cover_height=args.height,
        )
        print(format_result(result, json_output=args.json))
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()