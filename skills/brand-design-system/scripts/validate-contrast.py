#!/usr/bin/env python3
"""
WCAG Color Contrast Validator

Calculates WCAG 2.1 contrast ratios between foreground and background colors
and reports compliance with AA and AAA standards. Supports hex colors, rgb(),
hsl(), and named colors. Can validate individual color pairs or batch process
from a design tokens JSON file.

WCAG 2.1 Standards:
  - Level AA: 4.5:1 for normal text, 3:1 for large text (18pt+/14pt+ bold)
  - Level AAA: 7:1 for normal text, 4.5:1 for large text

Usage:
    python validate-contrast.py "#ffffff" "#006747"
    python validate-contrast.py "#fff" "#006747" --size large
    python validate-contrast.py --tokens tokens.json
    python validate-contrast.py --tokens tokens.json --report report.txt

Examples:
    # Validate single color pair
    python validate-contrast.py "#ffffff" "#006747"

    # Validate large text (18pt+ or 14pt+ bold)
    python validate-contrast.py "#ffffff" "#006747" --size large

    # Batch validate from tokens file
    python validate-contrast.py --tokens design-tokens.json

    # Generate detailed report
    python validate-contrast.py --tokens tokens.json --report contrast-report.txt
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class ColorConverter:
    """Convert various color formats to RGB."""

    HEX_PATTERN = re.compile(r'^#?([0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})$')
    RGB_PATTERN = re.compile(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)')
    HSL_PATTERN = re.compile(r'hsla?\(\s*(\d+)\s*,\s*(\d+)%\s*,\s*(\d+)%')

    # Common CSS named colors
    NAMED_COLORS = {
        'white': (255, 255, 255),
        'black': (0, 0, 0),
        'red': (255, 0, 0),
        'green': (0, 128, 0),
        'blue': (0, 0, 255),
        'yellow': (255, 255, 0),
        'cyan': (0, 255, 255),
        'magenta': (255, 0, 255),
        'gray': (128, 128, 128),
        'grey': (128, 128, 128),
    }

    @classmethod
    def to_rgb(cls, color: str) -> Tuple[int, int, int]:
        """
        Convert color string to RGB tuple.

        Args:
            color: Color string (hex, rgb, hsl, or named)

        Returns:
            (r, g, b) tuple with values 0-255

        Raises:
            ValueError: If color format is invalid
        """
        color = color.strip().lower()

        # Try hex format
        hex_match = cls.HEX_PATTERN.match(color)
        if hex_match:
            return cls._hex_to_rgb(hex_match.group(1))

        # Try rgb format
        rgb_match = cls.RGB_PATTERN.match(color)
        if rgb_match:
            r, g, b = rgb_match.groups()
            return (int(r), int(g), int(b))

        # Try hsl format
        hsl_match = cls.HSL_PATTERN.match(color)
        if hsl_match:
            h, s, l = hsl_match.groups()
            return cls._hsl_to_rgb(int(h), int(s), int(l))

        # Try named color
        if color in cls.NAMED_COLORS:
            return cls.NAMED_COLORS[color]

        raise ValueError(f"Invalid color format: {color}")

    @classmethod
    def _hex_to_rgb(cls, hex_str: str) -> Tuple[int, int, int]:
        """Convert hex string to RGB."""
        if len(hex_str) == 3:
            # Expand shorthand hex (#abc -> #aabbcc)
            hex_str = ''.join([c * 2 for c in hex_str])

        r = int(hex_str[0:2], 16)
        g = int(hex_str[2:4], 16)
        b = int(hex_str[4:6], 16)

        return (r, g, b)

    @classmethod
    def _hsl_to_rgb(cls, h: int, s: int, l: int) -> Tuple[int, int, int]:
        """Convert HSL to RGB."""
        h = h / 360.0
        s = s / 100.0
        l = l / 100.0

        if s == 0:
            # Achromatic (gray)
            r = g = b = l
        else:
            def hue_to_rgb(p, q, t):
                if t < 0:
                    t += 1
                if t > 1:
                    t -= 1
                if t < 1/6:
                    return p + (q - p) * 6 * t
                if t < 1/2:
                    return q
                if t < 2/3:
                    return p + (q - p) * (2/3 - t) * 6
                return p

            q = l * (1 + s) if l < 0.5 else l + s - l * s
            p = 2 * l - q

            r = hue_to_rgb(p, q, h + 1/3)
            g = hue_to_rgb(p, q, h)
            b = hue_to_rgb(p, q, h - 1/3)

        return (round(r * 255), round(g * 255), round(b * 255))


class ContrastValidator:
    """Calculate and validate WCAG contrast ratios."""

    # WCAG 2.1 Level AA requirements
    AA_NORMAL_TEXT = 4.5
    AA_LARGE_TEXT = 3.0

    # WCAG 2.1 Level AAA requirements
    AAA_NORMAL_TEXT = 7.0
    AAA_LARGE_TEXT = 4.5

    @staticmethod
    def relative_luminance(rgb: Tuple[int, int, int]) -> float:
        """
        Calculate relative luminance of RGB color.

        Args:
            rgb: (r, g, b) tuple with values 0-255

        Returns:
            Relative luminance value (0-1)
        """
        # Convert to 0-1 range
        r, g, b = [c / 255.0 for c in rgb]

        # Apply sRGB gamma correction
        def adjust(c):
            if c <= 0.03928:
                return c / 12.92
            return ((c + 0.055) / 1.055) ** 2.4

        r, g, b = adjust(r), adjust(g), adjust(b)

        # Calculate luminance using ITU-R BT.709 coefficients
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    @classmethod
    def contrast_ratio(
        cls,
        foreground: Tuple[int, int, int],
        background: Tuple[int, int, int]
    ) -> float:
        """
        Calculate WCAG contrast ratio between two colors.

        Args:
            foreground: Foreground RGB color
            background: Background RGB color

        Returns:
            Contrast ratio (1-21)
        """
        lum1 = cls.relative_luminance(foreground)
        lum2 = cls.relative_luminance(background)

        # Lighter color should be numerator
        lighter = max(lum1, lum2)
        darker = min(lum1, lum2)

        return (lighter + 0.05) / (darker + 0.05)

    @classmethod
    def validate(
        cls,
        foreground: str,
        background: str,
        text_size: str = 'normal'
    ) -> Dict:
        """
        Validate color contrast and return compliance results.

        Args:
            foreground: Foreground color string
            background: Background color string
            text_size: 'normal' or 'large' (18pt+/14pt+ bold)

        Returns:
            Dictionary with ratio and compliance information
        """
        try:
            fg_rgb = ColorConverter.to_rgb(foreground)
            bg_rgb = ColorConverter.to_rgb(background)
        except ValueError as e:
            return {
                'error': str(e),
                'foreground': foreground,
                'background': background
            }

        ratio = cls.contrast_ratio(fg_rgb, bg_rgb)

        # Determine requirements based on text size
        if text_size == 'large':
            aa_required = cls.AA_LARGE_TEXT
            aaa_required = cls.AAA_LARGE_TEXT
        else:
            aa_required = cls.AA_NORMAL_TEXT
            aaa_required = cls.AAA_NORMAL_TEXT

        return {
            'foreground': foreground,
            'background': background,
            'foreground_rgb': fg_rgb,
            'background_rgb': bg_rgb,
            'ratio': round(ratio, 2),
            'text_size': text_size,
            'wcag_aa': {
                'required': aa_required,
                'passes': ratio >= aa_required
            },
            'wcag_aaa': {
                'required': aaa_required,
                'passes': ratio >= aaa_required
            }
        }


def validate_tokens_file(tokens_path: Path) -> List[Dict]:
    """
    Validate color combinations from a tokens JSON file.

    Args:
        tokens_path: Path to tokens JSON file

    Returns:
        List of validation results
    """
    try:
        tokens_data = json.loads(tokens_path.read_text(encoding='utf-8'))
    except Exception as e:
        print(f"Error reading tokens file: {e}", file=sys.stderr)
        sys.exit(1)

    results = []

    # Extract colors from token structure
    colors = tokens_data.get('colors', {})

    # Common text/background combinations to test
    test_pairs = []

    # Collect text and background colors
    for context in ['default', 'light', 'dark']:
        if context not in colors:
            continue

        context_colors = colors[context]

        # Find text colors
        text_colors = {
            name: value
            for name, value in context_colors.items()
            if 'text' in name or name in ['primary', 'secondary']
        }

        # Find background colors
        bg_colors = {
            name: value
            for name, value in context_colors.items()
            if 'background' in name or 'surface' in name or 'bg' in name
        }

        # Create pairs
        for text_name, text_value in text_colors.items():
            for bg_name, bg_value in bg_colors.items():
                test_pairs.append({
                    'foreground': text_value,
                    'background': bg_value,
                    'foreground_name': text_name,
                    'background_name': bg_name,
                    'context': context
                })

    # Validate each pair
    for pair in test_pairs:
        result = ContrastValidator.validate(
            pair['foreground'],
            pair['background']
        )
        result['foreground_name'] = pair['foreground_name']
        result['background_name'] = pair['background_name']
        result['context'] = pair['context']
        results.append(result)

    return results


def format_report(results: List[Dict]) -> str:
    """
    Format validation results as readable report.

    Args:
        results: List of validation result dictionaries

    Returns:
        Formatted report string
    """
    report_lines = [
        "=" * 80,
        "WCAG Color Contrast Validation Report",
        "=" * 80,
        ""
    ]

    # Group by pass/fail
    passed_aa = []
    passed_aaa = []
    failed = []

    for result in results:
        if 'error' in result:
            continue

        if result['wcag_aaa']['passes']:
            passed_aaa.append(result)
        elif result['wcag_aa']['passes']:
            passed_aa.append(result)
        else:
            failed.append(result)

    # Failed combinations (most important)
    if failed:
        report_lines.extend([
            f"❌ FAILED AA (Critical Issues): {len(failed)}",
            "-" * 80,
            ""
        ])

        for r in failed:
            fg_name = r.get('foreground_name', r['foreground'])
            bg_name = r.get('background_name', r['background'])
            context = r.get('context', 'default')

            report_lines.extend([
                f"Context: {context}",
                f"  {fg_name} on {bg_name}",
                f"  Foreground: {r['foreground']} {r['foreground_rgb']}",
                f"  Background: {r['background']} {r['background_rgb']}",
                f"  Ratio: {r['ratio']}:1",
                f"  Required AA: {r['wcag_aa']['required']}:1 ❌",
                f"  Required AAA: {r['wcag_aaa']['required']}:1 ❌",
                ""
            ])

    # Passed AA only
    if passed_aa:
        report_lines.extend([
            f"⚠️  PASSED AA (Could Improve): {len(passed_aa)}",
            "-" * 80,
            ""
        ])

        for r in passed_aa:
            fg_name = r.get('foreground_name', r['foreground'])
            bg_name = r.get('background_name', r['background'])
            context = r.get('context', 'default')

            report_lines.extend([
                f"Context: {context}",
                f"  {fg_name} on {bg_name}",
                f"  Ratio: {r['ratio']}:1",
                f"  AA: ✓  AAA: ❌",
                ""
            ])

    # Passed AAA
    if passed_aaa:
        report_lines.extend([
            f"✓ PASSED AAA (Excellent): {len(passed_aaa)}",
            "-" * 80,
            ""
        ])

        for r in passed_aaa[:10]:  # Show first 10
            fg_name = r.get('foreground_name', r['foreground'])
            bg_name = r.get('background_name', r['background'])
            context = r.get('context', 'default')

            report_lines.extend([
                f"Context: {context}",
                f"  {fg_name} on {bg_name}",
                f"  Ratio: {r['ratio']}:1 ✓",
                ""
            ])

        if len(passed_aaa) > 10:
            report_lines.append(f"  ... and {len(passed_aaa) - 10} more\n")

    # Summary
    report_lines.extend([
        "=" * 80,
        "Summary",
        "=" * 80,
        f"Total Combinations Tested: {len(results)}",
        f"✓ AAA Compliant: {len(passed_aaa)}",
        f"⚠️  AA Compliant: {len(passed_aa)}",
        f"❌ Failed AA: {len(failed)}",
        ""
    ])

    return "\n".join(report_lines)


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Validate WCAG color contrast ratios',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "#ffffff" "#006747"
  %(prog)s "#fff" "#006747" --size large
  %(prog)s --tokens design-tokens.json
  %(prog)s --tokens tokens.json --report contrast-report.txt

WCAG 2.1 Requirements:
  Level AA:  4.5:1 for normal text, 3:1 for large text
  Level AAA: 7:1 for normal text, 4.5:1 for large text
        """
    )

    parser.add_argument(
        'foreground',
        type=str,
        nargs='?',
        help='Foreground color (hex, rgb, hsl, or named)'
    )

    parser.add_argument(
        'background',
        type=str,
        nargs='?',
        help='Background color (hex, rgb, hsl, or named)'
    )

    parser.add_argument(
        '--size',
        type=str,
        choices=['normal', 'large'],
        default='normal',
        help='Text size (large = 18pt+ or 14pt+ bold)'
    )

    parser.add_argument(
        '--tokens',
        type=str,
        help='Path to design tokens JSON file for batch validation'
    )

    parser.add_argument(
        '--report',
        type=str,
        help='Output report file path (default: stdout)'
    )

    args = parser.parse_args()

    # Validate input
    if args.tokens:
        # Batch mode from tokens file
        tokens_path = Path(args.tokens)
        if not tokens_path.exists():
            print(f"Error: Tokens file not found: {tokens_path}", file=sys.stderr)
            sys.exit(1)

        results = validate_tokens_file(tokens_path)
        report = format_report(results)

        # Output report
        if args.report:
            Path(args.report).write_text(report, encoding='utf-8')
            print(f"Report saved to: {args.report}", file=sys.stderr)
        else:
            print(report)

    elif args.foreground and args.background:
        # Single pair mode
        result = ContrastValidator.validate(
            args.foreground,
            args.background,
            args.size
        )

        if 'error' in result:
            print(f"Error: {result['error']}", file=sys.stderr)
            sys.exit(1)

        # Print result
        print(f"\nColor Contrast Validation")
        print(f"=" * 60)
        print(f"Foreground: {result['foreground']} {result['foreground_rgb']}")
        print(f"Background: {result['background']} {result['background_rgb']}")
        print(f"Text Size: {result['text_size']}")
        print(f"\nContrast Ratio: {result['ratio']}:1")
        print(f"\nWCAG 2.1 Compliance:")

        aa_status = "✓ PASS" if result['wcag_aa']['passes'] else "❌ FAIL"
        aaa_status = "✓ PASS" if result['wcag_aaa']['passes'] else "❌ FAIL"

        print(f"  Level AA  (>= {result['wcag_aa']['required']}:1): {aa_status}")
        print(f"  Level AAA (>= {result['wcag_aaa']['required']}:1): {aaa_status}")
        print()

        # Exit with error code if fails AA
        if not result['wcag_aa']['passes']:
            sys.exit(1)

    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
