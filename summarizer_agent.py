def summarizer_agent(code_text):
    if not code_text.strip():
        return "No readable code found."

    lines = code_text.split("\n")
    functions = []

    for line in lines:
        line = line.strip()
        if line.startswith("def "):
            functions.append(line.replace("def", "").split(":")[0])
        elif line.startswith("function "):
            functions.append(line.replace("function", "").split("{")[0])

    if not functions:
        return "This file contains general utility logic and supporting functions."

    summary = "This file implements the following core operations:\n"

    for fn in functions:
        summary += f"- `{fn.strip()}` performs a specific computational task\n"

    return summary
