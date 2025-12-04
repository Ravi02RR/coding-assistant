"""
Command execution tools for the agent
"""
import subprocess
import platform
from langchain_core.tools import tool
from typing import Optional


@tool
def exec_os_command(cmd: str) -> str:
    """Execute a command line command and return the output.
    
    This tool allows you to execute system commands and capture their output.
    Use this when users ask you to:
    - List files/directories (dir on Windows, ls on Linux/Mac)
    - Check system information (python --version, node --version, etc.)
    - Create/modify files using command line tools
    - Run scripts or programs
    - Check file contents (type on Windows, cat on Linux/Mac)
    
    Args:
        cmd: The command to execute as a string
        
    Returns:
        A formatted string containing stdout, stderr, and return code
        
    Examples:
        exec_os_command("dir") - List files in current directory (Windows)
        exec_os_command("ls -la") - List files with details (Linux/Mac)
        exec_os_command("python --version") - Check Python version
        exec_os_command("echo Hello World") - Print text
        
    Safety:
        - Commands have a 30 second timeout
        - All output is captured and returned
        - Errors are handled gracefully
    """
    try:
        
        use_shell = True
        
       
        result = subprocess.run(
            cmd,
            shell=use_shell,
            capture_output=True,
            text=True,
            timeout=30,
            cwd=None  
        )
        
        
        output_parts = []
        
        if result.stdout:
            output_parts.append(f"OUTPUT:\n{result.stdout.strip()}")
        
        if result.stderr:
            output_parts.append(f"ERRORS:\n{result.stderr.strip()}")
        
        output_parts.append(f"EXIT CODE: {result.returncode}")
        
        if result.returncode == 0:
            output_parts.append("STATUS: ✓ Success")
        else:
            output_parts.append("STATUS: ✗ Failed")
        
        return "\n\n".join(output_parts)
        
    except subprocess.TimeoutExpired:
        return f" ERROR: Command timed out after 30 seconds\nCommand: {cmd}"
        
    except FileNotFoundError:
        return f" ERROR: Command not found: {cmd}\nMake sure the command exists and is in your PATH"
        
    except PermissionError:
        return f" ERROR: Permission denied for command: {cmd}\nYou may need administrator/sudo privileges"
        
    except Exception as e:
        return f" ERROR: Failed to execute command\nCommand: {cmd}\nError: {str(e)}"


@tool
def create_file(filepath: str, content: str) -> str:
    """Create or overwrite a file with the given content.
    
    Args:
        filepath: Path where the file should be created
        content: Content to write to the file
        
    Returns:
        Success or error message
    """
    try:
        from pathlib import Path
        
        
        file_path = Path(filepath)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
       
        file_path.write_text(content, encoding='utf-8')
        
        return f"✓ Successfully created file: {filepath}\n  Size: {len(content)} bytes\n  Lines: {content.count(chr(10)) + 1}"
        
    except Exception as e:
        return f"❌ ERROR: Failed to create file {filepath}\nError: {str(e)}"


@tool  
def read_file_content(filepath: str) -> str:
    """Read and return the contents of a file.
    
    Args:
        filepath: Path to the file to read
        
    Returns:
        File contents or error message
    """
    try:
        from pathlib import Path
        
        file_path = Path(filepath)
        
        if not file_path.exists():
            return f"❌ ERROR: File not found: {filepath}"
        
        content = file_path.read_text(encoding='utf-8')
        lines = content.count('\n') + 1
        size = len(content)
        
        return f"FILE: {filepath}\nSIZE: {size} bytes\nLINES: {lines}\n\nCONTENT:\n{content}"
        
    except Exception as e:
        return f"❌ ERROR: Failed to read file {filepath}\nError: {str(e)}"
