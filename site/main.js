"use strict";

(() => {
  const dataElement = document.getElementById("site-data");
  if (!dataElement) return;
  const data = JSON.parse(dataElement.textContent);
  const projectSelect = document.getElementById("project-select");
  const teamSelect = document.getElementById("team-project");
  const cliInputs = [...document.querySelectorAll('input[name="cli"]')];
  const status = document.getElementById("copy-status");
  const state = { cli: "codex", project: "web-dev" };

  function update() {
    const project = data.projects.find((item) => item.name === state.project);
    const cli = data.clis.find((item) => item.name === state.cli);
    if (!project || !cli) return;
    const command = `python3 scripts/generate_agent_files.py --cli ${cli.name} --project-type ${project.name}`;
    const path = `dist/${cli.name}/${project.name}`;
    document.getElementById("pack-command").textContent = command;
    document.getElementById("setup-command").textContent =
      `git clone https://github.com/avishakya/knitagents.git\ncd knitagents\n${command}`;
    document.getElementById("output-path").textContent = `${path}/project/`;
    document.getElementById("copy-path").textContent = `${path}/project/`;
    document.getElementById("pack-readme").textContent = `${path}/README.md`;
    document.getElementById("setup-link").href =
      `https://github.com/avishakya/knitagents/blob/main/cli-adapters/${cli.name}/setup.md`;
    document.getElementById("team-summary").textContent =
      `${project.title} · ${project.agents.length} roles, including an on-demand release-manager`;
    projectSelect.value = project.name;
    teamSelect.value = project.name;
    const cards = project.agents.map((name) => {
      const role = data.roles[name];
      const item = document.createElement("li");
      item.className = "role-card";
      const icon = document.createElement("span");
      icon.className = "role-icon";
      icon.setAttribute("aria-hidden", "true");
      icon.textContent = name
        .split("-")
        .map((part) => part[0])
        .join("")
        .slice(0, 2);
      const content = document.createElement("div");
      const title = document.createElement("h3");
      title.textContent = name;
      if (name === "release-manager") {
        const badge = document.createElement("span");
        badge.className = "on-demand";
        badge.textContent = "on demand";
        title.append(" ", badge);
      }
      const description = document.createElement("p");
      description.textContent = role.description;
      content.append(title, description);
      item.append(icon, content);
      return item;
    });
    document.getElementById("role-list").replaceChildren(...cards);
    status.textContent = "";
  }

  for (const input of cliInputs) {
    input.addEventListener("change", () => {
      state.cli = input.value;
      update();
    });
  }
  for (const select of [projectSelect, teamSelect]) {
    select.addEventListener("change", () => {
      state.project = select.value;
      update();
    });
  }
  const copyTimers = new WeakMap();
  for (const button of document.querySelectorAll("[data-copy]")) {
    button.addEventListener("click", async () => {
      const text = document.getElementById(button.dataset.copy).textContent;
      button.disabled = true;
      status.textContent = "";
      try {
        await navigator.clipboard.writeText(text);
        status.textContent = "Command copied to clipboard.";
        const label = button.querySelector("span") || button;
        label.textContent = "Copied";
        window.clearTimeout(copyTimers.get(button));
        copyTimers.set(
          button,
          window.setTimeout(() => {
            label.textContent = "Copy";
          }, 2000),
        );
      } catch {
        window.clearTimeout(copyTimers.get(button));
        const label = button.querySelector("span") || button;
        label.textContent = "Copy";
        status.textContent =
          "Clipboard unavailable. Select the command text and copy it manually.";
        const range = document.createRange();
        range.selectNodeContents(document.getElementById(button.dataset.copy));
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
      } finally {
        button.disabled = false;
      }
    });
    button.hidden = false;
  }
  // Browsers may restore form values from a previous visit independently of JS.
  const restoredCli = cliInputs.find((input) => input.checked);
  if (restoredCli) state.cli = restoredCli.value;
  if (data.projects.some((item) => item.name === projectSelect.value))
    state.project = projectSelect.value;
  update();
  for (const element of document.querySelectorAll("[data-enhanced]"))
    element.hidden = false;
})();
