# KDP Paperback Spine Width Calculator - Build Status

## What Was Built

A Python CLI tool that computes KDP paperback spine width, bleed margins, and cover canvas pixel dimensions from page count and paper type.

### Files Created

| File | Purpose |
|------|---------|
| `spine_calc.py` | Core calculation module with paper type lookup |
| `spine_calc_cli.py` | CLI entrypoint with argparse |
| `tests/test_spine_calc.py` | 29 pytest test cases |
| `README.md` | Usage documentation with examples |
| `LICENSE` | MIT License (c) 2026 Asdale Dynamics, LLC |
| `idea.md` | Project idea validation document |
| `STATUS.md` | This build report |

### Features

- **6 paper types**: 60#, 70#, 75#, 80# white, cream, kraft
- **Spine width calculation** based on pages-per-inch specs
- **Cover canvas dimensions** with 0.125" standard bleed
- **Pixel output** at 300 DPI for design software
- **Text and JSON output** formats
- **Offline operation** - no API keys or internet required

## How to Run

### CLI Usage

```bash
# List paper types
python3 spine_calc_cli.py --list-papers

# Basic calculation
python3 spine_calc_cli.py --pages 300 --paper "60# white" --width 6 --height 9

# JSON output
python3 spine_calc_cli.py --pages 500 --paper cream --width 6.5 --height 9.5 --json

# Get paper info
python3 spine_calc_cli.py --paper-info "60# white"
```

### Python API

```python
from spine_calc import calculate

result = calculate(
    pages=300,
    paper_type="60# white",
    cover_width=6.0,
    cover_height=9.0
)

print(result["spine_width_in"])  # 0.33
print(result["cover_dimensions"]["total_width_px"])  # 3699
```

### Running Tests

```bash
python3 -m pytest tests/ -v
# 29 passed in 0.05s
```

## Verification Results

| Check | Status |
|-------|--------|
| Spine width calculations | ✅ Verified |
| Cover dimensions with bleed | ✅ Verified |
| Pixel dimensions at 300 DPI | ✅ Verified |
| All 6 paper types | ✅ Verified |
| Invalid input handling | ✅ Verified |
| JSON output format | ✅ Verified |
| CLI help and examples | ✅ Verified |
| pytest test suite (29 tests) | ✅ All passed |
| LICENSE file | ✅ Created |
| README.md | ✅ Created with usage section |
| Git commit | ✅ main branch |

## Known Gaps

- No GUI interface (CLI-only)
- No image export (dimensions only)
- No KDP template generation (dimensions only)
- No batch processing of multiple books
- No printer-specific bleed adjustment (fixed 0.125")

## Author Credit

Built by Dylan Asdale for ASDALE DYNAMICS, LLC  
Indiana LLC formed October 2026  
KDP tools for indie authors publishing beginner-friendly AI guides

---

**Status**: READY FOR USE  
**Tests**: 29/29 passing  
**License**: MIT (c) 2026 Asdale Dynamics, LLC