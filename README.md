# KDP Paperback Spine Width Calculator

A Python CLI that computes KDP paperback spine width, bleed margins, and cover canvas pixel dimensions from page count and paper type.

**By Dylan Asdale | ASDALE DYNAMICS, LLC**  
*Beginner-friendly AI education tools*

---

## Overview

Publishing on Amazon KDP requires precise cover dimensions with bleed margins. This calculator helps indie authors:

- Calculate spine width based on page count and paper type
- Generate full cover canvas dimensions with standard 0.125" bleed
- Output results in human-readable or JSON format
- Work completely offline—no internet or API keys needed

---

## Installation

No installation required for Python 3.7+.

```bash
# Clone the repository
git clone https://github.com/dylanasdale/kdp-paperback-spine-calc-cli.git
cd kdp-paperback-spine-calc-cli

# Verify Python version
python3 --version
# Should show Python 3.7 or higher
```

---

## Usage

### Basic Calculation

```bash
python3 spine_calc_cli.py \
    --pages 300 \
    --paper "60# white" \
    --width 6 \
    --height 9
```

Output:
```
Book: 300 pages
Paper: 60# White Paper (60# white)

Spine Width:
  0.33 inches
  99 pixels (300 DPI)

Cover Dimensions (with 0.125" bleed on all sides):
  Total Width:  12.3333 in (3700 px)
  Total Height: 9.25 in (2775 px)
  Bleed: 0.125 inches (top, bottom, left, right)

Cover Layout:
  [Back Cover] [Spine] [Front Cover]
    6.00"   +  0.3333"   +  6.00"
```

### JSON Output

```bash
python3 spine_calc_cli.py \
    --pages 500 \
    --paper cream \
    --width 6.5 \
    --height 9.5 \
    --json
```

### List Available Paper Types

```bash
python3 spine_calc_cli.py --list-papers
```

Output:
```
Available paper types:
  60# white     - 60# White Paper
  70# white     - 70# White Paper
  75# white     - 75# White Paper
  80# white     - 80# White Paper
  cream         - Cream Paper
  kraft         - Kraft Paper
```

### Get Paper Type Info

```bash
python3 spine_calc_cli.py --paper-info "60# white"
```

Output:
```
Paper: 60# white
  Description: 60# White Paper
  Pages per inch: 909.09
```

---

## Paper Types

| Paper Type | Pages Per Inch | Description |
|------------|---------------|-------------|
| `60# white` | 909.09 | 60# White Paper (most common) |
| `70# white` | 714.29 | 70# White Paper |
| `75# white` | 666.67 | 75# White Paper |
| `80# white` | 625.00 | 80# White Paper |
| `cream` | 769.23 | Cream Paper (off-white) |
| `kraft` | 588.24 | Kraft Paper (brown) |

---

## Cover Layout

The cover canvas is laid out as:

```
+------------------------------------------+
|  Back Cover  |    Spine   |  Front Cover  |  Height + 2× bleed
|              |            |               |
+------------------------------------------+
<--- Width ---><--- Spine ---><--- Width --->
```

With standard 0.125" bleed on all sides, the total height includes extra space for top/bottom bleed.

---

## Examples

### 300-Page Novel (6" × 9")
```bash
python3 spine_calc_cli.py --pages 300 --paper "60# white" --width 6 --height 9
```

### 500-Page Cookbook (6.5" × 9.5", Cream Paper)
```bash
python3 spine_calc_cli.py --pages 500 --paper cream --width 6.5 --height 9.5
```

### Large 1000-Page Reference (6" × 9", 70# White)
```bash
python3 spine_calc_cli.py --pages 1000 --paper "70# white" --width 6 --height 9
```

---

## Python API

```python
from spine_calc import calculate, calculate_spine_width, calculate_cover_dimensions

# Full calculation
result = calculate(
    pages=300,
    paper_type="60# white",
    cover_width=6.0,
    cover_height=9.0
)
print(result["spine_width_in"])  # 0.33
print(result["cover_dimensions"]["total_width_px"])  # 3700

# Just spine width
spine = calculate_spine_width(300, "60# white")

# Just cover dimensions
dims = calculate_cover_dimensions(0.33, 6.0, 9.0)
```

---

## Testing

Run the test suite with pytest:

```bash
# Install pytest if needed
pip install pytest

# Run tests
pytest tests/ -v

# Or run all tests
python3 -m pytest tests/ -v
```

---

## File Structure

```
kdp-paperback-spine-calc-cli/
├── spine_calc.py          # Core calculation logic
├── spine_calc_cli.py      # CLI entrypoint
├── tests/
│   └── test_spine_calc.py # pytest test suite
├── README.md              # This file
└── LICENSE                # MIT License
```

---

## License

MIT License  
Copyright (c) 2026 Asdale Dynamics, LLC

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.