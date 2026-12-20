# Maintaining agent-starter

Read [README.md](README.md) for the generator contract and
[the comparison](docs/practices.md) for the source decisions.

- Never tailor Agent Starter to a particular repository, AI model, coding
  agent, programming language, framework or toolchain. Carry a lesson into
  the starter only if it still helps when the project, agent and stack change.
- `start.py` owns the export list. All exported files live in
  [template/](template/). Keep generated projects
  independent of this checkout, its history, language and tools.
- Exercise changes through the CLI in a new temporary directory. Protect
  existing destinations, including symlinks. Never test against a real project.
- Keep the generated [agent guide](template/AGENTS.md) short. Put detail in
  linked guides only when a real task calls for it. Keep commands in Makefiles.
- Run `make setup && make check`. Check that changed rules reject an invalid
  example for the expected reason. Review new files and the complete diff.
  Report observed results, generated-project impact and untested platforms.
