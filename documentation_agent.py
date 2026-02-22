def documentation_agent(file_name, language, summary):
    return f"""
## File: {file_name}

**Language:** {language.upper()}

### Overview
{summary}

### Purpose
This module contributes to the overall application functionality.

### Usage
Imported and executed as part of the system workflow.

---
"""
