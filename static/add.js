// The Add a transaction page. The Category dropdown lists the categories of the
// type chosen above it (Income or Expense), and "Create a new category…" opens a
// side panel that makes one for that type, without reloading the page.
const NEW = "__new__";
const lists = JSON.parse(document.getElementById("category-data").textContent);
const form = document.getElementById("transaction-form");
const select = document.getElementById("category");
const status = document.getElementById("category-status");
const drawer = document.getElementById("new-category");
const drawerForm = document.getElementById("category-form");
const nameInput = drawerForm.elements.name;
const error = document.getElementById("category-error");
let chosen = select.value;            // the last real choice, put back when the panel opens

function say(message, tone = "") {        // the note under the dropdown; "done" shows in green
  status.textContent = message;
  status.dataset.tone = tone;
}

function kind() {
  const checked = form.querySelector('input[name="kind"]:checked');
  return checked ? checked.value : "";
}

function fillDropdown(keep) {
  const names = lists[kind()] || [];
  const group = document.createElement("optgroup");
  group.label = kind() ? `${kind()} categories` : "Choose Income or Expense first";
  names.forEach((name) => group.append(new Option(name, name)));
  select.replaceChildren(new Option("Choose a category", ""), group,
                         new Option("Create a new category…", NEW));
  select.value = names.includes(keep) ? keep : "";
  chosen = select.value;
}

function openDrawer() {
  if (!kind()) {
    say("Choose Income or Expense first.");
    return;
  }
  const side = kind().toLowerCase();
  document.getElementById("new-category-title").textContent = `New ${side} category`;
  document.getElementById("new-category-hint").textContent =
    `It will be listed under ${kind()}, ready to choose.`;
  document.getElementById("existing-title").textContent = `Your ${side} categories`;
  const existing = document.getElementById("existing-categories");
  existing.replaceChildren(...(lists[kind()] || []).map((name) => {
    const item = document.createElement("li");
    item.textContent = name;
    return item;
  }));
  drawerForm.elements.kind.value = kind();
  nameInput.value = "";
  error.textContent = "";
  drawer.showModal();
  nameInput.focus();
}

// Switching Income/Expense swaps the list, keeping the choice if that side has it too
form.querySelectorAll('input[name="kind"]').forEach((radio) => {
  radio.addEventListener("change", () => {
    const before = select.value;
    fillDropdown(before);
    say(before && select.value !== before
      ? `${before} is not an ${kind().toLowerCase()} category, so choose again.` : "");
  });
});

select.addEventListener("change", () => {
  if (select.value === NEW) {
    select.value = chosen;
    openDrawer();
  } else {
    chosen = select.value;
    say("");
  }
});

drawerForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  error.textContent = "";
  const button = drawerForm.querySelector('button[type="submit"]');
  button.disabled = true;
  try {
    const response = await fetch(drawerForm.action, { method: "POST", body: new FormData(drawerForm) });
    const answer = await response.json();
    if (response.ok) {
      lists[answer.kind] = answer.categories;
      fillDropdown(answer.name);
      drawer.close();
      say(`${answer.name} was created and chosen.`, "done");
    } else if (response.status === 409) {          // already there: choose it instead
      fillDropdown(answer.name);
      drawer.close();
      say(`${answer.name} was already in the list, so it is chosen.`, "done");
    } else {
      error.textContent = answer.error;
      nameInput.focus();
    }
  } catch {
    error.textContent = "The category was not saved: check that the app is still running, then try again.";
  } finally {
    button.disabled = false;
  }
});

document.getElementById("cancel-category").addEventListener("click", () => drawer.close());
drawer.addEventListener("click", (event) => {      // a click on the dimmed page closes it
  if (event.target === drawer) drawer.close();
});
drawer.addEventListener("close", () => select.focus());

fillDropdown(select.value);
