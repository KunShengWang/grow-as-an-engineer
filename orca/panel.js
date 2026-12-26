// Each plain prompt works without an installed Codex skill.
const tasks = [
  ["Explore", "ask-wsk", "Choose the next step", "Given my current goal and what we already know, recommend one next step. Explain what it would produce and give me a prompt to try. Stop at advice."],
  ["Explore", "build-understanding", "Understand a feature", "Trace one user action through this project to the visible result. Show who owns each state change, where it can fail, and how to verify it. Cite evidence and flag assumptions. Don't edit files."],
  ["Explore", "grilling", "Clarify requirements", "Interview me about the unresolved choices in this idea. Check what the project already answers. Ask one consequential question at a time, suggest a default, and use my answer to choose the next question."],
  ["Explore", "setup-grow-as-an-engineer", "Set up project conventions", "Inspect the existing conventions for specs, tickets, dependencies, labels, and domain language. Preview the smallest changes a new session would need. Wait for approval before writing."],
  ["Plan", "to-spec", "Draft a specification", "Turn our agreement into a testable spec in chat. Separate confirmed decisions, proposed defaults, open questions, and non-goals. Include observable acceptance scenarios. Don't publish or write files."],
  ["Plan", "to-tickets", "Split a spec into tasks", "Propose independently demonstrable tasks from the spec. For each, list the behavior, direct blockers, and acceptance checks. Ask for feedback before saving or publishing."],
  ["Plan", "codebase-design", "Compare designs", "Trace a concrete caller through the current interfaces. Compare two ways to hide complexity behind a simpler module boundary. Explain trade-offs, migration costs, and how to test each option."],
  ["Build", "implement-with-learning", "Implement and learn", "Implement only the requested task. Preserve existing edits. Test one behavior at a time, explain important choices as evidence appears, and keep engineering notes. Run the suite and review the task changes against standards and requirements. Leave changes uncommitted."],
  ["Build", "tdd", "Drive a change with tests", "Use the agreed public interface. Write one behavioral test, observe it fail for the expected reason, make the smallest passing change, then refactor while green. Repeat for each behavior. Report what you actually ran."],
  ["Build", "explain-engineering", "Explain a decision", "Explain the key engineering decision in this work. Which observation changed the next step? What alternative did the constraint rule out, and what does the test still leave open? Use evidence, keep it brief, and don't invent a rationale."],
  ["Review", "code-review", "Review the change", "Review only the requested changes against project standards and the spec. Include new tests and exclude unrelated edits. Report findings with file locations, impact, and verification gaps. Don't change the working tree."],
  ["Review", "review-before-delivery", "Preview Git delivery", "Read-only preview. Show staged changes, outgoing commits, the intended destination and excluded edits. Explain risks. Do not stage, commit, push, or change approval state."],
  ["Review", "answer-clearly", "Simplify an explanation", "Explain the last answer again in my language. Lead with the conclusion, bridge the missing step with one concrete example, and keep only evidence and caveats that change the decision."],
  ["Review", "develop-skill", "Design a reusable skill", "Start from this failure. Identify the outcome, the user's decisions, and the method an experienced person would use. Compare existing skills, propose the smallest change, and show how to replay the failure. Give me a draft only."]
]

const el = id => document.getElementById(id)
let selected = tasks[0]
let codex = false

function showPrompt() {
  const [, name, title, prompt] = selected
  el("title").textContent = title
  el("prompt").value = codex ? "$grow-as-an-engineer:" + name + "\n" + prompt : prompt
  el("hint").textContent = codex
    ? "Requires the separate Grow as an Engineer plugin in Codex. Paste into a Codex session."
    : "Standalone prompt only. No skill installation or Git hooks."
  el("status").textContent = ""
  el("plain").setAttribute("aria-pressed", String(!codex))
  el("codex").setAttribute("aria-pressed", String(codex))
}

function list() {
  const nav = el("items")
  const query = el("search").value.trim().toLowerCase()
  nav.replaceChildren()
  let group
  for (const task of tasks) {
    const [category, name, title] = task
    if (![category, name, title].join(" ").toLowerCase().includes(query)) continue
    if (group !== category) {
      const heading = document.createElement("h3")
      heading.textContent = group = category
      nav.append(heading)
    }
    const button = document.createElement("button")
    const slug = document.createElement("small")
    button.textContent = title
    slug.textContent = name
    button.append(slug)
    if (task === selected) button.setAttribute("aria-current", "true")
    button.onclick = () => {
      nav.querySelector("[aria-current]")?.removeAttribute("aria-current")
      button.setAttribute("aria-current", "true")
      selected = task
      showPrompt()
      el("copy").focus({ preventScroll: true })
      el("title").scrollIntoView({block: "nearest"})
    }
    nav.append(button)
  }
  if (!group) nav.textContent = "No matching task. Try another keyword."
}

el("search").oninput = list
el("plain").onclick = () => { codex = false; showPrompt() }
el("codex").onclick = () => { codex = true; showPrompt() }
el("copy").onclick = async () => {
  const field = el("prompt")
  const value = field.value
  try {
    await navigator.clipboard.writeText(value)
    if (field.value === value) el("status").textContent = "Copied. Paste into your agent."
  } catch {
    if (field.value !== value) return
    field.focus()
    field.select()
    el("status").textContent = "Text selected. Press Ctrl+C or ⌘C to copy."
  }
}
showPrompt()
list()
