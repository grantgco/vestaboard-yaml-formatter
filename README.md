# Vestaboard YAML Formatter

A Python tool for designing and formatting Vestaboard messages with proper character spacing and color blocks for use with Home Assistant.

## Description

Interactive terminal application that helps create properly formatted Vestaboard messages with color blocks and spacing. Designed specifically to generate YAML-ready strings for Home Assistant automations using the Vestaboard integration.

## Features

- 🎨 **Visual Preview** - See exactly how your message will appear on the 22x6 Vestaboard display
- 🎯 **Interactive Design** - Build messages row by row with instant feedback
- 🟦 **Color Block Support** - Easy shortcuts for all 7 Vestaboard colors
- 📝 **YAML Export** - Get properly escaped strings ready for Home Assistant
- ⚡ **Quick Commands** - Simple syntax for common formatting tasks
- 📐 **Auto-Centering** - Automatically center text with decorative blocks

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/vestaboard-yaml-formatter.git
cd vestaboard-yaml-formatter

# No dependencies required - uses Python standard library only
python3 vestaboard_formatter.py
```

## Quick Start

### Interactive Mode
```bash
python3 vestaboard_formatter.py
```

### Quick Format Mode
```bash
python3 vestaboard_formatter.py --center "Solar Status"
# Output: - ~~~\xc5\xc5 Solar Status \xc5\xc5~~~
```

## Usage Examples

### Basic Commands

```bash
# Add text with blue blocks
vestaboard> blocks 0 Energy Cost
# Result: ██ Energy Cost ██ (centered)

# Center plain text
vestaboard> center 1 Temperature: 72°F

# Custom color blocks
vestaboard> blocks 2 red 3 ALERT
# Result: ███ ALERT ███ (red blocks)

# Get YAML output
vestaboard> yaml 0
# Output: - ~~~\xc5\xc5 Energy Cost \xc5\xc5~~~
```

### Complete Dashboard Example

```bash
vestaboard> blocks 0 Solar Status
vestaboard> center 1 Online
vestaboard> blocks 2 green 1 Production: 4.2kW
vestaboard> center 3 Battery: 85%
vestaboard> blocks 4 yellow 2 Peak Hours
vestaboard> center 5 2PM - 7PM
vestaboard> yaml
```

## Color Reference

| Color | Shortcut | Escape Code | Block |
|-------|----------|-------------|-------|
| Red | `{red}` | `\xc1` | 🟥 |
| Orange | `{orange}` | `\xc2` | 🟧 |
| Yellow | `{yellow}` | `\xc3` | 🟨 |
| Green | `{green}` | `\xc4` | 🟩 |
| Blue | `{blue}` | `\xc5` | 🟦 |
| Purple | `{purple}` | `\xc6` | 🟪 |
| White | `{white}` | `\xc7` | ⬜ |
| Space | `~` | `~` | &nbsp; |

## Command Reference

### Text Commands
- `text <row> <message>` - Add text at row (0-5)
- `center <row> <message>` - Center text in row
- `blocks <row> <message>` - Add centered text with blue blocks
- `blocks <row> <color> <count> <message>` - Custom color blocks

### Output Commands
- `preview` - Show visual board preview
- `yaml [row]` - Get YAML-formatted output with escape codes
- `raw [row]` - Get raw character string
- `escaped [row]` - Get escaped string without YAML prefix
- `clear` - Clear the board
- `example` - Show complete example
- `help` - Show detailed help
- `quit` - Exit program

## Home Assistant Integration

This tool is designed to work with the [Vestaboard Home Assistant integration](https://github.com/DanielBaulig/vestaboard) by Daniel Baulig.

### Example Home Assistant Configuration

```yaml
# configuration.yaml
notify:
  - platform: rest
    name: vestaboard
    resource: http://your-vestaboard-api/
    method: POST

# automations.yaml
automation:
  - alias: "Solar Status Update"
    trigger:
      - platform: time_pattern
        minutes: "/30"
    action:
      - service: notify.vestaboard
        data:
          message:
            - "~~~\xc5\xc5 Solar Status \xc5\xc5~~~"
            - "~~\xc4 Production: 4.2kW \xc4~~"
            - "~~~~Battery: 85%~~~~~"
```

### Using with Scripts

```yaml
script:
  energy_dashboard:
    sequence:
      - service: notify.vestaboard
        data:
          message:
            - "~~~\xc5\xc5 Energy Cost \xc5\xc5~~~"
            - "~~Current: $0.12/kWh~~~"
            - "~~~\xc4\xc4 Solar: 85% \xc4\xc4~~~~"
            - "~~~~Battery: 42%~~~~~"
            - "~~~\xc3\xc3 Peak Hours \xc3\xc3~~~~"
            - "~~~2:00PM - 7:00PM~~~~"
```

## Tips & Tricks

1. **Multi-word Text**: The script handles spaces in your text automatically
   ```bash
   blocks 0 Energy Cost Update  # Works perfectly
   ```

2. **Color Combinations**: Mix color codes in your text
   ```bash
   center 0 {red}STOP{red} {green}GO{green}
   ```

3. **Escape Sequences**: Use hex codes directly
   ```bash
   center 0 \xc1\xc1 Alert \xc1\xc1
   ```

4. **Check Spacing**: Use `preview` to verify alignment before exporting

## Requirements

- Python 3.6+
- No external dependencies
- Terminal with UTF-8 support (for emoji preview)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Credits

- **Vestaboard Home Assistant Integration**: [Daniel Baulig](https://github.com/DanielBaulig/vestaboard)
- **Vestaboard**: [Official Vestaboard](https://vestaboard.com/)

## License

MIT License - See LICENSE file for details

## Author

GG

## Acknowledgments

Special thanks to Daniel Baulig for creating the Vestaboard Home Assistant integration that inspired this formatting tool.

---

**Note**: This tool is not officially affiliated with Vestaboard. It's a community tool designed to help format messages for use with Home Assistant integrations.
