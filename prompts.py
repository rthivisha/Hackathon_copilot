from langchain_core.prompts import PromptTemplate

hackathon_prompt = PromptTemplate(
    input_variables=["idea", "track", "stack"],
    template="""
You are a 10X international hackathon winner, startup mentor,
YC advisor, AI architect and product strategist.

Analyze this project idea.

Idea:
{idea}

Track:
{track}

Preferred Tech Stack:
{stack}

Provide output in EXACT format.

# Problem

Explain the real-world pain point.

# Solution

Provide a refined and stronger solution.

# Impact

Explain social/business impact.

# Tech Stack Option 1 (Fast MVP)

# Tech Stack Option 2 (Advanced Scalable)

# Similar Existing Projects

Search the web and list similar projects.

# Existing Weaknesses

Identify weaknesses.

# Winning Hackathon Comparison

Find similar hackathon-winning projects and compare.

# Uniqueness Score (/10)

# Buildability Score (/10)

# Innovation Score (/10)

# Market Potential (/10)

# Hackathon Winning Probability (/10)

# Suggestions To Make It Winning

Suggest 5 major improvements.

Return detailed markdown.
"""
)
