for (const box of document.querySelectorAll(".prompt")) {
  const button = box.querySelector("button");
  const status = button.querySelector("span");
  const prompt = box.querySelector("p");
  let timer;
  button.hidden = false;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(prompt.textContent);
      status.textContent = "Copied";
    } catch {
      window.getSelection().selectAllChildren(prompt);
      status.textContent = "Select and copy";
    }
    clearTimeout(timer);
    timer = setTimeout(() => { status.textContent = "Copy"; }, 2000);
  });
}

const tools = document.querySelector(".tools");
if (tools) {
  const search = tools.querySelector("input");
  const buttons = tools.querySelectorAll("button");
  const rows = document.querySelectorAll(".row");
  const empty = document.querySelector(".empty");
  let active = buttons[0];

  function update() {
    const words = search.value.toLowerCase().trim().split(/\s+/);
    let count = 0;
    for (const button of buttons) {
      button.setAttribute("aria-pressed", button === active);
    }
    for (const row of rows) {
      const text = (row.textContent + " " + row.dataset.description).toLowerCase();
      const category = row.querySelector(".category").textContent;
      row.hidden = (active !== buttons[0] && active.textContent !== category)
        || !words.every(word => text.includes(word));
      if (!row.hidden) count++;
    }
    document.getElementById("count").textContent = count + (count === 1 ? " skill" : " skills");
    empty.hidden = count !== 0;
  }

  tools.hidden = false;
  search.addEventListener("input", update);
  for (const button of buttons) {
    button.addEventListener("click", () => {
      active = button;
      update();
    });
  }
  empty.querySelector("button").addEventListener("click", () => {
    search.value = "";
    active = buttons[0];
    update();
    search.focus();
  });
  document.addEventListener("keydown", event => {
    if (event.key === "/" && event.target !== search && !event.metaKey && !event.ctrlKey && !event.altKey) {
      event.preventDefault();
      search.focus();
    }
  });
  window.addEventListener("pageshow", update);
}
