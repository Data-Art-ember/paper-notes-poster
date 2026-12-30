const prints = [...document.querySelectorAll(".print")];
const dialog = document.querySelector("dialog");
let current = 0;

function reveal(index) {
  current = (index + prints.length) % prints.length;
  const link = prints[current];
  const image = dialog.querySelector(".enlarged");
  image.src = link.href;
  image.alt = link.querySelector("img").alt;
  dialog.querySelector(".original").href = link.href;
  dialog.querySelector(".counter").textContent = (current + 1) + " / " + prints.length;
  dialog.querySelector(".caption").textContent = link.dataset.label;
}

if (dialog.showModal) {
  prints.forEach((link, index) => {
    link.setAttribute("aria-haspopup", "dialog");
    link.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      reveal(index);
      dialog.showModal();
    });
  });
  dialog.querySelectorAll("[data-step]").forEach(button => {
    button.addEventListener("click", () => reveal(current + Number(button.dataset.step)));
  });
  dialog.addEventListener("keydown", event => {
    if (event.key === "ArrowLeft") reveal(current - 1);
    if (event.key === "ArrowRight") reveal(current + 1);
  });
  dialog.addEventListener("click", event => {
    if (event.target === dialog) dialog.close();
  });
}

const statusMessage = document.querySelector(".status");
let clearStatus;
document.querySelectorAll("[data-to-copy]").forEach(button => {
  button.addEventListener("click", async () => {
    const source = document.getElementById(button.dataset.toCopy);
    clearTimeout(clearStatus);
    try {
      await navigator.clipboard.writeText(source.textContent);
      statusMessage.textContent = statusMessage.dataset.done;
    } catch {
      source.scrollIntoView({block: "center"});
      window.getSelection().selectAllChildren(source);
      statusMessage.textContent = statusMessage.dataset.fallback;
    }
    clearStatus = setTimeout(() => { statusMessage.textContent = ""; }, 2600);
  });
});

document.querySelectorAll(".language a").forEach(link => {
  link.addEventListener("click", () => { link.hash = location.hash; });
});
