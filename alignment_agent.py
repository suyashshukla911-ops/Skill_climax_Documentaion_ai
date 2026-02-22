def alignment_agent(total_files, common_terms):
    score = 100 - (total_files - len(common_terms)) * 10
    score = max(0, min(score, 100))

    if score >= 80:
        explanation = "Codebase is well-aligned and consistently structured."
    elif score >= 50:
        explanation = "Partial alignment detected across files."
    else:
        explanation = "Low alignment. Code structure varies significantly."

    return score, explanation
