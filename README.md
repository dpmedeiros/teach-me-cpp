# Modern C++ through practical projects

A course for an experienced C programmer returning to C++. Every lesson includes exercises, and the next lesson depends on what the learner can do with the current one.

Open the [course home](index.html) for available lessons and references. Start with [Lesson 1: Let scope do the cleanup](lessons/0001-scope-cleanup.html), which uses a small file-reading tool to explain resource lifetime.

## How to work

1. Read the lesson and predict what its example does before running it.
2. Complete the exercises, checking the code locally where requested.
3. Bring the answers or changed source back to the chat for review. Ask followup questions whenever an explanation or compiler message is unclear.

## Direction of travel

The [course roadmap](index.html#roadmap) lists the provisional project sequence. Future lessons will follow the learner's progress.

See [MISSION.md](MISSION.md) for the goal, [RESOURCES.md](RESOURCES.md) for sources, and [NOTES.md](NOTES.md) for teaching preferences. Learning records describe prior knowledge or demonstrated understanding; providing a lesson does not establish mastery.

## Add a lesson

Open your local clone in Codex with the Matt Pocock Skills plugin enabled. Type `$` in the chat composer and select `mattpocock-skills:teach`. [Install the plugin](https://github.com/mattpocock/skills#1-get-the-skills) · [Read the teach skill](https://github.com/mattpocock/skills/blob/main/skills/productivity/teach/SKILL.md)

> Continue the modern C++ course with a short lesson on one C++20 technique. Give me a small exercise to implement and a way to check my solution locally.

Ask the agent to read `MISSION.md` for the course goals and pick a primary reading from `RESOURCES.md`. Have it follow the existing lessons, reuse `assets/course.css`, and save the next numbered HTML lesson under `lessons/`. Link the new lesson from `index.html` and open the link in your browser.

Your progress stays local in `learning-records/`. In a fresh clone, tell the agent what you've already practiced so it can choose where to start.
