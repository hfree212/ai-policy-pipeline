from setuptools import setup, find_packages

setup(
    name="ai-policy-pipeline",
    version="0.1.0",
    description="Scrape, code, and visualise how companies, governments and NGOs frame AI governance themes.",
    packages=find_packages(exclude=["tests"]),
    install_requires=[
        "requests>=2.31",
        "beautifulsoup4>=4.12",
        "pandas>=2.0",
        "numpy>=1.24",
        "matplotlib>=3.7",
        "wordcloud>=1.9",
    ],
    entry_points={
        "console_scripts": [
            "ai-policy-pipeline=ai_policy_pipeline.pipeline:main",
        ],
    },
    python_requires=">=3.9",
)
