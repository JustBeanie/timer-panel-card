import "./timer-panel-card.js";

// Only the Home Assistant host is simulated. The panel is the released module.
customElements.define("ha-icon", class extends HTMLElement {
  connectedCallback() {
    this.innerHTML = '<svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="14" r="8"/><path d="M9 2h6m-3 0v4m0 4v4l3 2m3-8 2-2"/></svg>';
  }
});

const card = document.createElement("timer-panel-card");
const entity = "timer.kitchen";
const message = document.querySelector("#message");
const preset = (label, duration) => ({
  label, action: { perform_action: "timer.start", data: { duration } },
});
card.setConfig({
  timer: entity,
  name: "Kitchen timer",
  caution_seconds: 10,
  warn_seconds: 5,
  idle_buttons: [preset("15 sec", 15), preset("5 min", 300), preset("25 min", 1500)],
  running_buttons: [
    { label: "Pause / resume", action: { action: "more-info" } },
    { label: "Cancel", style: "danger", action: { perform_action: "timer.cancel" } },
  ],
});

let state = "idle";
let duration = 0;
let remaining = 0;
let end = 0;
let timeout;

function update(note = "") {
  clearTimeout(timeout);
  message.textContent = note;
  if (state === "active") {
    timeout = setTimeout(() => {
      state = "idle";
      update("Timer finished");
    }, Math.max(0, end - Date.now()));
  }
  card.hass = {
    states: {
      [entity]: {
        entity_id: entity, state,
        attributes: { duration, remaining, finishes_at: new Date(end).toISOString() },
      },
    },
    callService(domain, service, data) {
      if (domain !== "timer") return;
      if (service === "start") {
        duration = data.duration;
        end = Date.now() + duration * 1000;
        state = "active";
      } else if (service === "cancel") {
        state = "idle";
      }
      update();
    },
  };
}

card.addEventListener("hass-more-info", () => {
  if (state === "idle") {
    update("Choose a preset to start");
  } else if (state === "active") {
    remaining = Math.max(0, end - Date.now()) / 1000;
    state = remaining ? "paused" : "idle";
    update();
  } else {
    end = Date.now() + remaining * 1000;
    state = "active";
    update();
  }
});
document.querySelector("#simulator").replaceChildren(card);
update();
