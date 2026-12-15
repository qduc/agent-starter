# Architecture

The repository currently has no application code. [Makefile](../Makefile)
owns the command interface used locally and by [CI](../.github/workflows/check.yml).

Replace this paragraph with the path of one real request through the system
when the first feature lands. Link the entry point, logic, external effects
and the test that crosses the boundary. Identify who owns persisted state,
where errors become user-visible and what callers can rely on.

For substantial modules, document the public interface beside the code and
link it here. Add a dependency rule when there is a concrete boundary worth
protecting. Explain the risk, show the allowed direction and give a command
that reproduces violations.
