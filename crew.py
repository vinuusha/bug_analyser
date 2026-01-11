# crew.py

import os
import sys
import json
import logging
import litellm

from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import FileReadTool

# Silence logs safely (does NOT break MCP)
os.environ["LITELLM_LOG"] = "ERROR"
os.environ["CREWAI_LOG_LEVEL"] = "ERROR"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

litellm.set_verbose = False
litellm.suppress_debug_info = True
litellm.turn_off_message_logging = True

logging.getLogger().setLevel(logging.CRITICAL)

def run_bug_analysis():
    # --- suppress stdout only during agent execution ---
    original_stdout = sys.stdout
    original_stderr = sys.stderr

    try:
        sys.stdout = open(os.devnull, "w")
        sys.stderr = open(os.devnull, "w")

        llm = LLM(
            model="ollama/llama3.1:8b",
            base_url="http://localhost:11434",
            timeout=30
        )

        file_reader = FileReadTool()

        # --- Agents ---
        reader = Agent(
            role="Code Reader",
            goal="Read Python code accurately",
            backstory="You are an AI assistant who understands Python code.",
            tools=[file_reader],
            llm=llm,
            verbose=False
        )

        analyzer = Agent(
            role="Bug Analyzer",
            goal="Identify errors and suggest fixes in Python code",
            backstory="You are a Python expert who can explain code issues and provide fixes.",
            llm=llm,
            verbose=False
        )

        # --- Tasks ---
        read_task = Task(
            description="Read the Python code file 'sample_code.py'",
            expected_output="Complete code text",
            agent=reader
        )

        analyze_task = Task(
            description="Analyze the code for errors and suggest fixes",
            expected_output="Error analysis and suggested fixes",
            agent=analyzer
        )

        # --- Crew ---
        crew = Crew(
            agents=[reader, analyzer],
            tasks=[read_task, analyze_task],
            process=Process.sequential,
            max_execution_time=25
        )

        result = crew.kickoff()

        return json.dumps({
            "analysis": str(result.raw).strip()
        })

    except Exception as e:
        return json.dumps({"error": str(e)})

    finally:
        sys.stdout = original_stdout
        sys.stderr = original_stderr
