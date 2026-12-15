"""
CrewAI Placement Preparation Crew (Riya -> Data Analyst job)

Usage:
    python lab6_crew.py sequential
    python lab6_crew.py hierarchical
    python lab6_crew.py both          (default)

LLM: Ollama API. Settings come from environment variables / a .env file
(see .env.example). With no OLLAMA_API_KEY it falls back to a local Ollama
server at http://localhost:11434 using llama3.2.
"""
import os
import sys
import time
from datetime import datetime
from pathlib import Path

os.environ.setdefault("CREWAI_TRACING_ENABLED", "false")  # no "View trace?" prompt
from crewai import Agent, Crew, LLM, Process, Task

BASE = Path(__file__).parent
OUT = BASE / "outputs"
OUT.mkdir(exist_ok=True)


# ---------------------------------------------------------------- settings
def load_env():
    """Tiny .env reader (avoids an extra dependency)."""
    env = BASE / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"'))


load_env()
API_KEY = os.getenv("OLLAMA_API_KEY")
GROQ_KEY = os.getenv("GROQ_API_KEY")
if os.getenv("USE_GROQ") == "1" and GROQ_KEY:   # free Groq fallback
    llm = LLM(model=os.getenv("GROQ_MODEL", "groq/openai/gpt-oss-120b"),
              api_key=GROQ_KEY, temperature=0.3, num_retries=4)
    MODEL = llm.model
elif API_KEY:  # Ollama Cloud
    BASE_URL = os.getenv("OLLAMA_BASE_URL", "https://ollama.com")
    MODEL = os.getenv("OLLAMA_MODEL", "gpt-oss:120b")
else:        # local Ollama (the lab's default)
    BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")

if not (os.getenv("USE_GROQ") == "1" and GROQ_KEY):
    llm = LLM(model=f"ollama/{MODEL}", base_url=BASE_URL, api_key=API_KEY,
              temperature=0.3)

# ---------------------------------------------------------------- inputs
JOB_POST = """Data Analyst - Fresher (Acme Retail Analytics)
We are looking for a Data Analyst to turn sales and customer data into insight.
Responsibilities: write SQL queries (joins, GROUP BY, window functions) on
relational databases; clean and analyse data with Python (pandas, numpy);
build dashboards in Power BI or Tableau; use advanced Excel (pivot tables,
lookups); apply basic statistics (averages, distributions, A/B testing) and
present findings clearly to non-technical managers."""

PROFILE = """Riya, final-year student. Knows: Python basics (loops, functions,
lists), SQL basics (SELECT, WHERE, simple GROUP BY), Excel (formulas, charts).
Does not know: pandas, joins/window functions, Power BI/Tableau, statistics.
Available: 2 weeks, about 3 hours per day."""

INPUTS = {"job_post": JOB_POST, "profile": PROFILE}


# ---------------------------------------------------------------- observability
CALLBACK_LINES = []


def task_callback(output):
    """Runs when a task finishes: print which agent completed which task."""
    line = (f"[{datetime.now():%H:%M:%S}] TASK DONE  agent='{output.agent}' "
            f"task='{(output.name or output.description[:45]).strip()}' "
            f"chars={len(output.raw)}")
    CALLBACK_LINES.append(line)
    print("\n" + line + "\n")


def step_callback(step):
    """Runs after every agent step (thought / tool use / final answer)."""
    kind = type(step).__name__
    line = f"[{datetime.now():%H:%M:%S}] STEP        {kind}"
    CALLBACK_LINES.append(line)
    print(line)


# ---------------------------------------------------------------- agents
def build_agents():
    analyst = Agent(
        role="Job Market Analyst",
        goal="Extract the 5 most important skills from a job description.",
        backstory="You spent years reading data-analyst job posts and know "
                  "which skills recruiters really screen for.",
        llm=llm, allow_delegation=False, verbose=True)
    advisor = Agent(
        role="Skill Gap Advisor",
        goal="Compare required skills with the candidate's profile and list "
             "the gaps in priority order.",
        backstory="A career counsellor who has coached hundreds of freshers "
                  "and is precise about what is missing versus already known.",
        llm=llm, allow_delegation=False, verbose=True)
    coach = Agent(
        role="Study Plan Coach",
        goal="Prepare a realistic day-wise 2-week study plan that closes the "
             "skill gaps.",
        backstory="A placement trainer who builds short, practical plans with "
                  "daily goals, hands-on practice and a mini project.",
        llm=llm, allow_delegation=False, verbose=True)
    return analyst, advisor, coach


def build_manager():
    """Fourth role, used only as the manager in the hierarchical run."""
    return Agent(
        role="Placement Officer",
        goal="Coordinate the team, assign each task to the right specialist "
             "and review their work so Riya gets a correct final plan.",
        backstory="A college placement officer who has placed many students. "
                  "You never do the specialist work yourself: for every task "
                  "you MUST use the 'Delegate work to coworker' tool to give "
                  "it to the right specialist (Job Market Analyst, Skill Gap "
                  "Advisor or Study Plan Coach), then review what comes back.",
        llm=llm, allow_delegation=True, verbose=True)


# ---------------------------------------------------------------- tasks
def build_tasks(analyst, advisor, coach, out_file, assign_agents=True):
    """Three tasks chained with `context`. In the hierarchical run the manager
    picks the agent, so assign_agents=False leaves `agent` unset."""
    t1 = Task(
        name="Extract top 5 skills",
        description="Read this job description and extract the 5 most "
                    "important skills:\n{job_post}",
        expected_output="A numbered list of exactly 5 skills, each with one "
                        "line on why it matters for the job.",
        agent=analyst if assign_agents else None)
    t2 = Task(
        name="Skill gap analysis",
        description="Compare the 5 skills with this candidate profile and "
                    "list the gaps by priority (highest first):\n{profile}",
        expected_output="A table or list: skill, Riya's current level "
                        "(none/basic/ok), gap, and priority (High/Medium/Low).",
        agent=advisor if assign_agents else None,
        context=[t1])           # receives the Job Market Analyst's output
    t3 = Task(
        name="Two-week study plan",
        description="Using the prioritised gaps, write a day-wise 2-week "
                    "(Day 1 to Day 14) study plan for Riya, about 3 hours "
                    "per day. Profile:\n{profile}",
        expected_output="Markdown plan with Week 1 and Week 2 headings, one "
                        "line per day (topic + practice task) and a short "
                        "final checklist.",
        agent=coach if assign_agents else None,
        context=[t2],           # receives the Skill Gap Advisor's output
        output_file=str(out_file))
    return [t1, t2, t3]


# ---------------------------------------------------------------- runs
def run(mode):
    analyst, advisor, coach = build_agents()
    if mode == "sequential":
        plan = OUT / "riya_plan.md"
        tasks = build_tasks(analyst, advisor, coach, plan)
        crew = Crew(agents=[analyst, advisor, coach], tasks=tasks,
                    process=Process.sequential, verbose=True,
                    output_log_file=str(OUT / "crew_log_sequential.txt"),
                    task_callback=task_callback, step_callback=step_callback)
    else:
        plan = OUT / "riya_plan_hierarchical.md"
        manager = build_manager()
        tasks = build_tasks(analyst, advisor, coach, plan, assign_agents=False)
        crew = Crew(agents=[analyst, advisor, coach], tasks=tasks,
                    process=Process.hierarchical, manager_agent=manager,
                    verbose=True,
                    output_log_file=str(OUT / "crew_log_hierarchical.txt"),
                    task_callback=task_callback, step_callback=step_callback)

    print(f"\n===== {mode.upper()} run | user={os.getenv('USERNAME')} | "
          f"{datetime.now():%Y-%m-%d %H:%M:%S} | model={MODEL} =====\n")
    start = time.time()
    result = crew.kickoff(inputs=INPUTS)
    secs = time.time() - start

    summary = (f"\n===== {mode.upper()} finished in {secs:.1f}s =====\n"
               f"Usage metrics: {crew.usage_metrics}\n"
               f"Plan saved to: {plan}\n")
    print(summary)
    print("Callback trace:\n" + "\n".join(CALLBACK_LINES))
    (OUT / f"run_{mode}_summary.txt").write_text(
        summary + "\nCallback trace:\n" + "\n".join(CALLBACK_LINES),
        encoding="utf-8")
    CALLBACK_LINES.clear()
    return result


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "both"
    for m in (["sequential", "hierarchical"] if arg == "both" else [arg]):
        run(m)
