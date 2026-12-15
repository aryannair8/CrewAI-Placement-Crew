# CrewAI Role-Based Agents: Placement Preparation Crew

**Student name:** Aryan Nair  **Registration number:** 24215204

A CrewAI crew reads a Data Analyst job description and prepares a 2-week placement plan for Riya (Python basics, SQL basics, Excel). It is run twice: once with `Process.sequential` and once with `Process.hierarchical` (a Placement Officer manager).

## Setup used
- Python 3.13, `crewai 1.15.52` (`pip install "crewai[litellm]"`).
- **LLM:** the lab suggests local Ollama, but Ollama Cloud returned HTTP 402 (no usage credits) for every model I tried and I chose not to install local Ollama. I used the free **Groq** API with `groq/openai/gpt-oss-120b` instead. The code still supports Ollama (`OLLAMA_API_KEY`, or local `llama3.2` with no key); Groq is selected with `USE_GROQ=1`. Keys live in `.env` (git-ignored); see `.env.example`.
- Run: `python lab6_crew.py sequential`, `python lab6_crew.py hierarchical` or `python lab6_crew.py both`.

## Agent and task design
| Agent | Role | Goal | Task | Context received |
|---|---|---|---|---|
| analyst | Job Market Analyst | Extract the 5 most important skills from a job description | Extract top 5 skills (`{job_post}`) | none (input only) |
| advisor | Skill Gap Advisor | Compare skills with Riya's profile, list gaps by priority | Skill gap analysis (`{profile}`) | Task 1 output (`context=[t1]`) |
| coach | Study Plan Coach | Day-wise 2-week plan that closes the gaps | Two-week study plan, `output_file` set | Task 2 output (`context=[t2]`) |
| manager | Placement Officer | Assign tasks to specialists and review their work | manager only (hierarchical run) | n/a |

All three specialists use `allow_delegation=False, verbose=True`. The manager has `allow_delegation=True`. In the hierarchical run the tasks have no fixed agent, so the manager chooses.

## Files
| File | What |
|---|---|
| `lab6_crew.py` | Commented code for both processes |
| `outputs/riya_plan.md` | Final plan, sequential run |
| `outputs/riya_plan_hierarchical.md` | Final plan, hierarchical run |
| `outputs/crew_log.txt` | `output_log_file` logs of both runs |
| `outputs/run_*_summary.txt` | Time, `crew.usage_metrics`, callback trace |
| `outputs/console_*.txt` | Full verbose console output (including failed attempts, labelled) |
| `screenshots/` | Terminal-style renders of the real console output, with username and timestamp |
| `make_screenshots.py` | Script that renders the screenshots from the console logs |

## Observability (Task 5)
- `output_log_file` on the Crew (`outputs/crew_log.txt`).
- `task_callback` and `step_callback` print which agent finished which task.
- `crew.usage_metrics` printed after each `kickoff`.

| | Sequential | Hierarchical |
|---|---|---|
| Time | 178.9 s (first run: 17.1 s) | 80.5 s |
| LLM requests | 9 | 42 |
| Total tokens | 12,651 (first run: 14,826) | 85,374 |

![sequential](screenshots/seq_1_verbose_start.png)
![sequential final](screenshots/seq_2_final_and_metrics.png)
![sequential observability](screenshots/seq_3_observability.png)
![hierarchical delegation](screenshots/hier_1_manager_delegates.png)
![hierarchical final](screenshots/hier_2_final_and_metrics.png)
![hierarchical observability](screenshots/hier_3_observability.png)

## Comparison
The hierarchical process gave the more detailed plan: after the Placement Officer's review it named practice datasets (such as Chinook), set query counts per day and ended with a portfolio mini-project, while the sequential plan was correct but more generic. Sequential was far cheaper: 9 LLM requests and about 12.7k tokens against 42 requests and 85k tokens. On time, hierarchical took 80.5 s, but sequential took 17.1 s in an earlier run and 178.9 s in the final one because free-API latency varied, so one run each cannot rank them reliably. Delegation is visible in the verbose output as three `delegate_work_to_coworker` tool calls, each followed by the Job Market Analyst, Skill Gap Advisor or Study Plan Coach starting work. Problems: two early hierarchical attempts failed with connection resets, and one run finished with no delegation because the manager did the work itself until I made its backstory require delegation. The task callback also names the manager for every hierarchical task. Learning: use sequential for fixed steps, and hierarchical only when review is worth about six times the tokens.

## Problems found (part of the learning)
- Ollama Cloud: HTTP 402 for all models (credits needed).
- Groq `llama-3.3-70b-versatile` no longer exists on the account; switched to `gpt-oss-120b`.
- Hierarchical attempt 1 failed with `WinError 10054` (connection reset) twice; `num_retries=4` fixed it (`outputs/console_hierarchical_attempt1_failed.txt`).
- Hierarchical attempt 2 ran but the manager never delegated (`*_attempt2_no_delegation.*`); the final run uses a stricter manager backstory.
