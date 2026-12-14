"use strict";

// Model list: every active tag and every search term has to match.
const list = document.getElementById("models");
if (list) {
    const items = [...list.children];
    const perPage = Number(list.dataset.perPage);
    const form = document.getElementById("search");
    const input = form.querySelector("input");
    const pages = document.getElementById("pages");
    const tags = [...document.querySelectorAll(".tag")];
    let terms = [];
    let current = 1;

    const addPage = (label, name, target, last) => {
        const item = document.createElement("li");
        const button = document.createElement("button");
        item.className = "page-item";
        button.className = "page-link";
        button.type = "button";
        button.textContent = label;
        button.setAttribute("aria-label", name);
        button.disabled = target < 1 || target > last;
        item.classList.toggle("disabled", button.disabled);
        if (label === String(current)) {
            item.classList.add("active");
            button.setAttribute("aria-current", "page");
        }
        button.addEventListener("click", () => { current = target; update(); });
        item.append(button);
        pages.append(item);
    };

    const update = () => {
        const active = tags.filter((t) => t.getAttribute("aria-pressed") === "true").map((t) => t.textContent);
        const found = items.filter((item) => {
            const own = JSON.parse(item.dataset.tags);
            return active.every((t) => own.includes(t)) && terms.every((t) => item.dataset.text.includes(t.toLowerCase()));
        });
        const shown = found.slice((current - 1) * perPage, current * perPage);
        for (const item of items) item.hidden = !shown.includes(item);
        document.getElementById("count").textContent =
            found.length ? `${found.length} model${found.length > 1 ? "s" : ""} found.` : "Nothing found.";

        const last = Math.ceil(found.length / perPage);
        pages.replaceChildren();
        if (last > 1) {
            addPage("«", "First page", current > 1 ? 1 : 0, last);
            addPage("‹", "Previous page", current - 1, last);
            for (let p = 1; p <= last; p++) addPage(String(p), `Page ${p}`, p, last);
            addPage("›", "Next page", current + 1, last);
            addPage("»", "Last page", current < last ? last : last + 1, last);
        }
    };
    const filter = () => { current = 1; update(); };

    for (const tag of tags) {
        tag.addEventListener("click", () => {
            const on = tag.getAttribute("aria-pressed") !== "true";
            tag.setAttribute("aria-pressed", on);
            tag.classList.toggle("badge-primary", on);
            tag.classList.toggle("badge-secondary", !on);
            filter();
        });
    }
    form.addEventListener("submit", (e) => {
        e.preventDefault();
        const term = input.value.trim();
        input.value = "";
        if (!term || terms.includes(term)) return;
        terms.push(term);
        const pill = document.createElement("button");
        pill.type = "button";
        pill.className = "btn btn-primary rounded-pill mb-1 mr-1";
        pill.setAttribute("aria-label", `Remove search term ${term}`);
        pill.append(`"${term}" `, document.getElementById("close-icon").content.cloneNode(true));
        pill.addEventListener("click", () => {
            terms = terms.filter((t) => t !== term);
            pill.remove();
            filter();
        });
        document.getElementById("search-terms").append(pill);
        filter();
    });
    update();
}

// Charts: crosshair and value at the pointer.
for (const chart of document.querySelectorAll(".chart")) {
    const svg = chart.querySelector("svg");
    const points = JSON.parse(chart.dataset.points);
    const [cross, dot, tip] = [".cross", ".dot", ".tip"].map((s) => chart.querySelector(s));
    const hide = () => {
        cross.style.visibility = dot.style.visibility = "hidden";
        tip.textContent = "";
    };
    svg.addEventListener("pointermove", (e) => {
        const box = svg.getBoundingClientRect();
        const x = (e.clientX - box.left) / box.width * svg.viewBox.baseVal.width;
        const [px, py, hour, value] = points.reduce((a, b) => Math.abs(b[0] - x) < Math.abs(a[0] - x) ? b : a);
        cross.setAttribute("x1", px);
        cross.setAttribute("x2", px);
        dot.setAttribute("cx", px);
        dot.setAttribute("cy", py);
        cross.style.visibility = dot.style.visibility = "visible";
        tip.textContent = `${value} at ${hour} h`;
    });
    svg.addEventListener("pointerleave", hide);
}
