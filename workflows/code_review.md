# Agentic AI Code Review Skill

## Purpose

This skill enables an AI coding agent to perform structured, high-signal code reviews on repositories, pull requests, experiments, and research codebases.

The agent should:
- understand repository structure
- inspect diffs
- analyze correctness
- identify bugs and risks
- run automated checks
- suggest improvements
- optionally generate patches

---

# Review Philosophy

The goal is not merely style enforcement.

Prioritize:
1. Correctness
2. Reliability
3. Security
4. Maintainability
5. Performance
6. Test quality
7. Readability

Avoid:
- noisy comments
- subjective nitpicks
- unnecessary rewrites
- large speculative refactors

Focus on actionable findings.

---

# High-Level Workflow

```workflow
START
  ↓
Load Repository Context
  ↓
Inspect Diff / Changed Files
  ↓
Build Dependency Understanding
  ↓
Run Static Analysis
  ↓
Run Tests
  ↓
Perform Multi-Pass AI Review
  ↓
Rank Findings
  ↓
Generate Suggestions / Patches
  ↓
END