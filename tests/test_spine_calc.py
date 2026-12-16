"""
Tests for KDP Paperback Spine Width Calculator
"""

import json
import pytest
from spine_calc import (
    calculate,
    calculate_spine_width,
    calculate_cover_dimensions,
    get_paper_types,
    get_paper_info,
    PAPER_TYPES,
    BLEED_INCHES,
)


class TestCalculateSpineWidth:
    """Test spine width calculations."""
    
    def test_basic_calculation(self):
        """Basic spine width calculation."""
        # 909 pages per inch for 60# white
        # 909 pages = 1 inch spine
        spine = calculate_spine_width(909, "60# white")
        assert abs(spine - 1.0) < 0.001
    
    def test_half_inch_spine(self):
        """Half inch spine for 60# white."""
        spine = calculate_spine_width(455, "60# white")
        assert abs(spine - 0.5) < 0.001
    
    def test_300_pages_60_white(self):
        """300 pages with 60# white paper."""
        spine = calculate_spine_width(300, "60# white")
        expected = 300 / 909.09
        assert abs(spine - expected) < 0.001
    
    def test_cream_paper(self):
        """Cream paper calculation."""
        spine = calculate_spine_width(500, "cream")
        expected = 500 / 769.23
        assert abs(spine - expected) < 0.001
    
    def test_invalid_pages_zero(self):
        """Zero pages should raise error."""
        with pytest.raises(ValueError, match="Pages must be a positive integer"):
            calculate_spine_width(0, "60# white")
    
    def test_invalid_pages_negative(self):
        """Negative pages should raise error."""
        with pytest.raises(ValueError, match="Pages must be a positive integer"):
            calculate_spine_width(-10, "60# white")
    
    def test_invalid_paper_type(self):
        """Unknown paper type should raise error."""
        with pytest.raises(ValueError, match="Unknown paper type"):
            calculate_spine_width(300, "unknown paper")
    
    def test_paper_type_case_insensitive(self):
        """Paper type should be case-insensitive."""
        spine1 = calculate_spine_width(300, "60# white")
        spine2 = calculate_spine_width(300, "60# White")
        spine3 = calculate_spine_width(300, "60# WHITE")
        assert spine1 == spine2 == spine3


class TestCalculateCoverDimensions:
    """Test cover dimension calculations."""
    
    def test_basic_dimensions(self):
        """Basic cover dimensions with bleed."""
        result = calculate_cover_dimensions(0.3333, 6.0, 9.0)
        
        assert result["spine_width_in"] == 0.3333
        assert result["cover_width_in"] == 6.0
        assert result["cover_height_in"] == 9.0
        assert result["bleed_in"] == BLEED_INCHES
        
        # Total width = 2× cover width + spine
        expected_total_width = (6.0 * 2) + 0.3333
        assert abs(result["total_width_in"] - expected_total_width) < 0.001
    
    def test_bleed_margin(self):
        """Verify bleed margins are applied correctly."""
        result = calculate_cover_dimensions(0.3333, 6.0, 9.0)
        
        expected_total_height = 9.0 + (BLEED_INCHES * 2)
        assert abs(result["total_height_in"] - expected_total_height) < 0.001
    
    def test_pixel_dimensions(self):
        """Verify pixel dimensions at 300 DPI."""
        result = calculate_cover_dimensions(0.3333, 6.0, 9.0)
        
        expected_spine_px = round(0.3333 * 300)
        expected_total_width_px = round(result["total_width_in"] * 300)
        expected_total_height_px = round(result["total_height_in"] * 300)
        
        assert result["spine_width_px"] == expected_spine_px
        assert result["total_width_px"] == expected_total_width_px
        assert result["total_height_px"] == expected_total_height_px
    
    def test_small_book(self):
        """Small book (100 pages)."""
        spine = calculate_spine_width(100, "60# white")
        result = calculate_cover_dimensions(spine, 5.0, 8.0)
        
        assert result["spine_width_in"] > 0
        assert result["total_width_in"] > 10.0
    
    def test_large_book(self):
        """Large book (1000 pages)."""
        spine = calculate_spine_width(1000, "60# white")
        result = calculate_cover_dimensions(spine, 6.0, 9.0)
        
        assert result["spine_width_in"] > 1.0
        assert result["total_width_in"] > 13.0


class TestCalculate:
    """Test full calculation function."""
    
    def test_full_calculation(self):
        """Complete calculation with all outputs."""
        result = calculate(300, "60# white", 6.0, 9.0)
        
        assert result["pages"] == 300
        assert result["paper_type"] == "60# white"
        assert result["spine_width_in"] > 0
        assert "cover_dimensions" in result
        assert "spine_width_px" in result
    
    def test_full_calculation_cream_paper(self):
        """Complete calculation with cream paper."""
        result = calculate(500, "cream", 6.5, 9.5)
        
        assert result["pages"] == 500
        assert result["paper_type"] == "cream"
        assert result["cover_dimensions"]["cover_width_in"] == 6.5
    
    def test_invalid_input_propagation(self):
        """Invalid inputs should raise errors."""
        with pytest.raises(ValueError):
            calculate(-100, "60# white", 6.0, 9.0)
        
        with pytest.raises(ValueError):
            calculate(300, "invalid paper", 6.0, 9.0)
    
    def test_result_structure(self):
        """Verify result has all required keys."""
        result = calculate(300, "60# white", 6.0, 9.0)
        
        expected_keys = {
            "pages", "paper_type", "paper_description",
            "spine_width_in", "spine_width_px", "cover_dimensions"
        }
        assert set(result.keys()) == expected_keys
        
        dim_keys = {
            "spine_width_in", "spine_width_px", "cover_width_in",
            "cover_height_in", "total_width_in", "total_height_in",
            "total_width_px", "total_height_px", "bleed_in"
        }
        assert set(result["cover_dimensions"].keys()) == dim_keys


class TestPaperTypes:
    """Test paper type constants and helpers."""
    
    def test_paper_types_count(self):
        """Verify we have expected number of paper types."""
        papers = get_paper_types()
        assert len(papers) == len(PAPER_TYPES)
    
    def test_get_paper_info(self):
        """Get detailed info for a paper type."""
        info = get_paper_info("60# white")
        
        assert info["pages_per_inch"] == 909.09
        assert "description" in info
    
    def test_get_paper_info_case_insensitive(self):
        """get_paper_info should be case-insensitive."""
        info1 = get_paper_info("60# white")
        info2 = get_paper_info("60# White")
        assert info1 == info2
    
    def test_get_paper_info_invalid(self):
        """Invalid paper type should raise error."""
        with pytest.raises(ValueError):
            get_paper_info("unknown")
    
    def test_all_paper_types_have_required_fields(self):
        """Each paper type must have required fields."""
        for paper_key in PAPER_TYPES:
            info = PAPER_TYPES[paper_key]
            assert "pages_per_inch" in info
            assert "description" in info


class TestIntegration:
    """Integration tests for common use cases."""
    
    def test_author_manual_example(self):
        """Test the example from the manual: 300 pages, 60# white."""
        result = calculate(300, "60# white", 6.0, 9.0)
        
        # Spine should be approximately 0.33"
        assert 0.32 < result["spine_width_in"] < 0.34
        
        # Cover dimensions
        dims = result["cover_dimensions"]
        expected_width = (6.0 * 2) + result["spine_width_in"]
        assert abs(dims["total_width_in"] - expected_width) < 0.001
    
    def test_large_novel(self):
        """Test a large 800-page novel."""
        result = calculate(800, "cream", 6.0, 9.0)
        
        # Cream paper has fewer pages per inch, so spine should be thicker
        assert result["spine_width_in"] > 0.8
    
    def test_magazine_format(self):
        """Test a smaller 5.5 x 8.5 magazine format."""
        result = calculate(200, "60# white", 5.5, 8.5)
        
        dims = result["cover_dimensions"]
        assert dims["cover_width_in"] == 5.5
        assert dims["cover_height_in"] == 8.5
    
    def test_different_paper_same_pages(self):
        """Compare different papers with same page count."""
        result_60 = calculate(500, "60# white", 6.0, 9.0)
        result_cream = calculate(500, "cream", 6.0, 9.0)
        
        # Cream has fewer pages per inch, so thicker spine
        assert result_cream["spine_width_in"] > result_60["spine_width_in"]
    
    def test_kraft_paper(self):
        """Test kraft paper calculation."""
        result = calculate(400, "kraft", 6.0, 9.0)
        
        expected_spine = 400 / 588.24
        assert abs(result["spine_width_in"] - expected_spine) < 0.001


class TestCLIOutput:
    """Test CLI output formatting."""
    
    def test_format_result_json(self):
        """JSON output format."""
        from spine_calc_cli import format_result
        
        result = calculate(300, "60# white", 6.0, 9.0)
        output = format_result(result, json_output=True)
        
        parsed = json.loads(output)
        assert parsed["pages"] == 300
        assert parsed["spine_width_in"] > 0
    
    def test_format_result_text(self):
        """Text output format."""
        from spine_calc_cli import format_result
        
        result = calculate(300, "60# white", 6.0, 9.0)
        output = format_result(result, json_output=False)
        
        assert "Book:" in output
        assert "Spine Width:" in output
        assert "Cover Dimensions (with 0.125" in output
        assert "Bleed:" in output


if __name__ == "__main__":
    pytest.main([__file__, "-v"])