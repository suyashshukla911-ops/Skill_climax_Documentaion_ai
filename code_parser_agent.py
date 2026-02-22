import os

SUPPORTED_LANGUAGES = (".py", ".js")

def code_parser_agent(codebase_path):
    files_data = []

    for root, _, files in os.walk(codebase_path):
        for file in files:
            if file.endswith(SUPPORTED_LANGUAGES):
                full_path = os.path.join(root, file)
                with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                    files_data.append({
                        "file_name": file,
                        "language": file.split(".")[-1],
                        "content": f.read()
                    })

    return files_data
