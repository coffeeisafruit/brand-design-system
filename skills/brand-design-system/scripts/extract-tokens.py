#!/usr/bin/env python3
"""
CSS Design Token Extractor

Parses CSS files to extract custom properties (CSS variables) from :root selectors
and outputs them as structured JSON. Supports multiple root selectors including
dark mode and media query variants.

Usage:
    python extract-tokens.py path/to/styles.css
    python extract-tokens.py path/to/styles.css --output tokens.json
    python extract-tokens.py path/to/styles.css --format json --pretty

Examples:
    # Extract tokens and print to stdout
    python extract-tokens.py theme.css

    # Save to JSON file
    python extract-tokens.py theme.css --output design-tokens.json

    # Extract with pretty-printed output
    python extract-tokens.py theme.css --pretty
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple


class CSSTokenExtractor:
    """Extract design tokens from CSS custom properties."""

    # Regex patterns for parsing CSS
    ROOT_SELECTOR_PATTERN = re.compile(
        r'(:root|html|\[data-theme[^\]]*\]|\@media[^{]*)\s*\{([^}]*)\}',
        re.DOTALL
    )
    CUSTOM_PROPERTY_PATTERN = re.compile(
        r'--([a-zA-Z0-9-_]+)\s*:\s*([^;]+);'
    )
    COMMENT_PATTERN = re.compile(r'/\*.*?\*/', re.DOTALL)

    def __init__(self, css_content: str):
        """
        Initialize the extractor with CSS content.

        Args:
            css_content: Raw CSS file content as string
        """
        self.css_content = css_content
        self.tokens: Dict[str, Dict] = {}

    def extract(self) -> Dict[str, Dict]:
        """
        Extract all custom properties from :root and related selectors.

        Returns:
            Dictionary with token categories and their values
        """
        # Remove CSS comments to avoid false matches
        clean_css = self.COMMENT_PATTERN.sub('', self.css_content)

        # Find all :root-like selector blocks
        root_blocks = self.ROOT_SELECTOR_PATTERN.finditer(clean_css)

        for match in root_blocks:
            selector = match.group(1).strip()
            content = match.group(2)

            # Determine the context (light mode, dark mode, etc.)
            context = self._parse_selector_context(selector)

            # Extract custom properties from this block
            properties = self._extract_properties(content)

            # Organize tokens by category
            self._categorize_tokens(properties, context)

        return self.tokens

    def _parse_selector_context(self, selector: str) -> str:
        """
        Determine the context from the selector.

        Args:
            selector: CSS selector string

        Returns:
            Context identifier (e.g., 'default', 'dark', 'print')
        """
        if 'prefers-color-scheme: dark' in selector:
            return 'dark'
        elif 'prefers-color-scheme: light' in selector:
            return 'light'
        elif '@media print' in selector:
            return 'print'
        elif '[data-theme="dark"]' in selector:
            return 'dark'
        elif '[data-theme="light"]' in selector:
            return 'light'
        else:
            return 'default'

    def _extract_properties(self, content: str) -> List[Tuple[str, str]]:
        """
        Extract custom properties from CSS content.

        Args:
            content: CSS block content

        Returns:
            List of (property_name, value) tuples
        """
        properties = []
        matches = self.CUSTOM_PROPERTY_PATTERN.finditer(content)

        for match in matches:
            name = match.group(1).strip()
            value = match.group(2).strip()
            properties.append((name, value))

        return properties

    def _categorize_tokens(self, properties: List[Tuple[str, str]], context: str):
        """
        Organize tokens by category based on naming conventions.

        Args:
            properties: List of (name, value) tuples
            context: Context identifier (default, dark, etc.)
        """
        for name, value in properties:
            # Determine category from token name prefix
            parts = name.split('-')
            category = parts[0] if len(parts) > 1 else 'misc'

            # Common category mappings
            category_map = {
                'color': 'colors',
                'text': 'colors',
                'surface': 'colors',
                'background': 'colors',
                'border': 'colors',
                'primary': 'colors',
                'secondary': 'colors',
                'success': 'colors',
                'warning': 'colors',
                'error': 'colors',
                'info': 'colors',
                'font': 'typography',
                'spacing': 'spacing',
                'space': 'spacing',
                'shadow': 'effects',
                'radius': 'effects',
                'duration': 'animation',
                'ease': 'animation',
                'z': 'layout',
                'breakpoint': 'layout',
            }

            category = category_map.get(category, category)

            # Initialize category if needed
            if category not in self.tokens:
                self.tokens[category] = {}

            # Initialize context if needed
            if context not in self.tokens[category]:
                self.tokens[category][context] = {}

            # Store the token
            self.tokens[category][context][name] = value

    def to_json(self, pretty: bool = False) -> str:
        """
        Convert extracted tokens to JSON string.

        Args:
            pretty: If True, format with indentation

        Returns:
            JSON string representation
        """
        if pretty:
            return json.dumps(self.tokens, indent=2, sort_keys=True)
        return json.dumps(self.tokens, sort_keys=True)

    def to_dict(self) -> Dict:
        """
        Get extracted tokens as dictionary.

        Returns:
            Dictionary of categorized tokens
        """
        return self.tokens


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Extract CSS custom properties and output as structured JSON',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s theme.css
  %(prog)s theme.css --output tokens.json
  %(prog)s theme.css --pretty
  %(prog)s theme.css -o tokens.json --pretty
        """
    )

    parser.add_argument(
        'css_file',
        type=str,
        help='Path to CSS file to parse'
    )

    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output file path (default: stdout)'
    )

    parser.add_argument(
        '--pretty',
        action='store_true',
        help='Pretty-print JSON output with indentation'
    )

    parser.add_argument(
        '--format',
        type=str,
        choices=['json'],
        default='json',
        help='Output format (default: json)'
    )

    args = parser.parse_args()

    # Read CSS file
    css_path = Path(args.css_file)

    if not css_path.exists():
        print(f"Error: File not found: {css_path}", file=sys.stderr)
        sys.exit(1)

    if not css_path.is_file():
        print(f"Error: Not a file: {css_path}", file=sys.stderr)
        sys.exit(1)

    try:
        css_content = css_path.read_text(encoding='utf-8')
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)

    # Extract tokens
    extractor = CSSTokenExtractor(css_content)
    extractor.extract()

    # Generate output
    output = extractor.to_json(pretty=args.pretty)

    # Write output
    if args.output:
        output_path = Path(args.output)
        try:
            output_path.write_text(output, encoding='utf-8')
            print(f"Tokens extracted successfully to: {output_path}", file=sys.stderr)
        except Exception as e:
            print(f"Error writing output file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print(output)

    # Print summary to stderr
    token_count = sum(
        len(tokens)
        for category in extractor.tokens.values()
        for tokens in category.values()
    )
    print(f"\nExtracted {token_count} tokens from {css_path}", file=sys.stderr)
    print(f"Categories: {', '.join(sorted(extractor.tokens.keys()))}", file=sys.stderr)


if __name__ == '__main__':
    main()
