from agents.code_parser_agent import code_parser_agent
from agents.summarizer_agent import summarizer_agent
from agents.documentation_agent import documentation_agent
from agents.comparison_agent import comparison_agent
from agents.alignment_agent import alignment_agent
import os

CODEBASE_PATH = "sample_codebase"
OUTPUT_PATH = "output/documentation.md"

os.makedirs("output", exist_ok=True)

parsed_files = code_parser_agent(CODEBASE_PATH)

documentation_blocks = []

for file in parsed_files:
    summary = summarizer_agent(file["content"])
    doc = documentation_agent(
        file["file_name"],
        file["language"],
        summary
    )
    documentation_blocks.append(doc)

common_terms = comparison_agent(documentation_blocks)
alignment_score, explanation = alignment_agent(len(parsed_files), common_terms)

final_doc = "# Generated Technical Documentation\n\n"
final_doc += "\n".join(documentation_blocks)
final_doc += f"""
## Alignment Analysis

**Alignment Score:** {alignment_score}%

**Explanation:** {explanation}
"""

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(final_doc)

print("✅ Documentation generated successfully!")
print("📄 Output saved to:", OUTPUT_PATH)
