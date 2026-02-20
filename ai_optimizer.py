import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def optimize_headline(current_headline):
    prompt = f"""
Improve this Naukri resume headline for recruiter search visibility.

Current headline:
{current_headline}

Target role: DevOps Engineer
Include keywords: AWS, EKS, Kubernetes, Docker, Terraform, CI/CD.
Keep under 250 characters.
Return only optimized headline.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()