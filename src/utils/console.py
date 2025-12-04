"""
Console utilities for better user interface
"""
from colorama import Fore, Style, init
import sys


init(autoreset=True)


class Colors:
    """Console color codes"""
    HEADER = Fore.CYAN
    INFO = Fore.BLUE
    SUCCESS = Fore.GREEN
    WARNING = Fore.YELLOW
    ERROR = Fore.RED
    ASSISTANT = Fore.MAGENTA
    USER = Fore.GREEN
    TOOL = Fore.YELLOW
    RESET = Style.RESET_ALL
    BOLD = Style.BRIGHT
    DIM = Style.DIM


def print_header(text: str):
    """Print a styled header"""
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'='*60}")
    print(f"{text:^60}")
    print(f"{'='*60}{Colors.RESET}\n")


def print_section(title: str, content: str = None):
    """Print a section with title"""
    print(f"{Colors.BOLD}{Colors.INFO}┌─ {title}")
    if content:
        for line in content.split('\n'):
            print(f"{Colors.INFO}│ {Colors.RESET}{line}")
    print(f"{Colors.INFO}└{'─'*50}{Colors.RESET}")


def print_user_message(message: str):
    """Print user message"""
    print(f"\n{Colors.BOLD}{Colors.USER}👤 You:{Colors.RESET} {message}")


def print_assistant_message(message: str, stream: bool = False):
    """Print assistant message"""
    if not stream:
        print(f"\n{Colors.BOLD}{Colors.ASSISTANT}🤖 Assistant:{Colors.RESET} {message}")
    else:
        print(f"{message}", end="", flush=True)


def print_tool_execution(tool_name: str, args: dict):
    """Print tool execution info"""
    print(f"\n{Colors.BOLD}{Colors.TOOL}🔧 Tool:{Colors.RESET} {tool_name}")
    print(f"{Colors.DIM}   Args: {args}{Colors.RESET}")


def print_tool_result(result: str):
    """Print tool execution result"""
    print(f"{Colors.DIM}   Result: {result[:100]}...{Colors.RESET}" if len(result) > 100 else f"{Colors.DIM}   Result: {result}{Colors.RESET}")


def print_success(message: str):
    """Print success message"""
    print(f"{Colors.SUCCESS}✓ {message}{Colors.RESET}")


def print_error(message: str):
    """Print error message"""
    print(f"{Colors.ERROR}✗ Error: {message}{Colors.RESET}")


def print_warning(message: str):
    """Print warning message"""
    print(f"{Colors.WARNING}⚠ Warning: {message}{Colors.RESET}")


def print_thinking():
    """Print thinking indicator"""
    print(f"\n{Colors.DIM}💭 Thinking...{Colors.RESET}", end="", flush=True)


def clear_line():
    """Clear current line"""
    sys.stdout.write('\r' + ' ' * 80 + '\r')
    sys.stdout.flush()


def print_divider():
    """Print a divider line"""
    print(f"{Colors.DIM}{'─'*60}{Colors.RESET}")
