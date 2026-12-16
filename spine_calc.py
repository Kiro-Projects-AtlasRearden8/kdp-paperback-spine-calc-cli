"""
KDP Paperback Spine Width Calculator

Calculates spine width, bleed margins, and cover canvas dimensions
for Amazon KDP paperback books based on page count and paper type.
"""

# Paper types and their pages-per-inch values (from KDP specs)
PAPER_TYPES = {
    "60# white": {"pages_per_inch": 909.09, "description": "60# White Paper"},
    "70# white": {"pages_per_inch": 714.29, "description": "70# White Paper"},
    "75# white": {"pages_per_inch": 666.67, "description": "75# White Paper"},
    "80# white": {"pages_per_inch": 625.00, "description": "80# White Paper"},
    "cream": {"pages_per_inch": 769.23, "description": "Cream Paper"},
    "kraft": {"pages_per_inch": 588.24, "description": "Kraft Paper"},
}

# Bleed margin in inches (standard KDP bleed)
BLEED_INCHES = 0.125


def calculate_spine_width(pages: int, paper_type: str) -> float:
    """
    Calculate spine width in inches.

    Args:
        pages: Total number of pages (including front/back matter)
        paper_type: Key from PAPER_TYPES dict (e.g., '60# white')

    Returns:
        Spine width in inches

    Raises:
        ValueError: If paper type is unknown or pages <= 0
    """
    if pages <= 0:
        raise ValueError("Pages must be a positive integer")
    
    paper_key = paper_type.lower()
    if paper_key not in PAPER_TYPES:
        available = ", ".join(PAPER_TYPES.keys())
        raise ValueError(f"Unknown paper type '{paper_type}'. Available: {available}")
    
    pages_per_inch = PAPER_TYPES[paper_key]["pages_per_inch"]
    spine_width = pages / pages_per_inch
    return spine_width


def calculate_cover_dimensions(
    spine_width: float,
    cover_width: float,
    cover_height: float,
) -> dict:
    """
    Calculate full cover canvas dimensions with bleed margins.

    Args:
        spine_width: Spine width in inches
        cover_width: Finished cover width in inches (front cover only)
        cover_height: Cover height in inches

    Returns:
        Dict with:
            - spine_width_in: Spine width in inches
            - spine_width_px: Spine width in pixels (300 DPI)
            - cover_width_in: Finished cover width in inches
            - cover_height_in: Cover height in inches
            - total_width_in: Full cover width with spine + 2× bleed
            - total_height_in: Full cover height with bleed
            - total_width_px: Total width in pixels
            - total_height_px: Total height in pixels
            - bleed_in: Bleed margin in inches
    """
    total_width_in = (cover_width * 2) + spine_width
    total_height_in = cover_height + (BLEED_INCHES * 2)
    
    dpi = 300
    spine_width_px = round(spine_width * dpi)
    total_width_px = round(total_width_in * dpi)
    total_height_px = round(total_height_in * dpi)
    
    return {
        "spine_width_in": round(spine_width, 4),
        "spine_width_px": spine_width_px,
        "cover_width_in": cover_width,
        "cover_height_in": cover_height,
        "total_width_in": round(total_width_in, 4),
        "total_height_in": round(total_height_in, 4),
        "total_width_px": total_width_px,
        "total_height_px": total_height_px,
        "bleed_in": BLEED_INCHES,
    }


def calculate(
    pages: int,
    paper_type: str,
    cover_width: float,
    cover_height: float,
) -> dict:
    """
    Full calculation: spine width + cover dimensions.

    Args:
        pages: Total number of pages
        paper_type: Key from PAPER_TYPES dict
        cover_width: Finished cover width in inches
        cover_height: Cover height in inches

    Returns:
        Dict with spine_width_in, dimensions dict, and paper_info
    """
    spine_width = calculate_spine_width(pages, paper_type)
    dimensions = calculate_cover_dimensions(spine_width, cover_width, cover_height)
    
    paper_info = PAPER_TYPES[paper_type.lower()]
    
    return {
        "pages": pages,
        "paper_type": paper_type,
        "paper_description": paper_info["description"],
        "spine_width_in": dimensions["spine_width_in"],
        "spine_width_px": dimensions["spine_width_px"],
        "cover_dimensions": dimensions,
    }


def get_paper_types() -> list:
    """Return list of available paper type keys."""
    return list(PAPER_TYPES.keys())


def get_paper_info(paper_type: str) -> dict:
    """Return detailed info for a paper type."""
    paper_key = paper_type.lower()
    if paper_key not in PAPER_TYPES:
        raise ValueError(f"Unknown paper type: {paper_type}")
    return PAPER_TYPES[paper_key].copy()


if __name__ == "__main__":
    # Example usage
    import json
    
    result = calculate(
        pages=300,
        paper_type="60# white",
        cover_width=6.0,
        cover_height=9.0,
    )
    
    print(json.dumps(result, indent=2))