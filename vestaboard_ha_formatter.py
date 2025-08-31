#!/usr/bin/env python3
"""
Vestaboard Message Formatter Tool
Helps create properly formatted messages with color blocks and spacing for Vestaboard displays.
"""

import sys
import re
from typing import List, Tuple

# Vestaboard dimensions
BOARD_WIDTH = 22
BOARD_HEIGHT = 6

# Color mappings
COLORS = {
    'red': '\xc1',
    'r': '\xc1',
    'orange': '\xc2',
    'o': '\xc2',
    'yellow': '\xc3',
    'y': '\xc3',
    'green': '\xc4',
    'g': '\xc4',
    'blue': '\xc5',
    'b': '\xc5',
    'purple': '\xc6',
    'p': '\xc6',
    'white': '\xc7',
    'w': '\xc7',
    'space': '~',
    '~': '~'
}

# Color display characters for preview
COLOR_PREVIEW = {
    '\xc1': '🟥',  # red
    '\xc2': '🟧',  # orange
    '\xc3': '🟨',  # yellow
    '\xc4': '🟩',  # green
    '\xc5': '🟦',  # blue
    '\xc6': '🟪',  # purple
    '\xc7': '⬜',  # white
    '~': ' '       # space
}

# Terminal color codes for better visualization
TERMINAL_COLORS = {
    '\xc1': '\033[41m  \033[0m',  # red
    '\xc2': '\033[43m  \033[0m',  # orange (using yellow bg)
    '\xc3': '\033[43m  \033[0m',  # yellow
    '\xc4': '\033[42m  \033[0m',  # green
    '\xc5': '\033[44m  \033[0m',  # blue
    '\xc6': '\033[45m  \033[0m',  # purple
    '\xc7': '\033[47m  \033[0m',  # white
    '~': '  '                      # space
}

class VestaboardFormatter:
    def __init__(self):
        self.board = [['~'] * BOARD_WIDTH for _ in range(BOARD_HEIGHT)]
        
    def clear(self):
        """Clear the board."""
        self.board = [['~'] * BOARD_WIDTH for _ in range(BOARD_HEIGHT)]
    
    def add_text(self, text: str, row: int, col: int = None, center: bool = False):
        """Add text to the board at specified position."""
        if row >= BOARD_HEIGHT:
            print(f"Error: Row {row} exceeds board height ({BOARD_HEIGHT})")
            return
        
        # Process text for color codes
        processed_text = self._process_text(text)
        
        if center:
            col = (BOARD_WIDTH - len(processed_text)) // 2
        elif col is None:
            col = 0
            
        if col < 0:
            col = 0
            
        # Place text on board
        for i, char in enumerate(processed_text):
            if col + i < BOARD_WIDTH:
                self.board[row][col + i] = char
    
    def add_centered_with_blocks(self, text: str, row: int, block_color: str = 'blue', block_count: int = 2):
        """Add centered text with color blocks on both sides."""
        if row >= BOARD_HEIGHT:
            print(f"Error: Row {row} exceeds board height ({BOARD_HEIGHT})")
            return
            
        # Get color code
        color_code = COLORS.get(block_color.lower(), '\xc5')
        
        # Build the full string with blocks (add space between blocks and text)
        full_string = (color_code * block_count) + ' ' + text + ' ' + (color_code * block_count)
        
        # Process and center
        processed = self._process_text(full_string)
        col = (BOARD_WIDTH - len(processed)) // 2
        
        if col < 0:
            print(f"Warning: Text too long for board width")
            col = 0
            
        # Place on board
        for i, char in enumerate(processed):
            if col + i < BOARD_WIDTH:
                self.board[row][col + i] = char
    
    def _process_text(self, text: str) -> List[str]:
        """Process text to handle color shortcuts and return list of characters."""
        result = []
        i = 0
        while i < len(text):
            # Check for escape sequences
            if text[i:i+2] == '\\x' and i+3 < len(text):
                try:
                    # Convert hex escape to character
                    hex_val = text[i+2:i+4]
                    char = bytes.fromhex(hex_val).decode('latin-1')
                    result.append(char)
                    i += 4
                except:
                    result.append(text[i])
                    i += 1
            # Check for color shortcuts {color}
            elif text[i] == '{' and '}' in text[i:]:
                end = text.index('}', i)
                color_name = text[i+1:end]
                if color_name in COLORS:
                    result.append(COLORS[color_name])
                    i = end + 1
                else:
                    result.append(text[i])
                    i += 1
            else:
                result.append(text[i])
                i += 1
        return result
    
    def preview(self, use_terminal_colors: bool = True):
        """Display a preview of the board."""
        print("\n" + "="*50)
        print("VESTABOARD PREVIEW")
        print("="*50)
        
        # Add column numbers
        print("    ", end="")
        for i in range(BOARD_WIDTH):
            print(f"{i:2}", end="")
        print()
        
        print("   +" + "-"*(BOARD_WIDTH*2) + "+")
        
        for row_num, row in enumerate(self.board):
            print(f"{row_num:2} |", end="")
            for char in row:
                if use_terminal_colors and char in TERMINAL_COLORS:
                    print(TERMINAL_COLORS[char], end="")
                elif char in COLOR_PREVIEW:
                    print(COLOR_PREVIEW[char], end="")
                elif char == '~':
                    print('  ', end="")
                else:
                    print(f"{char} ", end="")
            print("|")
        
        print("   +" + "-"*(BOARD_WIDTH*2) + "+")
        print()
    
    def get_raw_string(self, row: int = None) -> str:
        """Get the raw string representation for Home Assistant."""
        if row is not None:
            if row < BOARD_HEIGHT:
                return ''.join(self.board[row])
            else:
                return ""
        else:
            # Return all rows joined
            return '\n'.join([''.join(row) for row in self.board])
    
    def get_escaped_string(self, row: int = None) -> str:
        """Get the escaped string representation for Python/YAML."""
        raw = self.get_raw_string(row)
        result = ""
        for char in raw:
            if ord(char) > 127:
                result += f"\\x{ord(char):02x}"
            else:
                result += char
        return result

def interactive_mode():
    """Run the tool in interactive mode."""
    formatter = VestaboardFormatter()
    
    print("\n🎯 VESTABOARD FORMATTER TOOL")
    print("="*50)
    print("\n📋 QUICK START EXAMPLES:")
    print("-"*50)
    print("  blocks 0 Energy Cost")
    print("      → Centers 'Energy Cost' with 2 blue blocks on each side in row 0")
    print()
    print("  center 1 Temperature: 72°F")
    print("      → Centers 'Temperature: 72°F' in row 1")
    print()
    print("  center 0 {blue}{blue} Energy Cost {blue}{blue}")
    print("      → Centers text with your custom color blocks in row 0")
    print()
    print("  blocks 2 red 3 ALERT")
    print("      → Centers 'ALERT' with 3 red blocks on each side in row 2")
    print()
    print("  text 3 Outside: 65°F")
    print("      → Places text at the start of row 3 (left-aligned)")
    print()
    print("="*50)
    print("\n📝 COMMAND REFERENCE:")
    print("-"*50)
    print("  text <row> <text>                    | Row is 0-5")
    print("  center <row> <text>                  | Centers text in row")
    print("  blocks <row> <text>                  | Blue blocks + text")
    print("  blocks <row> <color> <count> <text>  | Custom color blocks")
    print("  clear                                | Clear entire board")
    print("  preview                              | Show current board")
    print("  yaml [row]                          | Get YAML output (\\xc5 format)")
    print("  raw [row]                           | Get raw character string")
    print("  escaped [row]                       | Same as yaml (\\xc5 format)")
    print("  example                             | Show full example")
    print("  help                                | Show detailed help")
    print("  quit                                | Exit program")
    print()
    print("🎨 COLOR CODES: {red} {orange} {yellow} {green} {blue} {purple} {white}")
    print("   Raw codes: \\xc1=red \\xc2=orange \\xc3=yellow \\xc4=green")
    print("              \\xc5=blue \\xc6=purple \\xc7=white ~=space")
    print()
    print("💡 TIP: After designing, use 'yaml 0' to get output like:")
    print("        - ~~~\\xc5\\xc5 Energy Cost \\xc5\\xc5~~~")
    print("-"*50)
    print()
    
    while True:
        try:
            command = input("vestaboard> ").strip()
            
            if not command:
                continue
                
            parts = command.split(None, 2)
            cmd = parts[0].lower() if parts else ""
            
            if cmd == 'quit' or cmd == 'exit':
                break
                
            elif cmd == 'clear':
                formatter.clear()
                print("Board cleared.")
                
            elif cmd == 'preview':
                formatter.preview()
                
            elif cmd == 'text' and len(parts) >= 3:
                try:
                    row = int(parts[1])
                    text = parts[2]
                    formatter.add_text(text, row)
                    formatter.preview()
                except ValueError:
                    print("\n❌ Error: Row must be a number from 0-5")
                    print("Correct usage: text <row> <text>")
                    print("Example: text 0 Hello World")
                    print("         text 3 Temperature: 72°F")
                
            elif cmd == 'center' and len(parts) >= 3:
                try:
                    row = int(parts[1])
                    text = parts[2]
                    formatter.add_text(text, row, center=True)
                    formatter.preview()
                except ValueError:
                    print("\n❌ Error: Row must be a number from 0-5")
                    print("Correct usage: center <row> <text>")
                    print("Example: center 0 Energy Cost")
                    print("         center 1 {blue}{blue} Energy Cost {blue}{blue}")
                
            elif cmd == 'blocks':
                parts = command.split(None)
                if len(parts) >= 3:
                    try:
                        # Try to parse as simple blocks command first
                        row = int(parts[1])
                        
                        # Check if this might be a custom blocks command
                        # by seeing if parts[2] is a color and parts[3] is a number
                        if len(parts) >= 5:
                            try:
                                # Check if parts[3] can be converted to int (count)
                                count_test = int(parts[3])
                                # If yes, this is a custom blocks command
                                color = parts[2]
                                count = count_test
                                text = ' '.join(parts[4:])
                                formatter.add_centered_with_blocks(text, row, color, count)
                                formatter.preview()
                            except ValueError:
                                # parts[3] is not a number, so this is a simple blocks command
                                text = ' '.join(parts[2:])
                                formatter.add_centered_with_blocks(text, row)
                                formatter.preview()
                        else:
                            # Simple blocks command: blocks <row> <text>
                            text = ' '.join(parts[2:])
                            formatter.add_centered_with_blocks(text, row)
                            formatter.preview()
                    except ValueError:
                        print("\n❌ Error: Row must be a number from 0-5")
                        print("Correct usage: blocks <row> <text>")
                        print("Example: blocks 0 Energy Cost")
                        print("This will center 'Energy Cost' with blue blocks on each side")
                else:
                    print("\n❌ Incomplete command")
                    print("Usage: blocks <row> <text>")
                    print("   OR: blocks <row> <color> <count> <text>")
                    print("Examples:")
                    print("  blocks 0 Energy Cost           → Blue blocks (default)")
                    print("  blocks 1 red 2 Alert           → Red blocks (custom)")
                        
            elif cmd == 'raw':
                try:
                    row = int(parts[1]) if len(parts) > 1 else None
                except (ValueError, IndexError):
                    row = None
                print("\n📋 Raw string (for copy/paste):")
                print("-"*50)
                raw_output = formatter.get_raw_string(row)
                print(raw_output)
                print("-"*50)
                
            elif cmd == 'yaml':
                try:
                    row = int(parts[1]) if len(parts) > 1 else None
                except (ValueError, IndexError):
                    row = None
                print("\n📝 YAML-ready output (escaped format):")
                print("-"*50)
                if row is not None:
                    escaped_output = formatter.get_escaped_string(row)
                    print(f"- {escaped_output}")
                else:
                    for i in range(BOARD_HEIGHT):
                        raw_output = formatter.get_raw_string(i)
                        if any(c != '~' for c in raw_output):  # Only show non-empty rows
                            escaped_output = formatter.get_escaped_string(i)
                            print(f"- {escaped_output}")
                print("-"*50)
                print("✅ Copy the line above and paste into your YAML file")
                print("Example: ~~\\xc5\\xc5 Solar Status \\xc5\\xc5~~")
                
            elif cmd == 'escaped':
                try:
                    row = int(parts[1]) if len(parts) > 1 else None
                except (ValueError, IndexError):
                    row = None
                print("\n🔤 Escaped string (Python/programming format):")
                print("-"*50)
                print(formatter.get_escaped_string(row))
                print("-"*50)
                
            elif cmd == 'example':
                print("\n" + "="*50)
                print("EXAMPLE: Complete Energy Dashboard")
                print("="*50)
                formatter.clear()
                formatter.add_centered_with_blocks("Energy Cost", 0, "blue", 2)
                formatter.add_text("Current: $0.12/kWh", 1, center=True)
                formatter.add_text("{green}{green} Solar: 85% {green}{green}", 2, center=True)
                formatter.add_text("Battery: 42%", 3, center=True)
                formatter.add_text("\\xc3\\xc3 Peak Hours \\xc3\\xc3", 4, center=True)
                formatter.add_text("2:00PM - 7:00PM", 5, center=True)
                formatter.preview()
                print("\n📤 Output for Home Assistant YAML:")
                print("-"*50)
                print("Row 0 for YAML file:")
                escaped_output = formatter.get_escaped_string(0)
                print(f"- {escaped_output}")
                print()
                print("All rows with content:")
                for i in range(BOARD_HEIGHT):
                    raw = formatter.get_raw_string(i)
                    if any(c != '~' for c in raw):
                        escaped = formatter.get_escaped_string(i)
                        print(f"- {escaped}")
                print()
                print("This creates your energy dashboard with:")
                print("  • Row 0: Title with blue blocks")
                print("  • Row 1: Current rate")
                print("  • Row 2: Solar status with green indicators")
                print("  • Row 3: Battery level")
                print("  • Row 4: Peak hours warning with yellow blocks")
                print("  • Row 5: Peak time range")
                
            elif cmd == 'help':
                print("\n" + "="*60)
                print("DETAILED HELP - VESTABOARD FORMATTER")
                print("="*60)
                print("\n🎯 BASIC COMMANDS WITH EXAMPLES:")
                print("-"*60)
                print("1. TEXT - Add text to a specific row (0-5)")
                print("   Syntax: text <row> <message>")
                print("   Example: text 0 Hello World")
                print("   Result: 'Hello World' appears at the start of row 0")
                print()
                print("2. CENTER - Center text in a specific row")
                print("   Syntax: center <row> <message>")
                print("   Example: center 1 Temperature: 72°F")
                print("   Result: 'Temperature: 72°F' centered in row 1")
                print()
                print("3. BLOCKS - Add centered text with color blocks")
                print("   Syntax: blocks <row> <message>")
                print("   Example: blocks 0 Energy Cost")
                print("   Result: ██ Energy Cost ██ (with blue blocks, centered)")
                print()
                print("   Advanced: blocks <row> <color> <count> <message>")
                print("   Example: blocks 2 red 3 WARNING")
                print("   Result: ███ WARNING ███ (with 3 red blocks each side)")
                print()
                print("🎨 USING COLOR CODES:")
                print("-"*60)
                print("Method 1 - Curly braces: {red}, {blue}, {green}, etc.")
                print("   Example: center 0 {red}STOP{red}")
                print()
                print("Method 2 - Hex codes: \\xc1 (red), \\xc5 (blue), etc.")
                print("   Example: center 0 \\xc1\\xc1ALERT\\xc1\\xc1")
                print()
                print("Available colors:")
                print("   {red}    or \\xc1  →  Red block")
                print("   {orange} or \\xc2  →  Orange block")
                print("   {yellow} or \\xc3  →  Yellow block")
                print("   {green}  or \\xc4  →  Green block")
                print("   {blue}   or \\xc5  →  Blue block")
                print("   {purple} or \\xc6  →  Purple block")
                print("   {white}  or \\xc7  →  White block")
                print("   ~                 →  Space/blank")
                print()
                print("📤 OUTPUT COMMANDS:")
                print("-"*60)
                print("preview      - Show visual preview of the board")
                print("yaml         - Get all rows formatted for YAML (with - prefix)")
                print("yaml 0       - Get row 0 formatted for YAML: - ~~ÅÅ Text ÅÅ~~")
                print("raw          - Get all 6 rows as raw string")
                print("raw 0        - Get just row 0 as raw string")
                print("escaped      - Get all rows with escaped codes (\\xc5 format)")
                print("escaped 0    - Get row 0 with escaped codes for programming")
                print()
                print("💡 WORKFLOW EXAMPLE:")
                print("-"*60)
                print("1. blocks 0 Solar Status       # Add title with blocks")
                print("2. center 1 Online              # Add centered text")
                print("3. preview                      # Check how it looks")
                print("4. yaml 0                       # Get row 0 for YAML file")
                print("   Output: - ~~~\\xc5\\xc5 Solar Status \\xc5\\xc5~~~")
                print()
                print("🏠 FOR HOME ASSISTANT YAML:")
                print("-"*60)
                print("Use the 'yaml' command to get strings ready to paste into")
                print("your YAML configuration. The output uses escaped hex codes")
                print("(\\xc5 for blue, \\xc1 for red, etc.) with ~ for spacing.")
                print()
                print("Example outputs:")
                print("  - ~~~\\xc5\\xc5 Solar Status \\xc5\\xc5~~~")
                print("  - ~~~~\\xc4 System Online \\xc4~~~~~")
                print("  - ~~\\xc1\\xc1\\xc1 ALERT \\xc1\\xc1\\xc1~~~~~")
                print()
                
            else:
                print("\n❌ Unknown command: '" + cmd + "'")
                print("Common commands:")
                print("  blocks 0 Energy Cost      → Add text with blue blocks")
                print("  center 1 Hello World      → Center text in row 1")
                print("  preview                   → Show the board")
                print("  yaml 0                    → Get row 0 for YAML file")
                print("  escaped 0                 → Get row 0 with \\xc5 format")
                print("  help                      → Show all commands")
                print("  quit                      → Exit")
                
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")

def main():
    """Main entry point."""
    if len(sys.argv) > 1:
        # Quick format mode
        if sys.argv[1] == '--center' and len(sys.argv) >= 3:
            text = ' '.join(sys.argv[2:])
            formatter = VestaboardFormatter()
            formatter.add_centered_with_blocks(text, 0)
            formatter.preview()
            print("\n📤 YAML-ready string for Home Assistant:")
            escaped_output = formatter.get_escaped_string(0)
            print(f"- {escaped_output}")
        elif sys.argv[1] == '--help':
            print("\n🎯 VESTABOARD FORMATTER - Command Line Usage")
            print("="*50)
            print("\nInteractive mode (recommended):")
            print("  python vestaboard_formatter.py")
            print()
            print("Quick format mode:")
            print("  python vestaboard_formatter.py --center <text>")
            print()
            print("Examples:")
            print("  python vestaboard_formatter.py --center Solar Status")
            print("  Output: - ~~~\\xc5\\xc5 Solar Status \\xc5\\xc5~~~")
            print()
            print("This will create centered text with blue blocks and")
            print("output the escaped string for Home Assistant YAML.")
        else:
            print("\n❌ Unknown option:", sys.argv[1])
            print("Usage:")
            print("  python vestaboard_formatter.py           → Interactive mode")
            print("  python vestaboard_formatter.py --center <text> → Quick center")
            print("  python vestaboard_formatter.py --help    → Show help")
    else:
        interactive_mode()

if __name__ == "__main__":
    main()
